# Guía del estilo TODO ANIMADO (recuperada del repo antiguo, 16/12/2026)

Solo se usa como RESERVA cuando no hay resúmenes (ver AUTOMATIZACION.md, regla 4). De aquí valen las reglas de estilo (3–9) y el proceso de lote.
Lo que diga AUTOMATIZACION.md sobre horarios, cola y avisos manda sobre esto.

# Automatización diaria — vídeos de Manga Tracker

Instrucciones para la tarea programada (se ejecuta cada día a las 07:54 hora de Madrid). Xavi no revisa los vídeos: no le preguntes nada, decide tú.

## REGLAS VIGENTES (decididas por Xavi el 14/11/2026 — mandan sobre todo lo demás)
1. **2 publicaciones al día: 14:30 y 21:00** (Europe/Madrid), las dos en **TikTok + Instagram (Reel) + YouTube (Short)**. Se acabaron los huecos de 10:00, 19:00 y 22:00.
2. **Nunca se repite un vídeo ni un tema.** No hay resubidas. De cada tema se hace **UNA sola versión** con la voz que mejor le encaje:
   chico 1 = `st5`, chica 1 = `st0`, chica 5 = `st4` (las dos chicas que gustan a Xavi). Reparte las voces de forma variada a lo largo del lote.
3. **[ANULADA 28/12: ahora TODOS llevan la app, ver regla 8 de AUTOMATIZACION.md]** ~~La mitad de los vídeos NO son publicidad~~: contenido puro de anime/manga/manhwa (dato, ranking, polémica, pregunta) SIN demo de la app,
   SIN nombrar Manga Tracker en la voz y SIN "Gratis en Play Store" en el vídeo ni en el texto. Cierre: solo el logo pequeño 1 s, o nada.
   La otra mitad sí lleva la app, pero integrada en la historia (no como anuncio final). Alterna: un día el de 14:30 es "contenido" y el de 21:00 "app", al día siguiente al revés.
4. **Vídeos que inciten a comentar y compartir**: debates ("¿A o B?"), tops discutibles, "etiqueta a tu amigo que…", "di uno peor", preguntas con respuesta fácil.
   Termina siempre con una pregunta clara para comentarios. El texto del post también acaba con esa pregunta.
5. **Gancho corto**: la primera frase ≤ 8 palabras, en pantalla en el segundo 0, sin introducción ni saludo. Duración total 15–25 s.
6. **Revisión semanal (cada lunes)**: ver sección 4.
7. **ESTILO VARIADO (decidido por Xavi el 16/11/2026 — obligatorio desde ahora)**: en CADA vídeo cambian el **personaje**, el **escenario** y la **animación**.
   Nunca dos vídeos seguidos con el mismo personaje ni el mismo escenario. Se acabó el chico de la sudadera morada en la habitación para todo.
   - Personaje: `MO.set_look(**LOOKS[nombre])` (`pipeline/satira/looks.py`). Hay 5 (kenji, yuna, aiko, taro, mika); crea looks nuevos en cada lote
     combinando `hair_style` (short, spiky, curly, long, bob, ponytail, buns), `top` (hoodie, tee, tank, jacket, uniform, chef, sweater),
     `bottom` (jeans, skirt, shorts, track), colores de piel/pelo/ropa, `glasses`, `hat` (cap, bandana, headband, chef), `apron`, `lashes`. La voz debe cuadrar con el personaje (chico st5; chica st0/st4).
   - Escenario: `pipeline/satira/escenarios.py` (`EC.instalar()`; ramen, cocina, cine, cine_hall, biblio, biblio_mesa, montana, cielo, estadio, podio),
     cada uno con cámara a la deriva y animación ambiental propia. Dibuja escenarios NUEVOS en cada lote (función base + función `_amb`, añadir a `SCEN`):
     un escenario principal + una variante por vídeo, relacionados con el tema.
   - Animación: props dibujados propios del tema con `dict(k="draw", fn=..., front=bool)` (en `animado.A`), entradas corriendo (`run_until`/`xmove`), etc.
   - Cierre: `A_preg2(pregunta, escenario)` = la pregunta sobre el escenario del propio vídeo difuminado (no el fondo de rayos de siempre).
   - Lote de referencia: `pipeline/satira/lote_2026-11-20x.py` (el más completo: 10 personajes, 20 escenarios de `escenarios2.py`, gancho con `punch`).
8. **RETENCIÓN (pedido por Xavi el 20/11/2026)**: en el fotograma 0 ya tiene que estar pasando algo llamativo (un camión que cruza, un tren, una bola de energía,
   un contador disparado, un libro que explota en páginas...) y la primera escena entra con `punch(...)` (golpe de cámara). El texto grande del gancho
   aparece ya en el segundo 0 (`t=-0.12`). Temática distinta en cada vídeo (no repetir temas de lotes anteriores).
9. **VOZ HUMANA (20/11/2026)**: escribe la línea de voz con pausas naturales (comas y "…" donde una persona respiraría), números en letra y nombres
   extranjeros con su pronunciación en `M.SUBS` (p. ej. Kamehameha→"Kamejaméja", Ghibli→"Guíbli", hawaiano→"jawaiano").
   Comprueba SIEMPRE la voz transcribiendo el audio final con Whisper (modelo `sherpa-onnx-whisper-small` de los releases de k2-fsa en GitHub,
   Hugging Face está bloqueado) y corrige lo que se entienda mal antes de publicar.

10. **ESTILO 3D (pedido por Xavi el 01/12/2026: "me encanta")**: vídeos con escena 3D real (three.js renderizado con Chromium headless) + capa 2D,
   voz de chico (`st5`), gancho en el segundo 0 y la app al final (móvil con la app + logo + "Gratis en Play Store"). Motor: `pipeline/satira/v3d.py`
   (guiones en `v3d_videos.py`, escenas en `pipeline/satira/v3d/scene_<nombre>.js`, base común `v3d/lib3d.js`). Cada vídeo, un escenario 3D distinto.
   Lote 2026-12-01d3 (11 vídeos, todos "app") programado del 02/12 14:30 al 07/12 14:30 (adelantado por Xavi el 02/12), por delante de los lotes 27z y 01a.
   Mientras Xavi no diga otra cosa, los vídeos 3D llevan todos la app (su petición del 01/12), así que la alternancia contenido/app no se aplica a ellos.

## 0. Preparación
1. Clona el repo `Mangatrackerr/manga-tracker-videos` (si no está ya) y trabaja en él.
2. Lee `pipeline/README.md`: estilo, voces, música, subtítulos, cierre.
   Estilo preferido: **"TODO ANIMADO" VARIADO** (regla 7: personaje, escenario y animación distintos en cada vídeo; referencia `pipeline/satira/lote_2026-11-16v.py`). Base técnica: chico de cuerpo entero `pipeline/satira/monigote2.py`, kit `pipeline/satira/animado.py`: `A(...)`, `A_app`, `A_send`, `A_fin`).
   Lote de referencia: `pipeline/satira/lote_2026-11-16v.py` (el antiguo 13an ya no sirve de modelo visual). Voces Supertonic 3 (`pipeline/satira/voz_viva.py`, sin retoque de tono).
   Música lo-fi original (`pipeline/satira/lofi.py`), una distinta por vídeo, `MUSIC_VOL = 0.2`.
   Para los vídeos de "contenido" (sin app) no uses `A_app` ni `A_send` con la app; cierra con `A_fin` sin el texto "Gratis en Play Store" (o sin `A_fin`).

## 1. ¿Hace falta un lote nuevo?
Ejecuta `python3 pipeline/estado.py quedan` (nº de temas nuevos sin publicar). **Si quedan 2 o menos Y no hay capítulos 1 sin usar en Drive** (ver AUTOMATIZACION.md, regla 4; vigente desde el 18/12/2026), crea un lote nuevo HOY
(haya o no grabaciones nuevas). Si hay grabaciones nuevas en `grabaciones/`, úsalas para las escenas de la app; si no, usa la más reciente de `procesadas/`.
1. Monta el entorno (sección "Montaje del entorno" del README). Fuentes: `pipeline/*.ttf` → `pipeline/fonts/`. Logo: `pipeline/logo.png`.
2. Grabación nueva: si pesa mucho o va a 60 fps, recomprímela a 30 fps sin audio (CRF 25). Analízala (fotogramas a 1/s) y haz un mapa segundo a segundo.
   Evita pantallas de carga y el final con la barra de notificaciones.
3. Copia `pipeline/satira/lote_2026-11-16v.py` a `pipeline/satira/lote_<fecha>X.py` (cambia `LOTE`, `SRC_VIDEO`, temas).
   **8–10 temas, la mitad "contenido" y la mitad "app"**, cumpliendo las reglas 3–5. Cada tema con UNA voz: genera solo esa versión
   (adapta el `__main__` para que cada tema tenga su voz fija y el archivo salga como `videos/<lote>_<tema>_<chico|chica>.mp4`).
   Usa SOLO funciones reales de la app y SOLO datos ciertos y comprobables. Nada de imágenes de anime ni logos de terceros. Nada de destellos rápidos.
   Fotogramas de prueba antes del render completo (`chk`).
4. `pipeline/textos_<lote>.json`: por tema (clave = nombre sin número) `titulo` (≤90 car.) y `texto`:
   - "contenido": texto + pregunta para comentarios + 4–6 hashtags (incluye #parati). SIN mención a la app.
   - "app": texto + pregunta + "Manga Tracker, gratis en Play Store, link en mi perfil 👆" + 4–6 hashtags.
   Añade también `"tipo": "contenido"` o `"tipo": "app"`.
5. Renderiza UNO A UNO (en paralelo da OOM). Revisa una tira de fotogramas de cada vídeo.
6. `python3 pipeline/estado.py registrar <lote> pipeline/textos_<lote>.json animado`.
7. Si usaste una grabación nueva, muévela a `procesadas/` (`git mv`). Borra los `.srt` sobrantes de `videos/`.
8. Commit y push (mensaje en español).

## 2. Programar publicaciones (siempre)
Mantén programados en Metricool los huecos de **hoy y mañana a las 14:30 y 21:00** (Europe/Madrid), saltando los que ya hayan pasado.
1. `getScheduledPosts` (blogId `7829643`, zona `Europe/Madrid`) para hoy y mañana. No dupliques huecos ocupados.
   Los posts en borrador (`draft: true`) no cuentan: son versiones repetidas que se desactivaron el 14/11.
2. Para cada hueco libre: `python3 pipeline/estado.py elegir <n>` (solo devuelve temas nunca publicados, una versión por tema).
   Respeta la alternancia contenido/app de la regla 3 cuando haya donde elegir.
   Si no hay vídeos suficientes, crea un lote (sección 1) antes de seguir; si eso falla, deja el hueco vacío y avísalo (NUNCA repitas un vídeo).
3. `createScheduledPost` (blogId `7829643`), un post por hueco:
   - `media`: [url del vídeo en raw.githubusercontent.com]
   - `providers`: tiktok, instagram, youtube
   - `text`: el `texto` del vídeo
   - `tiktokData`: {"title": titulo, "privacyOption": "PUBLIC_TO_EVERYONE", "isAigc": true, "autoAddMusic": false}
   - `instagramData`: {"type": "REEL", "showReelOnFeed": true, "isAiGenerated": true}
   - `youtubeData`: {"title": titulo, "type": "short", "privacy": "public", "madeForKids": false, "isAiGeneratedContent": false, "category": "ENTERTAINMENT", "tags": ["anime","manga","manhwa","mangatracker"]}
   - `autoPublish`: true, `draft`: false
   - `publicationDate`: {"dateTime": "YYYY-MM-DDTHH:MM:00", "timezone": "Europe/Madrid"}
4. Tras cada post correcto: `python3 pipeline/estado.py marcar <id> <YYYY-MM-DDTHH:MM>`.
5. Commit y push de `estado.json`.

## 3. Avisos
- Si algo falla (render, Metricool, GitHub), no lo dejes a medias: programa al menos los huecos de hoy con vídeos nuevos ya existentes y deja un resumen claro del problema.
- No borres vídeos de `videos/`. Si el repo pasa de ~2 GB, avisa a Xavi.
- Al final escribe un resumen corto en español: lote creado (si hay), publicaciones programadas (fecha, hora, tema, voz, contenido/app).

## 4. Revisión semanal (solo los lunes)
1. Saca de Metricool las métricas de TikTok de los últimos 7 días (`getAnalyticsDataByMetrics`, brandId `7829643`,
   métricas `TKPO02, TKPO05, TKPO07, TKPO08, TKPO09, TKPO10`; si `TKPO13`/`TKPO15` traen datos, inclúyelos). Si puedes, también Instagram y YouTube.
2. Compara: vídeos "contenido" vs "app", tipo de gancho, voz, hora. Saca 2–3 conclusiones concretas.
3. Escríbelo en `revisiones/<fecha>.md` (tabla + conclusiones + qué cambias en el próximo lote) y aplica esos cambios en esta guía si hace falta.
4. Envía a Xavi una notificación con el resumen (media de visitas de la semana vs la anterior, mejor y peor vídeo, qué vas a cambiar).

## Historial
- 13/11/2026: lote animado 2026-11-13an (10 temas × 2 voces).
- 14/11/2026: se pasa a 2 vídeos/día sin repeticiones. Las versiones repetidas ya programadas del 14 al 18/11 se pusieron en borrador en Metricool.
  Lote 2026-10-11 marcado como `descartado` (anuncio puro antiguo).
- 14/11/2026: lote 2026-11-14p (10 temas, 5 contenido + 5 app, una voz por tema) aprobado por Xavi y programado del 17/11 21:00 al 22/11 14:30.
  Quedan 8 temas sin publicar del lote satírico 2026-11-12i (todos "app"): úsalos intercalados con contenido nuevo cuando se cree el próximo lote.
- 16/11/2026: revisión semanal (`revisiones/2026-11-16.md`). Cambios para el próximo lote: mayoría "contenido" (6 + 3–4 app) porque lo que queda es todo "app";
  pregunta final cerrada y de una palabra ("¿A o B?", "di un número") en pantalla los últimos 3–4 s; nada de "¿Lo sabías?"; algún ranking incompleto adrede ("falta el nº 1, dilo tú").
- 16/11/2026: lote de prueba 2026-11-16v (5 temas de contenido, cada uno con personaje, escenario y animación distintos). A Xavi le gustan: es el estilo
  obligatorio desde ahora (regla 7). Programado intercalado con lo que había: los nuevos a las 14:30 del 17 al 21/11 y los antiguos corridos a las 21:00
  (y del 22 al 24/11). Programación cubierta hasta el 24/11 21:00.
- 20/11/2026: a petición de Xavi se vació la cola: los 8 vídeos antiguos programados (lote 14p, mismo personaje y escenario) pasaron a borrador en Metricool
  y se marcaron `descartado`, igual que los 8 sin publicar del lote satírico 12i. Se mantuvieron los 2 del lote variado 16v (20/11 y 21/11 a las 14:30).
  Lote nuevo 2026-11-20x: 10 temas (4 contenido + 6 app), cada uno con personaje, escenario, temática y animación distintos, gancho visual en el fotograma 0,
  voz mejorada (`voz_viva.py`: tomas de duración rara descartadas, finales sin cortar, pausas no idénticas, aire de habitación) y revisada con Whisper.
  Programado del 20/11 21:00 al 25/11 21:00.
- 21/11/2026 (tarea automática): lote 2026-11-21y, 8 temas (4 contenido + 4 app) ya ordenados para la alternancia (26/11 14:30 app → 29/11 21:00 app).
  Personajes nuevos en `looks.py` (momo, hana, rio, yui, takumi, iris, kuro, nami) y 8 escenarios nuevos + variante en `escenarios3.py`
  (futuro, campo, despacho/niebla, huerto, lavanderia, pizzeria, pabellon, sakura; `EC3.instalar3()`). Nota: `estado.py registrar` con estilo animado
  reordena los temas de una sola voz; tras registrar se dejó la cola en el orden del JSON de textos.
- 23/11/2026: revisión semanal (`revisiones/2026-11-23.md`). TikTok 458 visitas/vídeo (−44 %), Instagram 787 (+34 %). Cambios para el próximo lote:
  preguntas finales tipo "dilo tú" / "completa el top" / "di uno peor" (son las que traen comentarios), vídeos de "contenido" con opinión discutible
  (no solo dato curioso + "elige uno"), mantener gancho en el fotograma 0. Huecos 23–24/11 ya estaban cubiertos; quedan 8 temas (lote 21y) sin programar.

- 27/11/2026 (tarea automática): lote 2026-11-27z, 8 temas (4 contenido + 4 app) ya ordenados para la alternancia (30/11 14:30 app → 03/12 21:00 app).
  Preguntas finales tipo "dilo tú" / "di un número" (revisión del 23/11) y un contenido abiertamente polémico ("tu anime favorito está sobrevalorado").
  Personajes nuevos en `looks.py` (goro, rina, kenta, chiho, aya, sho, kana, yuto) y 8 escenarios nuevos + variante en `escenarios4.py`
  (aldea, tribunal, planeta/planeta_rojo, desvan, kiosco, nevada/nevada_alba, gimnasio, aula/aula_tarde; `EC4.instalar4()`).
  Voz: "Ash" a secas lo entiende Whisper como "hasta" → usar "Ash Kétchum"; "One Punch Man" → "El manga Wan Panch Man" (sin contexto sale "Juan").
  Programados 28/11 14:30 (shojo_chicos, app) y 21:00 (conan_nombre, contenido).
- 30/11/2026: revisión semanal (`revisiones/2026-11-30.md`). TikTok 705 visitas/vídeo (+54 %), Instagram 906 (+15 %), pero ningún vídeo rompe y casi no hay comentarios.
  Cambios para el próximo lote: más voz de chico (rinde más en IG), 2–3 temas "explicativos útiles" que se guarden (lo que más guardados/compartidos trae), nada de cierres
  "¿A o B? Solo uno" con personajes. Programados 01/12 14:30 (namek_cinco_minutos, contenido) y 21:00 (lista_pendientes, app). Quedan 4 temas: el próximo lote toca mañana.
- 01/12/2026 (tarea automática): lote 2026-12-01a, 8 temas (4 contenido + 4 app) ya ordenados para la alternancia (04/12 14:30 app → 07/12 21:00 app).
  Aplicada la revisión del 30/11: mitad voz de chico (4 st5, 2 st0, 2 st4), 2 explicativos para guardar (capitulo_tomo, ova_ona, cierre "GUÁRDALO"),
  cierres "dilo tú" / "di un número", un tema de temporada (lista_navidad) y uno de comentario fácil (primer_anime_edad).
  Personajes nuevos en `looks.py` (haru, saki, daichi, yuki, mio, ryo, emi, tomo) y 8 escenarios nuevos + variante en `escenarios5.py`
  (imprenta, videoclub, guarida/guarida_luz, salon_nav, bosque/bosque_lluvia, festival, retro, faro; `EC5.instalar5()`).
  Voz: "Di un opening" lo entiende Whisper como "Y un opening" → "Dime… un ópening". Clips: manga 72.0–74.6 (a partir de 75 sale la carga de Manhwa),
  mis listas 105.0–107.4 (en 107.5 entra una lista cargando). Programados 02/12 14:30 (estreno_no_te_enteraste, app) y 21:00 (ash_25_anos, contenido).
- 01/12/2026 (Xavi en directo): le encantó la prueba 3D ("la torre de tu manga") y pidió 10 más, todos con escenario distinto, voz de chico, gancho y la app al final.
  Lote 2026-12-01d3 (estilo `3d`, motor `v3d.py`): torre_manga, gacha, laberinto, montana, isla, ascensor, reloj_arena, sistema_solar, ring_amigos, tetris_semana, tesoro.
  Cada uno revisado con Whisper y tira de fotogramas. Programados en Metricool del 03/12 14:30 al 08/12 14:30 (ya marcados en estado.json).
  Lo siguiente en la cola: lo que quedaba de 27z (one_punch_webcomic, nota_baja) y el lote 01a.
- 02/12/2026 (Xavi en directo): pidió ver ya los 3D. Se adelantó todo el lote 01d3 dos huecos (02/12 14:30 torre_manga → 07/12 14:30 tesoro)
  y los dos de 27z que tocaban hoy pasaron detrás: estreno_no_te_enteraste 07/12 21:00 y ash_25_anos 08/12 14:30. Cola cubierta hasta el 08/12 14:30.
- 07/12/2026: revisión semanal (`revisiones/2026-12-07.md`). TikTok 637 visitas/vídeo (−10 %), Instagram 1.368 (+50 %, 111 comentarios en anime_sobrevalorado). Cambios para el próximo lote:
  3 temas de opinión polémica y 1–2 de "elige solo tres", menos "di un número"; si hay más 3D, intercalarlos con contenido. Programado 08/12 21:00 (nota_baja, app). Quedan 9 temas;
  el siguiente hueco (09/12 14:30) toca app y el de las 21:00 contenido. Repo en 1,9 GB en disco (aviso a Xavi al pasar de 2 GB).
- 10/12/2026 (tarea automática): programados 11/12 14:30 (abandonar, app) y 21:00 (ova_ona, contenido). Quedaban 3 temas → lote 2026-12-10b, 8 temas (4 contenido + 4 app).
  Aplicada la revisión del 07/12: 3 de opinión polémica (final_arruino, manga_mejor_anime, popular_no_aguantas), 1 "elige solo tres" (equipo_tres), un solo "di un número"
  (anio_en_anime), 1 explicativo para guardar (one_shot), 2 que piden etiquetar a un amigo (amigo_ya_la_vere, amigo_invisible). Voces: 4 st5, 2 st0, 2 st4.
  Personajes nuevos en `looks.py` (airi, shin, kaede, kei, hina, sara, jun, nao) y 8 escenarios nuevos + variante en `escenarios6.py`
  (mirador, teatro/teatro_vacio, parque/parque_tarde, libreria, ruinas/ruinas_niebla, plato/plato_azul, mercadillo, acuario/acuario_azul; `EC6.instalar6()`).
  Cola ya ordenada en estado.json para alternar: 12/12 14:30 openings (c) · 21:00 vacio_post_anime (app) · 13/12 anio_en_anime (app) · primer_anime_edad (c) · 14/12 final_arruino (c) ·
  amigo_ya_la_vere (app) · 15/12 one_shot (app) · equipo_tres (c) · 16/12 manga_mejor_anime (c) · amigo_invisible (app) · 17/12 14:30 popular_no_aguantas (c; aquí se rompe la alternancia:
  el siguiente lote debe empezar por un "app" para el 17/12 21:00 y seguir 18/12 contenido → app). Voz: "Diciembre" a secas sale "Visiembre" en Whisper → "Llega diciembre".
  Clip nuevo: perfil de un amigo (estadísticas) 121.45 fijo → "15 Viendo" 0.81/0.46. Ojo: en los props `u` va en SEGUNDOS desde que aparece el prop.
- 11/12/2026 (tarea automática): programados 12/12 14:30 (openings, contenido) y 21:00 (vacio_post_anime, app). Quedan 9 temas: no hace falta lote nuevo.
- 12/12/2026 (tarea automática): programados 13/12 14:30 (anio_en_anime, app) y 21:00 (primer_anime_edad, contenido). Quedan 7 temas: no hace falta lote nuevo.
- 13/12/2026 (tarea automática): programados 14/12 14:30 (final_arruino, contenido) y 21:00 (amigo_ya_la_vere, app). Quedan 5 temas: el lote nuevo toca mañana (debe empezar por un "app" para el 17/12 21:00).
- 14/12/2026 (tarea automática): programados 15/12 14:30 (one_shot, app) y 21:00 (equipo_tres, contenido). Revisión semanal (`revisiones/2026-12-14.md`): TikTok 775 visitas/vídeo (+14 %),
  Instagram 2.278 (+65 %) porque "openings" rompió (19.761 visitas y 808 comentarios en IG; sin él, 933). La voz de chico rinde más (TikTok 858 vs 693). Quedaban 3 temas → lote 2026-12-14c,
  8 temas (4 contenido + 4 app) ya ordenados para la alternancia (17/12 21:00 app → 21/12 14:30 contenido): 3 con la fórmula de "openings" ("dime un X que te sabes / que te hace llorar":
  ending_memoria, escena_lloras, frase_memoria), 1 polémico (anime_antes), 1 debate (velocidad_x2) y en los de app pregunta personal ("dime el tuyo"); sin "di un número". Voces: 5 st5, 2 st0, 1 st4.
  Personajes nuevos en `looks.py` (koji, gen, fumi, rei, toshi, natsu, yua, akira) y 8 escenarios nuevos + variante en `escenarios7.py`
  (autocine, estudio/estudio_rojo, parada/parada_noche, museo, consulta, circuito, convencion/convencion_cierre, dojo; `EC7.instalar7()`).
  Ojo: `hair_style="ponytail"` con voz de chico parece chica; `hat="cap"` con pelo corto también tapa los ojos. Voz: "¿Qué anime has visto…" Whisper lo oye "anime me has" → "¿Qué anime… has visto…".
  Repo en ~2,0 GB en disco (.git 1,0 GB + vídeos 1,0 GB): avisado a Xavi.
- 15/12/2026 (tarea automática): programados 16/12 14:30 (manga_mejor_anime, contenido) y 21:00 (amigo_invisible, app). Quedan 9 temas: no hace falta lote nuevo.
- 16/12/2026 (tarea automática): programados 17/12 14:30 (popular_no_aguantas, contenido) y 21:00 (mil_veces, app). Quedan 7 temas: no hace falta lote nuevo.

---

# Pipeline de vídeos promocionales — Manga Tracker

Receta para convertir una grabación de pantalla de la app en varios vídeos verticales (TikTok / Reels / Shorts) con voz en off, subtítulos karaoke, música de fondo y cierre con logo. Todo es offline y gratuito.

## Archivos (en este proyecto, carpeta claude/pipeline-videos/)
- `make_video.py` — motor de render. Función `make(name, title, scenes, end_show, voice, music, outdir)`.
- `synth_music.py` — genera 8 pistas de música originales (m1..m8.wav) con semillas fijas. Normalizar después a -13.5 LUFS.
- `logo_png_base64.txt` — logo redondo con aro morado (460x460 PNG) en base64 → decodificar a `logo.png`.

## Montaje del entorno (cada sesión empieza de cero)
```bash
mkdir -p work && cd work   # copiar aquí make_video.py, synth_music.py
base64 -d logo_png_base64.txt > logo.png
pip install --break-system-packages kokoro-onnx soundfile scipy fonttools brotli
mkdir kokoro && cd kokoro
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.onnx
curl -sSLO https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin
cd ..
# Fuentes (raw.githubusercontent está bloqueado; usar npm)
mkdir fonts && cd fonts && npm pack @fontsource/luckiest-guy @fontsource/montserrat && for t in *.tgz; do mkdir -p ${t%.tgz}; tar xzf $t -C ${t%.tgz}; done && cd ..
python3 - <<'EOF'
from fontTools.ttLib import TTFont; import glob
f=TTFont(glob.glob("fonts/*luckiest*/package/files/luckiest-guy-latin-400-normal.woff2")[0]); f.flavor=None; f.save("fonts/LuckiestGuy.ttf")
f=TTFont(glob.glob("fonts/*montserrat*/package/files/montserrat-latin-900-normal.woff2")[0]); f.flavor=None
for r in f["name"].names:
    if r.nameID in (1,4,16): r.string="MTBlack"
    if r.nameID in (2,17): r.string="Regular"
    if r.nameID==6: r.string="MTBlack-Regular"
f["OS/2"].usWeightClass=400; f.save("fonts/Montserrat-Black.ttf")
EOF
mkdir music && cd music && python3 ../synth_music.py && for i in 1 2 3 4 5 6 7 8; do ffmpeg -v error -y -i m$i.wav -af loudnorm=I=-13.5:TP=-1.5 -ar 44100 n$i.wav; done && cd ..
```
Copiar la grabación como `in.mp4` (o exportar `SRC_VIDEO=/ruta/video.mp4`).

## Proceso por grabación
1. Extraer fotogramas (1/s, y a 2/s en las zonas con acciones) y mapear qué pantalla sale en cada segundo. Las grabaciones son VFR: elegir inicios de escena cuando la pantalla ya ha cargado (no en el "Populares ahora" vacío).
2. Cortar el final si sale la barra de notificaciones / overlay de grabación.
3. Escribir 6–8 temas distintos. Cada escena = `(inicio_seg, fin_seg, "frase")`; la voz marca la duración y el vídeo se acelera (máx 2.2x) o ralentiza (máx 1.35x + congelado) para encajar.
4. Llamar `make()` dos veces por tema: voz "chico" y voz "chica". Música distinta por tema (n1..n8).
5. Renderizar UNO A UNO (en paralelo da OOM con ~3 GB por ffmpeg).
6. Revisar con una tira de fotogramas: cierre oscurecido, subtítulos legibles, sin pantallas de carga.

## Estilo fijado (aprobado por Xavi)
- 1080x1920, 30 fps, H.264 CRF 18, AAC 192k, -14 LUFS.
- Fondo: el propio vídeo difuminado y oscurecido a los lados; se recorta la barra de estado (34 px arriba del original 386x850).
- Título gancho arriba (Luckiest Guy 84, caja morada #7B3FE4), hasta el cierre.
- Subtítulos karaoke: Montserrat Black 112, blanco, contorno negro 10, sombra morada, palabra activa amarilla (#FFE14D) con "pop"; grupos de ≤12 caracteres.
- Música a volumen 0.32 con sidechain (baja cuando habla la voz), fade in 0.4 s / out 1.3 s.
- Cierre ~4.5 s: último fotograma congelado, difuminado y oscurecido + logo + "MANGA TRACKER" + "GRATIS EN PLAY STORE" (amarillo) + "ENLACE EN MI PERFIL".
- Voces Kokoro, speed 1.0: chico = `em_santa`; chica = 0.5·`ef_dora` + 0.5·`af_heart`.
- Pronunciación: Manga Tracker→"Manga Tráker", trackear→"trakear", manhwa→"manjua", manhua→"manjúa", top tier→"top táier", Play Store→"Plei Stor".

## Ejemplo de escenas (grabación del 11-oct, 101 s)
```python
make("02_que_veo_hoy_chico","¿QUÉ VEO HOY?",[
 (31.8,33.6,"¿No sabes qué ver hoy?"),
 (33.6,37.2,"Filtra por género: misterio, deportes,"),
 (37.2,41.0,"isekai, reencarnación, romance… lo que te apetezca."),
 (41.8,47.5,"Y Manga Tracker te enseña justo lo que buscas.")],
 "Descárgala gratis en Play Store. ¡El enlace está en mi perfil!","chico","music/n2.wav","out")
```
Temas que funcionaron: Todo en una app · ¿Qué veo hoy? (filtros) · ¿Por qué capítulo ibas? · Añade cualquier serie · Haz tu top tier · ¿Cuánto anime has visto? · ¿No sabes qué leer? · Manga Tracker en 30 s.

Funciones reales de la app (no inventar otras): buscar anime/manga/manhwa/manhua/novelas, filtros por género y demografía, Mi Lista con estados (viendo, completado, en pausa, abandonado, planificado) y episodio exacto, listas personalizadas públicas/privadas, ficha con sinopsis/valoración/géneros, recomendaciones para ti, nuevos capítulos, amigos, estadísticas, medallas/logros, 6 idiomas.

Enlace Play Store: https://play.google.com/store/apps/details?id=com.mangatracker.app


## Estilo gancho (aprobado por Xavi el 7/11/2026 — PREFERIDO)
Vídeos tipo "anuncio indirecto": empiezan con algo interesante y la app aparece como solución. Motor: `pipeline/gancho/engine.py`.
Lote de ejemplo (20 temas): `pipeline/gancho/lote_2026-11-07g.py`. Necesita el mismo entorno (kokoro, fuentes, música n1..n8).
- Estructura: **gancho** (dato cierto / pregunta / test, 0–3 s) → **escalada** → **giro** (problema con el que te identificas) → **demo** de la app en un móvil
  (con círculo amarillo + etiqueta sobre el dato, `callout=(x, y, texto, tiempo)` en fracciones del fotograma ORIGINAL de la grabación) → **cierre** con pregunta para comentar + logo + "Gratis en Play Store".
- Fondo morado animado con partículas (rojo para los giros), tipografía Luckiest Guy con sombra, efectos de sonido (boom, whoosh, pop, ticks), música 0.30 con sidechain, karaoke abajo.
- Primitivas: `S_counter` (número con anillo), `S_grid` (rejilla que se llena), `S_cards` (tarjetas que caen), `S_text` (texto grande, con cambio a rojo + burbujas),
  `S_strike` (tachar y corregir), `S_options` (test A/B/C/D), `S_chat` (burbujas de chat), `S_versus` (A vs B), `S_quad` (2x2), `S_countdown` (3-2-1),
  `S_phone(a, b, mode="fit"|"play", rate, callout, slide)` (la grabación entre a y b s dentro del móvil; `mode="play", rate=0` = imagen fija), `S_end`.
- Cada escena: `([índices de líneas de voz], primitiva, cola_extra)`. Tiempos: float = segundos desde el inicio de la escena; `(k, dt)` = inicio de la línea k + dt; `(k, dt, f)` = + f·duración de la línea k.
- Líneas: `(texto en pantalla, texto para la voz)` — en la voz los números van en letra. Pronunciación extra en `engine.py` (`M.SUBS`).
- Sin imágenes de anime ni logos de terceros. Solo datos ciertos o cuentas sencillas (p. ej. 365 × 24 min ≈ 146 h).
- Clips útiles de `procesadas/grabacion_2026-11-02.mp4` (s): estrenos 1.2–5.5 · ficha+añadir 13.5–17.5 · inicio 19.5–24 · filtros 26.6–28.8 (demografía y=0.854, isekai 0.32/0.589) ·
  comedia 32–38 · buscar con pestañas 47.5 (Novelas 0.87/0.165) · episodios 62–66 · manga/manhwa 72–80 · Mi Lista 90.1–92.6 (Ep. 7 0.09/0.594) · ficha 12 ep. 97.3 ·
  añadir a top tier 98–99.8 · mis listas 105–108.2 · amigo 121.3–124.5 · perfil fijo 127.75 (167 0.22/0.487, 120 0.13/0.60, 38 0.5/0.60) · estados fijo 129.5 (completado 0.80/0.388, en pausa 0.80/0.452, abandonado 0.80/0.515) · medallas fijo 131.0 (10/12 0.875/0.182).


## Estilo satírico (aprobado por Xavi el 13/11/2026 — PREFERIDO)
Basado en el trend de explainers satíricos animados ("¿Sabías que…?" con tono irónico). Motor: `pipeline/satira/engine_satira.py`.
- Estructura: **GANCHO potente 0–5 s** (`Sc_hook`: icono grande + cifra/contador + sello; dato de industria, noticia reciente o curiosidad,
  aunque no sea del nicho) → **sátira** con el personaje plano (`Sc_hud` con medidores/sellos, `Sc_question` con HUD que no acierta, `Sc_reveal` "invento™" en pedestal)
  → **app en el móvil** (`Sc_phone` con callout) → **"Mándaselo a…"** (`Sc_ambassador`) → cierre `Sc_end`.
- Subtítulos ARRIBA palabra a palabra; las palabras entre *asteriscos* salen en amarillo. Fondos de rayos (`pal`: gold/blue/pink/green/red/purple).
- Personaje: `personaje.py` (expresiones neutral/smug/confused/shock/proud/cry, gafas, banda). Iconos: `iconos.py` (todo dibujado, sin imágenes de terceros).
- Voz: Supertonic 3 (modelo en `pipeline/supertonic/`, se descarga de
  https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2; `pip install sherpa-onnx pyworld`).
  `voz_viva.patch(M)`: frase a frase, 4 tomas y se elige la más expresiva; texto con ¡! ¿? y "…" para dar vida. El retoque de tono (WORLD) está DESACTIVADO porque sonaba robótico.
- Música: `python3 pipeline/satira/lofi.py` genera lofi1..lofi20 (originales). Una distinta por vídeo, volumen 0.2.
- Nada de destellos/parpadeos rápidos (vídeo del episodio de Porygon). Solo datos comprobados; nada de tragedias reales (p. ej. Kyoto Animation) como gancho.


## Estilo TODO ANIMADO (aprobado por Xavi el 13/11/2026 — EL PREFERIDO)
Igual que el satírico (gancho fuerte 0–5 s, voces Supertonic st5 / st0 / st4, lo-fi original, subtítulos arriba) pero el chico aparece de cuerpo entero
y cada frase tiene su acción. Muñeco: `pipeline/satira/monigote2.py` (cabeza dibujada, pelo de una pieza, brazos/piernas de goma: las poses solo dicen dónde
van manos y pies; poses en `MO.P`). Kit: `pipeline/satira/animado.py`: `A(fondo, [K(t, pose, expr, manos, phone=...)], props=[...], fx=[...])`.
Fondos: room, street, stage, bedroom, blur, rays:<color>. Props: sofa, desk, bed, tv, calendar (seq), books (torre), clock, icon, big, pill, counter, stamp,
rain (money/cards/confetti), phone_tiles, grid, timer. Fx: qmarks, stars, hearts, notes, zzz, bulb, sparkle. Finales: `A_app`, `A_send`, `A_fin`.
Revisar siempre una tira de fotogramas de cada vídeo antes de darlo por bueno (textos que choquen con subtítulos, sellos ilegibles, escenas largas sin cambios).


## Estilo VARIADO (aprobado por Xavi el 16/11/2026 — EL PREFERIDO, obligatorio)
Igual que "todo animado" pero en cada vídeo cambian personaje, escenario y animación. Referencia: `pipeline/satira/lote_2026-11-16v.py`.
- Personajes: `pipeline/satira/looks.py` + `MO.set_look(**look)` (pelo, ropa, piel, gafas, gorra/pañuelo, delantal, pestañas). `MO.set_look()` sin argumentos = el chico de siempre.
- Escenarios: `pipeline/satira/escenarios.py` (`EC.instalar()` antes de crear escenas; nombre + ":blur" = versión difuminada para el cierre).
  Cada escenario = imagen base (W+120 x H+120) + animación ambiental; la cámara se mueve sola. Las capas semitransparentes se pintan en una capa aparte (ya lo hace `bg`).
- Props libres: `dict(k="draw", fn=lambda im, T, u: ..., front=True|False)`.
- Cierre sin app: `A_preg2(pregunta, escenario, sub=...)`.
- Entorno extra: además de lo de siempre, `make_video.py` necesita el modelo Kokoro en `pipeline/kokoro/` aunque no se use (se carga al importar).


## Lote 2026-11-20x: retención + voz más humana (20/11/2026 — referencia actual)
- `pipeline/satira/escenarios2.py`: 20 escenarios nuevos (carretera/isekai, playa/playa_tarde, metro/anden, prado/prado_noche, cafe/cafe_mesa,
  barco/barco_noche, azotea/callejon, gala/gala_escenario, observatorio/espacio, karaoke/karaoke_esc). `EC2.instalar2()` los registra.
  Hoja de contacto: `python3 pipeline/satira/escenarios2.py hoja.jpg`.
- `looks.py`: 10 personajes nuevos (ren, leilani, sora, kaito, nora, hiro, jin, mei, luna, dai).
- `lote_2026-11-20x.py`: `punch(escena)` = golpe de cámara al empezar; `A_app2(a, b, escenario, callout)` = móvil con la app sobre el escenario del vídeo;
  `A_preg2(..., logo=True)` = pregunta final con logo pequeño en los vídeos con app; props nuevos (camión, portal, bola de energía, corona, cazamariposas,
  libro que suelta páginas, móvil con scroll vertical, copa, podio top 3...).
- Voz (`voz_viva.py`): se descartan las tomas de duración rara, los finales ya no se cortan, pausas ligeramente distintas entre frases y "aire" de fondo.
- Revisión obligatoria: `python3 pipeline/satira/revisar_voz.py videos/<vídeo>.mp4` (Whisper) + tira de fotogramas a 2/s.
- La fuente Luckiest Guy no tiene "≈": escribe "CASI" en su lugar.


## Lote 2026-11-21y (21/11/2026)
- `pipeline/satira/escenarios3.py`: 8 escenarios nuevos con variante (futuro/futuro_noche, campo/campo_noche, despacho/niebla, huerto/huerto_noche,
  lavanderia/lavanderia_noche, pizzeria/pizzeria_noche, pabellon/pabellon_vacio, sakura/sakura_noche). `EC3.instalar3()`; hoja: `python3 pipeline/satira/escenarios3.py hoja.jpg`.
- `looks.py`: 8 personajes nuevos (momo, hana, rio, yui, takumi, iris, kuro, nami). Ojo: `hat="cap"` con coleta tapa los ojos; usa bandana/headband.
- `lote_2026-11-21y.py`: props nuevos (ropa que sale volando, mancha de pintura que cambia de color, ratón robot, balón chutado al horizonte, portería que se aleja,
  burbujas de chat, pergamino-lista, remolino de pétalos, lupa, manzanas que caen, cuaderno negro, remate de voleibol con ondas, marcador).


## Lote 2026-11-27z (27/11/2026)
- `pipeline/satira/escenarios4.py`: 8 escenarios nuevos con variante (aldea/aldea_noche, tribunal/tribunal_noche, planeta/planeta_rojo, desvan/desvan_noche,
  kiosco/kiosco_noche, nevada/nevada_alba, gimnasio/gimnasio_noche, aula/aula_tarde). `EC4.instalar4()` (registra también los de escenarios3); hoja: `python3 pipeline/satira/escenarios4.py hoja.jpg`.
- `looks.py`: 8 personajes nuevos (goro, rina, kenta, chiho, aya, sho, kana, yuto).
- `lote_2026-11-27z.py`: props nuevos (tira de película con relleno tachado, tijeras, mazo de juez con ondas, medidor de HYPE, cuenta atrás 5:00 que no avanza, aura,
  grietas de lava, cajas "PENDIENTE" que se apilan, folletos volando, burbujas de spoiler, copa, saco de boxeo disparado, bocetos simple/trabajado, examen con nota, estrellas de valoración).
- Clips extra de `procesadas/grabacion_2026-11-02.mp4`: perfil fijo 129.5 → Planificado 0.80/0.577; ficha fija 97.3 → valoración ★ 0.47/0.316; estrenos 1.2–5.5 (título 0.42/0.082).
- Montaje: el modelo Supertonic tiene que quedar con sus archivos directamente en `pipeline/supertonic/` (no en la subcarpeta del tar).



## Lote 2026-12-01a (01/12/2026)
- `pipeline/satira/escenarios5.py`: 8 escenarios nuevos con variante (imprenta/imprenta_noche, videoclub/videoclub_noche, guarida/guarida_luz, salon_nav/salon_nav_noche,
  bosque/bosque_lluvia, festival/festival_noche, retro/retro_noche, faro/faro_noche). `EC5.instalar5()` (registra también los de escenarios3 y 4); hoja: `python3 pipeline/satira/escenarios5.py hoja.jpg`.
- `looks.py`: 8 personajes nuevos (haru, saki, daichi, yuki, mio, ryo, emi, tomo). Ojo: `hat="cap"` con pelo de punta también tapa los ojos.
- `lote_2026-12-01a.py`: props nuevos (hojas impresas disparadas, revista semanal, capítulos que se apilan en un tomo, lluvia de cintas de vídeo, cinta con etiqueta,
  tele tachada, portátil con wifi, bola de energía, pergamino, balanza héroe/villano, remolino, regalo que se abre, lista con casillas, roca rodando, ecualizador,
  botón SALTAR INTRO con dedo, cartel FIN que cae, créditos, ruleta de edad).
- Clips de `procesadas/grabacion_2026-11-02.mp4` sin pantallas de carga: manga 72.0–74.6 (pestaña Manga 0.46/0.165) · mis listas 105.0–107.4 (0.40/0.35) ·
  inicio 19.5–24 (Recomendaciones para ti 0.28/0.795) · perfil fijo 129.5 → Abandonado 0.80/0.515.


## Estilo 3D (01/12/2026 — le encanta a Xavi)
Escena 3D real con three.js r160 (UMD, `build/torre3d/three.min.js`, sale de `npm install three@0.160.0`) renderizada fotograma a fotograma en Chromium headless
(`--use-angle=swiftshader`, ~0,5 s/fotograma a 1080x1920). Encima, la capa 2D del motor de siempre (textos, subtítulos, móvil con la app, cierre con logo).
- Pasos por vídeo: `python3 pipeline/satira/v3d.py <nombre> voz` (voz st5 cacheada en `build/v3d/vcache` + `timeline.json`) →
  `node pipeline/satira/v3d/render.js <nombre>` (fotogramas en `build/v3d/<nombre>/frames`) → `python3 pipeline/satira/v3d.py <nombre> render`
  (sale `videos/2026-12-01d3_<nombre>_chico.mp4`). Prueba rápida de cámara: `node pipeline/satira/v3d/render.js <nombre> 0 99999 24` (1 de cada 24).
- Guion (`v3d_videos.py`): líneas (pantalla, voz), capa 2D por escena (`big`/`pill`/`stamp`/`count`, textos a partir de y=560 porque arriba van los subtítulos;
  no repetir en 2D lo que ya pone un cartel 3D), clip de la app y pregunta final. La penúltima línea es la de la app; la última, la pregunta.
- Escena (`v3d/scene_<nombre>.js`): `V3D.run(L => {...; return {update(t), keys:[[t,[pos],[mira]],...], orbit, shake, fov}})`; tiempos de escena en `L.S[i]`
  (`s0`, `line`, `ldur`). Ayudas en `lib3d.js`: persona low-poly (`L.person`, `L.walk`), texturas de texto (`L.label`), degradados, etc.
- Ojo: la cámara no debe atravesar objetos (usa varios fotogramas clave siguiendo el camino), los carteles de doble cara salen en espejo por detrás
  (usa dos planos), y las luces puntuales/foco de three r160 necesitan intensidades altas (cientos).
- Voz: "isekái" lo entiende Whisper como "y se cae" → "el isekai"; "manhwa"/"manhua" salen ambos como "manjua" (normal).
- Primera prueba: `prueba3d_torre.py` + `torre3d/` (la torre de tu manga).


## Lote 2026-12-10b (10/12/2026)
- `pipeline/satira/escenarios6.py`: 8 escenarios nuevos con variante (mirador/mirador_noche, teatro/teatro_vacio, parque/parque_tarde, libreria/libreria_noche,
  ruinas/ruinas_niebla, plato/plato_azul, mercadillo/mercadillo_noche, acuario/acuario_azul). `EC6.instalar6()` (registra también los de escenarios3, 4 y 5); hoja: `python3 pipeline/satira/escenarios6.py hoja.jpg`.
- `looks.py`: 8 personajes nuevos (airi, shin, kaede, kei, hina, sara, jun, nao).
- `lote_2026-12-10b.py`: props nuevos (hojas de calendario arrancándose, burbujas con números, castillo de naipes que se derrumba, pulgar abajo, copa que se agrieta,
  burbujas de chat, palomas que salen volando, librito que suelta páginas, pila de tomos, manos zombi, tres cartas que se dan la vuelta con iconos, candado,
  libro que cae con ondas, viñetas que se llenan, micrófono con notas, marcador de debate, regalos que saltan, taza que cae, corazones del público, termómetro de HYPE, boca con cremallera).
- Clips de `procesadas/grabacion_2026-11-02.mp4`: perfil de un amigo con estadísticas fijo 121.45 (15 Viendo 0.81/0.46) · mi perfil fijo 127.75 (100 Completados 0.73/0.487).
- En los props `draw`, `u` son segundos desde que aparece el prop (no una fracción de la escena). Los sellos (`stamp`) en color oscuro no se leen sobre escenarios oscuros.


## Lote 2026-12-14c (14/12/2026)
- `pipeline/satira/escenarios7.py`: 8 escenarios nuevos con variante (autocine/autocine_noche, estudio/estudio_rojo, parada/parada_noche, museo/museo_noche,
  consulta/consulta_noche, circuito/circuito_noche, convencion/convencion_cierre, dojo/dojo_noche). `EC7.instalar7()` (registra también los de escenarios3–6); hoja: `python3 pipeline/satira/escenarios7.py hoja.jpg`.
- `looks.py`: 8 personajes nuevos (koji, gen, fumi, rei, toshi, natsu, yua, akira).
- `lote_2026-12-14c.py`: props nuevos (flecha de repetir con contador x1→x10, palomitas que saltan, corazón que crece con +1, vinilo con notas, barras openings/endings,
  créditos con botón SIGUIENTE tachado, monitor de latidos que se queda plano, paraguas que sale volando, barra de progreso "AHÍ VIENE", caja de pañuelos, tele de tubo que cae,
  vitrina con cinta de vídeo, pantalla plana, tarta con 12 velas, recetas volando, receta "EL DE SIEMPRE", velocímetro x2, botón x2 pulsado, bocadillo que chilla,
  bandera de cuadros, tres siluetas PROTA/VILLANO/SECUNDARIO, trazo de pincel, lápida que se graba, batería de ánimo) y `chat(...)` genérico.
- Clips: Mi Lista 90.1–92.6 (Ep. 0.09/0.594), ficha + añadir 13.5–17.5 (sin callout), perfil fijo 127.75 (100 Completados 0.73/0.487), mis listas 105.0–107.4.


## Lote 2026-12-19d (19/12/2026, reserva: no quedaban capítulos 1 en Drive)
- `pipeline/satira/escenarios8.py`: 4 escenarios nuevos con variante (coliseo/coliseo_tarde, habitacion/habitacion_alba, panaderia/panaderia_noche, plaza/plaza_noche). `EC8.instalar8()` (registra también los de escenarios3–7); hoja: `python3 pipeline/satira/escenarios8.py hoja.jpg`.
- `looks.py`: 4 personajes nuevos (riku, sota, hotaru, taiga).
- `lote_2026-12-19d.py`: props nuevos (choque de bolas de energía, medidor de AIRE, ¡CLAP!, cartel K.O., móvil con scroll de manhwa, despertador digital 23:40→03:00, bol de ramen que cae, onigiris que botan, pan que brilla con ¡CRUNCH!, platos ANIME vs REAL, tablillas 2026→2027, tarjetas de pausa apiladas, checklist).
- Ojo: lo que se dibuja a la derecha no debe pasar de x≈1050 (el contador de 4 cifras se salía y no se veía el "7").


## Lote 2026-12-21e (21/12/2026, reserva: no quedaban capítulos 1 en Drive)
- `pipeline/satira/escenarios9.py`: 4 escenarios nuevos con variante (taquillas/taquillas_tarde, cabana/cabana_noche, laboratorio/laboratorio_noche, fuerte/fuerte_luz). `EC9.instalar9()` (registra también los de escenarios3–8); hoja: `python3 pipeline/satira/escenarios9.py hoja.jpg`.
- `looks.py`: 4 personajes nuevos (suzu, kazu, hayato, momiji).
- `lote_2026-12-21e.py`: props nuevos (foco que pasa del PROTA al SECUNDARIO, cronómetro de 5 MIN con barra "TODO EL CAPÍTULO", barras PROTA vs SECUNDARIO, silueta que se borra en píxeles, carpetas con caras PARA LLORAR/PARA REÍR/ÉPICAS, nube con lluvia y pañuelos, medidor de ánimo :( → :D, cerebro con barra BORRANDO… %, tele que se enciende con EPISODIO 1, tarjetas con candado GIRO FINAL/¿QUIÉN MUERE?, botón OTRA VEZ con flechas, dedo en los labios ¡SHHH!, barra de brillo 100 %→1 %, móvil que se gira a calculadora con ojos que asoman).
- Ojo: Whisper entendió "¿Día triste?" como "Di a triste" → "¿Un día triste?". Todo lo que se dibuja a la derecha, centrado en x≈720–740 para no pasar de x≈1050.


## Lote 2026-12-23f (23/12/2026, reserva: no quedaban capítulos 1 en Drive)
- `pipeline/satira/escenarios10.py`: 4 escenarios nuevos con variante (comedor/comedor_velas, fotoestudio/fotoestudio_oscuro, puerto/puerto_noche, circo/circo_pista). `EC10.instalar10()` (registra también los de escenarios3–9); hoja: `python3 pipeline/satira/escenarios10.py hoja.jpg`.
- `looks.py`: 4 personajes nuevos (noel, ayame, shiori, tetsu).
- `lote_2026-12-23f.py`: props nuevos (petardo navideño con confeti, reloj 0:00→10:00 con palabras girando, abuelo dormido en el butacón con zetas, portada que se rasga ¡ENGAÑO!, portada rosa que se gira a DRAMA, portada seria con espada y ¡JAJA!, barco TEMPORADA 2 que se aleja, tele CONTINUARÁ… + SILENCIO, cartel 1→3 AÑOS con telarañas, móvil de noticias T2: NADA, malabares de 5 pantallas, tarjetas LUN–VIE, dos siluetas que se funden ¿DE CUÁL ERA?).
- Clips: ficha fija 97.3 (NOTA 0.47/0.316), Mi Lista 90.1–92.6 (EPISODIO 0.09/0.594).
- Ojo: Whisper entendía "Manga Tracker" como "manga trae que" con la voz st0 → en la línea de voz "En Manga Tráquer… miras…" (pausa después de la marca) y ya sale bien.
- `estado.py registrar` con estilo animado reordena por voces: se reordenó estado.json a mano para que salga primero familia_navidad (25/12).


## Lote 2026-12-25g (25/12/2026, reserva: no quedaban capítulos 1 en Drive)
- `pipeline/satira/escenarios11.py`: 4 escenarios nuevos con variante (perdidos/perdidos_noche, redaccion/redaccion_noche, refugio/refugio_tarde, noria/noria_noche). `EC11.instalar11()` (registra también los de escenarios3–10); hoja: `python3 pipeline/satira/escenarios11.py hoja.jpg`.
- `looks.py`: 4 personajes nuevos (akane, kaoru, hikari, daigo).
- `lote_2026-12-25g.py`: props nuevos (cartel SE BUSCA con NOMBRE: ???, tarjetas de recuerdos chico/espada/gato, buscador que se escribe solo con 0 RESULTADOS y reloj de 2 HORAS, móvil de comentarios con sello ¡SPOILER!, móvil con vídeo que ríe y JAJA, comentario bomba con ondas, barra CAP 3/200 con ojo FINAL: YA LO SABES, caja ADÓPTAME con criatura inventada, tarjetas gato/zorro/de bolsillo, ¡A LUCHAR! vs ÑAM… ZZZ, podio LA FAVORITA con corazones, reloj 23:59:55→00:00:00 ¡2027!, FIESTA vs SOFÁ + MANTA, doce uvas numeradas con +1 CAP). Criaturas `_bicho` y `_gato` reutilizables.
- Clips: Mi Lista 90.1–92.6 (0.09/0.594, "APUNTADO"), mis listas 105.0–107.4 (0.40/0.35).
- Ojo: Whisper entendía "Doce uvas… y entre uva y uva" como "Dos Eubas… entre Uba y Uba" → "Las doce uvas… y entre una y otra…".
- `estado.py registrar` reordena por voces: se reordenó estado.json a mano (olvidar_nombre primero, para el 27/12 14:30).


## Lote 2026-12-27h (27/12/2026, reserva: no quedaban capítulos 1 en Drive)
- `pipeline/satira/escenarios12.py`: 4 escenarios nuevos con variante (bus/bus_noche, cascada/cascada_niebla, puente/puente_atardecer, mansion/mansion_tormenta). `EC12.instalar12()` (registra también los de escenarios3–11); hoja: `python3 pipeline/satira/escenarios12.py hoja.jpg`.
- `looks.py`: 4 personajes nuevos (mirai, ryuji, kenshin, yoru).
- `lote_2026-12-27h.py`: props nuevos (barras TÚ/AMIGO con EP. 5 → 11 y ¡SE ADELANTÓ!, dos móviles EP. 5 unidos A LA PAR, luna + móvil del amigo con contador +6, contador de FLEXIONES hasta 100, tarjetas PESAS/CASCADA/CORRER, barra de PODER x10, semana LUN–SÁB con tics y cruces LO DEJAS, choque de puños VS, ojos enfadados con rayo y PELEAS: N, sombra enorme ¡¿Y ESE?!, siluetas espalda con espalda +1 AMIGO, fantasma ¡BUU!, lámpara ON→OFF con ojos en la oscuridad, cama con manta hasta los ojos y puerta entreabierta NO DUERMES).
- Clips: perfil de un amigo fijo 121.4–121.5 (VIENDO 0.81/0.46), filtros 26.6–28.8 (GÉNEROS 0.32/0.589).
- Ojo: Whisper entendía "Ibais a la par" como "y vais a la par" y "se ve seis capítulos" como "se beséis capítulos" → "Los dos, a la par" y "se traga seis capítulos".


## Lote 2026-12-29i (29/12/2026, reserva: no quedaban capítulos 1 en Drive; los 4 con la app por la regla 8)
- `pipeline/satira/escenarios13.py`: 4 escenarios nuevos con variante (crater/crater_oscuro, jardin/jardin_noche con hamaca que se mece, kotatsu/kotatsu_noche, konbini/konbini_noche). `EC13.instalar13()` (registra también los de escenarios3–12); hoja: `python3 pipeline/satira/escenarios13.py hoja.jpg`.
- `looks.py`: 4 personajes nuevos (takeru, sumire, kokoro, yamato — yamato lleva delantal de dependiente).
- `lote_2026-12-29i.py`: props nuevos (aura que estalla con rayos lentos ¡AAAH!, barra de VIDA a golpes ¡PAM! hasta el 1 %, cabeza con pelo que crece de punta y se vuelve dorado NIVEL 2, tele que se apaga FIN DE TEMPORADA ¿Y AHORA?, tomo que se abre soltando páginas AL MANGA, móvil con viñetas CAP. 61→98 y reloj 23:00→04:00, fuegos lentos con 2027, nota 1 DE ENERO con casillas MANTA/MANDARINAS/¿ANIME?, caja PARA LUEGO con telarañas de la que salta una tele EP. 1, corazones que rebotan en una cabeza con ?, semana LUN–DOM con corazones x7, cara que se sonroja ¿TIENES FIEBRE?).
- Clips: ficha fija 97.3 (NOTA 0.47/0.316, "TU NOTA"), manga 72.0–74.6 (0.46/0.165), perfil fijo 129.45 (PLANIFICADO 0.80/0.577), inicio 19.5–24 (PARA TI 0.28/0.795).
- Ojo: Whisper se comía "puntúas cada anime" ("manga tracker.cadanime") → "le pones nota a cada anime"; "y tú sí, te enteras" salía "tu site enteras" → "y así, tú sí que te enteras"; "¿…primer anime… de dos mil veintisiete?" con pausa partía la pregunta → sin "…".


## Lote 2026-12-29j (29/12/2026, Xavi en directo): ANUNCIOS PUROS (formato de referencia, regla B de AUTOMATIZACION.md)
- `lote_2026-12-29j.py`: `marca(escena)` = logo pequeño + pill MANGA TRACKER en la esquina inferior derecha toda la escena (úsalo en TODOS los vídeos desde ahora);
  `A_fin2(escenario)` = cierre de anuncio sobre el escenario difuminado (logo grande, MANGA TRACKER, GRATIS EN PLAY STORE, DESCÁRGALA GRATIS, ENLACE EN MI PERFIL).
  Estructura: gancho-problema → problema → 2 × `A_app2` largos con callout → `A_fin2` (1,6 s de cola). Reutiliza escenarios/personajes antiguos (cafe/cafe_mesa + ren, metro/anden + hina; `EC2.instalar2()`).
- Props: notas del móvil caóticas con tachones, tarjetas EP. 7 / EP. 17 ¿CUÁL ERA?, galería que se llena hasta 200 CAPTURAS, lupa sobre capturas NO LA ENCUENTRAS.
- En los de gancho, desde ahora: `marca()` en todas las escenas menos el cierre, y tras `A_preg2` añade `A_fin2` como última escena.


## Estilo 3D v2 con personajes CHIBI 3D (30/12/2026, Xavi en directo: "fondo 3D y personajes 3D") — EL ESTILO ACTUAL de ganchos y anuncios no `real`
- Motor `v3d2.py` + guiones `v3d2_videos.py` (cada escena va con su línea: `3d` / `app` / `preg` / `fin`; voz por vídeo st5/st0/st4; sello `marca` en todas menos `fin`).
- Personajes `v3d/chibi.js`: `L.chibi(scene, {hairStyle: 'spiky'|'bob'|'buns'|'long'|'short', hair, top, bottom, eyes, girl, acc: 'headband'|'apron', scale})`,
  poses `L.cpose(c, 'idle'|'wave'|'point'|'cheer'|'shock'|'think'|'phone'|'sit'|'present'|'shrug', t, k, prev)`, caras `L.cface(c, 'smile'|'open'|'frown'|'happy'|'blush')`.
  Materiales toon + contorno con `L.tmesh(parent, geo, color, x, y, z, grosor)`; luces `L.toonLights` (quita el tone mapping: colores vivos). Carteles `L.sign`, partículas `L.particles`.
- Pasos: `python3 pipeline/satira/v3d2.py <n> voz` → prueba `node pipeline/satira/v3d/render.js <n> 0 99999 45` (hoja de fotogramas) → render completo → `python3 pipeline/satira/v3d2.py <n> render`.
  ~0,4 s por fotograma (25 s de vídeo ≈ 5 min) + montaje ~2 min. De uno en uno.
- Ojo (lote 30m): la cámara no puede empezar dentro de un personaje (fotograma negro); el FOV horizontal es estrecho (~30°): para que salgan dos personajes, cámara lejos;
  los textos 2D de mitad de escena van abajo (y≈1420), que en medio tapan las caras; las tarjetas que flotan, con `lookAt(L.cam.position)` (si no, el texto sale en espejo);
  los conos aditivos de aura con opacidad ≤0,1 (si no, queman al personaje); el "PARA LUEGO" y similares no deben tapar la tele.
- Lote de referencia: 2026-12-30m (kotatsu de Año Nuevo, cráter con aura, habitación con tomo gigante, konbini con corazones, salón con la tele en pausa, biblioteca mágica con portal).

## Lote 2026-12-30n (30/12/2026, tarea automática): 3D chibi + "EDIT A RITMO" + POV
- Técnica nueva copiada de lo que se viraliza (estética "audio-reactive"/edit): `ritmo=True` en el guion (`v3d2_videos.py`) → `v3d2.py` mete el bpm de la música en `timeline.json`
  y da un golpe de zoom en cada pulso a las escenas 3D (`beat_punch`, más fuerte al empezar el compás). En las escenas, `v3d/ritmo.js` (incluido en `scene.html`):
  `L.snap(t)` (pulso más cercano), `L.pulse(t)`, `L.hop(t)` (saltitos a ritmo), `L.cutKeys(planos, fin)` (cortes SECOS entre planos que se mueven suave), `L.firework`, `L.qmark`.
  Corta de plano en los pulsos (`L.snap`) cada 1,5–2 s.
- Músicas nuevas lofi21–26 (96–105 bpm, sin swing) en `lofi.py`; generarlas con `python3 pipeline/satira/lofi.py lofi21 …` (la carpeta `music/` no está en el repo).
- Plano POV (enganche_cap1): se oculta a la chica, cámara a la altura de sus ojos y un grupo `pov` con manos + bol fijo delante de la cámara.
- Ojo: la cámara de detrás del personaje necesita estar alta y lejos (si no, la cabeza tapa medio plano); con FOV estrecho, un primer plano de cara a ≥2,3 de distancia;
  un plano a una tele de 2,5 de ancho necesita ~4,5 de distancia; `scene.background` admite un degradado (`L.grad`). Los clips de la grabación pueden llevar transiciones: revisa la tira del tramo (`ESTRENOS` = 1.3–5.0, después navega a la ficha de One Piece).
- Clips nuevos: MANHWA 77.6–80.4 (pestaña 0.68/0.16), ANADIR_CAP 84.5 (CAPÍTULO 0.5/0.445), FICHA_DDD 53.0 (12 EP. FINALIZADO 0.80/0.316, SECUELA 0.20/0.80),
  ANADIR_FECHAS 15.5 (FECHA 0.30/0.80, PUNTUACIÓN 0.5/0.58, NOTAS 0.5/0.686), EPISODIOS 61.5–64.0 (VIENDO 0.13/0.27, EPISODIOS 0.25/0.42), LISTAS 105.0–107.4 (TOP TIER 0.35/0.23).
- Voz: st0 dice "Viendo" como "viento" → evitar la palabra; "¿Cinco?" suelto se pierde → "¿O hace cinco?".

## Lote 2027-01-01o (01/01/2027, tarea automática): ESTILO NUEVO "3d retro VHS" + `real` a ritmo
- `retro=True` en el guion (`v3d2_videos.py`) → `v3d2.retro_fx` sobre las escenas 3D (y grano/barrido suave en las de app y pregunta): gradación cálida con negros levantados,
  aberración cromática, líneas de barrido, grano, banda de tracking que baja, viñeta y OSD de vídeo ("PLAY" + "ENE. 01 1997" arriba del todo, y=122, por encima de los subtítulos).
  Con retro la cámara va LENTA (paneos suaves de anime antiguo, sin cortes a ritmo) y la música es lofi27–29 (más lentas, con swing).
- `real` a ritmo: `lote_2027-01-01o.py` calcula el inicio global de cada escena (como engine_satira) para poner `beat_punch` en los pulsos reales y cambia el encuadre de R_real
  justo en los pulsos (`beats_local`). Clips: BUSCAR 36.0–39.0 (rejilla de portadas), INICIO 20.0 (Seguir viendo: etiqueta 0.2/0.15, "Ep. 7" 0.12/0.39).
- Clips nuevos: ANADIR 13.6 (botón Añadir a mi lista 0.5/0.703), AMIGOS 119.5 (pestaña Amigos 0.27/0.21), AMIGO_STATS 122.9 (perfil de un amigo: completados 0.50/0.25),
  MIS_LISTAS 105.5 (Pública 0.74/0.227, Privada 0.74/0.35), ESTADOS 129.45 (Abandonado 0.80/0.514, Completado 0.80/0.39).
- Ojo: con el FOV estrecho, dos plataformas a ±1,5 no caben ni a 8 de distancia (acércalas); los emojis no salen en las texturas de canvas; el verde fuerte de un PointLight tiñe la piel.
- OJO con retro: el grano dispara el peso (134–166 MB, GitHub rechaza >100 MB). Tras el render, recodificar: `ffmpeg -i in.mp4 -c:v libx264 -preset veryfast -crf 23 -maxrate 7M -bufsize 14M -pix_fmt yuv420p -c:a copy -movflags +faststart out.mp4` (queda en ~16–21 MB).
