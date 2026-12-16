# Escenarios del lote 2026-12-14c: 8 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar7() (registra también los de escenarios3, 4, 5 y 6). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Autocine (el anime que has visto mil veces) ----------------
def _autocine(night=False):
    im = _sky(*(((250, 140, 110), (120, 90, 170)) if not night else ((10, 12, 40), (50, 30, 80))), 1350); d = ImageDraw.Draw(im); rnd = random.Random(91)
    if night: _stars(d, rnd, 110, 600)
    for x in range(0, BW2, 140):   # colinas lejanas
        d.ellipse((x - 160, 1180, x + 220, 1450), fill=(80, 60, 110) if not night else (24, 20, 44))
    d.rectangle((200, 260, 1000, 760), fill=(40, 36, 50)); d.rectangle((230, 290, 970, 730), fill=(235, 235, 245) if not night else (200, 210, 240))   # pantalla
    for x in (330, 870): d.rectangle((x - 14, 760, x + 14, 1300), fill=(40, 36, 50))
    d.rectangle((0, 1300, BW2, BH2), fill=(70, 66, 76) if not night else (30, 28, 36))   # asfalto
    for y in range(1380, BH2, 170):
        for x in range(60, BW2, 300): d.rectangle((x, y, x + 120, y + 12), fill=(220, 210, 120) if not night else (110, 100, 60))
    for j, x in enumerate((-40, 300, 640, 980)):   # coches de espaldas mirando a la pantalla
        c = [(220, 80, 80), (80, 140, 220), (240, 200, 80), (120, 200, 140)][j]
        if night: c = _shade(c, 0.45)
        d.rounded_rectangle((x, 1380, x + 260, 1520), radius=30, fill=c); d.rounded_rectangle((x + 40, 1310, x + 220, 1400), radius=26, fill=_shade(c, 0.85))
        d.rounded_rectangle((x + 60, 1325, x + 200, 1390), radius=16, fill=(40, 50, 70)); d.rectangle((x + 20, 1450, x + 70, 1470), fill=(250, 90, 80)); d.rectangle((x + 190, 1450, x + 240, 1470), fill=(250, 90, 80))
    return im


def _autocine_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    a = int((40 if not night else 70) + 15 * math.sin(T * 0.8))   # haz del proyector, pulso lento
    d.polygon([(600 - ox, 1250 - oy), (620 - ox, 1250 - oy), (970 - ox, 290 - oy), (230 - ox, 290 - oy)], fill=(255, 250, 220, a))
    for k in range(5):   # formas de colores que se mueven despacio en la pantalla (abstractas)
        x = 600 + 260 * math.sin(T * 0.5 + k * 1.3) - ox; y = 510 + 140 * math.cos(T * 0.4 + k) - oy; r = 70 + 20 * k % 50
        c = [(255, 120, 150), (120, 200, 255), (255, 210, 90), (150, 240, 170), (200, 150, 255)][k]
        d.ellipse((x - r, y - r, x + r, y + r), fill=c + (120,))
    for k in range(10):   # luciérnagas / polvo en la luz
        x = 300 + (k * 89 + T * 18) % 600 - ox; y = 400 + (k * 151 + T * 25) % 800 - oy
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 250, 200, 150))


# ---------------- 2. Estudio de grabación (endings) ----------------
def _estudio(red=False):
    base = (40, 44, 70) if not red else (60, 24, 34)
    im = _grad(base, _shade(base, 0.6)); d = ImageDraw.Draw(im)
    for y in range(40, 1250, 70):   # paneles de espuma
        for x in range(0 if (y // 70) % 2 else 35, BW2, 70):
            d.polygon([(x, y), (x + 35, y + 60), (x - 35, y + 60)], fill=_shade(base, 1.25))
    d.rectangle((540, 260, 1140, 820), fill=(20, 20, 26)); d.rectangle((560, 280, 1120, 800), fill=(70, 110, 140) if not red else (120, 60, 80))   # cristal de la cabina
    d.rectangle((560, 640, 1120, 800), fill=(50, 50, 60))   # mesa de mezclas
    for x in range(590, 1100, 40):
        d.rectangle((x, 680, x + 10, 780), fill=(30, 30, 36)); d.rectangle((x - 6, 700 + (x * 7) % 60, x + 16, 716 + (x * 7) % 60), fill=(220, 220, 230))
    d.rounded_rectangle((120, 150, 420, 240), radius=18, fill=(80, 20, 20) if not red else (40, 10, 10))   # cartel EN EL AIRE (se enciende en la animación)
    d.rectangle((0, 1250, BW2, BH2), fill=(130, 90, 60) if not red else (90, 50, 40))
    for x in range(0, BW2, 120): d.line((x, 1250, x, BH2), fill=(110, 74, 48) if not red else (74, 40, 32), width=5)
    d.rectangle((140, 900, 330, 1260), fill=(30, 30, 36)); d.ellipse((165, 950, 305, 1090), fill=(60, 60, 70)); d.ellipse((195, 1110, 275, 1190), fill=(60, 60, 70))   # altavoz
    return im


def _estudio_amb(im, T, ox, oy, red=False):
    d = ImageDraw.Draw(im)
    a = int(170 + 60 * math.sin(T * 1.2))
    d.rounded_rectangle((128 - ox, 158 - oy, 412 - ox, 232 - oy), radius=14, fill=(250, 70, 60, a))
    _glow(im, 270 - ox, 195 - oy, 120, (255, 80, 60), int(a * 0.35), 30)
    from engine_satira import text_img, LG
    t = text_img("EN EL AIRE", LG, 46, fill=(255, 240, 230)); im.alpha_composite(t, (int(270 - ox - t.width / 2), int(195 - oy - t.height / 2)))
    for j in range(12):   # vúmetros en la cabina
        h = 40 + 60 * abs(math.sin(T * 2.2 + j * 0.7))
        x = 590 + j * 42 - ox; d.rectangle((x, 620 - h - oy, x + 26, 620 - oy), fill=(120, 240, 140, 220) if j < 9 else (250, 120, 90, 220))
    for k in range(3):   # el cono del altavoz late
        r = 70 + 6 * math.sin(T * 5 + k)
        d.ellipse((235 - r - ox, 1020 - r - oy, 235 + r - ox, 1020 + r - oy), outline=(120, 120, 140, 160), width=4)


# ---------------- 3. Parada de autobús bajo la lluvia (escena que te hace llorar) ----------------
def _parada(night=False):
    im = _sky(*(((120, 130, 150), (170, 175, 190)) if not night else ((16, 20, 36), (40, 44, 66))), 1250); d = ImageDraw.Draw(im); rnd = random.Random(33)
    x = -20
    while x < BW2:   # edificios grises
        w = rnd.randint(140, 240); h = rnd.randint(400, 900); c = (110, 115, 130) if not night else (30, 34, 50)
        d.rectangle((x, 1250 - h, x + w, 1250), fill=c)
        for wy in range(1270 - h, 1230, 70):
            for wx in range(x + 20, x + w - 30, 50):
                if rnd.random() < (0.3 if not night else 0.45): d.rectangle((wx, wy, wx + 26, wy + 36), fill=(170, 180, 200) if not night else (250, 210, 120))
        x += w + 10
    d.rectangle((0, 1250, BW2, 1330), fill=(150, 150, 160) if not night else (50, 52, 64))   # acera
    d.rectangle((0, 1330, BW2, BH2), fill=(80, 84, 96) if not night else (26, 28, 38))   # calzada mojada
    for x, w in ((150, 260), (700, 340)): d.ellipse((x, 1620, x + w, 1690), fill=(120, 130, 150) if not night else (60, 60, 90))   # charcos
    d.rectangle((600, 650, 1160, 690), fill=(60, 120, 170) if not night else (30, 60, 90))   # techo de la marquesina
    for x in (620, 1130): d.rectangle((x, 690, x + 16, 1260), fill=(90, 96, 110))
    d.rectangle((640, 700, 1120, 1240), fill=(200, 220, 240, 255) if not night else (60, 80, 110))   # cristal
    d.rectangle((680, 1120, 1080, 1150), fill=(120, 80, 50)); d.rectangle((700, 1150, 716, 1250), fill=(90, 96, 110)); d.rectangle((1044, 1150, 1060, 1250), fill=(90, 96, 110))   # banco
    d.rectangle((60, 600, 76, 1260), fill=(70, 74, 86)); d.rounded_rectangle((20, 560, 160, 610), radius=20, fill=(70, 74, 86))   # farola
    return im


def _parada_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    if night: _glow(im, 90 - ox, 640 - oy, 160, (255, 200, 120), 90, 40)
    rnd = random.Random(4)
    for k in range(90):   # lluvia
        x = rnd.uniform(0, BW2); sp = rnd.uniform(900, 1300); y = (rnd.uniform(0, BH2) + T * sp) % BH2
        d.line((x - ox, y - oy, x - 12 - ox, y + 46 - oy), fill=(220, 230, 250, 120 if not night else 90), width=3)
    for k in range(6):   # ondas en los charcos
        cx = [230, 300, 800, 900, 260, 860][k]; v = (T * 0.9 + k / 6) % 1; R = 20 + 70 * v
        d.ellipse((cx - R - ox, 1655 - R * 0.25 - oy, cx + R - ox, 1655 + R * 0.25 - oy), outline=(230, 240, 255, int(200 * (1 - v))), width=3)


# ---------------- 4. Museo (el anime de antes) ----------------
def _museo(night=False):
    k = 1.0 if not night else 0.35
    im = _grad(_shade((235, 225, 210), k), _shade((200, 190, 176), k)); d = ImageDraw.Draw(im)
    for x in (60, 1040):   # columnas
        d.rectangle((x, 120, x + 110, 1300), fill=_shade((245, 240, 230), k)); d.rectangle((x - 20, 100, x + 130, 150), fill=_shade((220, 214, 200), k))
        for j in range(4): d.line((x + 18 + j * 25, 160, x + 18 + j * 25, 1280), fill=_shade((215, 208, 195), k), width=4)
    for i, (x, c) in enumerate(((280, (90, 140, 200)), (640, (220, 120, 90)))):   # cuadros abstractos con marco dorado
        d.rectangle((x - 20, 240, x + 300, 640), fill=_shade((200, 160, 70), k)); d.rectangle((x, 260, x + 280, 620), fill=_shade(c, k))
        d.ellipse((x + 60, 330, x + 200, 470), fill=_shade((250, 230, 150), k)); d.polygon([(x, 620), (x + 140, 470), (x + 280, 620)], fill=_shade(_shade(c, 0.7), k))
    d.rectangle((0, 1300, BW2, BH2), fill=_shade((180, 60, 60), k))   # alfombra
    for y in range(1300, BH2, 90):
        for x in range(0 if (y // 90) % 2 else 90, BW2, 180): d.rectangle((x, y, x + 90, y + 90), fill=_shade((160, 50, 50), k))
    for x in (760, 1060):   # cordón de museo
        d.rectangle((x - 8, 1140, x + 8, 1320), fill=_shade((200, 160, 70), k))
    d.arc((760, 1060, 1060, 1220), 20, 160, fill=_shade((170, 30, 40), k), width=12)
    return im


def _museo_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    if not night:
        for x in (420, 780):
            a = int(40 + 12 * math.sin(T * 0.7 + x))
            d.polygon([(x - 30 - ox, -oy), (x + 30 - ox, -oy), (x + 200 - ox, 700 - oy), (x - 200 - ox, 700 - oy)], fill=(255, 250, 220, a))
        for k in range(12):
            x = 200 + (k * 83 + T * 12) % 800 - ox; y = 100 + (k * 137 + T * 20) % 1100 - oy; d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 250, 220, 130))
    else:   # linterna del vigilante que barre despacio
        cx = 600 + 380 * math.sin(T * 0.6); _glow(im, cx - ox, 450 - oy, 230, (255, 245, 200), 110, 50)


# ---------------- 5. Consulta del médico (el anime que recetas siempre) ----------------
def _consulta(night=False):
    k = 1.0 if not night else 0.45
    im = _grad(_shade((200, 230, 240), k), _shade((170, 210, 225), k)); d = ImageDraw.Draw(im)
    d.rectangle((0, 1000, BW2, 1020), fill=_shade((120, 170, 190), k))
    d.rectangle((0, 1300, BW2, BH2), fill=_shade((230, 230, 225), k))
    for x in range(0, BW2, 150):
        for y in range(1300, BH2, 150): d.rectangle((x, y, x + 148, y + 148), outline=_shade((200, 200, 196), k), width=3)
    d.rectangle((90, 200, 470, 760), fill=_shade((140, 190, 230), k) if not night else (20, 30, 60))   # ventana
    d.rectangle((90, 200, 470, 760), outline=_shade((250, 250, 250), k), width=16); d.line((280, 200, 280, 760), fill=_shade((250, 250, 250), k), width=12)
    d.rectangle((700, 180, 960, 560), fill=_shade((252, 252, 250), k))   # optotipo de letras
    for i, (row, s) in enumerate((("E", 110), ("F P", 70), ("T O Z", 50), ("L P E D", 38), ("P E C F D", 28))):
        from engine_satira import text_img, LG
        t = text_img(row, LG, s, fill=_shade((30, 30, 40), k)); im.alpha_composite(t, (int(830 - t.width / 2), int(200 + sum((110, 70, 50, 38, 28)[:i]) * 1.15 + i * 6)))
    d.rounded_rectangle((640, 1100, 1160, 1220), radius=20, fill=_shade((90, 140, 170), k)); d.rectangle((640, 1090, 1160, 1110), fill=_shade((250, 250, 250), k))   # camilla
    for x in (680, 1110): d.rectangle((x, 1220, x + 16, 1330), fill=_shade((150, 150, 160), k))
    d.rectangle((1000, 780, 1150, 990), fill=_shade((250, 250, 250), k)); d.rectangle((1060, 820, 1090, 950), fill=(220, 60, 60)); d.rectangle((1010, 870, 1140, 900), fill=(220, 60, 60))   # botiquín
    return im


def _consulta_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    cx, cy, R = 560 - ox, 330 - oy, 70   # reloj de pared
    d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(255, 255, 255, 255), outline=(60, 60, 70, 255), width=8)
    a = int(T) * 2 * math.pi / 60; d.line((cx, cy, cx + 55 * math.sin(a), cy - 55 * math.cos(a)), fill=(220, 50, 50, 255), width=4)
    d.line((cx, cy, cx + 35 * math.sin(T * 0.05), cy - 35 * math.cos(T * 0.05)), fill=(40, 40, 50, 255), width=8)
    sw = 10 * math.sin(T * 0.9)   # planta
    d.rectangle((520 - ox, 1180 - oy, 600 - ox, 1290 - oy), fill=(200, 110, 70, 255))
    for j in range(5):
        ang = -1.2 + j * 0.6; d.line((560 - ox, 1180 - oy, 560 + 120 * math.sin(ang) + sw - ox, 1180 - 150 * math.cos(ang) * 0.9 - oy), fill=(70, 160, 90, 255), width=22)
    if night: _glow(im, 280 - ox, 480 - oy, 120, (200, 220, 255), 40, 40)
    else:
        for j in range(4):   # luz de la ventana en el suelo
            x = 140 + j * 90 + 20 * math.sin(T * 0.3) - ox; d.polygon([(x, 1360 - oy), (x + 60, 1360 - oy), (x + 160, 1700 - oy), (x + 100, 1700 - oy)], fill=(255, 255, 230, 40))


# ---------------- 6. Circuito de carreras (ver a x2) ----------------
def _circuito(night=False):
    im = _sky(*(((110, 180, 250), (200, 230, 255)) if not night else ((8, 10, 30), (30, 34, 70))), 1000); d = ImageDraw.Draw(im); rnd = random.Random(55)
    d.rectangle((0, 560, BW2, 1000), fill=(90, 96, 110) if not night else (40, 42, 56))   # grada
    for y in range(600, 1000, 50):
        d.rectangle((0, y, BW2, y + 8), fill=(70, 74, 86) if not night else (28, 30, 40))
        for x in range(10, BW2, 34):
            c = rnd.choice([(230, 80, 80), (80, 140, 230), (250, 210, 80), (240, 240, 240), (120, 200, 140)])
            d.ellipse((x, y + 12, x + 22, y + 34), fill=c if not night else _shade(c, 0.5))
    d.rectangle((0, 1000, BW2, 1100), fill=(90, 170, 90) if not night else (30, 70, 40))
    for x in range(0, BW2, 80): d.rectangle((x, 1100, x + 40, 1140), fill=(230, 40, 40)); d.rectangle((x + 40, 1100, x + 80, 1140), fill=(250, 250, 250))   # piano
    d.rectangle((0, 1140, BW2, 1560), fill=(70, 72, 80) if not night else (34, 36, 44))   # asfalto
    for x in range(40, BW2, 220): d.rectangle((x, 1340, x + 120, 1356), fill=(250, 250, 250))
    for x in range(0, BW2, 80): d.rectangle((x, 1560, x + 40, 1600), fill=(230, 40, 40)); d.rectangle((x + 40, 1560, x + 80, 1600), fill=(250, 250, 250))
    d.rectangle((0, 1600, BW2, BH2), fill=(100, 180, 100) if not night else (30, 70, 40))
    if night:
        for x in (150, 1050):
            d.rectangle((x - 10, 120, x + 10, 560), fill=(60, 60, 70)); d.rectangle((x - 80, 100, x + 80, 160), fill=(250, 250, 230))
    return im


def _circuito_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    if night:
        for x in (150, 1050): _glow(im, x - ox, 130 - oy, 200, (255, 255, 220), 80, 50)
    for k in range(2):   # coches que pasan
        c = [(230, 50, 50), (40, 120, 230)][k]; v = ((T * 0.55 + k * 0.5) % 1); x = -400 + v * (BW2 + 800) - ox; y = 1230 + k * 150 - oy
        d.rounded_rectangle((x, y, x + 300, y + 70), radius=30, fill=c + (255,)); d.polygon([(x + 90, y), (x + 140, y - 40), (x + 220, y - 40), (x + 240, y)], fill=c + (255,))
        d.ellipse((x + 30, y + 40, x + 100, y + 110), fill=(20, 20, 24, 255)); d.ellipse((x + 200, y + 40, x + 270, y + 110), fill=(20, 20, 24, 255))
        for j in range(4): d.line((x - 30 - j * 50, y + 20 + j * 12, x - 120 - j * 50, y + 20 + j * 12), fill=(255, 255, 255, 120 - j * 25), width=6)
    for j in range(3):   # banderas que ondean en la grada
        x = 200 + j * 380 - ox; y = 470 - oy; d.line((x, y, x, y + 100), fill=(240, 240, 240, 255), width=6)
        pts = [(x, y + i * 0) for i in range(1)]
        for s in range(8):
            xx = x + s * 14; yy = y + 6 * math.sin(T * 4 + s * 0.8 + j)
            col = (20, 20, 20, 255) if (s // 2 + 0) % 2 == 0 else (250, 250, 250, 255)
            d.rectangle((xx, yy, xx + 14, yy + 25), fill=col); d.rectangle((xx, yy + 25, xx + 14, yy + 50), fill=(250, 250, 250, 255) if col[0] < 100 else (20, 20, 20, 255))


# ---------------- 7. Salón de convenciones (tu personaje favorito) ----------------
def _convencion(closing=False):
    k = 1.0 if not closing else 0.4
    im = _grad(_shade((60, 50, 110), k), _shade((30, 24, 60), k)); d = ImageDraw.Draw(im)
    for x in range(0, BW2, 200): d.line((x, 0, x + 100, 300), fill=_shade((90, 80, 140), k), width=8); d.line((x + 200, 0, x + 100, 300), fill=_shade((90, 80, 140), k), width=8)   # cerchas del techo
    cols = [(240, 90, 120), (90, 190, 250), (250, 200, 70), (120, 220, 150), (200, 130, 250)]
    for j, x in enumerate(range(40, BW2, 240)):   # stands
        c = _shade(cols[j % 5], k); d.rectangle((x, 900, x + 200, 1250), fill=_shade(c, 0.7)); d.rectangle((x - 10, 860, x + 210, 920), fill=c)
        d.rectangle((x + 10, 1150, x + 190, 1250), fill=_shade((240, 240, 240), k))
        for q in range(3): d.rectangle((x + 25 + q * 55, 1100, x + 65 + q * 55, 1150), fill=_shade(cols[(j + q + 1) % 5], k))   # cajitas en la mesa
    d.rectangle((0, 1250, BW2, BH2), fill=_shade((120, 110, 140), k))
    for y in range(1250, BH2, 100): d.line((0, y, BW2, y), fill=_shade((105, 96, 126), k), width=4)
    return im


def _convencion_amb(im, T, ox, oy, closing=False):
    d = ImageDraw.Draw(im); cols = [(240, 90, 120), (90, 190, 250), (250, 200, 70), (120, 220, 150), (200, 130, 250)]
    for j in range(5):   # pancartas colgadas que se mecen
        x = 120 + j * 230 + 12 * math.sin(T * 0.8 + j) - ox; c = cols[j]
        d.line((x + 40, -oy, x + 40, 360 - oy), fill=(200, 200, 210, 200), width=3)
        d.polygon([(x, 360 - oy), (x + 80, 360 - oy), (x + 80, 600 - oy), (x + 40, 560 - oy), (x, 600 - oy)], fill=(c if not closing else _shade(c, 0.5)) + (255,))
    if not closing:
        for k in range(8):   # siluetas de gente que pasa al fondo
            v = (T * 0.07 + k / 8) % 1; x = -100 + v * (BW2 + 200) - ox if k % 2 else BW2 + 100 - v * (BW2 + 200) - ox; y = 1180 - oy; bob = 6 * abs(math.sin(T * 5 + k))
            c = (40, 30, 70, 200); d.ellipse((x - 26, y - 230 - bob, x + 26, y - 178 - bob), fill=c); d.rounded_rectangle((x - 40, y - 180 - bob, x + 40, y - bob), radius=24, fill=c)
        for k in range(4):   # globos
            x = 200 + k * 260 + 20 * math.sin(T + k) - ox; y = 700 - ((T * 30 + k * 150) % 500) - oy
            d.ellipse((x - 36, y - 46, x + 36, y + 46), fill=cols[k] + (230,)); d.line((x, y + 46, x + 6, y + 140), fill=(230, 230, 230, 200), width=2)
    else: _glow(im, 600 - ox, 300 - oy, 260, (200, 180, 255), 50, 60)


# ---------------- 8. Dojo (la frase que nunca olvidas) ----------------
def _dojo(night=False):
    k = 1.0 if not night else 0.42
    im = _grad(_shade((230, 205, 160), k), _shade((200, 170, 120), k)); d = ImageDraw.Draw(im)
    for x in range(0, BW2, 300):   # paneles shoji
        d.rectangle((x + 10, 120, x + 290, 1180), fill=_shade((250, 244, 225), k))
        for xx in range(x + 10, x + 291, 70): d.line((xx, 120, xx, 1180), fill=_shade((120, 80, 50), k), width=8)
        for yy in range(120, 1181, 120): d.line((x + 10, yy, x + 290, yy), fill=_shade((120, 80, 50), k), width=8)
    d.rectangle((0, 80, BW2, 130), fill=_shade((110, 70, 40), k)); d.rectangle((0, 1180, BW2, 1240), fill=_shade((110, 70, 40), k))
    d.rectangle((420, 260, 780, 1000), fill=_shade((246, 238, 215), k)); d.rectangle((400, 240, 800, 270), fill=_shade((90, 60, 40), k)); d.rectangle((400, 990, 800, 1020), fill=_shade((90, 60, 40), k))   # pergamino
    d.arc((470, 420, 730, 680), 20, 340, fill=_shade((30, 26, 30), k), width=26)   # círculo de tinta (ensō), sin letras
    d.rectangle((0, 1240, BW2, BH2), fill=_shade((200, 190, 120), k))   # tatami
    for x in range(0, BW2, 300): d.rectangle((x, 1240, x + 300, BH2), outline=_shade((90, 110, 60), k), width=10)
    for y in range(1240, BH2, 18): d.line((0, y, BW2, y), fill=_shade((185, 175, 108), k), width=2)
    return im


def _dojo_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    for j in range(3):   # sombras de bambú que se mecen tras el papel
        x = 120 + j * 420 + 18 * math.sin(T * 0.7 + j) - ox
        d.line((x, 140 - oy, x + 10 * math.sin(T * 0.7 + j), 1170 - oy), fill=(80, 110, 70, 60), width=18)
        for q in range(4):
            yy = 260 + q * 220 - oy; d.polygon([(x, yy), (x + 120, yy - 30 + 10 * math.sin(T + q)), (x + 20, yy + 20)], fill=(80, 110, 70, 60))
    if night:
        for x in (150, 1050):   # farolillos
            a = int(120 + 30 * math.sin(T * 1.1 + x)); _glow(im, x - ox, 1100 - oy, 110, (255, 180, 90), a, 35)
            d.rounded_rectangle((x - 40 - ox, 1040 - oy, x + 40 - ox, 1160 - oy), radius=16, fill=(255, 200, 120, 240))
    rnd = random.Random(8)
    for k in range(7):   # hojas que caen despacio
        x = rnd.uniform(0, BW2) + 60 * math.sin(T * 0.8 + k) - ox; y = (rnd.uniform(0, BH2) + T * 70) % (BH2) - oy
        a = T * 2 + k; d.ellipse((x - 18, y - 8, x + 18, y + 8), fill=(220, 120, 60, 200) if not night else (150, 90, 50, 160))


NUEVOS7 = {
    "autocine": (lambda: _autocine(False), lambda im, T, ox, oy: _autocine_amb(im, T, ox, oy, False)),
    "autocine_noche": (lambda: _autocine(True), lambda im, T, ox, oy: _autocine_amb(im, T, ox, oy, True)),
    "estudio": (lambda: _estudio(False), lambda im, T, ox, oy: _estudio_amb(im, T, ox, oy, False)),
    "estudio_rojo": (lambda: _estudio(True), lambda im, T, ox, oy: _estudio_amb(im, T, ox, oy, True)),
    "parada": (lambda: _parada(False), lambda im, T, ox, oy: _parada_amb(im, T, ox, oy, False)),
    "parada_noche": (lambda: _parada(True), lambda im, T, ox, oy: _parada_amb(im, T, ox, oy, True)),
    "museo": (lambda: _museo(False), lambda im, T, ox, oy: _museo_amb(im, T, ox, oy, False)),
    "museo_noche": (lambda: _museo(True), lambda im, T, ox, oy: _museo_amb(im, T, ox, oy, True)),
    "consulta": (lambda: _consulta(False), lambda im, T, ox, oy: _consulta_amb(im, T, ox, oy, False)),
    "consulta_noche": (lambda: _consulta(True), lambda im, T, ox, oy: _consulta_amb(im, T, ox, oy, True)),
    "circuito": (lambda: _circuito(False), lambda im, T, ox, oy: _circuito_amb(im, T, ox, oy, False)),
    "circuito_noche": (lambda: _circuito(True), lambda im, T, ox, oy: _circuito_amb(im, T, ox, oy, True)),
    "convencion": (lambda: _convencion(False), lambda im, T, ox, oy: _convencion_amb(im, T, ox, oy, False)),
    "convencion_cierre": (lambda: _convencion(True), lambda im, T, ox, oy: _convencion_amb(im, T, ox, oy, True)),
    "dojo": (lambda: _dojo(False), lambda im, T, ox, oy: _dojo_amb(im, T, ox, oy, False)),
    "dojo_noche": (lambda: _dojo(True), lambda im, T, ox, oy: _dojo_amb(im, T, ox, oy, True)),
}


def instalar7():
    import escenarios6 as EC6
    EC6.instalar6(); EC.SCEN.update(NUEVOS7); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios7.py salida.jpg
    import sys
    instalar7(); names = list(NUEVOS7); cols = 4; tw, th = 216, 384
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
