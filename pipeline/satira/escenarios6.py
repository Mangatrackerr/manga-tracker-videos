# Escenarios del lote 2026-12-10b: 8 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar6() (registra también los de escenarios3, 4 y 5). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Mirador de la ciudad (repaso del año) ----------------
def _mirador(night=False):
    im = _sky(*(((250, 170, 120), (140, 120, 200)) if not night else ((14, 18, 50), (60, 40, 100))), 1300); d = ImageDraw.Draw(im); rnd = random.Random(81)
    if night: _stars(d, rnd, 90, 700)
    else: d.ellipse((780, 380, 980, 580), fill=(255, 220, 150))
    for layer, (col, y0, hmin, hmax) in enumerate((((150, 110, 170), 1000, 200, 520), ((90, 70, 120), 1150, 250, 650))):
        if night: col = _shade(col, 0.35)
        x = -20
        while x < BW2:
            w = rnd.randint(90, 170); h = rnd.randint(hmin, hmax); d.rectangle((x, y0 + 300 - h, x + w, 1400), fill=col)
            if layer == 1:
                for wy in range(y0 + 330 - h, 1380, 46):
                    for wx in range(x + 14, x + w - 20, 34):
                        if rnd.random() < (0.35 if night else 0.2): d.rectangle((wx, wy, wx + 16, wy + 24), fill=(255, 220, 130) if night else (230, 210, 240))
            x += w + rnd.randint(0, 12)
    d.rectangle((0, 1400, BW2, BH2), fill=(110, 100, 110) if not night else (40, 36, 50))   # azotea
    for y in range(1400, BH2, 110): d.line((0, y, BW2, y), fill=(96, 86, 96) if not night else (32, 28, 40), width=4)
    d.rectangle((0, 1320, BW2, 1336), fill=(200, 200, 210) if not night else (90, 90, 110))   # barandilla
    for x in range(20, BW2, 90): d.rectangle((x, 1320, x + 10, 1410), fill=(200, 200, 210) if not night else (90, 90, 110))
    return im


def _mirador_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    if not night:
        for k in range(4):   # nubes lentas
            x = (k * 380 + T * 22) % (BW2 + 500) - 250 - ox; y = 260 + k * 110 - oy
            for j in range(3): d.ellipse((x + j * 70 - 90, y - 40 - (j % 2) * 20, x + j * 70 + 90, y + 40), fill=(255, 240, 240, 150))
    else:
        for k in range(9):   # farolillos que suben despacio
            x = 120 + k * 120 + 25 * math.sin(T * 0.8 + k) - ox; y = 1300 - ((T * 45 + k * 170) % 1200) - oy
            _glow(im, x, y, 40, (255, 170, 80), 70, 18); d.rounded_rectangle((x - 16, y - 22, x + 16, y + 22), radius=8, fill=(255, 190, 100, 230))


# ---------------- 2. Teatro (el final) ----------------
def _teatro(empty=False):
    im = _grad(*(((70, 20, 30), (30, 10, 16)) if not empty else ((24, 16, 22), (10, 8, 12)))); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, BW2, 120), fill=(150, 30, 40) if not empty else (70, 20, 26))   # bambalina
    for x in range(0, BW2, 60): d.chord((x, 70, x + 60, 170), 0, 180, fill=(150, 30, 40) if not empty else (70, 20, 26))
    d.rectangle((0, 1250, BW2, BH2), fill=(150, 100, 60) if not empty else (70, 50, 34))   # escenario de madera (el personaje está encima)
    for x in range(0, BW2, 100): d.line((x, 1250, x - (x - 600) * 0.6, BH2), fill=(120, 80, 46) if not empty else (56, 40, 28), width=4)
    d.rectangle((0, 1930, BW2, BH2), fill=(40, 14, 20) if not empty else (18, 10, 14))
    for x in range(-20, BW2, 100):   # respaldos de la primera fila de butacas
        c = (170, 30, 44) if not empty else (80, 24, 30); d.rounded_rectangle((x, 1950, x + 80, 2080), radius=18, fill=c)
    return im


def _teatro_amb(im, T, ox, oy, empty=False):
    d = ImageDraw.Draw(im)
    a = int((70 if not empty else 40) + 12 * math.sin(T * 0.9))   # foco
    d.polygon([(560 - ox, -oy), (640 - ox, -oy), (900 - ox, 1350 - oy), (300 - ox, 1350 - oy)], fill=(255, 245, 210, a))
    for k in range(10):   # motas en la luz
        x = 420 + (k * 97 + T * 15) % 360 - ox; y = 200 + (k * 173 + T * 30) % 1100 - oy
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 230, 140))
    for side in (0, 1):   # telones que se mecen
        sw = 18 * math.sin(T * 0.8 + side)
        for j in range(5):
            x0 = (j * 46 if side == 0 else BW2 - 230 + j * 46) - ox; c = (180, 34, 48) if j % 2 else (140, 24, 36)
            if empty: c = _shade(c, 0.5)
            d.polygon([(x0, 100 - oy), (x0 + 46, 100 - oy), (x0 + 46 + sw * (1 - side * 2) * 0.5, 1280 - oy), (x0 + sw * (1 - side * 2), 1280 - oy)], fill=c + (255,))


# ---------------- 3. Parque (el amigo del "ya la veré") ----------------
def _parque(evening=False):
    im = _sky(*(((140, 200, 250), (210, 235, 255)) if not evening else ((250, 150, 90), (250, 210, 150))), 1150); d = ImageDraw.Draw(im)
    d.rectangle((0, 1050, BW2, BH2), fill=(110, 180, 90) if not evening else (120, 140, 70))
    d.polygon([(450, 1050), (750, 1050), (1100, BH2), (100, BH2)], fill=(220, 200, 160) if not evening else (200, 160, 120))   # camino
    for x, s in ((120, 1.0), (1060, 1.15), (330, 0.7)):   # árboles
        tc = (100, 70, 40); lc = (60, 140, 70) if not evening else (150, 110, 50)
        d.rectangle((x - 24 * s, 1050 - 300 * s, x + 24 * s, 1080), fill=tc)
        for j, (dx, dy, r) in enumerate(((0, -420, 170), (-110, -330, 130), (110, -330, 130))): d.ellipse((x + (dx - r) * s, 1050 + (dy - r) * s, x + (dx + r) * s, 1050 + (dy + r) * s), fill=_shade(lc, 1 - j * 0.06))
    d.rectangle((760, 1240, 1120, 1270), fill=(150, 90, 50)); d.rectangle((760, 1180, 1120, 1210), fill=(150, 90, 50))   # banco
    for x in (790, 1090): d.rectangle((x - 10, 1270, x + 10, 1360), fill=(60, 60, 66))
    d.rectangle((60, 700, 76, 1400), fill=(60, 60, 70)); d.ellipse((36, 660, 100, 724), fill=(250, 240, 200) if evening else (220, 220, 220))   # farola
    return im


def _parque_amb(im, T, ox, oy, evening=False):
    d = ImageDraw.Draw(im); rnd = random.Random(9)
    for k in range(10):   # hojas que caen
        x = rnd.uniform(0, BW2) + 40 * math.sin(T * 1.2 + k) - ox; y = (rnd.uniform(0, 1400) + T * 70) % 1500 + 300 - oy
        c = (90, 160, 70) if not evening else (220, 140, 60); a = T * 2 + k
        d.polygon([(x + 14 * math.cos(a), y + 14 * math.sin(a)), (x - 8 * math.sin(a), y + 8 * math.cos(a)), (x - 14 * math.cos(a), y - 14 * math.sin(a))], fill=c + (220,))
    for k in range(3):   # pájaros
        x = (k * 300 + T * 80) % (BW2 + 200) - 100 - ox; y = 300 + k * 90 + 10 * math.sin(T * 3 + k) - oy; f = 14 * math.sin(T * 8 + k)
        d.line((x - 26, y - f, x, y, x + 26, y - f), fill=(50, 50, 60, 230), width=5)
    if evening: _glow(im, 68 - ox, 692 - oy, 70 + 6 * math.sin(T * 1.5), (255, 220, 140), 80, 25)


# ---------------- 4. Librería de manga (one-shot) ----------------
def _libreria(night=False):
    wall = (240, 220, 190) if not night else (70, 56, 50)
    im = _grad(wall, _shade(wall, 0.9)); d = ImageDraw.Draw(im); rnd = random.Random(84)
    secc = [(230, 80, 80), (90, 150, 230), (250, 190, 60), (120, 190, 120)]
    for col in range(4):   # cuatro estanterías con un cartel de color (sin texto)
        x0 = 20 + col * 295; d.rectangle((x0, 260, x0 + 280, 1380), fill=(150, 100, 60) if not night else (70, 46, 30))
        d.rounded_rectangle((x0 + 50, 180, x0 + 230, 250), radius=16, fill=_shade(secc[col], 1 if not night else 0.6))
        for sh in range(6):
            y = 290 + sh * 180; d.rectangle((x0, y + 150, x0 + 280, y + 166), fill=(110, 70, 40) if not night else (50, 32, 20)); x = x0 + 12
            while x < x0 + 260:
                w = rnd.randint(18, 30); c = _shade(secc[col], rnd.uniform(0.6, 1.15)) if rnd.random() < 0.6 else (245, 245, 240)
                if night: c = _shade(c, 0.55)
                d.rectangle((x, y + 40 + rnd.randint(0, 20), x + w, y + 150), fill=c); x += w + 3
    d.rectangle((0, 1380, BW2, BH2), fill=(170, 130, 90) if not night else (60, 44, 34))
    for x in range(0, BW2, 140): d.line((x, 1380, x - 200, BH2), fill=(150, 112, 76) if not night else (50, 36, 28), width=4)
    return im


def _libreria_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    cx, cy = 600 - ox, 90 - oy   # ventilador de techo lento
    d.line((cx, -oy, cx, cy), fill=(80, 70, 60, 255), width=8)
    for j in range(4):
        a = T * 1.8 + j * math.pi / 2; d.line((cx, cy, cx + 200 * math.cos(a), cy + 30 * math.sin(a)), fill=(120, 90, 60, 255), width=20)
    d.ellipse((cx - 22, cy - 18, cx + 22, cy + 18), fill=(90, 80, 70, 255))
    if night: _glow(im, 600 - ox, 300 - oy, 380 + 12 * math.sin(T), (255, 210, 140), 50, 70)
    for k in range(8):
        x = 100 + (k * 151 + T * 20) % 1000 - ox; y = 300 + (k * 211 + T * 14) % 1000 - oy
        d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 250, 220, 120))


# ---------------- 5. Ciudad en ruinas (apocalipsis zombi) ----------------
def _ruinas(fog=False):
    im = _sky(*(((220, 120, 80), (110, 60, 70)) if not fog else ((150, 160, 150), (110, 120, 110))), 1300); d = ImageDraw.Draw(im); rnd = random.Random(85)
    x = -30
    while x < BW2:   # edificios rotos
        w = rnd.randint(140, 220); h = rnd.randint(400, 800); c = (70, 60, 70) if not fog else (90, 96, 92); top = 1300 - h
        pts = [(x, 1300), (x, top + rnd.randint(0, 80))]
        for k in range(1, 5): pts.append((x + w * k / 5, top + rnd.randint(0, 160)))
        pts += [(x + w, top + rnd.randint(40, 200)), (x + w, 1300)]; d.polygon(pts, fill=c)
        for wy in range(top + 200, 1260, 80):
            for wx in range(x + 20, x + w - 30, 50):
                if rnd.random() < 0.7: d.rectangle((wx, wy, wx + 22, wy + 36), fill=_shade(c, 0.6))
        x += w + rnd.randint(10, 40)
    d.rectangle((0, 1300, BW2, BH2), fill=(90, 86, 90) if not fog else (110, 114, 110))   # carretera agrietada
    for y in (1600,):
        for xx in range(0, BW2, 200): d.rectangle((xx + 40, y, xx + 140, y + 20), fill=(200, 190, 120))
    for k in range(6):
        x0 = rnd.uniform(0, BW2); y0 = rnd.uniform(1350, 1950); pts = [(x0, y0)]
        for j in range(5): pts.append((pts[-1][0] + rnd.uniform(-60, 60), pts[-1][1] + rnd.uniform(10, 40)))
        d.line(pts, fill=(50, 46, 50), width=6)
    d.rounded_rectangle((820, 1380, 1160, 1520), radius=30, fill=(140, 60, 50) if not fog else (130, 100, 96))   # coche abandonado
    d.rounded_rectangle((880, 1310, 1100, 1400), radius=24, fill=(120, 50, 40) if not fog else (116, 90, 86)); d.rectangle((900, 1325, 1080, 1385), fill=(60, 70, 80))
    for x in (890, 1090): d.ellipse((x - 40, 1490, x + 40, 1570), fill=(30, 30, 34))
    return im


def _ruinas_amb(im, T, ox, oy, fog=False):
    d = ImageDraw.Draw(im)
    for k in range(5):   # humo que sube despacio
        v = (T * 0.12 + k / 5) % 1; x = 260 + k * 190 + 60 * v - ox; y = 1200 - v * 900 - oy; r = 50 + 120 * v
        d.ellipse((x - r, y - r, x + r, y + r), fill=(60, 56, 60, int(120 * (1 - v))))
    for k in range(3):   # cuervos
        x = (k * 340 + T * 90) % (BW2 + 200) - 100 - ox; y = 350 + k * 80 + 12 * math.sin(T * 2 + k) - oy; f = 16 * math.sin(T * 7 + k)
        d.line((x - 30, y - f, x, y, x + 30, y - f), fill=(20, 20, 24, 255), width=6)
    if fog:
        for k in range(6):
            x = (k * 260 + T * 30) % (BW2 + 600) - 300 - ox; y = 1300 + (k % 3) * 200 - oy
            d.ellipse((x - 320, y - 80, x + 320, y + 80), fill=(220, 225, 220, 70))


# ---------------- 6. Plató de debate (manga o anime) ----------------
def _plato(blue=False):
    c1, c2 = ((60, 20, 80), (20, 10, 40)) if not blue else ((20, 50, 100), (10, 16, 40))
    im = _grad(c1, c2); d = ImageDraw.Draw(im)
    d.rounded_rectangle((200, 200, 1000, 760), radius=30, fill=(30, 20, 50) if not blue else (16, 30, 60))   # pantalla gigante
    d.rounded_rectangle((220, 220, 980, 740), radius=24, fill=(120, 60, 200) if not blue else (40, 120, 220))
    d.line((600, 240, 600, 720), fill=(255, 255, 255), width=10)
    d.rectangle((0, 1300, BW2, BH2), fill=(30, 26, 40) if not blue else (20, 26, 44))   # suelo brillante
    for k in range(8): d.line((600, 1300, -600 + k * 340, BH2), fill=(60, 50, 80) if not blue else (40, 56, 90), width=4)
    for x, c in ((180, (230, 70, 90)), (1020, (70, 160, 250))):   # atriles
        d.polygon([(x - 120, 1180), (x + 120, 1180), (x + 90, 1500), (x - 90, 1500)], fill=c); d.rectangle((x - 140, 1160, x + 140, 1190), fill=_shade(c, 0.7))
    for x in range(60, BW2, 160): d.ellipse((x - 24, 40, x + 24, 88), fill=(250, 240, 200))   # focos de techo
    return im


def _plato_amb(im, T, ox, oy, blue=False):
    d = ImageDraw.Draw(im)
    for k in range(2):   # haces de luz que barren despacio
        a = math.sin(T * 0.6 + k * 2.4) * 0.35; x0 = (300 if k == 0 else 900) - ox; L = 1500
        x1 = x0 + L * math.sin(a); col = (255, 120, 200, 45) if k == 0 else (120, 200, 255, 45)
        d.polygon([(x0 - 20, -oy), (x0 + 20, -oy), (x1 + 200, L - oy), (x1 - 200, L - oy)], fill=col)
    for j in range(5):   # ondas en la pantalla
        v = (T * 0.25 + j / 5) % 1; R = 40 + v * 300
        d.ellipse((600 - R - ox, 480 - R * 0.6 - oy, 600 + R - ox, 480 + R * 0.6 - oy), outline=(255, 255, 255, int(120 * (1 - v))), width=6)


# ---------------- 7. Mercadillo navideño (amigo invisible) ----------------
def _mercadillo(night=False):
    im = _sky(*(((150, 190, 230), (230, 240, 250)) if not night else ((10, 16, 46), (40, 40, 90))), 1200); d = ImageDraw.Draw(im); rnd = random.Random(87)
    if night: _stars(d, rnd, 70, 600)
    d.rectangle((0, 1250, BW2, BH2), fill=(220, 225, 235) if not night else (130, 136, 160))   # suelo nevado
    for i, x in enumerate((-60, 380, 820)):   # casetas de madera con toldo de rayas
        wood = (160, 100, 60) if not night else (90, 56, 36); d.rectangle((x, 800, x + 400, 1300), fill=wood)
        d.rectangle((x + 30, 980, x + 370, 1150), fill=(60, 40, 30) if not night else (30, 20, 16))
        st = [(220, 50, 60), (60, 140, 90), (230, 170, 50)][i]
        for k in range(8): d.polygon([(x + k * 50, 700), (x + k * 50 + 50, 700), (x + k * 50 + 50, 840), (x + k * 50, 840)], fill=st if k % 2 else (250, 250, 250))
        d.polygon([(x - 20, 700), (x + 200, 560), (x + 420, 700)], fill=_shade(wood, 0.8))
        for k in range(5): d.rectangle((x + 50 + k * 64, 1060, x + 90 + k * 64, 1150), fill=[(230, 70, 80), (90, 160, 250), (250, 200, 70), (130, 200, 120), (200, 120, 220)][(k + i) % 5])
    return im


def _mercadillo_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    for k in range(22):   # guirnalda de bombillas que respiran despacio
        x = k * 58 - ox; y = 520 + 40 * math.sin(k * 0.55) - oy; a = 0.6 + 0.4 * math.sin(T * 1.2 + k * 0.9)
        c = [(255, 200, 80), (255, 110, 110), (120, 220, 140)][k % 3]
        if night: _glow(im, x, y, 26, c, int(90 * a), 12)
        d.ellipse((x - 11, y - 11, x + 11, y + 11), fill=c + (int(150 + 100 * a),))
    rnd = random.Random(3)
    for k in range(40):   # nieve
        x = (rnd.uniform(0, BW2) + 20 * math.sin(T + k)) - ox; y = (rnd.uniform(0, BH2) + T * (40 + k % 4 * 15)) % BH2 - oy
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255, 220))


# ---------------- 8. Acuario (lo que todos aman) ----------------
def _acuario(deep=False):
    im = _grad(*(((40, 150, 200), (20, 70, 140)) if not deep else ((16, 50, 110), (6, 16, 50)))); d = ImageDraw.Draw(im); rnd = random.Random(88)
    d.rectangle((0, 0, BW2, 120), fill=(30, 30, 40)); d.rectangle((0, 1300, BW2, BH2), fill=(30, 30, 40) if not deep else (14, 14, 22))   # marco del tanque y suelo de sala
    d.rectangle((0, 1180, BW2, 1300), fill=(220, 200, 150) if not deep else (110, 100, 80))   # arena
    for k in range(9):   # rocas y algas
        x = rnd.uniform(0, BW2); d.ellipse((x - 90, 1120, x + 90, 1260), fill=(100, 90, 90) if not deep else (50, 46, 50))
    for x in range(40, BW2, 130):
        h = rnd.randint(250, 520); pts = [(x + 20 * math.sin(j * 0.9), 1200 - j * h / 8) for j in range(9)]
        d.line(pts, fill=(60, 160, 90) if not deep else (30, 90, 60), width=18, joint="curve")
    for x in range(-40, BW2, 120):   # siluetas de público (cabezas) delante del cristal
        d.ellipse((x, 1360, x + 110, 1480), fill=(20, 24, 34)); d.rounded_rectangle((x - 20, 1450, x + 130, 1700), radius=50, fill=(20, 24, 34))
    return im


def _pez(d, x, y, s, c, dirn):
    d.ellipse((x - 60 * s, y - 28 * s, x + 60 * s, y + 28 * s), fill=c)
    tx = x - 55 * s * dirn; d.polygon([(tx, y), (tx - 40 * s * dirn, y - 30 * s), (tx - 40 * s * dirn, y + 30 * s)], fill=c)
    d.ellipse((x + 30 * s * dirn - 6 * s, y - 10 * s, x + 30 * s * dirn + 6 * s, y + 2 * s), fill=(20, 20, 30, 255))


def _acuario_amb(im, T, ox, oy, deep=False):
    d = ImageDraw.Draw(im)
    for k in range(6):   # rayos de luz que ondulan
        x = 100 + k * 200 + 40 * math.sin(T * 0.7 + k) - ox
        d.polygon([(x - 30, 120 - oy), (x + 30, 120 - oy), (x + 120, 1200 - oy), (x - 20, 1200 - oy)], fill=(255, 255, 255, 22 if not deep else 12))
    cols = [(255, 160, 60), (250, 220, 80), (240, 90, 120), (120, 220, 250), (200, 140, 250)]
    for k in range(7):   # peces
        dirn = 1 if k % 2 else -1; sp = 70 + k * 12; x = ((T * sp + k * 300) % (BW2 + 400) - 200); x = x if dirn == 1 else BW2 - x
        y = 260 + k * 120 + 20 * math.sin(T * 1.3 + k); _pez(d, x - ox, y - oy, 0.8 + 0.1 * (k % 3), cols[k % 5] + (255,), dirn)
    for k in range(12):   # burbujas
        x = 150 + (k * 97) % 900 + 10 * math.sin(T * 2 + k) - ox; y = 1180 - ((T * 90 + k * 110) % 1060) - oy
        d.ellipse((x - 8, y - 8, x + 8, y + 8), outline=(230, 250, 255, 200), width=3)


NUEVOS6 = {
    "mirador": (lambda: _mirador(False), lambda im, T, ox, oy: _mirador_amb(im, T, ox, oy, False)),
    "mirador_noche": (lambda: _mirador(True), lambda im, T, ox, oy: _mirador_amb(im, T, ox, oy, True)),
    "teatro": (lambda: _teatro(False), lambda im, T, ox, oy: _teatro_amb(im, T, ox, oy, False)),
    "teatro_vacio": (lambda: _teatro(True), lambda im, T, ox, oy: _teatro_amb(im, T, ox, oy, True)),
    "parque": (lambda: _parque(False), lambda im, T, ox, oy: _parque_amb(im, T, ox, oy, False)),
    "parque_tarde": (lambda: _parque(True), lambda im, T, ox, oy: _parque_amb(im, T, ox, oy, True)),
    "libreria": (lambda: _libreria(False), lambda im, T, ox, oy: _libreria_amb(im, T, ox, oy, False)),
    "libreria_noche": (lambda: _libreria(True), lambda im, T, ox, oy: _libreria_amb(im, T, ox, oy, True)),
    "ruinas": (lambda: _ruinas(False), lambda im, T, ox, oy: _ruinas_amb(im, T, ox, oy, False)),
    "ruinas_niebla": (lambda: _ruinas(True), lambda im, T, ox, oy: _ruinas_amb(im, T, ox, oy, True)),
    "plato": (lambda: _plato(False), lambda im, T, ox, oy: _plato_amb(im, T, ox, oy, False)),
    "plato_azul": (lambda: _plato(True), lambda im, T, ox, oy: _plato_amb(im, T, ox, oy, True)),
    "mercadillo": (lambda: _mercadillo(False), lambda im, T, ox, oy: _mercadillo_amb(im, T, ox, oy, False)),
    "mercadillo_noche": (lambda: _mercadillo(True), lambda im, T, ox, oy: _mercadillo_amb(im, T, ox, oy, True)),
    "acuario": (lambda: _acuario(False), lambda im, T, ox, oy: _acuario_amb(im, T, ox, oy, False)),
    "acuario_azul": (lambda: _acuario(True), lambda im, T, ox, oy: _acuario_amb(im, T, ox, oy, True)),
}


def instalar6():
    import escenarios5 as EC5
    EC5.instalar5(); EC.SCEN.update(NUEVOS6); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios6.py salida.jpg
    import sys
    instalar6(); names = list(NUEVOS6); cols = 4; tw, th = 216, 384
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
