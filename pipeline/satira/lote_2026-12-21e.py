# Lote del 21/12/2026 (tarea diaria automática): lote de RESERVA de 4 vídeos "todo animado" porque no quedan capítulos 1 en Drive (AUTOMATIZACION.md, regla 4b).
# Cada vídeo con personaje, escenario, temática y animación distintos; gancho en el fotograma 0; una sola voz por tema (2 chico st5 + 2 chica st4/st0).
# 2 de contenido (dime un secundario / qué anime borrarías de tu memoria) + 2 con la app (una lista para cada estado de ánimo / tu manhwa secreto en una lista privada).
# Orden de la cola: secundario (c) → lista_animo (app) → borrar_memoria (c) → lectura_secreta (app).
# Escenarios nuevos: escenarios9.py. Personajes nuevos: looks.py (suzu, kazu, hayato, momiji).
# Uso: python3 pipeline/satira/lote_2026-12-21e.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios9 as EC9, voz_viva
from looks import LOOKS
EC9.instalar9(); voz_viva.patch(M)
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-21e"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
PERFIL_YO = (127.7, 127.8); LISTAS = (105.0, 107.4); MILISTA = (90.1, 92.6); FICHA = (13.5, 17.5)


# ---------- utilidades de escena (igual que en los lotes 10b y 14c) ----------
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


# ---------- props dibujados (lote 21e) ----------
def foco_secundario(im, T, u, x=800, y=1150):
    """dos siluetas: PROTA a la izquierda y SECUNDARIO a la derecha; el foco de luz se va del prota al secundario"""
    k = ease_out(clamp((u - 0.15) / 0.7)); fx_ = x - 200 + 400 * k
    ov = _ov(im); ImageDraw.Draw(ov).polygon([(fx_ - 40, 300), (fx_ + 40, 300), (fx_ + 220, y + 330), (fx_ - 220, y + 330)], fill=(255, 250, 200, 80)); im.alpha_composite(ov)
    d = ImageDraw.Draw(im)
    for i, (lab, c) in enumerate((("PROTA", (90, 90, 110)), ("SECUNDARIO", (40, 40, 56)))):
        cx = x - 200 + 400 * i; lit = (1 - k) if i == 0 else k; cc = tuple(int(v + (230 - v) * 0.35 * lit) for v in c)
        d.ellipse((cx - 70, y - 220, cx + 70, y - 80), fill=cc); d.rounded_rectangle((cx - 110, y - 70, cx + 110, y + 260), radius=60, fill=cc)
        paste_c(im, pill(lab, 46, fg=DARK, bg=YEL if i == 1 and k > 0.5 else (210, 210, 215)), cx, y + 320, 1.0, rot=-3 + 6 * i)
    if k > 0.9: star(d, x + 200 + 110, y - 240, 26 + 4 * math.sin(T * 3), (255, 230, 120))


def cronometro(im, T, u, x=800, y=1120):
    """cronómetro que solo llega a 5 minutos; alrededor el capítulo entero (barra) se llena de golpe con su cara"""
    d = ImageDraw.Draw(im); r = 230
    d.ellipse((x - r, y - r, x + r, y + r), fill=(250, 250, 250), outline=DARK, width=14); d.rectangle((x - 30, y - r - 60, x + 30, y - r), fill=DARK)
    v = min(1, u / 1.4); ang = -90 + 360 * v * (5 / 60)
    d.pieslice((x - r + 26, y - r + 26, x + r - 26, y + r - 26), -90, ang, fill=(255, 210, 90))
    d.line((x, y, x + (r - 40) * math.cos(math.radians(ang)), y + (r - 40) * math.sin(math.radians(ang))), fill=RED, width=12)
    paste_c(im, text_img(f"{int(5 * v)} MIN", LG, 84, fill=DARK), x, y + 100, 1.0)
    p = clamp((u - 1.0) / 0.5)
    if p > 0:
        d.rounded_rectangle((x - 300, y + 330, x + 300, y + 400), radius=30, outline=WHITE, width=8)
        d.rounded_rectangle((x - 290, y + 340, x - 290 + 580 * p, y + 390), radius=24, fill=YEL)
        paste_c(im, pill("TODO EL CAPÍTULO", 44, fg=DARK, bg=WHITE), x, y + 470, pop(u, 1.0, 0.3))


def barras_vs(im, T, u, x=730, y=1150):
    """tres barras HISTORIA / DISEÑO / FRASES: la del secundario (amarilla) gana siempre a la del prota (gris)"""
    d = ImageDraw.Draw(im); hw = 290; d.rounded_rectangle((x - hw, y - 360, x + hw, y + 330), radius=30, fill=(30, 30, 44, 255))
    paste_c(im, pill("PROTA", 36, fg=DARK, bg=(170, 170, 180)), x - 120, y - 300, 1.0); paste_c(im, pill("SECUNDARIO", 36, fg=DARK, bg=YEL), x + 110, y - 300, 1.0)
    for i, lab in enumerate(("HISTORIA", "DISEÑO", "FRASES")):
        yy = y - 170 + i * 175; p = ease_out(clamp((u - i * 0.35) / 0.5))
        paste_c(im, text_img(lab, LG, 56, fill=WHITE), x, yy - 40, 1.0)
        d.rounded_rectangle((x - 250, yy + 5, x - 250 + 230 * p, yy + 40), radius=16, fill=(170, 170, 180))
        d.rounded_rectangle((x - 250, yy + 50, x - 250 + 500 * p, yy + 85), radius=16, fill=YEL)


def olvidado(im, T, u, x=800, y=1150):
    """la silueta del secundario se va borrando (puntitos que se van volando) y queda una interrogación"""
    a = 1 - clamp((u - 0.2) / 1.2); ov = _ov(im); dd = ImageDraw.Draw(ov)
    dd.ellipse((x - 80, y - 260, x + 80, y - 100), fill=(40, 40, 56, int(255 * a))); dd.rounded_rectangle((x - 120, y - 90, x + 120, y + 260), radius=60, fill=(40, 40, 56, int(255 * a)))
    rnd = random.Random(5)
    for j in range(40):
        v = clamp((u - 0.2 - j * 0.02) / 1.0)
        if 0 < v < 1:
            px = x + rnd.uniform(-120, 120) + 500 * v; py = y + rnd.uniform(-250, 250) - 200 * v
            dd.rectangle((px - 10, py - 10, px + 10, py + 10), fill=(40, 40, 56, int(255 * (1 - v))))
    im.alpha_composite(ov)
    if u > 1.0: paste_c(im, text_img("?", LG, 300, fill=YEL, stroke=12), x, y, pop(u, 1.0, 0.35), rot=8 * math.sin(T * 1.5))


def carpetas_animo(im, T, u, x=800, y=1150):
    """tres carpetas/listas con caras (triste, risa, épica) que salen en abanico"""
    d = ImageDraw.Draw(im)
    for i, (lab, c, face) in enumerate((("PARA LLORAR", (90, 140, 230), 0), ("PARA REÍR", (250, 190, 60), 1), ("ÉPICAS", (230, 80, 80), 2))):
        p = pop(u, i * 0.3, 0.3)
        if p <= 0: continue
        cx = x - 240 + i * 240; cy = y - 40 * (1 if i == 1 else 0) + 8 * math.sin(T * 2 + i)
        fl = Image.new("RGBA", (260, 320), (0, 0, 0, 0)); df = ImageDraw.Draw(fl)
        df.rounded_rectangle((0, 30, 260, 320), radius=26, fill=c); df.rounded_rectangle((0, 0, 120, 60), radius=20, fill=c)
        df.ellipse((60, 90, 200, 230), fill=(255, 255, 255))
        df.ellipse((95, 130, 115, 150), fill=DARK); df.ellipse((145, 130, 165, 150), fill=DARK)
        if face == 0: df.arc((100, 175, 160, 215), 200, 340, fill=DARK, width=7); df.ellipse((88, 155, 100, 175), fill=(120, 190, 255))
        elif face == 1: df.chord((95, 160, 165, 215), 0, 180, fill=DARK)
        else: df.line((95, 120, 120, 132), fill=DARK, width=7); df.line((165, 120, 140, 132), fill=DARK, width=7); df.line((105, 190, 155, 190), fill=DARK, width=8)
        paste_c(im, fl, cx, cy, p * 0.85, rot=(-8, 0, 8)[i])
        paste_c(im, pill(lab, 34, fg=DARK, bg=WHITE), cx, cy + 190, p, rot=(-4, 0, 4)[i])


def nube_panuelos(im, T, u, x=820, y=1050):
    """nube gris con lluvia lenta y una caja de pañuelos de la que salen pañuelos"""
    d = ImageDraw.Draw(im); cy = y - 250 + 10 * math.sin(T * 1.2)
    for dx, dy, r in ((-140, 20, 110), (0, -30, 140), (150, 20, 110), (60, 50, 100), (-60, 50, 100)):
        d.ellipse((x + dx - r, cy + dy - r, x + dx + r, cy + dy + r), fill=(150, 160, 180))
    for j in range(10):
        v = (u * 0.9 + j / 10) % 1; rx = x - 200 + j * 44; ry = cy + 120 + 420 * v
        d.line((rx, ry, rx - 8, ry + 36), fill=(120, 180, 255), width=7)
    bx, by = x, y + 420; d.rounded_rectangle((bx - 170, by - 80, bx + 170, by + 80), radius=16, fill=(120, 200, 220)); d.ellipse((bx - 60, by - 100, bx + 60, by - 60), fill=(60, 120, 140))
    for j in range(3):
        v = clamp((u - j * 0.4) / 0.6)
        if v > 0:
            px = bx + (j - 1) * 120 * v; py = by - 100 - 260 * ease_out(v)
            d.polygon([(px - 50, py), (px + 50, py - 20), (px + 40, py + 70), (px - 40, py + 80)], fill=(252, 252, 255))


def medidor_animo(im, T, u, x=800, y=1150):
    """medidor de ánimo con aguja: de la cara triste (izquierda) a la cara que se ríe (derecha)"""
    d = ImageDraw.Draw(im); R = 280
    for i, c in enumerate(((90, 140, 230), (170, 170, 200), (250, 190, 60))):
        d.pieslice((x - R, y - R, x + R, y + R), 180 + i * 60, 240 + i * 60, fill=c)
    d.pieslice((x - R + 90, y - R + 90, x + R - 90, y + R - 90), 180, 360, fill=(40, 34, 30))
    k = ease_out(clamp((u - 0.2) / 1.0)); ang = math.radians(195 + 150 * k + 4 * math.sin(T * 3) * k)
    d.line((x, y, x + (R - 40) * math.cos(ang), y + (R - 40) * math.sin(ang)), fill=WHITE, width=16); d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=WHITE)
    paste_c(im, text_img(":(", LG, 80, fill=WHITE), x - R + 30, y + 80, 1.0); paste_c(im, text_img(":D", LG, 80, fill=WHITE), x + R - 30, y + 80, 1.0)
    if k > 0.95: paste_c(im, text_img("¡JAJA!", LG, 90, fill=YEL, stroke=7), x + 150, y - R - 60, pop(u, 1.2, 0.3), rot=-6)


def cerebro_borrar(im, T, u, x=800, y=1100):
    """cerebro rosa con una barra 'BORRANDO…' que se llena de 0 a 100 %"""
    d = ImageDraw.Draw(im); s = 1 + 0.03 * math.sin(T * 4)
    for dx, dy, r in ((-110, -40, 130), (100, -50, 130), (-60, 70, 120), (80, 70, 120), (0, -110, 110)):
        d.ellipse((x + dx * s - r, y + dy * s - r, x + dx * s + r, y + dy * s + r), fill=(250, 170, 190), outline=(210, 110, 140), width=8)
    for j in range(4): d.arc((x - 180 + j * 90, y - 120, x - 60 + j * 90, y + 20), 200, 340, fill=(210, 110, 140), width=8)
    d.line((x, y - 200, x, y + 180), fill=(210, 110, 140), width=8)
    p = ease_out(clamp((u - 0.15) / 1.4))
    d.rounded_rectangle((x - 290, y + 300, x + 290, y + 380), radius=30, fill=(30, 30, 44), outline=WHITE, width=6)
    d.rounded_rectangle((x - 276, y + 314, x - 276 + 552 * p, y + 366), radius=24, fill=(90, 220, 140))
    paste_c(im, text_img(f"BORRANDO… {int(100 * p)}%", LG, 60, fill=WHITE), x, y + 460, 1.0)


def tele_primera(im, T, u, x=800, y=1120):
    """tele que se enciende con un rectángulo de luz que se abre despacio y estrellas alrededor: 'como la primera vez'"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 330, y - 230, x + 330, y + 230), radius=30, fill=(40, 40, 50))
    d.line((x - 60, y - 230, x - 140, y - 360), fill=(40, 40, 50), width=10); d.line((x + 60, y - 230, x + 140, y - 360), fill=(40, 40, 50), width=10)
    p = ease_out(clamp(u / 0.6)); h = 360 * p
    d.rectangle((x - 290, y - max(4, h / 2), x + 290, y + max(4, h / 2)), fill=(200, 230, 255) if p > 0.2 else (255, 255, 255))
    if p > 0.6:
        g = _ov(im); ImageDraw.Draw(g).rectangle((x - 290, y - 180, x + 290, y + 180), fill=(255, 240, 180, int(80 + 30 * math.sin(T * 2)))); im.alpha_composite(g)
        paste_c(im, text_img("EPISODIO 1", LG, 90, fill=DARK), x, y, pop(u, 0.6, 0.3))
    for j in range(5):
        a = T * 0.8 + j * 1.26; star(d, x + 420 * math.cos(a), y + 300 * math.sin(a), 22, (255, 240, 150))


def sobre_spoiler(im, T, u, x=800, y=1150):
    """dos tarjetas boca abajo ('GIRO FINAL' y '¿QUIÉN MUERE?') con candado: no sabes nada"""
    d = ImageDraw.Draw(im)
    for i, lab in enumerate(("GIRO FINAL", "¿QUIÉN MUERE?")):
        p = pop(u, i * 0.45, 0.3)
        if p <= 0: continue
        cx = x - 175 + 350 * i; cy = y + 10 * math.sin(T * 1.5 + i)
        c = Image.new("RGBA", (340, 460), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 340, 460), radius=28, fill=(70, 60, 140)); dc.rounded_rectangle((18, 18, 322, 442), radius=20, outline=(250, 210, 90), width=6)
        dc.rounded_rectangle((120, 230, 220, 320), radius=12, fill=(250, 210, 90)); dc.arc((132, 170, 208, 260), 180, 360, fill=(250, 210, 90), width=14)
        dc.ellipse((160, 260, 180, 280), fill=(70, 60, 140))
        paste_c(im, c, cx, cy, p * 0.85, rot=(-6, 6)[i])
        paste_c(im, pill(lab, 38, fg=DARK, bg=WHITE), cx, cy + 250, p, rot=(-3, 3)[i])


def boton_reset(im, T, u, x=800, y=1150):
    """botón rojo gigante 'OTRA VEZ' que se pulsa, con flechas de rebobinar girando alrededor"""
    d = ImageDraw.Draw(im); press = 1 if 0.4 < u < 0.7 else 0
    for j in range(2):
        a0 = -T * 80 + j * 180; d.arc((x - 290, y - 290, x + 290, y + 290), a0, a0 + 120, fill=(255, 225, 90), width=18)
        a = math.radians(a0); ax, ay = x + 290 * math.cos(a), y + 290 * math.sin(a)
        d.polygon([(ax - 30, ay), (ax + 30, ay), (ax, ay + (40 if j == 0 else -40))], fill=(255, 225, 90))
    d.ellipse((x - 220, y - 120 + 40, x + 220, y + 160 + 40), fill=(120, 20, 30))
    top = y - 140 + 40 * press
    d.ellipse((x - 200, top - 20, x + 200, top + 200), fill=(230, 50, 60)); d.ellipse((x - 150, top, x + 60, top + 70), fill=(250, 120, 120))
    paste_c(im, text_img("OTRA VEZ", LG, 76, fill=WHITE, stroke=6), x, top + 100, 1.0)


def chist(im, T, u, x=820, y=1120):
    """dedo sobre los labios gigante con '¡SHHH!' que crece despacio"""
    d = ImageDraw.Draw(im); sk = (246, 210, 180)
    d.ellipse((x - 230, y - 230, x + 230, y + 230), fill=(255, 225, 200)); d.chord((x - 120, y + 20, x + 120, y + 140), 0, 180, fill=(210, 80, 90))
    d.rounded_rectangle((x - 30, y - 140, x + 30, y + 220), radius=30, fill=sk, outline=(200, 160, 130), width=5)
    p = pop(u, 0.2, 0.4); s = 1 + 0.05 * math.sin(T * 2)
    paste_c(im, text_img("¡SHHH!", LG, 130, fill=YEL, stroke=9), x, y + 330, p * s, rot=-7)


def brillo_minimo(im, T, u, x=800, y=1150):
    """barra de brillo con un sol que baja hasta el 1 %; la pantalla de al lado se oscurece"""
    d = ImageDraw.Draw(im); k = ease_out(clamp((u - 0.1) / 1.1)); lv = 1 - 0.99 * k
    d.rounded_rectangle((x - 300, y - 50, x + 300, y + 50), radius=50, fill=(60, 60, 70))
    d.rounded_rectangle((x - 290, y - 40, x - 290 + max(80, 580 * lv), y + 40), radius=40, fill=(250, 250, 250))
    sx = x - 290 + max(80, 580 * lv) - 40; d.ellipse((sx - 30, y - 30, sx + 30, y + 30), fill=(255, 210, 90))
    for j in range(8):
        a = j / 8 * 2 * math.pi; d.line((sx + 38 * math.cos(a), y + 38 * math.sin(a), sx + 52 * math.cos(a), y + 52 * math.sin(a)), fill=(255, 210, 90), width=6)
    c = int(40 + 200 * lv); d.rounded_rectangle((x - 150, y + 120, x + 150, y + 560), radius=30, fill=(20, 20, 26)); d.rounded_rectangle((x - 130, y + 140, x + 130, y + 540), radius=20, fill=(c, c, int(c * 1.05)))
    paste_c(im, text_img(f"{max(1, int(100 * lv))}%", LG, 110, fill=YEL, stroke=7), x, y - 170, 1.0)


def cambio_pantalla(im, T, u, x=820, y=1150):
    """móvil que da la vuelta: viñetas de manhwa → calculadora inocente; unos ojos asoman por el lado"""
    d = ImageDraw.Draw(im); f = clamp((u - 0.5) / 0.3); sx = abs(1 - 2 * f) if 0 < f < 1 else 1.0
    ph = Image.new("RGBA", (360, 680), (0, 0, 0, 0)); dp = ImageDraw.Draw(ph)
    dp.rounded_rectangle((0, 0, 360, 680), radius=40, fill=(20, 20, 26)); dp.rounded_rectangle((18, 30, 342, 650), radius=24, fill=(245, 245, 250))
    if f < 0.5:
        for j, c in enumerate(((250, 190, 200), (200, 170, 240), (250, 210, 220))): dp.rectangle((40, 50 + j * 200, 320, 230 + j * 200), fill=c); dp.ellipse((150, 100 + j * 200, 210, 160 + j * 200), fill=(220, 120, 160))
    else:
        dp.rectangle((40, 60, 320, 200), fill=(60, 70, 60));
        for r_ in range(4):
            for c_ in range(4): dp.rounded_rectangle((40 + c_ * 72, 230 + r_ * 100, 100 + c_ * 72, 310 + r_ * 100), radius=12, fill=(250, 160, 60) if c_ == 3 else (210, 210, 220))
    ph = ph.resize((max(4, int(360 * sx)), 680)); paste_c(im, ph, x, y, 1.0)
    if f >= 1: paste_c(im, text_img("0", LG, 100, fill=WHITE), x + 120, y - 210, 1.0); paste_c(im, pill("¿YO? NADA", 50, fg=DARK, bg=YEL), x, y + 420, pop(u, 0.9, 0.3), rot=-4)
    ex = x - 400 + 20 * math.sin(T * 2); ey = y - 260   # ojos que asoman por la izquierda
    for dx in (0, 70):
        d.ellipse((ex + dx - 28, ey - 34, ex + dx + 28, ey + 34), fill=WHITE, outline=DARK, width=5); d.ellipse((ex + dx - 4, ey - 12, ex + dx + 20, ey + 12), fill=DARK)


V = {}
# 1) PASILLO DE TAQUILLAS — Suzu, voz st4, CONTENIDO (dime un secundario que merecía su propia serie)
V["01_secundario"] = ("suzu", "st4", "lofi4", "contenido", [
    ("Ese *secundario* que merecía *su propia serie*.", "Ese secundario… que merecía su propia serie."),
    ("Sale *cinco minutos*… y se come el capítulo entero.", "Sale cinco minutos… y se come el capítulo entero."),
    ("Mejor *historia*, mejor *diseño*… y mejores frases que el prota.", "Mejor historia, mejor diseño… y mejores frases que el prota."),
    ("Y encima… el autor *se olvida* de él.", "Y encima… el autor se olvida de él."),
    ("Dime un secundario que merecía su propia serie.", "Dime… un secundario que merecía su propia serie.")], [
    ([0], punch(A("taquillas", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: foco_secundario(im, T, u + 0.35, x=740, y=1200), front=True, t=0.0),
                   dict(k="big", txt="ESE SECUNDARIO", y=540, size=130, t=-0.12), dict(k="big", txt="MERECÍA SU SERIE", y=700, size=120, t=0.05)])), 0),
    ([1], A("taquillas", [K(0.0, "finger_up", "proud", PR), K(q(0, 0.6), "shrug", "smug", O)], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: cronometro(im, T, u, x=730, y=1060), t=0.05)]), 0),
    ([2], A("taquillas_tarde", [K(0.0, "present", "happy", OR_), K(q(0, 0.55), "point_r", "wink", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: barras_vs(im, T, u, x=730, y=1130), t=0.05)], fx=[dict(k="stars", t=q(0, 0.75))]), 0),
    ([3], A("taquillas_tarde", [K(0.0, "stand", "neutral"), K(q(0, 0.45), "shock", "shock", O)], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: olvidado(im, T, u, x=820, y=1150), t=0.05),
                   dict(k="pill", txt="¿Y ÉL QUÉ?", y=640, x=720, bg=WHITE, t=q(0, 0.6), rot=-3)]), 0),
    ([4], A_preg2("DIME UN SECUNDARIO QUE MERECÍA SU SERIE", "taquillas", sub="TE LEO"), 1.4)])

# 2) CABAÑA CON CHIMENEA — Kazu, voz st5, APP (una lista para cada estado de ánimo: listas personalizadas)
V["02_lista_animo"] = ("kazu", "st5", "lofi6", "app", [
    ("Una *lista* para cada *estado de ánimo*.", "Una lista… para cada estado de ánimo."),
    ("¿Un día triste? Algo para *llorar a gusto*.", "¿Un día triste?… Algo para llorar a gusto."),
    ("¿Día de bajón? Una *comedia* que te salve.", "¿Día de bajón? Una comedia… que te salve."),
    ("En *Manga Tracker* creas *tus propias listas*… y cada serie va a la suya.", "En Manga Tracker creas tus propias listas… y cada serie va a la suya."),
    ("¿Qué pondrías en tu lista para llorar? Dímelo.", "¿Qué pondrías en tu lista para llorar? Dímelo.")], [
    ([0], punch(A("cabana", [K(0.0, "arms_up", "happy", O), K(0.7, "point_r", "proud", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: carpetas_animo(im, T, u + 0.6, x=730, y=1180), front=True, t=0.0),
                   dict(k="big", txt="UNA LISTA PARA", y=540, size=130, t=-0.12), dict(k="big", txt="CADA ÁNIMO", y=700, size=150, t=0.05)])), 0),
    ([1], A("cabana_noche", [K(0.0, "sit_wait", "tired"), K(q(0, 0.5), "sit", "tired")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: nube_panuelos(im, T, u, x=740, y=1000), t=0.05),
                   dict(k="pill", txt="A LLORAR", y=640, x=720, t=q(0, 0.6), rot=-3)]), 0),
    ([2], A("cabana", [K(0.0, "shrug", "tired", O), K(q(0, 0.55), "clap", "happy")], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: medidor_animo(im, T, u, x=730, y=1250), t=0.05)], fx=[dict(k="notes", t=q(0, 0.6))]), 0),
    ([3], A_app2(*FICHA, "cabana"), 0),
    ([4], A_preg2("¿QUÉ PONDRÍAS EN TU LISTA PARA LLORAR?", "cabana", sub="TE LEO", logo=True), 1.4)])

# 3) LABORATORIO — Hayato, voz st5, CONTENIDO (qué anime borrarías de tu memoria para verlo otra vez)
V["03_borrar_memoria"] = ("hayato", "st5", "lofi9", "contenido", [
    ("Si pudieras *borrar un anime* de tu memoria…", "Si pudieras… borrar un anime de tu memoria…"),
    ("…para verlo otra vez *como la primera vez*.", "…para verlo otra vez, como la primera vez."),
    ("Sin saber el *giro final*… sin saber *quién muere*.", "Sin saber el giro final… sin saber quién muere."),
    ("Volver a sentir *ese primer capítulo*… otra vez.", "Volver a sentir ese primer capítulo… otra vez."),
    ("¿Qué anime borrarías para verlo de nuevo? Dímelo.", "¿Qué anime borrarías… para verlo de nuevo? Dímelo.")], [
    ([0], punch(A("laboratorio", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: cerebro_borrar(im, T, u + 0.4, x=720, y=1100), front=True, t=0.0),
                   dict(k="big", txt="BORRA UN ANIME", y=540, size=135, t=-0.12), dict(k="big", txt="DE TU MEMORIA", y=700, size=135, t=0.05)])), 0),
    ([1], A("laboratorio", [K(0.0, "present", "happy", OR_), K(q(0, 0.6), "arms_up", "happy", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tele_primera(im, T, u, x=820, y=1120), t=0.05)], fx=[dict(k="sparkle", t=q(0, 0.5))]), 0),
    ([2], A("laboratorio_noche", [K(0.0, "scratch", "confused"), K(q(0, 0.5), "finger_up", "smug", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: sobre_spoiler(im, T, u, x=740, y=1150), t=0.05)], fx=[dict(k="qmarks", t=q(0, 0.2))]), 0),
    ([3], A("laboratorio_noche", [K(0.0, "point_r", "proud", PR), K(q(0, 0.55), "clap", "wink")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: boton_reset(im, T, u, x=730, y=1150), t=0.05),
                   dict(k="pill", txt="1ª VEZ", y=640, x=720, bg=WHITE, t=q(0, 0.6), rot=3)]), 0),
    ([4], A_preg2("¿QUÉ ANIME BORRARÍAS PARA VERLO DE NUEVO?", "laboratorio", sub="TE LEO"), 1.4)])

# 4) FUERTE DE MANTAS — Momiji, voz st0, APP (tu manhwa secreto: listas privadas)
V["04_lectura_secreta"] = ("momiji", "st0", "lofi12", "app", [
    ("Ese *manhwa* que lees… y *no le cuentas a nadie*.", "Ese manhwa que lees… y no le cuentas a nadie."),
    ("Lo lees a escondidas… con el *brillo al mínimo*.", "Lo lees a escondidas… con el brillo al mínimo."),
    ("Y si alguien se acerca… *cambias de pantalla*.", "Y si alguien se acerca… cambias de pantalla."),
    ("En *Manga Tracker* tus listas pueden ser *privadas*… y solo las ves tú.", "En Manga Tracker tus listas pueden ser privadas… y solo las ves tú."),
    ("Confiesa: ¿cuál es tu manhwa secreto?", "Confiesa… ¿cuál es tu manhwa secreto?")], [
    ([0], punch(A("fuerte", [K(0.0, "sit_phone", "smug"), K(0.9, "sit_phone", "happy")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: chist(im, T, u + 0.3, x=740, y=1180), front=True, t=0.0),
                   dict(k="big", txt="TU MANHWA", y=540, size=150, t=-0.12), dict(k="big", txt="SECRETO", y=700, size=160, t=0.05)])), 0),
    ([1], A("fuerte", [K(0.0, "sit_phone", "neutral"), K(q(0, 0.5), "sit_phone", "smug")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: brillo_minimo(im, T, u, x=720, y=1000), t=0.05)]), 0),
    ([2], A("fuerte_luz", [K(0.0, "shock", "shock", O), K(q(0, 0.55), "shrug", "smug", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: cambio_pantalla(im, T, u, x=840, y=1120), t=0.05)]), 0),
    ([3], A_app2(*LISTAS, "fuerte", callout=(0.40, 0.35, "PRIVADA", q(0, 0.45))), 0),
    ([4], A_preg2("CONFIESA: ¿CUÁL ES TU MANHWA SECRETO?", "fuerte", sub="TE LEO", logo=True), 1.4)])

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
