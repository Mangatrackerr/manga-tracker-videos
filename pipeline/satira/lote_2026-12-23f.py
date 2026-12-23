# Lote del 23/12/2026 (tarea diaria automática): lote de RESERVA de 4 vídeos "todo animado" porque no quedan capítulos 1 en Drive (AUTOMATIZACION.md, regla 4b).
# Cada vídeo con personaje, escenario, temática y animación distintos; gancho en el fotograma 0; una sola voz por tema (2 chico st5 + 2 chica st0/st4).
# 2 de contenido (explica tu anime a tu familia en Navidad / años esperando la segunda temporada) + 2 con la app (no juzgues por la portada: sinopsis y nota / cinco animes a la vez: Mi Lista con el episodio).
# Orden de la cola: familia_navidad (c) → portada (app) → segunda_temporada (c) → cinco_a_la_vez (app).
# Escenarios nuevos: escenarios10.py. Personajes nuevos: looks.py (noel, ayame, shiori, tetsu).
# Uso: python3 pipeline/satira/lote_2026-12-23f.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios10 as EC10, voz_viva
from looks import LOOKS
EC10.instalar10(); voz_viva.patch(M)
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-23f"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
PERFIL_YO = (127.7, 127.8); LISTAS = (105.0, 107.4); MILISTA = (90.1, 92.6); FICHA = (13.5, 17.5)


# ---------- utilidades de escena (igual que en los lotes 10b, 14c y 21e) ----------
def punch(scene, z0=1.15, dur=0.45, shake=16):
    """gancho visual: la primera escena entra con un golpe de cámara (zoom que se asienta + pequeña sacudida que se apaga)"""
    draw0, sfx0 = scene
    def draw(T, d, o):
        im = draw0(T, d, o)
        if T >= dur: return im
        k = ease_out(T / dur); z = z0 + (1 - z0) * k; a = shake * (1 - k)
        dx = a * math.sin(T * 47); dy = a * math.cos(T * 39)
        w_, h_ = int(W / z), int(H / z); x0 = int(W / 2 - w_ / 2 + dx); y0 = int(H * 0.45 - h_ * 0.45 + dy)
        x0 = max(0, min(W - w_, x0)); y0 = max(0, min(H - h_, y0))
        return im.crop((x0, y0, x0 + w_, y0 + h_)).resize((W, H), Image.BILINEAR)
    return draw, lambda d, o: [(0.0, "boom", 0.8)] + sfx0(d, o)


def _wrap(txt, n=15):
    out, cur = [], ""
    for w in txt.split():
        if cur and len(cur) + 1 + len(w) > n: out.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    if cur: out.append(cur)
    return out


def A_preg2(txt, bgname, sub="TE LEO EN COMENTARIOS", logo=False):
    """tarjeta final: la pregunta sobre el escenario del propio vídeo difuminado; en los de app, logo pequeño (sin 'Gratis en Play Store')"""
    tr = MO.Track([K(0.0, "present", "happy", OR_), K(0.55, "point_up_r", "wink", PR)])
    lines = _wrap(txt)
    def draw(T, d, o):
        im = AN.bg(bgname + ":blur", T); size = 118 if len(lines) <= 2 else (100 if len(lines) <= 4 else 88); y0 = 520
        for i, l in enumerate(lines):
            paste_c(im, big(l, size, YEL, (110, 40, 0)), W / 2, y0 + i * size * 1.08, pop(T, 0.08 + 0.1 * i, 0.3), rot=-3 + 2 * (i % 2))
        yb = y0 + len(lines) * size * 1.08 + 70
        paste_c(im, pill(sub, 56, path=MB), W / 2, yb, pop(T, 0.5, 0.3) * (1 + 0.04 * math.sin(T * 6)))
        if logo: paste_c(im, LOGO.resize((150, 150), Image.LANCZOS), W - 140, 1760, pop(T, 0.7, 0.3))
        put(im, T, o, tr, cx=W / 2 - 150, sc=0.7, foot=1900)
        return im
    return draw, lambda d, o: [(0.08, "pop", 0.7), (0.5, "pop2", 0.8)]


def A_app2(a, b, bgname, callout=None, mode="fit", pose_end="point_r"):
    """el móvil con la app sobre el escenario del vídeo (difuminado) y el personaje del vídeo señalándolo"""
    tr = MO.Track([K(0.0, "present", "proud", OR_), K(q(0, 0.5), pose_end, "wink", PR)])
    def draw(T, d, o):
        im = AN.bg(bgname + ":blur", T); clip = load_clip(a, b)
        fr = clip[min(len(clip) - 1, int(T / d * len(clip)))] if mode == "fit" else clip[0]; k = ease_out(T / 0.45); z = 0.9
        ph = PHONE.copy(); ph.paste(fr, (40 + BZ, 40 + BZ), MASK); top = 470 + (1 - k) * 1500; px = W / 2 + 150
        paste_c(im, ph, px, top + ph.height * z / 2, z)
        if callout:
            fx_, fy_, label, tc = callout; tc = at(tc, o); p = pop(T, tc, 0.32)
            if p > 0:
                sx = px - ph.width * z / 2 + (40 + BZ + fx_ * SCR_W) * z; sy = top + (40 + BZ + (fy_ - CROP) / (1 - CROP) * SCR_H) * z
                dr = ImageDraw.Draw(im); R = 95 * min(p, 1.2); dr.ellipse((sx - R * 1.3, sy - R * 0.75, sx + R * 1.3, sy + R * 0.75), outline=YEL, width=9)
                paste_c(im, pill(label, 62, fg=DARK, bg=YEL), clamp(sx + 60, 260, W - 230), sy + 150 if sy < 1500 else sy - 150, p, rot=5)
        put(im, T, o, tr, cx=200, sc=0.62, foot=1900)
        return im
    return draw, lambda d, o: [(0, "whoosh2", 0.8)] + ([(at(callout[3], o), "pop2", 1.2)] if callout else [])


def _ov(im): return Image.new("RGBA", im.size, (0, 0, 0, 0))


def glow(im, x, y, r, col, a=110, blur=40):
    g = _ov(im); ImageDraw.Draw(g).ellipse((x - r, y - r, x + r, y + r), fill=col + (a,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def _sh(c, k=0.75): return tuple(int(v * k) for v in c)


def chat(im, T, u, x=780, y=760, msgs=(), gap=1.1):
    """burbujas de chat que van apareciendo (0 = izquierda/blanco, 1 = derecha/verde)"""
    for i, (txt, side) in enumerate(msgs):
        p = pop(u, i * gap, 0.3)
        if p <= 0: continue
        paste_c(im, pill(txt, 68, fg=DARK, bg=(255, 255, 255) if side == 0 else (120, 220, 140)), x + (-40 if side == 0 else 40), y + i * 190, p, rot=-2 + 4 * side)




# ---------- props dibujados (lote 23f) ----------
def petardo(im, T, u, x=760, y=1120):
    """petardo navideño que se abre por la mitad con confeti y '¡PUM!'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.5)); gap = 160 * k
    for s in (-1, 1):
        cx = x + s * (130 + gap)
        d.rounded_rectangle((cx - 120, y - 55, cx + 120, y + 55), radius=26, fill=(220, 40, 60)); d.rectangle((cx - 40, y - 55, cx + 40, y + 55), fill=(250, 210, 80))
        d.polygon([(cx + s * 120, y - 55), (cx + s * 175, y - 85), (cx + s * 175, y + 85), (cx + s * 120, y + 55)], fill=(200, 30, 50))
    rnd = random.Random(12)
    for j in range(36):
        a = rnd.uniform(0, 2 * math.pi); sp = rnd.uniform(200, 520); v = clamp(u / 1.6)
        px = x + math.cos(a) * sp * ease_out(v); py = y + math.sin(a) * sp * ease_out(v) + 300 * v * v
        if v < 1: d.rectangle((px - 10, py - 6, px + 10, py + 6), fill=rnd.choice([(250, 210, 80), (90, 200, 120), (240, 80, 90), (120, 170, 250), (250, 250, 250)]))
    if k > 0.3: paste_c(im, text_img("¡PUM!", LG, 120, fill=YEL, stroke=8), x, y - 220, pop(u, 0.15, 0.3), rot=-6)


def palabras_espiral(im, T, u, x=760, y=1120):
    """reloj que corre de 0:00 a 10:00 mientras las palabras de la explicación giran a su alrededor (cada vez más)"""
    d = ImageDraw.Draw(im); r = 170; v = clamp(u / 1.8)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 250, 250), outline=DARK, width=12)
    ang = math.radians(-90 + 360 * 10 * v)
    d.line((x, y, x + (r - 40) * math.cos(ang), y + (r - 40) * math.sin(ang)), fill=RED, width=10); d.ellipse((x - 16, y - 16, x + 16, y + 16), fill=DARK)
    paste_c(im, pill(f"{int(10 * v)}:00 MIN", 52, fg=DARK, bg=YEL), x, y + r + 150, 1.0)
    for i, w in enumerate(("PODERES", "EL PASADO", "SU HERMANO", "EL TORNEO", "TRAICIÓN", "Y LUEGO…")):
        p = pop(u, 0.2 + i * 0.28, 0.3)
        if p <= 0: continue
        a = T * 0.9 + i * (2 * math.pi / 6); rr = 300 + 20 * math.sin(T * 2 + i)
        paste_c(im, pill(w, 40, fg=DARK, bg=WHITE), clamp(x + rr * math.cos(a), 230, 1000), y + rr * 0.9 * math.sin(a), p * 0.95, rot=8 * math.sin(a))


def abuelo_dormido(im, T, u, x=780, y=1180):
    """butacón con el abuelo dormido (ojos cerrados, cabeza que cae despacio) y zetas que suben"""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 230, y - 260, x + 230, y + 260), radius=60, fill=(120, 70, 110)); d.rounded_rectangle((x - 280, y - 40, x - 170, y + 280), radius=40, fill=(100, 56, 92))
    d.rounded_rectangle((x + 170, y - 40, x + 280, y + 280), radius=40, fill=(100, 56, 92)); d.rounded_rectangle((x - 170, y + 60, x + 170, y + 260), radius=30, fill=(140, 86, 128))
    nod = 18 * clamp((u - 0.3) / 0.8) + 4 * math.sin(T * 1.6); hx, hy = x, y - 120 + nod
    d.rounded_rectangle((x - 150, y - 40, x + 150, y + 140), radius=50, fill=(90, 110, 150))
    d.ellipse((hx - 95, hy - 110, hx + 95, hy + 80), fill=(240, 200, 170)); d.chord((hx - 100, hy - 120, hx + 100, hy + 10), 180, 360, fill=(225, 225, 230))
    d.arc((hx - 55, hy - 20, hx - 15, hy + 10), 0, 180, fill=DARK, width=6); d.arc((hx + 15, hy - 20, hx + 55, hy + 10), 0, 180, fill=DARK, width=6)
    d.ellipse((hx - 18, hy + 30, hx + 18, hy + 56), fill=(150, 70, 70)); d.rectangle((hx - 60, hy + 20, hx + 60, hy + 30), fill=(225, 225, 230))
    for j in range(3):
        v = (u * 0.6 + j / 3) % 1
        if u > 0.2: paste_c(im, text_img("Z", LG, 60 + 30 * j, fill=WHITE, stroke=5), hx + 140 + 120 * v, hy - 140 - 300 * v, 1.0 - 0.6 * v)


def portada_rasga(im, T, u, x=760, y=1120):
    """portada rosa con corazón que se rasga por la mitad y deja ver una oscura con '¡ENGAÑO!'"""
    d = ImageDraw.Draw(im); bw, bh = 400, 560
    d.rounded_rectangle((x - bw / 2, y - bh / 2, x + bw / 2, y + bh / 2), radius=20, fill=(30, 30, 50))
    for j in range(3): d.ellipse((x - 120 + j * 100, y - 40 + 30 * (j % 2), x - 80 + j * 100, y + 10 + 30 * (j % 2)), fill=(120, 180, 255))
    k = ease_out(clamp(u / 0.6)); off = 150 * k
    for s in (-1, 1):
        half = Image.new("RGBA", (bw // 2, bh), (0, 0, 0, 0)); dh = ImageDraw.Draw(half)
        dh.rounded_rectangle((0, 0, bw // 2 + 30, bh), radius=20, fill=(255, 170, 200)); heart(dh, bw // 2 if s == -1 else 0, bh * 0.42, 110, (240, 70, 120))
        for j in range(4): star(dh, 30 + j * 45, 60 + 30 * (j % 2), 12, (255, 255, 255))
        paste_c(im, half, x + s * (bw / 4 + off), y + 40 * k, 1.0, rot=s * 18 * k)
    if k > 0.5: paste_c(im, text_img("¡ENGAÑO!", LG, 110, fill=YEL, stroke=8), x, y + 360, pop(u, 0.35, 0.3), rot=-5)


def portada_drama(im, T, u, x=760, y=1120):
    """portada rosa y mona que se da la vuelta: por detrás, lágrimas y corazón roto: 'DRAMA'"""
    d = ImageDraw.Draw(im); f = clamp((u - 0.7) / 0.35); sx = abs(1 - 2 * f) if 0 < f < 1 else 1.0
    c = Image.new("RGBA", (400, 560), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    if f < 0.5:
        dc.rounded_rectangle((0, 0, 400, 560), radius=20, fill=(255, 180, 210)); heart(dc, 200, 240, 120, (240, 90, 140))
        for j in range(6): star(dc, 50 + j * 60, 470 + 20 * (j % 2), 14, (255, 255, 255))
    else:
        dc.rounded_rectangle((0, 0, 400, 560), radius=20, fill=(40, 50, 90)); heart(dc, 200, 240, 120, (150, 40, 60))
        dc.line([(200, 150), (170, 220), (225, 270), (185, 340)], fill=(40, 50, 90), width=16)
        for j in range(4): dc.ellipse((70 + j * 80, 420 + 25 * (j % 2), 100 + j * 80, 470 + 25 * (j % 2)), fill=(120, 190, 255))
    paste_c(im, c.resize((max(4, int(400 * sx)), 560)), x, y + 8 * math.sin(T * 1.5), 1.0)
    if f >= 1: paste_c(im, pill("DRAMA", 70, fg=WHITE, bg=(60, 80, 160)), x, y + 360, pop(u, 1.05, 0.3), rot=-4)
    else: paste_c(im, pill("MONÍSIMA", 56, fg=DARK, bg=(255, 220, 235)), x, y + 360, pop(u, 0.0, 0.3), rot=3)


def portada_seria(im, T, u, x=760, y=1120):
    """portada negra y seria con una espada que tiembla y de la que salen '¡JAJA!': 'COMEDIA'"""
    sh = 6 * math.sin(T * 22) * clamp((u - 0.5) / 0.3) * (1 - clamp((u - 1.2) / 0.3))
    c = Image.new("RGBA", (400, 560), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.rounded_rectangle((0, 0, 400, 560), radius=20, fill=(24, 24, 30)); dc.rounded_rectangle((16, 16, 384, 544), radius=14, outline=(160, 40, 40), width=6)
    dc.polygon([(195, 90), (205, 90), (215, 380), (185, 380)], fill=(210, 215, 225)); dc.rectangle((140, 380, 260, 400), fill=(180, 140, 60)); dc.rectangle((190, 400, 210, 470), fill=(120, 70, 40))
    paste_c(im, c, x + sh, y, 1.0)
    for i, (dx, dy, rt) in enumerate(((-240, -260, -12), (230, -200, 10), (-220, 160, 8), (240, 230, -8))):
        p = pop(u, 0.75 + i * 0.18, 0.3)
        if p > 0: paste_c(im, text_img("¡JAJA!", LG, 70, fill=YEL, stroke=6), clamp(x + dx, 200, 1000), y + dy, p, rot=rt + 4 * math.sin(T * 3 + i))
    if u > 1.2: paste_c(im, pill("COMEDIA", 64, fg=DARK, bg=YEL), x, y + 360, pop(u, 1.2, 0.3), rot=4)
    elif u > 0.0: paste_c(im, pill("SERIA", 56, fg=WHITE, bg=(60, 60, 70)), x, y + 360, pop(u, 0.0, 0.3), rot=-3)


def barco_t2(im, T, u, x=780, y=1050):
    """barco con la vela 'TEMPORADA 2' que se aleja hacia el horizonte (cada vez más pequeño)"""
    k = clamp(u / 2.4); s = 1.0 - 0.75 * ease_out(k); bx = x + 120 * k; by = y - 260 * ease_out(k) + 10 * math.sin(T * 2)
    b = Image.new("RGBA", (520, 560), (0, 0, 0, 0)); db = ImageDraw.Draw(b)
    db.polygon([(20, 400), (500, 400), (430, 500), (90, 500)], fill=(150, 70, 50)); db.rectangle((250, 40, 266, 400), fill=(90, 60, 40))
    db.polygon([(270, 60), (470, 360), (270, 360)], fill=(250, 250, 245)); db.polygon([(246, 90), (60, 360), (246, 360)], fill=(240, 240, 235))
    db.polygon([(266, 40), (340, 60), (266, 80)], fill=(230, 60, 60))
    paste_c(im, b, bx, by, s)
    paste_c(im, pill("TEMPORADA 2", int(54 * max(0.45, s)), fg=DARK, bg=YEL), bx, by + 300 * s, 1.0, rot=-3)
    d = ImageDraw.Draw(im)
    for j in range(4):   # estela
        v = (u * 0.8 + j / 4) % 1; d.arc((bx - 200 * s - 60 * v, by + 230 * s, bx + 200 * s + 60 * v, by + 300 * s + 30 * v), 20, 160, fill=(255, 255, 255), width=5)


def continuara(im, T, u, x=780, y=1110):
    """tele con 'CONTINUARÁ' y puntos que van saliendo; luego un bocadillo vacío: 'SILENCIO'"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 300, y - 230, x + 300, y + 200), radius=30, fill=(40, 40, 50))
    d.rectangle((x - 260, y - 195, x + 260, y + 165), fill=(20, 24, 40)); d.rectangle((x - 80, y + 200, x + 80, y + 240), fill=(40, 40, 50))
    n = min(3, int(u / 0.35)); paste_c(im, text_img("CONTINUARÁ" + "." * n, LG, 74, fill=WHITE), x, y - 15, pop(u, 0.0, 0.3))
    p = pop(u, 1.3, 0.35)
    if p > 0:
        paste_c(im, pill("… SILENCIO …", 60, fg=DARK, bg=WHITE), x, y + 360, p, rot=-3)
        for j in range(3): paste_c(im, text_img("?", LG, 70, fill=(200, 200, 220), stroke=5), x - 200 + j * 200, y - 330 - 20 * math.sin(T * 2 + j), p * 0.8)


def anios_esperando(im, T, u, x=780, y=1120):
    """cartel que va cambiando 1 AÑO → 2 AÑOS → 3 AÑOS, con telarañas que crecen en las esquinas"""
    d = ImageDraw.Draw(im); n = 1 + min(2, int(u / 0.95)); t0 = (n - 1) * 0.95
    d.rounded_rectangle((x - 260, y - 200, x + 260, y + 200), radius=30, fill=(250, 250, 245), outline=DARK, width=10)
    d.rectangle((x - 260, y - 200, x + 260, y - 110), fill=RED)
    for i in range(2): d.ellipse((x - 150 + i * 280, y - 230, x - 110 + i * 280, y - 180), fill=DARK)
    paste_c(im, text_img(f"{n} AÑO" + ("S" if n > 1 else ""), LG, 120, fill=DARK), x, y + 40, pop(u, t0, 0.3))
    w = clamp(u / 2.6)
    for cx, cy, sx, sy in ((x - 260, y - 200, 1, 1), (x + 260, y + 200, -1, -1)):
        for j in range(6):
            a = math.radians(j * 18); L = 200 * w
            d.line((cx, cy, cx + sx * L * math.cos(a), cy + sy * L * math.sin(a)), fill=(235, 235, 240), width=3)
        for r_ in (60, 110, 160):
            if r_ < 200 * w: d.arc((cx - r_, cy - r_, cx + r_, cy + r_), 0 if sx > 0 else 180, 90 if sx > 0 else 270, fill=(235, 235, 240), width=3)


def noticias_t2(im, T, u, x=780, y=1130):
    """móvil con las noticias de cada temporada (INVIERNO, PRIMAVERA, VERANO, OTOÑO): en todas, 'T2: NADA'"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 210, y - 380, x + 210, y + 380), radius=44, fill=(20, 20, 26)); d.rounded_rectangle((x - 190, y - 350, x + 190, y + 350), radius=28, fill=(240, 242, 248))
    for i, lab in enumerate(("INVIERNO", "PRIMAVERA", "VERANO", "OTOÑO")):
        p = pop(u, i * 0.4, 0.3)
        if p <= 0: continue
        cy = y - 270 + i * 175
        d.rounded_rectangle((x - 170, cy - 70, x + 170, cy + 70), radius=18, fill=(255, 255, 255), outline=(210, 210, 220), width=3)
        paste_c(im, text_img(lab, LG, 44, fill=DARK), x - 40, cy - 22, p)
        paste_c(im, text_img("T2: NADA", LG, 38, fill=RED), x - 40, cy + 28, p)
        d.line((x + 110, cy - 30, x + 150, cy + 10), fill=RED, width=10); d.line((x + 150, cy - 30, x + 110, cy + 10), fill=RED, width=10)


def malabares(im, T, u, x=760, y=900):
    """cinco pantallitas de colores (1–5) volando en arco de malabarista"""
    d = ImageDraw.Draw(im)
    for i in range(5):
        a = T * 2.4 + i * (2 * math.pi / 5); px = x + 230 * math.cos(a); py = y + 230 * math.sin(a) - 80 * abs(math.cos(a))
        c = [(240, 80, 90), (250, 190, 60), (90, 200, 120), (90, 150, 250), (190, 110, 230)][i]
        s = Image.new("RGBA", (180, 130), (0, 0, 0, 0)); ds = ImageDraw.Draw(s)
        ds.rounded_rectangle((0, 0, 180, 130), radius=18, fill=(30, 30, 40)); ds.rounded_rectangle((12, 12, 168, 118), radius=10, fill=c)
        paste_c(s, text_img(str(i + 1), LG, 70, fill=WHITE, stroke=5), 90, 65, 1.0)
        paste_c(im, s, clamp(px, 260, 900), py, 1.0, rot=15 * math.sin(a))


def semana_series(im, T, u, x=700, y=1130):
    """cinco tarjetas LUN..VIE, cada una con su serie (color); en el viernes, todo mezclado y un '?'"""
    d = ImageDraw.Draw(im)
    for i, (dia, c) in enumerate((("LUN", (240, 80, 90)), ("MAR", (250, 190, 60)), ("MIÉ", (90, 200, 120)), ("JUE", (90, 150, 250)), ("VIE", None))):
        p = pop(u, i * 0.3, 0.3)
        if p <= 0: continue
        cx = x - 235 + (i % 3) * 235 + (118 if i >= 3 else 0); cy = y - 170 + (i // 3) * 360
        cd = Image.new("RGBA", (220, 300), (0, 0, 0, 0)); dc = ImageDraw.Draw(cd)
        dc.rounded_rectangle((0, 0, 220, 300), radius=22, fill=(250, 250, 250)); dc.rectangle((0, 0, 220, 70), fill=(60, 60, 80))
        if c: dc.rounded_rectangle((25, 100, 195, 270), radius=16, fill=c)
        else:
            for j, cc in enumerate(((240, 80, 90), (250, 190, 60), (90, 200, 120), (90, 150, 250))): dc.rectangle((25 + j * 42, 100, 67 + j * 42, 270), fill=cc)
        paste_c(cd, text_img(dia, LG, 50, fill=WHITE), 110, 36, 1.0)
        if not c: paste_c(cd, text_img("?", LG, 140, fill=WHITE, stroke=8), 110, 185, 1.0)
        paste_c(im, cd, cx, cy, p * 0.9, rot=(-5, 3, -2, 4, -6)[i])


def mezcla(im, T, u, x=780, y=1150):
    """dos siluetas de colores distintos que se juntan y se funden en una sola: '¿DE CUÁL ERA?'"""
    k = ease_out(clamp((u - 0.2) / 0.9)); d = ImageDraw.Draw(im)
    for i, c in enumerate(((90, 150, 250), (240, 80, 90))):
        cx = x + (-230 + 230 * k) * (1 if i == 0 else -1); ov = _ov(im); do = ImageDraw.Draw(ov); a = 255 if k < 0.95 else 160
        do.ellipse((cx - 80, y - 270, cx + 80, y - 110), fill=c + (a,)); do.rounded_rectangle((cx - 120, y - 100, cx + 120, y + 250), radius=60, fill=c + (a,))
        im.alpha_composite(ov)
        if k < 0.6: paste_c(im, pill(("SERIE A", "SERIE B")[i], 42, fg=DARK, bg=WHITE), cx, y + 310, 1.0 - k)
    if k > 0.9:
        paste_c(im, text_img("?", LG, 220, fill=YEL, stroke=10), x, y - 60, pop(u, 1.0, 0.3), rot=6 * math.sin(T * 2))
        paste_c(im, pill("¿DE CUÁL ERA?", 58, fg=DARK, bg=YEL), x, y + 330, pop(u, 1.1, 0.3), rot=-4)


V = {}
# 1) COMEDOR DE NAVIDAD — Noel, voz st5, CONTENIDO (explica tu anime favorito a tu familia en una frase)
V["01_familia_navidad"] = ("noel", "st5", "lofi3", "contenido", [
    ("Explica tu *anime favorito*… a tu *familia*.", "Explica tu anime favorito… a tu familia."),
    ("Cena de Navidad… y tu tía pregunta: *¿y eso de qué va?*", "Cena de Navidad… y tu tía pregunta: ¿y eso, de qué va?"),
    ("Empiezas: *es un chico que…* y a los *diez minutos* sigues hablando.", "Empiezas: es un chico que… y a los diez minutos, sigues hablando."),
    ("Y tu abuelo… *se ha dormido*.", "Y tu abuelo… se ha dormido."),
    ("Explica tu anime favorito en una sola frase. Te leo.", "Explica tu anime favorito… en una sola frase. Te leo.")], [
    ([0], punch(A("comedor", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "happy", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: petardo(im, T, u + 0.25, x=740, y=1130), front=True, t=0.0),
                   dict(k="big", txt="EXPLICA TU ANIME", y=540, size=125, t=-0.12), dict(k="big", txt="A TU FAMILIA", y=700, size=140, t=0.05)])), 0),
    ([1], A("comedor", [K(0.0, "stand", "neutral"), K(q(0, 0.55), "scratch", "confused")], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: chat(im, T, u, x=730, y=900, msgs=(("¿Y ESO DE QUÉ VA?", 0), ("¿ES DE DIBUJOS?", 0)), gap=0.9), t=0.05)],
            fx=[dict(k="qmarks", t=q(0, 0.5))]), 0),
    ([2], A("comedor_velas", [K(0.0, "present", "happy", OR_), K(q(0, 0.5), "arms_up", "happy", O)], cx=230, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: palabras_espiral(im, T, u, x=740, y=1120), t=0.05)]), 0),
    ([3], A("comedor_velas", [K(0.0, "point_r", "smug", PR), K(q(0, 0.5), "shrug", "tired", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: abuelo_dormido(im, T, u, x=790, y=1200), t=0.05)]), 0),
    ([4], A_preg2("EXPLICA TU ANIME FAVORITO EN UNA FRASE", "comedor", sub="TE LEO"), 1.4)])

# 2) ESTUDIO DE FOTOS — Ayame, voz st0, APP (no juzgues un anime por su portada: sinopsis, nota y géneros en la ficha)
V["02_portada"] = ("ayame", "st0", "lofi8", "app", [
    ("No juzgues un anime *por su portada*.", "No juzgues un anime… por su portada."),
    ("Esa portada *rosa y monísima*… esconde un drama que *te destroza*.", "Esa portada rosa y monísima… esconde un drama que te destroza."),
    ("Y esa otra, *tan seria*… es *pura comedia*.", "Y esa otra, tan seria… es pura comedia."),
    ("En *Manga Tracker* miras la *sinopsis*, la *nota* y los *géneros*… antes de empezar.", "En Manga Tráquer… miras la sinopsis, la nota y los géneros… antes de empezar."),
    ("¿Qué anime te engañó con su portada? Dímelo.", "¿Qué anime te engañó con su portada? Dímelo.")], [
    ([0], punch(A("fotoestudio", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: portada_rasga(im, T, u + 0.3, x=740, y=1150), front=True, t=0.0),
                   dict(k="big", txt="NO JUZGUES", y=540, size=150, t=-0.12), dict(k="big", txt="POR LA PORTADA", y=700, size=125, t=0.05)])), 0),
    ([1], A("fotoestudio", [K(0.0, "present", "happy", OR_), K(q(0, 0.5), "shock", "shock", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: portada_drama(im, T, u, x=740, y=1110), t=0.05)]), 0),
    ([2], A("fotoestudio_oscuro", [K(0.0, "stand", "neutral"), K(q(0, 0.55), "clap", "happy")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: portada_seria(im, T, u, x=740, y=1110), t=0.05)]), 0),
    ([3], A_app2(97.3, 97.4, "fotoestudio", callout=(0.47, 0.316, "NOTA", q(0, 0.45)), mode="still"), 0),
    ([4], A_preg2("¿QUÉ ANIME TE ENGAÑÓ CON SU PORTADA?", "fotoestudio", sub="TE LEO", logo=True), 1.4)])

# 3) PUERTO AL ATARDECER — Shiori, voz st4, CONTENIDO (qué anime sigue sin segunda temporada)
V["03_segunda_temporada"] = ("shiori", "st4", "lofi15", "contenido", [
    ("Años esperando *la segunda temporada*.", "Años… esperando la segunda temporada."),
    ("La primera acaba *en lo mejor*… y luego, *silencio*.", "La primera acaba en lo mejor… y luego… silencio."),
    ("Pasa *un año*… *dos*… *tres*… y nada.", "Pasa un año… dos… tres… y nada."),
    ("Y tú *sigues ahí*… mirando las noticias *cada temporada*.", "Y tú sigues ahí… mirando las noticias cada temporada."),
    ("¿Qué anime sigue sin segunda temporada? Dímelo.", "¿Qué anime sigue sin segunda temporada? Dímelo.")], [
    ([0], punch(A("puerto", [K(0.0, "wave", "happy", O), K(0.8, "shock", "shock", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: barco_t2(im, T, u + 0.5, x=760, y=1080), front=False, t=0.0),
                   dict(k="big", txt="AÑOS ESPERANDO", y=540, size=130, t=-0.12), dict(k="big", txt="LA TEMPORADA 2", y=700, size=125, t=0.05)])), 0),
    ([1], A("puerto", [K(0.0, "point_r", "smug", PR), K(q(0, 0.55), "shrug", "tired", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: continuara(im, T, u, x=740, y=1080), t=0.05)]), 0),
    ([2], A("puerto_noche", [K(0.0, "sit_wait", "tired"), K(q(0, 0.6), "sit", "tired")], cx=260, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: anios_esperando(im, T, u, x=750, y=1080), t=0.05)]), 0),
    ([3], A("puerto_noche", [K(0.0, "phone_stand", "neutral"), K(q(0, 0.55), "phone_stand", "tired")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: noticias_t2(im, T, u, x=760, y=1100), t=0.05)]), 0),
    ([4], A_preg2("¿QUÉ ANIME SIGUE SIN SEGUNDA TEMPORADA?", "puerto", sub="TE LEO"), 1.4)])

# 4) CARPA DE CIRCO — Tetsu, voz st5, APP (cinco animes a la vez: Mi Lista con el episodio exacto de cada uno)
V["04_cinco_a_la_vez"] = ("tetsu", "st5", "lofi18", "app", [
    ("Ver *cinco animes*… a la vez.", "Ver cinco animes… a la vez."),
    ("El lunes uno, el martes otro… y el viernes *ya no sabes* quién es quién.", "El lunes uno, el martes otro… y el viernes, ya no sabes quién es quién."),
    ("¿Ese personaje… era de *esta serie* o *de la otra*?", "¿Ese personaje… era de esta serie, o de la otra?"),
    ("En *Manga Tracker* ves *todo lo que sigues*… y el *episodio exacto* de cada uno.", "En Manga Tracker ves todo lo que sigues… y el episodio exacto de cada uno."),
    ("¿Cuántas series sigues a la vez? Di el número.", "¿Cuántas series sigues a la vez? Di el número.")], [
    ([0], punch(A("circo", [K(0.0, "arms_up", "happy", O), K(0.8, "arms_up", "proud", O)], cx=260, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: malabares(im, T, u, x=700, y=1120), front=True, t=0.0),
                   dict(k="big", txt="CINCO ANIMES", y=540, size=145, t=-0.12), dict(k="big", txt="A LA VEZ", y=700, size=160, t=0.05)])), 0),
    ([1], A("circo", [K(0.0, "finger_up", "proud", PR), K(q(0, 0.6), "scratch", "confused")], cx=230, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: semana_series(im, T, u, x=700, y=1130), t=0.05)]), 0),
    ([2], A("circo_pista", [K(0.0, "scratch", "confused"), K(q(0, 0.6), "shock", "shock", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: mezcla(im, T, u, x=760, y=1150), t=0.05)], fx=[dict(k="qmarks", t=q(0, 0.3))]), 0),
    ([3], A_app2(*MILISTA, "circo", callout=(0.09, 0.594, "EPISODIO", q(0, 0.5))), 0),
    ([4], A_preg2("¿CUÁNTAS SERIES SIGUES A LA VEZ?", "circo", sub="DI EL NÚMERO", logo=True), 1.4)])

VOZ = lambda v: "chico" if v == "st5" else "chica"

if __name__ == "__main__":
    args = sys.argv[1:]; chk = "chk" in args
    names = [a for a in args if a != "chk"]
    for key, (look, voice, mus, tipo, lines, scenes) in V.items():
        tema = key[3:]
        if names and tema not in names and key not in names: continue
        MO.set_look(**LOOKS[look])
        n = f"{LOTE}_{tema}_{VOZ(voice)}"
        if chk:
            print(ES.render(n, voice, mus, lines, scenes, OUT, frames=[(si, T) for si in range(len(scenes)) for T in ((0.0, 0.25, 1.4) if si == 0 else (0.1, 1.5))]), flush=True); continue
        if os.path.exists(f"{OUT}/{n}.mp4"): continue
        print(ES.render(n, voice, mus, lines, scenes, OUT), flush=True)
