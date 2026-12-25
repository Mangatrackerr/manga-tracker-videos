# Lote del 25/12/2026 (tarea diaria automática): lote de RESERVA de 4 vídeos "todo animado" porque no quedan capítulos 1 en Drive (AUTOMATIZACION.md, regla 4b).
# Cada vídeo con personaje, escenario, temática y animación distintos; gancho en el fotograma 0; una sola voz por tema (2 chico st5 + 2 chica st0/st4).
# 2 de contenido (el peor spoiler en los comentarios / qué mascota de anime adoptarías) + 2 con la app (¿cómo se llamaba ese anime?: Mi Lista / tu lista para Nochevieja: listas personalizadas).
# Orden de la cola: olvidar_nombre (app) → spoiler_comentarios (c) → mascota_anime (c) → lista_nochevieja (app).
# Escenarios nuevos: escenarios11.py. Personajes nuevos: looks.py (akane, kaoru, hikari, daigo).
# Uso: python3 pipeline/satira/lote_2026-12-25g.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios11 as EC11, voz_viva
from looks import LOOKS
EC11.instalar11(); voz_viva.patch(M)
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-25g"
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




# ---------- props dibujados (lote 25g) ----------
def _gato(d, x, y, s=1.0, col=(250, 170, 70)):
    d.polygon([(x - 70 * s, y - 40 * s), (x - 50 * s, y - 120 * s), (x - 10 * s, y - 60 * s)], fill=col); d.polygon([(x + 70 * s, y - 40 * s), (x + 50 * s, y - 120 * s), (x + 10 * s, y - 60 * s)], fill=col)
    d.ellipse((x - 80 * s, y - 80 * s, x + 80 * s, y + 70 * s), fill=col)
    for sx in (-1, 1): d.ellipse((x + sx * 32 * s - 12 * s, y - 20 * s, x + sx * 32 * s + 12 * s, y + 8 * s), fill=DARK)
    d.polygon([(x - 10 * s, y + 20 * s), (x + 10 * s, y + 20 * s), (x, y + 32 * s)], fill=(240, 110, 130))
    for sx in (-1, 1):
        for k in (-1, 1): d.line((x + sx * 40 * s, y + 30 * s, x + sx * 110 * s, y + (30 + 16 * k) * s), fill=DARK, width=max(2, int(4 * s)))


def _bicho(d, x, y, s=1.0, col=(250, 230, 120), dormido=False):
    """criatura redonda y peluda inventada (orejas largas, mofletes rosas)"""
    d.ellipse((x - 70 * s, y - 170 * s, x - 30 * s, y - 40 * s), fill=col); d.ellipse((x + 30 * s, y - 170 * s, x + 70 * s, y - 40 * s), fill=col)
    d.ellipse((x - 100 * s, y - 90 * s, x + 100 * s, y + 90 * s), fill=col)
    for sx in (-1, 1):
        if dormido: d.arc((x + sx * 38 * s - 16 * s, y - 20 * s, x + sx * 38 * s + 16 * s, y + 4 * s), 0, 180, fill=DARK, width=max(3, int(6 * s)))
        else: d.ellipse((x + sx * 38 * s - 14 * s, y - 26 * s, x + sx * 38 * s + 14 * s, y + 8 * s), fill=DARK)
        d.ellipse((x + sx * 62 * s - 16 * s, y + 12 * s, x + sx * 62 * s + 16 * s, y + 32 * s), fill=(255, 150, 160))
    d.arc((x - 16 * s, y + 10 * s, x + 16 * s, y + 34 * s), 0, 180, fill=DARK, width=max(3, int(5 * s)))


def se_busca(im, T, u, x=760, y=1120):
    """cartel de 'SE BUSCA' con una silueta y '¿NOMBRE? ???' y signos de interrogación que orbitan"""
    d = ImageDraw.Draw(im); sw = 3 * math.sin(T * 2)
    c = Image.new("RGBA", (440, 600), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.rectangle((0, 0, 440, 600), fill=(240, 220, 170)); dc.rectangle((14, 14, 426, 586), outline=(150, 100, 60), width=6)
    paste_c(c, text_img("SE BUSCA", LG, 78, fill=(120, 60, 30)), 220, 80, 1.0)
    dc.rectangle((70, 140, 370, 430), fill=(220, 195, 145)); dc.ellipse((165, 170, 275, 280), fill=(90, 70, 60)); dc.rounded_rectangle((130, 285, 310, 430), radius=50, fill=(90, 70, 60))
    paste_c(c, text_img("?", LG, 90, fill=WHITE, stroke=6), 220, 228, 1.0)
    paste_c(c, text_img("NOMBRE: ???", LG, 56, fill=RED), 220, 500, 1.0)
    paste_c(im, c, x, y + 6 * math.sin(T * 1.4), pop(u, 0.0, 0.3), rot=sw)
    for j in range(4):
        a = T * 1.2 + j * math.pi / 2
        paste_c(im, text_img("?", LG, 80, fill=YEL, stroke=6), clamp(x + 300 * math.cos(a), 220, 1020), y + 360 * math.sin(a), pop(u, 0.2 + 0.1 * j, 0.3))


def recuerdos(im, T, u, x=740, y=1100):
    """tres tarjetas que van saliendo: UN CHICO, UNA ESPADA, UN GATO QUE HABLA"""
    for i, lab in enumerate(("UN CHICO", "UNA ESPADA", "GATO QUE HABLA")):
        p = pop(u, i * 0.55, 0.3)
        if p <= 0: continue
        cd = Image.new("RGBA", (330, 300), (0, 0, 0, 0)); dc = ImageDraw.Draw(cd)
        dc.rounded_rectangle((0, 0, 330, 300), radius=26, fill=(255, 255, 255), outline=DARK, width=6)
        if i == 0:
            dc.ellipse((115, 40, 215, 140), fill=(240, 200, 170)); dc.chord((108, 30, 222, 110), 180, 360, fill=(40, 40, 60)); dc.rounded_rectangle((95, 140, 235, 220), radius=30, fill=(90, 140, 220))
        elif i == 1:
            dc.polygon([(160, 30), (175, 30), (185, 170), (150, 170)], fill=(200, 205, 220)); dc.rectangle((110, 170, 225, 188), fill=(190, 150, 60)); dc.rectangle((155, 188, 180, 230), fill=(110, 70, 40))
        else:
            _gato(dc, 140, 140, 0.8); dc.rounded_rectangle((210, 30, 310, 90), radius=20, fill=(230, 240, 255)); paste_c(cd, text_img("¡MIAU!", LG, 30, fill=DARK), 260, 60, 1.0)
        paste_c(cd, text_img(lab, LG, 38, fill=DARK), 165, 262, 1.0)
        cx = x + (-170 if i == 0 else (170 if i == 1 else 0)); cy = y - 200 + (380 if i == 2 else 0)
        paste_c(im, cd, cx, cy + 6 * math.sin(T * 2 + i), p, rot=(-6, 5, -3)[i])


def buscador(im, T, u, x=760, y=1080):
    """barra de búsqueda que se va escribiendo sola, '0 RESULTADOS' y un reloj que marca 2 HORAS"""
    d = ImageDraw.Draw(im); q_ = "anime chico espada gato"; n = int(clamp(u / 1.4) * len(q_))
    d.rounded_rectangle((x - 330, y - 260, x + 330, y - 150), radius=55, fill=WHITE, outline=DARK, width=6)
    d.ellipse((x - 300, y - 235, x - 250, y - 185), outline=DARK, width=7); d.line((x - 256, y - 190, x - 236, y - 168), fill=DARK, width=8)
    txt = q_[:n] + ("|" if int(T * 2) % 2 == 0 else "")
    paste_c(im, text_img(txt.upper() if txt else " ", MB, 36, fill=DARK), x + 20, y - 205, 1.0)
    p = pop(u, 1.5, 0.3)
    if p > 0: paste_c(im, pill("0 RESULTADOS", 66, fg=WHITE, bg=RED), x, y - 20, p, rot=-3)
    r = 120; cy = y + 260; d.ellipse((x - r, cy - r, x + r, cy + r), fill=WHITE, outline=DARK, width=10)
    a = math.radians(-90 + 720 * clamp(u / 2.2)); d.line((x, cy, x + 90 * math.cos(a), cy + 90 * math.sin(a)), fill=RED, width=9); d.ellipse((x - 12, cy - 12, x + 12, cy + 12), fill=DARK)
    if u > 0.4: paste_c(im, pill(f"{min(2, int(u / 1.1) + 1)} HORAS" if u > 1.1 else "1 HORA", 48, fg=DARK, bg=YEL), x + 240, cy - 120, 1.0, rot=6)


def movil_spoiler(im, T, u, x=760, y=1130):
    """móvil con comentarios; uno se ilumina en rojo y cae el sello '¡SPOILER!'"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 220, y - 400, x + 220, y + 400), radius=46, fill=(20, 20, 26)); d.rounded_rectangle((x - 200, y - 370, x + 200, y + 370), radius=30, fill=(245, 246, 250))
    sc = 40 * math.sin(T * 0.8)
    for i in range(5):
        cy = y - 290 + i * 150 + sc; hot = i == 2
        d.ellipse((x - 180, cy - 30, x - 120, cy + 30), fill=[(240, 120, 120), (120, 170, 240), (250, 190, 70), (120, 200, 140), (190, 130, 230)][i])
        d.rounded_rectangle((x - 105, cy - 40, x + 180, cy + 40), radius=16, fill=(255, 220, 220) if hot else (232, 234, 240))
        for k in range(2): d.rectangle((x - 85, cy - 22 + k * 26, x + (150 if k == 0 else 60), cy - 10 + k * 26), fill=RED if hot else (180, 184, 196))
    p = pop(u, 0.15, 0.3)
    if p > 0: paste_c(im, pill("¡SPOILER!", 90, fg=WHITE, bg=RED), x, y + 10, p * 1.05, rot=-10)


def movil_risas(im, T, u, x=760, y=1130):
    """móvil con un vídeo gracioso (carita que ríe) y 'JAJA' que suben"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 220, y - 400, x + 220, y + 400), radius=46, fill=(20, 20, 26)); d.rounded_rectangle((x - 200, y - 370, x + 200, y + 370), radius=30, fill=(40, 44, 60))
    b = 10 * math.sin(T * 6); d.ellipse((x - 120, y - 200 + b, x + 120, y + 40 + b), fill=(250, 210, 80))
    for sx in (-1, 1): d.arc((x + sx * 45 - 25, y - 120 + b, x + sx * 45 + 25, y - 80 + b), 180, 360, fill=DARK, width=8)
    d.chord((x - 70, y - 70 + b, x + 70, y + 10 + b), 0, 180, fill=DARK)
    d.rounded_rectangle((x - 170, y + 150, x + 170, y + 170), radius=10, fill=(90, 90, 110)); d.rounded_rectangle((x - 170, y + 150, x - 170 + 340 * clamp(u / 2.5), y + 170), radius=10, fill=RED)
    for j in range(4):
        v = (u * 0.5 + j / 4) % 1
        if u > 0.1: paste_c(im, text_img("JAJA", LG, 64, fill=YEL, stroke=6), clamp(x - 260 + j * 170, 230, 1020), y + 300 - 650 * v, 1.0 - 0.7 * v, rot=-8 + 5 * j)


def comentario_bomba(im, T, u, x=760, y=1120):
    """comentario gigante 'NO PUEDO CREER QUE MUERA…' y una onda roja que estalla detrás"""
    d = ImageDraw.Draw(im); k = clamp((u - 0.6) / 0.8)
    if k > 0:
        for j in range(3):
            r = 120 + 420 * ((k + j * 0.25) % 1); a = int(180 * (1 - ((k + j * 0.25) % 1)))
            ov = _ov(im); ImageDraw.Draw(ov).ellipse((x - r, y - r, x + r, y + r), outline=(240, 60, 60, a), width=14); im.alpha_composite(ov)
    c = Image.new("RGBA", (620, 360), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
    dc.rounded_rectangle((0, 0, 620, 360), radius=30, fill=WHITE, outline=DARK, width=6); dc.ellipse((30, 30, 120, 120), fill=(190, 130, 230))
    dc.rectangle((140, 50, 360, 72), fill=(180, 184, 196)); dc.rectangle((140, 86, 260, 104), fill=(210, 214, 224))
    for i, l in enumerate(("NO PUEDO CREER", "QUE MUERA...")): paste_c(c, text_img(l, LG, 60, fill=RED), 310, 190 + i * 76, 1.0)
    paste_c(im, c, x, y, pop(u, 0.0, 0.3), rot=-3 + 2 * math.sin(T * 3) * k)
    if k > 0.2: paste_c(im, text_img("¡NOOO!", LG, 110, fill=YEL, stroke=8), x, y + 330, pop(u, 0.8, 0.3), rot=6)


def barra_caps(im, T, u, x=760, y=1120):
    """barra de capítulos 'CAP 3 / 200' y al final una bandera FINAL con un ojo: 'YA LO SABES'"""
    d = ImageDraw.Draw(im); x0, x1 = x - 330, x + 280
    d.rounded_rectangle((x0, y - 40, x1, y + 40), radius=40, fill=(230, 232, 240), outline=DARK, width=6)
    d.rounded_rectangle((x0, y - 40, x0 + 40, y + 40), radius=40, fill=GREEN)
    paste_c(im, pill("CAP 3 / 200", 60, fg=DARK, bg=WHITE), x0 + 150, y - 140, pop(u, 0.0, 0.3), rot=-3)
    d.line((x1 + 10, y - 230, x1 + 10, y + 60), fill=DARK, width=10)
    for r in range(3):
        for c_ in range(3): d.rectangle((x1 + 14 + c_ * 40, y - 230 + r * 36, x1 + 54 + c_ * 40, y - 194 + r * 36), fill=DARK if (r + c_) % 2 == 0 else WHITE)
    p = pop(u, 0.7, 0.3)
    if p > 0:
        ex, ey = x + 40, y + 260; d.ellipse((ex - 150, ey - 80, ex + 150, ey + 80), fill=WHITE, outline=DARK, width=8); d.ellipse((ex - 50, ey - 50, ex + 50, ey + 50), fill=(80, 140, 220)); d.ellipse((ex - 22, ey - 22, ex + 22, ey + 22), fill=DARK)
        paste_c(im, pill("FINAL: YA LO SABES", 56, fg=WHITE, bg=RED), x, y + 440, p, rot=-4)


def caja_adopcion(im, T, u, x=760, y=1200):
    """caja de cartón 'ADÓPTAME' de la que asoma una criatura que da saltitos, con corazones"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.5)); hop = abs(math.sin(T * 4)) * 30 * k
    _bicho(d, x, y - 120 - 150 * k - hop, 1.1)
    d.rectangle((x - 230, y - 120, x + 230, y + 220), fill=(200, 150, 90)); d.polygon([(x - 230, y - 120), (x - 300, y - 200), (x - 120, y - 200), (x - 60, y - 120)], fill=(180, 130, 75))
    d.polygon([(x + 230, y - 120), (x + 300, y - 200), (x + 120, y - 200), (x + 60, y - 120)], fill=(180, 130, 75))
    paste_c(im, text_img("ADÓPTAME", LG, 72, fill=(110, 60, 30)), x, y + 60, 1.0, rot=-3)
    for j in range(4):
        v = (u * 0.5 + j / 4) % 1
        if u > 0.2: heart(d, x - 240 + j * 160, y - 450 - 300 * v, 26 + 10 * (1 - v), (240, 80, 120))


def tres_criaturas(im, T, u, x=740, y=1100):
    """tres tarjetas: GATO QUE HABLA, ZORRO MÁGICO y una criatura DE BOLSILLO"""
    for i, lab in enumerate(("GATO QUE HABLA", "ZORRO MÁGICO", "DE BOLSILLO")):
        p = pop(u, i * 0.6, 0.3)
        if p <= 0: continue
        cd = Image.new("RGBA", (330, 320), (0, 0, 0, 0)); dc = ImageDraw.Draw(cd)
        dc.rounded_rectangle((0, 0, 330, 320), radius=26, fill=[(255, 240, 220), (230, 240, 255), (240, 255, 235)][i], outline=DARK, width=6)
        if i == 0: _gato(dc, 165, 140, 0.85, (60, 60, 70)); dc.ellipse((120, 115, 140, 135), fill=YEL); dc.ellipse((190, 115, 210, 135), fill=YEL)
        elif i == 1:
            dc.polygon([(240, 200), (310, 90), (290, 220)], fill=(250, 140, 60)); dc.polygon([(270, 140), (300, 60), (300, 160)], fill=(255, 210, 90))
            dc.polygon([(95, 80), (115, 30), (140, 90)], fill=(240, 120, 50)); dc.polygon([(235, 80), (215, 30), (190, 90)], fill=(240, 120, 50))
            dc.ellipse((90, 70, 240, 210), fill=(240, 120, 50)); dc.polygon([(120, 160), (210, 160), (165, 215)], fill=(255, 245, 235))
            dc.ellipse((125, 115, 145, 140), fill=DARK); dc.ellipse((185, 115, 205, 140), fill=DARK)
        else:
            dc.ellipse((110, 90, 220, 200), fill=(250, 250, 250), outline=DARK, width=5); dc.chord((110, 90, 220, 200), 180, 360, fill=(120, 200, 230))
            dc.line((110, 145, 220, 145), fill=DARK, width=5); dc.ellipse((150, 130, 180, 160), fill=WHITE, outline=DARK, width=5)
        paste_c(cd, text_img(lab, LG, 36, fill=DARK), 165, 282, 1.0)
        cx = x + (-170 if i == 0 else (170 if i == 1 else 0)); cy = y - 210 + (400 if i == 2 else 0)
        paste_c(im, cd, cx, cy + 6 * math.sin(T * 2 + i), p, rot=(-5, 4, -2)[i])


def lucha_o_siesta(im, T, u, x=740, y=1150):
    """a la izquierda una criatura con aura y '¡A LUCHAR!'; a la derecha otra comiendo y durmiendo: 'ÑAM… ZZZ'"""
    d = ImageDraw.Draw(im)
    p1 = pop(u, 0.0, 0.3)
    if p1 > 0:
        lx = x - 200; glow(im, lx, y - 40, 170, (255, 200, 80), int(90 + 30 * math.sin(T * 1.5)), 40)
        _bicho(d, lx, y - 40 + 8 * math.sin(T * 5), 0.9, (250, 200, 90)); paste_c(im, pill("¡A LUCHAR!", 50, fg=DARK, bg=YEL), lx, y + 150, p1, rot=-5)
    p2 = pop(u, 0.9, 0.3)
    if p2 > 0:
        rx = x + 210; d.ellipse((rx - 120, y + 60, rx + 20, y + 100), fill=(200, 60, 60))
        food = 1 - clamp((u - 1.0) / 0.8); d.ellipse((rx - 105, y + 50 - 20 * food, rx + 5, y + 80), fill=(170, 120, 70))
        _bicho(d, rx + 40, y - 40, 0.8, (200, 220, 250), dormido=u > 1.6)
        paste_c(im, pill("ÑAM... ZZZ" if u > 1.6 else "ÑAM ÑAM", 50, fg=DARK, bg=WHITE), rx, y + 170, p2, rot=4)
        if u > 1.6:
            for j in range(3):
                v = (u * 0.6 + j / 3) % 1; paste_c(im, text_img("Z", LG, 50 + 20 * j, fill=WHITE, stroke=5), rx + 120 + 80 * v, y - 160 - 220 * v, 1 - 0.6 * v)


def favorita(im, T, u, x=760, y=1180):
    """criatura en un podio con corona y un medidor de corazones que se llena: 'LA FAVORITA'"""
    d = ImageDraw.Draw(im)
    d.rectangle((x - 180, y + 60, x + 180, y + 260), fill=(250, 200, 70)); d.rectangle((x - 180, y + 60, x + 180, y + 90), fill=(220, 170, 40))
    paste_c(im, text_img("1", LG, 120, fill=WHITE, stroke=6), x, y + 170, 1.0)
    _bicho(d, x, y - 40 + 6 * math.sin(T * 3), 0.95, (250, 230, 120))
    k = ease_out(clamp(u / 0.5)); cy = y - 280 - 120 * (1 - k)
    d.polygon([(x - 70, cy + 40), (x - 80, cy - 30), (x - 35, cy + 5), (x, cy - 45), (x + 35, cy + 5), (x + 80, cy - 30), (x + 70, cy + 40)], fill=YEL, outline=(180, 120, 20))
    n = min(5, int(u / 0.3))
    for j in range(5): heart(d, x - 240 + j * 120, y - 470, 40, (240, 70, 110) if j < n else (220, 220, 230))
    if n >= 5: paste_c(im, pill("LA FAVORITA", 62, fg=WHITE, bg=(240, 70, 110)), x, y + 350, pop(u, 1.6, 0.3), rot=-4)


def reloj_doce(im, T, u, x=760, y=1110):
    """reloj digital 23:59:55 → 00:00:00 y luego '¡2027!' (cambio lento, sin destellos)"""
    d = ImageDraw.Draw(im); s = 55 + min(5, int(u / 0.25))
    txt = "00:00:00" if s >= 60 else f"23:59:{s:02d}"
    d.rounded_rectangle((x - 320, y - 130, x + 320, y + 130), radius=30, fill=(20, 20, 30), outline=(90, 90, 110), width=8)
    paste_c(im, text_img(txt, LG, 120, fill=(255, 90, 90) if s < 60 else YEL), x, y, 1.0)
    if s >= 60: paste_c(im, text_img("¡2027!", LG, 150, fill=YEL, stroke=10), x, y + 260, pop(u, 1.3, 0.4), rot=-5)


def fiesta_vs_sofa(im, T, u, x=740, y=1130):
    """dos paneles: FIESTA (gorro y confeti) vs SOFÁ + MANTA (sofá, manta y tele con EP. 1); gana el sofá"""
    d = ImageDraw.Draw(im)
    for i in range(2):
        p = pop(u, i * 0.8, 0.3)
        if p <= 0: continue
        c = Image.new("RGBA", (330, 460), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 330, 460), radius=26, fill=(250, 240, 255) if i == 0 else (40, 44, 70), outline=DARK, width=6)
        if i == 0:
            dc.polygon([(165, 60), (100, 260), (230, 260)], fill=(240, 80, 120)); dc.ellipse((150, 45, 180, 75), fill=YEL)
            for j in range(3): dc.line((110 + j * 20, 260 - j * 70, 220 - j * 20, 260 - j * 70), fill=YEL, width=8)
            rnd = random.Random(5)
            for _ in range(20): x_, y_ = rnd.uniform(20, 310), rnd.uniform(40, 360); dc.rectangle((x_, y_, x_ + 14, y_ + 8), fill=rnd.choice([(250, 200, 60), (90, 160, 240), (120, 200, 120)]))
        else:
            dc.rectangle((60, 60, 270, 190), fill=(20, 20, 26)); dc.rectangle((72, 72, 258, 178), fill=(90, 150, 230)); paste_c(c, text_img("EP. 1", LG, 50, fill=WHITE), 165, 125, 1.0)
            dc.rounded_rectangle((40, 250, 290, 360), radius=30, fill=(170, 80, 70)); dc.rounded_rectangle((70, 230, 260, 300), radius=24, fill=(230, 200, 120))
            for j in range(5): dc.line((80 + j * 40, 235, 80 + j * 40, 300), fill=(200, 160, 90), width=5)
        paste_c(c, text_img(("FIESTA", "SOFÁ + MANTA")[i], LG, 46, fill=DARK if i == 0 else WHITE), 165, 410, 1.0)
        win = i == 1 and u > 1.6
        paste_c(im, c, x + (-180 if i == 0 else 180), y + (-20 * math.sin(T * 3) if win else 0), p * (1.08 if win else (0.9 if (i == 0 and u > 1.6) else 1.0)), rot=(-4, 4)[i])
    if u > 0.6: paste_c(im, text_img("VS", LG, 90, fill=YEL, stroke=8), x, y - 40, pop(u, 0.6, 0.3))
    if u > 1.6: paste_c(im, text_img("¡ESTE!", LG, 64, fill=YEL, stroke=6), x + 180, y - 300, pop(u, 1.6, 0.3), rot=6)


def uvas_caps(im, T, u, x=760, y=1110):
    """doce uvas que van saliendo una a una con su número; entre una y otra, '+1 CAP'"""
    d = ImageDraw.Draw(im); n = min(12, int(u / 0.17) + 1)
    for i in range(n):
        cx = x - 270 + (i % 4) * 180; cy = y - 220 + (i // 4) * 190
        d.ellipse((cx - 60, cy - 60, cx + 60, cy + 60), fill=(150, 200, 90)); d.ellipse((cx - 30, cy - 40, cx - 6, cy - 16), fill=(200, 240, 150))
        d.line((cx, cy - 60, cx + 12, cy - 90), fill=(100, 70, 40), width=8)
        paste_c(im, text_img(str(i + 1), LG, 54, fill=DARK), cx, cy + 8, 1.0)
    if n >= 4: paste_c(im, pill("+1 CAP", 66, fg=DARK, bg=YEL), x, y + 450, 1.0 + 0.05 * math.sin(T * 5), rot=-5)


V = {}
# 1) OBJETOS PERDIDOS — Akane, voz st0, APP (¿cómo se llamaba ese anime? Apúntalo en Mi Lista)
V["01_olvidar_nombre"] = ("akane", "st0", "lofi5", "app", [
    ("¿Cómo se llamaba *ese anime*?", "¿Cómo se llamaba… ese anime?"),
    ("Te acuerdas de *todo*: el chico, la espada… *el gato que hablaba*.", "Te acuerdas de todo: el chico, la espada… el gato que hablaba."),
    ("Pero el *nombre*… *nada*. Ni buscando *dos horas*.", "Pero el nombre… nada. Ni buscando, dos horas."),
    ("Apúntalo en *Mi Lista* de *Manga Tracker*… y *no se te olvida* nunca más.", "Apúntalo en Mi Lista, de Manga Tráquer… y no se te olvida nunca más."),
    ("¿Qué anime buscaste sin saber el nombre? Dímelo.", "¿Qué anime buscaste… sin saber el nombre? Dímelo.")], [
    ([0], punch(A("perdidos", [K(0.0, "shock", "shock", O), K(0.7, "scratch", "confused")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: se_busca(im, T, u + 0.3, x=750, y=1170), front=True, t=0.0),
                   dict(k="big", txt="¿CÓMO SE LLAMABA", y=540, size=118, t=-0.12), dict(k="big", txt="ESE ANIME?", y=700, size=150, t=0.05)])), 0),
    ([1], A("perdidos", [K(0.0, "finger_up", "happy", PR), K(q(0, 0.55), "present", "proud", OR_)], cx=230, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: recuerdos(im, T, u, x=740, y=1120), t=0.05)]), 0),
    ([2], A("perdidos_noche", [K(0.0, "phone_stand", "neutral"), K(q(0, 0.6), "shrug", "tired", O)], cx=230, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: buscador(im, T, u, x=740, y=1100), t=0.05)], fx=[dict(k="qmarks", t=q(0, 0.4))]), 0),
    ([3], A_app2(*MILISTA, "perdidos", callout=(0.09, 0.594, "APUNTADO", q(0, 0.5))), 0),
    ([4], A_preg2("¿QUÉ ANIME BUSCASTE SIN SABER EL NOMBRE?", "perdidos", sub="TE LEO", logo=True), 1.4)])

# 2) REDACCIÓN — Kaoru, voz st5, CONTENIDO (el peor spoiler que te han hecho en los comentarios)
V["02_spoiler_comentarios"] = ("kaoru", "st5", "lofi11", "contenido", [
    ("¡Te han hecho *spoiler*… en los *comentarios*!", "¡Te han hecho espóiler… en los comentarios!"),
    ("Tú solo querías ver *un vídeo gracioso*…", "Tú solo querías ver… un vídeo gracioso…"),
    ("Y el primer comentario: *¡no puedo creer que muera!*", "Y el primer comentario: ¡No puedo creer que muera!"),
    ("Doscientos capítulos por delante… y ya sabes *el final*.", "Doscientos capítulos por delante… y ya sabes el final."),
    ("¿Cuál es el peor spoiler que te han hecho? Cuéntalo… sin spoilers.", "¿Cuál es el peor espóiler que te han hecho? Cuéntalo… sin espóilers.")], [
    ([0], punch(A("redaccion", [K(0.0, "shock", "shock", O), K(0.8, "shock", "cry", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: movil_spoiler(im, T, u + 0.2, x=750, y=1170), front=True, t=0.0),
                   dict(k="big", txt="SPOILER EN LOS", y=540, size=130, t=-0.12), dict(k="big", txt="COMENTARIOS", y=700, size=145, t=0.05)])), 0),
    ([1], A("redaccion", [K(0.0, "phone_stand", "happy"), K(q(0, 0.5), "phone_stand", "wink")], cx=230, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: movil_risas(im, T, u, x=750, y=1150), t=0.05)]), 0),
    ([2], A("redaccion_noche", [K(0.0, "phone_stand", "neutral"), K(q(0, 0.45), "shock", "shock", O)], cx=230, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: comentario_bomba(im, T, u, x=750, y=1110), t=0.05)]), 0),
    ([3], A("redaccion_noche", [K(0.0, "sit_wait", "cry"), K(q(0, 0.6), "sit", "tired")], cx=250, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: barra_caps(im, T, u, x=740, y=1050), t=0.05)]), 0),
    ([4], A_preg2("¿EL PEOR SPOILER QUE TE HAN HECHO?", "redaccion", sub="SIN SPOILERS"), 1.4)])

# 3) REFUGIO DE ANIMALES — Hikari, voz st4, CONTENIDO (¿qué mascota de anime adoptarías?)
V["03_mascota_anime"] = ("hikari", "st4", "lofi13", "contenido", [
    ("¿Qué *mascota de anime*… adoptarías?", "¿Qué mascota de anime… adoptarías?"),
    ("Hay *gatos que hablan*, *zorros mágicos*… y criaturas que caben *en el bolsillo*.", "Hay gatos que hablan, zorros mágicos… y criaturas que caben en el bolsillo."),
    ("Unas te ayudan a *luchar*… y otras solo *comen y duermen*.", "Unas te ayudan a luchar… y otras, solo comen y duermen."),
    ("Y casi siempre… son *las favoritas* de la serie.", "Y casi siempre… son las favoritas de la serie."),
    ("¿Qué mascota de anime adoptarías tú? Dímelo.", "¿Qué mascota de anime adoptarías tú? Dímelo.")], [
    ([0], punch(A("refugio", [K(0.0, "arms_up", "happy", O), K(0.8, "clap", "happy")], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: caja_adopcion(im, T, u + 0.3, x=760, y=1250), front=True, t=0.0),
                   dict(k="big", txt="¿QUÉ MASCOTA", y=540, size=140, t=-0.12), dict(k="big", txt="ADOPTARÍAS?", y=700, size=145, t=0.05)])), 0),
    ([1], A("refugio", [K(0.0, "present", "happy", OR_), K(q(0, 0.5), "point_r", "wink", PR)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: tres_criaturas(im, T, u, x=740, y=1120), t=0.05)]), 0),
    ([2], A("refugio_tarde", [K(0.0, "finger_up", "proud", PR), K(q(0, 0.55), "shrug", "smug", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: lucha_o_siesta(im, T, u, x=740, y=1160), t=0.05)]), 0),
    ([3], A("refugio_tarde", [K(0.0, "point_r", "happy", PR), K(q(0, 0.6), "clap", "proud")], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: favorita(im, T, u, x=760, y=1180), t=0.05)], fx=[dict(k="hearts", t=q(0, 0.5))]), 0),
    ([4], A_preg2("¿QUÉ MASCOTA DE ANIME ADOPTARÍAS?", "refugio", sub="TE LEO"), 1.4)])

# 4) FERIA CON NORIA — Daigo, voz st5, APP (tu lista de anime para Nochevieja: listas personalizadas)
V["04_lista_nochevieja"] = ("daigo", "st5", "lofi19", "app", [
    ("Tu lista de anime… para *Nochevieja*.", "Tu lista de anime… para Nochevieja."),
    ("Unos se van *de fiesta*… y otros: *sofá, manta*… y maratón.", "Unos… se van de fiesta. Y otros: sofá, manta… y maratón."),
    ("Las *doce uvas*… y entre una y otra, *un capítulo más*.", "Las doce uvas… y entre una y otra… un capítulo más."),
    ("En *Manga Tracker* te haces *una lista* solo para esa noche… *pública o privada*.", "En Manga Tracker te haces una lista solo para esa noche… pública, o privada."),
    ("¿Qué anime verías para despedir el año? Dímelo.", "¿Qué anime verías para despedir el año? Dímelo.")], [
    ([0], punch(A("noria_noche", [K(0.0, "arms_up", "happy", O), K(0.8, "point_r", "wink", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: reloj_doce(im, T, u + 0.9, x=750, y=1150), front=True, t=0.0),
                   dict(k="big", txt="TU LISTA DE ANIME", y=540, size=118, t=-0.12), dict(k="big", txt="PARA NOCHEVIEJA", y=700, size=125, t=0.05)])), 0),
    ([1], A("noria", [K(0.0, "wave", "happy", O), K(q(0, 0.55), "point_r", "smug", PR)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: fiesta_vs_sofa(im, T, u, x=740, y=1170), t=0.05)]), 0),
    ([2], A("noria_noche", [K(0.0, "finger_up", "happy", PR), K(q(0, 0.55), "clap", "happy")], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: uvas_caps(im, T, u, x=720, y=1100), t=0.05)]), 0),
    ([3], A_app2(*LISTAS, "noria", callout=(0.40, 0.35, "MIS LISTAS", q(0, 0.45))), 0),
    ([4], A_preg2("¿QUÉ ANIME VERÍAS PARA DESPEDIR EL AÑO?", "noria_noche", sub="TE LEO", logo=True), 1.4)])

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
