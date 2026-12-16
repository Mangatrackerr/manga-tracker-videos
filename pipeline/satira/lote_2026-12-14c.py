# Lote del 14/12/2026 (tarea diaria automática): 8 vídeos, cada uno con personaje, escenario, temática y animación distintos.
# Revisión del 14/12: "openings" rompió en Instagram (808 comentarios) → 3 temas con la fórmula "dime un X que te sabes / nunca…" (ending_memoria,
# escena_lloras, frase_memoria), 1 de opinión polémica (anime_antes) + 1 de debate (velocidad_x2), preguntas personales también en los de app,
# nada de "di un número", 5 voces de chico (st5) + 3 de chica (st0, st4, st0).
# 4 de contenido + 4 con la app; orden de la cola ya alternado: 17/12 21:00 app → 21/12 14:30 contenido.
# Escenarios nuevos: escenarios7.py. Personajes nuevos: looks.py (koji, gen, fumi, rei, toshi, natsu, yua, akira).
# Uso: python3 pipeline/satira/lote_2026-12-14c.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios7 as EC7, voz_viva
from looks import LOOKS
EC7.instalar7(); voz_viva.patch(M)
M.SUBS += [("endings", "éndings"), ("ending", "énding"), ("openings", "ópenings"), ("x2", "por dos")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-14c"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
PERFIL_YO = (127.7, 127.8); LISTAS = (105.0, 107.4); MILISTA = (90.1, 92.6); FICHA = (13.5, 17.5)


# ---------- utilidades de escena (igual que en el lote 10b) ----------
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


# ---------- props dibujados (lote 14c) ----------
def repetir(im, T, u, x=800, y=1050, maxn=10):
    """flecha circular de 'repetir' que gira y un contador x1 → x10 dentro"""
    d = ImageDraw.Draw(im); R = 210; a0 = (u * 260) % 360
    d.arc((x - R, y - R, x + R, y + R), a0, a0 + 300, fill=YEL, width=34)
    ang = math.radians(a0 + 300); hx, hy = x + R * math.cos(ang), y + R * math.sin(ang); t_ = ang + math.pi / 2
    d.polygon([(hx + 60 * math.cos(t_), hy + 60 * math.sin(t_)), (hx + 45 * math.cos(ang), hy + 45 * math.sin(ang)), (hx - 45 * math.cos(ang), hy - 45 * math.sin(ang))], fill=YEL)
    n = 1 + int((maxn - 1) * ease_out(min(1, u / 1.4)))
    paste_c(im, text_img(f"x{n}", LG, 150, fill=WHITE, stroke=8), x, y + 8, 1 + 0.08 * math.sin(T * 6))


def palomitas(im, T, u, x=820, y=1350):
    """cubo de palomitas con palomitas que saltan"""
    d = ImageDraw.Draw(im); yy = y + 6 * math.sin(T * 2)
    for j in range(7):
        v = (u * 1.4 + j / 7) % 1; px = x - 90 + j * 30 + 40 * math.sin(j * 2.1) * v; py = yy - 180 - 260 * v + 420 * v * v
        d.ellipse((px - 22, py - 18, px + 22, py + 18), fill=(255, 250, 220)); d.ellipse((px - 10, py - 26, px + 12, py - 4), fill=(255, 240, 190))
    for j in range(9): d.ellipse((x - 140 + j * 32, yy - 220 + 14 * math.sin(j * 1.7), x - 90 + j * 32, yy - 160), fill=(255, 248, 215))
    d.polygon([(x - 150, yy - 180), (x + 150, yy - 180), (x + 115, yy + 160), (x - 115, yy + 160)], fill=(250, 250, 250))
    for j in range(5):
        xa = x - 150 + j * 60 + 30; d.polygon([(xa - 15, yy - 180), (xa + 15, yy - 180), (xa + 10, yy + 160), (xa - 10, yy + 160)], fill=(220, 50, 50))


def corazon_crece(im, T, u, x=800, y=1050):
    """corazón que late y crece un poco con cada '+1'"""
    k = min(4, int(u / 0.5)); s = 1 + 0.12 * k + 0.05 * math.sin(T * 7); d = ImageDraw.Draw(im); r = 110 * s
    d.ellipse((x - r, y - r, x + 2, y + r * 0.4), fill=(240, 70, 110)); d.ellipse((x - 2, y - r, x + r, y + r * 0.4), fill=(240, 70, 110))
    d.polygon([(x - r * 0.98, y - r * 0.05), (x + r * 0.98, y - r * 0.05), (x, y + r * 1.25)], fill=(240, 70, 110))
    for j in range(k):
        v = min(1, (u - (j + 1) * 0.5) / 0.8)
        if 0 <= v < 1: paste_c(im, text_img("+1", LG, 90, fill=YEL, stroke=6), x + 180 + j * 20, y - 120 - v * 260, 1.0)


def vinilo(im, T, u, x=800, y=1120):
    """disco de vinilo que entra rodando y gira, con notas que salen"""
    k = ease_out(min(1, u / 0.4)); xx = x + (1 - k) * 900; d = ImageDraw.Draw(im); R = 240
    d.ellipse((xx - R, y - R, xx + R, y + R), fill=(24, 24, 28))
    for rr in range(70, R, 26): d.ellipse((xx - rr, y - rr, xx + rr, y + rr), outline=(50, 50, 56), width=3)
    a = u * 5; d.arc((xx - R + 20, y - R + 20, xx + R - 20, y + R - 20), math.degrees(a), math.degrees(a) + 40, fill=(110, 110, 120), width=8)
    d.ellipse((xx - 70, y - 70, xx + 70, y + 70), fill=(240, 90, 120)); d.ellipse((xx - 12, y - 12, xx + 12, y + 12), fill=(20, 20, 20))
    for j in range(5):
        v = (u * 0.8 + j / 5) % 1; note(d, xx - 200 + j * 100 + 30 * math.sin(T * 2 + j), y - R - 40 - v * 400, [(255, 220, 90), (120, 220, 255), (255, 120, 180)][j % 3])


def barras_vs(im, T, u, x=800, y=1450, a="OPENINGS", b="ENDINGS"):
    """dos barras: la de los openings sube enseguida; la de los endings, tarde pero hasta arriba"""
    d = ImageDraw.Draw(im); ha = 520 * ease_out(min(1, u / 0.5)); hb = 140 + 400 * ease_out(clamp((u - 1.2) / 0.6))
    for dx, h, c, lab in ((-150, ha, (120, 180, 255), a), (150, hb, (255, 120, 160), b)):
        d.rounded_rectangle((x + dx - 100, y - h, x + dx + 100, y), radius=20, fill=c); d.rectangle((x + dx - 100, y - 20, x + dx + 100, y), fill=c)
        paste_c(im, pill(lab, 46, fg=DARK, bg=WHITE), x + dx, y + 60)
    if u > 1.8: paste_c(im, text_img("¡EH!", LG, 90, fill=YEL, stroke=6), x + 150, y - hb - 70, pop(u, 1.8, 0.3))


def creditos(im, T, u, x=800, y=1050):
    """pantalla con créditos que suben despacio (líneas abstractas) y un botón 'siguiente' sin pulsar"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 260, y - 330, x + 260, y + 250), radius=24, fill=(14, 14, 22), outline=(80, 80, 100), width=8)
    paste_c(im, text_img("FIN", LG, 70, fill=WHITE), x, y - 270)
    for j in range(9):
        yy = y + 230 - ((u * 110 + j * 70) % 520)
        if y - 210 < yy < y + 220: w_ = 100 + (j * 53) % 120; d.rounded_rectangle((x - w_, yy, x + w_, yy + 18), radius=9, fill=(200, 200, 220))
    paste_c(im, pill("SIGUIENTE", 44, fg=WHITE, bg=(90, 90, 110)), x + 120, y + 330, 1.0)
    paste_c(im, text_img("X", LG, 110, fill=(240, 70, 80), stroke=6), x + 120, y + 330, pop(u, 0.8, 0.3))


def ecg(im, T, u, x=800, y=1100):
    """monitor de latidos: picos normales… y la línea se queda plana un momento"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 300, y - 200, x + 300, y + 200), radius=24, fill=(10, 30, 24), outline=(60, 120, 100), width=8)
    pts = []; plano = 0.9 < u < 1.8
    for i in range(0, 560, 6):
        xx = x - 280 + i; ph = (i + u * 300) % 140
        yy = y if plano and i > 280 else y - (120 if 60 < ph < 66 else -50 if 66 <= ph < 72 else 0)
        pts.append((xx, yy))
    d.line(pts, fill=(120, 255, 170), width=7)
    r = 70 * (1.15 if (u * 2.2) % 1 < 0.2 and not plano else 1.0); hx, hy = x, y - 330
    d.ellipse((hx - r, hy - r, hx + 2, hy + r * 0.4), fill=(240, 70, 110)); d.ellipse((hx - 2, hy - r, hx + r, hy + r * 0.4), fill=(240, 70, 110))
    d.polygon([(hx - r * 0.98, hy - r * 0.05), (hx + r * 0.98, hy - r * 0.05), (hx, hy + r * 1.25)], fill=(240, 70, 110))


def paraguas(im, T, u, x0=820, y0=1200):
    """paraguas que se da la vuelta con el viento y sale volando"""
    v = u * 0.9; x = x0 + 420 * v; y = y0 - 600 * v + 200 * v * v; rot = 25 + 160 * min(1, v)
    pz = Image.new("RGBA", (420, 420), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz)
    dz.pieslice((10, 40, 410, 360), 180, 360, fill=(240, 80, 110));
    for j in range(5): dz.pieslice((10 + j * 80, 170, 90 + j * 80, 230), 0, 180, fill=(0, 0, 0, 0))
    dz.line((210, 200, 210, 390), fill=(60, 60, 70), width=12); dz.arc((170, 350, 230, 410), 0, 180, fill=(60, 60, 70), width=12)
    paste_c(im, pz.rotate(-rot, expand=True), x, y, 1.0)


def barra_progreso(im, T, u, x=W / 2 + 120, y=1050):
    """reproductor: la barra avanza hasta casi el final y aparece el aviso 'AHÍ VIENE'"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 330, y - 230, x + 330, y + 190), radius=24, fill=(20, 20, 30), outline=(90, 90, 110), width=8)
    d.polygon([(x - 50, y - 110), (x - 50, y + 10), (x + 60, y - 50)], fill=(240, 240, 250))
    p = min(0.93, 0.35 + 0.6 * ease_out(min(1, u / 1.2))); x0, x1 = x - 290, x + 290; yb = y + 110
    d.rounded_rectangle((x0, yb - 10, x1, yb + 10), radius=10, fill=(80, 80, 96)); d.rounded_rectangle((x0, yb - 10, x0 + (x1 - x0) * p, yb + 10), radius=10, fill=(240, 70, 90))
    d.ellipse((x0 + (x1 - x0) * p - 20, yb - 20, x0 + (x1 - x0) * p + 20, yb + 20), fill=WHITE)
    if u > 1.0: paste_c(im, pill("AHÍ VIENE…", 60, fg=DARK, bg=YEL), x, y - 330, pop(u, 1.0, 0.3), rot=-4)


def panuelos(im, T, u, x=820, y=1350):
    """caja de pañuelos que va soltando pañuelos hacia arriba"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 170, y - 90, x + 170, y + 110), radius=18, fill=(120, 190, 240)); d.ellipse((x - 70, y - 110, x + 70, y - 70), fill=(60, 110, 170))
    for j in range(6):
        v = (u * 0.9 + j / 6) % 1; px = x + 160 * math.sin(j * 2.3 + v * 3); py = y - 120 - v * 700
        pz = Image.new("RGBA", (130, 130), (0, 0, 0, 0)); ImageDraw.Draw(pz).polygon([(10, 30), (120, 10), (110, 120), (20, 110)], fill=(255, 255, 255, 235))
        paste_c(im, pz.rotate(v * 200 + j * 40, expand=True), px, py, 0.9)
    d.polygon([(x - 40, y - 100), (x, y - 220 + 15 * math.sin(T * 3)), (x + 50, y - 100)], fill=(255, 255, 255))


def tele_cae(im, T, u, x=820, y=1180):
    """televisión antigua de tubo que cae de golpe sobre un pedestal (ondas al impactar)"""
    d = ImageDraw.Draw(im); d.rectangle((x - 170, y + 160, x + 170, y + 560), fill=(240, 236, 226)); d.rectangle((x - 200, y + 140, x + 200, y + 180), fill=(220, 214, 200))
    t = min(1, u / 0.25); yy = -400 + (y + 400) * t * t
    d.rounded_rectangle((x - 200, yy - 150, x + 200, yy + 150), radius=30, fill=(130, 90, 60)); d.rounded_rectangle((x - 170, yy - 120, x + 90, yy + 120), radius=40, fill=(60, 80, 90))
    d.arc((x - 150, yy - 100, x + 40, yy + 60), 200, 260, fill=(200, 220, 230), width=8)
    for j in range(2): d.ellipse((x + 115, yy - 90 + j * 80, x + 165, yy - 40 + j * 80), fill=(60, 40, 30))
    d.line((x - 60, yy - 150, x - 130, yy - 260), fill=(60, 60, 70), width=6); d.line((x + 20, yy - 150, x + 100, yy - 270), fill=(60, 60, 70), width=6)
    if u > 0.25:
        v = min(1, (u - 0.25) / 0.5)
        for j in range(2):
            R = 210 + 260 * v + j * 60; ov = _ov(im)
            ImageDraw.Draw(ov).ellipse((x - R, y + 150 - R * 0.2, x + R, y + 150 + R * 0.2), outline=(255, 255, 255, int(200 * (1 - v))), width=8); im.alpha_composite(ov)


def vitrina_cinta(im, T, u, x=820, y=1150):
    """vitrina de museo con una cinta de vídeo antigua dentro y su cartelito"""
    d = ImageDraw.Draw(im); d.rectangle((x - 180, y + 120, x + 180, y + 520), fill=(240, 236, 226))
    k = ease_out(min(1, u / 0.4)); ty = y + (1 - k) * -500
    d.rounded_rectangle((x - 150, ty - 50, x + 150, ty + 110), radius=10, fill=(30, 30, 34)); d.rectangle((x - 110, ty - 20, x + 110, ty + 40), fill=(240, 240, 230))
    for cx in (x - 60, x + 60): d.ellipse((cx - 30, ty + 50, cx + 30, ty + 110), fill=(70, 70, 76)); d.ellipse((cx - 10, ty + 70, cx + 10, ty + 90), fill=(30, 30, 34))
    ov = _ov(im); ImageDraw.Draw(ov).rectangle((x - 200, y - 200, x + 200, y + 130), fill=(200, 230, 255, 60), outline=(255, 255, 255, 200), width=6); im.alpha_composite(ov)
    d.polygon([(x - 160, y - 180), (x - 120, y - 180), (x - 190, y + 100), (x - 196, y + 60)], fill=(255, 255, 255))
    paste_c(im, pill("CLÁSICO", 42, fg=DARK, bg=(245, 230, 190)), x, y + 230)


def pantalla_hd(im, T, u, x=800, y=1050):
    """pantalla plana moderna con un paisaje de colores que se mueve y destellos lentos"""
    k = ease_out(min(1, u / 0.4)); d = ImageDraw.Draw(im); w_, h_ = 320 * k + 10, 200 * k + 10
    d.rounded_rectangle((x - w_ - 16, y - h_ - 16, x + w_ + 16, y + h_ + 16), radius=16, fill=(20, 20, 24)); d.rectangle((x - 10, y + h_ + 16, x + 10, y + h_ + 120), fill=(20, 20, 24))
    d.rounded_rectangle((x - 120, y + h_ + 110, x + 120, y + h_ + 136), radius=10, fill=(20, 20, 24))
    if k < 0.9: return
    sky = Image.new("RGBA", (int(2 * w_), int(2 * h_)), (90, 160, 255, 255)); ds = ImageDraw.Draw(sky)
    ds.ellipse((420 + 40 * math.sin(T * 0.6), 40, 540 + 40 * math.sin(T * 0.6), 160), fill=(255, 230, 120))
    for j in range(4): ds.polygon([(j * 200 - 60 - (T * 30) % 200, 2 * h_), (j * 200 + 80 - (T * 30) % 200, 150), (j * 200 + 220 - (T * 30) % 200, 2 * h_)], fill=(70, 130 + j * 20, 120))
    im.alpha_composite(sky, (int(x - w_), int(y - h_)))
    for j in range(4):
        a = T * 1.5 + j; star(d, x - w_ + 60 + j * 170, y - h_ - 60 - 20 * math.sin(a), 22 + 6 * math.sin(a), (255, 245, 200))


def tarta12(im, T, u, x=800, y=1250):
    """tarta con doce velas y llamitas que se mecen despacio"""
    d = ImageDraw.Draw(im); k = ease_out(min(1, u / 0.4)); yy = y + (1 - k) * 700
    d.rounded_rectangle((x - 260, yy - 60, x + 260, yy + 160), radius=30, fill=(250, 220, 230)); d.rectangle((x - 260, yy - 60, x + 260, yy - 10), fill=(240, 120, 150))
    for j in range(6): d.ellipse((x - 250 + j * 90, yy - 40, x - 190 + j * 90, yy + 10), fill=(240, 120, 150))
    d.ellipse((x - 300, yy + 140, x + 300, yy + 200), fill=(240, 240, 240))
    for j in range(12):
        cx = x - 220 + j * 40; d.rectangle((cx - 7, yy - 150, cx + 7, yy - 60), fill=[(120, 200, 255), (255, 210, 90), (150, 230, 150)][j % 3])
        sw = 5 * math.sin(T * 3 + j); d.ellipse((cx - 10 + sw, yy - 190, cx + 10 + sw, yy - 152), fill=(255, 200, 80))
    paste_c(im, text_img("12", LG, 120, fill=(240, 120, 150), stroke=6), x, yy + 60)


def recetas(im, T, u, x0=820, y0=1150, n=8):
    """hojas de receta que salen disparadas (todas con lo mismo escrito)"""
    rnd = random.Random(21)
    for j in range(n):
        a = rnd.uniform(-2.6, -0.5); sp = rnd.uniform(500, 900); v = min(1.4, u * 1.1 + j * 0.05)
        pz = Image.new("RGBA", (200, 260), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rectangle((0, 0, 200, 260), fill=(250, 252, 255), outline=(120, 170, 220), width=6)
        dz.rectangle((0, 0, 200, 50), fill=(120, 170, 220)); pz.alpha_composite(text_img("Rx", LG, 40, fill=WHITE), (12, 4))
        for q_ in range(4): dz.line((20, 80 + q_ * 40, 180, 80 + q_ * 40), fill=(170, 180, 200), width=5)
        paste_c(im, pz.rotate(v * rnd.uniform(-200, 200), expand=True), x0 + math.cos(a) * sp * v, y0 + math.sin(a) * sp * v + 500 * v * v, 0.9)


def receta_grande(im, T, u, x=800, y=1120):
    """una receta grande que entra deslizando; en la línea pone 'EL DE SIEMPRE' (repetido)"""
    k = ease_out(min(1, u / 0.4)); yy = y + (1 - k) * 900 + 6 * math.sin(T * 2); d = ImageDraw.Draw(im)
    d.rectangle((x - 250, yy - 330, x + 250, yy + 330), fill=(250, 252, 255), outline=(120, 170, 220), width=8); d.rectangle((x - 250, yy - 330, x + 250, yy - 230), fill=(120, 170, 220))
    paste_c(im, text_img("RECETA", LG, 70, fill=WHITE), x, yy - 280)
    for i in range(3):
        if u > 0.4 + i * 0.35: paste_c(im, text_img("EL DE SIEMPRE", LG, 50, fill=(50, 60, 90)), x, yy - 130 + i * 110)
    d.line((x - 80, yy + 250, x + 180, yy + 220), fill=(40, 60, 140), width=6)


def velocimetro(im, T, u, x=800, y=1150):
    """velocímetro: la aguja se dispara a tope y pone x2"""
    d = ImageDraw.Draw(im); R = 260
    d.pieslice((x - R, y - R, x + R, y + R), 180, 360, fill=(24, 24, 30)); d.arc((x - R, y - R, x + R, y + R), 180, 360, fill=(200, 200, 210), width=12)
    for j in range(9):
        a = math.radians(180 + j * 22.5); d.line((x + (R - 50) * math.cos(a), y + (R - 50) * math.sin(a), x + (R - 14) * math.cos(a), y + (R - 14) * math.sin(a)), fill=(240, 70, 70) if j > 6 else WHITE, width=8)
    k = ease_out(min(1, u / 0.35)); a = math.radians(185 + 168 * k + 3 * math.sin(T * 25) * k)
    d.line((x, y, x + (R - 40) * math.cos(a), y + (R - 40) * math.sin(a)), fill=(255, 80, 60), width=14); d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=WHITE)
    d.rectangle((x - R, y, x + R, y + 30), fill=(24, 24, 30))
    paste_c(im, text_img("x2", LG, 130, fill=YEL, stroke=8), x, y + 130, 1 + 0.06 * math.sin(T * 8))


def boton_x2(im, T, u, x=820, y=1150):
    """botón grande de doble velocidad; un dedo lo pulsa y el botón se hunde"""
    d = ImageDraw.Draw(im); pulsa = 0.5 < u < 0.8; dy = 20 if pulsa else 0
    d.ellipse((x - 190, y - 70, x + 190, y + 110), fill=(120, 20, 30)); d.ellipse((x - 190, y - 100 + dy, x + 190, y + 80 + dy), fill=(230, 50, 60))
    paste_c(im, text_img("x2", LG, 110, fill=WHITE, stroke=6), x, y - 10 + dy)
    fy = y - 160 - 260 * (1 - ease_out(min(1, u / 0.5))) + dy; sk = (246, 210, 180)
    d.rounded_rectangle((x - 40, fy - 240, x + 40, fy), radius=36, fill=sk); d.rounded_rectangle((x - 90, fy - 380, x + 90, fy - 200), radius=50, fill=sk)
    if u > 0.5:
        v = min(1, (u - 0.5) / 0.5)
        for j in range(2):
            R = 220 + 200 * v + j * 50; ov = _ov(im); ImageDraw.Draw(ov).ellipse((x - R, y - R * 0.4, x + R, y + R * 0.4), outline=(255, 255, 255, int(180 * (1 - v))), width=7); im.alpha_composite(ov)


def bocadillo_chillon(im, T, u, x=800, y=1050):
    """bocadillo de diálogo estrujado que tiembla un poco (voces a doble velocidad)"""
    sx = 1 + 0.25 * math.sin(T * 9); d = ImageDraw.Draw(im)
    pz = Image.new("RGBA", (560, 300), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.ellipse((0, 0, 560, 260), fill=WHITE, outline=DARK, width=8)
    dz.polygon([(120, 220), (60, 300), (200, 240)], fill=WHITE); pz.alpha_composite(text_img("¡¿AAAH?!", LG, 90, fill=(230, 60, 80)), (110, 70))
    paste_c(im, pz.resize((int(560 * sx), int(300 / sx))), x + 4 * math.sin(T * 30), y)


def bandera_meta(im, T, u, x=820, y=1150):
    """bandera de cuadros ondeando en un mástil"""
    d = ImageDraw.Draw(im); d.rectangle((x - 210, y - 380, x - 196, y + 300), fill=(200, 200, 210))
    for c in range(8):
        for r in range(5):
            xx = x - 196 + c * 50; yy = y - 370 + r * 50 + 18 * math.sin(T * 3.5 + c * 0.8)
            d.rectangle((xx, yy, xx + 50, yy + 50), fill=(20, 20, 24) if (c + r) % 2 == 0 else (250, 250, 250))


def tres_figuras(im, T, u, x=800, y=1250, labs=("PROTA", "VILLANO", "SECUNDARIO")):
    """tres siluetas de cartón (stand) que aparecen una a una con su etiqueta"""
    cols = [(90, 160, 255), (200, 60, 80), (140, 200, 120)]
    for i in range(3):
        p = pop(u * 1.6, i * 0.7, 0.3)
        if p <= 0: continue
        cx = x + (i - 1) * 215; s = 1.0 if i < 2 else 0.6
        pz = Image.new("RGBA", (220, 460), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); c = cols[i]
        dz.ellipse((60, 20, 160, 120), fill=c); dz.rounded_rectangle((40, 120, 180, 380), radius=50, fill=c)
        if i == 1: dz.polygon([(60, 30), (80, -10 + 20), (100, 30)], fill=c); dz.polygon([(120, 30), (140, 10), (160, 30)], fill=c)
        dz.rectangle((90, 380, 130, 460), fill=(150, 110, 70))
        paste_c(im, pz, cx, y - 230 * s + 230 + 6 * math.sin(T * 2 + i), p * s)
        paste_c(im, pill(labs[i], 40 if i < 2 else 30, fg=DARK, bg=WHITE), cx, y + 270, p, rot=-3 + 3 * i)
    if u > 2.4: paste_c(im, text_img("3 MIN", LG, 60, fill=YEL, stroke=6), x + 230, y - 30, pop(u, 2.4, 0.3))


def pincel(im, T, u, y=1150):
    """trazo de pincel gigante que cruza la pantalla con salpicaduras de tinta"""
    d = ImageDraw.Draw(im); k = ease_out(min(1, u / 0.5)); x1 = -60 + (W + 120) * k
    pts = [(x, y + 60 * math.sin(x / 180)) for x in range(-60, int(x1), 12)]
    if len(pts) > 1: d.line(pts, fill=(20, 18, 22), width=90, joint="curve")
    rnd = random.Random(14)
    for j in range(14):
        sx = rnd.uniform(0, W)
        if sx < x1: r = rnd.uniform(8, 26); sy = y + 60 * math.sin(sx / 180) + rnd.uniform(-150, 150); d.ellipse((sx - r, sy - r, sx + r, sy + r), fill=(20, 18, 22))
    if 0 < k < 1:
        bx, by = x1, y + 60 * math.sin(x1 / 180); d.line((bx, by, bx + 140, by - 260), fill=(150, 100, 50), width=26); d.polygon([(bx - 40, by + 10), (bx + 40, by - 30), (bx + 20, by + 60)], fill=(20, 18, 22))


def piedra_grabada(im, T, u, x=820, y=1150):
    """lápida de piedra en la que se van grabando líneas (con chispas lentas del cincel)"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 220, y - 300, x + 220, y + 300), radius=60, fill=(150, 150, 156)); d.rounded_rectangle((x - 200, y - 280, x + 200, y + 280), radius=50, outline=(120, 120, 128), width=6)
    n = min(5, int(u / 0.35) + 1)
    for i in range(n):
        w_ = 150 if i < n - 1 else 150 * clamp((u - i * 0.35) / 0.35); yy = y - 200 + i * 90
        d.rounded_rectangle((x - 150, yy, x - 150 + 2 * w_, yy + 26), radius=12, fill=(80, 80, 88))
        if i == n - 1 and w_ < 150:
            cx = x - 150 + 2 * w_; d.line((cx, yy, cx + 70, yy - 120), fill=(110, 90, 70), width=18)
            for j in range(4): star(d, cx + 30 * math.cos(T * 2 + j * 1.6), yy - 20 + 30 * math.sin(T * 2 + j * 1.6), 10, (255, 230, 150))


def bateria(im, T, u, x=820, y=1150):
    """batería de ánimo que se carga de rojo a verde"""
    d = ImageDraw.Draw(im); lv = ease_out(min(1, u / 1.4))
    d.rounded_rectangle((x - 140, y - 300, x + 140, y + 300), radius=30, outline=WHITE, width=16); d.rectangle((x - 60, y - 340, x + 60, y - 300), fill=WHITE)
    c = (int(240 - 170 * lv), int(70 + 150 * lv), 90); top = y + 270 - 540 * lv
    d.rounded_rectangle((x - 110, top, x + 110, y + 270), radius=16, fill=c)
    d.polygon([(x + 20, y - 150), (x - 60, y + 20), (x, y + 20), (x - 30, y + 160), (x + 60, y - 20), (x, y - 20)], fill=YEL)
    paste_c(im, text_img(f"{int(lv * 100)}%", LG, 80, fill=WHITE, stroke=6), x, y + 380)


V = {}
# 1) AUTOCINE — Koji, voz st5, APP (el anime que has visto mil veces)
V["01_mil_veces"] = ("koji", "st5", "lofi2", "app", [
    ("Hay animes que ves *diez veces*.", "Hay animes… que ves diez veces."),
    ("Te sabes las *frases*, los *giros*… y aun así *le das al play*.", "Te sabes las frases, los giros… y aun así, le das al play."),
    ("Y cada vez te gusta *un poco más*.", "Y cada vez… te gusta un poco más."),
    ("En *Manga Tracker* lo tienes en *Completados*… y no se te olvida ninguno.", "En Manga Tracker lo tienes en completados… y no se te olvida ninguno."),
    ("¿Qué anime has visto más veces? Dime el tuyo.", "¿Qué anime… has visto más veces? Dime el tuyo.")], [
    ([0], punch(A("autocine", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: repetir(im, T, u + 0.5, x=800, y=1130), front=True, t=0.0),
                   dict(k="big", txt="HAY ANIMES QUE", y=540, size=130, t=-0.12), dict(k="big", txt="VES 10 VECES", y=700, size=150, t=0.05)])), 0),
    ([1], A("autocine", [K(0.0, "sit_happy", "happy"), K(q(0, 0.6), "point_r", "wink", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: palomitas(im, T, u, x=820, y=1420), t=0.05),
                   dict(k="pill", txt="TE LO SABES", y=640, x=720, t=q(0, 0.3), rot=-3), dict(k="stamp", txt="PLAY", col=GREEN, t=q(0, 0.75), y=880, x=780, size=110)]), 0),
    ([2], A("autocine_noche", [K(0.0, "arms_up", "happy", O), K(q(0, 0.6), "clap", "wink")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: corazon_crece(im, T, u, x=800, y=1100), t=0.05),
                   dict(k="pill", txt="UN POCO MÁS", y=640, x=720, bg=WHITE, t=q(0, 0.5), rot=3)], fx=[dict(k="hearts", t=q(0, 0.4))]), 0),
    ([3], A_app2(*PERFIL_YO, "autocine", mode="still", callout=(0.73, 0.487, "COMPLETADOS", q(0, 0.45))), 0),
    ([4], A_preg2("¿QUÉ ANIME HAS VISTO MÁS VECES? DIME EL TUYO", "autocine", sub="TE LEO", logo=True), 1.4)])

# 2) ESTUDIO DE GRABACIÓN — Gen, voz st5, CONTENIDO (fórmula "openings": dime un ending)
V["02_ending_memoria"] = ("gen", "st5", "lofi5", "contenido", [
    ("Los *endings* también merecen *respeto*.", "Los endings… también merecen respeto."),
    ("Todos hablan de los *openings*… pero hay *endings* que te sabes *enteros*.", "Todos hablan de los openings… pero hay endings que te sabes enteros."),
    ("Te quedabas en los *créditos*… sin pasar al siguiente.", "Te quedabas en los créditos… sin pasar al siguiente."),
    ("Y hoy, si suena… se te *para el corazón*.", "Y hoy, si suena… se te para el corazón."),
    ("Dime un ending que te sabes de memoria.", "Dime… un ending que te sabes de memoria.")], [
    ([0], punch(A("estudio", [K(0.0, "arms_up", "happy", O), K(0.7, "point_r", "smug", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: vinilo(im, T, u + 0.25, x=810, y=1180), front=True, t=0.0),
                   dict(k="big", txt="LOS ENDINGS", y=540, size=150, t=-0.12), dict(k="big", txt="MERECEN RESPETO", y=700, size=120, t=0.05)])), 0),
    ([1], A("estudio", [K(0.0, "shrug", "smug", O), K(q(0, 0.55), "point_r", "proud", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: barras_vs(im, T, u, x=800, y=1500), t=0.05)], fx=[dict(k="notes", t=q(0, 0.5))]), 0),
    ([2], A("estudio_rojo", [K(0.0, "sit_happy", "happy"), K(q(0, 0.6), "sit_wait", "proud")], cx=290, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: creditos(im, T, u, x=800, y=1050), t=0.05),
                   dict(k="pill", txt="NI LO TOCAS", y=600, x=720, t=q(0, 0.6), rot=-3)]), 0),
    ([3], A("estudio_rojo", [K(0.0, "stand", "happy"), K(q(0, 0.5), "shock", "shock", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: ecg(im, T, u, x=790, y=1180), t=0.05),
                   dict(k="pill", txt="SI SUENA…", y=640, x=720, bg=WHITE, t=0.05, rot=3)], fx=[dict(k="notes", t=0.0, t_out=q(0, 0.5))]), 0),
    ([4], A_preg2("DIME UN ENDING QUE TE SABES DE MEMORIA", "estudio", sub="TE LEO"), 1.4)])

# 3) PARADA BAJO LA LLUVIA — Fumi, voz st0, APP (dime una escena que te hace llorar)
V["03_escena_lloras"] = ("fumi", "st0", "lofi8", "app", [
    ("Hay escenas que te hacen *llorar siempre*.", "Hay escenas… que te hacen llorar siempre."),
    ("Sabes *lo que va a pasar*… la has visto *mil veces*.", "Sabes lo que va a pasar… la has visto mil veces."),
    ("Y aun así, llega ese momento… y *pañuelo*.", "Y aun así… llega ese momento… y pañuelo."),
    ("En *Manga Tracker* apuntas el *episodio exacto*… para volver cuando quieras.", "En Manga Tracker apuntas el episodio exacto… para volver cuando quieras."),
    ("Dime una escena que te hace llorar siempre.", "Dime… una escena que te hace llorar siempre.")], [
    ([0], punch(A("parada", [K(0.0, "shock", "shock", O), K(0.8, "stand", "cry")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: paraguas(im, T, u + 0.15, x0=780, y0=1250), front=True, t=0.0),
                   dict(k="big", txt="ESCENAS QUE", y=540, size=150, t=-0.12), dict(k="big", txt="TE HACEN LLORAR", y=700, size=120, t=0.05)])), 0),
    ([1], A("parada", [K(0.0, "phone_stand", "smug"), K(q(0, 0.6), "finger_up", "smug", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: barra_progreso(im, T, u, x=W / 2 + 130, y=1150), t=0.05),
                   dict(k="pill", txt="MIL VECES", y=640, x=720, bg=WHITE, t=q(0, 0.6), rot=-3)]), 0),
    ([2], A("parada_noche", [K(0.0, "stand", "tired"), K(q(0, 0.45), "scratch", "cry")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: panuelos(im, T, u, x=820, y=1420), t=q(0, 0.4)),
                   dict(k="stamp", txt="PAÑUELO", col=(70, 140, 230), t=q(0, 0.7), y=680, x=740, size=110)]), 0),
    ([3], A_app2(*MILISTA, "parada", callout=(0.09, 0.594, "EPISODIO", q(0, 0.45))), 0),
    ([4], A_preg2("DIME UNA ESCENA QUE TE HACE LLORAR SIEMPRE", "parada", sub="TE LEO", logo=True), 1.4)])

# 4) MUSEO — Rei, voz st4, CONTENIDO (opinión polémica: el anime de antes era mejor)
V["04_anime_antes"] = ("rei", "st4", "lofi11", "contenido", [
    ("El anime de antes *era mejor*.", "El anime de antes… era mejor."),
    ("Más *corazón*, historias que *duraban*… y nada de prisas.", "Más corazón, historias que duraban… y nada de prisas."),
    ("Pero hoy la animación es *una pasada*… y cada temporada hay *joyas*.", "Pero hoy la animación es una pasada… y cada temporada hay joyas."),
    ("¿O igual solo echamos de menos *tener doce años*?", "¿O igual… solo echamos de menos tener doce años?"),
    ("¿Qué anime de antes no tiene rival? Dímelo.", "¿Qué anime de antes no tiene rival hoy? Dímelo.")], [
    ([0], punch(A("museo", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "proud", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tele_cae(im, T, u + 0.27, x=820, y=1150), front=True, t=0.0),
                   dict(k="big", txt="EL ANIME DE ANTES", y=540, size=120, t=-0.12), dict(k="big", txt="ERA MEJOR", y=700, size=160, t=0.05)])), 0),
    ([1], A("museo", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "finger_up", "smug", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: vitrina_cinta(im, T, u, x=820, y=1100), t=0.05),
                   dict(k="pill", txt="MÁS CORAZÓN", y=600, x=720, t=q(0, 0.3), rot=-3)]), 0),
    ([2], A("museo", [K(0.0, "arms_up", "happy", O), K(q(0, 0.6), "clap", "wink")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: pantalla_hd(im, T, u, x=810, y=1100), t=0.05),
                   dict(k="pill", txt="JOYAS CADA TEMPORADA", y=620, x=660, bg=WHITE, t=q(0, 0.6), rot=3)]), 0),
    ([3], A("museo_noche", [K(0.0, "scratch", "confused"), K(q(0, 0.5), "shrug", "smug", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tarta12(im, T, u, x=800, y=1300), t=0.05),
                   dict(k="stamp", txt="NOSTALGIA", col=(235, 150, 30), t=q(0, 0.6), y=700, x=740, size=110)], fx=[dict(k="qmarks", t=0.1)]), 0),
    ([4], A_preg2("¿QUÉ ANIME DE ANTES NO TIENE RIVAL? DÍMELO", "museo", sub="TE LEO"), 1.4)])

# 5) CONSULTA — Toshi (médico), voz st5, APP (el anime que recetas siempre)
V["05_recomiendas_siempre"] = ("toshi", "st5", "lofi13", "app", [
    ("Siempre recomiendas *el mismo anime*.", "Siempre recomiendas… el mismo anime."),
    ("Alguien pregunta qué ver… y tú, sin pensarlo: *el de siempre*.", "Alguien pregunta qué ver… y tú, sin pensarlo: el de siempre."),
    ("Lo has *recetado* tantas veces… que ya es *tu marca*.", "Lo has recetado tantas veces… que ya es tu marca."),
    ("En *Manga Tracker* haces tu *lista*… y se la enseñas a quien pregunte.", "En Manga Tracker haces tu lista… y se la enseñas a quien pregunte."),
    ("¿Cuál recomiendas siempre? Dime el tuyo.", "¿Cuál es el que recomiendas siempre? Dime el tuyo.")], [
    ([0], punch(A("consulta", [K(0.0, "point_r", "smug", PR), K(0.7, "finger_up", "proud", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: recetas(im, T, u + 0.2, x0=820, y0=1250), front=True, t=0.0),
                   dict(k="big", txt="SIEMPRE RECOMIENDAS", y=540, size=110, t=-0.12), dict(k="big", txt="EL MISMO", y=700, size=170, t=0.05)])), 0),
    ([1], A("consulta", [K(0.0, "write", "neutral"), K(q(0, 0.55), "point_r", "smug", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: chat(im, T, u, x=760, y=820, msgs=(("¿QUÉ VEO?", 1), ("¡EL DE SIEMPRE!", 0))), t=0.05)]), 0),
    ([2], A("consulta_noche", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "clap", "wink")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: receta_grande(im, T, u, x=800, y=1150), t=0.05),
                   dict(k="stamp", txt="TU MARCA", col=RED, t=q(0, 0.7), y=1520, x=800, size=110)]), 0),
    ([3], A_app2(*LISTAS, "consulta", callout=(0.40, 0.35, "TU LISTA", q(0, 0.4))), 0),
    ([4], A_preg2("¿CUÁL RECOMIENDAS SIEMPRE? DIME EL TUYO", "consulta", sub="TE LEO", logo=True), 1.4)])

# 6) CIRCUITO — Natsu, voz st5, CONTENIDO (debate: ver anime a x2)
V["06_velocidad_x2"] = ("natsu", "st5", "lofi16", "contenido", [
    ("Ver anime a *x2* no es verlo.", "Ver anime a doble velocidad… no es verlo."),
    ("Para ir *más rápido*, le das a la *doble velocidad*.", "Para ir más rápido… le das a la doble velocidad."),
    ("Las voces *chillan*, la música *corre*… y la escena épica dura *tres segundos*.", "Las voces chillan, la música corre… y la escena épica dura tres segundos."),
    ("Te lo acabas antes… pero ¿*lo has disfrutado*?", "Te lo acabas antes… pero, ¿lo has disfrutado?"),
    ("¿A x1 o a x2? Defiende el tuyo.", "¿A velocidad normal, o a doble? Defiende el tuyo.")], [
    ([0], punch(A("circuito", [K(0.0, "run", "shock")], run_until=99, xmove=lambda T: 160 + 80 * T, cx=W / 2 - 200, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: velocimetro(im, T, u + 0.3, x=800, y=1080), front=True, t=0.0),
                   dict(k="big", txt="VER ANIME A X2", y=540, size=140, t=-0.12), dict(k="big", txt="NO ES VERLO", y=700, size=150, t=0.05)])), 0),
    ([1], A("circuito", [K(0.0, "finger_up", "smug", PR), K(q(0, 0.5), "point_r", "happy", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: boton_x2(im, T, u, x=810, y=1300), t=0.05),
                   dict(k="pill", txt="DOBLE VELOCIDAD", y=640, x=700, t=q(0, 0.4), rot=-3)]), 0),
    ([2], A("circuito_noche", [K(0.0, "shock", "shock", O), K(q(0, 0.6), "sit_dizzy", "dizzy")], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: bocadillo_chillon(im, T, u, x=700, y=980), t=0.05),
                   dict(k="timer", b=3, dur=0.9, y=1400, t=q(0, 0.6)), dict(k="pill", txt="ESCENA ÉPICA", y=1600, x=790, bg=WHITE, t=q(0, 0.6), rot=3)]), 0),
    ([3], A("circuito_noche", [K(0.0, "arms_up", "happy", O), K(q(0, 0.5), "shrug", "confused", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: bandera_meta(im, T, u, x=830, y=1150), t=0.05),
                   dict(k="stamp", txt="¿Y?", col=(235, 150, 30), t=q(0, 0.6), y=1560, x=800, size=130)], fx=[dict(k="qmarks", t=q(0, 0.6))]), 0),
    ([4], A_preg2("¿A X1 O A X2? DEFIENDE EL TUYO", "circuito", sub="TE LEO"), 1.4)])

# 7) CONVENCIÓN — Yua, voz st0, APP (dime tu personaje favorito)
V["07_personaje_favorito"] = ("yua", "st0", "lofi19", "app", [
    ("Tu personaje favorito *dice mucho de ti*.", "Tu personaje favorito… dice mucho de ti."),
    ("¿El *protagonista*? ¿El *villano*? ¿El secundario que sale *tres minutos*?", "¿El protagonista? ¿El villano?… ¿El secundario que sale tres minutos?"),
    ("Seguro que lo has *defendido* en una discusión… más de una vez.", "Seguro que lo has defendido en una discusión… más de una vez."),
    ("En *Manga Tracker* buscas su serie… y la añades a tu lista *en un segundo*.", "En Manga Tracker buscas su serie… y la añades a tu lista en un segundo."),
    ("Dime tu personaje favorito… y te digo cómo eres.", "Dime tu personaje favorito… y te digo cómo eres.")], [
    ([0], punch(A("convencion", [K(0.0, "arms_up", "happy", O), K(0.7, "point_r", "wink", PR)], cx=270, sc=0.86,
            props=[dict(k="rain", kind="confetti", seed=4, t=0.0),
                   dict(k="big", txt="TU FAVORITO", y=540, size=150, t=-0.12), dict(k="big", txt="DICE MUCHO DE TI", y=700, size=115, t=0.05)])), 0),
    ([1], A("convencion", [K(0.0, "finger_up", "confused", PR), K(q(0, 0.6), "scratch", "smug")], cx=230, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: tres_figuras(im, T, u, x=700, y=1250), t=0.05)]), 0),
    ([2], A("convencion_cierre", [K(0.0, "point_r", "smug", PR), K(q(0, 0.6), "shock", "shock", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: chat(im, T, u, x=760, y=760, msgs=(("¡ES EL MEJOR!", 0), ("¡QUE NO!", 1), ("¡QUE SÍ!", 0)), gap=0.8), t=0.05)],
            fx=[dict(k="stars", t=q(0, 0.6))]), 0),
    ([3], A_app2(*FICHA, "convencion"), 0),
    ([4], A_preg2("DIME TU PERSONAJE FAVORITO… Y TE DIGO CÓMO ERES", "convencion", sub="TE LEO", logo=True), 1.4)])

# 8) DOJO — Akira, voz st5, CONTENIDO (fórmula "openings": la frase que te sabes)
V["08_frase_memoria"] = ("akira", "st5", "lofi20", "contenido", [
    ("Una *frase de anime* que nunca olvidas.", "Una frase de anime… que nunca olvidas."),
    ("No la *buscaste*… se te quedó *grabada*.", "No la buscaste… se te quedó grabada."),
    ("Te la repites cuando algo *sale mal*… o cuando necesitas *ánimo*.", "Te la repites cuando algo sale mal… o cuando necesitas ánimo."),
    ("Y aunque pasen los años… *sigue ahí*.", "Y aunque pasen los años… sigue ahí."),
    ("Dime la frase de anime que te sabes de memoria.", "Dime… la frase de anime que te sabes de memoria.")], [
    ([0], punch(A("dojo", [K(0.0, "shock", "shock", O), K(0.7, "finger_up", "proud", PR)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: pincel(im, T, u + 0.2, y=1250), t=0.0),
                   dict(k="big", txt="UNA FRASE", y=540, size=160, t=-0.12), dict(k="big", txt="QUE NUNCA OLVIDAS", y=700, size=115, t=0.05)])), 0),
    ([1], A("dojo", [K(0.0, "write", "neutral"), K(q(0, 0.6), "present", "proud", OR_)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: piedra_grabada(im, T, u, x=830, y=1150), t=0.05),
                   dict(k="pill", txt="GRABADA", y=640, x=740, t=q(0, 0.6), rot=-3)]), 0),
    ([2], A("dojo_noche", [K(0.0, "stand", "tired"), K(q(0, 0.55), "arms_up", "happy", O)], cx=270, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: bateria(im, T, u, x=830, y=1150), t=0.05),
                   dict(k="pill", txt="MODO ÁNIMO", y=620, x=720, bg=WHITE, t=q(0, 0.55), rot=3)], fx=[dict(k="bulb", t=q(0, 0.55))]), 0),
    ([3], A("dojo_noche", [K(0.0, "bow", "proud"), K(q(0, 0.5), "point_r", "wink", PR)], cx=270, sc=0.86,
            props=[dict(k="calendar", seq=["AÑO 1", "AÑO 5", "AÑO 10"], x=800, y=900, s=1.7, t=0.05, t_end=(0, 0, 0.6)),
                   dict(k="stamp", txt="SIGUE AHÍ", col=GREEN, t=q(0, 0.65), y=1250, x=790, size=110)]), 0),
    ([4], A_preg2("DIME LA FRASE DE ANIME QUE TE SABES DE MEMORIA", "dojo", sub="TE LEO"), 1.4)])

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
