# Lote del 27/12/2026 (tarea diaria automática): lote de RESERVA de 4 vídeos "todo animado" porque no quedan capítulos 1 en Drive (AUTOMATIZACION.md, regla 4b).
# Cada vídeo con personaje, escenario, temática y animación distintos; gancho en el fotograma 0; una sola voz por tema (2 chico st5 + 2 chica st0/st4).
# 2 de contenido (el mejor arco de entrenamiento / el rival que acaba siendo amigo) + 2 con la app (tu amigo se adelantó: perfil de un amigo / anime de miedo: filtros por género).
# Orden de la cola: a_la_par (app) → arco_entrenamiento (c) → rival_amigo (c) → anime_miedo (app).
# Escenarios nuevos: escenarios12.py. Personajes nuevos: looks.py (mirai, ryuji, kenshin, yoru).
# Uso: python3 pipeline/satira/lote_2026-12-27h.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios12 as EC12, voz_viva
from looks import LOOKS
EC12.instalar12(); voz_viva.patch(M)
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-27h"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
AMIGO = (121.4, 121.5); FILTROS = (26.6, 28.8)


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




# ---------- props dibujados (lote 27h) ----------
def _movil(d, x, y, w=200, h=380, scr=(245, 246, 250)):
    d.rounded_rectangle((x - w, y - h, x + w, y + h), radius=44, fill=(20, 20, 26)); d.rounded_rectangle((x - w + 18, y - h + 26, x + w - 18, y + h - 26), radius=28, fill=scr)


def carrera_eps(im, T, u, x=760, y=1120):
    """dos barras TÚ / AMIGO en EP. 5; de repente la del amigo se dispara hasta EP. 11 y sale '¡SE ADELANTÓ!'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp((u - 0.5) / 0.9)); x0, x1 = x - 300, x + 300
    for i, (lab, col) in enumerate((("TÚ", (90, 160, 240)), ("AMIGO", (240, 110, 90)))):
        cy = y - 170 + i * 260; f = 5 / 12 + (6 / 12 * k if i == 1 else 0); ep = 5 + (round(6 * k) if i == 1 else 0)
        paste_c(im, text_img(lab, LG, 64, fill=WHITE, stroke=6), x0 + 70, cy - 90, 1.0)
        d.rounded_rectangle((x0, cy - 36, x1, cy + 36), radius=36, fill=(230, 232, 240), outline=DARK, width=6)
        d.rounded_rectangle((x0, cy - 36, x0 + max(72, (x1 - x0) * f), cy + 36), radius=36, fill=col)
        paste_c(im, pill(f"EP. {ep}", 50, fg=DARK, bg=WHITE), x1 - 90, cy - 90, 1.0)
    if k >= 1: paste_c(im, pill("¡SE ADELANTÓ!", 76, fg=WHITE, bg=RED), x, y + 330, pop(u, 1.4, 0.3), rot=-5)


def dos_moviles(im, T, u, x=750, y=1130):
    """dos móviles iguales con 'EP. 5' y una cadena que los une: 'A LA PAR'"""
    d = ImageDraw.Draw(im)
    for i in range(2):
        p = pop(u, i * 0.35, 0.3)
        if p <= 0: continue
        cx = x + (-170 if i == 0 else 170); cy = y + 8 * math.sin(T * 2 + i * 1.5)
        c = Image.new("RGBA", (280, 520), (0, 0, 0, 0)); dc = ImageDraw.Draw(c); _movil(dc, 140, 260, 130, 250, (40, 44, 70))
        dc.polygon([(110, 200), (110, 300), (190, 250)], fill=WHITE); paste_c(c, text_img("EP. 5", LG, 64, fill=YEL), 140, 380, 1.0)
        paste_c(im, c, cx, cy, p, rot=(-5, 5)[i])
    if u > 0.8:
        for j in range(3): d.ellipse((x - 70 + j * 45, y - 22, x - 20 + j * 45, y + 22), outline=(200, 205, 215), width=9)
        paste_c(im, pill("A LA PAR", 66, fg=DARK, bg=YEL), x, y + 360, pop(u, 0.8, 0.3), rot=-3)


def maraton_noche(im, T, u, x=760, y=1120):
    """luna + móvil del amigo con el contador EP. 5 → 11 que sube solo, y '+6' que salta"""
    d = ImageDraw.Draw(im); glow(im, x + 230, y - 420, 110, (255, 245, 200), 120, 30); d.ellipse((x + 170, y - 480, x + 290, y - 360), fill=(250, 245, 220))
    _movil(d, x - 40, y + 40, 200, 360, (30, 34, 60)); ep = 5 + min(6, int(u / 0.32))
    paste_c(im, text_img("AMIGO", LG, 50, fill=WHITE), x - 40, y - 220, 1.0)
    paste_c(im, text_img(f"EP. {ep}", LG, 120, fill=YEL), x - 40, y + 20, 1.0 + 0.05 * math.sin(T * 8))
    if ep >= 11: paste_c(im, pill("+6", 90, fg=WHITE, bg=RED), x + 200, y + 260, pop(u, 6 * 0.32, 0.3), rot=8)


def contador_flexiones(im, T, u, x=760, y=1120):
    """contador de FLEXIONES que sube disparado hasta 100 con gotas de sudor"""
    d = ImageDraw.Draw(im); n = min(100, int(u * 55))
    d.rounded_rectangle((x - 260, y - 160, x + 260, y + 160), radius=36, fill=(20, 20, 30), outline=(250, 200, 60), width=10)
    paste_c(im, text_img("FLEXIONES", LG, 56, fill=(250, 200, 60)), x, y - 95, 1.0)
    paste_c(im, text_img(str(n), LG, 170, fill=WHITE), x, y + 40, 1.0 + (0.08 if n >= 100 else 0) * math.sin(T * 6))
    for j in range(4):
        v = (u * 1.2 + j / 4) % 1; gx = x - 300 + j * 200; gy = y - 260 + 380 * v
        d.ellipse((gx - 14, gy - 10, gx + 14, gy + 24), fill=(120, 200, 250)); d.polygon([(gx - 12, gy), (gx + 12, gy), (gx, gy - 26)], fill=(120, 200, 250))
    if n >= 100: paste_c(im, pill("¡Y OTRAS 100!", 64, fg=DARK, bg=YEL), x, y + 280, pop(u, 100 / 55, 0.3), rot=-4)


def tarjetas_entreno(im, T, u, x=740, y=1100):
    """tres tarjetas: PESAS, CASCADA y CORRER HASTA CAER"""
    for i, lab in enumerate(("PESAS", "CASCADA", "CORRER")):
        p = pop(u, i * 0.6, 0.3)
        if p <= 0: continue
        cd = Image.new("RGBA", (330, 320), (0, 0, 0, 0)); dc = ImageDraw.Draw(cd)
        dc.rounded_rectangle((0, 0, 330, 320), radius=26, fill=[(255, 240, 220), (225, 240, 255), (240, 255, 235)][i], outline=DARK, width=6)
        if i == 0:
            dc.rectangle((70, 130, 260, 150), fill=(120, 120, 130))
            for sx in (60, 245): dc.rounded_rectangle((sx - 25, 80, sx + 25, 200), radius=12, fill=DARK)
        elif i == 1:
            dc.rectangle((110, 30, 220, 200), fill=(150, 210, 240))
            for k in range(6): v = (T * 0.9 + k / 6) % 1; dc.line((120 + k * 18, 30 + 160 * v, 120 + k * 18, 70 + 160 * v), fill=WHITE, width=4)
            dc.ellipse((70, 185, 260, 235), fill=(80, 150, 210))
        else:
            dc.polygon([(90, 190), (110, 120), (180, 130), (250, 170), (250, 200), (90, 200)], fill=(240, 90, 70)); dc.rectangle((90, 200, 250, 215), fill=WHITE)
            for k in range(3): dc.line((20, 130 + k * 30, 70, 130 + k * 30), fill=DARK, width=6)
        paste_c(cd, text_img(lab, LG, 44, fill=DARK), 165, 280, 1.0)
        cx = x + (-170 if i == 0 else (170 if i == 1 else 0)); cy = y - 210 + (400 if i == 2 else 0)
        paste_c(im, cd, cx, cy + 6 * math.sin(T * 2 + i), p, rot=(-5, 4, -2)[i])


def medidor_poder(im, T, u, x=760, y=1130):
    """barra vertical de PODER que se llena con aura y sello 'x10'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 1.4)); top, bot = y - 360, y + 300
    if k > 0.5: glow(im, x, y, 260, (255, 200, 80), int(110 * k + 20 * math.sin(T * 1.5)), 50)
    d.rounded_rectangle((x - 80, top, x + 80, bot), radius=40, fill=(230, 232, 240), outline=DARK, width=8)
    d.rounded_rectangle((x - 80, bot - (bot - top) * max(0.12, k), x + 80, bot), radius=40, fill=(250, 170, 40))
    for j in range(1, 5): d.line((x - 80, top + j * (bot - top) / 5, x - 40, top + j * (bot - top) / 5), fill=DARK, width=5)
    paste_c(im, text_img("PODER", LG, 64, fill=WHITE, stroke=6), x, top - 70, 1.0)
    if k >= 1: paste_c(im, pill("x10", 110, fg=DARK, bg=YEL), x + 200, y - 120, pop(u, 1.4, 0.3), rot=10)


def calendario_gym(im, T, u, x=750, y=1120):
    """semana LUN–SÁB: lunes, martes y miércoles con tic verde; el resto se tacha en rojo y sale 'LO DEJAS'"""
    d = ImageDraw.Draw(im); dias = ("LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB")
    for i, dd in enumerate(dias):
        p = pop(u, i * 0.22, 0.25)
        if p <= 0: continue
        cx = x - 210 + (i % 3) * 210; cy = y - 160 + (i // 3) * 300
        c = Image.new("RGBA", (180, 240), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 180, 240), radius=20, fill=WHITE, outline=DARK, width=6); dc.rectangle((6, 6, 174, 60), fill=RED)
        paste_c(c, text_img(dd, LG, 46, fill=WHITE), 90, 34, 1.0)
        if i < 3: dc.line((45, 150, 80, 190, 140, 100), fill=GREEN, width=16)
        elif u > 1.6: dc.line((40, 90, 140, 210), fill=RED, width=14); dc.line((140, 90, 40, 210), fill=RED, width=14)
        paste_c(im, c, cx, cy, p, rot=(-3, 2, -2, 3, -2, 2)[i])
    if u > 1.8: paste_c(im, pill("LO DEJAS", 80, fg=WHITE, bg=RED), x, y + 360, pop(u, 1.8, 0.3), rot=-5)


def _puno(d, x, y, s, col, izq):
    sg = 1 if izq else -1
    d.rounded_rectangle((x - 90 * s, y - 75 * s, x + 90 * s, y + 75 * s), radius=int(45 * s), fill=col, outline=DARK, width=6)
    for j in range(3): d.line((x + sg * 40 * s, y - 50 * s + j * 50 * s, x + sg * 90 * s, y - 50 * s + j * 50 * s), fill=DARK, width=5)
    d.rectangle((x - sg * 90 * s - (60 * s if izq else 0), y - 45 * s, x - sg * 90 * s + (0 if izq else 60 * s), y + 45 * s), fill=_sh(col, 0.8))


def choque_punos(im, T, u, x=750, y=1130):
    """dos puños (rojo y azul) que chocan en el centro con ondas y 'VS'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.45)); gap = 300 * (1 - k)
    if k >= 1:
        for j in range(3):
            v = ((u - 0.45) * 0.7 + j / 3) % 1; r = 110 + 330 * v; a = int(200 * (1 - v))
            ov = _ov(im); ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), outline=(255, 220, 90, a), width=12); im.alpha_composite(ov)
    _puno(d, x - 100 - gap, y, 1.0, (230, 70, 70), True); _puno(d, x + 100 + gap, y, 1.0, (70, 120, 230), False)
    if k >= 1: paste_c(im, text_img("VS", LG, 120, fill=YEL, stroke=8), x, y - 230, pop(u, 0.45, 0.3))


def miradas(im, T, u, x=750, y=1120):
    """dos pares de ojos enfadados (rojo y azul) con un rayo entre ellos y un marcador PELEAS que sube"""
    d = ImageDraw.Draw(im)
    for i, col in enumerate(((230, 70, 70), (70, 120, 230))):
        cx = x + (-210 if i == 0 else 210)
        d.rounded_rectangle((cx - 140, y - 110, cx + 140, y + 110), radius=40, fill=col, outline=DARK, width=6)
        for sx in (-1, 1):
            ex = cx + sx * 55; d.ellipse((ex - 34, y - 20, ex + 34, y + 40), fill=WHITE); d.ellipse((ex - 14 + (12 if i == 0 else -12), y - 2, ex + 14 + (12 if i == 0 else -12), y + 26), fill=DARK)
            d.line((ex - 40, y - 50 - sx * 14 * (1 if i == 0 else -1) * 0 - (sx * 12), ex + 40, y - 50 + sx * 12), fill=DARK, width=12)
    pts = [(x - 70, y)] + [(x - 70 + 140 * j / 6, y + (28 if j % 2 else -28) * math.sin(T * 6 + j)) for j in range(1, 6)] + [(x + 70, y)]
    d.line(pts, fill=YEL, width=12)
    n = min(9, 1 + int(u / 0.3)); paste_c(im, pill(f"PELEAS: {n}", 70, fg=WHITE, bg=DARK), x, y + 280, pop(u, 0.1, 0.3), rot=-3)


def sombra_enemigo(im, T, u, x=760, y=1180):
    """silueta enorme y oscura que sube desde abajo con ojos rojos: '¡¿Y ESE?!'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.9)); by = y + 600 * (1 - k)
    glow(im, x, by - 200, 330, (150, 20, 40), int(80 * k), 60)
    d.ellipse((x - 150, by - 520, x + 150, by - 220), fill=(16, 10, 22)); d.polygon([(x - 150, by - 470), (x - 220, by - 640), (x - 90, by - 500)], fill=(16, 10, 22)); d.polygon([(x + 150, by - 470), (x + 220, by - 640), (x + 90, by - 500)], fill=(16, 10, 22))
    d.rounded_rectangle((x - 300, by - 260, x + 300, by + 400), radius=120, fill=(16, 10, 22))
    for sx in (-1, 1): d.polygon([(x + sx * 40, by - 380), (x + sx * 110, by - 410), (x + sx * 100, by - 350)], fill=(255, 50, 50))
    if k > 0.8: paste_c(im, pill("¡¿Y ESE?!", 80, fg=WHITE, bg=RED), x, y - 620, pop(u, 0.8, 0.3), rot=-5)


def espalda_espalda(im, T, u, x=750, y=1150):
    """dos siluetas (roja y azul) espalda con espalda, con un escudo y '+1 AMIGO'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.6))
    for i, col in enumerate(((230, 70, 70), (70, 120, 230))):
        sx = -1 if i == 0 else 1; cx = x + sx * (90 + 200 * (1 - k))
        d.ellipse((cx - 70, y - 330, cx + 70, y - 190), fill=col); d.rounded_rectangle((cx - 90, y - 180, cx + 90, y + 160), radius=50, fill=col)
        d.line((cx + sx * 60, y - 120, cx + sx * 200, y - 200), fill=col, width=36)
    if k >= 1:
        glow(im, x, y - 80, 260, (255, 230, 120), int(90 + 20 * math.sin(T * 1.5)), 50)
        paste_c(im, pill("+1 AMIGO", 78, fg=DARK, bg=YEL), x, y + 300, pop(u, 0.6, 0.3), rot=-4)
        for j in range(3): heart(d, x - 160 + j * 160, y - 470 - 20 * math.sin(T * 3 + j), 34)


def fantasma(im, T, u, x=760, y=1120):
    """fantasma que cruza flotando y se para delante con '¡BUU!'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.8)); gx = x + 420 * (1 - k); gy = y - 60 + 26 * math.sin(T * 2.4)
    glow(im, gx, gy, 230, (200, 220, 255), 90, 40)
    pts = [(gx - 150, gy + 160)] + [(gx - 150 + 300 * j / 8, gy + 160 + (30 if j % 2 else 0) + 10 * math.sin(T * 4 + j)) for j in range(1, 8)] + [(gx + 150, gy + 160)]
    d.ellipse((gx - 150, gy - 220, gx + 150, gy + 80), fill=(245, 248, 255)); d.polygon([(gx - 150, gy - 70)] + pts + [(gx + 150, gy - 70)], fill=(245, 248, 255))
    for sx in (-1, 1): d.ellipse((gx + sx * 55 - 26, gy - 110, gx + sx * 55 + 26, gy - 40), fill=DARK)
    d.ellipse((gx - 30, gy - 10, gx + 30, gy + 50), fill=DARK)
    if k >= 1: paste_c(im, text_img("¡BUU!", LG, 120, fill=YEL, stroke=8), gx, gy + 320, pop(u, 0.8, 0.3), rot=-6)


def lampara_off(im, T, u, x=760, y=1120):
    """lámpara que se apaga despacio (OFF) y en la oscuridad aparecen dos ojos"""
    d = ImageDraw.Draw(im); k = clamp((u - 0.6) / 0.8)
    if k < 1: glow(im, x, y - 250, 280, (255, 230, 150), int(150 * (1 - k)), 50)
    d.polygon([(x - 130, y - 160), (x + 130, y - 160), (x + 80, y - 330), (x - 80, y - 330)], fill=(250, 220, 140) if k < 0.5 else (120, 110, 90))
    d.rectangle((x - 10, y - 160, x + 10, y + 180), fill=(80, 70, 60)); d.ellipse((x - 120, y + 160, x + 120, y + 220), fill=(80, 70, 60))
    d.rounded_rectangle((x + 190, y - 40, x + 300, y + 120), radius=14, fill=WHITE, outline=DARK, width=6)
    d.rounded_rectangle((x + 220, y + (40 if k > 0.3 else -20), x + 270, y + (100 if k > 0.3 else 40)), radius=10, fill=DARK)
    paste_c(im, pill("OFF" if k > 0.3 else "ON", 50, fg=WHITE, bg=RED if k > 0.3 else GREEN), x + 245, y + 190, 1.0)
    if k >= 1:
        ov = _ov(im); ImageDraw.Draw(ov).rectangle((0, 0, W, H), fill=(0, 0, 20, 110)); im.alpha_composite(ov); d = ImageDraw.Draw(im)
        for sx in (-1, 1): d.ellipse((x - 220 + sx * 45 - 22, y + 380 - 14, x - 220 + sx * 45 + 22, y + 380 + 14), fill=(255, 240, 120))


def cama_ojos(im, T, u, x=760, y=1180):
    """manta subida hasta los ojos (muy abiertos) y una puerta entreabierta con ojos en la rendija: 'NO DUERMES'"""
    d = ImageDraw.Draw(im)
    d.rectangle((x + 120, y - 600, x + 300, y - 120), fill=(60, 40, 40)); w = 30 + 20 * clamp(u / 1.2)
    d.rectangle((x + 120, y - 600, x + 120 + w, y - 120), fill=(8, 6, 14))
    if u > 0.8:
        for sy in (-1, 1): d.ellipse((x + 120 + w / 2 - 8, y - 380 + sy * 26 - 8, x + 120 + w / 2 + 8, y - 380 + sy * 26 + 8), fill=(255, 60, 60))
    d.rounded_rectangle((x - 330, y - 60, x + 330, y + 180), radius=40, fill=(120, 90, 160)); d.rounded_rectangle((x - 360, y + 160, x + 360, y + 240), radius=20, fill=(90, 60, 50))
    d.ellipse((x - 330, y - 160, x - 90, y + 20), fill=(250, 250, 250))
    hx = x - 60; d.ellipse((hx - 100, y - 170, hx + 100, y + 20), fill=(240, 210, 180)); d.rounded_rectangle((hx - 150, y - 70, hx + 330, y + 120), radius=40, fill=(140, 110, 180))
    for sx in (-1, 1): d.ellipse((hx + sx * 40 - 26, y - 130, hx + sx * 40 + 26, y - 74), fill=WHITE); d.ellipse((hx + sx * 40 - 9 + 6 * math.sin(T * 2), y - 112, hx + sx * 40 + 9 + 6 * math.sin(T * 2), y - 92), fill=DARK)
    paste_c(im, pill("NO DUERMES", 70, fg=WHITE, bg=DARK), x - 40, y + 360, pop(u, 0.4, 0.3), rot=-4)


V = {}
# 1) AUTOBÚS — Mirai, voz st0, APP (tu amigo se adelantó en el anime que veíais a la par: perfil de un amigo)
V["01_a_la_par"] = ("mirai", "st0", "lofi7", "app", [
    ("¡Tu amigo *se adelantó*… sin avisar!", "¡Tu amigo se adelantó… sin avisar!"),
    ("Los dos *a la par*: mismo anime… *mismo capítulo*.", "Los dos, a la par: mismo anime… mismo capítulo."),
    ("Y una noche… se traga *seis capítulos* del tirón.", "Y una noche… se traga seis capítulos, del tirón."),
    ("En *Manga Tracker* ves *qué está viendo* tu amigo… y no te pilla por sorpresa.", "En Manga Tráquer… ves qué está viendo tu amigo… y no te pilla por sorpresa."),
    ("¿Con qué anime te dejó atrás un amigo? Dímelo.", "¿Con qué anime… te dejó atrás un amigo? Dímelo.")], [
    ([0], punch(A("bus", [K(0.0, "shock", "shock", O), K(0.8, "phone_stand", "confused")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: carrera_eps(im, T, u + 0.6, x=750, y=1170), front=True, t=0.0),
                   dict(k="big", txt="TU AMIGO", y=540, size=140, t=-0.12), dict(k="big", txt="SE ADELANTÓ", y=700, size=140, t=0.05)])), 0),
    ([1], A("bus", [K(0.0, "present", "happy", OR_), K(q(0, 0.55), "point_r", "wink", PR)], cx=220, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: dos_moviles(im, T, u, x=750, y=1120), t=0.05)]), 0),
    ([2], A("bus_noche", [K(0.0, "phone_stand", "neutral"), K(q(0, 0.6), "shock", "shock", O)], cx=220, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: maraton_noche(im, T, u, x=760, y=1120), t=0.05)]), 0),
    ([3], A_app2(*AMIGO, "bus", callout=(0.81, 0.46, "VIENDO", q(0, 0.45))), 0),
    ([4], A_preg2("¿CON QUÉ ANIME TE DEJÓ ATRÁS UN AMIGO?", "bus_noche", sub="TE LEO", logo=True), 1.4)])

# 2) CASCADA — Ryuji, voz st5, CONTENIDO (el mejor arco de entrenamiento del anime)
V["02_arco_entrenamiento"] = ("ryuji", "st5", "lofi3", "contenido", [
    ("El *mejor arco* de entrenamiento del anime.", "El mejor arco… de entrenamiento del anime."),
    ("*Pesas* en las piernas… *entrenar bajo una cascada*… y correr *hasta caer*.", "Pesas en las piernas… entrenar bajo una cascada… y correr, hasta caer."),
    ("Un solo capítulo… y sale *diez veces más fuerte*.", "Un solo capítulo… y sale diez veces más fuerte."),
    ("Y tú… *tres días* de gimnasio… *y lo dejas*.", "Y tú… tres días de gimnasio… y lo dejas."),
    ("¿Cuál es el mejor arco de entrenamiento? Dilo tú.", "¿Cuál es el mejor arco de entrenamiento? Dilo tú.")], [
    ([0], punch(A("cascada", [K(0.0, "arms_up", "proud", O), K(0.8, "finger_up", "smug", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: contador_flexiones(im, T, u + 0.4, x=750, y=1160), front=True, t=0.0),
                   dict(k="big", txt="EL MEJOR ARCO DE", y=540, size=120, t=-0.12), dict(k="big", txt="ENTRENAMIENTO", y=700, size=135, t=0.05)])), 0),
    ([1], A("cascada", [K(0.0, "present", "happy", OR_), K(q(0, 0.5), "point_r", "proud", PR)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: tarjetas_entreno(im, T, u, x=740, y=1120), t=0.05)]), 0),
    ([2], A("cascada_niebla", [K(0.0, "finger_up", "proud", PR), K(q(0, 0.55), "arms_up", "happy", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: medidor_poder(im, T, u, x=780, y=1130), t=0.05)], fx=[dict(k="stars", t=q(0, 0.6))]), 0),
    ([3], A("cascada_niebla", [K(0.0, "shrug", "smug", O), K(q(0, 0.6), "sit", "tired")], cx=230, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: calendario_gym(im, T, u, x=760, y=1080), t=0.05)]), 0),
    ([4], A_preg2("¿EL MEJOR ARCO DE ENTRENAMIENTO?", "cascada", sub="DILO TÚ"), 1.4)])

# 3) PUENTE — Kenshin, voz st5, CONTENIDO (ese rival que acaba siendo tu amigo)
V["03_rival_amigo"] = ("kenshin", "st5", "lofi16", "contenido", [
    ("Empezó como *tu rival*… y acabó siendo *tu amigo*.", "Empezó como tu rival… y acabó siendo tu amigo."),
    ("Al principio *se odian*… y pelean *en cada capítulo*.", "Al principio se odian… y pelean en cada capítulo."),
    ("Pero un día… aparece *un enemigo peor*.", "Pero un día… aparece un enemigo peor."),
    ("Y ahí está él… *cubriéndote la espalda*.", "Y ahí está él… cubriéndote la espalda."),
    ("Dime un rival… que acabó siendo amigo.", "Dime un rival… que acabó siendo amigo.")], [
    ([0], punch(A("puente", [K(0.0, "shock", "shock", O), K(0.8, "finger_up", "smug", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: choque_punos(im, T, u + 0.3, x=750, y=1170), front=True, t=0.0),
                   dict(k="big", txt="DE RIVAL", y=540, size=150, t=-0.12), dict(k="big", txt="A AMIGO", y=700, size=150, t=0.05)])), 0),
    ([1], A("puente", [K(0.0, "point_r", "smug", PR), K(q(0, 0.55), "shrug", "tired", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: miradas(im, T, u, x=750, y=1120), t=0.05)]), 0),
    ([2], A("puente_atardecer", [K(0.0, "stand", "neutral"), K(q(0, 0.45), "shock", "shock", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: sombra_enemigo(im, T, u, x=770, y=1250), t=0.05)]), 0),
    ([3], A("puente_atardecer", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "clap", "happy")], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: espalda_espalda(im, T, u, x=760, y=1180), t=0.05)]), 0),
    ([4], A_preg2("DIME UN RIVAL QUE ACABÓ SIENDO AMIGO", "puente", sub="TE LEO"), 1.4)])

# 4) MANSIÓN ENCANTADA — Yoru, voz st4, APP (¿qué anime te dio miedo de verdad? filtros por género)
V["04_anime_miedo"] = ("yoru", "st4", "lofi9", "app", [
    ("¿Qué anime te dio *miedo de verdad*?", "¿Qué anime… te dio miedo de verdad?"),
    ("Lo pusiste *de noche*… con *la luz apagada*.", "Lo pusiste de noche… con la luz apagada."),
    ("Y luego… *no podías dormir*. Ni mirar *al pasillo*.", "Y luego… no podías dormir. Ni mirar al pasillo."),
    ("En *Manga Tracker* filtras *por género*… y eliges *si te atreves*.", "En Manga Tráquer… filtras por género… y eliges si te atreves."),
    ("¿Qué anime te dio miedo de verdad? Dímelo.", "¿Qué anime te dio miedo de verdad? Dímelo.")], [
    ([0], punch(A("mansion", [K(0.0, "shock", "shock", O), K(0.8, "scratch", "confused")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: fantasma(im, T, u + 0.2, x=760, y=1150), front=True, t=0.0),
                   dict(k="big", txt="¿QUÉ ANIME TE DIO", y=540, size=118, t=-0.12), dict(k="big", txt="MIEDO DE VERDAD?", y=700, size=125, t=0.05)])), 0),
    ([1], A("mansion", [K(0.0, "point_r", "neutral", PR), K(q(0, 0.6), "shock", "shock", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: lampara_off(im, T, u, x=760, y=1100), t=0.05)]), 0),
    ([2], A("mansion_tormenta", [K(0.0, "shock", "cry", O), K(q(0, 0.6), "scratch", "tired")], cx=210, sc=0.8,
            props=[dict(k="draw", fn=lambda im, T, u: cama_ojos(im, T, u, x=740, y=1200), t=0.05)]), 0),
    ([3], A_app2(*FILTROS, "mansion", callout=(0.32, 0.589, "GÉNEROS", q(0, 0.45))), 0),
    ([4], A_preg2("¿QUÉ ANIME TE DIO MIEDO DE VERDAD?", "mansion_tormenta", sub="TE LEO", logo=True), 1.4)])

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
