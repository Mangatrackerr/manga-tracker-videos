# Lote del 01/01/2027 (tarea diaria automática): el anuncio en estilo `real` A RITMO (seguir_viendo).
# Es el estilo `real` del lote 30k (la app a pantalla completa, zooms, círculo y texto cinético) + lo del "edit a ritmo" del lote 30n:
# música rápida (lofi32), golpe de zoom en cada pulso y los cambios de encuadre SECOS justo en los pulsos.
# Los otros 5 vídeos del lote van en v3d2_videos.py (retro VHS: anime_90s, retomar_abandonado, lista_recomendar; 3d a ritmo: amigo_perfil, despedida_2026).
# Uso: python3 pipeline/satira/lote_2027-01-01o.py [chk]
import sys, os, math
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("lote30k", os.path.join(HERE, "lote_2026-12-30k.py")); K30 = _ilu.module_from_spec(_sp); _sp.loader.exec_module(K30)
from animado import *
import lofi as _lofi


def beat_punch(im, gt, bpm, amt=0.035):
    # igual que en v3d2.py: golpe de zoom en cada pulso (más fuerte al empezar el compás)
    b = 60.0 / bpm; n = int(gt / b); dt = gt - n * b; k = (1.0 if n % 4 == 0 else 0.55) * math.exp(-dt / 0.11)
    if k < 0.02: return im
    z = 1 + amt * k; w, h = im.size; nw, nh = int(w * z), int(h * z)
    big_ = im.resize((nw, nh), Image.BILINEAR); x0, y0 = (nw - w) // 2, (nh - h) // 2
    return big_.crop((x0, y0, x0 + w, y0 + h))
R_real, R_fin, marca, OUT = K30.R_real, K30.R_fin, K30.marca, K30.OUT
LOTE = "2027-01-01o"
INICIO = (20.0, 20.1); BUSCAR = (36.0, 39.0); ANADIR_EP = (15.0, 15.1)
MUS = "lofi32"; BPM = _lofi.TRACKS[MUS]["bpm"]; BT = 60.0 / BPM; VOICE = "st4"

LINES = [
    ("¿Vuelves a tu anime… y tienes que *buscarlo otra vez*?", "¿Vuelves a tu anime… y tienes que buscarlo, otra vez?"),
    ("Entre mil portadas… ¿y *por qué episodio* ibas?", "Entre mil portadas… ¿y por qué episodio ibas?"),
    ("En *Manga Tracker*, nada más abrir… lo tienes en *Seguir viendo*.", "En Manga Tráquer, nada más abrir… lo tienes en Seguir viendo."),
    ("Con *el episodio* por el que vas… un toque, y a seguir.", "Con el episodio por el que vas… un toque, y a seguir."),
    ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store."),
]
EXTRA = [0, 0, 0, 0, 1.6]


def starts():
    """inicio global de cada escena (mismo cálculo que engine_satira.render) para poner los golpes en los pulsos reales de la música"""
    wd = os.path.abspath(os.path.join(HERE, "..", "build", LOTE)); os.makedirs(wd, exist_ok=True)
    t, out = 0.0, []
    for i, (_, say) in enumerate(LINES):
        d = M.tts(say, VOICE, f"{wd}/plan{i}.wav"); out.append(t); t += (0.12 if i == 0 else 0.05) + d + ES.GAP + EXTRA[i]
    return out


S0 = starts()


def snap(gt): return round(gt / BT) * BT


def ritmo(prim, si, punch=True):
    draw, sfx = prim
    def d2(T, d, o):
        im = draw(T, d, o)
        return beat_punch(im, S0[si] + T, BPM, 0.045) if punch else im
    return d2, sfx


def beats_local(si, n):
    """los n primeros pulsos dentro de la escena si (en tiempo local)"""
    b0 = math.ceil(S0[si] / BT) * BT - S0[si]
    return [b0 + k * BT for k in range(n)]


b0, b1, b2, b3 = (beats_local(i, 24) for i in range(4))
SCENES = [
    # 0) buscando otra vez: la pantalla de Buscar con la rejilla de portadas, encuadres que saltan en los pulsos
    ([0], marca(ritmo(R_real(*BUSCAR, [(0.0, 0.5, 0.45, 1.5), (b0[3] - 0.01, 0.5, 0.45, 1.5), (b0[3], 0.3, 0.55, 2.0), (b0[6] - 0.01, 0.3, 0.6, 2.0), (b0[6], 0.7, 0.5, 1.7), (9, 0.7, 0.55, 1.8)],
            words=[(-0.12, "¿OTRA VEZ|BUSCANDO?", YEL)], mode="fit"), 0)), 0),
    # 1) ¿por qué episodio ibas? (portadas a saltos + EP. ?)
    ([1], marca(ritmo(R_real(*BUSCAR, [(0.0, 0.25, 0.35, 2.2), (b1[2] - 0.01, 0.25, 0.35, 2.2), (b1[2], 0.75, 0.5, 2.2), (b1[4] - 0.01, 0.75, 0.5, 2.2), (b1[4], 0.5, 0.7, 1.9), (9, 0.5, 0.72, 2.0)],
            words=[(q(0, 0.05), "MIL PORTADAS", WHITE), (q(0, 0.45), "¿EP. ?", YEL)], mode="still"), 1)), 0),
    # 2) Inicio → Seguir viendo (zoom a la fila en el pulso)
    ([2], marca(ritmo(R_real(*INICIO, [(0.0, 0.5, 0.5, 1.05), (b2[3] - 0.01, 0.5, 0.45, 1.1), (b2[3], 0.28, 0.22, 2.1), (9, 0.27, 0.23, 2.25)],
            words=[(q(0, 0.05), "NADA MÁS|ABRIR", WHITE), (q(0, 0.6), "¡AHÍ ESTÁ!", YEL)], callout=(0.2, 0.15, "SEGUIR VIENDO", q(0, 0.6)), mode="still"), 2)), 0),
    # 3) el episodio por el que vas + toque
    ([3], marca(ritmo(R_real(*INICIO, [(0.0, 0.3, 0.3, 2.3), (b3[3] - 0.01, 0.3, 0.32, 2.3), (b3[3], 0.2, 0.36, 2.9), (9, 0.2, 0.37, 3.0)],
            words=[(q(0, 0.05), "TU EPISODIO", YEL), (q(0, 0.6), "UN TOQUE", WHITE)], callout=(0.12, 0.39, "EP. 7", q(0, 0.2)), tap=(0.17, 0.27, q(0, 0.6)), mode="still"), 3)), 0),
    ([4], R_fin(20.05), 1.6),
]

if __name__ == "__main__":
    chk = "chk" in sys.argv[1:]
    n = f"{LOTE}_seguir_viendo_chica"
    if chk:
        print(ES.render(n, VOICE, MUS, LINES, SCENES, OUT, frames=[(si, T) for si in range(len(SCENES)) for T in (0.1, 1.2, 2.6)]), flush=True)
    else:
        print(ES.render(n, VOICE, MUS, LINES, SCENES, OUT), flush=True)
