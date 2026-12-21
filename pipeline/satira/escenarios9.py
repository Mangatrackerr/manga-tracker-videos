# Escenarios del lote 2026-12-21e: 4 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar9() (registra también los de escenarios3–8). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos.
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Pasillo de instituto con taquillas (el secundario que merecía su serie) ----------------
def _taquillas(tarde=False):
    wall = (230, 226, 210) if not tarde else (240, 190, 150)
    im = _grad(wall, _shade(wall, 0.85)); d = ImageDraw.Draw(im); rnd = random.Random(91)
    # ventanas altas al fondo
    for x in range(40, BW2, 300):
        sky = _grad((150, 200, 245), (220, 235, 250), h=260, w=220) if not tarde else _grad((250, 150, 100), (255, 210, 150), h=260, w=220)
        im.paste(sky, (x, 120)); d = ImageDraw.Draw(im)
        d.rectangle((x - 8, 112, x + 228, 128), fill=(250, 250, 250)); d.rectangle((x - 8, 380, x + 228, 396), fill=(250, 250, 250))
        d.rectangle((x + 104, 120, x + 116, 380), fill=(250, 250, 250))
    # fila de taquillas
    lc = [(70, 120, 190), (60, 150, 130), (200, 90, 80)]
    for i, x in enumerate(range(-20, BW2, 150)):
        c = lc[(i // 3) % 3] if not tarde else _shade(lc[(i // 3) % 3], 0.85)
        d.rectangle((x, 470, x + 140, 1250), fill=c); d.rectangle((x, 470, x + 140, 480), fill=_shade(c, 1.2))
        for y in (520, 545, 570): d.rounded_rectangle((x + 30, y, x + 110, y + 10), radius=5, fill=_shade(c, 0.65))
        d.rounded_rectangle((x + 112, 820, x + 126, 900), radius=6, fill=(210, 210, 215))
        d.line((x + 140, 470, x + 140, 1250), fill=_shade(c, 0.6), width=6)
    # tablón de anuncios con papelitos
    d.rectangle((420, 230, 780, 420), fill=(180, 130, 80)); d.rectangle((432, 242, 768, 408), fill=(200, 160, 110))
    for _ in range(7):
        x, y = rnd.uniform(445, 700), rnd.uniform(255, 340); d.rectangle((x, y, x + 60, y + 60), fill=rnd.choice([(255, 250, 180), (250, 200, 220), (200, 230, 250), (250, 250, 250)]))
    floor = (190, 180, 170) if not tarde else (200, 160, 130)
    d.rectangle((0, 1250, BW2, BH2), fill=floor)
    for y in range(1250, BH2, 120):
        for x in range(0 if (y // 120) % 2 else 60, BW2, 120): d.rectangle((x, y, x + 60, y + 60), fill=_shade(floor, 0.92))
    return im


def _taquillas_amb(im, T, ox, oy, tarde=False):
    d = ImageDraw.Draw(im)
    if tarde:   # rayos de sol de tarde que cruzan el pasillo
        a = int(40 + 15 * math.sin(T * 0.6))
        for x in range(40, BW2, 300):
            d.polygon([(x - ox, 380 - oy), (x + 220 - ox, 380 - oy), (x + 520 - ox, 1600 - oy), (x + 220 - ox, 1600 - oy)], fill=(255, 220, 160, a))
    for k in range(6):   # hojas de papel que flotan despacio por el pasillo
        x = (k * 230 + T * 60) % (BW2 + 200) - 100 - ox; y = 1000 + 120 * math.sin(T * 0.8 + k * 1.7) - oy; r = math.radians(30 * math.sin(T + k))
        pts = [(x + 30 * math.cos(r + a) - 0, y + 22 * math.sin(r + a)) for a in (0.6, 2.5, 3.8, 5.7)]
        d.polygon(pts, fill=(255, 255, 255, 200))


# ---------------- 2. Cabaña con chimenea (una lista para cada estado de ánimo) ----------------
def _cabana(noche=False):
    wood = (150, 96, 60) if not noche else (90, 56, 40)
    im = _grad(wood, _shade(wood, 0.8)); d = ImageDraw.Draw(im); rnd = random.Random(35)
    for y in range(0, 1250, 70): d.line((0, y, BW2, y), fill=_shade(wood, 0.75), width=6)   # troncos de la pared
    # ventana con nieve
    sky = _grad((150, 180, 220), (230, 240, 250), h=420, w=380) if not noche else _grad((10, 14, 40), (40, 40, 90), h=420, w=380)
    im.paste(sky, (760, 220)); d = ImageDraw.Draw(im)
    d.polygon([(760, 560), (900, 520), (1000, 545), (1140, 500), (1140, 640), (760, 640)], fill=(250, 250, 255))
    for x0 in (820, 980): d.polygon([(x0, 560), (x0 + 50, 440), (x0 + 100, 560)], fill=(40, 90, 70) if not noche else (20, 50, 40))
    d.rectangle((748, 208, 1152, 228), fill=(110, 70, 40)); d.rectangle((748, 632, 1152, 652), fill=(110, 70, 40))
    d.rectangle((748, 208, 768, 652), fill=(110, 70, 40)); d.rectangle((1132, 208, 1152, 652), fill=(110, 70, 40)); d.rectangle((940, 208, 960, 652), fill=(110, 70, 40))
    # chimenea de piedra a la izquierda
    for row in range(14):
        for col in range(5):
            x = 60 + col * 100 + (50 if row % 2 else 0); y = 300 + row * 68
            if x > 520: continue
            d.rounded_rectangle((x, y, x + 92, y + 60), radius=14, fill=rnd.choice([(150, 140, 130), (130, 122, 116), (170, 160, 150)]))
    d.rounded_rectangle((140, 840, 460, 1250), radius=30, fill=(30, 22, 20))
    d.rectangle((40, 800, 580, 840), fill=(110, 70, 40))
    for x in (90, 200, 420): d.rectangle((x, 730, x + 40, 800), fill=rnd.choice([(220, 80, 80), (80, 130, 220), (240, 200, 80)]))   # tomos en la repisa
    d.rectangle((210, 1180, 400, 1220), fill=(100, 60, 30)); d.rectangle((230, 1150, 380, 1185), fill=(120, 74, 40))   # leños
    floor = (170, 120, 80) if not noche else (100, 70, 50)
    d.rectangle((0, 1250, BW2, BH2), fill=floor)
    for y in range(1250, BH2, 80): d.line((0, y, BW2, y), fill=_shade(floor, 0.8), width=4)
    d.ellipse((560, 1500, 1180, 1760), fill=(170, 50, 60) if not noche else (110, 36, 46))   # alfombra
    d.ellipse((610, 1530, 1130, 1730), outline=(240, 200, 120), width=8)
    return im


def _cabana_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for k in range(5):   # llamas que bailan despacio
        x = 230 + k * 35 - ox; h = 120 + 40 * math.sin(T * 2.2 + k * 1.3)
        c = [(255, 140, 40), (255, 200, 70), (255, 110, 30)][k % 3]
        d.polygon([(x - 30, 1160 - oy), (x + 30, 1160 - oy), (x + 8 * math.sin(T * 3 + k), 1160 - h - oy)], fill=c + (230,))
    _glow(im, 300 - ox, 1080 - oy, 280, (255, 160, 70), int((80 if not noche else 120) + 25 * math.sin(T * 1.4)), 60)
    for k in range(14):   # nieve cayendo tras la ventana
        x = 770 + (k * 53 + 25 * math.sin(T + k)) % 360 - ox; y = 230 + (k * 71 + T * 70) % 400 - oy
        d.ellipse((x - 5, y - 5, x + 5, y + 5), fill=(255, 255, 255, 220))


# ---------------- 3. Laboratorio (borrar un anime de tu memoria para verlo otra vez) ----------------
def _laboratorio(noche=False):
    wall = (210, 225, 235) if not noche else (30, 40, 60)
    im = _grad(wall, _shade(wall, 0.85)); d = ImageDraw.Draw(im); rnd = random.Random(73)
    for x in range(0, BW2, 160): d.line((x, 0, x, 1250), fill=_shade(wall, 0.93), width=4)   # paneles
    # máquina grande al fondo con casco
    mc = (120, 140, 160) if not noche else (70, 84, 110)
    d.rounded_rectangle((640, 300, 1120, 1150), radius=40, fill=mc); d.rounded_rectangle((680, 340, 1080, 640), radius=20, fill=(20, 30, 40))
    for i in range(3):
        for j in range(4): d.ellipse((700 + j * 95, 700 + i * 110, 760 + j * 95, 760 + i * 110), fill=[(240, 80, 80), (90, 220, 120), (250, 210, 70), (90, 160, 250)][(i + j) % 4])
    d.line([(880, 300), (880, 220), (600, 160), (420, 240)], fill=(60, 60, 70), width=18, joint="curve")   # cable al casco
    d.chord((300, 180, 540, 400), 180, 360, fill=(200, 200, 210)); d.rectangle((300, 285, 540, 310), fill=(160, 160, 170))
    for i in range(4): d.ellipse((320 + i * 55, 220, 350 + i * 55, 250), fill=(120, 200, 255))
    # mesa con matraces a la izquierda
    d.rectangle((0, 1000, 560, 1040), fill=(240, 240, 245)); d.rectangle((30, 1040, 60, 1250), fill=(180, 180, 190)); d.rectangle((500, 1040, 530, 1250), fill=(180, 180, 190))
    for i, (x, c) in enumerate(((80, (120, 230, 160)), (230, (230, 120, 200)), (390, (120, 180, 250)))):
        d.rectangle((x + 30, 860, x + 60, 920), fill=(220, 235, 245)); d.polygon([(x + 30, 920), (x + 60, 920), (x + 100, 1000), (x - 10, 1000)], fill=(220, 235, 245))
        d.polygon([(x + 12, 960), (x + 78, 960), (x + 100, 1000), (x - 10, 1000)], fill=c)
    floor = (180, 190, 200) if not noche else (40, 46, 64)
    d.rectangle((0, 1250, BW2, BH2), fill=floor)
    for y in range(1250, BH2, 130):
        for x in range(0, BW2, 130): d.rectangle((x + 3, y + 3, x + 127, y + 127), outline=_shade(floor, 0.85), width=4)
    return im


def _laboratorio_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for k in range(3):   # burbujas que suben en los matraces
        for j in range(3):
            v = (T * 0.6 + j / 3 + k * 0.2) % 1; x = 125 + k * 155 + 18 * math.sin(T * 2 + j) - ox; y = 990 - 140 * v - oy
            d.ellipse((x - 8, y - 8, x + 8, y + 8), outline=(255, 255, 255, int(220 * (1 - v))), width=3)
    for i in range(5):   # onda en la pantalla de la máquina
        pts = [(690 + s * 8 - ox, 490 + 60 * math.sin(s * 0.18 + T * 2 + i) * (0.4 + 0.15 * i) - oy) for s in range(48)]
        d.line(pts, fill=(90, 230, 150, 120 + 25 * i), width=4)
    if noche:   # luz de alarma que gira despacio
        a = T * 1.2; x, y = 880 - ox, 260 - oy
        d.polygon([(x, y), (x + 900 * math.cos(a), y + 900 * math.sin(a)), (x + 900 * math.cos(a + 0.35), y + 900 * math.sin(a + 0.35))], fill=(255, 80, 80, 50))
        d.ellipse((x - 26, y - 26, x + 26, y + 26), fill=(255, 90, 90, 255))


# ---------------- 4. Fuerte de mantas (ese manhwa que lees en secreto) ----------------
def _fuerte(luz=False):
    wall = (60, 50, 90) if not luz else (200, 170, 200)
    im = _grad(wall, _shade(wall, 0.75)); d = ImageDraw.Draw(im); rnd = random.Random(58)
    # manta-techo con pliegues
    cl = (230, 120, 140) if not luz else (250, 160, 170)
    d.polygon([(-60, 120), (BW2 + 60, 120), (BW2 + 60, 360), (BW2 // 2, 520), (-60, 360)], fill=cl)
    for x in range(0, BW2, 140): d.line((x, 120, BW2 // 2 + (x - BW2 // 2) * 0.3, 500), fill=_shade(cl, 0.8), width=8)
    for x in range(-20, BW2, 70): d.rectangle((x, 120, x + 35, 150), fill=(250, 240, 220))   # flecos
    # paredes de manta a los lados
    for side in (0, 1):
        c = (110, 150, 220) if side == 0 else (240, 200, 100)
        if luz: c = _shade(c, 1.1)
        pts = [(-60, 300), (220, 420), (260, 1300), (-60, 1300)] if side == 0 else [(BW2 + 60, 300), (BW2 - 220, 420), (BW2 - 260, 1300), (BW2 + 60, 1300)]
        d.polygon(pts, fill=c)
        for j in range(6):
            yy = 450 + j * 140; x0 = 0 if side == 0 else BW2; d.line((x0, yy, (240 if side == 0 else BW2 - 240), yy + 40), fill=_shade(c, 0.8), width=6)
    # cojines y colchón
    d.rounded_rectangle((-40, 1220, BW2 + 40, BH2), radius=40, fill=(196, 186, 222) if not luz else (224, 214, 236))
    for x, c in ((260, (250, 200, 90)), (480, (140, 200, 180)), (780, (200, 140, 220))):
        d.rounded_rectangle((x, 1120, x + 200, 1260), radius=50, fill=c)
    # pila de tomos y linterna
    for i in range(5): d.rectangle((900, 1180 - i * 40, 1060, 1215 - i * 40), fill=rnd.choice([(220, 80, 80), (80, 130, 220), (240, 200, 80), (120, 190, 120)]))
    d.rounded_rectangle((120, 1190, 200, 1240), radius=10, fill=(60, 60, 70)); d.polygon([(200, 1190), (240, 1175), (240, 1255), (200, 1240)], fill=(80, 80, 90))
    return im


def _fuerte_amb(im, T, ox, oy, luz=False):
    d = ImageDraw.Draw(im)
    pts = [(x, 380 + 70 * math.sin(x / 210)) for x in range(-40, BW2 + 80, 20)]
    d.line([(x - ox, y - oy) for x, y in pts], fill=(70, 60, 60, 255), width=4)
    for i, x in enumerate(range(0, BW2 + 40, 75)):   # guirnalda de lucecitas con pulso lento
        y = 380 + 70 * math.sin(x / 210) + 16; al = int(150 + 90 * math.sin(T * 1.1 + i * 0.8))
        c = [(255, 220, 120), (255, 160, 200), (160, 220, 255)][i % 3]
        _glow(im, x - ox, y - oy, 26, c, al // 3, 10) if i % 3 == 0 else None
        d.ellipse((x - 10 - ox, y - 10 - oy, x + 10 - ox, y + 10 - oy), fill=c + (al,))
    if not luz:   # haz de la linterna que se mueve un poco
        a = -0.15 + 0.08 * math.sin(T * 0.7); x, y = 240 - ox, 1215 - oy
        d.polygon([(x, y - 30), (x + 900 * math.cos(a - 0.12), y + 900 * math.sin(a - 0.12)), (x + 900 * math.cos(a + 0.12), y + 900 * math.sin(a + 0.12)), (x, y + 30)], fill=(255, 250, 200, 45))


NUEVOS9 = {
    "taquillas": (lambda: _taquillas(False), lambda im, T, ox, oy: _taquillas_amb(im, T, ox, oy, False)),
    "taquillas_tarde": (lambda: _taquillas(True), lambda im, T, ox, oy: _taquillas_amb(im, T, ox, oy, True)),
    "cabana": (lambda: _cabana(False), lambda im, T, ox, oy: _cabana_amb(im, T, ox, oy, False)),
    "cabana_noche": (lambda: _cabana(True), lambda im, T, ox, oy: _cabana_amb(im, T, ox, oy, True)),
    "laboratorio": (lambda: _laboratorio(False), lambda im, T, ox, oy: _laboratorio_amb(im, T, ox, oy, False)),
    "laboratorio_noche": (lambda: _laboratorio(True), lambda im, T, ox, oy: _laboratorio_amb(im, T, ox, oy, True)),
    "fuerte": (lambda: _fuerte(False), lambda im, T, ox, oy: _fuerte_amb(im, T, ox, oy, False)),
    "fuerte_luz": (lambda: _fuerte(True), lambda im, T, ox, oy: _fuerte_amb(im, T, ox, oy, True)),
}


def instalar9():
    import escenarios8 as EC8
    EC8.instalar8(); EC.SCEN.update(NUEVOS9); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios9.py salida.jpg
    import sys
    instalar9(); names = list(NUEVOS9); cols = 4; tw, th = 270, 480
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
