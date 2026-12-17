# Pipeline de resúmenes de capítulo — Manga Tracker

Vídeo vertical (1080x1920, 30 fps) que cuenta el capítulo 1 de una obra sobre sus propias viñetas: gancho en el fotograma 0, voz narrando seguido,
subtítulos grandes en el centro, anuncio de la app en mitad y cierre con la app. Aprobado por Xavi el 16/12/2026.

## Montaje del entorno (cada sesión empieza de cero)
```bash
pip install --break-system-packages sherpa-onnx pyworld soundfile scipy opencv-python-headless pillow
# Voz (Supertonic 3, se descarga de GitHub; los archivos tienen que quedar directamente en pipeline/supertonic/)
mkdir -p pipeline/supertonic && cd pipeline/supertonic && curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj && mv */* . ; cd ../..
# Whisper para revisar la voz (Hugging Face está bloqueado; GitHub sí)
mkdir -p pipeline/whisper && cd pipeline/whisper && curl -sSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-small.tar.bz2 | tar xj ; cd ../..
```
Necesita también `pdfimages` (poppler-utils) y `ffmpeg`.

Voz Qwen3-TTS (LA BUENA desde el 16/12, `VOZ = "qw"` + `VOZ_PERFIL` en el guion; voces fijas en `resumen/voces/`, ver su README):
```bash
python3 -m venv /home/claude/qwenv && /home/claude/qwenv/bin/pip install -q -U qwen-tts   # ~6 GB, ~10 min; los modelos se bajan de Hugging Face
python3 pipeline/resumen/render.py ...   # ~6 s de cálculo por segundo de voz (un resumen ≈ 12–15 min). Pruebas cortas: MAX_LINEAS=4
```
Voz Chatterbox (descartada el 16/12, sonaba igual que st5; `VOZ=cb`): necesita que Hugging Face esté permitido (ya lo está en la cuenta de Xavi) y un entorno aparte (~6 GB, ~10 min):
```bash
python3 -m venv /home/claude/cbenv && /home/claude/cbenv/bin/pip install -q chatterbox-tts==0.1.7 "setuptools<81"
VOZ=cb python3 pipeline/resumen/render.py ...   # ~10 s de cálculo por cada segundo de voz (un resumen ≈ 20 min); revisa con Whisper: a veces añade muletillas ("ehh", palabras repetidas) → borra ese cb_LL_F.wav y vuelve a lanzar
```

## Archivos
- `resumen/render.py` — motor. `python3 pipeline/resumen/render.py <guion.py> <strip_limpia.png> <cum.npy> <carpeta_trabajo> <salida.mp4>`
- `resumen/voz_natural.py` — voz "natural" (frase entera, varias tomas, énfasis en ¡! y duda en ¿?, sin procesado extra). Usa `comun/voz_viva.py`.
- `resumen/preparar.py` — PDF → tira + `cum.npy` (tramos de 3000 px) + hojas de lectura `lee_XX.jpg`.
- `resumen/limpiar_marca.py` — quita la marca de agua del grupo de traducción (plantilla recortada a mano).
- `resumen/<obra>_cap1.py` — guion; `resumen/<obra>_cap1_post.json` — título, texto y primer comentario del post.
- `comun/lofi.py` (música original, el motor genera una pista oscura sin batería), `comun/revisar_voz.py` (Whisper).
- `procesadas/grabacion_2026-12-16_anuncio.mp4` — grabación de Xavi para el anuncio de mitad (16,2 s, ya recortada).
- `estado.py` + `estado.json` — cola de publicación.

## Hacer un resumen
1. `python3 pipeline/resumen/preparar.py <cap1.pdf> <trabajo>` y lee el capítulo entero mirando las hojas `lee_XX.jpg`.
2. Marca de agua: recorta una de la tira (`S[y0:y1, x0:x1]` → `marca.png`) y `python3 pipeline/resumen/limpiar_marca.py <trabajo> marca.png`.
   Nunca uses páginas de publicidad del grupo, créditos ni el cartel final.
3. Guion `pipeline/resumen/<obra>_cap1.py` (copia `casado_cap1.py`):
   - `LINEAS = [(frase, [tomas])]`, toma = `(hoja, columna, y_en_hoja[, zoom])`; cambia de viñeta cada 1,5–3 s.
   - **Manda la imagen, no el texto** (Xavi, 17/12): tomas de dibujo (personajes, acción, caras, escenarios); nada de tomas dominadas por bocadillos
     o cajas de narración. Encuadre a TODO el ancho (los manhwa ya son verticales): el motor limita el zoom a 1.1 (`ZOOM_MAX`);
     para esquivar bocadillos elige bien la `y` de la toma, no hagas zoom (Xavi, 17/12: "demasiado zoom").
   - Primera frase = gancho fuerte (¡…!), `GANCHO` = texto en pantalla ≤ 8 palabras desde el fotograma 0.
   - Resumen fiel y literal del capítulo, contado seguido; ¡! para énfasis y ¿…? para duda, "…" para pausas.
   - Anuncio de mitad (en el punto más tenso, ~40–50 % del vídeo): la línea `("¡Por cierto! …", ("APP", [clips con CAP]))` igual que en los guiones existentes.
   - Última frase: pregunta para comentarios + "apúntala en Manga Tracker…". Luego sale sola la pantalla final (¿Parte 2? + logo + Gratis en Play Store).
   - `VOZ = "qw"` + `VOZ_PERFIL` y `MUSICA` (según el tono de la obra), `SUBS` para pronunciación (manhwa→manjua, Manga Tracker→Manga Tráker, nombres extranjeros), `CLAVE` = palabras en amarillo.
   - Nada de viñetas con sexo explícito ni de autolesiones (se cuentan con tacto, sin mostrarlas).
4. Hoja de tomas antes de renderizar (miniaturas de cada toma) → render → tira de fotogramas a 1/s → `python3 pipeline/comun/revisar_voz.py` sobre trozos de 25 s.
   Corrige lo que Whisper entienda mal (reescribe la frase y borra su `.wav` de la carpeta de trabajo: `<voz>_<línea>_<frase>.wav`).
5. Copia el vídeo a `videos/resumen_<obra>_cap1.mp4`, escribe el `_post.json` y dalo de alta en la cola (`estado.py alta`).

## Estilo fijado
- Viñetas con golpe de cámara al entrar + zoom/paneo lento; sin título de la obra en pantalla.
- Subtítulos Luckiest Guy 118, blanco con contorno negro, palabras clave en amarillo #FFE14D, 1–3 palabras, centrados (y=1250; y=1760 durante el anuncio).
- Música original DISTINTA en cada vídeo (`comun/musica.py`, sin copyright): en el guion `MUSICA = "tension" | "epica" | "oscura_epica" | "drama" | "ligera"`
  según lo que se narra; la semilla sale del nombre de la obra (cambian progresión, tono, tempo, instrumentos y melodía). A 0,22 con sidechain; mezcla a −14 LUFS.
- Anuncio de mitad: viñeta difuminada de fondo, logo + "MANGA TRACKER" arriba, móvil con la grabación de Xavi que sube desde abajo.
- Funciones reales de la app (no inventar otras): buscar anime/manga/manhwa/manhua/novelas, filtros, Mi Lista con estados (viendo, completado,
  en pausa, abandonado, planificado) y capítulo exacto, listas personalizadas públicas/privadas, ficha, recomendaciones, nuevos capítulos,
  amigos, estadísticas, medallas, 6 idiomas. Play Store: https://play.google.com/store/apps/details?id=com.mangatracker.app
