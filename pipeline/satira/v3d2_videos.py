# Guiones de los vídeos 3D v2 (lote 2026-12-30m, Xavi en directo 29/12: la cola en 3D con personajes chibi 3D).
# Cada escena va con su línea de voz: "3d" (capa 2D opcional), "app" (móvil con la grabación real), "preg" (pregunta corta), "fin" (logo + Play Store).
# over: ("big", txt, y, size, t) · ("pill", txt, y, t[, bg, fg]) · ("stamp", txt, y, t, color[, size]) · ("count", fmt, a, b, y, size, t0, t1); t en s o "qF" (fracción de la línea).
RED = (230, 60, 60); YEL = (255, 225, 77); DARK = (30, 20, 40); WHITE = (255, 255, 255)
PERFIL = (129.45, 129.55); MANGA = (72.0, 74.6); INICIO = (19.5, 24.0); FICHA_NOTA = (97.3, 97.4); MILISTA = (90.1, 92.6)
FILTROS = (26.6, 28.8); RESULTADOS = (33.0, 35.6)
FIN = ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")
L = "2026-12-30m"
L2 = "2026-12-30n"
# clips del lote 30n (grabacion_2026-11-02): buscar manhwa, añadir con capítulo, ficha DAN DA DAN (12 ep. finalizado + secuela),
# añadir con fechas/puntuación/notas, añadir con episodios, mis listas, próximos estrenos invierno 2027
MANHWA = (77.6, 80.4); ANADIR_CAP = (84.5, 84.6); FICHA_DDD = (53.0, 53.1); ANADIR_FECHAS = (15.5, 15.6)
EPISODIOS = (61.5, 64.0); LISTAS = (105.0, 107.4); ESTRENOS = (1.3, 5.0)

VIDEOS = {
 # GANCHO — kotatsu de Año Nuevo con fuegos artificiales (chica, st4)
 "primer_anime_2027": dict(file=f"{L}_primer_anime_2027_chica", voice="st4", music="lofi13", tipo="gancho", lines=[
    ("¿Cuál será tu *primer anime* de 2027?", "¿Cuál será tu primer anime… de dos mil veintisiete?"),
    ("Año nuevo… *mantita*, *mandarinas*… y *cero planes*.", "Año nuevo… mantita, mandarinas… y cero planes."),
    ("Empieza con ese anime… que llevas *siglos aplazando*.", "Empieza con ese anime… que llevas siglos aplazando."),
    ("En *Manga Tracker* lo dejas en *Planificado*… y el uno de enero, a por él.", "En Manga Tráquer… lo dejas en Planificado… y el uno de enero, a por él."),
    ("¿Cuál será tu primer anime de 2027? Dímelo.", "¿Cuál será tu primer anime de dos mil veintisiete? Dímelo."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "TU PRIMER ANIME", 600, 120, -0.12), ("big", "DE 2027", 750, 150, 0.05)]),
          dict(k="3d", over=[("pill", "MANTITA", 1330, "q0.25", YEL), ("pill", "MANDARINAS", 1440, "q0.45", YEL), ("pill", "¿PLANES? 0", 1550, "q0.75", RED, WHITE)]),
          dict(k="3d", over=[("stamp", "PARA LUEGO", 1450, "q0.55", RED, 110)]),
          dict(k="app", clip=PERFIL, mode="still", callouts=[(0.80, 0.577, "PLANIFICADO", 0.45)]),
          dict(k="preg", q=["¿CUÁL SERÁ TU", "PRIMER ANIME", "DE 2027?"], sub="TE LEO"),
          dict(k="fin")]),

 # GANCHO — cráter: transformación en el último segundo (chico, st5)
 "ultimo_segundo": dict(file=f"{L}_ultimo_segundo_chico", voice="st5", music="lofi11", tipo="gancho", lines=[
    ("Siempre se transforma… *en el último segundo*.", "Siempre se transforma… en el último segundo."),
    ("Le dan *una paliza*… y le queda *un uno por ciento* de vida.", "Le dan una paliza… y le queda… un uno por ciento de vida."),
    ("Y justo ahí… *recuerda a sus amigos*… y *¡pelo nuevo!*", "Y justo ahí… recuerda a sus amigos… y, ¡pelo nuevo!"),
    ("¿Y qué nota le pones? En *Manga Tracker* le pones nota *a cada anime*.", "¿Y qué nota le pones? En Manga Tráquer… le pones nota a cada anime."),
    ("¿Qué transformación te puso los pelos de punta?", "¿Qué transformación… te puso los pelos de punta?"),
    FIN],
  scenes=[dict(k="3d", over=[("big", "EN EL ÚLTIMO", 600, 140, -0.12), ("big", "SEGUNDO", 760, 170, 0.05)]),
          dict(k="3d", over=[("count", "VIDA {}%", 100, 1, 1420, 130, "q0.1", "q0.75")]),
          dict(k="3d", over=[("stamp", "¡NIVEL 2!", 1420, "q0.75", YEL, 130)]),
          dict(k="app", clip=FICHA_NOTA, mode="still", callouts=[(0.47, 0.316, "TU NOTA", 0.45)]),
          dict(k="preg", q=["¿QUÉ TRANSFORMACIÓN", "TE PUSO LOS PELOS", "DE PUNTA?"], sub="TE LEO"),
          dict(k="fin")]),

 # GANCHO — se acaba el anime y te pasas al manga (chica, st0)
 "pasarse_manga": dict(file=f"{L}_pasarse_manga_chica", voice="st0", music="lofi12", tipo="gancho", lines=[
    ("El anime *se acabó*… *a mitad de la historia*.", "El anime se acabó… a mitad de la historia."),
    ("Así que haces lo único posible… *te pasas al manga*.", "Así que haces lo único posible… te pasas al manga."),
    ("Buscas el capítulo donde acaba… y sigues *toda la noche*.", "Buscas el capítulo donde acaba… y sigues leyendo, toda la noche."),
    ("En *Manga Tracker* llevas *el anime y el manga*… en la misma app.", "En Manga Tráquer… llevas el anime, y el manga… en la misma app."),
    ("¿Qué anime te hizo pasarte al manga?", "¿Qué anime… te hizo pasarte al manga?"),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿SE ACABÓ", 600, 140, -0.12), ("big", "A MITAD?", 760, 150, 0.05)]),
          dict(k="3d", over=[("pill", "AL MANGA", 1420, "q0.7", YEL)]),
          dict(k="3d", over=[("count", "CAP. {}", 61, 98, 1420, 130, "q0.2", "q0.95")]),
          dict(k="app", clip=MANGA, mode="fit", callouts=[(0.46, 0.165, "MANGA", 0.45)]),
          dict(k="preg", q=["¿QUÉ ANIME TE", "HIZO PASARTE", "AL MANGA?"], sub="TE LEO"),
          dict(k="fin")]),

 # GANCHO — konbini: el prota que nunca se entera (chico, st5)
 "protagonista_denso": dict(file=f"{L}_protagonista_denso_chico", voice="st5", music="lofi14", tipo="gancho", lines=[
    ("El protagonista… que *NUNCA se entera*.", "El protagonista… que nunca se entera."),
    ("Ella viene *todos los días*… y compra *lo mismo*.", "Ella viene todos los días… y compra lo mismo."),
    ("Se pone *roja*… y él le pregunta *si tiene fiebre*.", "Se pone roja… y él le pregunta… si tiene fiebre."),
    ("En *Manga Tracker* tienes *recomendaciones para ti*… y así tú sí que te enteras.", "En Manga Tráquer… tienes recomendaciones para ti… y así, tú sí que te enteras."),
    ("¿El protagonista más denso del anime? Dilo tú.", "¿El protagonista más denso del anime? Dilo tú."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "NUNCA", 600, 170, -0.12), ("big", "SE ENTERA", 770, 140, 0.05)]),
          dict(k="3d", over=[("count", "DÍA {}", 1, 30, 1420, 130, "q0.1", "q0.9")]),
          dict(k="3d", over=[("pill", "¿TIENES FIEBRE?", 1420, "q0.6", YEL)]),
          dict(k="app", clip=INICIO, mode="fit", callouts=[(0.28, 0.795, "PARA TI", 0.4)]),
          dict(k="preg", q=["¿EL PROTA MÁS", "DENSO DEL ANIME?"], sub="DILO TÚ"),
          dict(k="fin")]),

 # ANUNCIO — salón con la tele en pausa y telarañas (chica, st4)
 "en_pausa": dict(file=f"{L}_en_pausa_chica", voice="st4", music="lofi19", tipo="anuncio", lines=[
    ("¿Cuántos animes tienes *en pausa*… desde hace meses?", "¿Cuántos animes tienes en pausa… desde hace meses?"),
    ("Los paraste *un momentito*… y ya ni sabes *en qué episodio* ibas.", "Los paraste un momentito… y ya ni sabes en qué episodio ibas."),
    ("En *Manga Tracker* los tienes todos juntos, *en pausa*… a la vista.", "En Manga Tráquer… los tienes todos juntos, en pausa… a la vista."),
    ("Y vuelves *justo al episodio* donde lo dejaste.", "Y vuelves… justo al episodio donde lo dejaste."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿CUÁNTOS TIENES", 600, 120, -0.12), ("big", "EN PAUSA?", 760, 150, 0.05)]),
          dict(k="3d", over=[("pill", "¿POR DÓNDE IBAS?", 1420, "q0.6", RED, WHITE)]),
          dict(k="app", clip=PERFIL, mode="still", callouts=[(0.80, 0.452, "EN PAUSA", 0.35)]),
          dict(k="app", clip=MILISTA, mode="fit", callouts=[(0.09, 0.594, "EPISODIO", 0.3)]),
          dict(k="fin")]),

 # ANUNCIO — biblioteca mágica: antojo de isekai con magia → filtros (chica, st0)
 "antojo_filtros": dict(file=f"{L}_antojo_filtros_chica", voice="st0", music="lofi20", tipo="anuncio", lines=[
    ("¿Hoy te apetece *ver un isekai*… *con magia*?", "¿Hoy te apetece… ver un isekai… con magia?"),
    ("Y te pasas *media hora* buscando… *y nada*.", "Y te pasas media hora buscando… y nada."),
    ("En *Manga Tracker* lo filtras: *género*, temas, demografía…", "En Manga Tráquer… lo filtras: género, temas, demografía…"),
    ("…y te sale *justo lo que buscas*.", "y te sale… justo lo que buscas."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿UN ISEKAI", 600, 140, -0.12), ("big", "CON MAGIA?", 760, 140, 0.05)]),
          dict(k="3d", over=[("count", "{} MIN", 0, 30, 1420, 140, "q0.05", "q0.8"), ("stamp", "Y NADA", 1600, "q0.8", RED, 110)]),
          dict(k="app", clip=FILTROS, mode="fit", callouts=[(0.32, 0.589, "GÉNEROS", 0.35)]),
          dict(k="app", clip=RESULTADOS, mode="fit", callouts=[]),
          dict(k="fin")]),

 # ===================== LOTE 2026-12-30n (tarea del 30/12): técnica nueva "edit a ritmo" (ritmo=True: cortes de cámara y golpe de zoom en cada pulso
 # de una música más rápida, lofi21–26) + plano POV (enganche_cap1). Personajes chibi 3D y escenarios nuevos.
 # ANUNCIO — escritorio con tres pantallas flotantes, cada una con un capítulo distinto (chico, st5)
 "tres_webs": dict(file=f"{L2}_tres_webs_chico", voice="st5", music="lofi21", tipo="anuncio", ritmo=True, lines=[
    ("¿Lees *manhwas* en *tres webs* distintas?", "¿Lees manhwas… en tres webs distintas?"),
    ("Y en cada una… *un capítulo diferente*. ¿Por cuál ibas?", "Y en cada una… un capítulo diferente. ¿Por cuál ibas?"),
    ("En *Manga Tracker* buscas tu *manhwa*… y lo añades en un segundo.", "En Manga Tráquer… buscas tu manhwa… y lo añades en un segundo."),
    ("Apuntas *el capítulo exacto*… y da igual *dónde lo leas*.", "Apuntas el capítulo exacto… y da igual dónde lo leas."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿3 WEBS", 600, 160, -0.12), ("big", "DISTINTAS?", 770, 140, 0.05)]),
          dict(k="3d", over=[("stamp", "¿POR CUÁL IBAS?", 1460, "q0.7", RED, 100)]),
          dict(k="app", clip=MANHWA, mode="fit", callouts=[(0.68, 0.16, "MANHWA", 0.35)]),
          dict(k="app", clip=ANADIR_CAP, mode="still", callouts=[(0.5, 0.445, "CAPÍTULO", 0.3)]),
          dict(k="fin")]),

 # ANUNCIO — maratón en el sofá: el anime se acaba en el 12 y no sabes si hay más → ficha (chica, st0)
 "ficha_terminado": dict(file=f"{L2}_ficha_terminado_chica", voice="st0", music="lofi22", tipo="anuncio", ritmo=True, lines=[
    ("¿Empiezas un anime… sin saber *cuántos episodios* tiene?", "¿Empiezas un anime… sin saber cuántos episodios tiene?"),
    ("Te enganchas… y en el doce, *se acaba*. ¿Hay más? *Ni idea*.", "Te enganchas… y en el doce, se acaba. ¿Hay más? Ni idea."),
    ("En *Manga Tracker* lo ves en la ficha: *episodios*… y si está *finalizado*.", "En Manga Tráquer… lo ves en la ficha: episodios… y si está finalizado."),
    ("Y si tiene *secuela*… te sale justo debajo.", "Y si tiene secuela… te sale justo debajo."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿CUÁNTOS", 600, 160, -0.12), ("big", "EPISODIOS?", 770, 140, 0.05)]),
          dict(k="3d", over=[("count", "EP. {}", 1, 12, 1420, 130, "q0.05", "q0.4"), ("stamp", "¿HAY MÁS?", 1600, "q0.6", RED, 100)]),
          dict(k="app", clip=FICHA_DDD, mode="still", callouts=[(0.80, 0.316, "EPISODIOS", 0.35)]),
          dict(k="app", clip=FICHA_DDD, mode="still", callouts=[(0.20, 0.80, "SECUELA", 0.3)]),
          dict(k="fin")]),

 # ANUNCIO — calendario gigante que pierde hojas: ¿cuándo viste ese anime? → fechas + nota (chica, st4)
 "cuando_lo_viste": dict(file=f"{L2}_cuando_lo_viste_chica", voice="st4", music="lofi23", tipo="anuncio", ritmo=True, lines=[
    ("¿*Cuándo* viste ese anime… que tanto te gustó?", "¿Cuándo viste ese anime… que tanto te gustó?"),
    ("¿Hace dos años? ¿O hace cinco? ¿Y *qué te pareció*? *Ni idea*.", "¿Hace dos años? ¿O hace cinco? ¿Y qué te pareció? Ni idea."),
    ("En *Manga Tracker* apuntas *la fecha* en que empiezas… y en que terminas.", "En Manga Tráquer… apuntas la fecha en que empiezas… y en que terminas."),
    ("Tu *puntuación*… y una nota tuya, *para acordarte*.", "Tu puntuación… y una nota tuya, para acordarte."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿CUÁNDO", 600, 170, -0.12), ("big", "LO VISTE?", 770, 150, 0.05)]),
          dict(k="3d", over=[("count", "{}", 2026, 2019, 1420, 150, "q0.05", "q0.55"), ("stamp", "NI IDEA", 1600, "q0.8", RED, 110)]),
          dict(k="app", clip=ANADIR_FECHAS, mode="still", callouts=[(0.30, 0.80, "FECHAS", 0.3)]),
          dict(k="app", clip=ANADIR_FECHAS, mode="still", callouts=[(0.5, 0.58, "PUNTUACIÓN", 0.1), (0.5, 0.686, "TU NOTA", 0.55)]),
          dict(k="fin")]),

 # GANCHO — lámpara mágica: un genio te concede un deseo de anime (chico, st5) [trend "¿qué deseas para 2027?" / "genie wishes"]
 "deseo_genio": dict(file=f"{L2}_deseo_genio_chico", voice="st5", music="lofi24", tipo="gancho", ritmo=True, lines=[
    ("Un genio te concede… *un deseo de anime*.", "Un genio te concede… un deseo de anime."),
    ("¿*Segunda temporada*? ¿*Borrar tu memoria*… y verlo otra vez?", "¿Segunda temporada? ¿Borrar tu memoria… y verlo otra vez?"),
    ("¿O *vivir dentro*… de tu anime favorito?", "¿O vivir dentro… de tu anime favorito?"),
    ("Mientras llega el genio… guarda tus deseos en una lista de *Manga Tracker*.", "Mientras llega el genio… guarda tus deseos… en una lista de Manga Tráquer."),
    ("¿Qué deseo le pides? Dímelo.", "¿Qué deseo le pides? Dímelo."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "UN DESEO", 600, 170, -0.12), ("big", "DE ANIME", 770, 150, 0.05)]),
          dict(k="3d", over=[("pill", "¿TEMPORADA 2?", 1380, "q0.1", YEL), ("pill", "¿BORRAR MEMORIA?", 1500, "q0.45", YEL)]),
          dict(k="3d", over=[("stamp", "¡CONCEDIDO!", 1460, "q0.7", YEL, 120)]),
          dict(k="app", clip=LISTAS, mode="fit", callouts=[(0.35, 0.23, "TUS LISTAS", 0.4)]),
          dict(k="preg", q=["¿QUÉ DESEO", "LE PIDES?"], sub="DÍMELO"),
          dict(k="fin")]),

 # GANCHO — POV: solo ibas a probar el capítulo 1… (chica, st0) [técnica nueva: plano POV desde sus ojos + edit a ritmo]
 "enganche_cap1": dict(file=f"{L2}_enganche_cap1_chica", voice="st0", music="lofi25", tipo="gancho", ritmo=True, lines=[
    ("Hay animes que te enganchan… *en el primer capítulo*.", "Hay animes que te enganchan… en el primer capítulo."),
    ("Solo ibas a *probar*… cinco minutitos.", "Solo ibas a probar… cinco minutitos."),
    ("Y cuando te das cuenta… ya vas *por el episodio doce*.", "Y cuando te das cuenta… ya vas por el episodio doce."),
    ("En *Manga Tracker* lo añades a tu lista… y marcas *cada episodio* que ves.", "En Manga Tráquer… lo añades a tu lista… y marcas cada episodio que ves."),
    ("¿Qué anime te enganchó en el primer capítulo?", "¿Qué anime te enganchó… en el primer capítulo?"),
    FIN],
  scenes=[dict(k="3d", over=[("big", "EN EL PRIMER", 600, 140, -0.12), ("big", "CAPÍTULO", 770, 160, 0.05)]),
          dict(k="3d", over=[("pill", "POV: SOLO 5 MINUTOS", 1420, "q0.2", YEL)]),
          dict(k="3d", over=[("count", "EP. {}", 1, 12, 1420, 140, "q0.2", "q0.9")]),
          dict(k="app", clip=EPISODIOS, mode="fit", callouts=[(0.13, 0.27, "VIENDO", 0.3), (0.25, 0.42, "EPISODIOS", 0.6)]),
          dict(k="preg", q=["¿QUÉ ANIME TE", "ENGANCHÓ EN EL", "PRIMER CAPÍTULO?"], sub="TE LEO"),
          dict(k="fin")]),

 # GANCHO — azotea con cuenta atrás y fuegos: ¿qué anime esperas más en 2027? → Próximos estrenos (chica, st4)
 "esperas_2027": dict(file=f"{L2}_esperas_2027_chica", voice="st4", music="lofi26", tipo="gancho", ritmo=True, lines=[
    ("¿Qué anime esperas *más*… en 2027?", "¿Qué anime esperas más… en dos mil veintisiete?"),
    ("*Nuevas temporadas*, *secuelas*… y alguno que llevas *años* esperando.", "Nuevas temporadas, secuelas… y alguno que llevas años esperando."),
    ("Cuenta atrás… tres, dos, uno…", "Cuenta atrás… tres… dos… uno…"),
    ("En *Manga Tracker* ya tienes los *próximos estrenos*… de *invierno 2027*.", "En Manga Tráquer… ya tienes los próximos estrenos… de invierno, dos mil veintisiete."),
    ("¿Qué anime esperas más en 2027? Dímelo.", "¿Qué anime esperas más en dos mil veintisiete? Dímelo."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿QUÉ ANIME", 600, 150, -0.12), ("big", "ESPERAS EN 2027?", 760, 110, 0.05)]),
          dict(k="3d", over=[("pill", "TEMPORADAS", 1340, "q0.1", YEL), ("pill", "SECUELAS", 1450, "q0.3", YEL), ("pill", "AÑOS ESPERANDO", 1560, "q0.7", RED, WHITE)]),
          dict(k="3d", over=[("stamp", "¡2027!", 1460, "q0.85", YEL, 150)]),
          dict(k="app", clip=ESTRENOS, mode="fit", callouts=[(0.40, 0.15, "INVIERNO 2027", 0.45)]),
          dict(k="preg", q=["¿QUÉ ANIME", "ESPERAS MÁS", "EN 2027?"], sub="DÍMELO"),
          dict(k="fin")]),
}

# ===================== LOTE 2027-01-01o (tarea del 01/01): ESTILO NUEVO "retro 90s / VHS" (retro=True: grano, colores cálidos, aberración cromática,
# líneas de barrido, banda de tracking, OSD "PLAY ENE. 01 1997" y cámara lenta tipo paneo de anime antiguo) + se repite el "edit a ritmo" (ritmo=True).
L3 = "2027-01-01o"
ANADIR = (13.6, 13.7); AMIGOS = (119.5, 119.6); AMIGO_STATS = (122.9, 123.0); MIS_LISTAS = (105.5, 105.6); LISTA_OBRAS = (108.3, 108.4)
ESTADOS = (129.45, 129.55); PERFIL = (129.45, 129.55)
VIDEOS.update({
 # GANCHO (retro VHS) — habitación de los 90 con tele de tubo y cintas VHS (chico, st5)
 "anime_90s": dict(file=f"{L3}_anime_90s_chico", voice="st5", music="lofi27", tipo="gancho", retro=True, lines=[
    ("Los animes *de los noventa*… eran otra cosa.", "Los animes de los noventa… eran otra cosa."),
    ("*Cintas de vídeo*, la tele de tubo… y *openings* que te sabías de memoria.", "Cintas de vídeo, la tele de tubo… y openings que te sabías de memoria."),
    ("Y esperar *una semana entera*… al siguiente capítulo.", "Y esperar una semana entera… al siguiente capítulo."),
    ("En *Manga Tracker* buscas esos clásicos… y los añades *a tu lista* para volver a verlos.", "En Manga Tráquer… buscas esos clásicos… y los añades a tu lista, para volver a verlos."),
    ("¿Qué anime de los noventa verías otra vez?", "¿Qué anime de los noventa… verías otra vez?"),
    FIN],
  scenes=[dict(k="3d", over=[("big", "LOS ANIMES", 600, 150, -0.12), ("big", "DE LOS 90", 770, 170, 0.05)]),
          dict(k="3d", over=[("pill", "CINTAS DE VÍDEO", 1340, "q0.05", YEL), ("pill", "TELE DE TUBO", 1450, "q0.3", YEL), ("pill", "OPENINGS", 1560, "q0.6", RED, WHITE)]),
          dict(k="3d", over=[("count", "DÍA {}", 1, 7, 1420, 140, "q0.1", "q0.9")]),
          dict(k="app", clip=ANADIR, mode="still", callouts=[(0.5, 0.703, "AÑADIR A MI LISTA", 0.5)]),
          dict(k="preg", q=["¿QUÉ ANIME", "DE LOS 90", "VERÍAS OTRA VEZ?"], sub="TE LEO"),
          dict(k="fin")]),

 # GANCHO (retro VHS) — desván: la cinta del anime abandonado llena de polvo; año nuevo (chica, st4)
 "retomar_abandonado": dict(file=f"{L3}_retomar_abandonado_chica", voice="st4", music="lofi28", tipo="gancho", retro=True, lines=[
    ("¿Qué anime *abandonaste*… y vas a retomar *en 2027*?", "¿Qué anime abandonaste… y vas a retomar en dos mil veintisiete?"),
    ("Lo dejaste en el *capítulo tres*… «ya lo seguiré»… y *pasó un año*.", "Lo dejaste en el capítulo tres… ya lo seguiré… y pasó un año."),
    ("Año nuevo… y hoy *le quitas el polvo*.", "Año nuevo… y hoy, le quitas el polvo."),
    ("En *Manga Tracker* tienes tus *abandonados* a la vista… y lo recuperas cuando quieras.", "En Manga Tráquer… tienes tus abandonados a la vista… y lo recuperas cuando quieras."),
    ("¿Cuál vas a retomar este año? Dímelo.", "¿Cuál vas a retomar este año? Dímelo."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿QUÉ ANIME", 600, 150, -0.12), ("big", "ABANDONASTE?", 770, 130, 0.05)]),
          dict(k="3d", over=[("pill", "CAP. 3", 1340, "q0.1", YEL), ("pill", "«YA LO SEGUIRÉ»", 1450, "q0.35", WHITE), ("stamp", "1 AÑO DESPUÉS", 1600, "q0.8", RED, 100)]),
          dict(k="3d", over=[("stamp", "¡2027!", 1460, "q0.7", YEL, 140)]),
          dict(k="app", clip=ESTADOS, mode="still", callouts=[(0.80, 0.514, "ABANDONADO", 0.35)]),
          dict(k="preg", q=["¿CUÁL VAS A", "RETOMAR", "EN 2027?"], sub="DÍMELO"),
          dict(k="fin")]),

 # ANUNCIO (retro VHS) — te piden UNA recomendación y mandas 20 mensajes → listas personalizadas (chica, st0)
 "lista_recomendar": dict(file=f"{L3}_lista_recomendar_chica", voice="st0", music="lofi29", tipo="anuncio", retro=True, lines=[
    ("¿Te piden *un anime*… y mandas *veinte mensajes*?", "¿Te piden un anime… y mandas veinte mensajes?"),
    ("Títulos sueltos, capturas… y al final *no ve ninguno*.", "Títulos sueltos, capturas… y al final, no ve ninguno."),
    ("En *Manga Tracker* haces *una lista* con todos tus favoritos…", "En Manga Tráquer… haces una lista, con todos tus favoritos…"),
    ("…*pública* o privada, tú eliges. Tus recomendaciones, *por fin ordenadas*.", "pública, o privada, tú eliges. Tus recomendaciones… por fin ordenadas."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿20 MENSAJES", 600, 140, -0.12), ("big", "POR UN ANIME?", 770, 130, 0.05)]),
          dict(k="3d", over=[("stamp", "NO VE NINGUNO", 1460, "q0.75", RED, 100)]),
          dict(k="app", clip=MIS_LISTAS, mode="still", callouts=[(0.35, 0.227, "TU LISTA", 0.35)]),
          dict(k="app", clip=MIS_LISTAS, mode="still", callouts=[(0.74, 0.227, "PÚBLICA O PRIVADA", 0.05)]),
          dict(k="fin")]),

 # ANUNCIO (3d a ritmo) — dos amigos discuten quién ha visto más anime → amigos + su perfil (chico, st5)
 "amigo_perfil": dict(file=f"{L3}_amigo_perfil_chico", voice="st5", music="lofi30", tipo="anuncio", ritmo=True, lines=[
    ("¿Tu amigo dice que ha visto *más anime* que tú?", "¿Tu amigo dice que ha visto más anime que tú?"),
    ("Él dice *quinientos*… tú dices *mil*… y nadie *lo demuestra*.", "Él dice quinientos… tú dices mil… y nadie lo demuestra."),
    ("En *Manga Tracker* añades a *tus amigos*…", "En Manga Tráquer… añades a tus amigos…"),
    ("…y en su perfil ves lo que ha completado *de verdad*.", "y en su perfil… ves lo que ha completado de verdad."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "¿HA VISTO", 600, 160, -0.12), ("big", "MÁS QUE TÚ?", 770, 140, 0.05)]),
          dict(k="3d", over=[("stamp", "¿PRUEBAS?", 1500, "q0.75", RED, 120)]),
          dict(k="app", clip=AMIGOS, mode="still", callouts=[(0.27, 0.21, "AMIGOS", 0.3)]),
          dict(k="app", clip=AMIGO_STATS, mode="still", callouts=[(0.50, 0.25, "COMPLETADOS", 0.3)]),
          dict(k="fin")]),

 # GANCHO (3d a ritmo) — trend "exit" de fin de año: sales de 2026 por la puerta EXIT con tu último anime (chica, st0)
 "despedida_2026": dict(file=f"{L3}_despedida_2026_chica", voice="st0", music="lofi31", tipo="gancho", ritmo=True, lines=[
    ("¿Con qué anime *te despediste*… de 2026?", "¿Con qué anime te despediste… de dos mil veintiséis?"),
    ("El último que viste… *antes de las campanadas*.", "El último que viste… antes de las campanadas."),
    ("Así se sale del año: *por la puerta grande*.", "Así se sale del año: por la puerta grande."),
    ("En *Manga Tracker* lo marcas como *completado*… y suma a tus estadísticas.", "En Manga Tráquer… lo marcas como completado… y suma a tus estadísticas."),
    ("¿Con qué anime cerraste 2026? Dímelo.", "¿Con qué anime cerraste dos mil veintiséis? Dímelo."),
    FIN],
  scenes=[dict(k="3d", over=[("big", "TU ANIME", 600, 170, -0.12), ("big", "EXIT 2026", 770, 150, 0.05)]),
          dict(k="3d", over=[("count", "{}", 10, 0, 1420, 170, "q0.1", "q0.95")]),
          dict(k="3d", over=[("stamp", "¡ADIÓS 2026!", 1460, "q0.6", YEL, 120)]),
          dict(k="app", clip=PERFIL, mode="still", callouts=[(0.80, 0.39, "COMPLETADO", 0.35)]),
          dict(k="preg", q=["¿CON QUÉ ANIME", "CERRASTE 2026?"], sub="DÍMELO"),
          dict(k="fin")]),
})
