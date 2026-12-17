# Música original para los resúmenes (17/12/2026): una pista DISTINTA por vídeo, según el ambiente de la historia.
# Todo se sintetiza aquí desde cero (sin samples ni melodías de nadie) → sin copyright.
# Ambientes: "tension" (misterio/drama oscuro), "epica" (acción/batallas), "oscura_epica" (venganza, terror épico),
#            "drama" (romance/triste/emotivo), "ligera" (comedia, slice of life).
# Cada vídeo usa una semilla propia (derivada del nombre de la obra): cambian progresión, tono, tempo, instrumentos y melodía.
# Uso: python3 pipeline/comun/musica.py <ambiente> <semilla> <segundos> <salida.wav>
import os, sys, subprocess, numpy as np, soundfile as sf
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from lofi import SR, mf, lp, hp, ep, pad, kalimba, marimba, pluck, bass, kick, snare, hat

PROG = {   # progresiones (grados en semitonos desde la tónica; acorde = tónica + intervalos)
    "menor": [[0, 3, 7], [8, 12, 15], [5, 8, 12], [7, 11, 14]],        # i  VI  iv  V
    "menor2": [[0, 3, 7], [10, 14, 17], [8, 12, 15], [10, 14, 17]],    # i  VII VI  VII
    "menor3": [[0, 3, 7], [5, 8, 12], [8, 12, 15], [7, 10, 14]],       # i  iv  VI  v
    "epica": [[0, 3, 7], [8, 12, 15], [3, 7, 10], [10, 14, 17]],       # i  VI  III VII
    "mayor": [[0, 4, 7], [7, 11, 14], [9, 12, 16], [5, 9, 12]],        # I  V   vi  IV
    "mayor2": [[0, 4, 7], [5, 9, 12], [9, 12, 16], [7, 11, 14]],       # I  IV  vi  V
    "triste": [[9, 12, 16], [5, 9, 12], [0, 4, 7], [7, 11, 14]],       # vi IV  I   V
}
AMB = {
    "tension":      dict(bpm=(56, 66), progs=["menor", "menor3"], tonica=(40, 46), drums="latido", lead=["ep", "kalimba"], dens=0.18),
    "epica":        dict(bpm=(112, 128), progs=["epica", "menor2"], tonica=(38, 45), drums="epica", lead=["pluck", "ep"], dens=0.5),
    "oscura_epica": dict(bpm=(84, 96), progs=["menor", "menor2", "menor3"], tonica=(36, 41), drums="tambores", lead=["pluck", "ep"], dens=0.3),
    "drama":        dict(bpm=(66, 78), progs=["triste", "mayor2"], tonica=(43, 50), drums=None, lead=["ep", "kalimba"], dens=0.35),
    "ligera":       dict(bpm=(96, 112), progs=["mayor", "mayor2"], tonica=(45, 52), drums="ligera", lead=["marimba", "kalimba"], dens=0.5),
}
def saw_pad(f, d):   # "cuerdas" de sintetizador para lo épico
    t = np.arange(int(d * SR)) / SR; env = np.minimum(1, t / 0.25) * np.minimum(1, (d - t) / 0.4)
    y = sum(np.sin(2 * np.pi * f * h * (1 + dt) * t) / h for h in range(1, 7) for dt in (-0.003, 0.003)) / 6
    return env * lp(y, 2200)
def timbal(rng):     # tambor grave tipo taiko
    t = np.arange(int(0.6 * SR)) / SR; f = 70 * np.exp(-t * 6) + 45
    return (np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 7) + 0.25 * lp(rng.standard_normal(len(t)), 900) * np.exp(-t * 25))
def reverb(y, rng, seg=1.8, mezcla=0.25):
    n = int(seg * SR); ir = rng.standard_normal(n) * np.exp(-np.arange(n) / SR * 3.2); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 8
    w = np.fft.irfft(np.fft.rfft(y, len(y) + n) * np.fft.rfft(ir, len(y) + n))[:len(y)]
    return (1 - mezcla) * y + mezcla * w

def generar(ambiente, semilla, segundos, salida):
    a = AMB[ambiente]; rng = np.random.default_rng(semilla)
    bpm = rng.uniform(*a["bpm"]); beat = 60 / bpm; bar = 4 * beat
    prog = PROG[rng.choice(a["progs"])]; ton = int(rng.integers(*a["tonica"])); lead = rng.choice(a["lead"])
    if rng.random() < 0.4: prog = prog[2:] + prog[:2]                      # otra rotación de la progresión
    bars = int(segundos / bar) + 2; N = int(bars * bar * SR) + SR * 3
    mix = {k: np.zeros(N) for k in ("pad", "keys", "bass", "lead", "drums")}
    def add(k, y, t, g=1.0):
        i = int(t * SR); y = y[:max(0, N - i)]; mix[k][i:i + len(y)] += g * y
    escala = sorted({(ton + n) % 12 for c in prog for n in c})
    for b in range(bars):
        c = [ton + n for n in prog[b % len(prog)]]; t0 = b * bar
        intro = b < 2
        # colchón armónico
        for n in c:
            add("pad", (saw_pad if ambiente in ("epica", "oscura_epica") else pad)(mf(n + 12), bar * 1.02), t0, 0.35)
        add("bass", bass(mf(c[0] - 12), bar * 0.9 if ambiente in ("tension", "drama") else beat * 1.6), t0, 0.8)
        if ambiente in ("epica", "ligera") and not intro:
            add("bass", bass(mf(c[0] - 12), beat * 1.2), t0 + beat * 2, 0.6)
        # arpegio / ostinato
        paso = beat / 2 if ambiente in ("epica", "oscura_epica", "ligera") else beat
        notas = [c[0] + 12, c[1] + 12, c[2] + 12, c[1] + 24]
        for k in range(int(bar / paso)):
            if ambiente == "tension" and rng.random() < 0.45: continue
            n = notas[k % 4] if ambiente != "drama" else notas[(k * 3) % 4]
            v = {"ep": lambda f: ep(f, paso * 2.2, 0.5), "pluck": lambda f: pluck(f, 0.7), "kalimba": kalimba, "marimba": marimba}[lead](mf(n))
            add("keys", v, t0 + k * paso, 0.45 if not intro else 0.3)
        # melodía (a partir del compás 4) sobre la escala
        if b >= 4:
            for k in range(8):
                if rng.random() < a["dens"]:
                    n = 60 + int(rng.choice(escala)) + (12 if ambiente == "ligera" and rng.random() < 0.3 else 0)
                    v = (kalimba if lead in ("kalimba", "marimba") else (lambda f: ep(f, beat * 1.5, 0.6)))(mf(n))
                    add("lead", v, t0 + k * beat / 2, 0.25)
        # percusión
        d = a["drums"]
        if d == "latido":
            add("drums", kick(), t0, 0.55); add("drums", kick(), t0 + beat * 0.35, 0.35)          # latido de corazón
        elif d == "epica" and not intro:
            for k in range(4): add("drums", kick(), t0 + k * beat, 0.8)
            add("drums", snare(rng), t0 + beat, 0.5); add("drums", snare(rng), t0 + 3 * beat, 0.5)
            for k in range(8): add("drums", hat(rng), t0 + k * beat / 2, 0.12)
            if b % 4 == 3: add("drums", timbal(rng), t0 + 3.5 * beat, 0.7)
        elif d == "tambores":
            add("drums", timbal(rng), t0, 0.9); add("drums", timbal(rng), t0 + beat * 2.5, 0.6)
            if not intro: add("drums", timbal(rng), t0 + beat * 3.25, 0.4)
        elif d == "ligera" and not intro:
            add("drums", kick(), t0, 0.6); add("drums", kick(), t0 + 2.5 * beat, 0.5)
            add("drums", snare(rng), t0 + beat, 0.35); add("drums", snare(rng), t0 + 3 * beat, 0.35)
            for k in range(8): add("drums", hat(rng), t0 + k * beat / 2 + (beat * 0.08 if k % 2 else 0), 0.12)
    y = (0.7 * lp(mix["pad"], 3000) + 0.8 * mix["bass"] + 0.75 * lp(mix["keys"], 4500) + 0.7 * lp(mix["lead"], 5000)
         + (0.6 if a["drums"] in ("epica", "tambores") else 0.45) * lp(mix["drums"], 7000))
    y = reverb(hp(y, 35), rng, mezcla=0.3 if ambiente in ("tension", "drama") else 0.18)[:int(segundos * SR) + SR]
    tmp = salida + ".tmp.wav"; sf.write(tmp, y / np.abs(y).max() * 0.8, SR)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", tmp, "-af", "loudnorm=I=-17:TP=-2", "-ar", "44100", salida], check=True); os.remove(tmp)
    return dict(ambiente=ambiente, bpm=round(bpm), tonica=ton, instrumento=str(lead))

if __name__ == "__main__":
    print(generar(sys.argv[1], int(sys.argv[2]), float(sys.argv[3]), sys.argv[4]))
