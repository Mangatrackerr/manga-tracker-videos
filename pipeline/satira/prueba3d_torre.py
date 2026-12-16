# Prueba 3D (01/12/2026, pedida por Xavi): "La torre de tu manga" — escena 3D real (three.js renderizado con Chromium headless)
# + subtítulos, voz Supertonic st5, lo-fi y cierre con la app y "Gratis en Play Store".
# Pasos:  python3 pipeline/satira/prueba3d_torre.py voz      → genera la voz (cacheada) y build/torre3d/timeline.json
#         node pipeline/satira/torre3d/render.js             → fotogramas 3D en build/torre3d/frames/
#         python3 pipeline/satira/prueba3d_torre.py chk|render
import sys, os, json, math, hashlib, shutil
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, voz_viva
import soundfile as sf
voz_viva.patch(M)
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
B = os.path.abspath(os.path.join(HERE, "..", "build", "torre3d")); os.makedirs(B + "/vcache", exist_ok=True)
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
NAME = "prueba3d_torre_manga_chico"; VOICE = "st5"; MUSIC = "lofi3"; FPS3 = 30

# voz cacheada: el render final reutiliza exactamente las mismas tomas (y duraciones) con las que se animó la escena 3D
_tts = M.tts
def _cached(text, voice, fn):
    k = hashlib.md5((voice + "|" + text).encode()).hexdigest()[:12]; c = f"{B}/vcache/{k}.wav"
    if not os.path.exists(c): _tts(text, voice, c)
    shutil.copy(c, fn); return sf.info(c).duration
M.tts = _cached

LINES = [
    ("Apila todo el *manga* que has leído.", "Apila todo el manga… que has leído."),
    ("Cada tomo mide *centímetro y medio*, más o menos.", "Cada tomo mide centímetro y medio… más o menos."),
    ("*Cien tomos*… y ya te llega *a los hombros*.", "Cien tomos… y ya te llega a los hombros."),
    ("*Mil tomos*: quince metros. *Un edificio de cinco plantas*.", "Mil tomos: quince metros. Un edificio… de cinco plantas."),
    ("¿Y tú? ¿Sabes *cuántos llevas*?", "¿Y tú?… ¿Sabes cuántos llevas?"),
    ("En *Manga Tracker* lo ves en tu perfil: anime, manga, manhwa… *todo contado*.", "En Manga Tracker lo ves en tu perfil: anime, manga, manhwa… todo contado."),
    ("¿Cuántos tomos tendría tu torre? Di un número.", "¿Cuántos tomos tendría tu torre? Di un número.")]
EXTRA = [0, 0, 0, 0, 0, 0, 1.9]


def plan():
    """mismos tiempos que ES.render: una línea por escena"""
    dur = [M.tts(say, VOICE, f"{B}/tmp.wav") for _, say in LINES]
    t = 0.0; sc = []
    for si, d_ in enumerate(dur):
        s0 = t; ls = s0 + (0.12 if si == 0 else 0.05); d = ls - s0 + d_ + ES.GAP + EXTRA[si]
        sc.append(dict(s0=s0, d=d, line=ls, ldur=d_)); t += d
    return sc, t


FR = {}
def frame(gt):
    i = max(0, int(round(gt * FPS3)))
    while i >= 0 and not os.path.exists(f"{B}/frames/{i:05d}.jpg"): i -= 1
    if i not in FR:
        if len(FR) > 8: FR.clear()
        FR[i] = Image.open(f"{B}/frames/{i:05d}.jpg").convert("RGBA")
    return FR[i].copy()


def S3(si, over=None, sfx=()):
    """escena = fotograma 3D del instante global + capa 2D"""
    def draw(T, d, o):
        im = frame(SC[si]["s0"] + T)
        if over: over(im, T, d, o)
        return im
    return draw, lambda d, o: list(sfx)


def ruler(im, T, u, x=W / 2 + 260, y0=1010, y1=1260):
    """regla con la medida del tomo (aparece en u)"""
    k = ease_out(clamp(u / 0.35)); d = ImageDraw.Draw(im); yb = y0 + (y1 - y0) * (1 - k * 0 )
    d.line((x, y0, x, y0 + (y1 - y0) * k), fill=YEL, width=10)
    for yy in (y0, y0 + (y1 - y0) * k): d.line((x - 40, yy, x + 40, yy), fill=YEL, width=10)


def o_hook(im, T, d, o):
    paste_c(im, big("APILA TODO", 140, YEL, (110, 40, 0)), W / 2, 600, pop(T, -0.12, 0.25), rot=-3)
    paste_c(im, big("TU MANGA", 170, YEL, (110, 40, 0)), W / 2, 770, pop(T, 0.05, 0.25), rot=2)


def o_tomo(im, T, d, o):
    t1 = at(q(0, 0.35), o)
    if T > t1: paste_c(im, big("1,5 CM", 190, YEL, (110, 40, 0)), W / 2, 650, pop(T, t1, 0.25))


def o_cien(im, T, d, o):
    n = int(30 + 70 * ease_out(clamp(T / (at(q(0, 0.45), o)))))
    paste_c(im, big(f"{n} TOMOS", 150, YEL, (110, 40, 0)), W / 2, 620, 1.0)
    t1 = at(q(0, 0.5), o)
    if T > t1: paste_c(im, pill("1,5 METROS", 70, fg=DARK, bg=WHITE), W / 2, 790, pop(T, t1, 0.3), rot=-3)


def o_mil(im, T, d, o):
    k = clamp((T - 0.1) / (at(q(0, 0.42), o) - 0.1)); n = int(100 + 900 * (k * k * (3 - 2 * k)))
    paste_c(im, big(f"{n} TOMOS", 150, YEL, (110, 40, 0)), W / 2, 620, 1.0)
    t1 = at(q(0, 0.45), o)
    if T > t1: paste_c(im, pill("15 METROS", 72, fg=DARK, bg=WHITE), W / 2, 790, pop(T, t1, 0.3), rot=3)
    t2 = at(q(0, 0.7), o)
    if T > t2: paste_c(im, stamp("5 PLANTAS", GREEN, 100), W / 2, 990, 1 + 1.2 * (1 - ease_out((T - t2) / 0.18)), clamp((T - t2) / 0.08), rot=-6)


def o_tu(im, T, d, o):
    paste_c(im, big("¿Y TÚ?", 200, YEL, (110, 40, 0)), W / 2, 650, pop(T, 0.05, 0.25), rot=-4)
    t1 = at(q(0, 0.4), o)
    if T > t1: paste_c(im, pill("¿CUÁNTOS LLEVAS?", 72, fg=DARK, bg=WHITE), W / 2, 860, pop(T, t1, 0.3), rot=3)


PERFIL = (127.70, 127.80)
def o_app(im, T, d, o):
    """el móvil con el perfil de la app entra sobre la escena 3D (difuminada)"""
    bl = Image.blend(im.filter(ImageFilter.GaussianBlur(14)), Image.new("RGBA", im.size, (10, 6, 24, 255)), 0.4); im.paste(bl)
    clip = load_clip(*PERFIL); fr = clip[0]; k = ease_out(clamp(T / 0.5)); z = 0.95
    ph = PHONE.copy(); ph.paste(fr, (40 + BZ, 40 + BZ), MASK); top = 430 + (1 - k) * 1600
    rot = 6 * (1 - k)
    paste_c(im, ph, W / 2, top + ph.height * z / 2, z, rot=rot)
    for (fx_, fy_, label, tc) in ((0.22, 0.487, "EN TU LISTA", 0.42), (0.5, 0.60, "MANHWA", 0.72)):
        tcs = at(q(0, tc), o); p = pop(T, tcs, 0.32)
        if p > 0:
            sx = W / 2 - ph.width * z / 2 + (40 + BZ + fx_ * SCR_W) * z; sy = top + (40 + BZ + (fy_ - CROP) / (1 - CROP) * SCR_H) * z
            dr = ImageDraw.Draw(im); R = 80 * min(p, 1.2); dr.ellipse((sx - R * 1.3, sy - R * 0.75, sx + R * 1.3, sy + R * 0.75), outline=YEL, width=9)
            paste_c(im, pill(label, 56, fg=DARK, bg=YEL), clamp(sx + 40, 240, W - 230), sy - 140, p, rot=-4)


def o_fin(im, T, d, o):
    bl = Image.blend(im.filter(ImageFilter.GaussianBlur(10)), Image.new("RGBA", im.size, (10, 6, 24, 255)), 0.35); im.paste(bl)
    for i, l in enumerate(("¿CUÁNTOS TOMOS", "TENDRÍA TU TORRE?")):
        paste_c(im, big(l, 112, YEL, (110, 40, 0)), W / 2, 330 + i * 125, pop(T, 0.08 + 0.1 * i, 0.3), rot=-2 + 3 * (i % 2))
    paste_c(im, pill("DI UN NÚMERO 👇".replace(" 👇", ""), 64, path=MB), W / 2, 600, pop(T, 0.4, 0.3) * (1 + 0.04 * math.sin(T * 6)))
    tl = 1.2
    if T > tl:
        paste_c(im, LOGO.resize((330, 330), Image.LANCZOS), W / 2, 1040, pop(T, tl, 0.35))
        paste_c(im, big("MANGA TRACKER", 110, WHITE, (60, 20, 120)), W / 2, 1290, pop(T, tl + 0.12, 0.3))
        paste_c(im, pill("GRATIS EN PLAY STORE", 66, fg=DARK, bg=YEL), W / 2, 1440, pop(T, tl + 0.25, 0.3), rot=-2)
        paste_c(im, text_img("LINK EN MI PERFIL", MB, 50, fill=WHITE, stroke=4), W / 2, 1560, pop(T, tl + 0.4, 0.3))


if __name__ == "__main__":
    mode = sys.argv[1] if len(sys.argv) > 1 else "render"
    SC, TOTAL = plan()
    if mode == "voz":
        json.dump(dict(scenes=SC, total=TOTAL, fps=FPS3), open(f"{B}/timeline.json", "w"), indent=1)
        print(json.dumps([round(s["s0"], 2) for s in SC]), round(TOTAL, 2)); sys.exit()
    scenes = [([0], S3(0, o_hook, [(0.0, "boom", 0.9)]), 0), ([1], S3(1, o_tomo, [(0.1, "pop", 0.6)]), 0), ([2], S3(2, o_cien), 0),
              ([3], S3(3, o_mil, [(0.1, "whoosh2", 0.6)]), 0), ([4], S3(4, o_tu, [(0.05, "pop2", 0.8)]), 0),
              ([5], S3(5, o_app, [(0.0, "whoosh2", 0.8)]), 0), ([6], S3(6, o_fin, [(0.1, "pop", 0.7), (1.2, "pop2", 0.9)]), EXTRA[6])]
    if mode == "chk":
        print(ES.render(NAME, VOICE, MUSIC, LINES, scenes, OUT, frames=[(si, T) for si in range(len(scenes)) for T in (0.0, 0.6, 2.0)]))
    else:
        print(ES.render(NAME, VOICE, MUSIC, LINES, scenes, B))
