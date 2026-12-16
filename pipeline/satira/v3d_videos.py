# Guiones de los 10 vídeos 3D (01/12/2026). Todos con voz de chico (st5), gancho en el segundo 0 y la app al final.
# lines: (texto en pantalla con *resaltado*, texto para la voz). La penúltima línea es la de la app; la última, la pregunta final.
# over[i]: capa 2D de la escena i ("big"/"pill"/"stamp"/"count"; tiempo en s o "qF" = fracción F de la línea). Textos a partir de y=560 (arriba van los subtítulos).
RED = (230, 60, 60); GREEN = (40, 170, 90); YEL = (255, 225, 77); DARK = (30, 20, 40)
INICIO = (19.5, 24.0); MANGA = (72.0, 74.6); MANHWA = (77.6, 80.4); LISTAS = (105.0, 107.4); PERFIL = (129.45, 129.55)
FILTROS = (26.6, 28.8); AMIGO = (121.45, 121.55); MILISTA = (90.1, 92.6)

VIDEOS = {
 "gacha": dict(music="lofi1", lines=[
    ("Elegir anime al azar es una *lotería*.", "Elegir anime al azar… es una lotería."),
    ("Le das a la manivela… y te toca uno de *doscientos episodios*.", "Le das a la manivela… y te toca uno de doscientos episodios."),
    ("Otra vez… y otro que *dejas en el capítulo dos*.", "Otra vez… y otro que dejas en el capítulo dos."),
    ("En *Manga Tracker* tienes *recomendaciones para ti*… y se acabó la lotería.", "En Manga Tracker tienes recomendaciones para ti… y se acabó la lotería."),
    ("¿El peor anime que te tocó? Dilo tú.", "¿Cuál es el peor anime que te ha tocado? Dilo tú.")],
  over=[[("big", "¿ANIME AL AZAR?", 640, 130, -0.12), ("stamp", "LOTERÍA", 840, "q0.55", RED, 120)],
        [("big", "200 EPISODIOS", 660, 140, "q0.6")],
        [("stamp", "ABANDONADO EN EL 2", 700, "q0.6", RED, 86)]],
  app=(INICIO, "fit", [(0.28, 0.795, "PARA TI", 0.35)]), fin=(["¿EL PEOR ANIME", "QUE TE TOCÓ?"], "DILO TÚ")),

 "laberinto": dict(music="lofi2", lines=[
    ("Hay tanto manga… que *te pierdes*.", "Hay tanto manga… que te pierdes."),
    ("Manga, manhwa, manhua, novelas… *pasillos y pasillos*.", "Manga, manhwa, manhua, novelas… pasillos y pasillos."),
    ("Y una hora después… *sigues sin elegir*.", "Y una hora después… sigues sin elegir nada."),
    ("En *Manga Tracker* buscas por tipo… y *filtras por género* en un segundo.", "En Manga Tracker buscas por tipo… y filtras por género, en un segundo."),
    ("¿Qué estás leyendo ahora? Dilo tú.", "¿Qué estás leyendo ahora? Dilo tú.")],
  over=[[("big", "TE PIERDES", 640, 160, -0.12)],
        [],
        [("big", "1 HORA DESPUÉS", 660, 125, 0.1), ("stamp", "SIN ELEGIR", 860, "q0.6", RED, 110)]],
  app=(MANHWA, "fit", [(0.68, 0.165, "POR TIPO", 0.3)]), fin=(["¿QUÉ ESTÁS", "LEYENDO AHORA?"], "DILO TÚ")),

 "montana": dict(music="lofi4", lines=[
    ("Esta montaña son *más de 1.100 capítulos*.", "Esta montaña… son más de mil cien capítulos."),
    ("Es *One Piece*: se publica desde *1997*.", "Es One Piece… se publica desde mil novecientos noventa y siete."),
    ("Cada capítulo, *un escalón*… y tú, *a medio camino*.", "Cada capítulo, un escalón… y tú, a medio camino."),
    ("En *Manga Tracker* apuntas *por dónde vas*… y no te pierdes en la subida.", "En Manga Tracker apuntas por dónde vas… y no te pierdes en la subida."),
    ("¿Por qué capítulo vas? Di un número.", "¿Por qué capítulo vas? Di un número.")],
  over=[[("big", "+1.100", 640, 200, -0.12), ("big", "CAPÍTULOS", 820, 130, 0.05)],
        [("pill", "ONE PIECE", 620, 0.1, YEL), ("count", "DESDE {}", 1980, 1997, 780, 140, "q0.4", "q0.8", "raw")],
        [("stamp", "A MEDIO CAMINO", 700, "q0.6", RED, 96)]],
  app=((72.35, 72.45), "still", [(0.46, 0.165, "MANGA", 0.3)]), fin=(["¿POR QUÉ", "CAPÍTULO VAS?"], "DI UN NÚMERO")),

 "isla": dict(music="lofi14", lines=[
    ("Solo puedes llevarte *tres animes*.", "Solo puedes llevarte… tres animes."),
    ("Isla desierta, *sin internet*… para siempre.", "Isla desierta… sin internet… para siempre."),
    ("Tres. *Ni uno más*. Piénsalo bien.", "Tres. Ni uno más… Piénsalo bien."),
    ("En *Manga Tracker* te haces tu *propia lista*… y puedes hacerla pública.", "En Manga Tracker te haces tu propia lista… y puedes hacerla pública."),
    ("¿Cuáles serían tus tres? Dilo tú.", "¿Cuáles serían tus tres? Dilo tú.")],
  over=[[("big", "SOLO 3 ANIMES", 640, 140, -0.12)],
        [("pill", "SIN INTERNET", 640, "q0.3"), ("stamp", "PARA SIEMPRE", 820, "q0.7", RED, 100)],
        [("count", "{}", 1, 3, 700, 260, 0.1, "q0.3"), ("pill", "NI UNO MÁS", 900, "q0.4", YEL)]],
  app=(LISTAS, "fit", [(0.40, 0.35, "TU LISTA", 0.3)]), fin=(["¿CUÁLES SERÍAN", "TUS TRES?"], "DILO TÚ")),

 "ascensor": dict(music="lofi15", lines=[
    ("Elige planta: *cada una, un género*.", "Elige planta… cada una, un género."),
    ("Planta uno: *el isekai*. Planta dos: *romance*.", "Planta uno… el isekai. Planta dos… romance."),
    ("Planta tres: *terror*… mejor no.", "Planta tres… terror… mejor no."),
    ("En *Manga Tracker* filtras por género… y llegas *directo a tu planta*.", "En Manga Tracker filtras por género… y llegas directo a tu planta."),
    ("¿A qué planta subes tú? Dilo tú.", "¿A qué planta subes tú? Dilo tú.")],
  over=[[("big", "ELIGE PLANTA", 640, 150, -0.12)],
        [("pill", "1 · ISEKAI", 640, 0.1, YEL), ("pill", "2 · ROMANCE", 780, "q0.55", (255, 150, 200))],
        [("pill", "3 · TERROR", 640, 0.1, (230, 80, 80)), ("stamp", "MEJOR NO", 840, "q0.6", RED, 110)]],
  app=(FILTROS, "fit", [(0.32, 0.589, "ISEKAI", 0.3)]), fin=(["¿A QUÉ PLANTA", "SUBES TÚ?"], "DILO TÚ")),

 "reloj_arena": dict(music="lofi16", lines=[
    ("Una semana entera… *para un capítulo*.", "Una semana entera… para un capítulo."),
    ("Muchos mangas salen así: *un capítulo por semana*.", "Muchos mangas salen así: un capítulo por semana."),
    ("Lo lees en *cinco minutos*… y a esperar *otros siete días*.", "Lo lees en cinco minutos… y a esperar otros siete días."),
    ("En *Manga Tracker* apuntas *por dónde vas*… y no se te escapa ninguno.", "En Manga Tracker apuntas por dónde vas… y no se te escapa ninguno."),
    ("¿Qué manga esperas cada semana? Dilo tú.", "¿Qué manga esperas cada semana? Dilo tú.")],
  over=[[("big", "7 DÍAS", 640, 200, -0.12), ("big", "PARA 1 CAPÍTULO", 820, 115, 0.05)],
        [("pill", "1 CAPÍTULO / SEMANA", 660, "q0.4", YEL)],
        [("big", "5 MIN", 640, 170, 0.1), ("stamp", "+7 DÍAS", 840, "q0.6", RED, 120)]],
  app=(MILISTA, "fit", [(0.09, 0.594, "POR DÓNDE VAS", 0.3)]), fin=(["¿QUÉ MANGA", "ESPERAS CADA SEMANA?"], "DILO TÚ")),

 "sistema_solar": dict(music="lofi17", lines=[
    ("Tu lista de anime es *un sistema solar*.", "Tu lista de anime… es un sistema solar."),
    ("En el centro, tú. Girando cerca: *lo que estás viendo*.", "En el centro, tú. Girando cerca… lo que estás viendo."),
    ("Más lejos, *lo que dejaste en pausa*… y lo abandonado, *perdido en el espacio*.", "Más lejos, lo que dejaste en pausa… y lo abandonado, perdido en el espacio."),
    ("En *Manga Tracker* cada serie tiene su *estado*: viendo, completado, en pausa…", "En Manga Tracker cada serie tiene su estado: viendo, completado, en pausa…"),
    ("¿Cuántos tienes en pausa? Di un número.", "¿Cuántos tienes en pausa? Di un número.")],
  over=[[("big", "TU LISTA", 640, 170, -0.12), ("big", "= UN SISTEMA SOLAR", 800, 105, 0.05)],
        [],
        [("stamp", "PERDIDO", 760, "q0.75", RED, 110)]],
  app=(PERFIL, "still", [(0.80, 0.452, "EN PAUSA", 0.75)]), fin=(["¿CUÁNTOS TIENES", "EN PAUSA?"], "DI UN NÚMERO")),

 "ring_amigos": dict(music="lofi18", lines=[
    ("Tu amigo dice que *ha visto más anime*.", "Tu amigo dice… que ha visto más anime que tú."),
    ("Él dice *doscientos*. Tú, *trescientos*.", "Él dice doscientos. Tú… trescientos."),
    ("Nadie tiene pruebas… y la pelea *no acaba nunca*.", "Nadie tiene pruebas… y la pelea, no acaba nunca."),
    ("En *Manga Tracker* añades a tus amigos… y ves *sus estadísticas*.", "En Manga Tracker añades a tus amigos… y ves sus estadísticas."),
    ("¿Quién ha visto más? Etiquétalo.", "¿Quién ha visto más? Etiqueta a ese amigo.")],
  over=[[("big", "¿QUIÉN HA VISTO", 620, 120, -0.12), ("big", "MÁS ANIME?", 770, 140, 0.05)],
        [],
        [("stamp", "SIN PRUEBAS", 680, "q0.1", RED, 110), ("pill", "ROUND 12", 880, "q0.6", YEL)]],
  app=(AMIGO, "still", [(0.20, 0.50, "SUS ESTADÍSTICAS", 0.5)]), fin=(["¿QUIÉN HA VISTO", "MÁS?"], "ETIQUETA A TU AMIGO")),

 "tetris_semana": dict(music="lofi19", lines=[
    ("Encajar anime en tu semana *es un tetris*.", "Encajar anime en tu semana… es un tetris."),
    ("Lunes, *dos capítulos*. Miércoles, *estreno*. Sábado… *maratón*.", "Lunes, dos capítulos. Miércoles, estreno. Sábado… maratón."),
    ("Y cuando por fin encaja todo… *sale otro estreno*.", "Y cuando por fin encaja todo… sale otro estreno."),
    ("En *Manga Tracker* tienes *lo que estás viendo* y por dónde vas, en un sitio.", "En Manga Tracker tienes lo que estás viendo, y por dónde vas… en un sitio."),
    ("¿Cuántos episodios ves a la semana? Di un número.", "¿Cuántos episodios ves a la semana? Di un número.")],
  over=[[("big", "TU SEMANA", 640, 170, -0.12), ("big", "= TETRIS", 810, 140, 0.05)],
        [("pill", "LUNES · 2 CAP.", 620, 0.1, YEL), ("pill", "MIÉRCOLES · ESTRENO", 740, "q0.35"), ("pill", "SÁBADO · MARATÓN", 860, "q0.7", YEL)],
        [("stamp", "OTRO ESTRENO", 720, "q0.6", RED, 110)]],
  app=(INICIO, "fit", [(0.22, 0.15, "SEGUIR VIENDO", 0.3)]), fin=(["¿CUÁNTOS EPISODIOS", "VES A LA SEMANA?"], "DI UN NÚMERO")),

 "tesoro": dict(music="lofi20", lines=[
    ("Hay manhwas buenísimos… *que nadie conoce*.", "Hay manhwas buenísimos… que nadie conoce."),
    ("*Joyas escondidas*… enterradas bajo los de siempre.", "Joyas escondidas… enterradas bajo los de siempre."),
    ("Hasta que alguien te recomienda uno… y *no puedes parar*.", "Hasta que alguien te recomienda uno… y no puedes parar."),
    ("En *Manga Tracker* buscas manhwa, manhua, novelas… y encuentras *tu tesoro*.", "En Manga Tracker buscas manhwa, manhua, novelas… y encuentras tu tesoro."),
    ("Recomiéndame una joya oculta. Dilo tú.", "Recomiéndame una joya oculta. Dilo tú.")],
  over=[[("big", "JOYAS OCULTAS", 640, 145, -0.12)],
        [("pill", "BAJO LOS DE SIEMPRE", 660, "q0.5")],
        [("stamp", "NO PUEDES PARAR", 700, "q0.6", GREEN, 100)]],
  app=(MANHWA, "fit", [(0.68, 0.165, "MANHWA", 0.3)]), fin=(["RECOMIÉNDAME", "UNA JOYA OCULTA"], "DILO TÚ")),
}
