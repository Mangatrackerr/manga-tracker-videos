# Lote del 19/12/2026 (tarea diaria automática): lote de RESERVA de 4 vídeos "todo animado" porque no quedan capítulos 1 en Drive (AUTOMATIZACION.md, regla 4b).
# Cada vídeo con personaje, escenario, temática y animación distintos; gancho en el fotograma 0; una sola voz por tema (3 chico st5 + 1 chica st0).
# 2 de contenido (fórmula "openings": dime una pelea / dime una comida) + 2 con la app (solo un capítulo más a las 3 a. m. / propósito 2027: lo que tienes en pausa).
# Orden de la cola: pelea_respirar (c) → tres_de_la_manana (app) → comida_anime (c) → propositos_2027 (app).
# Escenarios nuevos: escenarios8.py. Personajes nuevos: looks.py (riku, sota, hotaru, taiga).
# Uso: python3 pipeline/satira/lote_2026-12-19d.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios8 as EC8, voz_viva
from looks import LOOKS
EC8.instalar8(); voz_viva.patch(M)
M.SUBS += [("onigiri", "oniguiri"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-19d"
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


# ---------- props dibujados (lote 19d) ----------
def choque(im, T, u, x=800, y=1100):
    """dos bolas de energía (azul y roja) que chocan en el centro: onda expansiva lenta y chispas"""
    k = ease_out(min(1, u / 0.35)); d = ImageDraw.Draw(im)
    xa = x - 520 + 440 * k; xb = x + 520 - 440 * k
    for xx, c in ((xa, (90, 170, 255)), (xb, (255, 90, 90))):
        glow(im, xx, y, 150, c, 130, 40); d.ellipse((xx - 80, y - 80, xx + 80, y + 80), fill=c); d.ellipse((xx - 40, y - 40, xx + 40, y + 40), fill=(255, 255, 255))
        for j in range(3): d.line((xx - (1 if xx < x else -1) * (120 + j * 60), y - 50 + j * 50, xx - (1 if xx < x else -1) * (240 + j * 90), y - 50 + j * 50), fill=c, width=10)
    if u > 0.35:
        v = min(1, (u - 0.35) / 0.9)
        for j in range(2):
            R = 120 + 380 * v + j * 70; ov = _ov(im); ImageDraw.Draw(ov).ellipse((x - R, y - R * 0.55, x + R, y + R * 0.55), outline=(255, 240, 180, int(220 * (1 - v))), width=12); im.alpha_composite(ov)
        for j in range(8):
            a = j / 8 * 2 * math.pi + 0.3; r = 120 + 140 * min(1, (u - 0.35) * 1.5); star(d, x + r * math.cos(a), y + r * math.sin(a) * 0.7, 18, (255, 230, 120))


def aire(im, T, u, x=830, y=1150):
    """medidor de AIRE que se vacía: la barra baja de azul a rojo (aguantas la respiración)"""
    d = ImageDraw.Draw(im); lv = 1 - 0.92 * ease_out(min(1, u / 1.6))
    d.rounded_rectangle((x - 120, y - 300, x + 120, y + 300), radius=40, outline=WHITE, width=14)
    c = (int(90 + 160 * (1 - lv)), int(170 * lv + 60), int(255 * lv + 60)); top = y + 280 - 560 * lv
    d.rounded_rectangle((x - 98, top, x + 98, y + 280), radius=28, fill=c)
    for j in range(3):   # burbujitas que suben
        v = (u * 0.8 + j / 3) % 1; bx = x - 50 + j * 50; by = y + 260 - v * (y + 260 - top)
        if by > top: d.ellipse((bx - 10, by - 10, bx + 10, by + 10), outline=(255, 255, 255), width=4)
    paste_c(im, pill("AIRE", 54, fg=DARK, bg=WHITE), x, y + 370)


def aplausos(im, T, u, x=820, y=1150):
    """'¡CLAP!' que van saliendo uno tras otro alrededor de una mano abierta"""
    d = ImageDraw.Draw(im); sk = (246, 210, 180); s = 1 + 0.08 * math.sin(T * 10)
    d.rounded_rectangle((x - 90 * s, y - 60, x + 90 * s, y + 160), radius=60, fill=sk)
    for j in range(4): d.rounded_rectangle((x - 85 + j * 45, y - 170, x - 50 + j * 45, y - 20), radius=18, fill=sk)
    d.rounded_rectangle((x + 80, y - 10, x + 160, y + 40), radius=22, fill=sk)
    for j, (dx, dy, r) in enumerate(((-260, -260, -12), (220, -300, 10), (-230, 180, 8), (240, 160, -6))):
        p = pop(u, j * 0.35, 0.25)
        if p > 0: paste_c(im, text_img("¡CLAP!", LG, 80, fill=YEL, stroke=7), x + dx, y + dy, p, rot=r)


def ko(im, T, u, x=800, y=1150):
    """cartel gigante 'K.O.' que cae y rebota, con rayos de fondo que giran despacio"""
    ov = _ov(im); dd = ImageDraw.Draw(ov)
    for j in range(12):
        a = j / 12 * 2 * math.pi + T * 0.4; dd.polygon([(x, y), (x + 700 * math.cos(a), y + 700 * math.sin(a)), (x + 700 * math.cos(a + 0.18), y + 700 * math.sin(a + 0.18))], fill=(255, 220, 90, 70))
    im.alpha_composite(ov)
    t = min(1, u / 0.3); b = 0 if t < 1 else 40 * math.exp(-(u - 0.3) * 6) * abs(math.sin((u - 0.3) * 14))
    yy = -300 + (y + 300) * t * t - b
    paste_c(im, text_img("K.O.", LG, 260, fill=(240, 60, 70), stroke=14), x, yy, 1.0, rot=-6)


def movil_manhwa(im, T, u, x=820, y=1150):
    """móvil en vertical con viñetas abstractas que bajan sin parar (scroll infinito) y luz azulada"""
    glow(im, x, y, 300, (120, 170, 255), 90, 60); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 190, y - 360, x + 190, y + 360), radius=44, fill=(20, 20, 26)); d.rounded_rectangle((x - 170, y - 330, x + 170, y + 330), radius=28, fill=(245, 245, 250))
    off = (u * 420) % 230
    for j in range(-1, 4):
        yy = y - 330 + j * 230 + off
        if yy > y + 330 or yy + 200 < y - 330: continue
        top_, bot_ = max(yy, y - 326), min(yy + 200, y + 326)
        if bot_ - top_ < 10: continue
        c = [(150, 190, 240), (250, 190, 160), (190, 230, 190), (220, 190, 240)][(j - int((u * 420) // 230)) % 4]
        d.rectangle((x - 150, top_, x + 150, bot_), fill=c)
        cy_ = yy + 100
        if top_ < cy_ - 30 and cy_ + 30 < bot_: d.ellipse((x - 30, cy_ - 30, x + 30, cy_ + 30), fill=_sh(c, 0.7))
    d.rounded_rectangle((x - 50, y - 350, x + 50, y - 336), radius=7, fill=(60, 60, 70))


def reloj_digital(im, T, u, x=800, y=1100, a=23 * 60 + 40, b=27 * 60):
    """despertador digital: los minutos corren de 23:40 a 03:00 y se queda parpadeando despacio"""
    d = ImageDraw.Draw(im); n = a + (b - a) * ease_out(min(1, u / 1.3)); hh, mm = divmod(int(n), 60); hh %= 24
    d.rounded_rectangle((x - 300, y - 150, x + 300, y + 150), radius=40, fill=(30, 26, 40)); d.rounded_rectangle((x - 260, y - 110, x + 260, y + 110), radius=20, fill=(10, 8, 14))
    al = 1.0 if u < 1.3 else 0.6 + 0.4 * (0.5 + 0.5 * math.cos((u - 1.3) * 3))
    col = (255, int(70 + 30 * al), int(70 + 30 * al)) if u >= 1.3 else (120, 255, 160)
    paste_c(im, text_img(f"{hh:02d}:{mm:02d}", LG, 170, fill=col), x, y + 8, 1.0)
    d.rectangle((x - 220, y + 150, x - 180, y + 190), fill=(30, 26, 40)); d.rectangle((x + 180, y + 150, x + 220, y + 190), fill=(30, 26, 40))


def bol_ramen(im, T, u, x=820, y=1250):
    """bol de ramen que cae sobre la mesa (salpicadura), con huevo, palillos y vapor que sube"""
    d = ImageDraw.Draw(im); t = min(1, u / 0.28); yy = -300 + (y + 300) * t * t
    d.ellipse((x - 300, yy - 40, x + 300, yy + 60), fill=(240, 200, 120)); d.ellipse((x - 270, yy - 30, x + 270, yy + 40), fill=(230, 170, 90))
    for j in range(5): d.arc((x - 220 + j * 60, yy - 30, x - 120 + j * 60, yy + 20), 200, 340, fill=(250, 230, 150), width=8)
    d.ellipse((x + 60, yy - 30, x + 170, yy + 30), fill=(255, 255, 250)); d.ellipse((x + 90, yy - 15, x + 140, yy + 15), fill=(250, 180, 60))
    d.ellipse((x - 200, yy - 25, x - 100, yy + 20), fill=(220, 120, 110)); d.ellipse((x - 175, yy - 12, x - 125, yy + 8), fill=(250, 200, 190))
    d.chord((x - 300, yy - 200, x + 300, yy + 260), 0, 180, fill=(230, 70, 60)); d.arc((x - 300, yy - 200, x + 300, yy + 260), 20, 160, fill=(255, 240, 220), width=10)
    d.line((x + 120, yy - 60, x + 330, yy - 300), fill=(150, 100, 60), width=16); d.line((x + 160, yy - 50, x + 380, yy - 270), fill=(150, 100, 60), width=16)
    if u > 0.28:
        v = min(1, (u - 0.28) / 0.5)
        for j in range(6):
            a = math.pi + j / 5 * math.pi; r = 300 + 200 * v; dx, dy = r * math.cos(a), r * math.sin(a) * 0.6 + 260 * v * v
            if v < 1: d.ellipse((x + dx - 16, yy + dy - 16, x + dx + 16, yy + dy + 16), fill=(240, 200, 120))
    for j in range(4):
        v = (u * 0.5 + j / 4) % 1; sx = x - 120 + j * 80 + 30 * math.sin(T * 2 + j); sy = yy - 80 - 420 * v
        ov = _ov(im); ImageDraw.Draw(ov).ellipse((sx - 40, sy - 40, sx + 40, sy + 40), fill=(255, 255, 255, int(120 * (1 - v)))); im.alpha_composite(ov)


def onigiris(im, T, u, x=820, y=1300):
    """tres onigiris que entran botando, uno tras otro"""
    d = ImageDraw.Draw(im)
    for i in range(3):
        p = clamp((u - i * 0.3) / 0.35)
        if p <= 0: continue
        cx = x - 220 + i * 220; by = y - 60 * abs(math.sin(min(p, 1) * math.pi * 2)) * (1 - min(p, 1)) + 6 * math.sin(T * 3 + i)
        d.rounded_rectangle((cx - 100, by - 110, cx + 100, by + 70), radius=50, fill=(252, 252, 248)); d.polygon([(cx - 100, by - 20), (cx, by - 170), (cx + 100, by - 20)], fill=(252, 252, 248))
        d.rectangle((cx - 60, by - 10, cx + 60, by + 70), fill=(30, 50, 40))
        d.ellipse((cx - 50, by - 80, cx - 34, by - 64), fill=DARK); d.ellipse((cx + 34, by - 80, cx + 50, by - 64), fill=DARK); d.arc((cx - 20, by - 70, cx + 20, by - 40), 20, 160, fill=DARK, width=5)


def pan_brilla(im, T, u, x=820, y=1150):
    """pan dorado que gira despacio, brilla con destellos lentos y echa humo"""
    glow(im, x, y, 260, (255, 210, 120), int(90 + 30 * math.sin(T * 1.5)), 50)
    pz = Image.new("RGBA", (520, 300), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz)
    dz.ellipse((10, 30, 510, 290), fill=(200, 120, 50)); dz.ellipse((30, 20, 490, 250), fill=(235, 170, 80))
    for j in range(4): dz.arc((80 + j * 95, 60, 170 + j * 95, 200), 200, 330, fill=(190, 110, 40), width=12)
    dz.ellipse((90, 50, 250, 110), fill=(255, 225, 160))
    paste_c(im, pz, x, y, ease_out(min(1, u / 0.35)), rot=6 * math.sin(T * 1.2))
    d = ImageDraw.Draw(im)
    for j in range(4):
        a = T * 0.9 + j * 1.57; star(d, x + 260 * math.cos(a), y - 60 + 160 * math.sin(a), 20 + 8 * math.sin(T * 2 + j), (255, 250, 210))
    for j in range(3):
        v = (u * 0.5 + j / 3) % 1; sx = x - 80 + j * 80 + 30 * math.sin(T * 2 + j); sy = y - 160 - 380 * v
        ov = _ov(im); ImageDraw.Draw(ov).ellipse((sx - 36, sy - 36, sx + 36, sy + 36), fill=(255, 255, 255, int(110 * (1 - v)))); im.alpha_composite(ov)
    if u > 0.8: paste_c(im, text_img("¡CRUNCH!", LG, 80, fill=YEL, stroke=7), x + 120, y + 230, pop(u, 0.8, 0.3), rot=-6)


def dos_platos(im, T, u, x=800, y=1250):
    """comparativa: el plato 'ANIME' brilla; el plato 'REAL' es gris y triste"""
    d = ImageDraw.Draw(im)
    for i, (lab, rich) in enumerate((("ANIME", True), ("REAL", False))):
        p = pop(u, i * 0.6, 0.3)
        if p <= 0: continue
        cx = x - 200 + i * 400; s = p
        if rich: glow(im, cx, y - 40, 190, (255, 210, 120), 100, 40)
        d.ellipse((cx - 170 * s, y - 40 * s, cx + 170 * s, y + 40 * s), fill=(250, 250, 250))
        c = (240, 170, 80) if rich else (150, 140, 130)
        d.ellipse((cx - 110 * s, y - 130 * s, cx + 110 * s, y + 10 * s), fill=c)
        if rich:
            for j in range(3): star(d, cx - 90 + j * 90, y - 170 - 20 * math.sin(T * 2 + j), 18, (255, 250, 210))
        else:
            d.line((cx - 40, y - 70, cx - 10, y - 60), fill=(90, 80, 70), width=6); d.line((cx + 10, y - 60, cx + 40, y - 70), fill=(90, 80, 70), width=6)
        paste_c(im, pill(lab, 50, fg=DARK, bg=YEL if rich else (200, 200, 205)), cx, y + 120, p, rot=-3 + 6 * i)


def contador_anio(im, T, u, x=800, y=1100):
    """marcador de tablillas: 2026 → 2027 (la última cifra da la vuelta)"""
    d = ImageDraw.Draw(im); flip = clamp((u - 0.25) / 0.35); sp, hw = 140, 62
    for i, ch in enumerate("202"):
        cx = x - 1.5 * sp + i * sp; d.rounded_rectangle((cx - hw, y - 105, cx + hw, y + 105), radius=18, fill=(30, 30, 40))
        paste_c(im, text_img(ch, LG, 150, fill=WHITE), cx, y + 6, 1.0)
    cx = x + 1.5 * sp; d.rounded_rectangle((cx - hw, y - 105, cx + hw, y + 105), radius=18, fill=(30, 30, 40))
    ch = "6" if flip < 0.5 else "7"; sy = abs(1 - 2 * flip) if 0 < flip < 1 else 1.0
    g = text_img(ch, LG, 150, fill=YEL if ch == "7" else WHITE); g = g.resize((g.width, max(2, int(g.height * sy))))
    paste_c(im, g, cx, y + 6, 1.0)
    for i in range(4): d.line((x - 1.5 * sp - hw + i * sp, y, x - 1.5 * sp + hw + i * sp, y), fill=(12, 12, 16), width=6)


def pila_pausa(im, T, u, x=820, y=1500):
    """tarjetas con el símbolo de pausa que van cayendo y apilándose (cosas a medias)"""
    d = ImageDraw.Draw(im); n = min(6, int(u / 0.25) + 1)
    for i in range(n):
        t = clamp((u - i * 0.25) / 0.22); yy = -300 + (y - i * 120 + 300) * t * t; xx = x + (25 if i % 2 else -25)
        d.rounded_rectangle((xx - 180, yy - 55, xx + 180, yy + 55), radius=18, fill=[(90, 140, 230), (240, 170, 60), (200, 90, 160), (100, 190, 140)][i % 4])
        d.rectangle((xx - 40, yy - 32, xx - 14, yy + 32), fill=WHITE); d.rectangle((xx + 14, yy - 32, xx + 40, yy + 32), fill=WHITE)


def checklist(im, T, u, x=820, y=1150, n=4):
    """lista con casillas que se van marcando una a una"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 240, y - 330, x + 240, y + 330), radius=24, fill=(250, 250, 245), outline=(120, 120, 140), width=8)
    for i in range(n):
        yy = y - 220 + i * 150; d.rounded_rectangle((x - 190, yy - 40, x - 110, yy + 40), radius=12, outline=DARK, width=7)
        d.rounded_rectangle((x - 80, yy - 14, x + 180, yy + 14), radius=12, fill=(190, 190, 205))
        p = clamp((u - 0.3 - i * 0.4) / 0.2)
        if p > 0:
            pts = [(x - 180, yy), (x - 155, yy + 28), (x - 100, yy - 40)]
            d.line([pts[0], pts[1]] if p < 0.5 else pts, fill=(40, 170, 90), width=14)
            if p >= 1: d.line((x - 80, yy, x + 180, yy), fill=(120, 120, 140), width=6)


V = {}
# 1) COLISEO — Riku, voz st5, CONTENIDO (fórmula "openings": dime una pelea que viste sin respirar)
V["01_pelea_respirar"] = ("riku", "st5", "lofi3", "contenido", [
    ("Una *pelea de anime* que viste *sin respirar*.", "Una pelea de anime… que viste sin respirar."),
    ("Te *agarrabas* al sofá… y no *parpadeabas*.", "Te agarrabas al sofá… y no parpadeabas."),
    ("Y cuando acabó… *aplaudiste* solo en tu cuarto.", "Y cuando acabó… aplaudiste, solo, en tu cuarto."),
    ("Hay peleas que recuerdas *más que la serie entera*.", "Hay peleas que recuerdas… más que la serie entera."),
    ("Dime una pelea de anime que viste sin respirar.", "Dime… una pelea de anime que viste sin respirar.")], [
    ([0], punch(A("coliseo", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: choque(im, T, u + 0.3, x=800, y=1150), front=True, t=0.0),
                   dict(k="big", txt="UNA PELEA", y=540, size=160, t=-0.12), dict(k="big", txt="SIN RESPIRAR", y=700, size=140, t=0.05)])), 0),
    ([1], A("coliseo", [K(0.0, "sit_wait", "shock"), K(q(0, 0.6), "sit", "shock")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: aire(im, T, u, x=840, y=1150), t=0.05),
                   dict(k="pill", txt="NI PARPADEAS", y=640, x=720, t=q(0, 0.5), rot=-3)]), 0),
    ([2], A("coliseo_tarde", [K(0.0, "arms_up", "happy", O), K(q(0, 0.5), "clap", "wink")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: aplausos(im, T, u, x=820, y=1200), t=0.05),
                   dict(k="pill", txt="SOLO EN TU CUARTO", y=1620, x=760, bg=WHITE, t=q(0, 0.6), rot=3)], fx=[dict(k="stars", t=q(0, 0.4))]), 0),
    ([3], A("coliseo_tarde", [K(0.0, "finger_up", "proud", PR), K(q(0, 0.55), "point_r", "smug", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: ko(im, T, u, x=800, y=1120), t=0.05),
                   dict(k="stamp", txt="LEYENDA", col=(235, 150, 30), t=q(0, 0.65), y=1500, x=800, size=110)]), 0),
    ([4], A_preg2("DIME UNA PELEA QUE VISTE SIN RESPIRAR", "coliseo", sub="TE LEO"), 1.4)])

# 2) HABITACIÓN DE MADRUGADA — Sota, voz st5, APP (solo un capítulo más… y son las 3)
V["02_tres_de_la_manana"] = ("sota", "st5", "lofi7", "app", [
    ("Solo *un capítulo más*… dijiste.", "Solo un capítulo más… dijiste."),
    ("Y cuando miras el reloj… son las *tres de la mañana*.", "Y cuando miras el reloj… son las tres de la mañana."),
    ("Al día siguiente… *ni te acuerdas* de por dónde ibas.", "Al día siguiente… ni te acuerdas de por dónde ibas."),
    ("En *Manga Tracker* apuntas el *capítulo exacto*… y mañana sigues justo ahí.", "En Manga Tracker apuntas el capítulo exacto… y mañana sigues justo ahí."),
    ("¿A qué hora te acostaste leyendo? Dímelo.", "¿A qué hora… te acostaste leyendo? Dímelo.")], [
    ([0], punch(A("habitacion", [K(0.0, "sit_phone", "happy"), K(0.9, "sit_phone", "smug")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: movil_manhwa(im, T, u + 0.3, x=820, y=1200), front=True, t=0.0),
                   dict(k="big", txt="SOLO UN", y=540, size=160, t=-0.12), dict(k="big", txt="CAPÍTULO MÁS", y=700, size=145, t=0.05)])), 0),
    ([1], A("habitacion", [K(0.0, "sit_phone", "neutral"), K(q(0, 0.45), "shock", "shock", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: reloj_digital(im, T, u, x=800, y=1150), t=0.05),
                   dict(k="stamp", txt="03:00", col=RED, t=q(0, 0.7), y=1500, x=800, size=110)]), 0),
    ([2], A("habitacion_alba", [K(0.0, "stand", "tired"), K(q(0, 0.45), "scratch", "confused")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: chat(im, T, u, x=760, y=820, msgs=(("¿IBA POR EL 40?", 0), ("¿O ERA EL 52?", 1)), gap=0.9), t=0.05)],
            fx=[dict(k="qmarks", t=q(0, 0.5))]), 0),
    ([3], A_app2(*MILISTA, "habitacion", callout=(0.09, 0.594, "CAPÍTULO", q(0, 0.45))), 0),
    ([4], A_preg2("¿A QUÉ HORA TE ACOSTASTE LEYENDO? DÍMELO", "habitacion", sub="TE LEO", logo=True), 1.4)])

# 3) PANADERÍA — Hotaru, voz st0, CONTENIDO (fórmula "dime un X": la comida de anime que quieres probar)
V["03_comida_anime"] = ("hotaru", "st0", "lofi10", "contenido", [
    ("La comida de anime *siempre* parece más rica.", "La comida de anime… siempre parece más rica."),
    ("Un bol de *ramen*, un *onigiri*… y te entra un hambre…", "Un bol de ramen… un onigiri… y te entra un hambre…"),
    ("Brilla, echa *humo*… y hasta suena *crujiente*.", "Brilla, echa humo… y hasta suena crujiente."),
    ("Luego lo pruebas en la vida real… y *no es lo mismo*.", "Luego lo pruebas en la vida real… y no es lo mismo."),
    ("Dime una comida de anime que quieres probar.", "Dime… una comida de anime que quieres probar.")], [
    ([0], punch(A("panaderia", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "happy", PR)], cx=260, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: bol_ramen(im, T, u + 0.2, x=800, y=1300), front=True, t=0.0),
                   dict(k="big", txt="LA COMIDA DE ANIME", y=540, size=115, t=-0.12), dict(k="big", txt="ES MÁS RICA", y=700, size=150, t=0.05)])), 0),
    ([1], A("panaderia", [K(0.0, "present", "happy", OR_), K(q(0, 0.6), "scratch", "smug")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: onigiris(im, T, u, x=800, y=1330), t=0.05),
                   dict(k="pill", txt="¡QUÉ HAMBRE!", y=640, x=720, t=q(0, 0.6), rot=-3)]), 0),
    ([2], A("panaderia_noche", [K(0.0, "arms_up", "happy", O), K(q(0, 0.6), "clap", "wink")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: pan_brilla(im, T, u, x=800, y=1150), t=0.05)], fx=[dict(k="sparkle", t=q(0, 0.3))]), 0),
    ([3], A("panaderia_noche", [K(0.0, "stand", "happy"), K(q(0, 0.55), "shrug", "confused", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: dos_platos(im, T, u, x=800, y=1250), t=0.05),
                   dict(k="stamp", txt="NO ES IGUAL", col=(70, 140, 230), t=q(0, 0.7), y=760, x=760, size=100)]), 0),
    ([4], A_preg2("DIME UNA COMIDA DE ANIME QUE QUIERES PROBAR", "panaderia", sub="TE LEO"), 1.4)])

# 4) PLAZA DEL RELOJ EN NOCHEVIEJA — Taiga, voz st5, APP (propósito 2027: terminar lo que tienes en pausa)
V["04_propositos_2027"] = ("taiga", "st5", "lofi14", "app", [
    ("Propósito para *2027*: terminar *lo que empiezas*.", "Propósito para dos mil veintisiete… terminar lo que empiezas."),
    ("Ese anime *en pausa* desde verano… esa serie que dejaste *a medias*.", "Ese anime en pausa desde verano… esa serie que dejaste a medias."),
    ("Este año, *uno por uno*… y hasta el final.", "Este año, uno por uno… y hasta el final."),
    ("En *Manga Tracker* miras tu lista de *En pausa*… y eliges el primero.", "En Manga Tracker miras tu lista de en pausa… y eliges el primero."),
    ("¿Qué vas a terminar en 2027? Dime el tuyo.", "¿Qué vas a terminar en dos mil veintisiete? Dime el tuyo.")], [
    ([0], punch(A("plaza_noche", [K(0.0, "arms_up", "happy", O), K(0.7, "point_r", "proud", PR)], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: contador_anio(im, T, u + 0.25, x=800, y=1180), front=True, t=0.0),
                   dict(k="big", txt="PROPÓSITO 2027", y=540, size=135, t=-0.12), dict(k="big", txt="TERMINAR LO QUE EMPIEZAS", y=700, size=92, t=0.05)])), 0),
    ([1], A("plaza", [K(0.0, "shrug", "smug", O), K(q(0, 0.55), "scratch", "confused")], cx=250, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: pila_pausa(im, T, u, x=820, y=1500), t=0.05),
                   dict(k="pill", txt="A MEDIAS", y=640, x=720, t=q(0, 0.6), rot=-3)]), 0),
    ([2], A("plaza_noche", [K(0.0, "finger_up", "proud", PR), K(q(0, 0.6), "clap", "wink")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: checklist(im, T, u, x=820, y=1180), t=0.05),
                   dict(k="pill", txt="UNO POR UNO", y=640, x=720, bg=WHITE, t=q(0, 0.4), rot=3)], fx=[dict(k="stars", t=q(0, 0.7))]), 0),
    ([3], A_app2(129.45, 129.55, "plaza", mode="still", callout=(0.80, 0.452, "EN PAUSA", q(0, 0.45))), 0),
    ([4], A_preg2("¿QUÉ VAS A TERMINAR EN 2027? DIME EL TUYO", "plaza", sub="TE LEO", logo=True), 1.4)])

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
