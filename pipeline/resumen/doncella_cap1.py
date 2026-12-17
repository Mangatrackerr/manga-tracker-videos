# Resumen del capítulo 1 de "La doncella secreta del conde" (prueba del formato "resumen", 16/12/2026).
# OJO: las tomas de este guion usan hojas por PÁGINA del PDF (cum por páginas, no tramos de 3000 px como preparar.py). Vídeo ya hecho.
# Guion: (texto en pantalla/subtítulos, [tomas]); toma = (hoja, columna, y_en_hoja[, zoom]) sobre las hojas de lectura
# (4 páginas por hoja, cada una a 300x1250) → se convierte a coordenadas de la tira completa.
CAP = "procesadas/grabacion_2026-12-16_anuncio.mp4"   # grabación de Xavi para el anuncio de mitad (16/12)
LINEAS = [
    ("¡Su propio padre la vendió por una bolsa de oro! ¿Y ella?… Se sintió libre.",
     [(7, 2, 600), (0, 0, 950), (9, 2, 820)]),
    ("Ella es Paula. Nació tan fea, que hasta su nombre significa «cubierta de polvo».",
     [(0, 3, 640), (1, 0, 300, 1.2), (1, 1, 720)]),
    ("Su familia era pobre, su padre, un monstruo… y en casa ya había cinco niñas.",
     [(1, 2, 420), (1, 3, 640), (2, 0, 900)]),
    ("¿Su madre? Huyó nada más dar a luz. Y una a una, sus hermanas fueron cayendo.",
     [(2, 0, 700), (2, 1, 180, 1.3)]),
    ("La segunda volvió a casa suplicando: ¡sálvame! Y apareció muerta en un callejón.",
     [(2, 3, 1000), (3, 1, 1000), (3, 2, 820), (4, 1, 600)]),
    ("¿Una enfermedad?… Eso dijeron. Nadie se lo creyó.",
     [(3, 3, 820), (4, 1, 330, 1.2)]),
    ("La más pequeña murió de hambre… en sus brazos.",
     [(4, 2, 1060), (4, 3, 520)]),
    ("Y su hermana Alicia, la guapa, encima se reía de ella: ¡si no fueras tan fea, ya estarías muerta como las demás!",
     [(8, 3, 520, 1.15), (5, 3, 300), (5, 3, 650), (5, 3, 920)]),
    ("Hasta que un día, apareció un hombre misterioso… con una bolsa de oro. ¿Para qué?… Para contratarla.",
     [(7, 3, 130), (7, 3, 650)]),
    ("¡Y su padre la vendió sin pensarlo!",
     [(8, 0, 420), (8, 1, 200, 1.3)]),
    ("¡Por cierto! Si te está gustando, apúntala en Manga Tracker, la app para trackear lo que lees… y guárdala en tu lista con un solo toque. Ahí llevas el registro de todo el manga, manhwa, manhua y anime que sigues: tus listas, tus amigos, tus estadísticas… ¡y hasta medallas! Solo para trackear… y gratis.",
     ("APP", [(0.0, 5.0, None, None, 3.5, CAP), (5.0, 10.0, None, None, 3.0, CAP), (10.0, 12.0, None, None, 4.0, CAP),
              (12.0, 13.0, None, None, 1.2, CAP), (13.0, 14.3, None, None, 1.2, CAP), (14.3, 16.2, None, None, 3.5, CAP)])),
    ("Pero antes de irse, Paula le soltó a su hermana: Alicia, cuida bien esa cara tan bonita… ¡es lo único que tienes!",
     [(8, 2, 620), (9, 1, 860), (9, 3, 650)]),
    ("La llevaron a la mansión de la poderosa familia Bellunita.",
     [(10, 1, 120), (10, 2, 560), (10, 3, 780)]),
    ("Allí, la jefa de sirvientas, Isabella, le dio una orden: ella sola serviría al señor de la casa. ¿Ella sola?",
     [(12, 1, 1000), (13, 0, 600), (13, 1, 230), (13, 1, 950)]),
    ("Y una advertencia: guarda silencio sobre todo lo que veas y oigas… ¡o el castigo será lo de menos!",
     [(15, 2, 1080), (15, 3, 620), (16, 0, 600)]),
    ("Paula llamó a la puerta del señor…",
     [(16, 1, 150), (16, 1, 1050), (16, 2, 300)]),
    ("Y lo que encontró dentro… ¡lo cambiaría todo!",
     [(16, 3, 620), (17, 2, 1020, 1.2)]),
    ("¿Qué crees que esconde el señor?… Te leo en comentarios. Y si la vas a leer, apúntala en Manga Tracker, la app para trackear lo que lees.",
     [(17, 3, 600, 1.1), (16, 2, 300, 1.3), (17, 2, 1020, 1.5)]),
]
GANCHO = "LA VENDIERON POR ORO…"  # ≤ 8 palabras, en pantalla desde el segundo 0
TITULO = "LA DONCELLA SECRETA DEL CONDE · CAP. 1"
VOZ = "qw"
VOZ_PERFIL = "misteriosa"
MUSICA = "tension"   # ambiente de la música (pipeline/comun/musica.py)
# palabras en color (como en los ejemplos)
CLAVE = {"padre", "oro", "libre", "paula", "fea", "polvo", "monstruo", "cinco", "madre", "huyó", "hermanas", "sálvame", "muerta",
         "enfermedad", "hambre", "brazos", "alicia", "guapa", "misterioso", "vendió", "bonita", "único", "mansión", "bellunita",
         "isabella", "sola", "señor", "silencio", "castigo", "puerta", "todo", "comentarios", "manga", "tracker", "dos", "gratis", "planificado", "registro", "capítulo", "listas", "estadísticas", "medallas"}
SUBS = [("trackear", "trakear"), ("Bellunita", "Belunita"), ("Isabella", "Isabela"), ("Manga Tracker", "Manga Tráker"), ("manhwa", "manjua"), ("manhua", "manjúa")]
