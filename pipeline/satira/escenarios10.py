# Escenarios del lote 2026-12-23f: 4 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar10() (registra también los de escenarios3–9). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Comedor en la cena de Navidad (explica tu anime a tu familia) ----------------
def _comedor(velas=False):
    wall = (170, 60, 60) if not velas else (90, 34, 40)
    im = _grad(wall, _shade(wall, 0.8)); d = ImageDraw.Draw(im); rnd = random.Random(23)
    for x in range(0, BW2, 90): d.line((x, 0, x, 1150), fill=_shade(wall, 0.9), width=10)   # papel pintado a rayas
    d.rectangle((0, 1080, BW2, 1150), fill=(110, 70, 40))   # zócalo
    # cuadro y guirnalda
    d.rectangle((420, 180, 820, 480), fill=(200, 160, 80)); d.rectangle((440, 200, 800, 460), fill=(230, 220, 190) if not velas else (150, 140, 120))
    d.polygon([(520, 420), (620, 260), (720, 420)], fill=(60, 130, 90)); d.ellipse((600, 230, 640, 270), fill=(250, 210, 80))
    pts = [(x, 120 + 60 * math.sin(x / 160 * math.pi)) for x in range(-40, BW2 + 60, 20)]
    d.line(pts, fill=(40, 120, 70), width=26)
    for x, y in pts[::5]: d.ellipse((x - 14, y + 8, x + 14, y + 36), fill=rnd.choice([(250, 210, 80), (230, 60, 60), (240, 240, 250)]))
    # árbol pequeño a la derecha
    for i, w in enumerate((260, 210, 160, 110)):
        y = 1020 - i * 150; d.polygon([(1080 - w, y), (1080 + w, y), (1080, y - 220)], fill=(30, 110, 70) if not velas else (20, 80, 50))
    d.rectangle((1050, 1020, 1110, 1090), fill=(110, 70, 40))
    for _ in range(14):
        x, y = 1080 + rnd.uniform(-200, 200), rnd.uniform(500, 1000)
        d.ellipse((x - 14, y - 14, x + 14, y + 14), fill=rnd.choice([(250, 210, 80), (90, 160, 250), (240, 240, 250), (240, 120, 180)]))
    # mesa larga con mantel, pavo y platos
    d.rectangle((-40, 1180, BW2 + 40, 1300), fill=(250, 250, 245)); d.rectangle((-40, 1300, BW2 + 40, 1360), fill=(220, 220, 214))
    for x in range(-40, BW2 + 40, 60): d.polygon([(x, 1360), (x + 30, 1390), (x + 60, 1360)], fill=(220, 220, 214))
    d.rectangle((-40, 1390, BW2 + 40, BH2), fill=(120, 80, 50) if not velas else (80, 52, 34))
    for x in (120, 380, 900, 1160): d.ellipse((x - 90, 1210, x + 90, 1270), fill=(255, 255, 255), outline=(200, 200, 210), width=5)
    d.ellipse((520, 1130, 760, 1270), fill=(240, 240, 245)); d.ellipse((560, 1090, 720, 1220), fill=(190, 110, 50)); d.ellipse((590, 1105, 660, 1150), fill=(220, 150, 80))
    d.rounded_rectangle((690, 1150, 760, 1180), radius=12, fill=(190, 110, 50)); d.ellipse((745, 1140, 780, 1175), fill=(250, 250, 250))
    for x in (250, 1030):   # copas
        d.polygon([(x - 30, 1100), (x + 30, 1100), (x + 10, 1160), (x - 10, 1160)], fill=(230, 240, 250)); d.rectangle((x - 4, 1160, x + 4, 1200), fill=(230, 240, 250))
        d.polygon([(x - 24, 1110), (x + 24, 1110), (x + 10, 1150), (x - 10, 1150)], fill=(170, 30, 50))
    return im


def _comedor_amb(im, T, ox, oy, velas=False):
    d = ImageDraw.Draw(im)
    for k, x in enumerate(range(0, BW2, 100)):   # lucecitas de la guirnalda con pulso lento
        y = 120 + 60 * math.sin(x / 160 * math.pi) + 40; a = int(130 + 100 * math.sin(T * 1.2 + k * 0.9))
        d.ellipse((x - 9 - ox, y - 9 - oy, x + 9 - ox, y + 9 - oy), fill=[(255, 220, 120), (255, 140, 140), (160, 220, 255)][k % 3] + (a,))
    for k in range(3):   # vapor del pavo
        v = (T * 0.4 + k / 3) % 1; x = 600 + k * 40 + 20 * math.sin(T * 2 + k) - ox; y = 1080 - 220 * v - oy
        d.ellipse((x - 20, y - 20, x + 20, y + 20), fill=(255, 255, 255, int(110 * (1 - v))))
    if velas:
        for x in (330, 950):
            d.rectangle((x - 12 - ox, 1100 - oy, x + 12 - ox, 1190 - oy), fill=(250, 245, 230, 255))
            h = 30 + 6 * math.sin(T * 3 + x); d.polygon([(x - 10 - ox, 1100 - oy), (x + 10 - ox, 1100 - oy), (x - ox, 1100 - h - oy)], fill=(255, 190, 70, 255))
            _glow(im, x - ox, 1080 - oy, 160, (255, 170, 80), int(70 + 20 * math.sin(T * 1.5 + x)), 40)


# ---------------- 2. Estudio de fotografía (no juzgues un anime por su portada) ----------------
def _fotoestudio(oscuro=False):
    wall = (225, 225, 232) if not oscuro else (40, 40, 56)
    im = _grad(wall, _shade(wall, 0.8)); d = ImageDraw.Draw(im)
    # fondo de papel curvo
    bc = (120, 190, 230) if not oscuro else (70, 60, 120)
    d.rectangle((260, 120, BW2 - 260, 1350), fill=bc); d.rectangle((240, 100, BW2 - 240, 130), fill=(70, 70, 80))
    d.pieslice((260, 1150, BW2 - 260, 1550), 0, 180, fill=_shade(bc, 0.9))
    # focos con paraguas a los lados
    for side in (0, 1):
        x = 130 if side == 0 else BW2 - 130
        d.line((x, 700, x, 1400), fill=(50, 50, 56), width=12)
        for a in (-0.4, 0, 0.4): d.line((x, 1400, x + 160 * math.sin(a), 1520), fill=(50, 50, 56), width=10)
        d.chord((x - 170, 440, x + 170, 780), 180, 360, fill=(250, 250, 252) if not oscuro else (200, 200, 210)); d.line((x, 610, x, 700), fill=(50, 50, 56), width=10)
        d.ellipse((x - 40, 680, x + 40, 740), fill=(80, 80, 90))
    # cámara en trípode delante a la derecha
    d.line((980, 1150, 920, 1600), fill=(40, 40, 46), width=12); d.line((980, 1150, 1040, 1600), fill=(40, 40, 46), width=12)
    d.rounded_rectangle((900, 1040, 1080, 1160), radius=16, fill=(30, 30, 36)); d.ellipse((950, 1060, 1030, 1140), fill=(80, 100, 140)); d.ellipse((970, 1080, 1010, 1120), fill=(20, 24, 36))
    floor = (180, 176, 170) if not oscuro else (36, 34, 44)
    d.rectangle((0, 1350, 260, BH2), fill=floor); d.rectangle((BW2 - 260, 1350, BW2, BH2), fill=floor)
    d.rectangle((260, 1350, BW2 - 260, BH2), fill=_shade(bc, 0.9))
    return im


def _fotoestudio_amb(im, T, ox, oy, oscuro=False):
    d = ImageDraw.Draw(im)
    if oscuro:   # haz de foco que barre despacio el fondo
        x = BW2 / 2 + 300 * math.sin(T * 0.6) - ox
        d.polygon([(x - 60, 80 - oy), (x + 60, 80 - oy), (x + 320, 1500 - oy), (x - 320, 1500 - oy)], fill=(255, 250, 220, 45))
    else:
        for k, x in enumerate((130, BW2 - 130)):
            _glow(im, x - ox, 620 - oy, 220, (255, 255, 240), int(60 + 20 * math.sin(T * 0.9 + k)), 50)
    for k in range(10):   # motas de polvo en la luz
        x = (k * 131 + T * 25) % (BW2 - 520) + 260 - ox; y = 300 + (k * 97 + T * 18 * (1 + k % 3)) % 900 - oy
        d.ellipse((x - 4, y - 4, x + 4, y + 4), fill=(255, 255, 255, 150))


# ---------------- 3. Puerto al atardecer (años esperando la segunda temporada) ----------------
def _puerto(noche=False):
    im = _sky((250, 150, 110), (255, 215, 160), 800) if not noche else _sky((12, 16, 44), (50, 50, 100), 800)
    d = ImageDraw.Draw(im); rnd = random.Random(47)
    if noche: _stars(d, rnd, 70, 700)
    sun = (255, 200, 120) if not noche else (240, 240, 220)
    d.ellipse((700, 560, 960, 820), fill=sun)
    sea = (70, 110, 170) if not noche else (20, 30, 70)
    d.rectangle((0, 760, BW2, 1250), fill=sea)
    for y in range(780, 1250, 40): d.line((0, y, BW2, y), fill=_shade(sea, 1.15), width=3)
    # faro lejano y montes
    d.polygon([(0, 760), (180, 640), (360, 760)], fill=_shade(sea, 0.7)); d.rectangle((150, 520, 190, 650), fill=(250, 250, 250)); d.rectangle((150, 560, 190, 590), fill=(220, 60, 60))
    # muelle de madera
    wood = (140, 96, 60) if not noche else (80, 56, 40)
    d.polygon([(-60, 1250), (BW2 + 60, 1250), (BW2 + 60, BH2), (-60, BH2)], fill=wood)
    for x in range(-60, BW2 + 60, 110): d.line((x, 1250, x + 30, BH2), fill=_shade(wood, 0.75), width=6)
    for x in (60, 420, 780, 1140): d.rectangle((x - 30, 1150, x + 30, 1290), fill=_shade(wood, 0.8)); d.ellipse((x - 30, 1135, x + 30, 1165), fill=_shade(wood, 1.1))
    # cuerda y bolardo
    d.ellipse((960, 1300, 1080, 1360), fill=(60, 60, 66)); d.rectangle((990, 1240, 1050, 1330), fill=(70, 70, 76))
    d.arc((700, 1240, 1020, 1420), 20, 160, fill=(220, 190, 140), width=10)
    # caja con "S2"
    d.rectangle((140, 1370, 400, 1560), fill=(180, 130, 80)); d.rectangle((140, 1370, 400, 1400), fill=(150, 104, 60))
    d.line((140, 1370, 400, 1560), fill=(150, 104, 60), width=8); d.line((400, 1370, 140, 1560), fill=(150, 104, 60), width=8)
    return im


def _puerto_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for k in range(3):   # gaviotas
        x = (k * 380 + T * 50) % (BW2 + 200) - 100 - ox; y = 300 + k * 90 + 20 * math.sin(T * 1.5 + k) - oy; f = 18 * math.sin(T * 4 + k)
        d.line([(x - 34, y - f), (x, y), (x + 34, y - f)], fill=(40, 40, 50, 255) if not noche else (220, 220, 230, 255), width=6)
    for k in range(8):   # brillos del agua que se mueven despacio
        x = 830 + 140 * math.sin(T * 0.5 + k * 1.3) - ox; y = 840 + k * 45 - oy
        d.line((x - 40, y, x + 40, y), fill=(255, 230, 180, int(120 + 60 * math.sin(T + k))) if not noche else (230, 230, 255, 120), width=5)
    if noche:   # haz del faro girando despacio
        a = T * 0.8; x, y = 170 - ox, 540 - oy
        d.polygon([(x, y), (x + 900 * math.cos(a), y + 200 * math.sin(a)), (x + 900 * math.cos(a + 0.2), y + 200 * math.sin(a + 0.2))], fill=(255, 250, 200, 50))


# ---------------- 4. Carpa de circo (ver cinco animes a la vez, como un malabarista) ----------------
def _circo(pista=False):
    im = _grad((40, 20, 60), (90, 40, 80)) if not pista else _grad((14, 8, 24), (40, 20, 44))
    d = ImageDraw.Draw(im)
    # lona a rayas que sube al centro
    cols = [(220, 50, 60), (250, 245, 235)] if not pista else [(140, 30, 40), (170, 160, 150)]
    for i in range(14):
        x0 = -200 + i * 130; x1 = x0 + 130
        d.polygon([(x0, 900), (x1, 900), (BW2 // 2 + (x1 - BW2 // 2) * 0.08, 0), (BW2 // 2 + (x0 - BW2 // 2) * 0.08, 0)], fill=cols[i % 2])
    for x in range(-40, BW2 + 60, 90): d.pieslice((x, 860, x + 90, 940), 0, 180, fill=(250, 200, 70))   # flecos dorados
    # gradas al fondo
    for r in range(4):
        y = 950 + r * 70; d.rectangle((0, y, BW2, y + 60), fill=(120 - r * 10, 40, 60))
        for x in range(20 + (r % 2) * 40, BW2, 80): d.ellipse((x, y - 26, x + 44, y + 18), fill=(70 - r * 8, 50, 80))
    # pista circular
    d.ellipse((-200, 1230, BW2 + 200, BH2 + 260), fill=(200, 60, 60)); d.ellipse((-140, 1270, BW2 + 140, BH2 + 220), fill=(210, 180, 130) if not pista else (150, 125, 90))
    for x in range(0, BW2, 40): d.ellipse((x, 1240, x + 14, 1254), fill=(250, 210, 80))
    # taburetes y aro
    d.rectangle((80, 1400, 200, 1440), fill=(70, 120, 200)); d.polygon([(100, 1440), (180, 1440), (170, 1560), (110, 1560)], fill=(250, 210, 80))
    d.ellipse((1030, 1300, 1230, 1500), outline=(250, 210, 80), width=16)
    return im


def _circo_amb(im, T, ox, oy, pista=False):
    d = ImageDraw.Draw(im)
    if pista:   # cañón de luz central que respira despacio
        a = int(55 + 20 * math.sin(T * 1.1)); x = BW2 / 2 - ox
        d.polygon([(x - 50, -oy), (x + 50, -oy), (x + 360, 1700 - oy), (x - 360, 1700 - oy)], fill=(255, 250, 210, a))
    else:
        for k, x0 in enumerate((200, BW2 - 200)):   # dos focos que se cruzan despacio
            ang = math.sin(T * 0.7 + k * 2) * 0.35; x1 = x0 + 900 * math.sin(ang) * (1 if k == 0 else -1)
            d.polygon([(x0 - 20 - ox, 0 - oy), (x0 + 20 - ox, 0 - oy), (x1 + 220 - ox, 1600 - oy), (x1 - 220 - ox, 1600 - oy)], fill=(255, 240, 180, 40))
    for k in range(18):   # banderines que se mecen
        x = k * 80 - ox; y = 120 + 40 * math.sin(k * 0.5) + 6 * math.sin(T * 1.5 + k) - oy
        d.polygon([(x, y), (x + 60, y), (x + 30, y + 60)], fill=[(250, 210, 80), (80, 160, 240), (120, 210, 120)][k % 3] + (255,))


NUEVOS10 = {
    "comedor": (lambda: _comedor(False), lambda im, T, ox, oy: _comedor_amb(im, T, ox, oy, False)),
    "comedor_velas": (lambda: _comedor(True), lambda im, T, ox, oy: _comedor_amb(im, T, ox, oy, True)),
    "fotoestudio": (lambda: _fotoestudio(False), lambda im, T, ox, oy: _fotoestudio_amb(im, T, ox, oy, False)),
    "fotoestudio_oscuro": (lambda: _fotoestudio(True), lambda im, T, ox, oy: _fotoestudio_amb(im, T, ox, oy, True)),
    "puerto": (lambda: _puerto(False), lambda im, T, ox, oy: _puerto_amb(im, T, ox, oy, False)),
    "puerto_noche": (lambda: _puerto(True), lambda im, T, ox, oy: _puerto_amb(im, T, ox, oy, True)),
    "circo": (lambda: _circo(False), lambda im, T, ox, oy: _circo_amb(im, T, ox, oy, False)),
    "circo_pista": (lambda: _circo(True), lambda im, T, ox, oy: _circo_amb(im, T, ox, oy, True)),
}


def instalar10():
    import escenarios9 as EC9
    EC9.instalar9(); EC.SCEN.update(NUEVOS10); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios10.py salida.jpg
    import sys
    instalar10(); names = list(NUEVOS10); cols = 4; tw, th = 270, 480
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
