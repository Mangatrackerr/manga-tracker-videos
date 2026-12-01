# Lote del 01/12/2026 (tarea diaria automática): 8 vídeos, cada uno con personaje, escenario, temática y animación distintos.
# Revisión del 30/11: mitad voz de chico, 2 temas "explicativos útiles" para guardar (capítulo/tomo, OVA/ONA), cierres "dilo tú" / "di un número".
# 4 de contenido + 4 con la app integrada, ya ordenados para alternar (04/12 14:30 app, 21:00 contenido; 05/12 al revés...).
# Escenarios nuevos: escenarios5.py. Personajes nuevos: looks.py (haru, saki, daichi, yuki, mio, ryo, emi, tomo).
# Uso: python3 pipeline/satira/lote_2026-12-01a.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios5 as EC5, voz_viva
from looks import LOOKS
EC5.instalar5(); voz_viva.patch(M)
M.SUBS += [("Naruto", "Narúto"), ("Kimetsu no Yaiba", "Kimétsu no Yáiba"), ("Dragon Ball", "Dragon Bol"), ("opening", "ópenin"), ("intro", "íntro")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-01a"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
MANGA = (72.0, 74.6); PERFIL = (129.45, 129.55); LISTAS = (105.0, 107.4); INICIO = (19.5, 24.0)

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



# ---------- props dibujados (lote 01a) ----------
def hojas_volando(im, T, u, x0=W / 2 + 150, y0=1150, n=14):
    """hojas impresas que salen disparadas de la imprenta en abanico"""
    rnd = random.Random(21)
    for j in range(n):
        a = rnd.uniform(-2.6, -0.5); sp = rnd.uniform(700, 1200); v = (u * 0.9 + j / n) % 1.2
        x = x0 + math.cos(a) * sp * v; y = y0 + math.sin(a) * sp * v + 900 * v * v; rot = (u * 260 + j * 41) % 360
        pz = Image.new("RGBA", (150, 200), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rectangle((0, 0, 150, 200), fill=(250, 250, 244), outline=(200, 200, 210), width=3)
        for k in range(3): dz.rectangle((12 + (k % 2) * 66, 14 + (k // 2) * 90, 70 + (k % 2) * 66, 96 + (k // 2) * 90), outline=(60, 60, 70), width=4)   # viñetas
        paste_c(im, pz.rotate(rot, expand=True), x, y, 1.0)


def revista(im, T, u, x=800, y=1150, label="SEMANAL"):
    """revista semanal gorda que cae y rebota"""
    k = ease_out(min(1, u / 0.5)); yy = y - (1 - k) * 900 + 8 * math.sin(T * 2); d = ImageDraw.Draw(im)
    d.rectangle((x - 170, yy - 240, x + 190, yy + 240), fill=(200, 200, 190)); d.rectangle((x - 190, yy - 250, x + 170, yy + 230), fill=(240, 70, 70))
    d.rectangle((x - 170, yy - 230, x + 150, yy - 130), fill=(255, 230, 90)); d.rectangle((x - 150, yy - 100, x + 130, yy + 200), fill=(250, 250, 245))
    for j in range(4): d.rectangle((x - 140 + (j % 2) * 140, yy - 90 + (j // 2) * 145, x - 10 + (j % 2) * 140, yy + 40 + (j // 2) * 145), outline=(60, 60, 70), width=5)
    paste_c(im, text_img(label, LG, 56, fill=(150, 30, 30)), x - 10, yy - 180)


def apilar_tomo(im, T, u, x=800, y=1450, n=10):
    """capítulos (hojas finas) que caen y se apilan; al final se cierran en un tomo con lomo"""
    d = ImageDraw.Draw(im); m = min(n, int(u / 0.12) + 1)
    for j in range(m):
        v = u - j * 0.12; yy = min(y - j * 26, -100 + 2600 * v * v); c = [(250, 250, 244), (240, 240, 232)][j % 2]
        d.rectangle((x - 170, yy - 22, x + 170, yy), fill=c, outline=(170, 170, 180), width=3)
    if u > n * 0.12 + 0.25:
        k = ease_out(min(1, (u - n * 0.12 - 0.25) / 0.3)); top = y - n * 26 - 10
        d.rectangle((x - 185, top - 20 * k, x - 160, y + 4), fill=(60, 110, 200)); d.rectangle((x - 185, top - 20 * k, x + 185, top), fill=(60, 110, 200))
        paste_c(im, text_img("TOMO", LG, 70, fill=WHITE, stroke=5), x, top - 60, k)


def vhs_lluvia(im, T, u, n=9):
    """cintas de vídeo genéricas cayendo y girando"""
    rnd = random.Random(31)
    for j in range(n):
        x = rnd.uniform(120, W - 120); v = u + j * 0.13; y = -200 + ((v * 900) % 2300); rot = (v * 180 + j * 50) % 360
        pz = Image.new("RGBA", (260, 150), (0, 0, 0, 0)); dz = ImageDraw.Draw(pz); dz.rounded_rectangle((0, 0, 260, 150), radius=12, fill=(36, 36, 44))
        dz.rectangle((30, 20, 230, 70), fill=[(250, 250, 250), (250, 200, 60), (230, 70, 80)][j % 3]); dz.ellipse((50, 85, 110, 135), fill=(200, 200, 210)); dz.ellipse((150, 85, 210, 135), fill=(200, 200, 210))
        paste_c(im, pz.rotate(rot, expand=True), x, y, 1.0)


def cinta(im, T, u, x=800, y=1100, label="OVA"):
    """una cinta de vídeo grande con etiqueta"""
    k = ease_out(min(1, u / 0.4)); yy = y + (1 - k) * 800 + 10 * math.sin(T * 2.2); d = ImageDraw.Draw(im)
    d.rounded_rectangle((x - 230, yy - 140, x + 230, yy + 140), radius=18, fill=(36, 36, 44)); d.rectangle((x - 180, yy - 110, x + 180, yy - 20), fill=(250, 250, 245))
    for cx in (x - 110, x + 110):
        d.ellipse((cx - 55, yy + 10, cx + 55, yy + 120), fill=(210, 210, 220)); a = T * 3
        for j in range(3): aa = a + j * 2.1; d.line((cx, yy + 65, cx + 40 * math.cos(aa), yy + 65 + 40 * math.sin(aa)), fill=(90, 90, 100), width=8)
    paste_c(im, text_img(label, LG, 80, fill=(200, 40, 50)), x, yy - 62)


def tele_tachada(im, T, u, x=280, y=760):
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 130, y - 100, x + 130, y + 100), radius=20, fill=(70, 70, 80)); d.rounded_rectangle((x - 105, y - 80, x + 80, y + 80), radius=16, fill=(120, 170, 200))
    k = ease_out(clamp((u - 0.2) / 0.3))
    if k > 0: d.line((x - 150, y - 120, x - 150 + 300 * k, y - 120 + 240 * k), fill=RED, width=22)


def wifi(im, T, u, x=800, y=1200):
    """portátil con ondas de wifi que salen despacio"""
    d = ImageDraw.Draw(im); k = ease_out(min(1, u / 0.4)); yy = y + (1 - k) * 700
    d.rounded_rectangle((x - 220, yy - 260, x + 220, yy + 30), radius=16, fill=(50, 50, 60)); d.rectangle((x - 195, yy - 235, x + 195, yy + 5), fill=(90, 180, 230))
    d.polygon([(x - 270, yy + 30), (x + 270, yy + 30), (x + 300, yy + 70), (x - 300, yy + 70)], fill=(80, 80, 94))
    for j in range(3):
        v = (u * 0.7 + j / 3) % 1; R = 60 + v * 260; a = int(230 * (1 - v))
        ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(ov).arc((x - R, yy - 300 - R, x + R, yy - 300 + R), 220, 320, fill=(255, 255, 255, a), width=16); im.alpha_composite(ov)


def bola_energia(im, T, u, x=820, y=1050, col=(170, 80, 255)):
    """bola de energía oscura que crece y late (pulso lento)"""
    s = min(1, 0.4 + u * 0.8) * (1 + 0.07 * math.sin(T * 3)); r = 170 * s
    ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    d.ellipse((x - r * 1.8, y - r * 1.8, x + r * 1.8, y + r * 1.8), fill=col + (70,)); im.alpha_composite(ov.filter(ImageFilter.GaussianBlur(40)))
    d = ImageDraw.Draw(im); d.ellipse((x - r, y - r, x + r, y + r), fill=col); d.ellipse((x - r * 0.6, y - r * 0.6, x + r * 0.6, y + r * 0.6), fill=(240, 220, 255))
    for j in range(8):
        a = T * 1.5 + j * math.pi / 4; d.line((x + r * 1.1 * math.cos(a), y + r * 1.1 * math.sin(a), x + r * 1.6 * math.cos(a + 0.3), y + r * 1.6 * math.sin(a + 0.3)), fill=col, width=10)


def pergamino(im, T, u, x=800, y=1150, lines=("SU HISTORIA",)):
    """pergamino que se desenrolla"""
    k = ease_out(min(1, u / 0.6)); h = 80 + 420 * k; d = ImageDraw.Draw(im)
    d.rectangle((x - 200, y - h / 2, x + 200, y + h / 2), fill=(245, 230, 190))
    for yy in (y - h / 2, y + h / 2): d.rounded_rectangle((x - 230, yy - 30, x + 230, yy + 30), radius=30, fill=(200, 170, 120))
    if k > 0.6:
        for i, l in enumerate(lines): paste_c(im, text_img(l, LG, 54, fill=(120, 60, 30)), x, y - 40 * (len(lines) - 1) + i * 80, (k - 0.6) / 0.4)


def balanza(im, T, u, x=820, y=1150, a1="HÉROE", a2="VILLANO", L=230):
    """balanza que se inclina despacio hacia el villano"""
    ang = math.radians(-14 * ease_out(min(1, u / 1.0)) + 3 * math.sin(T * 1.5)); d = ImageDraw.Draw(im); g = (220, 180, 70)
    d.rectangle((x - 14, y - 260, x + 14, y + 260), fill=g); d.rounded_rectangle((x - 130, y + 250, x + 130, y + 290), radius=12, fill=g)
    lx, ly = x - L * math.cos(ang), y - 260 + L * math.sin(ang); rx, ry = x + L * math.cos(ang), y - 260 - L * math.sin(ang)
    d.line((lx, ly, rx, ry), fill=g, width=16)
    for (px, py, t) in ((lx, ly, a1), (rx, ry, a2)):
        d.line((px, py, px - 80, py + 180), fill=g, width=5); d.line((px, py, px + 80, py + 180), fill=g, width=5); d.chord((px - 120, py + 120, px + 120, py + 240), 0, 180, fill=g)
        paste_c(im, pill(t, 40, fg=DARK, bg=WHITE), px, py + 270)


def remolino(im, T, u, x=W / 2, y=760):
    """espiral que gira sobre la cabeza (dándole vueltas)"""
    d = ImageDraw.Draw(im); pts = []
    for j in range(80):
        a = j * 0.25 + T * 2.5; r = 6 + j * 2.6; pts.append((x + r * math.cos(a), y + r * 0.55 * math.sin(a)))
    d.line(pts, fill=(255, 255, 255), width=10, joint="curve")


def regalo(im, T, u, x=820, y=1350):
    """caja de regalo que se abre de golpe y suelta tarjetas de colores"""
    d = ImageDraw.Draw(im); k = ease_out(min(1, u / 0.35))
    d.rectangle((x - 170, y - 170, x + 170, y + 120), fill=(60, 140, 90)); d.rectangle((x - 25, y - 170, x + 25, y + 120), fill=(240, 200, 60))
    lid_y = y - 200 - 260 * k; rot = -35 * k
    lid = Image.new("RGBA", (400, 90), (0, 0, 0, 0)); ImageDraw.Draw(lid).rectangle((0, 0, 400, 90), fill=(80, 170, 110)); ImageDraw.Draw(lid).rectangle((175, 0, 225, 90), fill=(240, 200, 60))
    paste_c(im, lid.rotate(rot, expand=True), x - 120 * k, lid_y)
    rnd = random.Random(4)
    for j in range(10):
        a = rnd.uniform(-2.5, -0.6); sp = rnd.uniform(500, 900); v = min(1.2, u * 1.1 + 0.05)
        cx = x + math.cos(a) * sp * v; cy = y - 180 + math.sin(a) * sp * v + 500 * v * v
        d.rounded_rectangle((cx - 40, cy - 56, cx + 40, cy + 56), radius=10, fill=[(230, 70, 90), (90, 160, 255), (255, 190, 60), (130, 90, 230), (60, 200, 150)][j % 5])


def lista_papel(im, T, u, x=800, y=1150, items=("3 PARA REÍR", "2 PARA LLORAR", "1 DE ACCIÓN")):
    """hoja de lista con casillas que se van marcando"""
    k = ease_out(min(1, u / 0.4)); yy = y + (1 - k) * 800 + 6 * math.sin(T * 2); d = ImageDraw.Draw(im)
    d.rectangle((x - 250, yy - 300, x + 250, yy + 300), fill=(252, 250, 240)); d.rectangle((x - 250, yy - 300, x + 250, yy - 230), fill=(220, 60, 60))
    for i, it in enumerate(items):
        ty = yy - 150 + i * 150; d.rectangle((x - 210, ty - 35, x - 140, ty + 35), outline=(60, 60, 70), width=6)
        if u > 0.5 + i * 0.4: d.line((x - 200, ty, x - 178, ty + 26, x - 140, ty - 40), fill=(40, 170, 90), width=12)
        paste_c(im, text_img(it, LG, 44, fill=(50, 50, 60)), x + 40, ty)


def roca(im, T, u, y=1560, label="EP. 4"):
    """roca enorme que rueda por el camino"""
    x = -300 + u * 700; r = 210; a = u * 3.3; d = ImageDraw.Draw(im)
    d.ellipse((x - r, y - r, x + r, y + r), fill=(130, 120, 110)); d.ellipse((x - r * 0.8, y - r * 0.85, x + r * 0.5, y + r * 0.2), fill=(150, 140, 130))
    for j in range(3):
        aa = a + j * 2.1; d.ellipse((x + 110 * math.cos(aa) - 26, y + 110 * math.sin(aa) - 18, x + 110 * math.cos(aa) + 26, y + 110 * math.sin(aa) + 18), fill=(100, 92, 86))
    paste_c(im, text_img(label, LG, 70, fill=WHITE, stroke=6), x, y, rot=-math.degrees(a) % 360 if False else 0)
    for j in range(5): d.ellipse((x - r - 40 - j * 50, y + r - 30 - (j % 2) * 20, x - r - j * 50, y + r - (j % 2) * 20), fill=(210, 180, 130))


def ecualizador(im, T, u, x=W / 2, y=1300, n=9):
    """barras de ecualizador que suben y bajan + notas saliendo"""
    d = ImageDraw.Draw(im)
    for j in range(n):
        h = 120 + 260 * abs(math.sin(T * (2.0 + j * 0.37) + j)); cx = x + (j - n // 2) * 90
        c = [(255, 90, 160), (90, 200, 255), (255, 220, 90)][j % 3]; d.rounded_rectangle((cx - 32, y - h, cx + 32, y), radius=14, fill=c)
    for j in range(6):
        v = (u * 0.6 + j / 6) % 1; nx = x + (j - 2.5) * 160 + 40 * math.sin(T * 2 + j); ny = y - 300 - v * 700
        note(d, nx, ny, (255, 255, 255))


def boton_saltar(im, T, u, x=W / 2 + 180, y=1050, pulsar=False):
    """botón SALTAR INTRO; un dedo se acerca y se retira (o lo pulsa al instante)"""
    k = 0.55 + 0.45 * math.sin(u * 2.2) if not pulsar else max(0, 1 - u / 0.35)
    pressed = pulsar and u > 0.35; sc = 0.94 if pressed else 1.0
    paste_c(im, pill("SALTAR INTRO" if not pressed else "SALTADO", 66, fg=WHITE if not pressed else DARK, bg=(40, 40, 50) if not pressed else GREEN), x, y, sc)
    d = ImageDraw.Draw(im); fy = y + 90 + 240 * k; fx = x + 40
    d.rounded_rectangle((fx - 40, fy, fx + 40, fy + 260), radius=40, fill=(246, 210, 180)); d.ellipse((fx - 26, fy + 8, fx + 26, fy + 50), fill=(255, 235, 225))


def fin_cae(im, T, u, x=W / 2 + 160, y=1150):
    """cartel de FIN que cae, rebota y levanta polvo"""
    t = min(1, u / 0.35); yy = -300 + (y + 300) * (t * t) if u < 0.35 else y - 40 * abs(math.sin((u - 0.35) * 8)) * max(0, 1 - (u - 0.35) * 2)
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 230, yy - 130, x + 230, yy + 130), radius=20, fill=(30, 26, 34)); d.rounded_rectangle((x - 210, yy - 110, x + 210, yy + 110), radius=14, outline=(250, 240, 200), width=6)
    paste_c(im, text_img("FIN", LG, 150, fill=(250, 240, 200)), x, yy + 8)
    if u > 0.35:
        v = min(1, (u - 0.35) / 0.6); ov = Image.new("RGBA", im.size, (0, 0, 0, 0)); R = 120 + 300 * v
        ImageDraw.Draw(ov).ellipse((x - R, y + 130 - R * 0.25, x + R, y + 130 + R * 0.25), fill=(240, 230, 210, int(160 * (1 - v)))); im.alpha_composite(ov)


def creditos(im, T, u, x=W / 2, y0=1160):
    """créditos genéricos que suben despacio"""
    d = ImageDraw.Draw(im)
    for j in range(14):
        y = y0 + j * 90 - u * 160
        if 380 < y < 1150: w = 160 + (j * 53) % 200; d.rounded_rectangle((x - w, y, x + w, y + 22), radius=10, fill=(230, 230, 240, 200))


def tele_edad(im, T, u, x=W / 2, y=800):
    """ruleta de números de edad que gira rápido y frena"""
    k = min(1, u / 1.4); sp = (1 - ease_out(k)); n = int(15 + (T * 40 * sp) % 30) if k < 1 else 25
    d = ImageDraw.Draw(im); d.rounded_rectangle((x - 210, y - 130, x + 210, y + 130), radius=26, fill=(24, 30, 34)); d.rounded_rectangle((x - 210, y - 130, x + 210, y + 130), radius=26, outline=YEL, width=10)
    paste_c(im, text_img(str(n) if k < 1 else "??", LG, 180, fill=(140, 220, 255)), x, y + 10)


V = {}
# 1) IMPRENTA — Haru, voz st5, APP (explicativo útil)
V["01_capitulo_tomo"] = ("haru", "st5", "lofi6", "app", [
    ("¿Capítulo o tomo? *No es lo mismo*.", "¿Capítulo, o tomo?… No es lo mismo."),
    ("El manga sale primero por *capítulos*, en *revistas semanales*.", "El manga sale primero por capítulos… en revistas semanales."),
    ("Luego se juntan unos *nueve o diez*… y eso es un *tomo*.", "Luego se juntan unos nueve o diez… y eso es un tomo."),
    ("En *Manga Tracker* sigues tu manga… y apuntas *por dónde vas*.", "En Manga Tracker sigues tu manga… y apuntas por dónde vas."),
    ("¿Por qué capítulo vas? Di un número.", "¿Por qué capítulo vas? Di un número.")], [
    ([0], punch(A("imprenta", [K(0.0, "shock", "shock", O), K(0.7, "finger_up", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: hojas_volando(im, T, u + 0.5, x0=720, y0=1150), front=True, t=0.0),
                   dict(k="big", txt="¿CAPÍTULO", y=540, size=150, t=-0.12), dict(k="big", txt="O TOMO?", y=700, size=150, t=0.05)])), 0),
    ([1], A("imprenta", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "point_r", "happy", PR)], cx=300, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: revista(im, T, u, x=800, y=1180), t=0.05),
                   dict(k="pill", txt="CAPÍTULO A CAPÍTULO", y=600, t=q(0, 0.2), rot=-3), dict(k="pill", txt="CADA SEMANA", x=760, y=760, bg=WHITE, t=q(0, 0.6), rot=3)]), 0),
    ([2], A("imprenta_noche", [K(0.0, "point_r", "proud", PR), K(q(0, 0.7), "clap", "happy")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: apilar_tomo(im, T, u, x=790, y=1520), t=0.05),
                   dict(k="counter", a=1, b=10, y=600, size=150, dur=1.2, t=0.05, suf=" CAP."), dict(k="stamp", txt="= 1 TOMO", col=GREEN, t=q(0, 0.75), y=800, x=700, size=100)]), 0),
    ([3], A_app2(*MANGA, "imprenta", callout=(0.46, 0.165, "MANGA", q(0, 0.35))), 0),
    ([4], A_preg2("¿POR QUÉ CAPÍTULO VAS? DI UN NÚMERO", "imprenta", sub="GUÁRDALO", logo=True), 1.4)])

# 2) VIDEOCLUB — Saki, voz st0, CONTENIDO (explicativo útil)
V["02_ova_ona"] = ("saki", "st0", "lofi7", "contenido", [
    ("*OVA*, *ONA*… ¿qué significa cada una?", "Ova, ona… ¿qué significa cada una?"),
    ("Una *OVA* se hacía para venderse *directamente en vídeo*… sin pasar por la tele.", "Una ova se hacía para venderse directamente en vídeo… sin pasar por la tele."),
    ("Una *ONA* se estrena *directamente en internet*.", "Una ona se estrena… directamente en internet."),
    ("Y un *especial* es un episodio *aparte*, fuera de la temporada.", "Y un especial es un episodio aparte… fuera de la temporada."),
    ("¿La mejor OVA que has visto? Dilo tú.", "¿Cuál es la mejor ova que has visto? Dilo tú.")], [
    ([0], punch(A("videoclub", [K(0.0, "shock", "shock", O), K(0.7, "scratch", "confused")], cx=W / 2, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: vhs_lluvia(im, T, u + 0.6), front=True, t=0.0),
                   dict(k="big", txt="OVA, ONA…", y=540, size=160, t=-0.12), dict(k="big", txt="¿QUÉ SON?", y=710, size=130, t=0.05)])), 0),
    ([1], A("videoclub", [K(0.0, "present", "proud", OR_), K(q(0, 0.6), "point_r", "smug", PR)], cx=300, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: cinta(im, T, u, x=790, y=1150, label="OVA"), t=0.05),
                   dict(k="draw", fn=lambda im, T, u: tele_tachada(im, T, u, x=790, y=760), t=q(0, 0.5)),
                   dict(k="pill", txt="DIRECTO A VÍDEO", y=560, t=q(0, 0.3), rot=-3)]), 0),
    ([2], A("videoclub_noche", [K(0.0, "point_r", "happy", PR), K(q(0, 0.6), "finger_up", "wink", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: wifi(im, T, u, x=790, y=1250), t=0.05),
                   dict(k="pill", txt="ONA = INTERNET", y=600, t=q(0, 0.3), rot=3)]), 0),
    ([3], A("videoclub", [K(0.0, "present", "happy", OR_), K(q(0, 0.6), "point_up_r", "proud", PR)], cx=300, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: cinta(im, T, u, x=790, y=1150, label="ESPECIAL"), t=0.05),
                   dict(k="stamp", txt="FUERA DE TEMPORADA", col=(40, 30, 70), t=q(0, 0.55), y=680, size=78)], fx=[dict(k="stars", t=q(0, 0.3))]), 0),
    ([4], A_preg2("¿LA MEJOR OVA QUE HAS VISTO? DILO TÚ", "videoclub", sub="GUÁRDALO"), 1.4)])

# 3) GUARIDA — Daichi, voz st5, CONTENIDO (opinión discutible)
V["03_villano_razon"] = ("daichi", "st5", "lofi8", "contenido", [
    ("El villano *tenía razón*. Y lo sabes.", "El villano… tenía razón. Y lo sabes."),
    ("Te pasas la serie *odiándole*… y de repente, descubres *su historia*.", "Te pasas la serie odiándole… y de repente, descubres su historia."),
    ("Y piensas: *pues no estaba tan equivocado*.", "Y piensas: pues… no estaba tan equivocado."),
    ("El héroe gana… pero tú te quedas *dándole vueltas*.", "El héroe gana… pero tú, te quedas dándole vueltas."),
    ("¿Qué villano tenía razón? Dilo tú.", "¿Qué villano tenía razón? Dilo tú.")], [
    ([0], punch(A("guarida", [K(0.0, "point_r", "smug", PR), K(0.8, "finger_up", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: bola_energia(im, T, u + 0.5, x=800, y=1080), front=True, t=0.0),
                   dict(k="big", txt="TENÍA RAZÓN", y=560, size=150, t=-0.12)])), 0),
    ([1], A("guarida", [K(0.0, "shock", "shock", O), K(q(0, 0.55), "present", "confused", OR_)], cx=290, sc=0.86,
            props=[dict(k="stamp", txt="ODIO", col=RED, t=0.05, y=620, x=760, size=110),
                   dict(k="draw", fn=lambda im, T, u: pergamino(im, T, u, x=790, y=1180, lines=("SU", "HISTORIA")), t=q(0, 0.5))]), 0),
    ([2], A("guarida_luz", [K(0.0, "scratch", "confused"), K(q(0, 0.6), "shrug", "smug", O)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: balanza(im, T, u, x=730, y=1200), t=0.05),
                   dict(k="pill", txt="¿TAN EQUIVOCADO?", y=580, t=q(0, 0.4), rot=-3)]), 0),
    ([3], A("guarida_luz", [K(0.0, "clap", "happy"), K(q(0, 0.45), "sit_wait", "tired")], cx=W / 2, sc=0.88,
            props=[dict(k="rain", kind="confetti", t=0.0, t_out=q(0, 0.45)), dict(k="pill", txt="EL HÉROE GANA", y=580, bg=WHITE, t=0.05, rot=3),
                   dict(k="draw", fn=lambda im, T, u: remolino(im, T, u, x=W / 2, y=860), t=q(0, 0.5), front=True)]), 0),
    ([4], A_preg2("¿QUÉ VILLANO TENÍA RAZÓN? DILO TÚ", "guarida", sub="TE LEO"), 1.4)])

# 4) SALÓN NAVIDEÑO — Yuki, voz st0, APP
V["04_lista_navidad"] = ("yuki", "st0", "lofi9", "app", [
    ("Estas Navidades: *maratón de anime*.", "Estas Navidades… maratón de anime."),
    ("Vacaciones, manta… y te pasas *media tarde* eligiendo qué ver.", "Vacaciones… una manta… y te pasas media tarde, eligiendo qué ver."),
    ("Haz la lista *antes*: tres para reír, dos para llorar…", "Haz la lista antes: tres para reír, dos para llorar…"),
    ("En *Manga Tracker* creas tu *propia lista*, pública o privada.", "En Manga Tracker creas tu propia lista… pública, o privada."),
    ("¿Qué cae estas fiestas? Dilo tú.", "¿Qué anime vas a ver estas fiestas? Dilo tú.")], [
    ([0], punch(A("salon_nav", [K(0.0, "arms_up", "happy", O), K(0.7, "point_r", "wink", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: regalo(im, T, u + 0.25, x=790, y=1420), front=True, t=0.0),
                   dict(k="big", txt="MARATÓN", y=540, size=170, t=-0.12), dict(k="big", txt="DE NAVIDAD", y=710, size=130, t=0.05)])), 0),
    ([1], A("salon_nav", [K(0.0, "sit_phone", "neutral"), K(q(0, 0.6), "sit_wait", "tired")], cx=330, sc=0.88,
            props=[dict(k="clock", x=800, y=760, r=150, speed=6, t=0.05), dict(k="pill", txt="MEDIA TARDE", x=760, y=1010, t=q(0, 0.4), rot=-3),
                   dict(k="stamp", txt="¿QUÉ VEO?", col=RED, t=q(0, 0.7), y=1180, x=760, size=100)], fx=[dict(k="qmarks", t=q(0, 0.7))]), 0),
    ([2], A("salon_nav_noche", [K(0.0, "write", "happy"), K(q(0, 0.6), "present", "proud", OR_)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: lista_papel(im, T, u, x=790, y=1150), t=0.05),
                   dict(k="pill", txt="ANTES", y=600, x=560, t=0.05, rot=-4)]), 0),
    ([3], A_app2(*LISTAS, "salon_nav", callout=(0.40, 0.35, "TU LISTA", q(0, 0.4))), 0),
    ([4], A_preg2("¿QUÉ CAE ESTAS FIESTAS? DILO TÚ", "salon_nav", sub="TE LEO", logo=True), 1.4)])

# 5) BOSQUE — Mio, voz st4, APP
V["05_abandonar"] = ("mio", "st4", "lofi10", "app", [
    ("Abandonar un anime *no es fracasar*.", "Abandonar un anime… no es fracasar."),
    ("Llevas *tres semanas* atascado en el *episodio cuatro*.", "Llevas tres semanas… atascado en el episodio cuatro."),
    ("No te gusta… pero te da cosa dejarlo. Y no ves *nada más*.", "No te gusta… pero te da cosa dejarlo. Y no ves nada más."),
    ("En *Manga Tracker* lo marcas como *abandonado*… y a por el siguiente.", "En Manga Tracker lo marcas como abandonado… y a por el siguiente."),
    ("¿Cuál dejaste sin pena? Dilo tú.", "¿Qué anime abandonaste sin pena? Dilo tú.")], [
    ([0], punch(A("bosque", [K(0.0, "run", "shock")], run_until=99, xmove=lambda T: 140 + 70 * T, cx=W / 2, sc=0.84,
            props=[dict(k="draw", fn=lambda im, T, u: roca(im, T, u + 0.7, y=1640), front=True, t=0.0),
                   dict(k="big", txt="NO ES", y=540, size=160, t=-0.12), dict(k="big", txt="FRACASAR", y=710, size=160, t=0.05)])), 0),
    ([1], A("bosque", [K(0.0, "sit_phone", "tired"), K(q(0, 0.6), "sit_dizzy", "dizzy")], cx=330, sc=0.88,
            props=[dict(k="calendar", seq=["SEMANA 1", "SEMANA 2", "SEMANA 3"], x=790, y=700, s=0.85, t=0.05, t_end=(0, 0, 0.7)),
                   dict(k="stamp", txt="EP. 4", col=RED, t=q(0, 0.6), y=1000, x=790, size=120)]), 0),
    ([2], A("bosque_lluvia", [K(0.0, "scratch", "confused"), K(q(0, 0.6), "sit_wait", "tired")], cx=W / 2, sc=0.88,
            props=[dict(k="pill", txt="TE DA COSA", y=600, t=0.05, rot=-3), dict(k="stamp", txt="NADA MÁS", col=RED, t=q(0, 0.7), y=800, size=100)], fx=[dict(k="zzz", t=q(0, 0.6))]), 0),
    ([3], A_app2(*PERFIL, "bosque", mode="still", callout=(0.80, 0.515, "ABANDONADO", q(0, 0.45))), 0),
    ([4], A_preg2("¿CUÁL DEJASTE SIN PENA? DILO TÚ", "bosque", sub="SIN CULPA", logo=True), 1.4)])

# 6) FESTIVAL — Ryo, voz st5, CONTENIDO
V["06_openings"] = ("ryo", "st5", "lofi11", "contenido", [
    ("Hay openings que *nunca* te saltas.", "Hay ópenings… que nunca te saltas."),
    ("Botón de *saltar intro*… y tú, *ni lo tocas*.", "Botón de saltar íntro… y tú, ni lo tocas."),
    ("Te lo sabes de memoria… y aun así lo pones *otra vez*.", "Te lo sabes de memoria… y aun así, lo pones otra vez."),
    ("Y otros… te los saltas desde el *primer capítulo*.", "Y otros… te los saltas desde el primer capítulo."),
    ("Dime uno que nunca te saltas.", "Dime… un ópening que nunca te saltas.")], [
    ([0], punch(A("festival", [K(0.0, "arms_up", "happy", O), K(0.6, "point_up_r", "proud", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: ecualizador(im, T, u + 0.3, x=W / 2 + 140, y=1380), t=0.0),
                   dict(k="big", txt="NUNCA", y=540, size=170, t=-0.12), dict(k="big", txt="TE LO SALTAS", y=710, size=130, t=0.05)], fx=[dict(k="notes", t=0.0)])), 0),
    ([1], A("festival", [K(0.0, "shrug", "smug", O), K(q(0, 0.6), "finger_up", "smug", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: boton_saltar(im, T, u, x=790, y=900), front=True, t=0.05),
                   dict(k="stamp", txt="NI LO TOCAS", col=RED, t=q(0, 0.6), y=620, x=640, size=100)]), 0),
    ([2], A("festival_noche", [K(0.0, "arms_up", "happy", O), K(q(0, 0.5), "clap", "wink")], cx=W / 2, sc=0.88,
            props=[dict(k="counter", a=1, b=37, pre="x", y=620, size=180, dur=1.4, t=0.05), dict(k="pill", txt="DE MEMORIA", y=820, bg=WHITE, t=q(0, 0.3), rot=3)], fx=[dict(k="notes", t=0.0)]), 0),
    ([3], A("festival", [K(0.0, "point_r", "tired", PR), K(q(0, 0.6), "shrug", "tired", O)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: boton_saltar(im, T, u, x=790, y=900, pulsar=True), front=True, t=q(0, 0.2)),
                   dict(k="pill", txt="EPISODIO 1", y=620, x=700, t=0.05, rot=-3)]), 0),
    ([4], A_preg2("DIME UNO QUE NUNCA TE SALTAS", "festival", sub="TE LEO"), 1.4)])

# 7) SALÓN RETRO — Emi, voz st4, CONTENIDO
V["07_primer_anime_edad"] = ("emi", "st4", "lofi12", "contenido", [
    ("Dime tu primer anime… y *adivino tu edad*.", "Dime tu primer anime… y adivino tu edad."),
    ("¿*Dragon Ball* en la tele por la tarde? Rondas los *cuarenta*.", "¿Dragon Bol en la tele, por la tarde? Seguramente rondas los cuarenta."),
    ("¿*Naruto*? Pasas de los *veinticinco*.", "¿Narúto?… Pasas de los veinticinco."),
    ("¿*Kimetsu no Yaiba*? Eres de la *nueva generación*.", "¿Kimétsu no Yáiba? Eres de la nueva generación."),
    ("¿Cuál fue tu primer anime? Dilo tú.", "¿Cuál fue tu primer anime? Dilo tú.")], [
    ([0], punch(A("retro", [K(0.0, "point_r", "smug", PR), K(0.7, "finger_up", "wink", PR)], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: tele_edad(im, T, u, x=760, y=1000), front=True, t=0.0),
                   dict(k="big", txt="ADIVINO", y=520, size=170, t=-0.12), dict(k="big", txt="TU EDAD", y=690, size=150, t=0.05)])), 0),
    ([1], A("retro", [K(0.0, "sit_happy", "happy"), K(q(0, 0.6), "point_r", "smug", PR)], cx=300, sc=0.86,
            props=[dict(k="pill", txt="DRAGON BALL", y=560, x=700, t=0.05, rot=-3), dict(k="counter", a=10, b=40, y=760, size=170, dur=1.0, t=q(0, 0.55), pre="CASI ")]), 0),
    ([2], A("retro_noche", [K(0.0, "sit_phone", "happy"), K(q(0, 0.5), "point_r", "wink", PR)], cx=300, sc=0.86,
            props=[dict(k="pill", txt="NARUTO", y=560, x=700, t=0.05, rot=3), dict(k="big", txt="+25", y=760, size=200, t=q(0, 0.5))]), 0),
    ([3], A("retro", [K(0.0, "arms_up", "happy", O), K(q(0, 0.6), "present", "proud", OR_)], cx=300, sc=0.86,
            props=[dict(k="pill", txt="KIMETSU NO YAIBA", y=560, x=660, t=0.05, rot=-3), dict(k="stamp", txt="NUEVA GENERACIÓN", col=GREEN, t=q(0, 0.6), y=780, x=640, size=82)], fx=[dict(k="sparkle", t=q(0, 0.6))]), 0),
    ([4], A_preg2("¿CUÁL FUE TU PRIMER ANIME? DILO TÚ", "retro", sub="TE LEO"), 1.4)])

# 8) FARO — Tomo, voz st5, APP
V["08_vacio_post_anime"] = ("tomo", "st5", "lofi13", "app", [
    ("Ese *vacío* al terminar un anime.", "Ese vacío… al terminar un anime."),
    ("Último episodio, créditos… y te quedas *mirando la pantalla*.", "Último episodio, créditos… y te quedas mirando la pantalla."),
    ("Empiezas otro… y *no es lo mismo*.", "Empiezas otro… y no es lo mismo."),
    ("En *Manga Tracker* tienes *recomendaciones para ti*… para llenar ese hueco.", "En Manga Tracker tienes recomendaciones para ti… para llenar ese hueco."),
    ("¿Qué anime te dejó vacío? Dilo tú.", "¿Qué anime te dejó vacío? Dilo tú.")], [
    ([0], punch(A("faro", [K(0.0, "shock", "shock", O), K(0.6, "sit_wait", "cry")], cx=280, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: fin_cae(im, T, u + 0.3, x=790, y=1180), front=True, t=0.0),
                   dict(k="big", txt="ESE VACÍO", y=560, size=160, t=-0.12)])), 0),
    ([1], A("faro_noche", [K(0.0, "sit_phone", "neutral"), K(q(0, 0.6), "sit_wait", "cry")], cx=W / 2, sc=0.88,
            props=[dict(k="draw", fn=lambda im, T, u: creditos(im, T, u), t=0.05), dict(k="pill", txt="ÚLTIMO EPISODIO", y=560, t=0.05, rot=-3)]), 0),
    ([2], A("faro", [K(0.0, "sit_phone", "happy"), K(q(0, 0.55), "shrug", "tired", O)], cx=300, sc=0.86,
            props=[dict(k="pill", txt="OTRO ANIME", y=600, x=720, bg=WHITE, t=0.05, rot=3), dict(k="stamp", txt="NO ES LO MISMO", col=RED, t=q(0, 0.6), y=820, x=680, size=90)]), 0),
    ([3], A_app2(*INICIO, "faro", callout=(0.28, 0.795, "PARA TI", q(0, 0.4))), 0),
    ([4], A_preg2("¿QUÉ ANIME TE DEJÓ VACÍO? DILO TÚ", "faro", sub="TE LEO", logo=True), 1.4)])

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
