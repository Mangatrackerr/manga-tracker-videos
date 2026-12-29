# Guiones de los vídeos 3D v2 (lote 2026-12-30m, Xavi en directo 29/12: la cola en 3D con personajes chibi 3D).
# Cada escena va con su línea de voz: "3d" (capa 2D opcional), "app" (móvil con la grabación real), "preg" (pregunta corta), "fin" (logo + Play Store).
# over: ("big", txt, y, size, t) · ("pill", txt, y, t[, bg, fg]) · ("stamp", txt, y, t, color[, size]) · ("count", fmt, a, b, y, size, t0, t1); t en s o "qF" (fracción de la línea).
RED = (230, 60, 60); YEL = (255, 225, 77); DARK = (30, 20, 40); WHITE = (255, 255, 255)
PERFIL = (129.45, 129.55); MANGA = (72.0, 74.6); INICIO = (19.5, 24.0); FICHA_NOTA = (97.3, 97.4); MILISTA = (90.1, 92.6)
FILTROS = (26.6, 28.8); RESULTADOS = (33.0, 35.6)
FIN = ("*Manga Tracker*. Gratis en Play Store.", "Manga Tráquer. Gratis, en Play Store.")
L = "2026-12-30m"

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
}
