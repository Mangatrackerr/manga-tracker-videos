# Escenarios del lote 2026-12-25g: 4 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar11() (registra también los de escenarios3–10). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Oficina de objetos perdidos (¿cómo se llamaba ese anime?) ----------------
def _perdidos(noche=False):
    wall = (200, 190, 150) if not noche else (70, 66, 80)
    im = _grad(wall, _shade(wall, 0.82)); d = ImageDraw.Draw(im); rnd = random.Random(31)
    # estanterías del fondo llenas de cajas, paraguas y peluches
    for r in range(4):
        y = 260 + r * 230
        d.rectangle((60, y + 170, BW2 - 60, y + 190), fill=(120, 84, 50) if not noche else (70, 50, 36))
        x = 80
        while x < BW2 - 160:
            w = rnd.randint(90, 170); h = rnd.randint(90, 165); c = rnd.choice([(200, 150, 90), (180, 130, 80), (150, 170, 200), (210, 120, 110), (140, 180, 130)])
            if noche: c = _shade(c, 0.55)
            d.rectangle((x, y + 170 - h, x + w, y + 170), fill=c); d.rectangle((x + w * 0.3, y + 170 - h + 15, x + w * 0.7, y + 170 - h + 45), fill=(245, 240, 225) if not noche else (130, 126, 118))
            x += w + rnd.randint(8, 30)
    for x in (140, 210):   # paraguas apoyados
        d.line((x, 1000, x + 30, 1180), fill=(40, 40, 60), width=10); d.arc((x - 20, 980, x + 20, 1020), 180, 360, fill=(40, 40, 60), width=8)
    # mostrador con timbre y cartel
    top = (150, 100, 60) if not noche else (90, 60, 40)
    d.rectangle((-40, 1220, BW2 + 40, 1290), fill=top); d.rectangle((-40, 1290, BW2 + 40, BH2), fill=_shade(top, 0.8))
    for x in range(-40, BW2 + 40, 160): d.line((x, 1300, x, BH2), fill=_shade(top, 0.7), width=5)
    d.ellipse((920, 1160, 1020, 1230), fill=(220, 190, 80)); d.rectangle((965, 1140, 975, 1165), fill=(120, 120, 130)); d.ellipse((958, 1130, 982, 1148), fill=(220, 190, 80))
    d.rectangle((340, 100, 860, 200), fill=(40, 70, 130) if not noche else (30, 40, 80)); d.rectangle((356, 114, 844, 186), outline=(250, 250, 250), width=4)
    for i in range(9): d.rectangle((390 + i * 52, 140, 420 + i * 52, 160), fill=(250, 250, 250))   # "letras" del cartel (rayitas, sin texto)
    return im


def _perdidos_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    if noche:   # linterna de vigilante que barre despacio las estanterías
        x = BW2 / 2 + 380 * math.sin(T * 0.5) - ox; y = 700 - oy
        _glow(im, x, y, 230, (255, 245, 200), 70, 50)
    else:   # fluorescente que respira muy suave
        _glow(im, BW2 / 2 - ox, 40 - oy, 420, (255, 255, 230), int(50 + 12 * math.sin(T * 0.8)), 60)
    for k in range(8):   # motas de polvo
        x = (k * 149 + T * 20) % BW2 - ox; y = 300 + (k * 113 + T * 14 * (1 + k % 3)) % 900 - oy
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 240, 140))


# ---------------- 2. Redacción con pantallas (te hacen spoiler en los comentarios) ----------------
def _redaccion(noche=False):
    wall = (70, 90, 120) if not noche else (18, 22, 40)
    im = _grad(wall, _shade(wall, 0.75)); d = ImageDraw.Draw(im); rnd = random.Random(53)
    # ventanal con ciudad
    sky = (150, 190, 230) if not noche else (24, 30, 70)
    d.rectangle((40, 120, BW2 - 40, 760), fill=sky)
    for x in range(40, BW2 - 40, 70):
        h = rnd.randint(150, 420); c = (110, 130, 160) if not noche else (34, 40, 70); d.rectangle((x, 760 - h, x + 60, 760), fill=c)
        for wy in range(760 - h + 20, 750, 50):
            for wx in (x + 12, x + 36):
                if rnd.random() < (0.3 if not noche else 0.6): d.rectangle((wx, wy, wx + 12, wy + 20), fill=(200, 220, 240) if not noche else (250, 220, 120))
    for x in range(40, BW2 - 39, 280): d.rectangle((x - 6, 120, x + 6, 760), fill=(50, 56, 70))
    # muro de pantallas
    for r in range(2):
        for c in range(4):
            x0 = 120 + c * 250; y0 = 820 + r * 170
            d.rectangle((x0, y0, x0 + 230, y0 + 150), fill=(20, 22, 30)); d.rectangle((x0 + 10, y0 + 10, x0 + 220, y0 + 140), fill=(40, 70, 120) if not noche else (30, 44, 90))
            for k in range(3): d.rectangle((x0 + 24, y0 + 30 + k * 32, x0 + 24 + rnd.randint(80, 180), y0 + 46 + k * 32), fill=(200, 220, 250))
    # mesa con portátiles y tazas
    desk = (200, 200, 205) if not noche else (80, 84, 96)
    d.rectangle((-40, 1240, BW2 + 40, 1300), fill=desk); d.rectangle((-40, 1300, BW2 + 40, BH2), fill=(60, 64, 76) if not noche else (30, 32, 40))
    for x in (120, 820):
        d.polygon([(x, 1240), (x + 220, 1240), (x + 200, 1120), (x + 20, 1120)], fill=(50, 52, 60)); d.polygon([(x + 30, 1230), (x + 190, 1230), (x + 175, 1132), (x + 45, 1132)], fill=(90, 140, 200))
    d.rectangle((560, 1180, 620, 1240), fill=(230, 80, 70)); d.arc((610, 1195, 645, 1225), 270, 90, fill=(230, 80, 70), width=8)
    return im


def _redaccion_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for r in range(2):   # líneas que se desplazan despacio en las pantallas
        for c in range(4):
            x0 = 120 + c * 250 + 10 - ox; y0 = 820 + r * 170 + 10 - oy; v = (T * 0.25 + (r * 4 + c) * 0.13) % 1
            d.rectangle((x0, y0 + 120 * v, x0 + 210, y0 + 120 * v + 10), fill=(255, 255, 255, 70))
    d.rectangle((120 - ox, 1170 - oy, 1080 - ox, 1210 - oy), fill=(200, 40, 50, 230))   # ticker de noticias que corre
    for k in range(6):
        x = 120 + ((k * 180 - T * 90) % 960) - ox; d.rectangle((x, 1182 - oy, x + 110, 1198 - oy), fill=(255, 255, 255, 230))
    if noche: _glow(im, 600 - ox, 950 - oy, 380, (90, 140, 255), int(40 + 15 * math.sin(T * 0.9)), 60)


# ---------------- 3. Refugio de animales (¿qué mascota de anime adoptarías?) ----------------
def _refugio(tarde=False):
    im = _sky((150, 210, 240), (220, 240, 250), 1000) if not tarde else _sky((240, 150, 110), (255, 210, 160), 1000)
    d = ImageDraw.Draw(im); rnd = random.Random(61)
    for k in range(4):   # nubes
        x, y = 100 + k * 300, 180 + 60 * (k % 2); c = (255, 255, 255) if not tarde else (255, 225, 200)
        for dx, r in ((-60, 50), (0, 70), (60, 50)): d.ellipse((x + dx - r, y - r, x + dx + r, y + r), fill=c)
    # casita de madera con tejado rojo y corazón
    wood = (210, 160, 100) if not tarde else (190, 130, 80)
    d.rectangle((300, 520, 900, 1000), fill=wood); d.polygon([(250, 540), (950, 540), (600, 300)], fill=(200, 60, 60))
    for y in range(540, 1000, 50): d.line((300, y, 900, y), fill=_shade(wood, 0.85), width=4)
    d.rectangle((520, 760, 680, 1000), fill=_shade(wood, 0.6)); d.pieslice((520, 700, 680, 820), 180, 360, fill=_shade(wood, 0.6))
    hx, hy = 600, 420; d.ellipse((hx - 40, hy - 30, hx, hy + 10), fill=(250, 120, 150)); d.ellipse((hx, hy - 30, hx + 40, hy + 10), fill=(250, 120, 150)); d.polygon([(hx - 40, hy - 6), (hx + 40, hy - 6), (hx, hy + 44)], fill=(250, 120, 150))
    # césped, valla y casetas de perro
    grass = (110, 190, 100) if not tarde else (120, 160, 80)
    d.rectangle((0, 980, BW2, BH2), fill=grass)
    for x in range(0, BW2, 26): d.line((x, 980, x + 8, 960), fill=_shade(grass, 0.8), width=4)
    for x in range(-20, BW2 + 20, 90): d.rectangle((x, 1040, x + 20, 1200), fill=(250, 250, 245)); d.polygon([(x, 1040), (x + 10, 1020), (x + 20, 1040)], fill=(250, 250, 245))
    d.rectangle((-20, 1080, BW2 + 20, 1098), fill=(250, 250, 245)); d.rectangle((-20, 1150, BW2 + 20, 1168), fill=(250, 250, 245))
    for x, c in ((140, (80, 140, 220)), (1060, (240, 180, 60))):
        d.rectangle((x - 90, 1250, x + 90, 1400), fill=c); d.polygon([(x - 110, 1260), (x + 110, 1260), (x, 1170)], fill=_shade(c, 0.75)); d.pieslice((x - 45, 1300, x + 45, 1440), 180, 360, fill=(40, 30, 30))
    d.ellipse((520, 1480, 680, 1530), fill=(200, 60, 60)); d.ellipse((540, 1470, 660, 1510), fill=(150, 110, 70))   # cuenco
    return im


def _refugio_amb(im, T, ox, oy, tarde=False):
    d = ImageDraw.Draw(im)
    for k in range(3):   # mariposas
        x = 200 + k * 350 + 80 * math.sin(T * 0.7 + k) - ox; y = 820 + 60 * math.sin(T * 1.1 + k * 2) - oy; f = abs(math.sin(T * 6 + k)) * 22 + 6
        c = [(250, 200, 80), (240, 120, 170), (120, 180, 250)][k]
        d.ellipse((x - f, y - 14, x, y + 10), fill=c + (255,)); d.ellipse((x, y - 14, x + f, y + 10), fill=c + (255,))
    for k in range(5):   # huellitas que aparecen y se desvanecen por el césped
        v = (T * 0.3 + k / 5) % 1; x = 260 + k * 160 - ox; y = 1640 + 30 * (k % 2) - oy; a = int(200 * math.sin(v * math.pi))
        d.ellipse((x - 18, y - 14, x + 18, y + 14), fill=(90, 60, 40, a))
        for j in range(3): d.ellipse((x - 22 + j * 16, y - 34, x - 12 + j * 16, y - 22), fill=(90, 60, 40, a))
    if tarde: _glow(im, 1000 - ox, 300 - oy, 200, (255, 200, 120), int(70 + 15 * math.sin(T * 0.7)), 60)


# ---------------- 4. Feria con noria (tu lista de anime para Nochevieja) ----------------
def _noria(noche=False):
    im = _sky((60, 40, 110), (230, 130, 120), 1100) if not noche else _sky((8, 10, 30), (40, 30, 80), 1100)
    d = ImageDraw.Draw(im); rnd = random.Random(71)
    if noche: _stars(d, rnd, 90, 900)
    # siluetas de casetas de feria con toldos a rayas
    for i, x in enumerate(range(-40, BW2 + 40, 260)):
        c = [(220, 70, 80), (80, 140, 220), (240, 190, 60), (120, 190, 120), (200, 110, 200)][i % 5]
        if noche: c = _shade(c, 0.7)
        d.rectangle((x, 1060, x + 240, 1260), fill=(70, 60, 80) if not noche else (30, 26, 44))
        for k in range(6): d.polygon([(x + k * 40, 1060), (x + k * 40 + 40, 1060), (x + k * 40 + 20, 1110)], fill=c if k % 2 == 0 else (250, 245, 235))
        d.rectangle((x - 5, 1000, x + 245, 1060), fill=c)
    # suelo
    d.rectangle((0, 1260, BW2, BH2), fill=(80, 70, 90) if not noche else (34, 30, 46))
    for x in range(0, BW2, 120): d.line((x, 1260, x - 200, BH2), fill=(100, 90, 110) if not noche else (44, 40, 58), width=4)
    # banderines
    pts = [(x, 160 + 30 * math.sin(x / 140)) for x in range(-20, BW2 + 40, 20)]; d.line(pts, fill=(250, 250, 250), width=4)
    return im


def _noria_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im); cx, cy, R = 600 - ox, 640 - oy, 400; a0 = T * 0.25
    col = (250, 250, 250, 255) if not noche else (200, 200, 230, 255)
    d.polygon([(cx - 30, cy), (cx + 30, cy), (cx + 180, cy + 560), (cx - 180, cy + 560)], fill=(90, 80, 110, 255) if not noche else (50, 44, 70, 255))
    d.ellipse((cx - R, cy - R, cx + R, cy + R), outline=col, width=10); d.ellipse((cx - R + 40, cy - R + 40, cx + R - 40, cy + R - 40), outline=col, width=5)
    for k in range(10):   # radios + cabinas que giran despacio
        a = a0 + k * 2 * math.pi / 10; x, y = cx + R * math.cos(a), cy + R * math.sin(a)
        d.line((cx, cy, x, y), fill=col, width=5)
        c = [(240, 80, 90), (250, 200, 60), (90, 160, 240), (120, 200, 120), (210, 120, 220)][k % 5]
        d.line((x, y, x, y + 30), fill=col, width=4); d.rounded_rectangle((x - 34, y + 30, x + 34, y + 90), radius=12, fill=c + (255,))
        if noche:
            l = int(150 + 80 * math.sin(T * 0.9 + k)); d.ellipse((x - 9, y - 9, x + 9, y + 9), fill=(255, 230, 140, l))
    d.ellipse((cx - 30, cy - 30, cx + 30, cy + 30), fill=col)
    if noche:   # fuegos artificiales lentos (se abren y se apagan despacio, sin parpadeos)
        for k in range(2):
            v = (T * 0.22 + k * 0.5) % 1; fx = (220 if k == 0 else 1000) - ox; fy = 300 + 80 * k - oy; r = 40 + 200 * v; a = int(200 * (1 - v))
            for j in range(14):
                ang = j * 2 * math.pi / 14; d.ellipse((fx + r * math.cos(ang) - 6, fy + r * math.sin(ang) - 6, fx + r * math.cos(ang) + 6, fy + r * math.sin(ang) + 6),
                                                      fill=[(255, 200, 90), (140, 200, 255)][k] + (a,))


NUEVOS11 = {
    "perdidos": (lambda: _perdidos(False), lambda im, T, ox, oy: _perdidos_amb(im, T, ox, oy, False)),
    "perdidos_noche": (lambda: _perdidos(True), lambda im, T, ox, oy: _perdidos_amb(im, T, ox, oy, True)),
    "redaccion": (lambda: _redaccion(False), lambda im, T, ox, oy: _redaccion_amb(im, T, ox, oy, False)),
    "redaccion_noche": (lambda: _redaccion(True), lambda im, T, ox, oy: _redaccion_amb(im, T, ox, oy, True)),
    "refugio": (lambda: _refugio(False), lambda im, T, ox, oy: _refugio_amb(im, T, ox, oy, False)),
    "refugio_tarde": (lambda: _refugio(True), lambda im, T, ox, oy: _refugio_amb(im, T, ox, oy, True)),
    "noria": (lambda: _noria(False), lambda im, T, ox, oy: _noria_amb(im, T, ox, oy, False)),
    "noria_noche": (lambda: _noria(True), lambda im, T, ox, oy: _noria_amb(im, T, ox, oy, True)),
}


def instalar11():
    import escenarios10 as EC10
    EC10.instalar10(); EC.SCEN.update(NUEVOS11); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios11.py salida.jpg
    import sys
    instalar11(); names = list(NUEVOS11); cols = 4; tw, th = 270, 480
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
