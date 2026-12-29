# Escenarios del lote 2026-12-29i: 4 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar13() (registra también los de escenarios3–12). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Cráter en un páramo (siempre se transforma en el último segundo) ----------------
def _crater(oscuro=False):
    im = _sky((230, 170, 110), (250, 220, 170), 1000) if not oscuro else _sky((40, 20, 70), (120, 50, 110), 1000)
    d = ImageDraw.Draw(im); rnd = random.Random(71)
    if oscuro: _stars(d, rnd, 50, 600)
    else: d.ellipse((820, 220, 1000, 400), fill=(255, 240, 200))
    # mesetas lejanas
    for k, c in enumerate(((190, 120, 90), (160, 95, 75))):
        if oscuro: c = _shade(c, 0.45)
        x = -60
        while x < BW2:
            w = rnd.randint(180, 320); h = rnd.randint(120, 300) - 60 * k
            d.polygon([(x, 1000), (x + 40, 1000 - h), (x + w - 40, 1000 - h), (x + w, 1000)], fill=c); x += w - 20
    # suelo agrietado
    ground = (200, 140, 90) if not oscuro else (90, 60, 80)
    d.rectangle((0, 1000, BW2, BH2), fill=ground)
    for _ in range(26):
        x, y = rnd.uniform(0, BW2), rnd.uniform(1050, BH2); pts = [(x, y)]
        for j in range(4): x += rnd.uniform(-60, 60); y += rnd.uniform(10, 50); pts.append((x, y))
        d.line(pts, fill=_shade(ground, 0.7), width=5)
    # el cráter (centro-derecha) con borde levantado
    d.ellipse((380, 1180, 1180, 1500), fill=_shade(ground, 0.8)); d.ellipse((440, 1220, 1120, 1470), fill=_shade(ground, 0.55))
    d.arc((380, 1180, 1180, 1500), 180, 360, fill=_shade(ground, 1.2), width=18)
    # rocas rotas
    for x, y, r in ((120, 1300, 70), (1120, 1180, 55), (300, 1650, 90), (1000, 1700, 80), (650, 1120, 40)):
        d.polygon([(x - r, y), (x - r * 0.5, y - r * 0.9), (x + r * 0.6, y - r * 0.7), (x + r, y)], fill=_shade(ground, 0.65))
        d.line((x - r * 0.5, y - r * 0.9, x + r * 0.6, y - r * 0.7), fill=_shade(ground, 1.15), width=5)
    return im


def _crater_amb(im, T, ox, oy, oscuro=False):
    d = ImageDraw.Draw(im)
    for k in range(5):   # polvo que levanta el viento
        x = (T * 90 + k * 300) % (BW2 + 400) - 200 - ox; y = 1250 + 90 * k - oy
        _glow(im, x, y, 120, (240, 200, 160) if not oscuro else (150, 110, 150), 60, 40)
    for k in range(10):   # piedrecitas que flotan sobre el cráter (energía)
        v = (T * 0.35 + k / 10) % 1; x = 480 + (k * 67) % 600 - ox; y = 1380 - 500 * v - oy; a = int(230 * (1 - v))
        d.ellipse((x - 9, y - 7, x + 9, y + 7), fill=(120, 80, 60, a) if not oscuro else (200, 160, 255, a))
    _glow(im, 780 - ox, 1340 - oy, 260, (255, 200, 120) if not oscuro else (170, 90, 255), int(60 + 20 * math.sin(T * 1.2)), 60)


# ---------------- 2. Jardín con hamaca (el anime se acabó y te pasas al manga) ----------------
def _jardin(noche=False):
    im = _sky((140, 200, 240), (240, 230, 200), 1050) if not noche else _sky((16, 20, 50), (50, 50, 100), 1050)
    d = ImageDraw.Draw(im); rnd = random.Random(83)
    if noche: _stars(d, rnd, 70, 800); d.ellipse((860, 200, 980, 320), fill=(250, 245, 220))
    # valla de madera y arbustos
    fence = (200, 160, 110) if not noche else (80, 66, 60)
    for x in range(-20, BW2, 70): d.rectangle((x, 880, x + 54, 1080), fill=fence); d.polygon([(x, 880), (x + 27, 850), (x + 54, 880)], fill=fence)
    d.rectangle((0, 920, BW2, 940), fill=_shade(fence, 0.85)); d.rectangle((0, 1020, BW2, 1040), fill=_shade(fence, 0.85))
    for x in range(-40, BW2, 160):
        c = (70, 150, 80) if not noche else (30, 60, 50); d.ellipse((x, 980, x + 200, 1140), fill=c); d.ellipse((x + 50, 950, x + 210, 1110), fill=_shade(c, 1.1))
    # césped
    d.rectangle((0, 1100, BW2, BH2), fill=(110, 180, 90) if not noche else (34, 70, 50))
    for _ in range(220):
        x, y = rnd.uniform(0, BW2), rnd.uniform(1110, BH2); d.line((x, y, x + rnd.uniform(-6, 6), y - 18), fill=(90, 160, 70) if not noche else (44, 86, 60), width=3)
    # dos árboles a los lados (troncos) con copa
    for x in (60, 1180):
        d.rectangle((x - 40, 500, x + 40, 1400), fill=(110, 80, 60) if not noche else (50, 40, 40))
        c = (60, 140, 70) if not noche else (24, 54, 44)
        for dx, dy, r in ((-120, 400, 200), (60, 330, 220), (0, 520, 230), (-200, 560, 160), (180, 560, 170)):
            d.ellipse((x + dx - r, dy - r, x + dx + r, dy + r), fill=_shade(c, 0.9 + 0.2 * ((dx // 60) % 2)))
    # macetas y regadera
    for x in (380, 900):
        d.polygon([(x - 50, 1420), (x + 50, 1420), (x + 38, 1520), (x - 38, 1520)], fill=(200, 100, 70) if not noche else (90, 50, 40))
        for k in range(5): d.ellipse((x - 50 + k * 20, 1370 - (k % 2) * 30, x - 20 + k * 20, 1420), fill=(230, 90, 120) if not noche else (110, 50, 80))
    return im


def _hamaca(d, T, ox, oy, noche):
    sw = 18 * math.sin(T * 1.1); y0 = 900 - oy
    col = (240, 120, 80) if not noche else (130, 70, 70)
    pts = [(100 - ox, y0)] + [(100 + 1080 * j / 12 - ox, y0 + 260 * math.sin(math.pi * j / 12) + sw * math.sin(math.pi * j / 12)) for j in range(1, 12)] + [(1180 - ox, y0)]
    d.line(pts, fill=col + (255,), width=36)
    for j in range(1, 12, 2):
        x, y = pts[j]; d.line((x, y - 14, x + 60, y + 6), fill=(255, 240, 220, 200) if not noche else (200, 170, 160, 200), width=8)


def _jardin_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    _hamaca(d, T, ox, oy, noche)
    if noche:   # luciérnagas que respiran
        for k in range(14):
            x = 200 + (k * 97) % 900 + 40 * math.sin(T * 0.6 + k) - ox; y = 1000 + (k * 61) % 500 + 30 * math.cos(T * 0.5 + k) - oy
            a = int(150 + 100 * math.sin(T * 1.5 + k)); _glow(im, x, y, 18, (230, 255, 140), max(0, a) // 2, 8); d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(240, 255, 160, max(0, a)))
    else:   # mariposas y nubes
        for k in range(2):
            x = (T * 50 + k * 600) % (BW2 + 300) - 150 - ox; y = 1150 + 80 * math.sin(T * 1.3 + k) - oy; f = 22 * abs(math.sin(T * 8 + k))
            d.ellipse((x - 26, y - f, x, y + 8), fill=(250, 200, 60, 255)); d.ellipse((x, y - f, x + 26, y + 8), fill=(250, 200, 60, 255))
        for k in range(3):
            x = (T * 20 + k * 520) % (BW2 + 500) - 250 - ox; y = 200 + k * 90 - oy; d.ellipse((x, y, x + 260, y + 70), fill=(255, 255, 255, 220))


# ---------------- 3. Salón japonés con kotatsu (¿cuál será tu primer anime de 2027?) ----------------
def _kotatsu(noche=False):
    wall = (235, 220, 190) if not noche else (90, 76, 70)
    im = _grad(wall, _shade(wall, 0.88)); d = ImageDraw.Draw(im)
    # paneles shoji con ventana de nieve
    for x0 in (60, 700):
        d.rectangle((x0, 260, x0 + 480, 900), fill=(200, 225, 245) if not noche else (30, 36, 70))
        for x in range(x0, x0 + 481, 120): d.line((x, 260, x, 900), fill=(140, 100, 70), width=10)
        for y in range(260, 901, 130): d.line((x0, y, x0 + 480, y), fill=(140, 100, 70), width=10)
        d.rectangle((x0 - 8, 252, x0 + 488, 908), outline=(120, 84, 60), width=14)
    # tatami
    d.rectangle((0, 1150, BW2, BH2), fill=(200, 200, 140) if not noche else (100, 100, 70))
    for x in range(0, BW2, 300): d.line((x, 1150, x - 120, BH2), fill=(160, 160, 100) if not noche else (80, 80, 56), width=8)
    d.line((0, 1500, BW2, 1500), fill=(160, 160, 100) if not noche else (80, 80, 56), width=8)
    # adorno de Año Nuevo (pastelitos de arroz con mandarina) en un estante
    d.rectangle((520, 940, 700, 960), fill=(120, 84, 60)); d.ellipse((550, 880, 670, 945), fill=(250, 250, 245)); d.ellipse((565, 840, 655, 895), fill=(250, 250, 245)); d.ellipse((592, 815, 628, 850), fill=(250, 150, 40))
    # kotatsu: mesa baja con manta de cuadros
    blk = (200, 70, 70) if not noche else (130, 46, 50)
    d.rounded_rectangle((380, 1200, 1180, 1480), radius=60, fill=blk)
    for x in range(400, 1180, 80): d.line((x, 1210, x, 1470), fill=_shade(blk, 0.85), width=10)
    for y in range(1230, 1470, 80): d.line((390, y, 1170, y), fill=_shade(blk, 0.85), width=10)
    d.rectangle((360, 1160, 1200, 1210), fill=(150, 100, 60) if not noche else (90, 60, 40))
    # cesta de mandarinas encima
    d.ellipse((700, 1110, 880, 1175), fill=(170, 120, 70))
    for dx, dy in ((-50, -10), (0, -30), (50, -10), (-20, -55), (30, -55)): d.ellipse((790 + dx - 34, 1140 + dy - 30, 790 + dx + 34, 1140 + dy + 30), fill=(250, 150, 40))
    # cojín
    d.rounded_rectangle((120, 1520, 380, 1640), radius=40, fill=(90, 110, 180) if not noche else (50, 60, 110))
    return im


def _kotatsu_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for x0 in (60, 700):   # nieve tras el shoji
        for k in range(14):
            v = (T * 0.12 + k * 0.071) % 1; x = x0 + 30 + (k * 37) % 420 + 12 * math.sin(T + k) - ox; y = 270 + 620 * v - oy
            d.ellipse((x - 6, y - 6, x + 6, y + 6), fill=(255, 255, 255, 200))
    for k in range(3):   # vapor de una taza de té
        v = (T * 0.3 + k / 3) % 1; x = 1020 + 20 * math.sin(T * 2 + k) - ox; y = 1100 - 160 * v - oy
        d.ellipse((x - 18, y - 12, x + 18, y + 12), fill=(255, 255, 255, int(150 * (1 - v))))
    d.rounded_rectangle((990 - ox, 1110 - oy, 1060 - ox, 1180 - oy), radius=14, fill=(90, 140, 120, 255))
    _glow(im, 780 - ox, 1330 - oy, 330, (255, 160, 80), int(50 + 15 * math.sin(T * 1.1)), 60)   # calorcito del kotatsu


# ---------------- 4. Tienda de barrio 24 h (el protagonista que nunca se entera) ----------------
def _konbini(noche=False):
    wall = (240, 242, 245) if not noche else (165, 170, 190)
    im = _grad(wall, _shade(wall, 0.92)); d = ImageDraw.Draw(im); rnd = random.Random(97)
    # techo con fluorescentes
    d.rectangle((0, 0, BW2, 150), fill=_shade(wall, 0.85))
    for x in (120, 520, 920): d.rounded_rectangle((x, 60, x + 260, 90), radius=14, fill=(255, 255, 250))
    # neveras al fondo (puertas de cristal con bebidas)
    for x0 in range(30, BW2 - 200, 300):
        d.rectangle((x0, 260, x0 + 280, 1000), fill=(150, 170, 190)); d.rectangle((x0 + 14, 274, x0 + 266, 986), fill=(205, 230, 240))
        for y in range(330, 980, 130):
            d.line((x0 + 14, y + 50, x0 + 266, y + 50), fill=(170, 190, 200), width=6)
            for x in range(x0 + 30, x0 + 250, 46): d.rounded_rectangle((x, y - 40, x + 32, y + 48), radius=10, fill=rnd.choice(((220, 80, 80), (80, 160, 220), (250, 200, 60), (120, 200, 120), (240, 140, 60))))
        d.line((x0 + 140, 274, x0 + 140, 986), fill=(150, 170, 190), width=6)
    # estanterías bajas en primer plano con productos sin marca
    d.rectangle((0, 1000, BW2, BH2), fill=(210, 205, 200) if not noche else (170, 165, 165))
    for y in range(1000, BH2, 90): d.line((0, y, BW2, y), fill=(190, 185, 180) if not noche else (150, 146, 146), width=3)
    for x0 in (600,):
        d.rectangle((x0, 1080, x0 + 640, 1340), fill=(230, 230, 235))
        for y in (1100, 1220):
            d.rectangle((x0, y + 100, x0 + 640, y + 112), fill=(180, 180, 190))
            for x in range(x0 + 16, x0 + 620, 56): d.rounded_rectangle((x, y, x + 44, y + 98), radius=8, fill=rnd.choice(((250, 220, 120), (240, 160, 170), (160, 210, 240), (200, 240, 180))))
    # mostrador con caja (izquierda, detrás del personaje)
    d.rectangle((0, 1050, 420, 1300), fill=(90, 140, 110)); d.rectangle((0, 1030, 440, 1060), fill=(70, 110, 90))
    d.rounded_rectangle((260, 930, 400, 1030), radius=12, fill=(60, 64, 70)); d.rectangle((280, 950, 380, 990), fill=(140, 230, 160))
    # bollos calentitos en la vitrina
    d.rectangle((40, 900, 230, 1030), fill=(255, 240, 210)); d.rectangle((40, 900, 230, 1030), outline=(200, 190, 170), width=6)
    for x in (80, 140, 190): d.ellipse((x - 26, 960, x + 26, 1010), fill=(240, 240, 235))
    if noche: im.alpha_composite(Image.new("RGBA", im.size, (10, 10, 50, 80)))
    return im


def _konbini_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for x in (120, 520, 920):   # halo suave de los fluorescentes
        _glow(im, x + 130 - ox, 80 - oy, 160, (255, 255, 240), 70, 40)
    for k in range(3):   # vaho del vapor de los bollos
        v = (T * 0.35 + k / 3) % 1; x = 140 + 40 * math.sin(T + k) - ox; y = 890 - 140 * v - oy
        d.ellipse((x - 20, y - 12, x + 20, y + 12), fill=(255, 255, 255, int(140 * (1 - v))))
    if noche:   # luz de la calle por el cristal y una polilla que ronda
        v = T * 0.9; x = 650 + 60 * math.cos(v) - ox; y = 90 + 30 * math.sin(v * 2) - oy
        d.ellipse((x - 8, y - 5, x + 8, y + 5), fill=(120, 110, 100, 255))
    # puerta automática que se abre y cierra despacio a la derecha (sensor)
    k = max(0.0, math.sin(T * 0.5)); w = 140 * k
    d.rectangle((1100 - ox, 300 - oy, 1100 + 180 - ox, 1000 - oy), fill=(180, 220, 235, 200) if not noche else (20, 26, 60, 230))
    d.rectangle((1100 - ox - w * 0.5, 300 - oy, 1100 - ox, 1000 - oy), fill=(150, 170, 190, 160))


NUEVOS13 = {
    "crater": (lambda: _crater(False), lambda im, T, ox, oy: _crater_amb(im, T, ox, oy, False)),
    "crater_oscuro": (lambda: _crater(True), lambda im, T, ox, oy: _crater_amb(im, T, ox, oy, True)),
    "jardin": (lambda: _jardin(False), lambda im, T, ox, oy: _jardin_amb(im, T, ox, oy, False)),
    "jardin_noche": (lambda: _jardin(True), lambda im, T, ox, oy: _jardin_amb(im, T, ox, oy, True)),
    "kotatsu": (lambda: _kotatsu(False), lambda im, T, ox, oy: _kotatsu_amb(im, T, ox, oy, False)),
    "kotatsu_noche": (lambda: _kotatsu(True), lambda im, T, ox, oy: _kotatsu_amb(im, T, ox, oy, True)),
    "konbini": (lambda: _konbini(False), lambda im, T, ox, oy: _konbini_amb(im, T, ox, oy, False)),
    "konbini_noche": (lambda: _konbini(True), lambda im, T, ox, oy: _konbini_amb(im, T, ox, oy, True)),
}


def instalar13():
    import escenarios12 as EC12
    EC12.instalar12(); EC.SCEN.update(NUEVOS13); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios13.py salida.jpg
    import sys
    instalar13(); names = list(NUEVOS13); cols = 4; tw, th = 270, 480
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
