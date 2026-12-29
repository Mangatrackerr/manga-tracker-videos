# Lote del 30/12/2026 (tarea diaria automática, reglas A–F de AUTOMATIZACION.md): 3 ANUNCIOS PUROS de la app.
# Los 3 de gancho de este lote son los 4 del lote 2026-12-29i re-renderizados con marca() + A_fin2 (ver lote_2026-12-29i.py, bloque del 30/12).
# ESTILO NUEVO que se prueba aquí: "real" (perfil_otaku) = grabación de la app A PANTALLA COMPLETA, sin muñeco, con zooms suaves (Ken Burns)
# sobre la parte importante, círculo amarillo, texto cinético grande abajo y cierre R_fin sobre la propia app difuminada.
# Los otros dos, formato de anuncio 2d de referencia (lote 29j) con escenarios/personajes antiguos: habitacion + sara (en_pausa), libreria + kaede (antojo_filtros).
# Uso: python3 pipeline/satira/lote_2026-12-30k.py [chk] [tema ...]
import sys, os, math, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("lote29j", os.path.join(HERE, "lote_2026-12-29j.py")); J = _ilu.module_from_spec(_sp); _sp.loader.exec_module(J)
from animado import *
import animado as AN
from looks import LOOKS
punch, A_app2, marca, A_fin2, glow, _movil = J.punch, J.A_app2, J.marca, J.A_fin2, J.glow, J._movil
LOTE = "2026-12-30k"
OUT = J.OUT
O, PR, OR_ = J.O, J.PR, J.OR_
SRC = os.environ["SRC_VIDEO"]
MILISTA = (90.1, 92.6); ESTADOS = (129.45, 129.55); PERFIL_YO = (127.7, 127.8); MEDALLAS = (130.95, 131.05)
FILTROS = (26.6, 28.8); RESULTADOS = (33.0, 35.6)


# ---------- estilo "real": la app a pantalla completa ----------
RW = 1080
RH = int(round(1582 * (1 - CROP) * RW / 720 / 2) * 2)   # alto de la grabación escalada a 1080 de ancho (sin barra de estado)
_rc = {}


def real_clip(a, b):
    """fotogramas de la grabación a 1080 de ancho (caché de un solo clip para no gastar memoria)"""
    if (a, b) in _rc: return _rc[(a, b)]
    _rc.clear()
    cmd = ["ffmpeg", "-v", "error", "-ss", f"{a}", "-t", f"{max(0.05, b - a)}", "-i", SRC, "-vf",
           f"fps=30,crop=iw:ih*{1 - CROP}:0:ih*{CROP},scale={RW}:{RH}:flags=lanczos", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]
    raw = subprocess.run(cmd, capture_output=True, check=True).stdout; fs = RW * RH * 3
    _rc[(a, b)] = [Image.frombuffer("RGB", (RW, RH), raw[i * fs:(i + 1) * fs]) for i in range(max(1, len(raw) // fs))]
    return _rc[(a, b)]


def _ry(fy): return (fy - CROP) / (1 - CROP) * RH   # y en fracción de la grabación original → píxel de la grabación escalada


def _lerp_keys(keys, T):
    """keys = [(t, fx, fy, z)] → (fx, fy, z) suavizado"""
    if T <= keys[0][0]: return keys[0][1:]
    for (t0, *a), (t1, *b) in zip(keys, keys[1:]):
        if T <= t1:
            k = ease_out((T - t0) / max(1e-3, t1 - t0)) if t1 > t0 else 1
            k = k * k * (3 - 2 * k) if False else k
            return tuple(x + (y - x) * k for x, y in zip(a, b))
    return keys[-1][1:]


def _vista(fr, fx, fy, z):
    """recorte 1080x1920 (con zoom z) centrado en (fx, fy) de la grabación"""
    w, h = RW / z, H / z; cx = fx * RW; cy = _ry(fy)
    x0 = clamp(cx - w / 2, 0, RW - w) if w < RW else (RW - w) / 2; y0 = min(max(0, cy - h / 2), max(0, RH - h))
    return fr.crop((int(x0), int(y0), int(x0 + w), int(y0 + h))).resize((W, H), Image.BILINEAR).convert("RGBA"), (x0, y0, z)


GRAD = None


def _grad():
    global GRAD
    if GRAD is None:
        a = np.zeros((H, W), np.uint8); top = np.linspace(170, 0, 560); bot = np.linspace(0, 200, 760)
        a[:560] = top[:, None]; a[H - 760:] = bot[:, None]
        g = np.zeros((H, W, 4), np.uint8); g[..., 3] = a; GRAD = Image.fromarray(g, "RGBA")
    return GRAD


def R_real(a, b, keys, words=(), callout=None, mode="fit", tap=None):
    """la app a pantalla completa.
    keys: [(t, fx, fy, z)] zoom/encuadre (t en segundos o (línea, dt, f));
    words: [(t, texto, color)] texto cinético abajo (cada uno sustituye al anterior);
    callout: (fx, fy, etiqueta, t) en fracciones de la grabación original; tap: (fx, fy, t) dedo que toca."""
    def draw(T, d, o):
        clip = real_clip(a, b)
        fr = clip[min(len(clip) - 1, int(T / d * len(clip)))] if mode == "fit" else clip[0]
        ks = [(at(t, o), fx, fy, z) for (t, fx, fy, z) in keys]
        fx, fy, z = _lerp_keys(ks, T)
        im, (x0, y0, zz) = _vista(fr, fx, fy, z)
        im.alpha_composite(_grad())
        def scr(px, py): return ((px * RW - x0) * zz, (_ry(py) - y0) * zz)
        if callout:
            cfx, cfy, label, tc = callout; tc = at(tc, o); p = pop(T, tc, 0.32)
            if p > 0:
                sx, sy = scr(cfx, cfy); dr = ImageDraw.Draw(im); R = 120 * min(p, 1.2)
                dr.ellipse((sx - R * 1.4, sy - R * 0.8, sx + R * 1.4, sy + R * 0.8), outline=YEL, width=12)
                paste_c(im, pill(label, 70, fg=DARK, bg=YEL), clamp(sx, 300, W - 300), sy - 190 if sy > 700 else sy + 190, p, rot=-4)
        if tap:
            tfx, tfy, tt_ = tap; tt_ = at(tt_, o)
            if T >= tt_:
                sx, sy = scr(tfx, tfy); u = T - tt_; dr = ImageDraw.Draw(im)
                for k in range(2):
                    r = 30 + 160 * ((u * 1.4 + k * 0.5) % 1); al = int(220 * (1 - ((u * 1.4 + k * 0.5) % 1)))
                    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).ellipse((sx - r, sy - r, sx + r, sy + r), outline=(255, 255, 255, al), width=10); im.alpha_composite(ov)
        cur = None
        for (t, txt, col) in words:
            if T >= at(t, o): cur = (at(t, o), txt, col)
        if cur:
            t0, txt, col = cur; lines = txt.split("|")
            for i, l in enumerate(lines):
                paste_c(im, big(l, 150 if len(lines) == 1 else 128, col, (60, 20, 110)), W / 2, 1420 + i * 175 - (len(lines) - 1) * 85,
                        pop(T, t0 + 0.06 * i, 0.26), rot=(-3, 2)[i % 2])
        return im
    def sfx(d, o):
        s = [(0, "whoosh2", 0.7)]
        if callout: s.append((at(callout[3], o), "pop2", 1.1))
        for (t, _, _) in words: s.append((at(t, o), "pop", 0.6))
        return s
    return draw, sfx


def R_fin(a, sub="DESCÁRGALA GRATIS"):
    """cierre del estilo real: la app difuminada y oscura de fondo + logo grande + MANGA TRACKER + GRATIS EN PLAY STORE"""
    base = {}
    def draw(T, d, o):
        if "im" not in base:
            fr = real_clip(a, a + 0.1)[0]; v, _ = _vista(fr, 0.5, 0.5, 1.0)
            base["im"] = Image.alpha_composite(v.filter(ImageFilter.GaussianBlur(28)), Image.new("RGBA", (W, H), (10, 6, 24, 150)))
        im = base["im"].copy(); s = 1 + 0.02 * T
        im = im.resize((int(W * s), int(H * s))).crop((int(W * (s - 1) / 2), int(H * (s - 1) / 2), int(W * (s - 1) / 2) + W, int(H * (s - 1) / 2) + H))
        glow(im, W / 2, 700, 320, (180, 120, 255), 100, 60)
        paste_c(im, LOGO.resize((420, 420), Image.LANCZOS), W / 2, 700, pop(T, 0.05, 0.35) * (1 + 0.03 * math.sin(T * 3)))
        paste_c(im, text_img("MANGA TRACKER", LG, 128, stroke=9, shadow=(0, 0, 0)), W / 2, 1000, pop(T, 0.2))
        paste_c(im, text_img("GRATIS EN PLAY STORE", LG, 86, fill=YEL, stroke=8), W / 2, 1125, pop(T, 0.4))
        paste_c(im, pill(sub, 62, fg=DARK, bg=YEL), W / 2, 1260, pop(T, 0.6) * (1 + 0.05 * math.sin(T * 6)))
        paste_c(im, pill("ENLACE EN MI PERFIL", 54, path=MB), W / 2, 1385, pop(T, 0.8))
        return im
    return draw, lambda d, o: [(0.05, "boom", 0.7), (0.6, "pop2", 0.8)]


# ---------- props 2d ----------
def tele_pausa(im, T, u, x=740, y=1120):
    """tele con el icono de pausa enorme, telarañas en la esquina y polvo que cae"""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 300, y - 230, x + 300, y + 230), radius=36, fill=(40, 38, 52), outline=DARK, width=8)
    d.rounded_rectangle((x - 265, y - 195, x + 265, y + 195), radius=24, fill=(30, 40, 80))
    k = 1 + 0.04 * math.sin(T * 3)
    for sx in (-1, 1): d.rounded_rectangle((x + sx * 70 - 38 * k, y - 110 * k, x + sx * 70 + 38 * k, y + 110 * k), radius=14, fill=WHITE)
    cx, cy = x + 265, y - 195   # telaraña
    for ang in range(90, 181, 18):
        r = math.radians(ang); d.line((cx, cy, cx + 150 * math.cos(r), cy + 150 * math.sin(r)), fill=(220, 220, 230), width=3)
    for rr in (50, 95, 140):
        pts = [(cx + rr * math.cos(math.radians(a)), cy + rr * math.sin(math.radians(a))) for a in range(90, 181, 18)]
        d.line(pts, fill=(220, 220, 230), width=3)
    for i in range(14):
        px = x - 260 + (i * 97) % 520; py = y - 190 + ((u * 60 + i * 53) % 380)
        d.ellipse((px, py, px + 6, py + 6), fill=(200, 200, 210))
    if u > 0.5: paste_c(im, pill("EN PAUSA", 74, fg=WHITE, bg=RED), x, y + 300, pop(u, 0.5, 0.3), rot=-4)


def tarjetas_ep(im, T, u, x=760, y=1110):
    """tres tarjetas de animes en pausa con EP. ? que bailan"""
    cols = ((240, 120, 140), (120, 180, 240), (250, 200, 90))
    for i in range(3):
        p = pop(u, i * 0.3, 0.3)
        if p <= 0: continue
        c = Image.new("RGBA", (250, 340), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 250, 340), radius=24, fill=WHITE, outline=DARK, width=6)
        dc.rounded_rectangle((20, 20, 230, 190), radius=14, fill=cols[i])
        paste_c(c, text_img("EP. ?", LG, 66, fill=PUR), 125, 260, 1.0)
        paste_c(im, c, x - 250 + i * 250, y + 25 * math.sin(T * 2.4 + i), p, rot=(-8, 0, 8)[i])
    if u > 1.1: paste_c(im, pill("¿POR DÓNDE IBAS?", 72, fg=WHITE, bg=RED), x, y + 300, pop(u, 1.1, 0.3), rot=3)


def antojo(im, T, u, x=760, y=1080):
    """bocadillo de pensamiento con un portal isekai + una estrella de magia: 'ISEKAI + MAGIA'"""
    d = ImageDraw.Draw(im)
    for i, (dx, dy, r) in enumerate(((-300, 330, 22), (-250, 260, 34))):
        if u > i * 0.15: d.ellipse((x + dx - r, y + dy - r, x + dx + r, y + dy + r), fill=WHITE, outline=DARK, width=5)
    p = pop(u, 0.3, 0.35)
    if p <= 0: return
    c = Image.new("RGBA", (620, 440), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.ellipse((0, 0, 620, 440), fill=WHITE, outline=DARK, width=7)
    for k in range(7):   # portal en espiral
        rr = 120 - k * 16; a0 = T * 140 + k * 40
        dc.arc((170 - rr, 200 - rr, 170 + rr, 200 + rr), a0, a0 + 250, fill=(120 + k * 15, 80, 255), width=12)
    sx, sy = 450, 200; R1, R2 = 95, 40   # estrella de magia
    pts = [(sx + (R1 if j % 2 == 0 else R2) * math.cos(math.radians(-90 + j * 36 + T * 40)), sy + (R1 if j % 2 == 0 else R2) * math.sin(math.radians(-90 + j * 36 + T * 40))) for j in range(10)]
    dc.polygon(pts, fill=YEL, outline=DARK)
    paste_c(c, text_img("+", LG, 120, fill=DARK), 310, 200, 1.0)
    paste_c(im, c, x, y - 40, p)
    if u > 0.8: paste_c(im, pill("ISEKAI + MAGIA", 72, fg=DARK, bg=YEL), x, y + 260, pop(u, 0.8, 0.3), rot=-3)


def scroll_eterno(im, T, u, x=760, y=1130):
    """móvil con portadas que pasan a toda velocidad y un reloj que se dispara hasta 30 MIN"""
    d = ImageDraw.Draw(im); _movil(d, x, y, 230, 400, (30, 30, 40))
    off = (u * 900) % 210
    for r in range(-1, 5):
        for cc in range(3):
            cx = x - 140 + cc * 140; cy = y - 300 + r * 210 + off
            if cy < y - 360 or cy > y + 360: continue
            col = ((240, 120, 140), (120, 180, 240), (250, 200, 90), (150, 220, 160), (190, 150, 240))[(r * 3 + cc + int(u * 900 // 210)) % 5]
            d.rounded_rectangle((cx - 58, cy - 85, cx + 58, cy + 85), radius=10, fill=col)
    m = min(30, int(u * 14))
    paste_c(im, pill(f"{m} MIN", 80, fg=WHITE, bg=RED), x + 110, y - 470, 1.0 + 0.05 * math.sin(T * 8), rot=8)
    if u > 1.3: paste_c(im, pill("Y NADA", 78, fg=DARK, bg=YEL), x, y + 470, pop(u, 1.3, 0.3), rot=-4)


V = {}
# 1) ESTILO REAL (nuevo) — voz st5, ANUNCIO: el perfil de un otaku organizado (estadísticas, Mi Lista por estados y medallas)
V["01_perfil_otaku"] = (None, "st5", "lofi18", "anuncio", [
    ("Así es *el perfil* de un otaku *organizado*.", "Así es el perfil… de un otaku organizado."),
    ("Todo lo que has visto y leído… *contado solo*: anime, manga, manhwa…", "Todo lo que has visto y leído… contado solo: anime, manga, manjua…"),
    ("Tu lista por estados: *viendo*, *completado*, *en pausa*…", "Tu lista, por estados: viendo, completado, en pausa…"),
    ("Y además *ganas medallas* por todo lo que ves. Esto es *Manga Tracker*.", "Y además… ganas medallas, por todo lo que ves. Esto es Manga Tráquer."),
    ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")], [
    ([0], marca(punch(R_real(*PERFIL_YO, [(0.0, 0.5, 0.49, 1.9), (q(0, 0.5), 0.5, 0.45, 1.25), (q(0, 1.0), 0.5, 0.42, 1.05)],
            words=[(-0.12, "PERFIL|OTAKU", YEL), (q(0, 0.55), "ORGANIZADO", WHITE)], mode="still"), z0=1.2)), 0),
    ([1], marca(R_real(*PERFIL_YO, [(0.0, 0.5, 0.5, 1.05), (q(0, 0.4), 0.3, 0.55, 1.9), (q(0, 1.0), 0.55, 0.6, 1.9)],
            words=[(q(0, 0.05), "167|EN LISTA", WHITE), (q(0, 0.45), "100|COMPLETADOS", YEL)], callout=(0.73, 0.487, "COMPLETADOS", q(0, 0.45)), mode="still")), 0),
    ([2], marca(R_real(*ESTADOS, [(0.0, 0.5, 0.45, 1.1), (q(0, 0.5), 0.6, 0.47, 1.6), (q(0, 1.0), 0.6, 0.5, 1.7)],
            words=[(q(0, 0.05), "POR ESTADOS", YEL)], callout=(0.80, 0.452, "EN PAUSA", q(0, 0.6)), mode="still")), 0),
    ([3], marca(R_real(*MEDALLAS, [(0.0, 0.5, 0.35, 1.0), (q(0, 0.5), 0.5, 0.38, 1.5), (q(0, 1.0), 0.5, 0.4, 1.6)],
            words=[(q(0, 0.05), "MEDALLAS", YEL), (q(0, 0.55), "MANGA|TRACKER", WHITE)], callout=(0.875, 0.182, "10/12", q(0, 0.3)), mode="still")), 0),
    ([4], R_fin(127.75), 1.6)])

# 2) HABITACIÓN — Sara, voz st4, ANUNCIO: lo que tienes "en pausa" desde hace meses (estado En pausa + episodio exacto)
V["02_en_pausa"] = ("sara", "st4", "lofi19", "anuncio", [
    ("¿Cuántos animes tienes *en pausa*… desde hace meses?", "¿Cuántos animes tienes en pausa… desde hace meses?"),
    ("Los paraste *un momentito*… y ya ni sabes *en qué episodio* ibas.", "Los paraste un momentito… y ya ni sabes en qué episodio ibas."),
    ("En *Manga Tracker* los tienes todos juntos, *en pausa*… a la vista.", "En Manga Tráquer… los tienes todos juntos, en pausa… a la vista."),
    ("Y vuelves *justo al episodio* donde lo dejaste.", "Y vuelves… justo al episodio donde lo dejaste."),
    ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")], [
    ([0], marca(punch(A("habitacion", [K(0.0, "phone_stand", "shock"), K(0.8, "shock", "confused", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tele_pausa(im, T, u + 0.6, x=740, y=1130), front=True, t=0.0),
                   dict(k="big", txt="¿CUÁNTOS TIENES", y=540, size=120, t=-0.12), dict(k="big", txt="EN PAUSA?", y=700, size=150, t=0.05)]))), 0),
    ([1], marca(A("habitacion_alba", [K(0.0, "scratch", "confused"), K(q(0, 0.55), "shrug", "tired", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: tarjetas_ep(im, T, u, x=770, y=1110), t=0.05)], fx=[dict(k="qmarks", t=q(0, 0.2))])), 0),
    ([2], marca(A_app2(*ESTADOS, "habitacion", callout=(0.80, 0.452, "EN PAUSA", q(0, 0.35)), mode="still")), 0),
    ([3], marca(A_app2(*MILISTA, "habitacion_alba", callout=(0.09, 0.594, "EPISODIO", q(0, 0.3)))), 0),
    ([4], A_fin2("habitacion"), 1.6)])

# 3) LIBRERÍA — Kaede, voz st0, ANUNCIO: antojo muy concreto (isekai con magia) → filtros por género, temas y demografía
V["03_antojo_filtros"] = ("kaede", "st0", "lofi20", "anuncio", [
    ("¿Hoy te apetece *un isekai*… *con magia*?", "¿Hoy te apetece… un isekai… con magia?"),
    ("Y te pasas *media hora* buscando… *y nada*.", "Y te pasas media hora buscando… y nada."),
    ("En *Manga Tracker* lo filtras: *género*, temas, demografía…", "En Manga Tráquer… lo filtras: género, temas, demografía…"),
    ("…y te sale *justo lo que buscas*.", "y te sale… justo lo que buscas."),
    ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")], [
    ([0], marca(punch(A("libreria", [K(0.0, "scratch", "confused"), K(0.8, "finger_up", "happy", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: antojo(im, T, u + 0.5, x=740, y=1080), front=True, t=0.0),
                   dict(k="big", txt="¿UN ISEKAI", y=540, size=140, t=-0.12), dict(k="big", txt="CON MAGIA?", y=700, size=140, t=0.05)]))), 0),
    ([1], marca(A("libreria_noche", [K(0.0, "phone_stand", "tired"), K(q(0, 0.6), "shrug", "cry", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: scroll_eterno(im, T, u, x=770, y=1110), t=0.05)])), 0),
    ([2], marca(A_app2(*FILTROS, "libreria", callout=(0.32, 0.589, "GÉNEROS", q(0, 0.35)))), 0),
    ([3], marca(A_app2(*RESULTADOS, "libreria_noche")), 0),
    ([4], A_fin2("libreria"), 1.6)])

VOZ = lambda v: "chico" if v == "st5" else "chica"

if __name__ == "__main__":
    args = sys.argv[1:]; chk = "chk" in args
    names = [a for a in args if a != "chk"]
    for key, (look, voice, mus, tipo, lines, scenes) in V.items():
        tema = key[3:]
        if names and tema not in names and key not in names: continue
        if look: MO.set_look(**LOOKS[look])
        n = f"{LOTE}_{tema}_{VOZ(voice)}"
        if chk:
            print(ES.render(n, voice, mus, lines, scenes, OUT, frames=[(si, T) for si in range(len(scenes)) for T in ((0.0, 0.25, 1.4) if si == 0 else (0.1, 1.5))]), flush=True); continue
        if os.path.exists(f"{OUT}/{n}.mp4"): continue
        print(ES.render(n, voice, mus, lines, scenes, OUT), flush=True)
