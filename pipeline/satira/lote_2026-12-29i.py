# Lote del 29/12/2026 (tarea diaria automática): lote de RESERVA de 4 vídeos "todo animado" porque no quedan capítulos 1 en Drive (AUTOMATIZACION.md, regla 4b).
# Desde el 28/12 (regla 8) los 4 llevan la app integrada en mitad + cierre con logo. Personaje, escenario, temática y animación distintos en cada vídeo;
# gancho en el fotograma 0; una sola voz por tema (2 chico st5 + chica st0 + chica st4).
# Temas: ultimo_segundo (nota de cada anime) · pasarse_manga (pestaña Manga) · primer_anime_2027 (lista Planificado) · protagonista_denso (recomendaciones para ti).
# Orden de la cola: ultimo_segundo → pasarse_manga → primer_anime_2027 → protagonista_denso.
# Escenarios nuevos: escenarios13.py. Personajes nuevos: looks.py (takeru, sumire, kokoro, yamato).
# Uso: python3 pipeline/satira/lote_2026-12-29i.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios13 as EC13, voz_viva
from looks import LOOKS
EC13.instalar13(); voz_viva.patch(M)
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-29i"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
FICHA_NOTA = (97.3, 97.4); MANGA = (72.0, 74.6); PERFIL = (129.45, 129.55); INICIO = (19.5, 24.0)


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




# ---------- props dibujados (lote 29i) ----------
def _movil(d, x, y, w=200, h=380, scr=(245, 246, 250)):
    d.rounded_rectangle((x - w, y - h, x + w, y + h), radius=44, fill=(20, 20, 26)); d.rounded_rectangle((x - w + 18, y - h + 26, x + w - 18, y + h - 26), radius=28, fill=scr)


def estallido_aura(im, T, u, x=760, y=1150):
    """aura dorada que estalla alrededor de un puño con rayos lentos y '¡AAAH!'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.6))
    glow(im, x, y, int(200 + 160 * k), (255, 210, 80), int(90 + 40 * math.sin(T * 1.5)), 50)
    for j in range(14):
        a = j / 14 * 2 * math.pi + T * 0.4; r0 = 120; r1 = 120 + 330 * k * (0.75 + 0.25 * math.sin(j * 1.7))
        d.line((x + r0 * math.cos(a), y + r0 * math.sin(a), x + r1 * math.cos(a), y + r1 * math.sin(a)), fill=(255, 230, 120), width=10)
    d.rounded_rectangle((x - 95, y - 80, x + 95, y + 80), radius=46, fill=(240, 196, 156), outline=DARK, width=6)
    for j in range(3): d.line((x - 40, y - 45 + j * 45, x + 90, y - 45 + j * 45), fill=DARK, width=5)
    if k >= 1: paste_c(im, text_img("¡AAAH!", LG, 120, fill=YEL, stroke=8), x, y + 330, pop(u, 0.6, 0.3), rot=-6)


def barra_vida(im, T, u, x=760, y=1120):
    """barra de VIDA que baja a golpes (¡PAM!) hasta el 1 %"""
    d = ImageDraw.Draw(im); n = len([t for t in (0.2, 0.6, 1.0, 1.4) if u >= t]); f = (1.0, 0.6, 0.3, 0.1, 0.01)[n]
    x0, x1 = x - 320, x + 320
    paste_c(im, text_img("VIDA", LG, 70, fill=WHITE, stroke=6), x0 + 90, y - 110, 1.0)
    d.rounded_rectangle((x0, y - 45, x1, y + 45), radius=45, fill=(60, 60, 70), outline=DARK, width=7)
    col = GREEN if f > 0.5 else ((250, 190, 50) if f > 0.2 else RED)
    d.rounded_rectangle((x0, y - 45, x0 + max(46, (x1 - x0) * f), y + 45), radius=45, fill=col)
    paste_c(im, pill(f"{max(1, int(f * 100))} %", 64, fg=DARK, bg=WHITE), x1 - 90, y - 115, 1.0)
    for i, t in enumerate((0.2, 0.6, 1.0, 1.4)):
        p = pop(u, t, 0.2)
        if 0 < p and u - t < 0.5: paste_c(im, text_img("¡PAM!", LG, 90, fill=YEL, stroke=7), x - 200 + i * 140, y + 220 + (i % 2) * 90, p, rot=(-10, 8, -6, 10)[i])


def pelo_nuevo(im, T, u, x=760, y=1130):
    """cabeza de perfil: el pelo crece de punta y se vuelve dorado con aura; 'NIVEL 2'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp((u - 0.4) / 0.8))
    if k > 0: glow(im, x, y - 60, int(260 * k + 40), (255, 220, 90), int(110 * k), 50)
    hc = tuple(int(a + (b - a) * k) for a, b in zip((30, 26, 30), (250, 210, 60)))
    n = 7
    for j in range(n):
        a = math.pi + (j + 0.5) / n * math.pi; L = 160 + 170 * k
        bx, by = x + 150 * math.cos(a), y - 60 + 150 * math.sin(a)
        tx, ty = x + (150 + L) * math.cos(a - 0.15 * k), y - 60 + (150 + L) * math.sin(a - 0.15 * k)
        d.polygon([(bx - 60 * math.sin(a), by + 60 * math.cos(a)), (tx, ty), (bx + 60 * math.sin(a), by - 60 * math.cos(a))], fill=hc)
    d.ellipse((x - 160, y - 220, x + 160, y + 100), fill=(240, 196, 156), outline=DARK, width=6)
    d.ellipse((x - 150, y - 230, x + 150, y - 90), fill=hc)
    for sx in (-1, 1):
        d.ellipse((x + sx * 60 - 24, y - 70, x + sx * 60 + 24, y - 10), fill=WHITE); d.ellipse((x + sx * 60 - 11, y - 52, x + sx * 60 + 11, y - 26), fill=(30, 140, 90) if k > 0.5 else DARK)
        d.line((x + sx * 30, y - 95, x + sx * 95, y - 85 - 14 * k), fill=DARK, width=10)
    d.line((x - 40, y + 40, x + 40, y + 40), fill=DARK, width=8)
    if k >= 1: paste_c(im, pill("NIVEL 2", 84, fg=DARK, bg=YEL), x, y + 300, pop(u, 1.2, 0.3), rot=-5)


def tele_corte(im, T, u, x=760, y=1110):
    """tele con el anime: la imagen se cierra en una línea (se apaga) y sale el sello 'FIN… ¿Y AHORA?'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp((u - 0.3) / 0.5))
    d.rounded_rectangle((x - 300, y - 230, x + 300, y + 230), radius=36, fill=(40, 40, 50), outline=DARK, width=8)
    d.line((x - 90, y + 230, x - 150, y + 320), fill=(40, 40, 50), width=14); d.line((x + 90, y + 230, x + 150, y + 320), fill=(40, 40, 50), width=14)
    h = 180 * (1 - k)
    if h > 6:
        d.rectangle((x - 260, y - h, x + 260, y + h), fill=(110, 170, 240))
        if h > 60: d.polygon([(x - 50, y - 60), (x - 50, y + 60), (x + 60, y)], fill=WHITE)
    else:
        d.rectangle((x - 260, y - 190, x + 260, y + 190), fill=(10, 10, 16)); w = 260 * (1 - clamp((u - 0.8) / 0.3))
        if w > 4: d.line((x - w, y, x + w, y), fill=WHITE, width=6)
    if u > 1.0: paste_c(im, pill("FIN DE TEMPORADA", 66, fg=WHITE, bg=RED), x, y - 320, pop(u, 1.0, 0.3), rot=-4)
    if u > 1.5: paste_c(im, text_img("¿Y AHORA?", LG, 110, fill=YEL, stroke=8), x, y + 420, pop(u, 1.5, 0.3), rot=4)


def manga_abre(im, T, u, x=760, y=1130):
    """tomo de manga que se abre y suelta páginas volando; etiqueta 'AL MANGA'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 0.6))
    glow(im, x, y, 250, (255, 240, 200), int(70 * k), 50)
    w = 220 * k + 20
    d.polygon([(x, y - 200), (x - w, y - 170), (x - w, y + 210), (x, y + 180)], fill=(250, 248, 240), outline=DARK)
    d.polygon([(x, y - 200), (x + w, y - 170), (x + w, y + 210), (x, y + 180)], fill=(245, 243, 235), outline=DARK)
    d.line((x, y - 200, x, y + 180), fill=DARK, width=6)
    if k > 0.6:
        for side in (-1, 1):
            for j in range(3):
                px0 = x + side * (40 + j * 60); d.rectangle((min(px0, px0 + side * 50), y - 130 + j * 100, max(px0, px0 + side * 50), y - 60 + j * 100), outline=DARK, width=4)
    for j in range(5):
        v = ((u - 0.5) * 0.6 + j / 5) % 1 if u > 0.5 else 0
        if v <= 0: continue
        px = x + (j - 2) * 120 + 60 * math.sin(T * 2 + j); py = y - 220 - 420 * v
        pg = Image.new("RGBA", (90, 120), (250, 250, 245, int(255 * (1 - v)))); ImageDraw.Draw(pg).rectangle((0, 0, 89, 119), outline=(40, 40, 50, int(255 * (1 - v))), width=4)
        paste_c(im, pg, px, py, 1.0, rot=int(60 * math.sin(T * 3 + j)))
    if k >= 1: paste_c(im, pill("AL MANGA", 80, fg=DARK, bg=YEL), x, y + 320, pop(u, 0.6, 0.3), rot=-4)


def lectura_noche(im, T, u, x=760, y=1120):
    """móvil con una página de manga y contador CAP. 61 → 98 que sube solo, con reloj 23:00 → 04:00"""
    d = ImageDraw.Draw(im); _movil(d, x, y, 200, 360, (250, 250, 245))
    for j in range(3):
        for i in range(2): d.rectangle((x - 160 + i * 165, y - 290 + j * 190, x - 10 + i * 165, y - 120 + j * 190), outline=DARK, width=5)
    cap = 61 + min(37, int(u * 14)); hr = (23 + min(5, int(u * 1.9))) % 24
    paste_c(im, pill(f"CAP. {cap}", 70, fg=WHITE, bg=PUR), x, y + 440, 1.0)
    paste_c(im, pill(f"{hr:02d}:00", 60, fg=DARK, bg=WHITE), x + 210, y - 420, 1.0, rot=6)


def fuegos_2027(im, T, u, x=760, y=1080):
    """fuegos artificiales lentos (puntos que se abren y se apagan) y '2027' grande"""
    d = ImageDraw.Draw(im)
    for j, (fx, fy, col, t0) in enumerate(((x - 250, y - 380, (255, 120, 140), 0.0), (x + 220, y - 300, (120, 200, 255), 0.5), (x - 20, y - 520, (255, 220, 90), 1.0))):
        v = ((u - t0) * 0.6) % 1 if u >= t0 else -1
        if v < 0: continue
        r = 40 + 220 * ease_out(v); a = int(255 * (1 - v))
        ov = _ov(im); do = ImageDraw.Draw(ov)
        for i in range(16):
            ang = i / 16 * 2 * math.pi; px, py = fx + r * math.cos(ang), fy + r * math.sin(ang) + 40 * v * v
            do.ellipse((px - 10, py - 10, px + 10, py + 10), fill=col + (a,))
        im.alpha_composite(ov)
    paste_c(im, text_img("2027", LG, 230, fill=YEL, stroke=10), x, y + 120, pop(u, 0.0, 0.3) * (1 + 0.03 * math.sin(T * 3)))


def plan_enero(im, T, u, x=750, y=1130):
    """nota 'PLAN 1 DE ENERO' con casillas: MANTA ✓, MANDARINAS ✓, ANIME… ?"""
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 300, y - 330, x + 300, y + 330), radius=24, fill=(255, 250, 225), outline=DARK, width=7)
    d.rectangle((x - 300, y - 330, x + 300, y - 220), fill=(230, 80, 80)); paste_c(im, text_img("1 DE ENERO", LG, 70, fill=WHITE), x, y - 275, 1.0)
    for i, lab in enumerate(("MANTA", "MANDARINAS", "¿ANIME?")):
        p = pop(u, 0.2 + i * 0.45, 0.25)
        if p <= 0: continue
        cy = y - 120 + i * 150; d.rounded_rectangle((x - 250, cy - 45, x - 160, cy + 45), radius=12, outline=DARK, width=7)
        if i < 2: d.line((x - 238, cy, x - 210, cy + 30, x - 168, cy - 34), fill=GREEN, width=12)
        else: paste_c(im, text_img("?", LG, 80, fill=RED), x - 205, cy, 1.0 + 0.1 * math.sin(T * 4))
        paste_c(im, text_img(lab, LG, 62, fill=DARK), x + 50, cy, p)


def caja_aplazado(im, T, u, x=760, y=1160):
    """caja polvorienta 'PARA LUEGO' con telarañas que se abre y salta una tele con 'EP. 1'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp((u - 0.5) / 0.5))
    d.rectangle((x - 240, y - 60, x + 240, y + 260), fill=(190, 150, 100), outline=DARK, width=7)
    paste_c(im, text_img("PARA LUEGO", LG, 64, fill=DARK), x, y + 110, 1.0)
    for j in range(3): d.ellipse((x - 200 + j * 160, y + 200, x - 170 + j * 160, y + 215), fill=(160, 140, 120))
    if k <= 0:
        d.rectangle((x - 250, y - 90, x + 250, y - 50), fill=(170, 130, 85), outline=DARK, width=7)
        for r in (40, 80): d.arc((x + 240 - r, y - 90 - r, x + 240 + r, y - 90 + r), 90, 180, fill=(230, 230, 235), width=3)
    else:
        d.polygon([(x - 250, y - 60), (x - 250 - 120 * k, y - 200 * k - 60), (x - 230 - 120 * k, y - 220 * k - 60), (x - 230, y - 60)], fill=(170, 130, 85), outline=DARK)
        ty = y - 60 - 300 * k
        d.rounded_rectangle((x - 170, ty - 140, x + 170, ty + 110), radius=26, fill=(40, 40, 50), outline=DARK, width=6)
        d.rectangle((x - 140, ty - 115, x + 140, ty + 85), fill=(110, 170, 240)); paste_c(im, text_img("EP. 1", LG, 90, fill=WHITE, stroke=6), x, ty - 15, 1.0)
        for j in range(4):
            a = j * 1.6 + T; d.line((x + 200 * math.cos(a), ty + 140 * math.sin(a), x + 240 * math.cos(a), ty + 170 * math.sin(a)), fill=YEL, width=8)


def corazones_rebote(im, T, u, x=760, y=1130):
    """corazones que llegan volando y rebotan en una cabeza con '?' sin enterarse"""
    d = ImageDraw.Draw(im)
    d.ellipse((x - 120, y - 120, x + 120, y + 120), fill=(226, 180, 140), outline=DARK, width=6); d.ellipse((x - 130, y - 140, x + 130, y - 20), fill=(90, 56, 36))
    for sx in (-1, 1): d.ellipse((x + sx * 45 - 12, y - 10, x + sx * 45 + 12, y + 14), fill=DARK)
    d.line((x - 30, y + 60, x + 30, y + 60), fill=DARK, width=7)
    paste_c(im, text_img("?", LG, 140, fill=WHITE, stroke=8), x + 170, y - 230, 1.0 + 0.08 * math.sin(T * 3), rot=10)
    for j in range(6):
        v = (u * 0.9 + j / 6) % 1
        if v < 0.5: hx = x + 480 - 360 * (v / 0.5); hy = y - 250 + 140 * j % 300 + 60 * (v / 0.5)
        else: w_ = (v - 0.5) / 0.5; hx = x + 120 + 300 * w_; hy = y - 250 + 140 * j % 300 + 60 - 300 * w_ + 500 * w_ * w_
        heart(d, hx, hy, 42)


def semana_visitas(im, T, u, x=750, y=1120):
    """calendario LUN–DOM con un corazón en cada día y 'x7' al final (viene todos los días)"""
    d = ImageDraw.Draw(im); dias = ("LUN", "MAR", "MIÉ", "JUE", "VIE", "SÁB", "DOM")
    for i, dd in enumerate(dias):
        p = pop(u, i * 0.18, 0.25)
        if p <= 0: continue
        cx = x - 225 + (i % 4) * 150; cy = y - 150 + (i // 4) * 260
        c = Image.new("RGBA", (130, 200), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 130, 200), radius=18, fill=WHITE, outline=DARK, width=5); dc.rectangle((5, 5, 125, 50), fill=(240, 110, 150))
        paste_c(c, text_img(dd, LG, 36, fill=WHITE), 65, 28, 1.0); heart(dc, 65, 125, 32)
        paste_c(im, c, cx, cy, p, rot=(-3, 2, -2, 3, -2, 2, -3)[i])
    if u > 1.4: paste_c(im, pill("x7", 100, fg=WHITE, bg=(240, 110, 150)), x + 230, y + 120, pop(u, 1.4, 0.3), rot=8)


def sonrojo(im, T, u, x=760, y=1100):
    """cara de ella que se pone roja (medidor de sonrojo) y bocadillo de él: '¿TIENES FIEBRE?'"""
    d = ImageDraw.Draw(im); k = ease_out(clamp(u / 1.0))
    d.ellipse((x - 150, y - 260, x + 150, y + 60), fill=(60, 40, 50)); d.rectangle((x - 150, y - 110, x + 150, y + 160), fill=(60, 40, 50))
    d.ellipse((x - 120, y - 220, x + 120, y + 40), fill=(250, 222, 200), outline=DARK, width=6)
    d.ellipse((x - 130, y - 240, x + 130, y - 120), fill=(60, 40, 50))
    for sx in (-1, 1):
        d.arc((x + sx * 50 - 24, y - 110, x + sx * 50 + 24, y - 70), 200, 340, fill=DARK, width=7)
        ov = _ov(im); ImageDraw.Draw(ov).ellipse((x + sx * 70 - 40, y - 60, x + sx * 70 + 40, y - 20), fill=(240, 80, 90, int(220 * k))); im.alpha_composite(ov)
    d = ImageDraw.Draw(im); d.arc((x - 30, y - 30, x + 30, y + 0), 20, 160, fill=DARK, width=6)
    if k > 0.5:
        for j in range(3):
            v = (T * 0.8 + j / 3) % 1; d.arc((x + 140 + j * 20, y - 260 - 80 * v, x + 200 + j * 20, y - 200 - 80 * v), 180, 330, fill=(255, 255, 255), width=6)
    if u > 1.1: paste_c(im, pill("¿TIENES FIEBRE?", 70, fg=DARK, bg=WHITE), x, y + 330, pop(u, 1.1, 0.3), rot=-4)


V = {}
# 1) CRÁTER — Takeru, voz st5, APP (siempre se transforma en el último segundo: nota de cada anime en la ficha)
V["01_ultimo_segundo"] = ("takeru", "st5", "lofi11", "app", [
    ("Siempre se transforma… *en el último segundo*.", "Siempre se transforma… en el último segundo."),
    ("Le dan *una paliza*… y le queda *un uno por ciento* de vida.", "Le dan una paliza… y le queda… un uno por ciento de vida."),
    ("Y justo ahí… *recuerda a sus amigos*… y *¡pelo nuevo!*", "Y justo ahí… recuerda a sus amigos… y, ¡pelo nuevo!"),
    ("¿Y qué nota le pones? En *Manga Tracker* le pones nota *a cada anime*.", "¿Y qué nota le pones? En Manga Tráquer… le pones nota a cada anime."),
    ("¿Qué transformación te puso los pelos de punta?", "¿Qué transformación… te puso los pelos de punta?")], [
    ([0], punch(A("crater", [K(0.0, "arms_up", "shock", O), K(0.8, "finger_up", "proud", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: estallido_aura(im, T, u + 0.4, x=760, y=1180), front=True, t=0.0),
                   dict(k="big", txt="EN EL ÚLTIMO", y=540, size=140, t=-0.12), dict(k="big", txt="SEGUNDO", y=700, size=160, t=0.05)])), 0),
    ([1], A("crater", [K(0.0, "dizzy", "dizzy", O), K(q(0, 0.6), "sit_dizzy", "tired")], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: barra_vida(im, T, u, x=760, y=1080), t=0.05)]), 0),
    ([2], A("crater_oscuro", [K(0.0, "sit_dizzy", "tired"), K(q(0, 0.45), "arms_up", "proud", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: pelo_nuevo(im, T, u, x=770, y=1140), t=0.05)], fx=[dict(k="stars", t=q(0, 0.6))]), 0),
    ([3], A_app2(*FICHA_NOTA, "crater", callout=(0.47, 0.316, "TU NOTA", q(0, 0.45)), mode="still"), 0),
    ([4], A_preg2("¿QUÉ TRANSFORMACIÓN TE PUSO LOS PELOS DE PUNTA?", "crater_oscuro", sub="TE LEO"), 1.4)])

# 2) JARDÍN CON HAMACA — Sumire, voz st0, APP (el anime se acabó a mitad y te pasas al manga: pestaña Manga)
V["02_pasarse_manga"] = ("sumire", "st0", "lofi12", "app", [
    ("El anime *se acabó*… *a mitad de la historia*.", "El anime se acabó… a mitad de la historia."),
    ("Así que haces lo único posible… *te pasas al manga*.", "Así que haces lo único posible… te pasas al manga."),
    ("Buscas el capítulo donde acaba… y sigues *toda la noche*.", "Buscas el capítulo donde acaba… y sigues leyendo, toda la noche."),
    ("En *Manga Tracker* llevas *el anime y el manga*… en la misma app.", "En Manga Tráquer… llevas el anime, y el manga… en la misma app."),
    ("¿Qué anime te hizo pasarte al manga?", "¿Qué anime… te hizo pasarte al manga?")], [
    ([0], punch(A("jardin", [K(0.0, "shock", "shock", O), K(0.8, "shrug", "confused", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tele_corte(im, T, u + 0.5, x=760, y=1150), front=True, t=0.0),
                   dict(k="big", txt="SE ACABÓ", y=540, size=150, t=-0.12), dict(k="big", txt="A MITAD", y=700, size=150, t=0.05)])), 0),
    ([1], A("jardin", [K(0.0, "finger_up", "smug", PR), K(q(0, 0.5), "present", "happy", OR_)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: manga_abre(im, T, u, x=770, y=1120), t=0.05)]), 0),
    ([2], A("jardin_noche", [K(0.0, "sit_phone", "happy"), K(q(0, 0.6), "sit_phone", "tired")], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: lectura_noche(im, T, u, x=780, y=1100), t=0.05)]), 0),
    ([3], A_app2(*MANGA, "jardin", callout=(0.46, 0.165, "MANGA", q(0, 0.45))), 0),
    ([4], A_preg2("¿QUÉ ANIME TE HIZO PASARTE AL MANGA?", "jardin_noche", sub="TE LEO"), 1.4)])

# 3) KOTATSU DE AÑO NUEVO — Kokoro, voz st4, APP (¿cuál será tu primer anime de 2027? lista Planificado)
V["03_primer_anime_2027"] = ("kokoro", "st4", "lofi13", "app", [
    ("¿Cuál será tu *primer anime* de 2027?", "¿Cuál será tu primer anime… de dos mil veintisiete?"),
    ("Año nuevo… *mantita*, *mandarinas*… y *cero planes*.", "Año nuevo… mantita, mandarinas… y cero planes."),
    ("Empieza con ese anime… que llevas *siglos aplazando*.", "Empieza con ese anime… que llevas siglos aplazando."),
    ("En *Manga Tracker* lo dejas en *Planificado*… y el uno de enero, a por él.", "En Manga Tráquer… lo dejas en Planificado… y el uno de enero, a por él."),
    ("¿Cuál será tu primer anime de 2027? Dímelo.", "¿Cuál será tu primer anime de dos mil veintisiete? Dímelo.")], [
    ([0], punch(A("kotatsu_noche", [K(0.0, "arms_up", "happy", O), K(0.8, "point_up_r", "wink", PR)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: fuegos_2027(im, T, u + 0.4, x=760, y=1120), front=True, t=0.0),
                   dict(k="big", txt="TU PRIMER ANIME", y=540, size=125, t=-0.12), dict(k="big", txt="DE 2027", y=700, size=160, t=0.05)])), 0),
    ([1], A("kotatsu", [K(0.0, "sit_happy", "happy"), K(q(0, 0.6), "shrug", "smug", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: plan_enero(im, T, u, x=760, y=1110), t=0.05)]), 0),
    ([2], A("kotatsu", [K(0.0, "scratch", "confused"), K(q(0, 0.55), "shock", "happy", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: caja_aplazado(im, T, u, x=770, y=1200), t=0.05)], fx=[dict(k="sparkle", t=q(0, 0.6))]), 0),
    ([3], A_app2(*PERFIL, "kotatsu", callout=(0.80, 0.577, "PLANIFICADO", q(0, 0.45)), mode="still"), 0),
    ([4], A_preg2("¿CUÁL SERÁ TU PRIMER ANIME DE 2027?", "kotatsu_noche", sub="TE LEO"), 1.4)])

# 4) TIENDA 24 H — Yamato, voz st5, APP (el protagonista que nunca se entera: recomendaciones para ti)
V["04_protagonista_denso"] = ("yamato", "st5", "lofi14", "app", [
    ("El protagonista… que *NUNCA se entera*.", "El protagonista… que nunca se entera."),
    ("Ella viene *todos los días*… y compra *lo mismo*.", "Ella viene todos los días… y compra lo mismo."),
    ("Se pone *roja*… y él le pregunta *si tiene fiebre*.", "Se pone roja… y él le pregunta… si tiene fiebre."),
    ("En *Manga Tracker* tienes *recomendaciones para ti*… y así tú sí que te enteras.", "En Manga Tráquer… tienes recomendaciones para ti… y así, tú sí que te enteras."),
    ("¿El protagonista más denso del anime? Dilo tú.", "¿El protagonista más denso del anime? Dilo tú.")], [
    ([0], punch(A("konbini", [K(0.0, "scratch", "confused"), K(0.8, "shrug", "confused", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: corazones_rebote(im, T, u + 0.3, x=760, y=1160), front=True, t=0.0),
                   dict(k="big", txt="NUNCA", y=540, size=170, t=-0.12), dict(k="big", txt="SE ENTERA", y=710, size=150, t=0.05)])), 0),
    ([1], A("konbini", [K(0.0, "wave", "happy"), K(q(0, 0.55), "present", "happy", OR_)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: semana_visitas(im, T, u, x=760, y=1110), t=0.05)]), 0),
    ([2], A("konbini_noche", [K(0.0, "stand", "neutral"), K(q(0, 0.55), "scratch", "confused")], cx=210, sc=0.8,
            props=[dict(k="draw", fn=lambda im, T, u: sonrojo(im, T, u, x=770, y=1120), t=0.05)]), 0),
    ([3], A_app2(*INICIO, "konbini", callout=(0.28, 0.795, "PARA TI", q(0, 0.4))), 0),
    ([4], A_preg2("¿EL PROTA MÁS DENSO DEL ANIME?", "konbini_noche", sub="DILO TÚ"), 1.4)])

# ---------- 30/12/2026: formato nuevo (regla C de AUTOMATIZACION.md) ----------
# Sello marca() en todas las escenas, la pregunta (A_preg2) corta y cierre A_fin2 con la voz "Manga Tracker. Gratis en Play Store."
import importlib.util as _ilu
_sp = _ilu.spec_from_file_location("lote29j", os.path.join(HERE, "lote_2026-12-29j.py")); _J = _ilu.module_from_spec(_sp); _sp.loader.exec_module(_J)
marca, A_fin2 = _J.marca, _J.A_fin2
_FIN = {"01_ultimo_segundo": "crater", "02_pasarse_manga": "jardin", "03_primer_anime_2027": "kotatsu", "04_protagonista_denso": "konbini"}
for _k, (_lk, _vo, _mu, _ti, _lines, _sc) in list(V.items()):
    _lines = _lines + [("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")]
    _sc = [(ls, marca(sc), ex) for (ls, sc, ex) in _sc[:-1]] + [(_sc[-1][0], marca(_sc[-1][1]), 0.3), ([len(_lines) - 1], A_fin2(_FIN[_k]), 1.6)]
    V[_k] = (_lk, _vo, _mu, _ti, _lines, _sc)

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
