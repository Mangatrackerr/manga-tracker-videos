# Lote del 10/12/2026 (tarea diaria automática): 8 vídeos, cada uno con personaje, escenario, temática y animación distintos.
# Revisión del 07/12: 3 temas de opinión polémica (final_arruino, manga_mejor_anime, popular_no_aguantas), 1 de "elige solo tres" (equipo_tres),
# solo un cierre de "di un número" (anio_en_anime), 1 explicativo para guardar (one_shot), 2 que piden etiquetar a un amigo, 4 con voz de chico.
# 4 de contenido + 4 con la app integrada; el orden de la cola se ajusta en estado.json para alternar (13/12 14:30 app → 17/12 14:30 contenido).
# Escenarios nuevos: escenarios6.py. Personajes nuevos: looks.py (airi, shin, kaede, kei, hina, sara, jun, nao).
# Uso: python3 pipeline/satira/lote_2026-12-10b.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios6 as EC6, voz_viva
from looks import LOOKS
EC6.instalar6(); voz_viva.patch(M)
M.SUBS += [("Naruto", "Narúto"), ("one-shot", "uan shot"), ("hype", "jaip")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-10b"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
MANGA = (72.0, 74.6); PERFIL_YO = (127.7, 127.8); LISTAS = (105.0, 107.4); AMIGO = (121.45, 121.55)

# ---------- sonido extra ----------
def _horn():
    t = np.arange(int(0.55 * SR)) / SR; env = np.minimum(1, t / 0.02) * np.minimum(1, (0.55 - t) / 0.08)
    y = sum(np.sign(np.sin(2 * np.pi * f * t)) * 0.5 + np.sin(2 * np.pi * f * t) for f in (311, 392))
    return 0.09 * env * y
SFX["horn"] = _horn()


# ---------- utilidades de escena ----------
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
        im = AN.bg(bgname + ":blur", T); size = 118 if len(lines) <= 2 else 100; y0 = 520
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


def _ov(im):   # capa para dibujar con transparencia
    return Image.new("RGBA", im.size, (0, 0, 0, 0))


def glow(im, x, y, r, col, a=110, blur=40):
    g = _ov(im); ImageDraw.Draw(g).ellipse((x - r, y - r, x + r, y + r), fill=col + (a,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))



def _sh(c, k=0.75): return tuple(int(v * k) for v in c)




# ---------- props dibujados (lote 10b) ----------
def hojas_calendario(im, T, u, x0=800, y0=900, n=10):
    """hojas de calendario que se arrancan y salen volando una tras otra"""
    meses = ["ENE", "FEB", "MAR", "ABR", "MAY", "JUN", "JUL", "AGO", "SEP", "OCT", "NOV", "DIC"]
    d = ImageDraw.Draw(im); k = min(11, int(u * 6))
    d.rectangle((x0 - 170, y0 - 200, x0 + 170, y0 + 200), fill=(250, 250, 245)); d.rectangle((x0 - 170, y0 - 200, x0 + 170, y0 - 110), fill=(220, 60, 60))
    paste_c(im, text_img(meses[k], LG, 130, fill=(50, 50, 60)), x0, y0 + 40); paste_c(im, text_img("2026", LG, 54, fill=WHITE), x0, y0 - 155)
    for j in range(max(0, k - 3), k):
        v = u * 6 - j - 1 + 0.001
        if v <= 0 or v > 2.5: continue
        pz = Image.new("RGBA", (300, 340), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rectangle((0, 0, 300, 340), fill=(250, 250, 245)); dz.rectangle((0, 0, 300, 70), fill=(220, 60, 60))
        pz.alpha_composite(text_img(meses[j], LG, 110, fill=(50, 50, 60)), (40, 140))
        paste_c(im, pz.rotate(v * 140, expand=True), x0 + v * 420, y0 - 300 * v + 260 * v * v, 1.0 - 0.2 * v)


def burbujas_num(im, T, u, x=800, y=1000, nums=("10", "30", "?")):
    """burbujas con números que aparecen flotando una tras otra"""
    for i, nn in enumerate(nums):
        p = pop(u * 3, i * 0.7, 0.3)
        if p <= 0: continue
        cx = x + (i - 1) * 230; cy = y + 60 * math.sin(T * 1.4 + i) - i * 40
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).ellipse((cx - 110 * p, cy - 110 * p, cx + 110 * p, cy + 110 * p), fill=(255, 255, 255, 210)); im.alpha_composite(ov)
        paste_c(im, text_img(nn, LG, 110, fill=PUR), cx, cy + 6, p)


def naipes(im, T, u, x=820, y=1500, cae=0.55):
    """castillo de naipes: se levanta y, en `cae`, se derrumba con cartas volando"""
    rnd = random.Random(5); d = ImageDraw.Draw(im); niv = 4
    for lv in range(niv):
        for j in range(niv - lv):
            cx = x + (j - (niv - lv - 1) / 2) * 120; cy = y - lv * 170
            if u < cae:
                if u < lv * 0.08: continue
                for s in (-1, 1):
                    pz = Image.new("RGBA", (90, 170), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rounded_rectangle((0, 0, 90, 170), radius=10, fill=(250, 250, 250), outline=(200, 40, 50), width=6)
                    dz.ellipse((30, 70, 60, 100), fill=(200, 40, 50)); paste_c(im, pz.rotate(-14 * s, expand=True), cx + s * 24, cy, 1.0)
            else:
                v = (u - cae) * 1.6
                for s in (-1, 1):
                    a = rnd.uniform(-2.8, -0.3); sp = rnd.uniform(300, 700)
                    pz = Image.new("RGBA", (90, 170), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rounded_rectangle((0, 0, 90, 170), radius=10, fill=(250, 250, 250), outline=(200, 40, 50), width=6)
                    paste_c(im, pz.rotate(v * rnd.uniform(200, 500), expand=True), cx + s * 24 + math.cos(a) * sp * v, min(y + 120, cy + math.sin(a) * sp * v + 1600 * v * v), 1.0)


def pulgar_abajo(im, T, u, x=800, y=1150):
    """mano con el pulgar hacia abajo que baja de golpe"""
    k = ease_out(min(1, u / 0.35)); yy = y - (1 - k) * 500 + 10 * math.sin(T * 3); d = ImageDraw.Draw(im); sk = (246, 210, 180)
    d.rounded_rectangle((x - 110, yy - 150, x + 110, yy + 40), radius=50, fill=sk)
    d.rounded_rectangle((x - 40, yy + 10, x + 40, yy + 230), radius=40, fill=sk); d.ellipse((x - 30, yy + 170, x + 30, yy + 220), fill=(255, 235, 225))
    for j in range(3): d.line((x - 90 + j * 60, yy - 130, x - 90 + j * 60, yy - 30), fill=(220, 180, 150), width=6)
    d.rectangle((x - 120, yy - 230, x + 120, yy - 150), fill=(60, 80, 140))


def trofeo_roto(im, T, u, x=800, y=1150):
    """copa dorada de 'obra maestra' que se agrieta"""
    d = ImageDraw.Draw(im); g = (240, 200, 70); yy = y + 8 * math.sin(T * 2)
    d.chord((x - 170, yy - 260, x + 170, yy + 60), 0, 180, fill=g); d.rectangle((x - 170, yy - 110, x + 170, yy - 100), fill=g)
    d.rectangle((x - 25, yy + 60, x + 25, yy + 190), fill=g); d.rounded_rectangle((x - 120, yy + 180, x + 120, yy + 240), radius=14, fill=(200, 160, 50))
    for s in (-1, 1): d.arc((x + s * 150 - 70, yy - 90, x + s * 150 + 70, yy + 40), 0, 360, fill=g, width=20)
    k = clamp((u - 1.0) / 0.4)
    if k > 0:
        pts = [(x - 10, yy - 110), (x + 30, yy - 50), (x - 20, yy - 10), (x + 25, yy + 40)]; n = 1 + int(k * 3); d.line(pts[:n + 1], fill=(60, 40, 20), width=10)
        d.line([(x + 30, yy - 50), (x + 30 + 90 * k, yy - 70)], fill=(60, 40, 20), width=8)


def chat_burbujas(im, T, u, x=780, y=760, msgs=(("¡TIENES QUE VERLA!", 0), ("SÍ, SÍ, ESTA SEMANA", 1))):
    """burbujas de chat que van apareciendo (izquierda = tú, derecha = tu amigo)"""
    for i, (txt, side) in enumerate(msgs):
        p = pop(u, i * 1.3, 0.3)
        if p <= 0: continue
        bgc = (255, 255, 255) if side == 0 else (120, 220, 140)
        paste_c(im, pill(txt, 72, fg=DARK, bg=bgc), x + (-40 if side == 0 else 40), y + i * 210, p, rot=-2 + 4 * side)


def palomas(im, T, u, x0=780, y0=1450, n=7):
    """palomas que salen volando desde el suelo"""
    rnd = random.Random(12); d = ImageDraw.Draw(im)
    for j in range(n):
        a = rnd.uniform(-2.4, -0.8); sp = rnd.uniform(500, 900); v = min(1.6, u * 1.3 + j * 0.04)
        x = x0 + (j - n / 2) * 60 + math.cos(a) * sp * v; y = y0 + math.sin(a) * sp * v; f = 26 * math.sin(T * 14 + j)
        d.ellipse((x - 26, y - 16, x + 26, y + 16), fill=(200, 200, 210)); d.ellipse((x + 16, y - 26, x + 40, y - 4), fill=(170, 170, 185))
        d.polygon([(x - 10, y), (x - 50, y - 30 - f), (x + 10, y - 6)], fill=(230, 230, 240)); d.polygon([(x + 40, y - 18), (x + 54, y - 14), (x + 40, y - 10)], fill=(240, 170, 60))


def librito(im, T, u, x=800, y=1150, label="1", estalla=False):
    """un librito de un solo capítulo; con estalla=True se abre y suelta páginas"""
    k = ease_out(min(1, u / 0.35)); yy = y + (1 - k) * 700 + 8 * math.sin(T * 2.2); d = ImageDraw.Draw(im)
    d.rectangle((x - 150, yy - 210, x + 150, yy + 210), fill=(250, 250, 244), outline=(60, 60, 70), width=6); d.rectangle((x - 150, yy - 210, x - 120, yy + 210), fill=(230, 80, 80))
    paste_c(im, text_img(label, LG, 160, fill=(230, 80, 80)), x + 10, yy)
    if estalla:
        rnd = random.Random(7)
        for j in range(12):
            a = rnd.uniform(-1.7, -0.1); sp = rnd.uniform(400, 900); v = (u * 0.8 + j / 12) % 1.0
            px = x + math.cos(a) * sp * v; py = yy + math.sin(a) * sp * v + 700 * v * v
            pz = Image.new("RGBA", (120, 160), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rectangle((0, 0, 120, 160), fill=(250, 250, 244), outline=(190, 190, 200), width=3)
            for q_ in range(3): dz.line((14, 30 + q_ * 40, 106, 30 + q_ * 40), fill=(150, 150, 160), width=5)
            paste_c(im, pz.rotate((u * 300 + j * 37) % 360, expand=True), px, py, 1.0)


def pila_tomos(im, T, u, x=800, y=1500, n=8):
    """tomos que van apareciendo y se apilan (el one-shot se convierte en serie)"""
    d = ImageDraw.Draw(im); m = min(n, int(u * 4) + 1); cols = [(230, 80, 80), (90, 150, 230), (250, 190, 60), (120, 190, 120)]
    for j in range(m):
        yy = y - j * 70; c = cols[j % 4]; d.rectangle((x - 160, yy - 66, x + 160, yy), fill=c, outline=_sh(c), width=4)
        paste_c(im, text_img(str(j + 1), LG, 50, fill=WHITE, stroke=4), x + 110, yy - 33)


def manos_zombi(im, T, u, y=1800, n=5):
    """manos verdes que salen del suelo y se balancean despacio"""
    d = ImageDraw.Draw(im)
    for j in range(n):
        x = 150 + j * 210 + (60 if j % 2 else 0); k = ease_out(clamp(u * 2 - j * 0.12)); h = 260 * k; sw = 20 * math.sin(T * 2 + j)
        if h <= 0: continue
        c = (120, 170, 100); d.line((x, y, x + sw, y - h), fill=c, width=46)
        hx, hy = x + sw, y - h; d.ellipse((hx - 40, hy - 40, hx + 40, hy + 30), fill=c)
        for f in range(4): d.line((hx - 30 + f * 20, hy - 20, hx - 36 + f * 24, hy - 80), fill=c, width=16)
        d.rectangle((x - 50, y - 10, x + 50, y + 20), fill=(90, 70, 50))


def tres_huecos(im, T, u, x=800, y=1050, icons=None):
    """tres cartas: con icons=None salen con '?'; con icons, cada una se da la vuelta y enseña su icono"""
    for i in range(3):
        cx = x + (i - 1) * 215; cy = y + 12 * math.sin(T * 2 + i)
        p = pop(u * 3, i * 0.25, 0.3)
        if p <= 0: continue
        flip = icons is not None and u > 0.3 + i * 1.0
        card = Image.new("RGBA", (190, 270), (0, 0, 0, 0)); dc = ImageDraw.Draw(card)
        dc.rounded_rectangle((0, 0, 190, 270), radius=20, fill=(255, 255, 255) if flip else (90, 60, 160), outline=YEL, width=8)
        if flip: icons[i](card)
        else: card.alpha_composite(text_img("?", LG, 140, fill=YEL), (55, 50))
        paste_c(im, card, cx, cy, p * (1.12 if flip and u < 0.45 + i * 1.0 else 1.0))
        paste_c(im, text_img(str(i + 1), LG, 70, fill=WHITE, stroke=6), cx, cy - 170, p)


def ic_puno(c):
    d = ImageDraw.Draw(c); sk = (246, 210, 180); d.rounded_rectangle((45, 80, 145, 190), radius=30, fill=sk)
    for j in range(4): d.line((58 + j * 24, 90, 58 + j * 24, 130), fill=(220, 180, 150), width=5)
    d.rectangle((60, 190, 130, 230), fill=(200, 60, 60))


def ic_bombilla(c):
    d = ImageDraw.Draw(c); d.ellipse((45, 50, 145, 150), fill=(255, 220, 80)); d.rectangle((75, 145, 115, 200), fill=(170, 170, 180))
    for j in range(3): d.line((75, 160 + j * 14, 115, 160 + j * 14), fill=(120, 120, 130), width=4)


def ic_risa(c):
    d = ImageDraw.Draw(c); d.ellipse((35, 60, 155, 180), fill=(255, 210, 80)); d.arc((65, 95, 90, 120), 200, 340, fill=DARK, width=7); d.arc((100, 95, 125, 120), 200, 340, fill=DARK, width=7)
    d.chord((60, 110, 130, 165), 0, 180, fill=(120, 40, 40))


def candado(im, T, u, x=800, y=1100):
    """candado que se cierra con un clac"""
    k = ease_out(clamp((u - 0.25) / 0.25)); d = ImageDraw.Draw(im); g = (240, 200, 70); yy = y + 6 * math.sin(T * 2)
    d.arc((x - 100, yy - 260 + 70 * k - 70, x + 100, yy - 60 + 70 * k - 70), 180, 360, fill=(190, 190, 200), width=34)
    d.line((x - 83, yy - 160 + 70 * k - 70, x - 83, yy - 60), fill=(190, 190, 200), width=34); d.line((x + 83, yy - 160, x + 83, yy - 60), fill=(190, 190, 200), width=34)
    d.rounded_rectangle((x - 150, yy - 80, x + 150, yy + 170), radius=30, fill=g); d.ellipse((x - 26, yy + 10, x + 26, yy + 62), fill=(90, 70, 30)); d.rectangle((x - 10, yy + 50, x + 10, yy + 110), fill=(90, 70, 30))


def libro_golpe(im, T, u, x=820, y=1060, label="MANGA", col=(230, 80, 80)):
    """libro gordo que cae de golpe sobre el atril (con ondas al impactar)"""
    t = min(1, u / 0.25); yy = -300 + (y + 300) * t * t; d = ImageDraw.Draw(im)
    d.rectangle((x - 190, yy - 120, x + 190, yy + 120), fill=(245, 245, 238)); d.rectangle((x - 200, yy - 140, x + 180, yy + 100), fill=col)
    paste_c(im, text_img(label, LG, 90, fill=WHITE, stroke=6), x - 10, yy - 20)
    if u > 0.25:
        v = min(1, (u - 0.25) / 0.5)
        for j in range(2):
            R = 160 + 260 * v + j * 60; ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
            ImageDraw.Draw(ov).ellipse((x - R, y + 120 - R * 0.22, x + R, y + 120 + R * 0.22), outline=(255, 255, 255, int(200 * (1 - v))), width=8); im.alpha_composite(ov)


def tijeras_cine(im, T, u, x=800, y=1150):
    """tira de páginas de manga completa (nadie recorta nada): las viñetas se van llenando"""
    d = ImageDraw.Draw(im); n = 6
    for j in range(n):
        cx = x - 200 + (j % 3) * 200; cy = y - 150 + (j // 3) * 300
        d.rectangle((cx - 90, cy - 135, cx + 90, cy + 135), fill=(250, 250, 244), outline=(50, 50, 60), width=6)
        if u > j * 0.12:
            k = ease_out(clamp((u - j * 0.12) / 0.15)); r = 60 * k
            d.ellipse((cx - r, cy - 30 - r, cx + r, cy - 30 + r), outline=(50, 50, 60), width=6); d.line((cx - 70 * k, cy + 80, cx + 70 * k, cy + 80), fill=(50, 50, 60), width=6)


def micro_notas(im, T, u, x=800, y=1150):
    """micrófono de estudio con notas musicales y ondas de voz"""
    d = ImageDraw.Draw(im); yy = y + 8 * math.sin(T * 2)
    d.rounded_rectangle((x - 70, yy - 260, x + 70, yy - 40), radius=70, fill=(60, 60, 70)); 
    for j in range(5): d.line((x - 60, yy - 220 + j * 36, x + 60, yy - 220 + j * 36), fill=(110, 110, 120), width=5)
    d.arc((x - 110, yy - 170, x + 110, yy + 20), 0, 180, fill=(180, 180, 190), width=14); d.rectangle((x - 10, yy + 20, x + 10, yy + 200), fill=(180, 180, 190))
    d.rounded_rectangle((x - 100, yy + 190, x + 100, yy + 220), radius=10, fill=(180, 180, 190))
    for j in range(3):
        v = (u * 0.8 + j / 3) % 1; R = 140 + v * 200; ov = Image.new("RGBA", im.size, (0, 0, 0, 0))
        ImageDraw.Draw(ov).arc((x - R, yy - 150 - R, x + R, yy - 150 + R), -50, 50, fill=(255, 255, 255, int(220 * (1 - v))), width=12); im.alpha_composite(ov)
    for j in range(5):
        v = (u * 0.7 + j / 5) % 1; note(d, x - 260 + j * 120 + 30 * math.sin(T * 2 + j), yy - 300 - v * 500, [(255, 220, 90), (120, 220, 255), (255, 120, 180)][j % 3])


def marcador(im, T, u, x=W / 2 + 120, y=860, a="MANGA", b="ANIME"):
    """marcador de debate: los dos puntos suben hasta empatar 1-1"""
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 330, y - 150, x + 330, y + 150), radius=30, fill=(20, 20, 30)); d.rounded_rectangle((x - 330, y - 150, x + 330, y + 150), radius=30, outline=YEL, width=8)
    sa = "1" if u > 0.4 else "0"; sb = "1" if u > 1.6 else "0"
    paste_c(im, text_img(a, LG, 50, fill=(255, 140, 150)), x - 170, y - 90); paste_c(im, text_img(b, LG, 50, fill=(140, 200, 255)), x + 170, y - 90)
    paste_c(im, text_img(sa, LG, 160, fill=WHITE), x - 170, y + 40, 1 + 0.15 * max(0, 1 - abs(u - 0.4) * 8)); paste_c(im, text_img("-", LG, 120, fill=WHITE), x, y + 30)
    paste_c(im, text_img(sb, LG, 160, fill=WHITE), x + 170, y + 40, 1 + 0.15 * max(0, 1 - abs(u - 1.6) * 8))


def caja_salta(im, T, u, x=800, y=1450, n=3):
    """cajas de regalo que dan saltitos (una detrás de otra)"""
    d = ImageDraw.Draw(im); cols = [(230, 60, 70), (60, 140, 220), (60, 170, 100)]
    for j in range(n):
        cx = x + (j - 1) * 240; h = abs(math.sin(T * 4 + j * 1.1)) * 120 * (1 if u > j * 0.1 else 0); cy = y - h; s = 1 - j * 0.1 + 0.1
        c = cols[j % 3]; d.rectangle((cx - 100 * s, cy - 150 * s, cx + 100 * s, cy), fill=c); d.rectangle((cx - 18 * s, cy - 150 * s, cx + 18 * s, cy), fill=(250, 220, 80))
        d.rectangle((cx - 115 * s, cy - 185 * s, cx + 115 * s, cy - 140 * s), fill=_sh(c, 1.15) if False else c); d.rectangle((cx - 18 * s, cy - 185 * s, cx + 18 * s, cy - 140 * s), fill=(250, 220, 80))
        d.ellipse((cx - 50 * s, cy - 230 * s, cx, cy - 180 * s), outline=(250, 220, 80), width=10); d.ellipse((cx, cy - 230 * s, cx + 50 * s, cy - 180 * s), outline=(250, 220, 80), width=10)


def taza_cae(im, T, u, x=800, y=1250):
    """una taza genérica que cae y rebota encima de otras tazas"""
    d = ImageDraw.Draw(im)
    for j, (dx, c) in enumerate(((-180, (240, 240, 240)), (180, (200, 220, 250)), (0, (250, 220, 200)))):
        if j == 2:
            t = min(1, u / 0.3); yy = y - 200 - 900 * (1 - t * t) if u < 0.3 else y - 200 - 50 * abs(math.sin((u - 0.3) * 9)) * max(0, 1 - (u - 0.3) * 2)
        else: yy = y
        cx = x + dx; d.rounded_rectangle((cx - 90, yy - 110, cx + 90, yy + 90), radius=20, fill=c, outline=(120, 120, 130), width=5)
        d.arc((cx + 60, yy - 60, cx + 150, yy + 40), -90, 90, fill=(120, 120, 130), width=16)


def corazones_publico(im, T, u, n=14):
    """corazones que suben sin parar desde el público"""
    d = ImageDraw.Draw(im); rnd = random.Random(19)
    for j in range(n):
        x = rnd.uniform(80, W - 80) + 30 * math.sin(T * 2 + j); v = (u * 0.9 + j / n) % 1; y = 1750 - v * 1100; s = 0.6 + 0.6 * rnd.random()
        r = 30 * s; c = (255, 90, 130)
        d.ellipse((x - r, y - r, x, y)); d.ellipse((x - r, y - r, x, y), fill=c); d.ellipse((x, y - r, x + r, y), fill=c); d.polygon([(x - r, y - r / 2), (x + r, y - r / 2), (x, y + r)], fill=c)


def medidor_hype(im, T, u, x=820, y=1100, baja=False):
    """termómetro de HYPE: sube a tope (o, con baja=True, se desinfla hasta abajo)"""
    d = ImageDraw.Draw(im); lvl = ease_out(min(1, u / 0.6)) if not baja else 1 - ease_out(min(1, u / 0.8)) * 0.85
    d.rounded_rectangle((x - 60, y - 380, x + 60, y + 200), radius=60, fill=(250, 250, 250), outline=(60, 60, 70), width=8)
    d.ellipse((x - 100, y + 140, x + 100, y + 340), fill=(240, 70, 90), outline=(60, 60, 70), width=8)
    top = y + 200 - 560 * lvl; d.rounded_rectangle((x - 38, top, x + 38, y + 220), radius=38, fill=(240, 70, 90))
    paste_c(im, pill("HYPE", 54, fg=WHITE, bg=(240, 70, 90)), x, y - 460, rot=-4)


def cremallera(im, T, u, x=W / 2, y=760):
    """boca con cremallera que se cierra (no te atreves a decirlo)"""
    k = ease_out(clamp(u / 0.5)); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 200, y - 50, x + 200, y + 50), radius=50, fill=(200, 60, 80))
    xe = x - 180 + 360 * k
    for j in range(int(18 * k)): d.rectangle((x - 180 + j * 20, y - 16, x - 170 + j * 20, y + 16), fill=(220, 220, 230))
    d.rounded_rectangle((xe - 22, y - 34, xe + 22, y + 34), radius=8, fill=(240, 200, 70))

def lista_papel(im, T, u, x=800, y=1150, items=("3 PARA REÍR", "2 PARA LLORAR", "1 DE ACCIÓN")):
    """hoja de lista con casillas que se van marcando"""
    k = ease_out(min(1, u / 0.4)); yy = y + (1 - k) * 800 + 6 * math.sin(T * 2); d = ImageDraw.Draw(im)
    d.rectangle((x - 250, yy - 300, x + 250, yy + 300), fill=(252, 250, 240)); d.rectangle((x - 250, yy - 300, x + 250, yy - 230), fill=(220, 60, 60))
    for i, it in enumerate(items):
        ty = yy - 150 + i * 150; d.rectangle((x - 210, ty - 35, x - 140, ty + 35), outline=(60, 60, 70), width=6)
        if u > 0.5 + i * 0.4: d.line((x - 200, ty, x - 178, ty + 26, x - 140, ty - 40), fill=(40, 170, 90), width=12)
        paste_c(im, text_img(it, LG, 44, fill=(50, 50, 60)), x + 40, ty)



V = {}
# 1) MIRADOR — Airi, voz st0, APP (repaso del año; el único "di un número")
V["01_anio_en_anime"] = ("airi", "st0", "lofi14", "app", [
    ("¿Cuántos animes *terminaste* este año?", "¿Cuántos animes… terminaste este año?"),
    ("Llega diciembre: *repaso del año*… y no te acuerdas ni de *la mitad*.", "Llega diciembre… repaso del año… y no te acuerdas ni de la mitad."),
    ("¿Fueron *diez*? ¿*Treinta*? ¿Los de *enero* cuentan?", "¿Fueron diez? ¿Treinta?… ¿Los de enero cuentan?"),
    ("En *Manga Tracker* tus *estadísticas* te dicen cuántos has *completado*.", "En Manga Tracker, tus estadísticas te dicen cuántos has completado."),
    ("¿Cuántos terminaste en 2026? Di un número.", "¿Cuántos terminaste este año? Di un número.")], [
    ([0], punch(A("mirador", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: hojas_calendario(im, T, u + 1.2, x0=790, y0=1050), front=True, t=0.0),
                   dict(k="big", txt="¿CUÁNTOS", y=540, size=150, t=-0.12), dict(k="big", txt="TERMINASTE?", y=700, size=130, t=0.05)])), 0),
    ([1], A("mirador", [K(0.0, "scratch", "confused"), K(q(0, 0.6), "shrug", "tired", O)], cx=300, sc=0.86,
            props=[dict(k="calendar", seq=["ENERO", "JUNIO", "DICIEMBRE"], x=790, y=900, s=1.7, t=0.05, t_end=(0, 0, 0.6)),
                   dict(k="stamp", txt="NI LA MITAD", col=RED, t=q(0, 0.65), y=1180, x=780, size=100)], fx=[dict(k="qmarks", t=q(0, 0.5))]), 0),
    ([2], A("mirador_noche", [K(0.0, "finger_up", "confused", PR), K(q(0, 0.6), "scratch", "dizzy")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: burbujas_num(im, T, u, x=760, y=1000), t=0.05),
                   dict(k="pill", txt="¿ENERO CUENTA?", y=600, x=700, t=q(0, 0.6), rot=-3)]), 0),
    ([3], A_app2(*PERFIL_YO, "mirador", mode="still", callout=(0.73, 0.487, "COMPLETADOS", q(0, 0.5))), 0),
    ([4], A_preg2("¿CUÁNTOS TERMINASTE EN 2026? DI UN NÚMERO", "mirador", sub="TE LEO", logo=True), 1.4)])

# 2) TEATRO — Shin, voz st5, CONTENIDO (opinión polémica)
V["02_final_arruino"] = ("shin", "st5", "lofi15", "contenido", [
    ("Un mal final *arruina* toda la serie.", "Un mal final… arruina toda la serie."),
    ("Años *enganchado*… y en el *último capítulo*, todo se cae.", "Años enganchado… y en el último capítulo, todo se cae."),
    ("Y ya no la *recomiendas*. Ni la vuelves a ver.", "Y ya no la recomiendas… ni la vuelves a ver."),
    ("Aunque todo lo anterior fuera una *obra maestra*.", "Aunque todo lo anterior… fuera una obra maestra."),
    ("¿Qué final te arruinó una serie? Dilo tú.", "¿Qué final te arruinó una serie? Dilo tú.")], [
    ([0], punch(A("teatro", [K(0.0, "shock", "shock", O), K(0.7, "point_r", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: naipes(im, T, u + 0.62, x=800, y=1560), front=True, t=0.0),
                   dict(k="big", txt="UN MAL FINAL", y=540, size=140, t=-0.12), dict(k="big", txt="LO ARRUINA", y=700, size=140, t=0.05)])), 0),
    ([1], A("teatro", [K(0.0, "sit_happy", "happy"), K(q(0, 0.6), "shock", "shock", O)], cx=290, sc=0.86,
            props=[dict(k="counter", a=1, b=5, y=600, x=760, size=150, dur=1.0, t=0.05, suf=" AÑOS"),
                   dict(k="draw", fn=lambda im, T, u: naipes(im, T, u, x=800, y=1560, cae=2.3), t=0.05),
                   dict(k="pill", txt="ÚLTIMO CAPÍTULO", y=780, x=740, t=q(0, 0.55), rot=-3)]), 0),
    ([2], A("teatro_vacio", [K(0.0, "shrug", "tired", O), K(q(0, 0.5), "point_r", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: pulgar_abajo(im, T, u, x=790, y=1150), t=0.05),
                   dict(k="stamp", txt="NO LA RECOMIENDO", col=RED, t=q(0, 0.4), y=640, x=700, size=82)]), 0),
    ([3], A("teatro_vacio", [K(0.0, "present", "proud", OR_), K(q(0, 0.5), "scratch", "cry")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: trofeo_roto(im, T, u, x=790, y=1150), t=0.05),
                   dict(k="pill", txt="OBRA MAESTRA", y=620, x=720, bg=WHITE, t=0.05, rot=3)], fx=[dict(k="sparkle", t=0.1)]), 0),
    ([4], A_preg2("¿QUÉ FINAL TE ARRUINÓ UNA SERIE? DILO TÚ", "teatro", sub="TE LEO"), 1.4)])

# 3) PARQUE — Kaede, voz st4, APP (etiqueta a un amigo)
V["03_amigo_ya_la_vere"] = ("kaede", "st4", "lofi16", "app", [
    ("Etiqueta al amigo del *'ya la veré'*.", "Etiqueta… al amigo del ya la veré."),
    ("Le recomiendas un anime… y te dice: *'sí, sí, esta semana'*.", "Le recomiendas un anime… y te dice: sí, sí, esta semana."),
    ("Pasan *tres meses*… y sigue en el *episodio uno*.", "Pasan tres meses… y sigue en el episodio uno."),
    ("En *Manga Tracker* añades a tus *amigos*… y ves sus *estadísticas*.", "En Manga Tracker añades a tus amigos… y ves sus estadísticas."),
    ("¿Quién es tu amigo del 'ya la veré'? Etiquétalo.", "¿Quién es tu amigo del ya la veré? Etiquétalo.")], [
    ([0], punch(A("parque", [K(0.0, "point_r", "smug", PR), K(0.7, "finger_up", "wink", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: palomas(im, T, u + 0.15, x0=800, y0=1500), front=True, t=0.0),
                   dict(k="big", txt="ETIQUETA", y=540, size=160, t=-0.12), dict(k="big", txt="AL AMIGO…", y=700, size=140, t=0.05)])), 0),
    ([1], A("parque", [K(0.0, "phone_stand", "happy"), K(q(0, 0.6), "phone_stand", "smug")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: chat_burbujas(im, T, u, x=740, y=760), t=0.05)]), 0),
    ([2], A("parque_tarde", [K(0.0, "sit_wait", "tired"), K(q(0, 0.6), "sit_dizzy", "dizzy")], cx=330, sc=0.88,
            props=[dict(k="calendar", seq=["MES 1", "MES 2", "MES 3"], x=790, y=860, s=1.7, t=0.05, t_end=(0, 0, 0.65)),
                   dict(k="stamp", txt="EPISODIO 1", col=RED, t=q(0, 0.7), y=1140, x=780, size=110)], fx=[dict(k="zzz", t=q(0, 0.5))]), 0),
    ([3], A_app2(*AMIGO, "parque", mode="still", callout=(0.81, 0.46, "VIENDO", q(0, 0.5))), 0),
    ([4], A_preg2("¿QUIÉN ES TU AMIGO DEL 'YA LA VERÉ'? ETIQUÉTALO", "parque", sub="MÁNDASELO", logo=True), 1.4)])

# 4) LIBRERÍA — Kei, voz st5, APP (explicativo para guardar)
V["04_one_shot"] = ("kei", "st5", "lofi17", "app", [
    ("¿Qué es un *one-shot*? En diez segundos.", "¿Qué es un one-shot? En diez segundos."),
    ("Un manga de *un solo capítulo*: empieza y acaba ahí.", "Un manga de un solo capítulo… empieza, y acaba ahí."),
    ("Si gusta, se convierte en *serie*: *Naruto* tuvo su one-shot en *1997*.", "Si gusta, se convierte en serie… Naruto tuvo su one-shot en mil novecientos noventa y siete."),
    ("En *Manga Tracker* buscas manga, manhwa o novelas… y *lo apuntas*.", "En Manga Tracker buscas manga, manhwa, o novelas… y lo apuntas."),
    ("¿Qué one-shot merece su serie? Dilo tú.", "¿Qué one-shot merece su propia serie? Dilo tú.")], [
    ([0], punch(A("libreria", [K(0.0, "shock", "shock", O), K(0.7, "finger_up", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: librito(im, T, u + 0.5, x=790, y=1150, label="1", estalla=True), front=True, t=0.0),
                   dict(k="big", txt="¿QUÉ ES UN", y=540, size=140, t=-0.12), dict(k="big", txt="ONE-SHOT?", y=700, size=160, t=0.05)])), 0),
    ([1], A("libreria", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "point_r", "happy", PR)], cx=300, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: librito(im, T, u, x=790, y=1150, label="1"), t=0.05),
                   dict(k="pill", txt="UN SOLO CAPÍTULO", y=600, x=720, t=q(0, 0.25), rot=-3), dict(k="stamp", txt="FIN", col=GREEN, t=q(0, 0.7), y=1450, x=800, size=110)]), 0),
    ([2], A("libreria_noche", [K(0.0, "point_r", "proud", PR), K(q(0, 0.6), "clap", "happy")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: pila_tomos(im, T, u, x=790, y=1560), t=0.05),
                   dict(k="pill", txt="NARUTO · 1997", y=620, x=720, bg=WHITE, t=q(0, 0.45), rot=3)], fx=[dict(k="sparkle", t=q(0, 0.5))]), 0),
    ([3], A_app2(*MANGA, "libreria", callout=(0.46, 0.165, "MANGA", q(0, 0.35))), 0),
    ([4], A_preg2("¿QUÉ ONE-SHOT MERECE SU SERIE? DILO TÚ", "libreria", sub="GUÁRDALO", logo=True), 1.4)])

# 5) RUINAS — Hina, voz st0, CONTENIDO (elige solo tres)
V["05_equipo_tres"] = ("hina", "st0", "lofi18", "contenido", [
    ("Apocalipsis zombi. *Solo tres* personajes.", "Apocalipsis zombi… solo tres personajes."),
    ("Tres personajes de *anime* para sobrevivir contigo.", "Tres personajes de anime… para sobrevivir contigo."),
    ("Uno que *pelee*, uno *listo*… y uno que te *haga reír*.", "Uno que pelee… uno listo… y uno que te haga reír."),
    ("Piénsalo bien… *no hay cambios*.", "Piénsalo bien… no hay cambios."),
    ("¿Quiénes son tus tres? Dilo tú.", "¿Quiénes son tus tres? Dilo tú.")], [
    ([0], punch(A("ruinas", [K(0.0, "run", "shock")], run_until=99, xmove=lambda T: 200 + 60 * T, cx=W / 2, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: manos_zombi(im, T, u + 0.4, y=1880), front=True, t=0.0),
                   dict(k="big", txt="APOCALIPSIS", y=540, size=140, t=-0.12), dict(k="big", txt="SOLO TRES", y=700, size=160, t=0.05)])), 0),
    ([1], A("ruinas", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "finger_up", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tres_huecos(im, T, u, x=745, y=1080), t=0.05),
                   dict(k="pill", txt="SOLO ANIME", y=620, x=740, t=q(0, 0.4), rot=-3)]), 0),
    ([2], A("ruinas", [K(0.0, "point_r", "happy", PR), K(q(0, 0.7), "clap", "wink")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tres_huecos(im, T, u, x=745, y=1080, icons=(ic_puno, ic_bombilla, ic_risa)), t=0.05)]), 0),
    ([3], A("ruinas_niebla", [K(0.0, "finger_up", "smug", PR), K(q(0, 0.5), "shrug", "smug", O)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: candado(im, T, u, x=790, y=1150), t=0.05),
                   dict(k="stamp", txt="SIN CAMBIOS", col=RED, t=q(0, 0.55), y=640, x=720, size=100)]), 0),
    ([4], A_preg2("¿QUIÉNES SON TUS TRES? DILO TÚ", "ruinas", sub="TE LEO"), 1.4)])

# 6) PLATÓ DE DEBATE — Sara, voz st4, CONTENIDO (opinión polémica)
V["06_manga_mejor_anime"] = ("sara", "st4", "lofi19", "contenido", [
    ("El manga *siempre* es mejor que el anime.", "El manga… siempre es mejor que el anime."),
    ("Más *detalles*, más *escenas*… y nadie te recorta nada.", "Más detalles, más escenas… y nadie te recorta nada."),
    ("Pero el anime tiene *música*, *voces*… y peleas que *se mueven*.", "Pero el anime tiene música, voces… y peleas que se mueven."),
    ("Y hay adaptaciones que *superan* al original.", "Y hay adaptaciones… que superan al original."),
    ("¿Manga o anime? Defiende el tuyo.", "¿Manga, o anime? Defiende el tuyo.")], [
    ([0], punch(A("plato", [K(0.0, "point_r", "smug", PR), K(0.7, "finger_up", "proud", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: libro_golpe(im, T, u + 0.27, x=800, y=1130), front=True, t=0.0),
                   dict(k="big", txt="EL MANGA", y=540, size=150, t=-0.12), dict(k="big", txt="SIEMPRE GANA", y=700, size=130, t=0.05)])), 0),
    ([1], A("plato", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "point_r", "happy", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tijeras_cine(im, T, u, x=770, y=1150), t=0.05),
                   dict(k="pill", txt="SIN RECORTES", y=620, x=720, t=q(0, 0.6), rot=-3)]), 0),
    ([2], A("plato_azul", [K(0.0, "arms_up", "happy", O), K(q(0, 0.6), "clap", "wink")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: micro_notas(im, T, u, x=790, y=1200), t=0.05),
                   dict(k="pill", txt="MÚSICA · VOCES", y=620, x=720, bg=WHITE, t=q(0, 0.2), rot=3)], fx=[dict(k="notes", t=0.0)]), 0),
    ([3], A("plato_azul", [K(0.0, "shrug", "smug", O), K(q(0, 0.5), "point_r", "proud", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: marcador(im, T, u, x=W / 2 + 140, y=880), t=0.05),
                   dict(k="stamp", txt="EMPATE", col=(235, 150, 30), t=q(0, 0.6), y=1200, x=760, size=110)]), 0),
    ([4], A_preg2("¿MANGA O ANIME? DEFIENDE EL TUYO", "plato", sub="TE LEO"), 1.4)])

# 7) MERCADILLO NAVIDEÑO — Jun, voz st5, APP (etiqueta a un amigo)
V["07_amigo_invisible"] = ("jun", "st5", "lofi20", "app", [
    ("Amigo invisible otaku: *regala una lista*.", "Amigo invisible otaku… regala una lista."),
    ("No sabes qué regalarle… y acabas comprando *otra taza*.", "No sabes qué regalarle… y acabas comprando otra taza."),
    ("Regálale *cinco animes* que sabes que le van a *encantar*.", "Regálale cinco animes… que sabes que le van a encantar."),
    ("En *Manga Tracker* creas tu *lista*, pública o privada… y se la enseñas.", "En Manga Tracker creas tu lista… pública, o privada… y se la enseñas."),
    ("¿Qué anime le regalarías? Etiquétalo.", "¿Qué anime le regalarías a tu mejor amigo? Etiquétalo.")], [
    ([0], punch(A("mercadillo", [K(0.0, "arms_up", "happy", O), K(0.7, "point_r", "wink", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: caja_salta(im, T, u + 0.3, x=800, y=1520), front=True, t=0.0),
                   dict(k="big", txt="AMIGO", y=540, size=170, t=-0.12), dict(k="big", txt="INVISIBLE", y=710, size=150, t=0.05)])), 0),
    ([1], A("mercadillo", [K(0.0, "scratch", "confused"), K(q(0, 0.6), "shrug", "tired", O)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: taza_cae(im, T, u, x=790, y=1300), t=0.05),
                   dict(k="stamp", txt="OTRA TAZA", col=RED, t=q(0, 0.6), y=700, x=740, size=110)], fx=[dict(k="qmarks", t=0.1)]), 0),
    ([2], A("mercadillo_noche", [K(0.0, "write", "happy"), K(q(0, 0.6), "present", "proud", OR_)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: lista_papel(im, T, u, x=790, y=1150, items=("ANIME 1", "ANIME 2", "…Y 3 MÁS")), t=0.05),
                   dict(k="pill", txt="5 ANIMES", y=600, x=720, t=0.05, rot=-4)], fx=[dict(k="hearts", t=q(0, 0.6))]), 0),
    ([3], A_app2(*LISTAS, "mercadillo", callout=(0.40, 0.35, "TU LISTA", q(0, 0.4))), 0),
    ([4], A_preg2("¿QUÉ ANIME LE REGALARÍAS? ETIQUÉTALO", "mercadillo", sub="MÁNDASELO", logo=True), 1.4)])

# 8) ACUARIO — Nao, voz st5, CONTENIDO (opinión polémica)
V["08_popular_no_aguantas"] = ("nao", "st5", "lofi1", "contenido", [
    ("Ese anime que *todos aman*… y tú no.", "Ese anime que todos aman… y tú no."),
    ("Todo el mundo hablando de él… lo empiezas *con ganas*…", "Todo el mundo hablando de él… lo empiezas con ganas…"),
    ("Y nada. *Tres capítulos* después… sigues sin entender el *hype*.", "Y nada. Tres capítulos después… sigues sin entender el hype."),
    ("Y no te atreves a decirlo *en voz alta*.", "Y no te atreves… a decirlo en voz alta."),
    ("Dilo aquí: ¿cuál es el tuyo?", "Dilo aquí… ¿cuál es el tuyo?")], [
    ([0], punch(A("acuario", [K(0.0, "shrug", "smug", O), K(0.8, "shrug", "tired", O)], cx=W / 2 - 160, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: corazones_publico(im, T, u + 0.3), t=0.0),
                   dict(k="big", txt="TODOS LO AMAN", y=540, size=130, t=-0.12), dict(k="big", txt="…Y TÚ NO", y=700, size=160, t=0.05)])), 0),
    ([1], A("acuario", [K(0.0, "arms_up", "happy", O), K(q(0, 0.6), "phone_stand", "happy")], cx=300, sc=0.88,
            props=[dict(k="draw", fn=lambda im, T, u: medidor_hype(im, T, u, x=820, y=1150), t=0.05),
                   dict(k="pill", txt="CON GANAS", y=620, x=640, bg=WHITE, t=q(0, 0.6), rot=3)]), 0),
    ([2], A("acuario_azul", [K(0.0, "phone_stand", "tired"), K(q(0, 0.6), "scratch", "confused")], cx=300, sc=0.88,
            props=[dict(k="draw", fn=lambda im, T, u: medidor_hype(im, T, u, x=820, y=1150, baja=True), t=0.05),
                   dict(k="counter", a=1, b=3, y=620, x=640, size=130, dur=0.9, t=0.05, suf=" CAP.")], fx=[dict(k="qmarks", t=q(0, 0.6))]), 0),
    ([3], A("acuario_azul", [K(0.0, "shock", "shock", O), K(q(0, 0.5), "stand", "tired")], cx=W / 2, sc=0.88,
            props=[dict(k="draw", fn=lambda im, T, u: cremallera(im, T, u, x=W / 2, y=640), t=0.05),
                   dict(k="stamp", txt="SHHH…", col=(235, 70, 130), t=q(0, 0.55), y=830, size=110)]), 0),
    ([4], A_preg2("DILO AQUÍ: ¿CUÁL ES EL TUYO?", "acuario", sub="TE LEO"), 1.4)])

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
