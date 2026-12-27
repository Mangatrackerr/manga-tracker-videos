# Escenarios del lote 2026-12-27h: 4 sitios nuevos (uno por vídeo) + una variante de cada uno.
# Se registran en escenarios.SCEN con instalar12() (registra también los de escenarios3–11). Todo dibujado aquí: sin imágenes, logos ni marcas.
# Nada de destellos rápidos: lo que brilla lo hace con pulsos lentos (en la mansión no hay relámpagos, solo velas que respiran).
import math, random
from PIL import Image, ImageDraw, ImageFilter
import escenarios as EC
from escenarios import BW2, BH2, _grad, _shade
from escenarios3 import _sky, _glow, _stars


# ---------------- 1. Interior de autobús (veíais el anime a la par con un amigo) ----------------
def _bus(noche=False):
    wall = (220, 225, 230) if not noche else (60, 64, 80)
    im = _grad(wall, _shade(wall, 0.85)); d = ImageDraw.Draw(im)
    # techo con barra de agarre y asideros
    d.rectangle((0, 0, BW2, 140), fill=_shade(wall, 0.9)); d.rectangle((0, 200, BW2, 214), fill=(180, 186, 196) if not noche else (110, 114, 130))
    for x in range(80, BW2, 200):
        d.line((x, 214, x, 290), fill=(150, 156, 166), width=6); d.ellipse((x - 26, 288, x + 26, 340), outline=(240, 200, 60) if not noche else (170, 140, 50), width=9)
    # ventanillas (el paisaje se pinta en el ambiente para que corra)
    for x0 in (40, 640):
        d.rounded_rectangle((x0, 380, x0 + 540, 860), radius=40, fill=(20, 24, 30)); d.rounded_rectangle((x0 + 16, 396, x0 + 524, 844), radius=30, fill=(0, 0, 0, 0))
    # asientos de dos plazas (respaldos azules con dibujo)
    seat = (60, 90, 170) if not noche else (40, 56, 110)
    for x0 in (60, 660):
        for k in range(2):
            sx = x0 + k * 260; d.rounded_rectangle((sx, 940, sx + 230, 1300), radius=40, fill=seat)
            d.rounded_rectangle((sx + 20, 960, sx + 210, 1010), radius=20, fill=_shade(seat, 1.25))
            for j in range(4): d.line((sx + 30, 1050 + j * 55, sx + 200, 1030 + j * 55), fill=_shade(seat, 0.8), width=6)
    # suelo con pasillo antideslizante
    d.rectangle((0, 1300, BW2, BH2), fill=(90, 92, 100) if not noche else (40, 42, 50))
    for y in range(1320, BH2, 40):
        for x in range(0, BW2, 60): d.ellipse((x + (20 if (y // 40) % 2 else 0), y, x + 14 + (20 if (y // 40) % 2 else 0), y + 8), fill=(110, 112, 122) if not noche else (54, 56, 66))
    d.rectangle((0, 1290, BW2, 1306), fill=(240, 200, 60))
    # pulsador rojo de parada
    d.rectangle((600, 900, 640, 990), fill=(200, 200, 205)); d.ellipse((598, 910, 642, 950), fill=(220, 50, 50))
    return im


def _bus_amb(im, T, ox, oy, noche=False):
    d = ImageDraw.Draw(im)
    for x0 in (40, 640):   # paisaje que pasa despacio por las ventanillas
        win = Image.new("RGBA", (508, 448), (150, 200, 240, 255) if not noche else (14, 18, 44, 255)); dw = ImageDraw.Draw(win)
        rnd = random.Random(7)
        for k in range(16):
            bx = (k * 120 - T * 140) % 1900 - 200 - x0; h = rnd.randint(120, 330)
            c = (120, 140, 170) if not noche else (34, 40, 70); dw.rectangle((bx, 448 - h, bx + 100, 448), fill=c)
            if noche:
                for wy in range(448 - h + 20, 440, 46): dw.rectangle((bx + 18, wy, bx + 34, wy + 18), fill=(250, 220, 130)); dw.rectangle((bx + 62, wy, bx + 78, wy + 18), fill=(250, 220, 130))
        if noche:   # farolas que pasan (luz suave, sin parpadeo)
            for k in range(3):
                fx = (k * 600 - T * 260) % 1800 - 300 - x0; dw.line((fx, 448, fx, 80), fill=(60, 60, 80), width=8)
                g = Image.new("RGBA", win.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse((fx - 70, 20, fx + 70, 160), fill=(255, 220, 150, 120)); win.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
        mk = Image.new("L", win.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, 508, 448), radius=30, fill=255)
        im.paste(win, (x0 + 16 - ox, 396 - oy), mk)
    sway = 6 * math.sin(T * 1.6)   # asideros que se balancean
    for x in range(80, BW2, 200):
        d.ellipse((x - 26 + sway - ox, 288 - oy, x + 26 + sway - ox, 340 - oy), outline=(240, 200, 60, 255) if not noche else (170, 140, 50, 255), width=9)


# ---------------- 2. Cascada en la montaña (el mejor arco de entrenamiento) ----------------
def _cascada(niebla=False):
    im = _sky((120, 190, 240), (210, 235, 250), 900) if not niebla else _sky((150, 160, 175), (205, 210, 220), 900)
    d = ImageDraw.Draw(im); rnd = random.Random(41)
    # montañas del fondo
    for k, c in enumerate(((120, 150, 180), (90, 130, 110))):
        if niebla: c = _shade(c, 1.15)
        pts = [(0, 900)] + [(x, 520 + 120 * k - 160 * abs(math.sin(x / (260 + 90 * k) + k))) for x in range(0, BW2 + 40, 40)] + [(BW2, 900)]
        d.polygon(pts, fill=c)
    # paredes de roca a los lados de la cascada
    rock = (110, 100, 95) if not niebla else (130, 126, 125)
    d.polygon([(0, 300), (430, 260), (470, 1300), (0, 1300)], fill=rock); d.polygon([(BW2, 320), (800, 280), (760, 1300), (BW2, 1300)], fill=_shade(rock, 0.9))
    for _ in range(30):
        x, y = rnd.choice((rnd.uniform(20, 400), rnd.uniform(810, BW2 - 20))), rnd.uniform(320, 1250); r = rnd.uniform(20, 60)
        d.ellipse((x - r, y - r * 0.6, x + r, y + r * 0.6), fill=_shade(rock, rnd.uniform(0.75, 1.15)))
    for x in (60, 200, 1000, 1150):   # pinos en lo alto
        d.polygon([(x, 150), (x - 60, 320), (x + 60, 320)], fill=(40, 100, 70)); d.polygon([(x, 220), (x - 70, 380), (x + 70, 380)], fill=(36, 90, 62))
    # agua de la cascada (base) y poza
    d.rectangle((0, 1280, BW2, 1420), fill=_shade(rock, 0.8))
    d.rectangle((450, 260, 790, 1300), fill=(170, 215, 240) if not niebla else (190, 210, 225))
    d.ellipse((260, 1220, 980, 1480), fill=(70, 150, 200) if not niebla else (110, 150, 180))
    # orilla con piedras planas
    d.rectangle((0, 1400, BW2, BH2), fill=(120, 110, 90) if not niebla else (130, 126, 116))
    for x in range(-20, BW2, 150): d.ellipse((x, 1380 + 20 * (x // 150 % 2), x + 170, 1450 + 20 * (x // 150 % 2)), fill=(150, 145, 135))
    return im


def _cascada_amb(im, T, ox, oy, niebla=False):
    d = ImageDraw.Draw(im)
    for k in range(22):   # chorros de agua que caen
        x = 460 + k * 15 - ox; v = (T * 0.9 + k * 0.137) % 1; y = 260 + 1000 * v - oy
        d.line((x, y, x, y + 140), fill=(255, 255, 255, 170), width=5)
    for k in range(10):   # espuma en la poza
        a = T * 0.8 + k; x = 620 + 260 * math.cos(a * 0.5 + k) - ox; y = 1330 + 40 * math.sin(a) - oy; r = 30 + 10 * math.sin(T * 2 + k)
        d.ellipse((x - r, y - r * 0.5, x + r, y + r * 0.5), fill=(255, 255, 255, 150))
    _glow(im, 620 - ox, 1300 - oy, 330, (255, 255, 255), 60 if not niebla else 90, 60)
    if niebla:   # bancos de niebla que pasan despacio
        for k in range(3):
            x = (T * 30 + k * 500) % (BW2 + 600) - 300 - ox; y = 700 + k * 250 - oy; _glow(im, x, y, 300, (235, 238, 245), 90, 70)


# ---------------- 3. Puente sobre el río (el rival que acaba siendo amigo) ----------------
def _puente(atardecer=False):
    im = _sky((110, 180, 240), (220, 240, 250), 1000) if not atardecer else _sky((80, 50, 120), (250, 150, 90), 1000)
    d = ImageDraw.Draw(im); rnd = random.Random(53)
    if atardecer: d.ellipse((760, 640, 1000, 880), fill=(255, 200, 120))
    # ciudad lejana al otro lado del río
    for x in range(0, BW2, 70):
        h = rnd.randint(80, 260); c = (140, 160, 190) if not atardecer else (110, 70, 110); d.rectangle((x, 1000 - h, x + 60, 1000), fill=c)
    # río
    d.rectangle((0, 1000, BW2, 1350), fill=(70, 140, 200) if not atardecer else (180, 110, 110))
    # tablero del puente (vista lateral) con barandilla roja
    deck = (190, 70, 60) if not atardecer else (150, 50, 50)
    d.rectangle((-40, 1300, BW2 + 40, 1360), fill=deck); d.rectangle((-40, 1360, BW2 + 40, 1400), fill=_shade(deck, 0.7))
    d.rectangle((-40, 1180, BW2 + 40, 1200), fill=deck)
    for x in range(-20, BW2 + 40, 110): d.rectangle((x, 1180, x + 18, 1300), fill=deck)
    d.rectangle((0, 1400, BW2, 1540), fill=(50, 100, 150) if not atardecer else (130, 80, 90))   # río bajo el puente, en sombra
    # pilares y suelo de madera del puente (primer plano)
    for x in (160, 1060): d.rectangle((x - 40, 1400, x + 40, BH2), fill=(120, 110, 110) if not atardecer else (80, 60, 70))
    d.rectangle((0, 1540, BW2, BH2), fill=(150, 110, 70) if not atardecer else (110, 80, 60))
    for x in range(0, BW2, 90): d.line((x, 1540, x, BH2), fill=(120, 86, 54) if not atardecer else (84, 60, 44), width=5)
    return im


def _puente_amb(im, T, ox, oy, atardecer=False):
    d = ImageDraw.Draw(im)
    for k in range(14):   # reflejos del río que corren
        x = (k * 97 + T * 60) % BW2 - ox; y = 1030 + (k * 53) % 260 - oy
        d.line((x, y, x + 70, y), fill=(255, 255, 255, 120) if not atardecer else (255, 220, 160, 140), width=5)
    for k in range(3):   # pájaros
        x = (T * 70 + k * 330) % (BW2 + 200) - 100 - ox; y = 300 + 60 * k + 20 * math.sin(T * 2 + k) - oy; f = 18 * math.sin(T * 5 + k)
        d.line((x - 26, y - f, x, y, x + 26, y - f), fill=(40, 40, 60, 255), width=5)
    for k in range(4):   # hojas que vuelan con el viento
        v = (T * 0.25 + k / 4) % 1; x = BW2 * v - ox; y = 600 + 300 * math.sin(v * 6 + k) - oy
        d.ellipse((x - 12, y - 6, x + 12, y + 6), fill=(230, 140, 60, 220) if atardecer else (120, 190, 90, 220))


# ---------------- 4. Mansión encantada (¿qué anime te dio miedo de verdad?) ----------------
def _mansion(tormenta=False):
    wall = (70, 50, 70) if not tormenta else (34, 30, 50)
    im = _grad(wall, _shade(wall, 0.6)); d = ImageDraw.Draw(im); rnd = random.Random(67)
    # papel pintado con rombos
    for y in range(0, 1200, 90):
        for x in range(0, BW2, 90): d.polygon([(x + 45, y), (x + 90, y + 45), (x + 45, y + 90), (x, y + 45)], outline=_shade(wall, 1.25))
    # ventana alta con luna detrás
    d.rounded_rectangle((470, 200, 750, 700), radius=140, fill=(20, 24, 50) if not tormenta else (12, 14, 30))
    d.ellipse((560, 290, 680, 410), fill=(240, 235, 210) if not tormenta else (160, 165, 180))
    d.line((610, 200, 610, 700), fill=(40, 30, 40), width=12); d.line((470, 470, 750, 470), fill=(40, 30, 40), width=12)
    # retratos torcidos
    for x, y, rot in ((120, 330, 5), (930, 360, -6)):
        fr = Image.new("RGBA", (220, 290), (0, 0, 0, 0)); df = ImageDraw.Draw(fr)
        df.rectangle((0, 0, 220, 290), fill=(160, 120, 50)); df.rectangle((20, 20, 200, 270), fill=(60, 50, 60))
        df.ellipse((70, 60, 150, 150), fill=(120, 100, 100)); df.rounded_rectangle((50, 150, 170, 270), radius=40, fill=(40, 34, 44))
        df.ellipse((88, 92, 102, 106), fill=(250, 240, 200)); df.ellipse((118, 92, 132, 106), fill=(250, 240, 200))
        fr = fr.rotate(rot, expand=True, resample=Image.BICUBIC); im.alpha_composite(fr, (x - fr.width // 2 + 110, y - fr.height // 2 + 140))
    # escalera y alfombra
    d.rectangle((0, 1200, BW2, BH2), fill=(50, 36, 40) if not tormenta else (26, 20, 26))
    for k in range(6): d.rectangle((300 + k * 30, 1200 - k * 60, 900 - k * 30, 1260 - k * 60), fill=(90, 60, 50) if not tormenta else (54, 40, 40))
    d.polygon([(470, 1260), (750, 1260), (900, BH2), (320, BH2)], fill=(140, 30, 40) if not tormenta else (90, 20, 30))
    # telarañas en las esquinas
    for cx, sgn in ((0, 1), (BW2, -1)):
        for k in range(5): d.line((cx, 0, cx + sgn * 260 * math.cos(k * 0.35), 260 * math.sin(k * 0.35) + 10), fill=(220, 220, 230), width=2)
        for r in (80, 150, 220): d.arc((cx - r, -r, cx + r, r), 0 if sgn > 0 else 90, 90 if sgn > 0 else 180, fill=(220, 220, 230), width=2)
    # mesitas con candelabros (las llamas van en el ambiente)
    for x in (140, 1060):
        d.rectangle((x - 70, 1110, x + 70, 1130), fill=(90, 60, 40)); d.rectangle((x - 10, 1130, x + 10, 1300), fill=(90, 60, 40))
        d.rectangle((x - 6, 980, x + 6, 1110), fill=(200, 170, 80)); d.rectangle((x - 50, 1040, x + 50, 1050), fill=(200, 170, 80))
        for dx in (-45, 0, 45): d.rectangle((x + dx - 8, 990 - (20 if dx == 0 else 0), x + dx + 8, 1045), fill=(245, 240, 225))
    return im


def _mansion_amb(im, T, ox, oy, tormenta=False):
    d = ImageDraw.Draw(im)
    for x in (140, 1060):   # llamas de vela que respiran (lento)
        for dx in (-45, 0, 45):
            fx = x + dx - ox; fy = 975 - (20 if dx == 0 else 0) - oy; s = 1 + 0.12 * math.sin(T * 3 + dx)
            d.ellipse((fx - 9 * s, fy - 26 * s, fx + 9 * s, fy + 6), fill=(255, 190, 70, 255))
        _glow(im, x - ox, 960 - oy, 170, (255, 180, 80), int(70 + 15 * math.sin(T * 1.3 + x)), 50)
    for k in range(4):   # niebla rasante
        x = (T * 35 + k * 420) % (BW2 + 600) - 300 - ox; _glow(im, x, 1720 - oy, 260, (200, 200, 230), 60 if not tormenta else 80, 60)
    if tormenta:   # lluvia en la ventana (sin relámpagos)
        for k in range(18):
            x = 480 + (k * 53) % 260 - ox; v = (T * 1.3 + k * 0.17) % 1; y = 220 + 460 * v - oy; d.line((x, y, x - 6, y + 30), fill=(170, 180, 220, 200), width=3)
    else:   # murciélago que cruza la luna de vez en cuando
        v = (T * 0.18) % 1; x = 400 + 500 * v - ox; y = 360 + 40 * math.sin(v * 9) - oy; f = 20 * math.sin(T * 9)
        d.polygon([(x, y), (x - 40, y - 10 - f), (x - 20, y + 10)], fill=(20, 16, 24, 255)); d.polygon([(x, y), (x + 40, y - 10 - f), (x + 20, y + 10)], fill=(20, 16, 24, 255))


NUEVOS12 = {
    "bus": (lambda: _bus(False), lambda im, T, ox, oy: _bus_amb(im, T, ox, oy, False)),
    "bus_noche": (lambda: _bus(True), lambda im, T, ox, oy: _bus_amb(im, T, ox, oy, True)),
    "cascada": (lambda: _cascada(False), lambda im, T, ox, oy: _cascada_amb(im, T, ox, oy, False)),
    "cascada_niebla": (lambda: _cascada(True), lambda im, T, ox, oy: _cascada_amb(im, T, ox, oy, True)),
    "puente": (lambda: _puente(False), lambda im, T, ox, oy: _puente_amb(im, T, ox, oy, False)),
    "puente_atardecer": (lambda: _puente(True), lambda im, T, ox, oy: _puente_amb(im, T, ox, oy, True)),
    "mansion": (lambda: _mansion(False), lambda im, T, ox, oy: _mansion_amb(im, T, ox, oy, False)),
    "mansion_tormenta": (lambda: _mansion(True), lambda im, T, ox, oy: _mansion_amb(im, T, ox, oy, True)),
}


def instalar12():
    import escenarios11 as EC11
    EC11.instalar11(); EC.SCEN.update(NUEVOS12); EC.instalar()


if __name__ == "__main__":   # hoja de contacto: python3 escenarios12.py salida.jpg
    import sys
    instalar12(); names = list(NUEVOS12); cols = 4; tw, th = 270, 480
    sheet = Image.new("RGB", (cols * tw, ((len(names) + cols - 1) // cols) * th))
    for i, n in enumerate(names): sheet.paste(EC.bg(n, 1.0).convert("RGB").resize((tw, th)), ((i % cols) * tw, (i // cols) * th))
    sheet.save(sys.argv[1])
