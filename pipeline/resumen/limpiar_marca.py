# Quita la marca de agua del grupo de traducción (cada PDF trae la suya: ikigaimangas, olympusscanlation, ragnascan...).
# Uso: python3 pipeline/resumen/limpiar_marca.py <carpeta_trabajo> <plantilla.png> [umbral=0.6] [y_extra ...]
#  plantilla.png = recorte EXACTO de una marca sacado de strip.png (cv2.imwrite(..., S[y0:y1, x0:x1])).
#  Busca la plantilla a varias escalas en toda la tira y tapa cada aparición con lo que hay justo encima (en espejo, difuminado).
#  y_extra = coordenadas y de marcas que no detecta (se tapan en x=0 con el tamaño de la plantilla).
# Después revisa SIEMPRE la hoja de tomas: donde estaba la marca queda una zona algo borrosa; si molesta, elige otra viñeta.
import sys, cv2, numpy as np
wd, tpl = sys.argv[1:3]; thr = float(sys.argv[3]) if len(sys.argv) > 3 else 0.6; extra = [int(y) for y in sys.argv[4:]]
S = cv2.imread(f"{wd}/strip.png"); g = cv2.cvtColor(S, cv2.COLOR_BGR2GRAY); T = cv2.imread(tpl, 0)
hits = []
for s in (0.85, 1.0, 1.15, 1.3):
    t = cv2.resize(T, None, fx=s, fy=s)
    if t.shape[1] >= g.shape[1]: continue
    r = cv2.matchTemplate(g, t, cv2.TM_CCOEFF_NORMED); ys, xs = np.where(r > thr)
    for y, x in zip(ys, xs): hits.append((r[y, x], y, x, t.shape[0], t.shape[1]))
hits.sort(reverse=True); keep = []
for h in hits:
    if all(abs(h[1] - k[1]) > h[3] or abs(h[2] - k[2]) > h[4] for k in keep): keep.append(h)
keep += [(1, y, 0, T.shape[0], T.shape[1]) for y in extra]
out = S.copy()
for _, y, x, th, tw in keep:
    top, bot = max(0, y - 8), min(S.shape[0], y + th + 8); right = min(720, x + tw + 8); h = bot - top
    src = S[max(0, top - h):top, x:right][::-1]
    if src.shape[0] < h: src = np.vstack([src, S[bot:bot + h - src.shape[0], x:right][::-1]])
    src = cv2.GaussianBlur(src[:h], (0, 0), 7)
    m = np.zeros((h, right - x), np.float32); m[6:-6, :max(1, right - x - 6)] = 1; m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]
    out[top:bot, x:right] = (out[top:bot, x:right] * (1 - m) + src * m).astype(np.uint8)
cv2.imwrite(f"{wd}/strip_limpia.png", out); print("marcas tapadas:", len(keep))
