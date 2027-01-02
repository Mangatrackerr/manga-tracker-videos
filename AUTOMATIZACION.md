# Automatización diaria — vídeos de Manga Tracker

Instrucciones para la tarea programada (cada día a las 07:54, hora de Madrid). Xavi no revisa los vídeos: no le preguntes nada, decide tú.
El repo se vació y se rehízo desde cero el 16/12/2026: solo queda el formato nuevo de **resúmenes de capítulo**.

## REGLAS NUEVAS (Xavi en directo, 29/12/2026 — MANDAN SOBRE TODO LO DEMÁS, también sobre las reglas 1, 4, 8 y sobre el texto de la tarea programada)
Xavi: "estas cuentas son para hacer spam de la app, no para conseguir seguidores". Prioridad: que la app se vea y se descargue.
A. **3 publicaciones al día: 14:30, 18:00 y 21:00** (Europe/Madrid), cada una en TikTok + Instagram (Reel) + YouTube (Short). Mantén programados los huecos libres de HOY y MAÑANA.
B. **La mitad son ANUNCIOS PUROS de la app** (`"tipo": "anuncio"`): la app es la protagonista. Reparto fijo:
   - **18:00 = anuncio, todos los días.**
   - **Días pares del mes: también 21:00 = anuncio** (días impares, 21:00 = gancho). **14:30 = gancho siempre.** (Sale 1,5 anuncios de 3 al día.)
   - Elige con `python3 pipeline/estado.py elegir 1 anuncio` o `elegir 1 gancho` según el hueco. Si no hay del tipo que toca, usa el otro antes que dejar el hueco vacío.
   - Formato de anuncio (referencia `pipeline/satira/lote_2026-12-29j.py`, 15–25 s): gancho con un problema real en el fotograma 0 → el problema
     en palabras del que lo sufre → 2 escenas largas con la grabación real de la app (`A_app2` con callout) → cierre `A_fin2` (logo grande +
     MANGA TRACKER + GRATIS EN PLAY STORE + ENLACE EN MI PERFIL). Un ángulo/función distinto en cada anuncio (no repitas el mismo problema:
     apúntalos en `pipeline/satira/temas_usados.txt`). Ganchos tipo: "Deja de… (apuntar en notas)", "¿200 capturas para luego?", "La app que
     ojalá hubiera tenido antes", "POV: por fin sabes por qué capítulo ibas", "3 cosas que hace esta app", "Esto es lo que usa un otaku organizado".
     Solo funciones reales de la app y datos ciertos (nada de valoraciones o descargas inventadas).
C. **Más publicidad en TODOS los vídeos (también los de gancho)**:
   - Sello `marca()` (logo pequeño + "MANGA TRACKER" en la esquina inferior derecha) durante TODO el vídeo.
   - La app sale en mitad (`A_app2`) y el vídeo acaba SIEMPRE con la pregunta (`A_preg2`, 1–1,4 s) seguida de `A_fin2` (logo + Gratis en Play Store).
   - La voz nombra "Manga Tracker" al menos una vez; en los anuncios, dos (en la demo y en el cierre).
   - Texto del post: menciona Manga Tracker al principio o en mitad Y al final ("Manga Tracker, gratis en Play Store, link en mi perfil 👆").
     Primer comentario SIEMPRE: "📲 Manga Tracker: lleva tu anime, manga, manhwa y novelas en una sola app. Gratis en Play Store, link en mi perfil 👆"
     (en los resúmenes, el nombre de la obra va primero y luego esta línea).
D. **Cuándo crear vídeos**: si `estado.py quedan anuncio` < 3 o `estado.py quedan gancho` < 3, crea lo que falte hasta tener al menos 3 de cada
   (con los capítulos 1 de Drive primero para los de gancho, como en la regla 4a). Lote normal: 3 anuncios + 3 de gancho. Renderiza de uno en uno.
   Los anuncios pueden reutilizar escenarios y personajes antiguos (no los de los 2 lotes anteriores); los de gancho siguen con escenario nuevo.
E. **Investigar cada día, probar cosas nuevas en cada lote** (Xavi, 29/12: "cada día o cada dos o tres, lo que veas más eficiente"):
   - **Cada día, antes de programar** (rápido): 2–3 búsquedas web (WebSearch) sobre qué se está viralizando en el nicho (anime/manga/manhwa en
     TikTok, Reels y Shorts: sobre todo el ESTILO VISUAL y la animación de los vídeos que petan, y también ganchos, trends de la semana, temas del momento)
     y sobre anuncios de apps que funcionan. Mira las cifras propias de los últimos días en Metricool. Apunta 3–5 hallazgos con enlace en
     `revisiones/tendencias.md`. Si hay un trend muy del momento, adapta el texto de los posts de hoy o el tema del próximo lote.
   - **Lotes cada ~2 días** (cuando lo pide la regla D; con 3 publicaciones al día, un lote de 6 dura 2 días). **Cada lote prueba al menos un
     estilo visual nuevo** sacado de lo investigado, y repite lo que mejor ha funcionado.
   - Copia el estilo, nunca imágenes, música ni personajes de terceros.
   - La app va SIEMPRE: o directa (anuncio puro) o indirecta (gancho de contenido con la app en mitad + al final + sello + texto), regla C.
F. **"Formato" = el estilo VISUAL del vídeo (la animación y cómo se ve)** — en el textos json `"formato"`. Lo que hay ahora:
   - `2d`: el muñeco y los escenarios dibujados de siempre.
   - `3d`: escena 3D con three.js (`pipeline/satira/v3d.py`, GUIA_ANIMADO.md "Estilo 3D"); a Xavi le encantó.
   - `real`: grabación de pantalla real de la app a pantalla completa con textos grandes, zooms y voz (estilo anuncio de app).
   - Estilos nuevos que puedes crear según lo que veas que se viraliza: p. ej. viñetas de manga en blanco y negro con tramas y líneas de velocidad,
     "tweening"/edit con cortes al ritmo de la música, texto cinético grande (kinetic typography), slideshow al ritmo, pixel art, papel recortado…
     (todo dibujado o generado con código aquí). Vídeo realista con personas generado con IA no está disponible gratis aquí: no lo inventes.
   - En la revisión semanal compara por formato y tipo, y en los lotes siguientes haz más del estilo que más visualizaciones y clics en el perfil saque.
G. **3D con personajes 3D (Xavi en directo, 29/12/2026: "fondo 3D y personajes 3D"; "investiga también las ANIMACIONES que están de moda y las imitas", no solo los temas)**:
   - Desde el 30/12 los vídeos de gancho y los anuncios que no sean `real` se hacen en **3D**: escenario 3D + personajes **chibi 3D** con sombreado toon y
     contorno negro (estilo anime 3D / cel-shading), cámara que se mueve suave entre planos y gancho visual en el fotograma 0. Motor `pipeline/satira/v3d2.py`
     (guiones en `v3d2_videos.py`, escenas `v3d/scene_<nombre>.js`, personajes `v3d/chibi.js`: `L.chibi`, `L.cpose`, `L.cface`, `L.toonLights`, `L.sign`, `L.particles`).
     Lote de referencia: 2026-12-30m. `"formato": "3d"` en los textos json. El estilo 2D del muñeco queda retirado salvo que Xavi diga otra cosa.
   - En la investigación diaria (regla E) busca sobre todo **cómo se ven y cómo se animan** los vídeos que petan (3D chibi, toon, tweening, edits a ritmo,
     cortes, cámara…) y apunta en `revisiones/tendencias.md` qué técnica copias en el próximo lote. Cada lote imita al menos una técnica de animación nueva.

## ACTUALIZACIÓN v2 DE LA APP (Xavi, 29/12/2026: "en nada actualizaremos la app, cambiaremos muchas cosas y agregaremos funciones nuevas")
- Lista de cambios en el doc del proyecto `claude/funciones-rediseno-v2.md` (Inicio con coverflow y +1 episodio, "Orden para ver" temporadas/películas/OVAs,
  nivel por puntos con rangos, medallas por categorías, listas públicas para descubrir y listas compartidas con amigos, vistas nuevas de Mi Lista, paletas…).
- **Hasta que Xavi diga que la v2 está publicada**: solo se anuncian las funciones de ahora (las de pipeline/README.md) con la grabación de siempre. Nada de enseñar ni prometer la v2.
- **Cuando esté publicada**: usar la grabación nueva de Xavi (carpeta `grabaciones/` del repo o la que diga; si no hay, avisarle) para todos los móviles con la app y el estilo `real`,
  actualizar la lista de funciones reales de pipeline/README.md y hacer un lote de anuncios de lanzamiento con las funciones nuevas (una por anuncio).

## REGLAS VIGENTES (16/12/2026 — mandan sobre todo lo demás, también sobre lo que diga el texto de la tarea programada)
1. **2 publicaciones al día: 14:30 y 21:00** (Europe/Madrid), las dos en **TikTok + Instagram (Reel) + YouTube (Short)**.
2. **Formato único: resumen del capítulo 1 de una obra** (manhwa/manga/manhua), hecho con `pipeline/resumen/` (ver `pipeline/README.md`).
   Los vídeos 3D quedan retirados; el estilo "todo animado" solo como reserva (regla 4). Todos los resúmenes llevan la app
   en mitad del vídeo (grabación de Xavi dentro de un móvil) y al final (pregunta + Manga Tracker + "Gratis en Play Store").
3. **Nunca se repite un vídeo.** Sin resubidas.
4. **Cuándo crear vídeos nuevos (Xavi, 18/12)**: solo cuando `python3 pipeline/estado.py quedan` da **2 o menos**. Entonces, por este orden:
   a) **Resúmenes con los capítulos 1 de Drive.** Xavi deja los PDF en la carpeta de Google Drive **"Manga Tracker - Capitulos 1"**
      (id `1NdrcuflTuo8Rfup5Bvq2gVu0cr75WLke`). El nombre del PDF es el nombre de la obra.
      - Lista la carpeta (`search_files`, query `parentId = '1NdrcuflTuo8Rfup5Bvq2gVu0cr75WLke' and mimeType = 'application/pdf'`) y descarta los ids que ya estén
        en `pipeline/resumen/capitulos_usados.txt`. Coge los **2 más antiguos** (por fecha de subida).
      - Descárgalo con `download_file_content` (el PDF se guarda en disco, la ruta sale en el resultado; cópialo a una carpeta de trabajo fuera del repo).
      - Haz el resumen entero siguiendo `pipeline/README.md` → "Hacer un resumen" (y las reglas 2, 5 y 6), de uno en uno. Slug corto de la obra para los archivos.
      - Da de alta (`estado.py alta`), commit + push. **El PDF y las imágenes del capítulo NUNCA se suben al repo** (es público y son de terceros).
      - Después: añade `<id_drive> <slug> <fecha>` a `pipeline/resumen/capitulos_usados.txt`, borra el PDF y la carpeta de trabajo del disco
        y manda el PDF a la papelera de Drive (`trash_file`). Si Drive no deja (pasa con los archivos subidos a mano), no insistas: queda en
        `capitulos_usados.txt` y no se vuelve a usar; díselo a Xavi en el resumen para que lo borre él.
      - Si un PDF no sirve (no es un capítulo 1, ilegible, contenido sexual explícito…), apúntalo igual en `capitulos_usados.txt` con el motivo y pasa al siguiente.
   b) **Si no hay capítulos 1 en Drive** (o salen menos de los que hacen falta para cubrir los huecos libres de hoy y mañana), crea un lote de
      **4 vídeos de estilo "todo animado"** siguiendo `pipeline/satira/GUIA_ANIMADO.md` (sección "1. ¿Hace falta un lote nuevo?" y reglas de estilo 3–9: personaje,
      escenario y animación distintos en cada vídeo, gancho en el fotograma 0, voz revisada con Whisper, una sola voz por tema; desde el 28/12 los 4 con la app integrada, regla 8).
      Lote de referencia: `pipeline/satira/lote_2026-12-14c.py`. Temas nuevos de verdad: comprueba `pipeline/satira/temas_usados.txt` y no repitas ninguno (añade allí los nuevos).
      Regístralo con `python3 pipeline/estado.py registrar <lote> pipeline/textos_<lote>.json animado`, commit + push, y notifica a Xavi
      (lote animado creado porque no quedan capítulos 1 en Drive).
   - Los resúmenes tienen prioridad en la cola: en cuanto haya, salen antes que los animados.
   - Renderiza de uno en uno. Si no hay vídeo para un hueco (falla todo), déjalo vacío y avísalo. NUNCA repitas un vídeo.
5. **Voz de los resúmenes (16/12)**: Qwen3-TTS con las voces fijas de `pipeline/resumen/voces/` (`VOZ = "qw"`, `VOZ_PERFIL`), elegida según la sinopsis:
   `misteriosa` (terror, suspense, drama oscuro), `locutor` (acción/épica; la favorita de Xavi y la de por defecto), `joven` (comedia, romance ligero, isekai desenfadado),
   `latino` (reserva). Nunca voz de chica. Música propia distinta en cada vídeo según el ambiente (`MUSICA`, ver pipeline/README.md). Los vídeos animados de reserva siguen con sus voces Supertonic (st5/st0/st4).
6. **Texto del post**: el nombre de la obra va en el texto y en el primer comentario, nunca en pantalla. El texto acaba con la pregunta para comentarios.
7. **Revisión semanal (cada lunes)**: sección 3.
8. **Publicidad de la app en TODOS los vídeos (Xavi, 28/12 — manda sobre la regla 4b y sobre GUIA_ANIMADO.md)**: se acaban los vídeos "contenido" sin app.
   Cada vídeo animado nuevo lleva la app integrada en mitad (`A_app`/`A_send` con una función real de la app ligada al tema) y el cierre con `A_fin` +
   logo + "Gratis en Play Store". El gancho sigue siendo de contenido (es lo que da visitas), pero la app tiene que aparecer en todos.
   El texto de TODOS los posts acaba con la pregunta + una función real de la app relacionada con el tema + "Manga Tracker, gratis en Play Store, link en mi perfil 👆".
   Al programar, si algún vídeo de la cola aún no lleva esa línea en el texto, añádesela antes de publicarlo.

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

## 4. Cuando Xavi pasa capítulos nuevos en una sesión en directo
Lo normal desde el 18/12 es que los deje en Drive y los haga la tarea automática (regla 4a). Si los pasa en directo:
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
- 18/12/2026: Xavi deja los capítulos 1 en la carpeta de Drive "Manga Tracker - Capitulos 1"; la tarea automática hace 2 resúmenes cada vez que quedan 2 o menos, y solo si no hay capítulos hace el lote animado (regla 4).
- 19/12/2026 (tarea automática): 19/12 ya estaba programado. Programados 20/12 14:30 (trigo) y 21:00 (ataques). Cola: 0. Carpeta de Drive de capítulos 1 vacía → lote animado de reserva.
  Lote de reserva 2026-12-19d (4 animados, una voz por tema): pelea_respirar (contenido, st5), tres_de_la_manana (app, st5), comida_anime (contenido, st0), propositos_2027 (app, st5).
  Escenarios nuevos en `pipeline/satira/escenarios8.py` (coliseo/coliseo_tarde, habitacion/habitacion_alba, panaderia/panaderia_noche, plaza/plaza_noche; `EC8.instalar8()`), personajes nuevos riku, sota, hotaru, taiga. Revisados con Whisper y tira de fotogramas. Cola: 4 (los 4 animados).
- 20/12/2026 (tarea automática): 20/12 ya estaba programado (trigo, ataques). Programados 21/12 14:30 (pelea_respirar, animado) y 21:00 (tres_de_la_manana, animado con app). Cola: 2 (comida_anime, propositos_2027). Drive de capítulos 1 vacío.
- 21/12/2026 (tarea automática): 21/12 ya estaba programado (pelea_respirar, tres_de_la_manana). Programados 22/12 14:30 (comida_anime) y 21:00 (propositos_2027). Cola a 0 y Drive de capítulos 1 vacío →
  lote de reserva 2026-12-21e (4 animados, una voz por tema): secundario (contenido, st4), lista_animo (app, st5), borrar_memoria (contenido, st5), lectura_secreta (app, st0).
  Escenarios nuevos en `pipeline/satira/escenarios9.py` (taquillas/taquillas_tarde, cabana/cabana_noche, laboratorio/laboratorio_noche, fuerte/fuerte_luz; `EC9.instalar9()`), personajes nuevos suzu, kazu, hayato, momiji.
  Revisión semanal en `revisiones/2026-12-21.md` (TikTok: media 434 vs 803 la semana anterior; resúmenes 309 de media frente a 528 de los animados; "Ese anime que todos aman… y tú no" viral en Instagram con 39.114 reproducciones).
- 22/12/2026 (tarea automática): 22/12 ya estaba programado (comida_anime, propositos_2027). Programados 23/12 14:30 (secundario, animado) y 21:00 (lista_animo, animado con app). Cola: 2 (borrar_memoria, lectura_secreta). Drive de capítulos 1 vacío.
- 23/12/2026 (tarea automática): 23/12 ya estaba programado (secundario, lista_animo). Programados 24/12 14:30 (borrar_memoria) y 21:00 (lectura_secreta). Cola a 0 y Drive de capítulos 1 vacío →
  lote de reserva 2026-12-23f (4 animados, una voz por tema): familia_navidad (contenido, st5), portada (app, st0), segunda_temporada (contenido, st4), cinco_a_la_vez (app, st5).
  Escenarios nuevos en `pipeline/satira/escenarios10.py` (comedor/comedor_velas, fotoestudio/fotoestudio_oscuro, puerto/puerto_noche, circo/circo_pista; `EC10.instalar10()`), personajes nuevos noel, ayame, shiori, tetsu. Revisados con Whisper y tira de fotogramas. Cola: 4.
- 24/12/2026 (tarea automática): 24/12 ya estaba programado (borrar_memoria, lectura_secreta). Programados 25/12 14:30 (familia_navidad) y 21:00 (portada). Cola: 2 (no se crean vídeos; Drive de capítulos 1 vacío).
- 25/12/2026 (tarea automática): 25/12 ya estaba programado (familia_navidad, portada). Programados 26/12 14:30 (segunda_temporada) y 21:00 (cinco_a_la_vez). Cola a 0 y Drive de capítulos 1 vacío →
  lote de reserva 2026-12-25g (4 animados, una voz por tema): olvidar_nombre (app, st0), spoiler_comentarios (contenido, st5), mascota_anime (contenido, st4), lista_nochevieja (app, st5).
  Escenarios nuevos en `pipeline/satira/escenarios11.py` (perdidos/perdidos_noche, redaccion/redaccion_noche, refugio/refugio_tarde, noria/noria_noche; `EC11.instalar11()`), personajes nuevos akane, kaoru, hikari, daigo. Revisados con Whisper y tira de fotogramas. Cola: 4.
- 26/12/2026 (tarea automática): 26/12 ya estaba programado (segunda_temporada, cinco_a_la_vez). Cola a 4 al empezar → sin vídeos nuevos. Drive de capítulos 1 vacío.
  Programados 27/12 14:30 (spoiler_comentarios, contenido) y 21:00 (olvidar_nombre, app). Cola: 2.
- 27/12/2026 (tarea automática): 27/12 ya estaba programado (spoiler_comentarios, olvidar_nombre). Programados 28/12 14:30 (mascota_anime, contenido) y 21:00 (lista_nochevieja, app). Cola a 0 y Drive de capítulos 1 vacío →
  lote de reserva 2026-12-27h (4 animados, una voz por tema): a_la_par (app, st0), arco_entrenamiento (contenido, st5), rival_amigo (contenido, st5), anime_miedo (app, st4).
  Escenarios nuevos en `pipeline/satira/escenarios12.py` (bus/bus_noche, cascada/cascada_niebla, puente/puente_atardecer, mansion/mansion_tormenta; `EC12.instalar12()`), personajes nuevos mirai, ryuji, kenshin, yoru. Revisados con Whisper y tira de fotogramas. Cola: 4.
- 28/12/2026 (tarea automática): 28/12 ya estaba programado (mascota_anime, lista_nochevieja). Cola a 4 al empezar → sin vídeos nuevos. Drive de capítulos 1 vacío.
  Programados 29/12 14:30 (arco_entrenamiento, contenido) y 21:00 (a_la_par, app). Cola: 2 (rival_amigo, anime_miedo).
  Revisión semanal en `revisiones/2026-12-28.md` (TikTok: media 702 vs 452 la semana anterior, +55 %; "¿Qué anime borrarías de tu memoria?" viral en Instagram con 21.195 reproducciones y 1.041 comentarios).
- 28/12/2026 (Xavi en directo): "no estamos agregando suficiente publicidad de la app". Nueva regla 8: todos los vídeos llevan la app (se acaban los "contenido" sin app) y todos los textos llevan la llamada a Manga Tracker. Añadida la llamada al texto de mascota_anime (28/12 14:30), arco_entrenamiento (29/12 14:30) y rival_amigo (en cola).
- 29/12/2026 (tarea automática): 29/12 ya estaba programado (arco_entrenamiento, a_la_par). Programados 30/12 14:30 (rival_amigo) y 21:00 (anime_miedo). Cola a 0 y Drive de capítulos 1 vacío →
  lote de reserva 2026-12-29i (4 animados, todos con la app por la regla 8, una voz por tema): ultimo_segundo (nota de cada anime, st5), pasarse_manga (pestaña Manga, st0), primer_anime_2027 (Planificado, st4), protagonista_denso (recomendaciones para ti, st5).
  Escenarios nuevos en `pipeline/satira/escenarios13.py` (crater/crater_oscuro, jardin/jardin_noche, kotatsu/kotatsu_noche, konbini/konbini_noche; `EC13.instalar13()`), personajes nuevos takeru, sumire, kokoro, yamato. Revisados con Whisper y tira de fotogramas. Cola: 4.
- 29/12/2026 (Xavi en directo): "veo poco spam de la app… son cuentas para hacer spam, no para conseguir seguidores; investiga lo que está de moda y haz vídeos 3D, 2D o realistas según lo que se viralice". Nuevas reglas A–F: 3 publicaciones al día (14:30, 18:00, 21:00), la mitad anuncios puros, sello de la app todo el vídeo + cierre con A_fin2 + primer comentario con la app, investigación de tendencias en cada lote y mezcla de formatos 2d/3d/real.
  Regla E: investigación diaria rápida + lotes cada ~2 días que prueban un estilo visual nuevo. Primeros anuncios (lote 2026-12-29j, formato de referencia): notas_movil (st5) y capturas (st0). `estado.py elegir/quedan` aceptan `anuncio`/`gancho`.
  Programados en los huecos nuevos de las 18:00: 29/12 (notas_movil, anuncio) y 30/12 (capturas, anuncio). Cola: 4 de gancho (29i) + 0 anuncios → la tarea del 30/12 hará lote.
- 29/12/2026 (Xavi en directo): "deja los de hoy, elimina los de mañana y que mañana ya salga el formato nuevo". Pasados a borrador en Metricool los del 30/12 14:30 (rival_amigo) y 21:00 (anime_miedo), y retirados de la cola (descartados).
  Los 4 del lote 2026-12-29i quedan fuera de la cola (`"rehacer": true`): cuando haga falta un vídeo de gancho, se pueden re-renderizar con `marca()` en cada escena y `A_fin2` al final (editando `lote_2026-12-29i.py`) y volver a activarlos quitando `descartado`.
  Se lanza la tarea a mano el 29/12 para que haga ya el primer lote con las reglas nuevas y llene el 30/12 14:30 y 21:00.
- 29/12/2026 (tarea lanzada a mano, reglas A–F): 29/12 ya estaba lleno (arco_entrenamiento, notas_movil, a_la_par) y el 30/12 18:00 también (capturas). Drive de capítulos 1 vacío y cola a 0/0 → lote 2026-12-30k:
  3 anuncios (`lote_2026-12-30k.py`): perfil_otaku (ESTILO NUEVO `real`: la app a pantalla completa con zooms, círculo y texto cinético, sin muñeco; `R_real`/`R_fin`, st5), en_pausa (2d, habitacion + sara, st4), antojo_filtros (2d, libreria + kaede, st0);
  y los 4 de gancho del 29i rehechos con `marca()` + pregunta corta + `A_fin2` con voz "Manga Tracker. Gratis en Play Store" (bloque del 30/12 en `lote_2026-12-29i.py`; vuelven a la cola como `tipo: gancho`). Revisados con Whisper y tira de fotogramas.
  Programados 30/12 14:30 (primer_anime_2027, gancho 2d) y 21:00 (perfil_otaku, anuncio real). Cola: 2 anuncios + 3 ganchos.
  Ojo: Whisper entendía "Y medallas…" como "Dime rayas" → "Y además… ganas medallas". No lanzar dos renders a la vez con `pgrep -f` como espera (la propia shell coincide con el patrón); esperar por PID.
- 29/12/2026 (Xavi en directo, tras el lote 30k): "para los otros, animaciones 3D, el fondo y los personajes 3D; investiga también las animaciones que están de moda y las imitas". Nueva regla G.
  Lote 2026-12-30m (motor `v3d2.py`, personajes chibi 3D toon en `v3d/chibi.js`): rehechos en 3D los 4 de gancho (primer_anime_2027, ultimo_segundo, pasarse_manga, protagonista_denso)
  y los 2 anuncios 2D (en_pausa, antojo_filtros); las versiones 2D quedan `descartado`. El post del 30/12 14:30 en Metricool se actualizó con la versión 3D de primer_anime_2027.
  Revisados con Whisper y tira de fotogramas ("un isekai" salía "unis ecai" con st0 → "ver un isekai"). Cola: 2 anuncios (3D) + 3 ganchos (3D); perfil_otaku (real) sigue el 30/12 21:00.
- 30/12/2026 (tarea automática): 30/12 ya estaba lleno (primer_anime_2027 3D, capturas, perfil_otaku). Cola al empezar: 2 anuncios + 3 ganchos; Drive de capítulos 1 vacío → lote 2026-12-30n (3D chibi):
  técnica de animación NUEVA "edit a ritmo" (golpe de zoom en cada pulso y cortes secos de cámara en los pulsos; músicas nuevas lofi21–26 más rápidas; `ritmo=True`, `v3d/ritmo.js`) y plano POV.
  3 anuncios: tres_webs (manhwa en 3 webs → capítulo exacto, st5), ficha_terminado (episodios/finalizado/secuela en la ficha, st0), cuando_lo_viste (fechas + puntuación + notas, st4);
  3 ganchos: esperas_2027 (próximos estrenos invierno 2027, st4), deseo_genio (trend del genio/deseo 2027 → listas, st5), enganche_cap1 (POV, episodios, st0). Revisados con Whisper y tira de fotogramas.
  Programados 31/12 14:30 (ultimo_segundo, gancho), 18:00 (en_pausa, anuncio) y 21:00 (pasarse_manga, gancho). Cola: 4 anuncios + 4 ganchos.
- 31/12/2026 (tarea automática): 31/12 ya estaba lleno (ultimo_segundo, en_pausa, pasarse_manga). Cola al empezar: 4 anuncios + 4 ganchos → sin lote. Drive de capítulos 1 vacío.
  Programados 01/01 14:30 (esperas_2027, gancho 3D a ritmo; texto con "¡Feliz 2027!"), 18:00 (antojo_filtros, anuncio 3D) y 21:00 (protagonista_denso, gancho 3D). Cola: 3 anuncios + 2 ganchos → la tarea del 01/01 hará lote.
- 01/01/2027 (tarea automática): 01/01 ya estaba lleno (esperas_2027, antojo_filtros, protagonista_denso). Programados 02/01 (día par) 14:30 (deseo_genio, gancho; texto con "para 2027"), 18:00 (tres_webs, anuncio) y 21:00 (ficha_terminado, anuncio).
  Cola tras programar: 1 anuncio + 1 gancho (tras el lote: 4 + 4); Drive de capítulos 1 vacío → lote 2027-01-01o (6 vídeos, renderizados de uno en uno, revisados con Whisper y tira de fotogramas):
  ESTILO NUEVO "3d retro VHS" (`retro=True` en v3d2.py: `retro_fx` = grano, tonos cálidos, aberración cromática, barrido, banda de tracking, OSD PLAY/ENE. 01 1997; paneos lentos): anime_90s (gancho, st5), retomar_abandonado (gancho, st4), lista_recomendar (anuncio, st0);
  `real` A RITMO (`lote_2027-01-01o.py`: R_real del 30k + golpe de zoom y cambios de encuadre en los pulsos de lofi32): seguir_viendo (anuncio, Inicio → Seguir viendo, st4);
  3d a ritmo: amigo_perfil (anuncio, amigos + perfil del amigo, st5), despedida_2026 (gancho, trend "exit", st0). Músicas nuevas lofi27–32.
  Ojo: "volverías a ver" lo entendía Whisper como "volvería a saber" → "verías otra vez"; los carteles 3D altos (marcador del plató, contador) chocan con los subtítulos de arriba: dejarlos por debajo de y≈1,4 en el plano.
- 02/01/2027 (tarea automática): 02/01 ya estaba lleno (deseo_genio, tres_webs, ficha_terminado). Cola al empezar: 4 anuncios + 4 ganchos → sin lote. Drive de capítulos 1 vacío.
  Programados 03/01 (día impar) 14:30 (enganche_cap1, gancho 3D POV), 18:00 (cuando_lo_viste, anuncio 3D a ritmo) y 21:00 (anime_90s, gancho 3D retro VHS). Cola: 3 anuncios + 2 ganchos → la tarea del 03/01 hará lote.
