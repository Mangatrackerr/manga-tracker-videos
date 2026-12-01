# Motor de los vídeos 3D (01/12/2026, a partir de la prueba "torre de tu manga" que le encantó a Xavi).
# Escena 3D (three.js en Chromium headless, v3d/scene_<nombre>.js) + capa 2D (textos, móvil con la app, cierre con logo y Play Store),
# voz Supertonic st5 (cacheada para que el 3D y el montaje usen la misma toma), subtítulos y lo-fi del motor de siempre.
# Uso:  python3 pipeline/satira/v3d.py <nombre> voz     → voz + build/v3d/<nombre>/timeline.json
#       node pipeline/satira/v3d/render.js <nombre>      → fotogramas 3D
#       python3 pipeline/satira/v3d.py <nombre> chk|render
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
M.SUBS += [("One Piece", "Wan Pis"), ("manhua", "manjúa")]
from v3d_videos import VIDEOS
FPS3 = 30; LOTE = "2026-12-01d3"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))

_tts = M.tts
def _cached(text, voice, fn):
    c = os.path.abspath(os.path.join(HERE, "..", "build", "v3d", "vcache")); os.makedirs(c, exist_ok=True)
    c += "/" + hashlib.md5((voice + "|" + text).encode()).hexdigest()[:12] + ".wav"
    if not os.path.exists(c): _tts(text, voice, c)
    shutil.copy(c, fn); return sf.info(c).duration
M.tts = _cached


class V3:
    def __init__(self, name):
        self.name = name; self.v = VIDEOS[name]; self.B = os.path.abspath(os.path.join(HERE, "..", "build", "v3d", name)); os.makedirs(self.B, exist_ok=True)
        self.lines = self.v["lines"]; self.extra = [0] * (len(self.lines) - 1) + [1.9]; self.FR = {}

    def plan(self):
        dur = [M.tts(say, "st5", f"{self.B}/tmp.wav") for _, say in self.lines]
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

    # ---- capa 2D genérica ----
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
                    _, txt, y, t = it[:4]; t = self._t(t, o); bg = it[4] if len(it) > 4 else WHITE
                    if T >= t: paste_c(im, pill(txt, 70, fg=DARK, bg=bg), W / 2, y, pop(T, t, 0.3), rot=-3 if int(y) % 2 else 3)
                elif k == "stamp":
                    _, txt, y, t, col = it[:5]; t = self._t(t, o); u = T - t
                    if u >= 0: paste_c(im, stamp(txt, col, it[5] if len(it) > 5 else 100), W / 2, y, 1 + 1.2 * (1 - ease_out(u / 0.18)), clamp(u / 0.08), rot=-6)
                elif k == "count":
                    _, fmt, a, b, y, size, t0, t1 = it[:8]; t0 = self._t(t0, o); t1 = self._t(t1, o); raw = len(it) > 8
                    if T >= t0:
                        kk = clamp((T - t0) / max(0.01, t1 - t0)); n = a + (b - a) * (kk * kk * (3 - 2 * kk))
                        paste_c(im, big(fmt.format(f"{n:.0f}" if raw else f"{n:,.0f}".replace(",", ".")), size, YEL, (110, 40, 0)), W / 2, y, pop(T, t0, 0.2))
        return f

    def s3(self, si, over=None, sfx=()):
        def draw(T, d, o):
            im = self.frame(self.SC[si]["s0"] + T)
            if over: over(im, T, d, o)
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

    def o_fin(self, qlines, sub):
        def f(im, T, d, o):
            bl = Image.blend(im.filter(ImageFilter.GaussianBlur(10)), Image.new("RGBA", im.size, (10, 6, 24, 255)), 0.35); im.paste(bl)
            size = 112 if max(len(l) for l in qlines) <= 17 else 96
            for i, l in enumerate(qlines):
                paste_c(im, big(l, size, YEL, (110, 40, 0)), W / 2, 330 + i * size * 1.1, pop(T, 0.08 + 0.1 * i, 0.3), rot=-2 + 3 * (i % 2))
            paste_c(im, pill(sub, 64, path=MB), W / 2, 330 + len(qlines) * size * 1.1 + 50, pop(T, 0.4, 0.3) * (1 + 0.04 * math.sin(T * 6)))
            tl = 1.2
            if T > tl:
                paste_c(im, LOGO.resize((330, 330), Image.LANCZOS), W / 2, 1040, pop(T, tl, 0.35))
                paste_c(im, big("MANGA TRACKER", 110, WHITE, (60, 20, 120)), W / 2, 1290, pop(T, tl + 0.12, 0.3))
                paste_c(im, pill("GRATIS EN PLAY STORE", 66, fg=DARK, bg=YEL), W / 2, 1440, pop(T, tl + 0.25, 0.3), rot=-2)
                paste_c(im, text_img("LINK EN MI PERFIL", MB, 50, fill=WHITE, stroke=4), W / 2, 1560, pop(T, tl + 0.4, 0.3))
        return f

    def scenes(self):
        v = self.v; n = len(self.lines); out = []
        for si in range(n - 2):
            out.append(([si], self.s3(si, self.overlay(v["over"][si]), v.get("sfx", {}).get(si, [(0.0, "boom", 0.9)] if si == 0 else [])), 0))
        out.append(([n - 2], self.s3(n - 2, self.o_app(*v["app"]), [(0.0, "whoosh2", 0.8)]), 0))
        out.append(([n - 1], self.s3(n - 1, self.o_fin(*v["fin"]), [(0.1, "pop", 0.7), (1.2, "pop2", 0.9)]), self.extra[-1]))
        return out

    def file(self): return f"{LOTE}_{self.name}_chico"


if __name__ == "__main__":
    name, mode = sys.argv[1], (sys.argv[2] if len(sys.argv) > 2 else "render")
    V = V3(name); SC, TOTAL = V.plan()
    if mode == "voz":
        json.dump(dict(scenes=SC, total=TOTAL, fps=FPS3), open(f"{V.B}/timeline.json", "w"), indent=1)
        print(name, json.dumps([round(s["s0"], 2) for s in SC]), round(TOTAL, 2)); sys.exit()
    sc = V.scenes()
    if mode == "chk":
        print(ES.render(V.file(), "st5", V.v["music"], V.lines, sc, OUT, frames=[(si, T) for si in range(len(sc)) for T in (0.0, 0.7, 2.0)]))
    else:
        print(ES.render(V.file(), "st5", V.v["music"], V.lines, sc, OUT))
