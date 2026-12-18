# Automatización diaria — vídeos de Manga Tracker

Instrucciones para la tarea programada (cada día a las 07:54, hora de Madrid). Xavi no revisa los vídeos: no le preguntes nada, decide tú.
El repo se vació y se rehízo desde cero el 16/12/2026: solo queda el formato nuevo de **resúmenes de capítulo**.

## REGLAS VIGENTES (16/12/2026 — mandan sobre todo lo demás, también sobre lo que diga el texto de la tarea programada)
1. **2 publicaciones al día: 14:30 y 21:00** (Europe/Madrid), las dos en **TikTok + Instagram (Reel) + YouTube (Short)**.
2. **Formato único: resumen del capítulo 1 de una obra** (manhwa/manga/manhua), hecho con `pipeline/resumen/` (ver `pipeline/README.md`).
   Los vídeos 3D quedan retirados; el estilo "todo animado" solo como reserva (regla 4). Todos los resúmenes llevan la app
   en mitad del vídeo (grabación de Xavi dentro de un móvil) y al final (pregunta + Manga Tracker + "Gratis en Play Store").
3. **Nunca se repite un vídeo.** Sin resubidas.
4. **Los resúmenes solo se pueden hacer con los capítulos que pasa Xavi** (PDF); la tarea automática no los crea. **Reserva** (decidido por Xavi el 16/12):
   - Si `python3 pipeline/estado.py quedan` da **2 o menos**, crea HOY un lote de **4 vídeos de estilo "todo animado"** (2 días más de cola) siguiendo
     `pipeline/satira/GUIA_ANIMADO.md` (sección "1. ¿Hace falta un lote nuevo?" y reglas de estilo 3–9: personaje, escenario y animación distintos en cada vídeo,
     gancho en el fotograma 0, voz revisada con Whisper, una sola voz por tema, 2 "contenido" sin app + 2 con la app integrada). Lote de referencia: `pipeline/satira/lote_2026-12-14c.py`.
     Temas nuevos de verdad: comprueba `pipeline/satira/temas_usados.txt` y no repitas ninguno (añade allí los nuevos).
     Regístralo con `python3 pipeline/estado.py registrar <lote> pipeline/textos_<lote>.json animado`, commit + push.
   - Se repite cada vez que la cola baje a 2 o menos, hasta que Xavi pase capítulos nuevos. Los resúmenes tienen prioridad en la cola: en cuanto haya, salen antes que los animados.
   - Si no hay vídeo para un hueco (falla el lote), déjalo vacío y avísalo. NUNCA repitas un vídeo.
   - Cuando crees un lote animado, notifica a Xavi (lote creado y que puede pasarte capítulos 1 cuando quiera para volver a los resúmenes).
5. **Voz de los resúmenes (16/12)**: Qwen3-TTS con las voces fijas de `pipeline/resumen/voces/` (`VOZ = "qw"`, `VOZ_PERFIL`), elegida según la sinopsis:
   `misteriosa` (terror, suspense, drama oscuro), `locutor` (acción/épica; la favorita de Xavi y la de por defecto), `joven` (comedia, romance ligero, isekai desenfadado),
   `latino` (reserva). Nunca voz de chica. Música propia distinta en cada vídeo según el ambiente (`MUSICA`, ver pipeline/README.md). Los vídeos animados de reserva siguen con sus voces Supertonic (st5/st0/st4).
6. **Texto del post**: el nombre de la obra va en el texto y en el primer comentario, nunca en pantalla. El texto acaba con la pregunta para comentarios.
7. **Revisión semanal (cada lunes)**: sección 3.

## 1. Programar publicaciones (siempre)
Mantén programados en Metricool los huecos de **hoy y mañana a las 14:30 y 21:00**, saltando los que ya hayan pasado.
1. `getScheduledPosts` (blogId `7829643`, zona `Europe/Madrid`) para hoy y mañana. No dupliques huecos ocupados. Los borradores (`draft: true`) no cuentan.
2. Para cada hueco libre: `python3 pipeline/estado.py elegir <n>` (solo vídeos nunca publicados, en orden de alta).
3. `createScheduledPost` (blogId `7829643`), un post por hueco:
   - `media`: [url del vídeo en raw.githubusercontent.com]
   - `providers`: tiktok, instagram, youtube
   - `text`: el `texto` del vídeo; `firstCommentText`: su `primer_comentario`
   - `tiktokData`: {"title": titulo, "privacyOption": "PUBLIC_TO_EVERYONE", "isAigc": true, "autoAddMusic": false}
   - `instagramData`: {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": true}
   - `youtubeData`: {"title": titulo, "type": "short", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": false, "category": "ENTERTAINMENT", "tags": ["manhwa","manga","resumen","mangatracker"]}
   - `autoPublish`: true, `draft`: false
   - `publicationDate`: {"dateTime": "YYYY-MM-DDTHH:MM:00", "timezone": "Europe/Madrid"}
   Ojo: YouTube solo trata como Short los vídeos de hasta 3 min; los resúmenes duran ~2 min (si alguno pasa de 3 min, súbelo como "video").
4. Tras cada post correcto: `python3 pipeline/estado.py marcar <id> <YYYY-MM-DDTHH:MM>`.
5. Commit y push de `estado.json` (mensaje en español). Añade una línea al Historial.

## 2. Avisos
- Si algo falla (Metricool, GitHub), no lo dejes a medias: programa al menos los huecos de hoy y deja un resumen claro del problema. Notifícalo.
- Si el repo pasa de ~1,5 GB, avisa a Xavi.
- Al final escribe un resumen corto en español: publicaciones programadas (fecha, hora, obra) y cuántos vídeos quedan.

## 3. Revisión semanal (solo los lunes)
1. Métricas de los últimos 7 días en Metricool (`getAnalyticsDataByMetrics`, brandId `7829643`; TikTok `TKPO02, TKPO05, TKPO07, TKPO08, TKPO09, TKPO10`, y si puedes Instagram y YouTube).
2. Compara los resúmenes entre sí (obra, género, gancho, duración, hora) y saca 2–3 conclusiones concretas.
3. Escríbelo en `revisiones/<fecha>.md` (tabla + conclusiones + qué cambiar en los próximos resúmenes).
4. Notifica a Xavi el resumen (media de visitas vs la semana anterior, mejor y peor vídeo, qué cambiarías).

## 4. Cuando Xavi pasa capítulos nuevos (sesión en directo, no la tarea automática)
Sigue `pipeline/README.md` → "Hacer un resumen". Por cada vídeo: `videos/resumen_<obra>_cap1.mp4` + `pipeline/resumen/<obra>_cap1.py` +
`pipeline/resumen/<obra>_cap1_post.json`, y `python3 pipeline/estado.py alta resumen_<obra>_cap1 pipeline/resumen/<obra>_cap1_post.json`.
Los PDF y las imágenes del capítulo NO se suben al repo (es público y son de terceros).

## Historial
- 16/12/2026: Xavi aprueba el formato "resumen del capítulo 1" (voz de chico st5 natural, anuncio de la app en mitad con su grabación
  `procesadas/grabacion_2026-12-16_anuncio.mp4`, cierre con pregunta + app, nombre de la obra solo en el texto). Se vacía el repo (historial nuevo)
  y la cola queda con 3 resúmenes: doncella, casado, futuro. Ya programados en Metricool antes del cambio: 16/12 y 17/12 (vídeos animados antiguos).
- 16/12/2026: voces nuevas con Qwen3-TTS (gratis, Apache-2.0; Hugging Face permitido en la cuenta de Xavi): doncella=misteriosa, futuro=locutor, casado=joven.
- 16/12/2026: se recupera el código del estilo animado (`pipeline/satira/`, guía en `GUIA_ANIMADO.md`) como reserva: si quedan menos de 4, lote de 4 animados.
- 17/12/2026 (sesión en directo): la tarea de las 07:54 no llegó a ejecutarse (límite de uso). Programados a mano 18/12 14:30 (doncella) y 21:00 (casado).
- 17/12/2026: 3 resúmenes nuevos (Xavi pide que manden las imágenes, no los bocadillos): heroe (locutor), trigo (locutor), ataques (locutor). Cola: futuro, heroe, trigo, ataques.
- 18/12/2026 (tarea automática): 18/12 ya estaba programado. Programados 19/12 14:30 (futuro) y 21:00 (heroe). Cola: trigo, ataques (2).
- 18/12/2026: Xavi cambia el umbral del lote animado de reserva: se crea cuando `quedan` da 2 o menos (antes, menos de 4).
