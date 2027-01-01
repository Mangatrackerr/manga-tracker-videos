# Motor 3D v2 (30/12/2026, Xavi en directo: "fondo 3D y personajes 3D", imitar las animaciones que están de moda).
# Igual que v3d.py (three.js en Chromium headless + capa 2D del motor de siempre) pero:
#  - voz por vídeo (st5 / st0 / st4), nombre de archivo y lote por vídeo;
#  - personajes CHIBI 3D con sombreado toon y contorno (v3d/chibi.js);
#  - reglas de publicidad de AUTOMATIZACION.md (regla C): sello marca() en todas las escenas, la app en mitad (escena "app"),
#    pregunta corta (escena "preg") y cierre "fin" (logo grande + MANGA TRACKER + GRATIS EN PLAY STORE) con la voz de la marca.
# Guiones en v3d2_videos.py; escenas en v3d/scene_<nombre>.js.
# Uso:  python3 pipeline/satira/v3d2.py <nombre> voz      → voz + build/v3d/<nombre>/timeline.json
#       node pipeline/satira/v3d/render.js <nombre> [desde hasta paso]
#       python3 pipeline/satira/v3d2.py <nombre> chk|render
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
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
from v3d2_videos import VIDEOS
FPS3 = 30
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))

_tts = M.tts
def _cached(text, voice, fn):
    c = os.path.abspath(os.path.join(HERE, "..", "build", "v3d", "vcache")); os.makedirs(c, exist_ok=True)
    c += "/" + hashlib.md5((voice + "|" + text).encode()).hexdigest()[:12] + ".wav"
    if not os.path.exists(c): _tts(text, voice, c)
    shutil.copy(c, fn); return sf.info(c).duration
M.tts = _cached
TAIL = {"preg": 0.3, "fin": 1.6}
import lofi as _lofi


def bpm_of(v): return _lofi.TRACKS[v["music"]]["bpm"] if v.get("ritmo") else None


def beat_punch(im, gt, bpm, amt=0.035):
    # "edit a ritmo" (lote 2026-12-30n): golpe de zoom en cada pulso de la música (más fuerte al empezar el compás)
    b = 60.0 / bpm; n = int(gt / b); dt = gt - n * b; k = (1.0 if n % 4 == 0 else 0.55) * math.exp(-dt / 0.11)
    if k < 0.02: return im
    z = 1 + amt * k; w, h = im.size; nw, nh = int(w * z), int(h * z)
    big_ = im.resize((nw, nh), Image.BILINEAR); x0, y0 = (nw - w) // 2, (nh - h) // 2
    return big_.crop((x0, y0, x0 + w, y0 + h))


_RETRO = {}


def retro_fx(im, gt, full=True):
    """estilo RETRO 90s / VHS (lote 2027-01-01o, lo que se viraliza: anime de los 90 con grano, colores cálidos y cinta VHS):
    gradación cálida con negros levantados, aberración cromática, líneas de barrido, grano, banda de tracking que baja, viñeta y OSD de vídeo."""
    import numpy as np
    if "vig" not in _RETRO:
        yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); r = np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H / 2) / (H * 0.62)) ** 2)
        _RETRO["vig"] = np.clip(1.15 - 0.55 * r ** 2, 0.45, 1.0)[..., None]
        sl = np.ones((H, 1, 1), np.float32); sl[::4] = 0.86; sl[1::4] = 0.93; _RETRO["scan"] = sl
    a = np.asarray(im.convert("RGB")).astype(np.float32)
    rng = np.random.default_rng(int(gt * 30) + 7)
    if full:
        a = a * np.array([1.04, 0.98, 0.86], np.float32) + np.array([18, 10, 14], np.float32)          # cálido, negros levantados
        m = a.mean(axis=2, keepdims=True); a = m + (a - m) * 0.88                                       # algo menos saturado (cinta)
        a[:, 5:, 0] = a[:, :-5, 0]; a[:, :-5, 2] = a[:, 5:, 2]                                           # aberración cromática
        a *= _RETRO["vig"]
        ty = int((gt * 260) % (H + 300)) - 150                                                          # banda de tracking
        if 0 < ty < H - 40:
            band = slice(ty, ty + 36); sh = int(10 + 8 * math.sin(gt * 17))
            a[band] = np.roll(a[band], sh, axis=1) * 1.08 + 12
    a *= _RETRO["scan"]
    a += rng.normal(0, 9 if full else 5, (H // 2, W // 2, 1)).repeat(2, 0).repeat(2, 1)                  # grano
    out = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8)).convert("RGBA")
    if full:
        blink = (gt % 1.0) < 0.6
        if blink: ImageDraw.Draw(out).polygon([(70, 95), (70, 145), (112, 120)], fill=(235, 235, 235), outline=(20, 20, 20))
        paste_c(out, text_img("PLAY", MB, 52, fill=(235, 235, 235), stroke=3), 200, 122, 1.0)
        paste_c(out, text_img("ENE. 01 1997", MB, 46, fill=(235, 235, 235), stroke=3), W - 230, 122, 1.0)
    return out


def marca_over(im):
    paste_c(im, LOGO.resize((110, 110), Image.LANCZOS), W - 95, 1800, 1.0)
    paste_c(im, pill("MANGA TRACKER", 38, fg=WHITE, bg=PUR), W - 270, 1800, 1.0)


class V3:
    def __init__(self, name):
        self.name = name; self.v = VIDEOS[name]; self.B = os.path.abspath(os.path.join(HERE, "..", "build", "v3d", name)); os.makedirs(self.B, exist_ok=True)
        self.lines = self.v["lines"]; self.voice = self.v["voice"]; self.FR = {}
        self.extra = [TAIL.get(s["k"], 0) for s in self.v["scenes"]]; self.bpm = bpm_of(self.v)

    def plan(self):
        dur = [M.tts(say, self.voice, f"{self.B}/tmp.wav") for _, say in self.lines]
        t = 0.0; sc = []
        for si, d_ in enumerate(dur):
            s0 = t; ls = s0 + (0.12 if si == 0 else 0.05); d = ls - s0 + d_ + ES.GAP + self.extra[si]
            sc.append(dict(s0=s0, d=d, line=ls, ldur=d_)); t += d
        self.SC, self.total = sc, t; return sc, t

    def frame(self, gt):
        i = max(0, int(round(gt * FPS3)))
        while i > 0 and not os.path.exists(f"{self.B}/frames/{i:05d}.jpg"): i -= 1
        if i not in self.FR:
            if len(self.FR) > 6: self.FR.clear()
            self.FR[i] = Image.open(f"{self.B}/frames/{i:05d}.jpg").convert("RGBA")
        return self.FR[i].copy()

    @staticmethod
    def _t(spec, o):
        return at(q(0, float(spec[1:])), o) if isinstance(spec, str) else spec

    def overlay(self, items):
        def f(im, T, d, o):
            for it in items:
                k = it[0]
                if k == "big":
                    _, txt, y, size, t = it[:5]; t = self._t(t, o)
                    if T >= t: paste_c(im, big(txt, size, YEL, (110, 40, 0)), W / 2, y, pop(T, t, 0.25), rot=it[5] if len(it) > 5 else 0)
                elif k == "pill":
                    _, txt, y, t = it[:4]; t = self._t(t, o); bg = it[4] if len(it) > 4 else WHITE; fg = it[5] if len(it) > 5 else DARK
                    if T >= t: paste_c(im, pill(txt, 70, fg=fg, bg=bg), W / 2, y, pop(T, t, 0.3), rot=-3 if int(y) % 2 else 3)
                elif k == "stamp":
                    _, txt, y, t, col = it[:5]; t = self._t(t, o); u = T - t
                    if u >= 0: paste_c(im, stamp(txt, col, it[5] if len(it) > 5 else 100), W / 2, y, 1 + 1.2 * (1 - ease_out(u / 0.18)), clamp(u / 0.08), rot=-6)
                elif k == "count":
                    _, fmt, a, b, y, size, t0, t1 = it[:8]; t0 = self._t(t0, o); t1 = self._t(t1, o)
                    if T >= t0:
                        kk = clamp((T - t0) / max(0.01, t1 - t0)); n = a + (b - a) * (kk * kk * (3 - 2 * kk))
                        paste_c(im, big(fmt.format(f"{n:.0f}"), size, YEL, (110, 40, 0)), W / 2, y, pop(T, t0, 0.2))
        return f

    def s3(self, si, over=None, sfx=(), sello=True):
        def draw(T, d, o):
            im = self.frame(self.SC[si]["s0"] + T)
            k3 = self.v["scenes"][si]["k"]
            if self.bpm and k3 == "3d": im = beat_punch(im, self.SC[si]["s0"] + T, self.bpm)
            if self.v.get("retro") and k3 == "3d": im = retro_fx(im, self.SC[si]["s0"] + T, True)
            if over: over(im, T, d, o)
            if self.v.get("retro") and k3 in ("app", "preg"): im = retro_fx(im, self.SC[si]["s0"] + T, False)
            if sello: marca_over(im)
            return im
        return draw, lambda d, o: list(sfx)

    def o_app(self, clip, mode, callouts):
        def f(im, T, d, o):
            bl = Image.blend(im.filter(ImageFilter.GaussianBlur(14)), Image.new("RGBA", im.size, (10, 6, 24, 255)), 0.4); im.paste(bl)
            cl = load_clip(*clip); fr = cl[min(len(cl) - 1, int(T / d * len(cl)))] if mode == "fit" else cl[0]
            k = ease_out(clamp(T / 0.5)); z = 0.95; ph = PHONE.copy(); ph.paste(fr, (40 + BZ, 40 + BZ), MASK); top = 430 + (1 - k) * 1600
            paste_c(im, ph, W / 2, top + ph.height * z / 2, z, rot=6 * (1 - k))
            for (fx_, fy_, label, tc) in callouts:
                p = pop(T, at(q(0, tc), o), 0.32)
                if p > 0:
                    sx = W / 2 - ph.width * z / 2 + (40 + BZ + fx_ * SCR_W) * z; sy = top + (40 + BZ + (fy_ - CROP) / (1 - CROP) * SCR_H) * z
                    dr = ImageDraw.Draw(im); R = 80 * min(p, 1.2); dr.ellipse((sx - R * 1.3, sy - R * 0.75, sx + R * 1.3, sy + R * 0.75), outline=YEL, width=9)
                    paste_c(im, pill(label, 56, fg=DARK, bg=YEL), clamp(sx + 40, 260, W - 260), sy - 140 if sy > 700 else sy + 140, p, rot=-4)
        return f

    def o_preg(self, qlines, sub):
        def f(im, T, d, o):
            bl = Image.blend(im.filter(ImageFilter.GaussianBlur(10)), Image.new("RGBA", im.size, (10, 6, 24, 255)), 0.35); im.paste(bl)
            size = 118 if max(len(l) for l in qlines) <= 16 else 100
            for i, l in enumerate(qlines):
                paste_c(im, big(l, size, YEL, (110, 40, 0)), W / 2, 560 + i * size * 1.1, pop(T, 0.08 + 0.1 * i, 0.3), rot=-2 + 3 * (i % 2))
            paste_c(im, pill(sub, 60, path=MB), W / 2, 560 + len(qlines) * size * 1.1 + 60, pop(T, 0.4, 0.3) * (1 + 0.04 * math.sin(T * 6)))
        return f

    def o_fin(self, sub="DESCÁRGALA GRATIS"):
        def f(im, T, d, o):
            bl = Image.blend(im.filter(ImageFilter.GaussianBlur(16)), Image.new("RGBA", im.size, (10, 6, 24, 255)), 0.45); im.paste(bl)
            g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((W / 2 - 300, 320, W / 2 + 300, 920), fill=(180, 120, 255, 90)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
            paste_c(im, LOGO.resize((380, 380), Image.LANCZOS), W / 2, 620, pop(T, 0.05, 0.35) * (1 + 0.03 * math.sin(T * 3)))
            paste_c(im, text_img("MANGA TRACKER", LG, 120, stroke=9, shadow=(0, 0, 0)), W / 2, 900, pop(T, 0.2))
            paste_c(im, text_img("GRATIS EN PLAY STORE", LG, 82, fill=YEL, stroke=8), W / 2, 1020, pop(T, 0.4))
            paste_c(im, pill(sub, 60, fg=DARK, bg=YEL), W / 2, 1150, pop(T, 0.6) * (1 + 0.05 * math.sin(T * 6)))
            paste_c(im, pill("ENLACE EN MI PERFIL", 52, path=MB), W / 2, 1270, pop(T, 0.8))
        return f

    def scenes(self):
        out = []
        for si, s in enumerate(self.v["scenes"]):
            k = s["k"]
            if k == "3d":
                out.append(([si], self.s3(si, self.overlay(s.get("over", [])), s.get("sfx", [(0.0, "boom", 0.9)] if si == 0 else [])), self.extra[si]))
            elif k == "app":
                out.append(([si], self.s3(si, self.o_app(s["clip"], s.get("mode", "fit"), s.get("callouts", [])), [(0.0, "whoosh2", 0.8), (0.4, "pop2", 1.0)]), self.extra[si]))
            elif k == "preg":
                out.append(([si], self.s3(si, self.o_preg(s["q"], s.get("sub", "TE LEO")), [(0.08, "pop", 0.7), (0.4, "pop2", 0.8)]), self.extra[si]))
            elif k == "fin":
                out.append(([si], self.s3(si, self.o_fin(), [(0.05, "boom", 0.7), (0.6, "pop2", 0.8)], sello=False), self.extra[si]))
        return out

    def file(self): return self.v["file"]


if __name__ == "__main__":
    name, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "render")
    V = V3(name); SC, TOTAL = V.plan()
    if mode == "voz":
        json.dump(dict(scenes=SC, total=TOTAL, fps=FPS3, bpm=V.bpm), open(f"{V.B}/timeline.json", "w"), indent=1)
        print(name, json.dumps([round(s["s0"], 2) for s in SC]), round(TOTAL, 2)); sys.exit()
    sc = V.scenes()
    if mode == "chk":
        print(ES.render(V.file(), V.voice, V.v["music"], V.lines, sc, OUT, frames=[(si, T) for si in range(len(sc)) for T in (0.0, 0.7, 2.0)]))
    else:
        print(ES.render(V.file(), V.voice, V.v["music"], V.lines, sc, OUT))
