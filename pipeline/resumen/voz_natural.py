# Voz "natural" para los resúmenes (16/12/2026, feedback de Xavi: "que no suene robótica, no la proceses tanto,
# énfasis en las exclamaciones y duda en las preguntas").
# - Se genera FRASE ENTERA (cortando solo en . ! ?): los "…" quedan dentro y el modelo hace la pausa con la entonación seguida.
# - Sin igualar el volumen de cada trozo, sin ruido de habitación, sin retoque de tono.
# - Varias tomas y se elige según el tipo: "!" la más enérgica (volumen + variación de tono), "?" la que más sube al final,
#   frases con "…" la más calmada; siempre castigando las tomas de duración rara (palabras comidas o alargadas).
# - Énfasis por volumen: "!" +2,5 dB, "?" y dudas −1,5 dB (más íntimas), resto 0.
import re, numpy as np
import sys, os
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "comun"))
import voz_viva as VV

SPEED = {"!": 1.12, "?": 0.97, "…": 0.95, ".": 1.04}
GAIN_DB = {"!": 2.5, "?": -1.5, "…": -1.0, ".": 0.0}

def _energy(x):
    return float(np.sqrt(np.mean(x ** 2)) + 1e-9)

def frases(texto):
    return [p for p in re.split(r"(?<=[.!?])\s+", texto.strip()) if p]

def tipo(frase):
    f = frase.rstrip("»\"' ")
    if f.endswith("?"): return "?"
    if f.endswith("!"): return "!"
    if f.endswith("…") or "…" in f: return "…"
    return "."

def generar(texto, voz, takes=6, seed=0):
    """devuelve (audio float, sr) de UNA frase"""
    sid = int(voz[2:]); kind = tipo(texto)
    txt = texto.replace("…", "...").replace("«", "").replace("»", "")
    rng = np.random.default_rng(seed)
    cands = []
    for k in range(takes):
        x, sr = VV._gen(txt, sid, SPEED[kind] * (1 + 0.04 * (k - (takes - 1) / 2) / ((takes - 1) / 2)))
        f0, _ = VV._f0(x, sr); v = f0[f0 > 0]
        if len(v) < 20: continue
        lf = np.log(v); var = float(np.std(lf))
        if kind == "!":
            s = var + 4.0 * _energy(x) / (np.abs(x).max() + 1e-9)           # más fuerza y más altibajos
        elif kind == "?":
            n = len(lf); s = var + 2.5 * (np.median(lf[int(n * 0.8):]) - np.median(lf[:int(n * 0.6)]))   # que suba al final
        elif kind == "…":
            s = -abs(var - 0.12)                                              # calmada, sin exagerar
        else:
            s = -abs(var - 0.15)                                              # natural: ni plana ni cantarina
        cands.append([x, s, len(x)])
    md = np.median([c[2] for c in cands])
    best = max(cands, key=lambda c: c[1] - 3.0 * abs(c[2] / md - 1))[0]
    best = best / (np.abs(best).max() + 1e-9) * 0.7 * 10 ** (GAIN_DB[kind] / 20)
    return best, sr
