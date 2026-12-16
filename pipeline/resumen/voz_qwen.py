# Voz con Qwen3-TTS (Alibaba Qwen, licencia Apache-2.0; prueba 16/12/2026). Entorno propio: /home/claude/qwenv (pip install qwen-tts).
# Uso: /home/claude/qwenv/bin/python pipeline/resumen/voz_qwen.py <trabajo.json>
# 1) VoiceDesign crea la voz una vez a partir de una descripción (VOZ_QW); 2) el modelo Base la clona en todas las frases (timbre estable).
# (Pedir la emoción frase a frase con VoiceDesign cambiaba el timbre de una frase a otra.)
import sys, json, os, time, gc, signal, torch, soundfile as sf, numpy as np
def _alarma(*a): raise TimeoutError()
signal.signal(signal.SIGALRM, _alarma)
from qwen_tts import Qwen3TTSModel
torch.set_num_threads(os.cpu_count() or 2)
job = json.load(open(sys.argv[1], encoding="utf-8"))
VOZ_QW = job.get("voz", "Hombre adulto de unos treinta años, voz grave y profunda de locutor, español de España, narrador de historias "
                       "en redes sociales, muy expresivo y natural, como una persona real contando algo que le ha impactado.")
F0_MAX = job.get("f0_max", 150)   # tono medio máximo aceptado para la voz de chico (Hz); st5 ≈ 110–140 Hz
EMO = {"!": "Dilo con mucha energía y emoción, con énfasis, casi exclamando.",
       "?": "Dilo como una pregunta con duda e intriga, subiendo la entonación al final.",
       "…": "Dilo con suspense, más despacio y con misterio.",
       ".": "Dilo con tono de narrador, natural y fluido."}
REF_TXT = "No te imaginas lo que pasó después… Nadie se lo esperaba. Y lo peor es que, al final, todo cambió para siempre."
ref = os.path.join(os.path.dirname(job["frases"][0]["salida"]) if job["frases"] else ".", "qw_ref.wav")
pend = [f for f in job["frases"] if not os.path.exists(f["salida"])][:job.get("max_por_proceso", 7)]   # tras ~10 frases el proceso se atasca: se reinicia cada 7
if pend and not os.path.exists(ref):   # 1) se diseña la voz UNA vez (descripción en texto) y se guarda como referencia
    t0 = time.time(); d = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign", device_map="cpu", dtype=torch.bfloat16)
    import librosa
    best = None
    for k in range(6):   # se prueban semillas hasta que el tono sea de voz masculina
        torch.manual_seed(job.get("seed", 7) + 100 * k); w, sr = d.generate_voice_design(text=REF_TXT, language="Spanish", instruct=VOZ_QW)
        x = np.asarray(w[0], dtype=np.float32); f0 = librosa.yin(x, fmin=60, fmax=400, sr=sr); f0m = float(np.median(f0))
        print(f"semilla {k}: tono medio {f0m:.0f} Hz", flush=True)
        if best is None or f0m < best[0]: best = (f0m, x, sr)
        if f0m <= F0_MAX: break
    sf.write(ref, best[1], best[2]); del d; import gc; gc.collect()
    print("voz diseñada", round(time.time() - t0), "s", flush=True)
if pend:   # 2) todas las frases con esa misma voz (clon) → timbre estable; la emoción sale de la puntuación (¡! ¿? …)
    t0 = time.time(); m = Qwen3TTSModel.from_pretrained("Qwen/Qwen3-TTS-12Hz-1.7B-Base", device_map="cpu", dtype=torch.bfloat16)
    prompt = m.create_voice_clone_prompt(ref_audio=ref, ref_text=REF_TXT); print("modelo cargado", round(time.time() - t0), "s", flush=True)
for i, f in enumerate(pend):
    t = time.time(); esperado = len(f["texto"]) / 14 + 1.5          # segundos aproximados (~14 letras por segundo)
    for intento in range(3):   # a veces el modelo no sabe parar: tope de tokens (12 por segundo) y reintento si sale demasiado larga o corta
        torch.manual_seed(job.get("seed", 7) + i + 1000 * intento)
        signal.alarm(int(60 + 25 * esperado))   # si una frase se atasca, se corta y se reintenta con otra semilla
        try:
            w, sr = m.generate_voice_clone(text=f["texto"], language="Spanish", voice_clone_prompt=prompt, max_new_tokens=int(12 * esperado * 2.2) + 24)
        except TimeoutError:
            print(f"  frase {i + 1}: atascada, reintento", flush=True); continue
        finally:
            signal.alarm(0); gc.collect()
        x = np.asarray(w[0], dtype=np.float32); d = len(x) / sr
        if 0.45 * esperado < d < 1.9 * esperado: break
        print(f"  frase {i + 1}: {d:.1f}s (esperado ~{esperado:.1f}s), reintento", flush=True)
    n = int(len(x) * 44100 / sr); x = np.interp(np.linspace(0, len(x) - 1, n), np.arange(len(x)), x)
    sf.write(f["salida"], x, 44100)
    print(f"{i + 1}/{len(pend)} {n / 44100:.1f}s en {time.time() - t:.0f}s", flush=True)
