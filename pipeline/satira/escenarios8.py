# Escenarios del lote 2026-12-19d: 4 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar8() (registra también los de escenarios3–7). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos (los fuegos artificiales se abren despacio).
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Coliseo (la pelea que viste sin respirar) ----------------
def _coliseo(sunset=False):
    im = _sky(*(((110, 170, 240), (200, 225, 250)) if not sunset else ((90, 40, 90), (250, 140, 80))), 1100); d = ImageDraw.Draw(im); rnd = random.Random(19)
    stone = (200, 180, 150) if not sunset else (190, 130, 110)
    # gradas en curva al fondo (arcos)
    d.rectangle((0, 560, BW2, 1150), fill=_shade(stone, 0.9))
    for row in range(3):
        y0 = 600 + row * 180
        for x in range(-40, BW2, 130):
            d.rounded_rectangle((x + 20, y0, x + 100, y0 + 140), radius=40, fill=_shade(stone, 0.55))
        d.rectangle((0, y0 + 150, BW2, y0 + 175), fill=_shade(stone, 1.08))
    for _ in range(160):   # público (cabecitas de colores)
        x, y = rnd.uniform(0, BW2), rnd.uniform(580, 1120)
        d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=rnd.choice([(240, 90, 90), (90, 140, 240), (250, 210, 90), (120, 200, 130), (240, 240, 240)]))
    d.rectangle((0, 1150, BW2, 1230), fill=_shade(stone, 0.7))   # muro de la arena
    for x in range(0, BW2, 200): d.rectangle((x, 1150, x + 12, 1230), fill=_shade(stone, 0.5))
    sand = (230, 200, 140) if not sunset else (220, 160, 110)
    im.paste(_grad(sand, _shade(sand, 0.8), h=BH2 - 1230), (0, 1230))
    d = ImageDraw.Draw(im)
    for _ in range(90):
        x, y = rnd.uniform(0, BW2), rnd.uniform(1260, BH2); d.ellipse((x - 4, y - 2, x + 4, y + 2), fill=_shade(sand, 0.85))
    for x in (90, BW2 - 90):   # estandartes
        d.rectangle((x - 6, 300, x + 6, 600), fill=(90, 70, 50)); d.polygon([(x + 6, 310), (x + 120 * (1 if x < 600 else -1), 360), (x + 6, 420)], fill=(200, 40, 50))
    return im


def _coliseo_amb(im, T, ox, oy, sunset=False):
    d = ImageDraw.Draw(im); rnd = random.Random(7)
    for k in range(26):   # el público se levanta y se sienta (ola lenta)
        x = (k * 47) % BW2; y = 640 + (k * 83) % 460; up = 14 * max(0, math.sin(T * 1.6 - x / 160))
        d.ellipse((x - 10 - ox, y - 10 - up - oy, x + 10 - ox, y + 10 - up - oy), fill=rnd.choice([(255, 120, 120), (120, 170, 255), (255, 230, 120)]) + (230,))
    for k in range(8):   # polvo de la arena flotando
        x = (k * 157 + T * 40) % BW2 - ox; y = 1350 + 120 * math.sin(T * 0.7 + k) - oy
        d.ellipse((x - 26, y - 10, x + 26, y + 10), fill=(255, 240, 210, 60))
    if sunset: _glow(im, 600 - ox, 300 - oy, 260, (255, 180, 90), int(70 + 20 * math.sin(T * 0.6)), 60)


# ---------------- 2. Habitación de madrugada (solo un capítulo más) ----------------
def _habitacion(dawn=False):
    wall = (36, 34, 70) if not dawn else (120, 110, 150)
    im = _grad(wall, _shade(wall, 0.7)); d = ImageDraw.Draw(im); rnd = random.Random(44)
    # ventana con el cielo
    sky1, sky2 = ((10, 12, 40), (30, 30, 80)) if not dawn else ((250, 170, 140), (255, 220, 170))
    win = _grad(sky1, sky2, h=520, w=460); im.paste(win, (640, 220)); d = ImageDraw.Draw(im)
    if not dawn:
        for _ in range(40):
            x, y = rnd.uniform(650, 1090), rnd.uniform(230, 720); d.ellipse((x - 2, y - 2, x + 2, y + 2), fill=(255, 255, 255))
        d.ellipse((960, 280, 1060, 380), fill=(255, 245, 210)); d.ellipse((935, 270, 1030, 365), fill=sky1)   # luna creciente
    else:
        d.ellipse((780, 620, 960, 800), fill=(255, 230, 150))   # sol saliendo
        for x in range(640, 1100, 90): d.rectangle((x, 640 + (x * 13) % 80, x + 70, 740), fill=(120, 90, 120))
    d.rectangle((630, 210, 1110, 230), fill=(240, 240, 245)); d.rectangle((630, 730, 1110, 750), fill=(240, 240, 245))
    d.rectangle((630, 210, 650, 750), fill=(240, 240, 245)); d.rectangle((1090, 210, 1110, 750), fill=(240, 240, 245)); d.rectangle((860, 210, 880, 750), fill=(240, 240, 245))
    # estantería con tomos
    d.rectangle((60, 300, 480, 320), fill=(140, 100, 70)); d.rectangle((60, 520, 480, 540), fill=(140, 100, 70))
    for row, y in enumerate((320, 540)):
        x = 70
        while x < 460:
            w = rnd.randint(22, 34); h = rnd.randint(130, 175)
            d.rectangle((x, y - h, x + w, y), fill=rnd.choice([(220, 80, 80), (80, 130, 220), (240, 200, 80), (120, 190, 120), (200, 120, 200), (240, 240, 240)])); x += w + 3
    # reloj de pared (la hora se dibuja en la animación)
    d.ellipse((140, 640, 340, 840), fill=(250, 250, 245), outline=(60, 50, 60), width=10)
    # suelo de madera
    floor = (110, 74, 54) if not dawn else (150, 110, 84)
    d.rectangle((0, 1250, BW2, BH2), fill=floor)
    for y in range(1250, BH2, 90): d.line((0, y, BW2, y), fill=_shade(floor, 0.8), width=4)
    # cama al fondo a la derecha
    d.rounded_rectangle((700, 1000, 1200, 1270), radius=30, fill=(80, 100, 170) if not dawn else (120, 140, 200))
    d.rounded_rectangle((720, 960, 900, 1040), radius=30, fill=(245, 245, 250))
    return im


def _habitacion_amb(im, T, ox, oy, dawn=False):
    d = ImageDraw.Draw(im)
    cx, cy = 240 - ox, 740 - oy   # agujas: 3:00 (noche) o 7:00 (amanecer); el segundero gira despacio
    hh = math.radians(-90 + (90 if not dawn else 210)); mm = math.radians(-90 + T * 6)
    d.line((cx, cy, cx + 55 * math.cos(hh), cy + 55 * math.sin(hh)), fill=(40, 30, 40, 255), width=12)
    d.line((cx, cy, cx + 80 * math.cos(math.radians(-90)), cy + 80 * math.sin(math.radians(-90))), fill=(40, 30, 40, 255), width=8)
    d.line((cx, cy, cx + 85 * math.cos(mm), cy + 85 * math.sin(mm)), fill=(220, 60, 60, 255), width=4)
    if not dawn:   # resplandor azulado de una pantalla y motas de polvo
        a = int(50 + 20 * math.sin(T * 0.9)); _glow(im, 600 - ox, 1150 - oy, 330, (120, 170, 255), a, 70)
        for k in range(8):
            x = 640 + (k * 61 + T * 12) % 460 - ox; y = 260 + (k * 97 + T * 20) % 460 - oy
            d.ellipse((x - 3, y - 3, x + 3, y + 3), fill=(255, 255, 255, 120))
    else:   # rayos de sol entrando por la ventana
        a = int(45 + 15 * math.sin(T * 0.7))
        d.polygon([(650 - ox, 300 - oy), (1090 - ox, 300 - oy), (700 - ox, 1600 - oy), (160 - ox, 1600 - oy)], fill=(255, 230, 170, a))


# ---------------- 3. Panadería (la comida de anime que quieres probar) ----------------
def _panaderia(night=False):
    wall = (250, 230, 200) if not night else (110, 80, 70)
    im = _grad(wall, _shade(wall, 0.85)); d = ImageDraw.Draw(im); rnd = random.Random(62)
    for x in range(0, BW2, 60): d.rectangle((x, 0, x + 30, 260), fill=_shade(wall, 0.93))   # papel pintado a rayas
    d.rectangle((0, 260, BW2, 290), fill=(150, 100, 60))
    # estanterías con panes (formas abstractas)
    for y in (430, 640):
        d.rectangle((80, y, 1120, y + 22), fill=(150, 100, 60))
        x = 110
        while x < 1080:
            kind = rnd.randint(0, 2); c = rnd.choice([(220, 160, 80), (200, 130, 60), (240, 200, 120), (180, 110, 50)])
            if night: c = _shade(c, 0.7)
            if kind == 0: d.ellipse((x, y - 70, x + 110, y), fill=c); d.arc((x + 20, y - 60, x + 90, y - 20), 200, 340, fill=_shade(c, 0.7), width=5)
            elif kind == 1: d.rounded_rectangle((x, y - 60, x + 140, y), radius=28, fill=c); [d.line((x + 30 + j * 30, y - 55, x + 45 + j * 30, y - 10), fill=_shade(c, 0.7), width=5) for j in range(3)]
            else: d.ellipse((x, y - 80, x + 90, y), fill=c); d.ellipse((x + 15, y - 70, x + 75, y - 20), outline=_shade(c, 0.75), width=4)
            x += 150
    # escaparate / mostrador
    d.rectangle((0, 900, BW2, 1270), fill=(170, 110, 70) if not night else (90, 60, 40))
    d.rectangle((40, 820, BW2 - 40, 920), fill=(220, 240, 250, 255) if not night else (90, 110, 140))
    d.rectangle((40, 820, BW2 - 40, 830), fill=(250, 250, 255))
    for j in range(6):   # bandejas con dulces dentro del mostrador
        x = 80 + j * 180; d.rounded_rectangle((x, 960, x + 140, 1010), radius=10, fill=(240, 240, 240) if not night else (150, 150, 160))
        for i in range(3): d.ellipse((x + 10 + i * 42, 930, x + 50 + i * 42, 975), fill=[(250, 170, 190), (250, 230, 150), (180, 120, 80)][(i + j) % 3])
    d.rectangle((0, 1250, BW2, BH2), fill=(200, 170, 140) if not night else (70, 56, 50))
    for y in range(1250, BH2, 110):
        for x in range(0 if (y // 110) % 2 else 55, BW2, 110): d.rectangle((x, y, x + 55, y + 55), fill=(230, 210, 180) if not night else (90, 74, 66))
    d.ellipse((900, 100, 1100, 200), fill=(250, 220, 120) if not night else (140, 110, 60))   # lámpara
    return im


def _panaderia_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    for k in range(6):   # vapor que sube de los panes recién hechos
        x = 160 + k * 170 + 20 * math.sin(T * 1.2 + k) - ox; v = (T * 0.35 + k / 6) % 1; y = 620 - 260 * v - oy
        d.ellipse((x - 30, y - 30, x + 30, y + 30), fill=(255, 255, 255, int(110 * (1 - v))))
    _glow(im, 1000 - ox, 150 - oy, 200, (255, 220, 140), int((70 if not night else 110) + 20 * math.sin(T * 0.8)), 50)
    if night:
        for k in range(5):   # luciérnagas de luz cálida
            x = 200 + (k * 211 + T * 15) % 800 - ox; y = 300 + 60 * math.sin(T + k) - oy
            d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 220, 150, 160))


# ---------------- 4. Plaza del reloj en Nochevieja (propósitos para 2027) ----------------
def _plaza(night=False):
    im = _sky(*(((60, 90, 170), (230, 150, 140)) if not night else ((8, 10, 34), (40, 30, 80))), 1300); d = ImageDraw.Draw(im); rnd = random.Random(27)
    if night: _stars(d, rnd, 90, 700)
    x = -30
    while x < BW2:   # edificios bajos
        bw = rnd.randint(140, 220); bh = rnd.randint(300, 520); c = (90, 70, 110) if not night else (30, 26, 54)
        d.rectangle((x, 1300 - bh, x + bw, 1300), fill=c)
        for yy in range(1300 - bh + 40, 1260, 70):
            for xx in range(x + 20, x + bw - 30, 50):
                if rnd.random() < 0.5: d.rectangle((xx, yy, xx + 24, yy + 34), fill=(255, 210, 120) if night else (200, 190, 220))
        x += bw + 10
    # torre del reloj en el centro
    tc = (200, 170, 140) if not night else (110, 90, 90)
    d.rectangle((470, 420, 730, 1300), fill=tc); d.polygon([(450, 430), (600, 230), (750, 430)], fill=(160, 70, 60) if not night else (90, 40, 40))
    d.ellipse((490, 470, 710, 690), fill=(250, 245, 230), outline=_shade(tc, 0.6), width=12)
    for k in range(12):
        a = math.radians(k * 30); d.line((600 + 85 * math.cos(a), 580 + 85 * math.sin(a), 600 + 100 * math.cos(a), 580 + 100 * math.sin(a)), fill=(60, 50, 50), width=6)
    d.rectangle((560, 1120, 640, 1300), fill=_shade(tc, 0.55))
    # guirnaldas
    for j in range(2):
        pts = [(x, 820 + j * 120 + 60 * math.sin(x / 190)) for x in range(0, BW2, 20)]; d.line(pts, fill=(60, 50, 60), width=4)
    d.rectangle((0, 1300, BW2, BH2), fill=(150, 140, 150) if not night else (50, 46, 60))
    for y in range(1300, BH2, 100):
        for x in range(0 if (y // 100) % 2 else 50, BW2, 100): d.rectangle((x + 4, y + 4, x + 96, y + 96), outline=(120, 112, 124) if not night else (40, 36, 50), width=4)
    return im


def _plaza_amb(im, T, ox, oy, night=False):
    d = ImageDraw.Draw(im)
    a = math.radians(-90 + 330 + T * 3); m = math.radians(-90 + (T * 30) % 360 * 0.05 - 6)   # 23:5x, el minutero se acerca a las 12
    d.line((600 - ox, 580 - oy, 600 + 55 * math.cos(a) - ox, 580 + 55 * math.sin(a) - oy), fill=(40, 30, 30, 255), width=12)
    d.line((600 - ox, 580 - oy, 600 + 85 * math.cos(m) - ox, 580 + 85 * math.sin(m) - oy), fill=(40, 30, 30, 255), width=8)
    for j in range(2):   # bombillas de las guirnaldas con pulso lento
        for i, x in enumerate(range(30, BW2, 80)):
            y = 820 + j * 120 + 60 * math.sin(x / 190) + 14
            al = int(150 + 90 * math.sin(T * 1.3 + i * 0.9 + j))
            c = [(255, 210, 90), (255, 120, 140), (120, 200, 255), (150, 240, 160)][(i + j) % 4]
            d.ellipse((x - 11 - ox, y - 11 - oy, x + 11 - ox, y + 11 - oy), fill=c + (al,))
    if night:   # fuegos artificiales que se abren despacio y se desvanecen
        for k in range(3):
            ph = (T * 0.32 + k / 3) % 1; cx = 200 + k * 380; cy = 260 + 80 * k % 160; R = 40 + 170 * math.sqrt(ph); al = int(200 * (1 - ph))
            c = [(255, 200, 90), (255, 120, 180), (130, 210, 255)][k]
            for i in range(14):
                ang = i / 14 * 2 * math.pi; x = cx + R * math.cos(ang) - ox; y = cy + R * math.sin(ang) + 30 * ph * ph - oy
                d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=c + (al,))


NUEVOS8 = {
    "coliseo": (lambda: _coliseo(False), lambda im, T, ox, oy: _coliseo_amb(im, T, ox, oy, False)),
    "coliseo_tarde": (lambda: _coliseo(True), lambda im, T, ox, oy: _coliseo_amb(im, T, ox, oy, True)),
    "habitacion": (lambda: _habitacion(False), lambda im, T, ox, oy: _habitacion_amb(im, T, ox, oy, False)),
    "habitacion_alba": (lambda: _habitacion(True), lambda im, T, ox, oy: _habitacion_amb(im, T, ox, oy, True)),
    "panaderia": (lambda: _panaderia(False), lambda im, T, ox, oy: _panaderia_amb(im, T, ox, oy, False)),
    "panaderia_noche": (lambda: _panaderia(True), lambda im, T, ox, oy: _panaderia_amb(im, T, ox, oy, True)),
    "plaza": (lambda: _plaza(False), lambda im, T, ox, oy: _plaza_amb(im, T, ox, oy, False)),
    "plaza_noche": (lambda: _plaza(True), lambda im, T, ox, oy: _plaza_amb(im, T, ox, oy, True)),
}


def instalar8():
    import escenarios7 as EC7
    EC7.instalar7(); EC.SCEN.update(NUEVOS8); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios8.py salida.jpg
    import sys
    instalar8(); names = list(NUEVOS8); cols = 4; tw, th = 270, 480
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
