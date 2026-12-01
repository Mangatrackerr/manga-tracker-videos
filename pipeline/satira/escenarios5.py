# Escenarios del lote 2026-12-01a: 8 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar5() (registra también los de escenarios3 y 4). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Imprenta de revistas (capítulo vs tomo) ----------------
def _imprenta(night=False):
    wall = (120, 130, 150) if not night else (40, 44, 64)
    im = _grad(wall, _shade(wall, 1.25)); d = ImageDraw.Draw(im)
    for x in range(80, BW2, 360):   # ventanales industriales
        d.rectangle((x, 140, x + 260, 700), fill=(200, 225, 240) if not night else (24, 30, 60))
        for k in range(1, 4): d.line((x + k * 65, 140, x + k * 65, 700), fill=_shade(wall, 0.7), width=8)
        for k in range(1, 4): d.line((x, 140 + k * 140, x + 260, 140 + k * 140), fill=_shade(wall, 0.7), width=8)
        if night: d.ellipse((x + 180, 200, x + 230, 250), fill=(240, 240, 220))
    d.rectangle((0, 1350, BW2, BH2), fill=(90, 90, 100) if not night else (34, 34, 44))   # suelo de hormigón
    for y in range(1350, BH2, 120): d.line((0, y, BW2, y), fill=(76, 76, 86) if not night else (28, 28, 36), width=4)
    # máquina de imprimir: cuerpo + rodillos (los rodillos giran en _amb)
    d.rounded_rectangle((60, 860, 1140, 1380), radius=30, fill=(70, 110, 150) if not night else (40, 60, 90))
    d.rectangle((60, 1300, 1140, 1380), fill=(50, 80, 110) if not night else (28, 42, 64))
    for x in (120, 1080): d.rectangle((x - 30, 1380, x + 30, 1460), fill=(40, 40, 46))
    # pilas de revistas (lomos de colores) a los lados
    rnd = random.Random(71)
    for bx in (40, 1000):
        for j in range(14):
            c = [(230, 80, 80), (250, 190, 60), (90, 160, 230), (120, 200, 120), (240, 240, 240)][rnd.randint(0, 4)]
            d.rectangle((bx, 1340 - j * 28 - 280 * 0, bx + 160, 1340 - j * 28 + 22), fill=_shade(c, 0.9 if not night else 0.55))
    return im


def _imprenta_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    for k, cx in enumerate((300, 600, 900)):   # rodillos girando
        cx -= ox; cy = 1010 - oy; R = 80
        d.ellipse((cx - R, cy - R, cx + R, cy + R), fill=(200, 205, 215) if not night else (120, 125, 140))
        a = T * 2.2 * (1 if k % 2 else -1)
        for j in range(4):
            aa = a + j * math.pi / 2; d.line((cx, cy, cx + R * 0.9 * math.cos(aa), cy + R * 0.9 * math.sin(aa)), fill=(110, 115, 130), width=10)
    # hoja de papel que avanza por la cinta
    x = (T * 260) % (BW2 + 400) - 200 - ox; y = 1150 - oy
    d.polygon([(x, y), (x + 220, y - 12), (x + 220, y + 70), (x, y + 82)], fill=(250, 250, 244))
    for j in range(4): d.line((x + 20, y + 14 + j * 16, x + 190, y + 6 + j * 16), fill=(170, 170, 180), width=4)
    if night:
        a = int(26 + 10 * math.sin(T * 0.7)); d.polygon([(600 - ox, -oy), (500 - ox, -oy), (200 - ox, 1700 - oy), (1000 - ox, 1700 - oy)], fill=(255, 240, 190, a))


# ---------------- 2. Videoclub (OVA / ONA) ----------------
def _videoclub(night=False):
    wall = (230, 90, 110) if not night else (60, 30, 70)
    im = _grad(wall, _shade(wall, 0.8)); d = ImageDraw.Draw(im); rnd = random.Random(72)
    for row in range(5):   # estanterías llenas de cintas genéricas
        y = 260 + row * 230
        d.rectangle((0, y + 170, BW2, y + 196), fill=(110, 70, 50) if not night else (50, 32, 30))
        x = 20
        while x < BW2 - 30:
            w = rnd.randint(46, 62); c = [(40, 40, 50), (240, 240, 240), (60, 120, 220), (250, 200, 60), (230, 60, 60), (90, 200, 140)][rnd.randint(0, 5)]
            c = _shade(c, 1.0 if not night else 0.55)
            d.rectangle((x, y + 20, x + w, y + 170), fill=c); d.rectangle((x + 6, y + 60, x + w - 6, y + 90), fill=_shade(c, 0.7) if sum(c) > 300 else _shade((250, 250, 250), 0.8 if not night else 0.5))
            x += w + 6
    d.rectangle((0, 1420, BW2, BH2), fill=(60, 60, 80) if not night else (26, 22, 36))
    for x in range(0, BW2, 120):
        for y in range(1420, BH2, 120):
            if (x // 120 + y // 120) % 2: d.rectangle((x, y, x + 120, y + 120), fill=(80, 80, 104) if not night else (36, 30, 48))
    d.rounded_rectangle((300, 60, 900, 190), radius=40, fill=(255, 230, 90) if not night else (120, 60, 140))   # cartel sin texto con cinta dibujada
    d.rounded_rectangle((520, 90, 680, 160), radius=12, fill=(40, 40, 50)); d.ellipse((545, 105, 585, 145), fill=(240, 240, 240)); d.ellipse((615, 105, 655, 145), fill=(240, 240, 240))
    return im


def _videoclub_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    a = int(40 + 25 * math.sin(T * 1.1))
    if night: _glow(im, 600 - ox, 125 - oy, 360, (255, 90, 200), a + 30, 60)   # neón que respira despacio
    for k in range(8):   # motas de polvo
        x = 100 + (k * 151 + T * 25) % 1000 - ox; y = 300 + (k * 211 + T * 18) % 1100 - oy
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 230, 110))


# ---------------- 3. Guarida del villano ----------------
def _guarida(light=False):
    im = _grad(*(((30, 14, 40), (70, 20, 40)) if not light else ((110, 40, 60), (230, 120, 80)))); d = ImageDraw.Draw(im)
    st = (60, 50, 70) if not light else (120, 80, 90)
    for y in range(0, 1400, 100):   # muro de piedra
        off = 0 if (y // 100) % 2 else 80
        for x in range(-off, BW2, 160): d.rectangle((x + 4, y + 4, x + 156, y + 96), fill=_shade(st, 0.9 + 0.1 * ((x + y) % 3) / 2))
    d.ellipse((380, 140, 820, 580), fill=(150, 40, 60) if not light else (250, 200, 140))   # ventanal redondo
    d.ellipse((410, 170, 790, 550), fill=(200, 60, 70) if not light else (255, 230, 170))
    for k in range(6): a = k * math.pi / 3; d.line((600, 360, 600 + 190 * math.cos(a), 360 + 190 * math.sin(a)), fill=_shade(st, 0.6), width=14)
    d.rectangle((0, 1400, BW2, BH2), fill=(40, 30, 46) if not light else (90, 60, 70))
    d.polygon([(380, 1400), (820, 1400), (980, BH2), (220, BH2)], fill=(150, 30, 40) if not light else (180, 50, 60))   # alfombra roja
    d.rectangle((470, 820, 730, 1400), fill=(90, 20, 40)); d.polygon([(470, 820), (600, 640), (730, 820)], fill=(90, 20, 40))   # trono
    d.rectangle((500, 1100, 700, 1200), fill=(130, 30, 50)); d.rectangle((440, 1050, 500, 1400), fill=(200, 160, 60)); d.rectangle((700, 1050, 760, 1400), fill=(200, 160, 60))
    for x in (110, 1090):   # antorchas
        d.rectangle((x - 18, 900, x + 18, 1100), fill=(90, 60, 40)); d.polygon([(x - 40, 900), (x + 40, 900), (x + 24, 860), (x - 24, 860)], fill=(70, 50, 40))
    return im


def _guarida_amb(im, T, ox, oy, light=False):
    d = ImageDraw.Draw(im)
    for k, x in enumerate((110, 1090)):   # llamas que bailan despacio
        x -= ox; y = 860 - oy; h = 90 + 14 * math.sin(T * 5 + k * 2)
        _glow(im, x, y - 40, 120, (255, 150, 60), 70, 35)
        d.polygon([(x - 34, y), (x - 10 + 6 * math.sin(T * 6), y - h), (x + 34, y)], fill=(255, 150, 50)); d.polygon([(x - 16, y), (x + 3 * math.sin(T * 7), y - h * 0.6), (x + 16, y)], fill=(255, 230, 120))
    if not light:
        for k in range(10):   # humo morado bajo
            x = (k * 140 + T * 40) % (BW2 + 300) - 150 - ox; y = 1700 + 40 * math.sin(T + k) - oy
            d.ellipse((x - 120, y - 40, x + 120, y + 40), fill=(140, 80, 170, 40))


# ---------------- 4. Salón navideño ----------------
def _salon_nav(night=False):
    wall = (200, 70, 70) if not night else (80, 30, 40)
    im = _grad(wall, _shade(wall, 0.85)); d = ImageDraw.Draw(im)
    for x in range(0, BW2, 80): d.rectangle((x, 0, x + 36, 1400), fill=_shade(wall, 0.93))   # papel de rayas
    d.rectangle((640, 260, 1060, 860), fill=(150, 190, 230) if not night else (20, 26, 60))   # ventana
    d.line((850, 260, 850, 860), fill=(240, 240, 240), width=16); d.line((640, 560, 1060, 560), fill=(240, 240, 240), width=16); d.rectangle((640, 260, 1060, 860), outline=(240, 240, 240), width=22)
    d.rectangle((0, 1400, BW2, BH2), fill=(150, 100, 60) if not night else (70, 46, 32))
    for y in range(1400, BH2, 80): d.line((0, y, BW2, y), fill=(130, 84, 50) if not night else (56, 36, 24), width=4)
    # chimenea a la izquierda
    d.rectangle((40, 900, 480, 1400), fill=(170, 160, 150)); d.rectangle((20, 870, 500, 920), fill=(130, 120, 110)); d.rectangle((130, 1060, 390, 1400), fill=(30, 20, 20))
    # árbol a la derecha (sin estrella de marca, solo formas)
    for k in range(4):
        y = 950 + k * 140; w = 140 + k * 70; d.polygon([(960, y - 170), (960 - w, y + 60), (960 + w, y + 60)], fill=(40, 130, 70) if not night else (26, 90, 50))
    d.rectangle((930, 1430, 990, 1500), fill=(110, 70, 40))
    for k, (x, c) in enumerate(((820, (230, 60, 60)), (1080, (60, 120, 220)), (900, (250, 200, 60)))):   # regalos
        d.rectangle((x - 60, 1480, x + 60, 1580), fill=c); d.rectangle((x - 10, 1480, x + 10, 1580), fill=(250, 250, 250))
    return im


def _salon_nav_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im); rnd = random.Random(8)
    for k in range(30):   # nieve tras la ventana
        x = 650 + (rnd.uniform(0, 400) + 15 * math.sin(T + k)) - ox; y = 270 + (rnd.uniform(0, 580) + T * 60 * (1 + k % 3) / 2) % 580 - oy
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255, 230))
    _glow(im, 260 - ox, 1250 - oy, 170 + 12 * math.sin(T * 2), (255, 140, 50), 110, 40)   # fuego
    for j in range(3):
        x = 220 + j * 40 - ox; h = 110 + 20 * math.sin(T * 4 + j); d.polygon([(x - 34, 1400 - oy), (x + 4 * math.sin(T * 5 + j), 1400 - h - oy), (x + 34, 1400 - oy)], fill=(255, 170 + j * 25, 60))
    for k in range(10):   # luces del árbol: pulso lento, alternado
        a = 0.5 + 0.5 * math.sin(T * 1.2 + k * 1.7); x = 860 + (k * 53) % 200 - ox; y = 880 + k * 52 - oy
        d.ellipse((x - 12, y - 12, x + 12, y + 12), fill=[(255, 220, 90), (255, 110, 110), (130, 200, 255)][k % 3] + (int(120 + 130 * a),))


# ---------------- 5. Bosque de otoño (abandonar) ----------------
def _bosque(rain=False):
    im = _sky(*(((250, 200, 140), (255, 235, 200)) if not rain else ((100, 110, 130), (160, 170, 180))), 1300)
    d = ImageDraw.Draw(im); rnd = random.Random(75)
    d.rectangle((0, 1300, BW2, BH2), fill=(170, 120, 60) if not rain else (90, 80, 70))
    d.polygon([(480, 1300), (720, 1300), (1100, BH2), (100, BH2)], fill=(210, 180, 130) if not rain else (130, 120, 110))   # camino
    for k in range(12):   # troncos y copas otoñales
        x = rnd.randint(-40, BW2 + 40)
        if 420 < x < 780: x += 400 if x > 600 else -400
        y = 1300 + rnd.randint(-40, 100); h = rnd.randint(600, 900)
        d.rectangle((x - 22, y - h, x + 22, y), fill=(90, 60, 40) if not rain else (60, 46, 40))
        c = [(230, 120, 40), (210, 70, 40), (240, 180, 50), (180, 90, 40)][k % 4]
        c = c if not rain else _shade(c, 0.6)
        for j in range(3): d.ellipse((x - 150 + j * 50, y - h - 120 + (j % 2) * 60, x + 30 + j * 50, y - h + 120 + (j % 2) * 60), fill=c)
    d.rectangle((260, 1240, 300, 1500), fill=(110, 80, 50))   # poste con flecha (sin texto)
    d.polygon([(280, 1250), (520, 1250), (570, 1290), (520, 1330), (280, 1330)], fill=(200, 160, 100))
    return im


def _bosque_amb(im, T, ox, oy, rain=False):
    d = ImageDraw.Draw(im); rnd = random.Random(9)
    for k in range(18):   # hojas cayendo en espiral
        x = rnd.uniform(0, BW2) + 80 * math.sin(T * 1.2 + k) - ox; y = (rnd.uniform(0, BH2) + T * (90 + k * 6)) % (BH2 + 100) - 50 - oy
        f = abs(math.sin(T * 3 + k)); c = [(230, 120, 40), (210, 70, 40), (240, 180, 50)][k % 3]
        d.ellipse((x - 18, y - 8 * f - 2, x + 18, y + 8 * f + 2), fill=c + (230,))
    if rain:
        for k in range(70):
            x = (k * 37 + T * 80) % BW2 - ox; y = (k * 97 + T * 1300) % BH2 - oy; d.line((x, y, x - 10, y + 40), fill=(200, 210, 230, 140), width=3)


# ---------------- 6. Escenario de festival (openings) ----------------
def _festival(night=False):
    im = _sky(*(((60, 90, 200), (250, 150, 120)) if not night else ((10, 10, 40), (60, 30, 90))), 1350)
    d = ImageDraw.Draw(im); rnd = random.Random(76)
    if night: _stars(d, rnd, 70, 600)
    d.rectangle((60, 380, 1140, 440), fill=(40, 40, 50))   # estructura del escenario
    for x in (90, 1110): d.rectangle((x - 24, 380, x + 24, 1350), fill=(50, 50, 60))
    for x in range(140, 1100, 120): d.rectangle((x - 30, 440, x + 30, 490), fill=(30, 30, 36))   # focos
    for x in (40, 1160):   # altavoces
        d.rectangle((x - 90, 900, x + 90, 1350), fill=(30, 30, 36))
        for y in (1000, 1200): d.ellipse((x - 60, y - 60, x + 60, y + 60), fill=(60, 60, 70)); d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(20, 20, 24))
    d.rectangle((0, 1350, BW2, BH2), fill=(50, 40, 60) if not night else (24, 20, 32))
    return im


def _festival_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    cols = [(255, 90, 160), (90, 200, 255), (255, 220, 90), (140, 255, 160)]
    for k in range(4):   # haces de luz que barren despacio (sin parpadeo)
        x0 = 260 + k * 230 - ox; a = math.sin(T * 0.8 + k * 1.3) * 0.5
        x1 = x0 + 900 * math.sin(a); d.polygon([(x0 - 20, 470 - oy), (x0 + 20, 470 - oy), (x1 + 220, 1900 - oy), (x1 - 220, 1900 - oy)], fill=cols[k] + (34 if not night else 46,))
    rnd = random.Random(3)
    for k in range(26):   # siluetas del público que botan
        x = k * 50 - 20 - ox; h = 1860 + 22 * math.sin(T * 4 + rnd.uniform(0, 6)) - oy
        d.ellipse((x - 28, h - 70, x + 28, h - 14), fill=(14, 12, 20)); d.rectangle((x - 34, h - 20, x + 34, h + 120), fill=(14, 12, 20))
        if k % 5 == 2: d.line((x + 20, h - 20, x + 40, h - 140 - 20 * math.sin(T * 4 + k)), fill=(14, 12, 20), width=14)


# ---------------- 7. Salón retro con tele de tubo (primer anime) ----------------
def _retro(night=False):
    wall = (220, 190, 130) if not night else (70, 60, 80)
    im = _grad(wall, _shade(wall, 0.9)); d = ImageDraw.Draw(im)
    for x in range(0, BW2, 120):   # papel pintado de rombos
        for y in range(0, 1400, 120): d.polygon([(x + 60, y + 10), (x + 110, y + 60), (x + 60, y + 110), (x + 10, y + 60)], fill=_shade(wall, 0.93))
    d.rectangle((0, 1400, BW2, BH2), fill=(140, 100, 70) if not night else (56, 42, 40))
    d.rectangle((0, 1400, BW2, 1430), fill=(100, 70, 50))
    d.ellipse((150, 1560, 1050, 1900), fill=(190, 80, 60) if not night else (90, 40, 40))   # alfombra redonda
    d.ellipse((260, 1610, 940, 1850), outline=(240, 200, 120) if not night else (130, 90, 70), width=14)
    d.rectangle((640, 1100, 1120, 1420), fill=(120, 80, 50))   # mueble de la tele
    d.rounded_rectangle((680, 760, 1080, 1110), radius=40, fill=(90, 80, 70)); d.rounded_rectangle((710, 790, 990, 1080), radius=50, fill=(30, 40, 40))   # tele de tubo
    for y in (840, 920): d.ellipse((1010, y, 1050, y + 40), fill=(200, 190, 170))
    d.line((800, 760, 740, 620), fill=(60, 60, 60), width=6); d.line((900, 760, 960, 620), fill=(60, 60, 60), width=6)   # antena
    d.rectangle((60, 300, 360, 560), fill=(240, 240, 230)); d.rectangle((80, 320, 340, 540), fill=(120, 170, 120) if not night else (40, 60, 50))   # cuadro
    return im


def _retro_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    x0, y0 = 710 - ox, 790 - oy   # la tele: líneas que suben despacio y brillo suave
    _glow(im, 850 - ox, 935 - oy, 220, (140, 200, 255), 60 + int(20 * math.sin(T * 1.3)), 50)
    for k in range(5):
        y = y0 + 20 + ((k * 60 + T * 40) % 260); d.line((x0 + 20, y, x0 + 260, y), fill=(150, 210, 230, 90), width=6)
    if night:
        for k in range(6):
            x = 200 + (k * 173 + T * 15) % 800 - ox; y = 400 + (k * 141 + T * 12) % 900 - oy; d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(200, 220, 255, 100))


# ---------------- 8. Faro en la costa (vacío post-anime) ----------------
def _faro(night=False):
    im = _sky(*(((250, 140, 100), (255, 210, 160)) if not night else ((10, 16, 46), (40, 50, 100))), 1250)
    d = ImageDraw.Draw(im); rnd = random.Random(78)
    if night: _stars(d, rnd, 80, 900); d.ellipse((150, 160, 290, 300), fill=(250, 245, 220))
    else: d.ellipse((320, 900, 620, 1200), fill=(255, 230, 170))
    d.rectangle((0, 1150, BW2, 1450), fill=(60, 90, 150) if not night else (20, 30, 70))   # mar
    d.polygon([(700, 1450), (BW2, 1100), (BW2, BH2), (0, BH2), (0, 1450)], fill=(120, 110, 100) if not night else (50, 46, 50))   # acantilado
    d.rectangle((0, 1500, BW2, BH2), fill=(110, 150, 90) if not night else (40, 60, 44))   # hierba
    x = 930; d.polygon([(x - 90, 1180), (x + 90, 1180), (x + 60, 560), (x - 60, 560)], fill=(245, 245, 240))
    for k in range(3): yy = 680 + k * 170; d.polygon([(x - 66 - k * 8, yy), (x + 66 + k * 8, yy), (x + 70 + k * 8, yy + 70), (x - 70 - k * 8, yy + 70)], fill=(220, 60, 60))
    d.rectangle((x - 70, 470, x + 70, 560), fill=(250, 230, 150) if night else (230, 230, 200)); d.polygon([(x - 90, 470), (x, 380), (x + 90, 470)], fill=(60, 60, 70))
    d.rectangle((60, 1560, 420, 1590), fill=(120, 80, 50)); d.rectangle((80, 1590, 110, 1680), fill=(100, 66, 40)); d.rectangle((370, 1590, 400, 1680), fill=(100, 66, 40))   # banco
    return im


def _faro_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    a = T * 0.7; x, y = 930 - ox, 515 - oy   # haz del faro girando despacio
    dx = math.cos(a) * 900
    d.polygon([(x, y - 20), (x, y + 20), (x + dx, y + 160), (x + dx, y - 160)], fill=(255, 250, 200, 60 if night else 30))
    for k in range(6):   # olas
        yy = 1200 + k * 45 - oy; off = 40 * math.sin(T * 1.2 + k)
        for j in range(-1, 8): xx = j * 180 + off - ox; d.arc((xx, yy - 10, xx + 120, yy + 20), 200, 340, fill=(220, 235, 255, 150), width=5)
    for k in range(3):   # gaviotas
        gx = (k * 400 + T * 60) % (BW2 + 200) - 100 - ox; gy = 300 + k * 120 + 20 * math.sin(T * 2 + k) - oy; f = 18 * math.sin(T * 6 + k)
        d.line((gx - 30, gy - f, gx, gy, gx + 30, gy - f), fill=(40, 40, 50) if not night else (220, 220, 230), width=5)


NUEVOS5 = {
    "imprenta": (lambda: _imprenta(False), lambda im, T, ox, oy: _imprenta_amb(im, T, ox, oy, False)),
    "imprenta_noche": (lambda: _imprenta(True), lambda im, T, ox, oy: _imprenta_amb(im, T, ox, oy, True)),
    "videoclub": (lambda: _videoclub(False), lambda im, T, ox, oy: _videoclub_amb(im, T, ox, oy, False)),
    "videoclub_noche": (lambda: _videoclub(True), lambda im, T, ox, oy: _videoclub_amb(im, T, ox, oy, True)),
    "guarida": (lambda: _guarida(False), lambda im, T, ox, oy: _guarida_amb(im, T, ox, oy, False)),
    "guarida_luz": (lambda: _guarida(True), lambda im, T, ox, oy: _guarida_amb(im, T, ox, oy, True)),
    "salon_nav": (lambda: _salon_nav(False), lambda im, T, ox, oy: _salon_nav_amb(im, T, ox, oy, False)),
    "salon_nav_noche": (lambda: _salon_nav(True), lambda im, T, ox, oy: _salon_nav_amb(im, T, ox, oy, True)),
    "bosque": (lambda: _bosque(False), lambda im, T, ox, oy: _bosque_amb(im, T, ox, oy, False)),
    "bosque_lluvia": (lambda: _bosque(True), lambda im, T, ox, oy: _bosque_amb(im, T, ox, oy, True)),
    "festival": (lambda: _festival(False), lambda im, T, ox, oy: _festival_amb(im, T, ox, oy, False)),
    "festival_noche": (lambda: _festival(True), lambda im, T, ox, oy: _festival_amb(im, T, ox, oy, True)),
    "retro": (lambda: _retro(False), lambda im, T, ox, oy: _retro_amb(im, T, ox, oy, False)),
    "retro_noche": (lambda: _retro(True), lambda im, T, ox, oy: _retro_amb(im, T, ox, oy, True)),
    "faro": (lambda: _faro(False), lambda im, T, ox, oy: _faro_amb(im, T, ox, oy, False)),
    "faro_noche": (lambda: _faro(True), lambda im, T, ox, oy: _faro_amb(im, T, ox, oy, True)),
}


def instalar5():
    import escenarios3 as EC3, escenarios4 as EC4
    EC.SCEN.update(EC3.NUEVOS3); EC.SCEN.update(EC4.NUEVOS4); EC.SCEN.update(NUEVOS5); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios5.py salida.jpg
    import sys
    instalar5(); names = list(NUEVOS5); cols = 4; tw, th = 216, 384
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
