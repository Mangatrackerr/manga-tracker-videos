# Motor de vídeos "resumen de capítulo" (prueba 16/12/2026): viñetas del capítulo con zoom/paneo, voz narrando seguido,
# subtítulos grandes en el centro (1–3 palabras, clave en amarillo), música oscura original y cierre con la app.
# Uso: python3 pipeline/resumen/render.py <guion.py> <tira_limpia.png> <cum.npy> <carpeta_trabajo> <salida.mp4>
import sys, os, re, importlib.util, subprocess, random, numpy as np, cv2, soundfile as sf
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); P = os.path.join(HERE, "..")
sys.path.insert(0, os.path.join(P, "comun")); import voz_viva as VV, lofi
sys.path.insert(0, HERE); import voz_natural as VN
guion, strip_f, cum_f, WD, OUT = sys.argv[1:6]
spec = importlib.util.spec_from_file_location("g", guion); G = importlib.util.module_from_spec(spec); spec.loader.exec_module(G)
os.makedirs(WD, exist_ok=True)
if os.environ.get("MAX_LINEAS"): G.LINEAS = G.LINEAS[:int(os.environ["MAX_LINEAS"])]   # pruebas cortas (p. ej. los primeros ~20 s)
W, H, FPS = 1080, 1920, 30
F_BIG = ImageFont.truetype(f"{P}/LuckiestGuy.ttf", 118); F_HOOK = ImageFont.truetype(f"{P}/LuckiestGuy.ttf", 104)
F_SM = ImageFont.truetype(f"{P}/Montserrat-Black.ttf", 40); F_END = ImageFont.truetype(f"{P}/LuckiestGuy.ttf", 92)
YEL, RED = (255, 225, 77), (255, 70, 90)

def say(t):
    for a, b in G.SUBS: t = t.replace(a, b)
    return t.replace("«", "").replace("»", "")

# ---------- 1) voz: frase a frase para saber dónde cae cada palabra ----------
VOZ = os.environ.get("VOZ", G.VOZ)   # "st5" (Supertonic) o "cb" (Chatterbox, entorno propio en CB_PY)
EXT = {"cb": ("CB_PY", "/home/claude/cbenv/bin/python", "voz_chatterbox.py"), "qw": ("QW_PY", "/home/claude/qwenv/bin/python", "voz_qwen.py")}
if VOZ in EXT:   # voces externas (Chatterbox / Qwen3-TTS): se generan todas las frases que falten de una vez (el modelo tarda en cargar)
    import json
    env_py, def_py, script = EXT[VOZ]
    job = {"ref": os.environ.get("VOZ_REF", os.path.join(HERE, "voz_ref_chico.wav")), "frases": []}
    if getattr(G, "VOZ_DESC", None) or os.environ.get("VOZ_DESC"): job["voz"] = os.environ.get("VOZ_DESC") or G.VOZ_DESC   # Qwen: descripción de la voz
    if os.environ.get("F0_MAX"): job["f0_max"] = float(os.environ["F0_MAX"])
    perfil = os.environ.get("VOZ_PERFIL") or getattr(G, "VOZ_PERFIL", None)   # voz fija de pipeline/resumen/voces/
    if VOZ == "qw" and perfil:
        import shutil; shutil.copy(os.path.join(HERE, "voces", perfil + ".wav"), f"{WD}/qw_ref.wav")
    for li, (txt, shots) in enumerate(G.LINEAS):
        for pi, p in enumerate(VN.frases(txt)):
            fn = f"{WD}/{VOZ}_{li:02d}_{pi}.wav"
            if not os.path.exists(fn): job["frases"].append({"texto": say(p), "tipo": VN.tipo(p), "salida": fn})
    if job["frases"]:
        json.dump(job, open(f"{WD}/{VOZ}_trabajo.json", "w", encoding="utf-8"), ensure_ascii=False)
        for _ in range(20):   # el script genera unas pocas frases por proceso; se relanza hasta que no falte ninguna
            subprocess.run([os.environ.get(env_py, def_py), os.path.join(HERE, script), f"{WD}/{VOZ}_trabajo.json"], check=True)
            if all(os.path.exists(f["salida"]) for f in job["frases"]): break
def _recorta(a):   # quita silencios del principio y del final (Chatterbox los deja)
    thr = 0.02 * np.abs(a).max(); idx = np.where(np.abs(a) > thr)[0]
    a = a[max(0, idx[0] - 600):idx[-1] + 2400].copy(); n = min(len(a), 1300); a[-n:] *= np.linspace(1, 0, n)
    return a / (np.abs(a).max() + 1e-9) * 0.7
SR = 44100; audio = []; words = []; t = 0.35; line_t = []
audio.append(np.zeros(int(t * SR)))
for li, (txt, shots) in enumerate(G.LINEAS):
    parts = VN.frases(txt)
    t0 = t
    for pi, p in enumerate(parts):
        fn = f"{WD}/{VOZ}_{li:02d}_{pi}.wav"
        if not os.path.exists(fn):
            a, sr = VN.generar(say(p), VOZ, seed=li * 10 + pi); sf.write(fn, a, sr)
        a, sr = sf.read(fn); assert sr == SR
        if a.ndim > 1: a = a.mean(1)
        if VOZ in EXT: a = _recorta(a) * 10 ** (VN.GAIN_DB[VN.tipo(p)] / 20)
        # palabras repartidas por nº de letras dentro de la frase; tras "…" o "," se suma el hueco de la pausa
        ws = p.split(); L = [len(re.sub(r"\W", "", w)) + 1.5 for w in ws]
        P_ = [6.0 if w.endswith("…") else 2.5 if w.endswith((",", ":")) else 0 for w in ws]
        d = len(a) / SR; s0 = t + 0.05; span = d - 0.18; L = [l + q for l, q in zip(L, [0] + P_[:-1])]
        acc = 0
        for w, l in zip(ws, L):
            words.append((s0 + span * acc / sum(L), w, li)); acc += l
        audio.append(a); t += d
        kind = p.rstrip("»")[-1]
        gap = {"…": 0.38, "?": 0.25, "!": 0.2}.get(kind, 0.22) * random.Random(li * 7 + pi).uniform(0.85, 1.15)
        audio.append(np.zeros(int(gap * SR))); t += gap
    line_t.append((t0, t))
END = 3.4; TOTAL = t + END
voz = np.concatenate(audio); voz = np.pad(voz, (0, int(TOTAL * SR) - len(voz) + SR))[:int(TOTAL * SR)]
sf.write(f"{WD}/voz.wav", voz, SR)
print("duración", round(TOTAL, 1), "s")

# ---------- 2) música original, distinta en cada vídeo y según el ambiente (G.MUSICA), sin copyright ----------
import zlib, musica as MU
AMBIENTE = os.environ.get("MUSICA") or getattr(G, "MUSICA", "tension")
SEMILLA = zlib.crc32(os.path.basename(guion).encode()) % 100000          # semilla propia de cada obra → pista única
mus = f"{WD}/musica_{AMBIENTE}_{SEMILLA}.wav"
if not os.path.exists(mus): print("música:", MU.generar(AMBIENTE, SEMILLA, TOTAL + 2, mus))

# ---------- 3) tomas sobre la tira ----------
S = cv2.imread(strip_f); cum = np.load(cum_f); SH = S.shape[0]
def strip_y(k, j, ys):
    i = 4 * k + j; h = cum[i + 1] - cum[i]; return cum[i] + ys / 1250 * h
plan = []  # (t_ini, t_fin, cy, zoom) o (t_ini, t_fin, "APP", clip)
REC = os.path.join(P, "..", "procesadas", "grabacion_2026-12-16_anuncio.mp4"); REC_TOP = 95   # se recorta la barra de estado
for li, (txt, shots) in enumerate(G.LINEAS):
    a, b = line_t[li]
    if li == len(G.LINEAS) - 1: b = TOTAL
    if shots and shots[0] == "APP":          # anuncio de la app en mitad del vídeo: clips de la grabación dentro de un móvil
        clips = shots[1]; wsum = sum(c[4] for c in clips); acc = 0
        for ci, c in enumerate(clips):
            ta = a + (b - a) * acc / wsum; acc += c[4]; tb = a + (b - a) * acc / wsum
            d = f"{WD}/app{li:02d}_{ci}"; os.makedirs(d, exist_ok=True)
            for old in os.listdir(d): os.remove(os.path.join(d, old))
            n = max(1, int((tb - ta) * FPS) + 2)
            src = os.path.join(P, "..", c[5]) if len(c) > 5 else REC   # 6º campo opcional: otra grabación (ruta desde la raíz del repo)
            if c[1] > c[0]:   # clip que se mueve, ajustado al hueco
                vf = f"setpts=PTS*{(tb - ta) / (c[1] - c[0]):.4f},fps={FPS},crop=720:{1582 - REC_TOP}:0:{REC_TOP},scale=620:-2"
                subprocess.run(["ffmpeg", "-v", "error", "-ss", str(c[0]), "-t", str(c[1] - c[0]), "-i", src, "-vf", vf, "-q:v", "3", f"{d}/%04d.jpg"], check=True)
            else:
                subprocess.run(["ffmpeg", "-v", "error", "-ss", str(c[0]), "-i", src, "-frames:v", "1", "-vf", f"crop=720:{1582 - REC_TOP}:0:{REC_TOP},scale=620:-2", "-q:v", "3", f"{d}/0001.jpg"], check=True)
            plan.append((ta, tb, "APP", (d, sorted(os.listdir(d)), c[2], c[3], ci == 0)))
        continue
    n = len(shots)
    for si, sh in enumerate(shots):
        z = sh[3] if len(sh) > 3 else 1.0
        plan.append((a + (b - a) * si / n, a + (b - a) * (si + 1) / n, strip_y(*sh[:3]), z))
plan[0] = (0, plan[0][1], plan[0][2], plan[0][3])
def view(cy, z, u, seed):
    # manhwa = formato vertical para móvil: encuadre a TODO el ancho de la viñeta; zoom máximo 1.1 (Xavi, 17/12: "demasiado zoom")
    z = min(z, float(os.environ.get("ZOOM_MAX", getattr(G, "ZOOM_MAX", 1.1))))
    rr = random.Random(seed); zz = z * (1.0 + 0.04 * u) * (1.03 - 0.03 * min(1, u * 8))   # golpe de cámara suave al entrar + zoom muy lento
    ww = 720 / zz; hh = ww * H / W
    dx = (rr.uniform(-1, 1) * 0.5 * (720 - ww)) * (1 - u) if ww < 720 else 0
    dy = rr.uniform(-1, 1) * 60 * (u - 0.5)
    x0 = np.clip(360 - ww / 2 + dx, 0, 720 - ww); y0 = np.clip(cy - hh / 2 + dy, 0, SH - hh)
    M = np.array([[W / ww, 0, -x0 * W / ww], [0, W / ww, -y0 * W / ww]], np.float32)
    y0i = int(max(0, y0 - 4)); y1i = int(min(SH, y0 + hh + 4)); M[1, 2] += y0i * W / ww
    return cv2.warpAffine(S[y0i:y1i], M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)

# ---------- 4) subtítulos: grupos de 1–3 palabras (≤ 13 letras) ----------
groups = []; cur = []
for i, (ts, w, li) in enumerate(words):
    clean = re.sub(r"[«»]", "", w)
    if cur and (len(" ".join(c[1] for c in cur + [(ts, clean)])) > 13 or cur[-1][2] != li): groups.append(cur); cur = []
    cur.append((ts, clean, li))
    if re.search(r"[.!?…,:]$", clean): groups.append(cur); cur = []
if cur: groups.append(cur)
gt = [(g[0][0], (groups[k + 1][0][0] if k + 1 < len(groups) else TOTAL - END), g) for k, g in enumerate(groups)]
def text_img(txt, font, fill, stroke=11):
    d = ImageDraw.Draw(Image.new("RGBA", (1, 1))); bb = d.textbbox((0, 0), txt, font=font, stroke_width=stroke)
    im = Image.new("RGBA", (bb[2] - bb[0] + 30, bb[3] - bb[1] + 30)); dr = ImageDraw.Draw(im)
    dr.text((15 - bb[0] + 6, 15 - bb[1] + 8), txt, font=font, fill=(0, 0, 0, 150), stroke_width=stroke, stroke_fill=(0, 0, 0, 150))
    dr.text((15 - bb[0], 15 - bb[1]), txt, font=font, fill=fill, stroke_width=stroke, stroke_fill=(0, 0, 0))
    return im
cache = {}
def caption(tt):
    for a, b, g in gt:
        if a <= tt < min(b, a + 2.2):
            txt = " ".join(x[1] for x in g).upper().rstrip(",:")
            key = any(re.sub(r"\W", "", x[1]).lower() in G.CLAVE for x in g)
            k = (txt, key)
            if k not in cache:
                im = text_img(txt, F_BIG, YEL if key else (255, 255, 255))
                if im.width > W - 60: im = im.resize((W - 60, int(im.height * (W - 60) / im.width)))
                cache[k] = im
            u = tt - a; s = 0.82 + 0.18 * min(1, u / 0.09)     # "pop" al aparecer
            return cache[k], s
    return None, 1
hook = text_img(G.GANCHO, F_HOOK, RED, 12)
if hook.width > W - 70: hook = hook.resize((W - 70, int(hook.height * (W - 70) / hook.width)))
title = text_img(G.TITULO, F_SM, (255, 255, 255), 5)
logo = Image.open(f"{P}/logo.png").convert("RGBA").resize((300, 300))


# ---------- anuncio de la app: fondo = última viñeta difuminada, logo arriba y móvil con la grabación ----------
app_bg = None; APP_T0 = min([p_[0] for p_ in plan if p_[2] == "APP"], default=0)
logo_s = Image.open(f"{P}/logo.png").convert("RGBA").resize((150, 150)); mt = text_img("MANGA TRACKER", F_END, (255, 255, 255), 10)
SX, SY, SW, SHh = (W - 620) // 2, 372, 620, int(620 * (1582 - REC_TOP) / 720)
mask_r = Image.new("L", (SW, SHh)); ImageDraw.Draw(mask_r).rounded_rectangle([0, 0, SW - 1, SHh - 1], 38, fill=255)
def app_frame(tt, a, b, clip, k):
    global app_bg
    d, files, cx, cy, first = clip
    if app_bg is None:
        bg = last.filter(ImageFilter.GaussianBlur(22)); app_bg = Image.blend(bg, Image.new("RGB", (W, H), (20, 8, 40)), 0.6).convert("RGBA")
    img = app_bg.copy(); u = (tt - a) / max(0.01, b - a); ua = tt - APP_T0
    # logo + nombre con "pop" al entrar
    s = min(1, 0.6 + ua / 0.25 * 0.4) * (1 + 0.06 * np.exp(-max(0, ua - 0.25) * 8))
    row = Image.new("RGBA", (150 + 20 + mt.width, max(150, mt.height))); row.alpha_composite(logo_s, (0, (row.height - 150) // 2))
    row.alpha_composite(mt, (170, (row.height - mt.height) // 2))
    if row.width > W - 60: row = row.resize((W - 60, int(row.height * (W - 60) / row.width)))
    rr = row.resize((max(1, int(row.width * s)), max(1, int(row.height * s))))
    img.alpha_composite(rr, ((W - rr.width) // 2, 200 - rr.height // 2))
    sub = text_img("TRACKEA LO QUE LEES Y VES", F_SM, YEL, 6); img.alpha_composite(sub, ((W - sub.width) // 2, 300 - sub.height // 2))
    # móvil: entra desde abajo en el primer clip
    dy = int(900 * (1 - min(1, ua / 0.35)) ** 2)
    fr = Image.open(f"{d}/{files[min(len(files) - 1, int(u * len(files)))]}").convert("RGB").resize((SW, SHh))
    ImageDraw.Draw(img).rounded_rectangle([SX - 16, SY - 16 + dy, SX + SW + 16, SY + SHh + 16 + dy], 54, fill=(12, 12, 16), outline=(90, 70, 140), width=4)
    img.paste(fr, (SX, SY + dy), mask_r)
    if cx is not None and u > 0.15:   # círculo amarillo sobre el dato
        px, py = SX + cx * SW, SY + dy + (cy * 1582 - REC_TOP) / (1582 - REC_TOP) * SHh
        r = 62 + 8 * np.sin((tt - a) * 9); ImageDraw.Draw(img).ellipse([px - r, py - r, px + r, py + r], outline=YEL, width=9)
    return img

# ---------- 5) fotogramas → ffmpeg ----------
cmd = ["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
       "-i", f"{WD}/voz.wav", "-i", mus,
       "-filter_complex", "[2:a]volume=0.22,afade=t=in:d=0.4,afade=t=out:st=%.2f:d=1.5[m];[m][1:a]sidechaincompress=threshold=0.04:ratio=5:attack=20:release=300[md];"
       "[1:a][md]amix=inputs=2:duration=first:normalize=0,loudnorm=I=-14:TP=-1.5[a]" % (TOTAL - 1.6),
       "-map", "0:v", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p",
       "-c:a", "aac", "-b:a", "192k", "-t", f"{TOTAL:.2f}", "-movflags", "+faststart", OUT]
pr = subprocess.Popen(cmd, stdin=subprocess.PIPE)
NF = int(TOTAL * FPS); last = None; endbg = None
for f in range(NF):
    tt = f / FPS
    if tt < TOTAL - END:
        for k, (a, b, cy, z) in enumerate(plan):
            if a <= tt < b: break
        if cy == "APP":
            img = app_frame(tt, a, b, z, k)
            cap_y = 1760
        else:
            fr = view(cy, z, (tt - a) / max(0.01, b - a), k)
            img = Image.fromarray(cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)); last = img; app_bg = None
            # viñeta oscura arriba para leer textos
            ov = Image.new("RGBA", (W, H)); od = ImageDraw.Draw(ov)
            for y in range(0, 260, 4): od.rectangle([0, y, W, y + 4], fill=(0, 0, 0, int(150 * (1 - y / 260))))
            img = img.convert("RGBA"); img.alpha_composite(ov); cap_y = 1250
            if tt < line_t[0][1] + 0.2:   # gancho en pantalla desde el fotograma 0
                s = 1.12 - 0.12 * min(1, tt / 0.15); hk = hook.resize((int(hook.width * s), int(hook.height * s)))
                img.alpha_composite(hk, ((W - hk.width) // 2, 300 - hk.height // 2))
            elif getattr(G, "TITULO_EN_PANTALLA", False):   # por defecto NO: el nombre de la obra va en el texto del post (Xavi, 16/12)
                img.alpha_composite(title, ((W - title.width) // 2, 150))
        c, s = caption(tt)
        if c is not None:
            cc = c.resize((max(1, int(c.width * s)), max(1, int(c.height * s))))
            img.alpha_composite(cc, ((W - cc.width) // 2, cap_y - cc.height // 2))
        out = img.convert("RGB")
    else:   # cierre con la app
        if endbg is None:
            endbg = last.filter(ImageFilter.GaussianBlur(18)); endbg = Image.blend(endbg, Image.new("RGB", (W, H)), 0.55)
            ee = endbg.convert("RGBA"); ee.alpha_composite(logo, ((W - 300) // 2, 560))
            for txt, y, col, fnt in (("¿PARTE 2?", 380, YEL, F_END), ("MANGA TRACKER", 950, (255, 255, 255), F_END),
                                     ("TRACKEA LO QUE LEES Y VES", 1065, (255, 255, 255), F_HOOK),   # deja claro que la app solo registra (Xavi, 16/12)
                                     ("GRATIS EN PLAY STORE", 1185, YEL, F_HOOK), ("ENLACE EN MI PERFIL", 1305, (255, 255, 255), F_HOOK)):
                ti = text_img(txt, fnt, col, 10)
                if ti.width > W - 80: ti = ti.resize((W - 80, int(ti.height * (W - 80) / ti.width)))
                ee.alpha_composite(ti, ((W - ti.width) // 2, y - ti.height // 2))
            endbg = ee.convert("RGB")
        u = min(1, (tt - (TOTAL - END)) / 0.35); out = Image.blend(last, endbg, u)
    pr.stdin.write(out.tobytes())
pr.stdin.close(); pr.wait(); print("OK", OUT)
