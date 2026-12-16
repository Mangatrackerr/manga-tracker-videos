# Automatización diaria — vídeos de Manga Tracker

Instrucciones para la tarea programada (cada día a las 07:54, hora de Madrid). Xavi no revisa los vídeos: no le preguntes nada, decide tú.
El repo se vació y se rehízo desde cero el 16/12/2026: solo queda el formato nuevo de **resúmenes de capítulo**.

## REGLAS VIGENTES (16/12/2026 — mandan sobre todo lo demás, también sobre lo que diga el texto de la tarea programada)
1. **2 publicaciones al día: 14:30 y 21:00** (Europe/Madrid), las dos en **TikTok + Instagram (Reel) + YouTube (Short)**.
2. **Formato único: resumen del capítulo 1 de una obra** (manhwa/manga/manhua), hecho con `pipeline/resumen/` (ver `pipeline/README.md`).
   El estilo "todo animado", los vídeos 3D y la alternancia contenido/app quedan retirados. Todos los resúmenes llevan la app
   en mitad del vídeo (grabación de Xavi dentro de un móvil) y al final (pregunta + Manga Tracker + "Gratis en Play Store").
3. **Nunca se repite un vídeo.** Sin resubidas.
4. **Los resúmenes solo se pueden hacer con los capítulos que pasa Xavi** (PDF). La tarea automática NO crea vídeos por su cuenta:
   - Si `python3 pipeline/estado.py quedan` da **menos de 4**, envía a Xavi una notificación pidiéndole más capítulos 1 (di cuántos quedan y hasta qué día llega la cola).
     Esto sustituye al antiguo "si quedan menos de 6, crea un lote".
   - Si no hay vídeo para un hueco, déjalo vacío y avísalo. NUNCA repitas un vídeo.
5. **Texto del post**: el nombre de la obra va en el texto y en el primer comentario, nunca en pantalla. El texto acaba con la pregunta para comentarios.
6. **Revisión semanal (cada lunes)**: sección 3.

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
