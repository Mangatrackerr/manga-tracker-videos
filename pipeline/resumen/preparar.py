# Prepara un capítulo (PDF tipo webtoon) para el motor de resúmenes.
# Uso: python3 pipeline/resumen/preparar.py <capitulo.pdf> <carpeta_trabajo>
# Crea en la carpeta: pag/ (imágenes del PDF), strip.png (tira vertical completa, 720 px de ancho), cum.npy (tramos de 3000 px)
# y hojas de lectura lee_XX.jpg (4 tramos por hoja, cada uno a 300x1250). Las tomas del guion son (hoja, columna, y_en_hoja[, zoom]).
import sys, os, glob, subprocess, numpy as np, cv2
pdf, wd = sys.argv[1:3]; os.makedirs(f"{wd}/pag", exist_ok=True)
subprocess.run(["pdfimages", "-j", pdf, f"{wd}/pag/p"], check=True)
ims = []
for f in sorted(glob.glob(f"{wd}/pag/p-*")):
    im = cv2.imread(f)
    if im is None: continue
    if im.shape[1] != 720: im = cv2.resize(im, (720, int(im.shape[0] * 720 / im.shape[1])))
    ims.append(im)
S = np.vstack(ims); cv2.imwrite(f"{wd}/strip.png", S)
seg = 3000; n = int(np.ceil(S.shape[0] / seg)); cum = np.array([min(i * seg, S.shape[0]) for i in range(n + 1)]); np.save(f"{wd}/cum.npy", cum)
for k in range(0, n, 4):
    hoja = np.full((1250, 4 * 310 - 10, 3), 255, np.uint8)
    for j in range(4):
        i = k + j
        if i >= n: break
        part = S[cum[i]:cum[i + 1]]; part = cv2.resize(part, (300, int(1250 * part.shape[0] / seg)))
        hoja[:part.shape[0], j * 310:j * 310 + 300] = part
    cv2.imwrite(f"{wd}/lee_{k // 4:02d}.jpg", hoja, [cv2.IMWRITE_JPEG_QUALITY, 80])
print("tira", S.shape, "| tramos", n, "| hojas", (n + 3) // 4)
