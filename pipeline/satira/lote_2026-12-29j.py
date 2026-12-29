# Lote del 29/12/2026 (Xavi en directo): primeros ANUNCIOS PUROS de la app (regla 9 de AUTOMATIZACION.md: la mitad de las publicaciones son anuncios).
# Formato de referencia para los anuncios: gancho con un problema real en el fotograma 0 → problema → 2 escenas largas con la grabación real de la app
# → cierre A_fin2 (logo + GRATIS EN PLAY STORE). Marca de la app en la esquina todo el vídeo (marca()).
# Los anuncios pueden reutilizar escenarios y personajes antiguos (no los de los 2 lotes anteriores): aquí cafe/cafe_mesa + ren y metro/anden + hina.
# Uso: python3 pipeline/satira/lote_2026-12-29j.py [chk] [tema ...]
import sys, os, math, random
HERE = os.path.dirname(os.path.abspath(__file__))
os.environ["SRC_VIDEO"] = os.path.abspath(os.path.join(HERE, "..", "..", "procesadas", "grabacion_2026-11-02.mp4"))
sys.path.insert(0, HERE)
from animado import *
import animado as AN, escenarios as EC, escenarios13 as EC13, voz_viva
from looks import LOOKS
EC13.instalar13(); import escenarios2 as EC2; EC2.instalar2(); voz_viva.patch(M)
M.SUBS += [("manhwa", "manjua"), ("Manga Tracker", "Manga Tráker")]
ES.VOICE_CHAIN = "highpass=f=75,equalizer=f=3000:t=q:w=1.4:g=1.2,acompressor=threshold=0.15:ratio=2:attack=10:release=150,"
ES.MUSIC_VOL = 0.2
LOTE = "2026-12-29j"
OUT = os.path.abspath(os.path.join(HERE, "..", "..", "videos"))
O = ("open", "open"); PR = ("fist", "point"); PL = ("point", "fist"); OR_ = ("fist", "open")
# clips de la grabación 2026-11-02 (ver README)
MILISTA = (90.1, 92.6); LISTAS = (105.0, 107.4); FICHA = (13.5, 17.5); PERFIL = (129.45, 129.55)


# ---------- utilidades de escena (igual que en los lotes 10b, 14c y 21e) ----------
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
        im = AN.bg(bgname + ":blur", T); size = 118 if len(lines) <= 2 else (100 if len(lines) <= 4 else 88); y0 = 520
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


def _ov(im): return Image.new("RGBA", im.size, (0, 0, 0, 0))


def glow(im, x, y, r, col, a=110, blur=40):
    g = _ov(im); ImageDraw.Draw(g).ellipse((x - r, y - r, x + r, y + r), fill=col + (a,)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(blur)))


def _sh(c, k=0.75): return tuple(int(v * k) for v in c)


def chat(im, T, u, x=780, y=760, msgs=(), gap=1.1):
    """burbujas de chat que van apareciendo (0 = izquierda/blanco, 1 = derecha/verde)"""
    for i, (txt, side) in enumerate(msgs):
        p = pop(u, i * gap, 0.3)
        if p <= 0: continue
        paste_c(im, pill(txt, 68, fg=DARK, bg=(255, 255, 255) if side == 0 else (120, 220, 140)), x + (-40 if side == 0 else 40), y + i * 190, p, rot=-2 + 4 * side)






# ---------- formato ANUNCIO PURO (Xavi, 29/12: la mitad de las publicaciones son anuncios de la app) ----------
# Estructura (15–25 s): gancho con el problema en el fotograma 0 → el problema en palabras del que lo sufre →
# 2 escenas largas de la app (móvil grande con la grabación real y su callout) → cierre A_fin2 (logo + MANGA TRACKER + GRATIS EN PLAY STORE).
# La marca (logo pequeño + "MANGA TRACKER") se queda en la esquina durante TODO el vídeo (marca()).

def marca(scene, desde=0.0):
    """sello fijo de la app en la esquina inferior derecha durante toda la escena (logo + pill)"""
    draw0, sfx0 = scene
    def draw(T, d, o):
        im = draw0(T, d, o)
        if T >= desde:
            paste_c(im, LOGO.resize((110, 110), Image.LANCZOS), W - 95, 1800, 1.0)
            paste_c(im, pill("MANGA TRACKER", 38, fg=WHITE, bg=PUR), W - 270, 1800, 1.0)
        return im
    return draw, sfx0


def A_fin2(bgname, sub="DESCÁRGALA GRATIS"):
    """cierre de anuncio sobre el escenario del vídeo difuminado: logo grande + MANGA TRACKER + GRATIS EN PLAY STORE + ENLACE EN MI PERFIL"""
    tr = MO.Track([K(0.0, "wave", "proud", OR_), K(0.6, "point_up_r", "wink", PR)])
    def draw(T, d, o):
        im = AN.bg(bgname + ":blur", T)
        glow(im, W / 2, 620, 300, (180, 120, 255), 90, 60)
        paste_c(im, LOGO.resize((380, 380), Image.LANCZOS), W / 2, 620, pop(T, 0.05, 0.35) * (1 + 0.03 * math.sin(T * 3)))
        paste_c(im, text_img("MANGA TRACKER", LG, 120, stroke=9, shadow=(0, 0, 0)), W / 2, 900, pop(T, 0.2))
        paste_c(im, text_img("GRATIS EN PLAY STORE", LG, 82, fill=YEL, stroke=8), W / 2, 1020, pop(T, 0.4))
        paste_c(im, pill(sub, 60, fg=DARK, bg=YEL), W / 2, 1150, pop(T, 0.6) * (1 + 0.05 * math.sin(T * 6)))
        paste_c(im, pill("ENLACE EN MI PERFIL", 52, path=MB), W / 2, 1270, pop(T, 0.8))
        put(im, T, o, tr, cx=W / 2 - 250, sc=0.6, foot=1900)
        return im
    return draw, lambda d, o: [(0.05, "boom", 0.7), (0.6, "pop2", 0.8)]


def _movil(d, x, y, w=200, h=380, scr=(245, 246, 250)):
    d.rounded_rectangle((x - w, y - h, x + w, y + h), radius=44, fill=(20, 20, 26)); d.rounded_rectangle((x - w + 18, y - h + 26, x + w - 18, y + h - 26), radius=28, fill=scr)


NOTAS = ("ese de piratas ep ¿40?", "manhwa del sistema cap 12…", "VER ESTE!!!", "el de la espada (¿T2?)", "cap 7 o 17??", "el que dijo Marta")


def notas_caos(im, T, u, x=760, y=1130):
    """móvil con la app de notas llena de apuntes caóticos que hacen scroll, tachones y '¿?'"""
    d = ImageDraw.Draw(im); _movil(d, x, y, 230, 400, (255, 248, 200))
    paste_c(im, text_img("NOTAS", LG, 54, fill=(180, 130, 20)), x, y - 330, 1.0)
    off = (u * 60) % 120
    for i in range(7):
        t = NOTAS[i % len(NOTAS)]; ly = y - 250 + i * 95 - off
        if ly < y - 290 or ly > y + 330: continue
        paste_c(im, text_img(t, MB, 34, fill=DARK), x - 10, ly, 1.0, rot=(-2, 1, -1, 2)[i % 4])
        if i % 3 == 1: d.line((x - 170, ly, x + 150, ly - 6), fill=RED, width=6)
    paste_c(im, text_img("¿?", LG, 120, fill=RED, stroke=8), x + 230, y - 380, 1.0 + 0.08 * math.sin(T * 3), rot=12)


def ep_duda(im, T, u, x=760, y=1120):
    """dos tarjetas EP. 7 y EP. 17 que se alternan con una balanza de duda; al final '¿CUÁL ERA?'"""
    for i, lab in enumerate(("EP. 7", "EP. 17")):
        p = pop(u, i * 0.35, 0.3)
        if p <= 0: continue
        cx = x + (-180 if i == 0 else 180); cy = y - 60 + 30 * math.sin(T * 2.2 + i * math.pi)
        c = Image.new("RGBA", (300, 380), (0, 0, 0, 0)); dc = ImageDraw.Draw(c)
        dc.rounded_rectangle((0, 0, 300, 380), radius=28, fill=WHITE, outline=DARK, width=7)
        paste_c(c, text_img(lab, LG, 86, fill=PUR), 150, 190, 1.0)
        paste_c(im, c, cx, cy, p, rot=(-6, 6)[i])
    if u > 0.9: paste_c(im, pill("¿CUÁL ERA?", 80, fg=WHITE, bg=RED), x, y + 330, pop(u, 0.9, 0.3), rot=-4)


def galeria_capturas(im, T, u, x=760, y=1140):
    """móvil con la galería que se llena de capturas (miniaturas de colores) y un contador que sube hasta 200"""
    d = ImageDraw.Draw(im); _movil(d, x, y, 230, 400, (30, 30, 40)); n = min(200, int(u * 130))
    vis = min(24, n // 8 + 1)
    for k in range(vis):
        cx = x - 165 + (k % 4) * 110; cy = y - 300 + (k // 4) * 105
        col = ((240, 120, 140), (120, 180, 240), (250, 200, 90), (150, 220, 160), (190, 150, 240))[k % 5]
        d.rounded_rectangle((cx - 48, cy - 46, cx + 48, cy + 46), radius=10, fill=col)
        d.rectangle((cx - 30, cy - 24, cx + 30, cy - 4), fill=WHITE); d.rectangle((cx - 30, cy + 6, cx + 10, cy + 20), fill=WHITE)
    paste_c(im, pill(f"{n} CAPTURAS", 70, fg=DARK, bg=YEL), x, y + 470, 1.0, rot=-3)


def lupa_nada(im, T, u, x=760, y=1120):
    """lupa que barre una pila de capturas iguales y sale 'NO LA ENCUENTRAS'"""
    d = ImageDraw.Draw(im)
    for k in range(9):
        cx = x - 220 + (k % 3) * 220; cy = y - 260 + (k // 3) * 220
        d.rounded_rectangle((cx - 90, cy - 90, cx + 90, cy + 90), radius=14, fill=(200, 205, 220), outline=DARK, width=4)
        d.rectangle((cx - 60, cy - 50, cx + 60, cy - 20), fill=WHITE); d.rectangle((cx - 60, cy, cx + 20, cy + 24), fill=WHITE)
    a = u * 2.2; lx = x + 220 * math.cos(a); ly = y - 40 + 180 * math.sin(a * 1.3)
    d.ellipse((lx - 110, ly - 110, lx + 110, ly + 110), outline=DARK, width=18); d.line((lx + 78, ly + 78, lx + 190, ly + 190), fill=DARK, width=30)
    if u > 1.0: paste_c(im, pill("NO LA ENCUENTRAS", 72, fg=WHITE, bg=RED), x, y + 420, pop(u, 1.0, 0.3), rot=-4)


V = {}
# 1) CAFETERÍA — Ren, voz st5, ANUNCIO (deja de apuntar tus animes en las notas del móvil: episodio exacto + listas)
V["01_notas_movil"] = ("ren", "st5", "lofi15", "anuncio", [
    ("*Deja de apuntar* tus animes en las notas del móvil.", "Deja de apuntar tus animes… en las notas del móvil."),
    ("Nunca sabes *por qué capítulo* ibas… ni *cuál era* ese manhwa.", "Nunca sabes por qué capítulo ibas… ni cuál era ese manjua."),
    ("Con *Manga Tracker* apuntas *el episodio exacto*…", "Con Manga Tráquer… apuntas el episodio exacto…"),
    ("…y lo ordenas en *tus listas*: viendo, en pausa, completados.", "y lo ordenas todo en tus listas: viendo, en pausa, completados."),
    ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")], [
    ([0], marca(punch(A("cafe", [K(0.0, "phone_stand", "shock"), K(0.8, "shock", "confused", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: notas_caos(im, T, u + 0.4, x=760, y=1160), front=True, t=0.0),
                   dict(k="big", txt="DEJA DE APUNTAR", y=540, size=125, t=-0.12), dict(k="big", txt="EN LAS NOTAS", y=700, size=140, t=0.05)]))), 0),
    ([1], marca(A("cafe_mesa", [K(0.0, "scratch", "confused"), K(q(0, 0.55), "shrug", "tired", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: ep_duda(im, T, u, x=770, y=1120), t=0.05)], fx=[dict(k="qmarks", t=q(0, 0.2))])), 0),
    ([2], marca(A_app2(*MILISTA, "cafe", callout=(0.09, 0.594, "EPISODIO", q(0, 0.35)))), 0),
    ([3], marca(A_app2(*LISTAS, "cafe_mesa", callout=(0.40, 0.35, "TUS LISTAS", q(0, 0.3)))), 0),
    ([4], A_fin2("cafe"), 1.6)])

# 2) ANDÉN DE METRO — Hina, voz st0, ANUNCIO (200 capturas "para luego": búscalo, añádelo y te espera en Planificado)
V["02_capturas"] = ("hina", "st0", "lofi17", "anuncio", [
    ("¿*200 capturas* de mangas… *para luego*?", "¿Doscientas capturas de mangas… para luego?"),
    ("Y cuando por fin tienes tiempo… *no encuentras ninguna*.", "Y cuando por fin tienes tiempo… no encuentras ninguna."),
    ("En *Manga Tracker* lo buscas… y lo añades *al momento*.", "En Manga Tráquer… lo buscas… y lo añades al momento."),
    ("Y te espera en *Planificado*… hasta que tengas tiempo.", "Y te espera en Planificado… hasta que tengas tiempo."),
    ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")], [
    ([0], marca(punch(A("metro", [K(0.0, "phone_stand", "shock"), K(0.8, "shock", "shock", O)], cx=240, sc=0.86,
            props=[dict(k="draw", fn=lambda im, T, u: galeria_capturas(im, T, u + 1.2, x=760, y=1150), front=True, t=0.0),
                   dict(k="big", txt="200 CAPTURAS", y=540, size=140, t=-0.12), dict(k="big", txt="PARA LUEGO", y=700, size=140, t=0.05)]))), 0),
    ([1], marca(A("anden", [K(0.0, "phone_stand", "confused"), K(q(0, 0.6), "shrug", "cry", O)], cx=220, sc=0.82,
            props=[dict(k="draw", fn=lambda im, T, u: lupa_nada(im, T, u, x=770, y=1110), t=0.05)])), 0),
    ([2], marca(A_app2(*FICHA, "metro")), 0),
    ([3], marca(A_app2(*PERFIL, "anden", callout=(0.80, 0.577, "PLANIFICADO", q(0, 0.35)), mode="still")), 0),
    ([4], A_fin2("metro"), 1.6)])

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
