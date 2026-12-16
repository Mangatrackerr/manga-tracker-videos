# Voz con Chatterbox Multilingual (Resemble AI, licencia MIT; prueba 16/12/2026).
# Se ejecuta con su propio entorno (torch 2.6): /home/claude/cbenv/bin/python pipeline/resumen/voz_chatterbox.py <trabajo.json>
# trabajo.json = {"ref": "voz de referencia.wav", "frases": [{"texto": ..., "tipo": "!"|"?"|"…"|".", "salida": "x.wav"}, ...]}
# Carga el modelo una vez y genera todas las frases. Timbre: clona la voz de referencia (pipeline/resumen/voz_ref_chico.wav,
# hecha con nuestra voz st5 de Supertonic). Emoción: "!" más intensidad, "?" y "…" más contenida.
import sys, json, os, time
import torch, torchaudio as ta
from chatterbox.mtl_tts import ChatterboxMultilingualTTS
torch.set_num_threads(os.cpu_count() or 2)
job = json.load(open(sys.argv[1], encoding="utf-8"))
EMO = {"!": (0.75, 0.4), "?": (0.5, 0.5), "…": (0.45, 0.5), ".": (0.5, 0.5)}   # (exaggeration, cfg_weight)
t0 = time.time(); m = ChatterboxMultilingualTTS.from_pretrained(device="cpu"); print("modelo cargado", round(time.time() - t0), "s", flush=True)
for i, f in enumerate(job["frases"]):
    if os.path.exists(f["salida"]): continue
    ex, cfg = EMO.get(f["tipo"], (0.5, 0.5)); t = time.time()
    torch.manual_seed(1234 + i)
    w = m.generate(f["texto"], language_id="es", audio_prompt_path=job["ref"], exaggeration=ex, cfg_weight=cfg)
    w = ta.functional.resample(w, m.sr, 44100)
    ta.save(f["salida"], w, 44100)
    print(f"{i + 1}/{len(job['frases'])} {w.shape[-1] / 44100:.1f}s en {time.time() - t:.0f}s", flush=True)
