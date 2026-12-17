# Resumen del capítulo 1 de "Iniciando sesión en 10.000 años en el futuro" (16/12/2026).
# Tomas = (hoja, columna, y_en_hoja[, zoom]) sobre las hojas lee_*.jpg de esta obra: cada columna es un tramo de 3000 px
# de la tira (usar cum_seg.npy como "cum" al renderizar).
CAP = "procesadas/grabacion_2026-12-16_anuncio.mp4"   # grabación de Xavi para el anuncio de mitad (16/12)
LINEAS = [
    ("¡Cada monstruo que mata… le regala su fuerza! Y todo empezó con una pesadilla.",
     [(13, 1, 600), (0, 0, 850), (0, 2, 620)]),
    ("Lu Sheng se reencarnó en otro mundo… uno donde, hace trescientos años, se abrieron grietas en el cielo y salieron monstruos.",
     [(1, 0, 1000), (7, 0, 250), (7, 0, 650)]),
    ("Para sobrevivir, la humanidad despertó un poder escondido en su cuerpo… y entró en la era de las artes marciales.",
     [(7, 1, 300), (7, 1, 900), (7, 3, 250)]),
    ("¿El problema? Su nivel de salud es de cero coma siete… ¡y para trabajar en la construcción piden cero coma ocho!",
     [(2, 0, 560), (2, 0, 900), (1, 3, 460)]),
    ("Se pasa las clases durmiendo, porque cada noche tiene la misma pesadilla: un campo en ruinas… lleno de monstruos.",
     [(1, 2, 1120), (2, 3, 420), (2, 3, 620)]),
    ("Y solo faltan doscientos días para el examen final.",
     [(1, 3, 1060)]),
    ("Al salir, en las pantallas de la ciudad solo hablan de monstruos… y una chica carga una montaña de cajas como si nada. ¿Cuándo podré ser así?",
     [(4, 0, 600), (4, 1, 380), (4, 1, 900)]),
    ("En casa, su padre vuelve destrozado del trabajo… pero aun así, le ha comprado un polvo para recuperar la salud que cuesta veinte mil.",
     [(4, 3, 200), (4, 3, 820), (5, 2, 450), (5, 2, 800)]),
    ("Su hermana pequeña ya casi llega a cero coma nueve. ¡Y él sigue igual!",
     [(6, 0, 720)]),
    ("Así que se pone a entrenar como un loco… ¡tres veces, cuatro, cinco, seis!",
     [(6, 2, 400), (6, 3, 800), (8, 0, 200), (8, 0, 950)]),
    ("Hasta que cae rendido…",
     [(8, 1, 1050)]),
    ("¡Por cierto! Si te está gustando, apúntala en Manga Tracker, la app para trackear lo que lees… y guárdala en tu lista con un solo toque. Ahí llevas el registro de todo el manga, manhwa, manhua y anime que sigues: tus listas, tus amigos, tus estadísticas… ¡y hasta medallas! Solo para trackear… y gratis.",
     ("APP", [(0.0, 5.0, None, None, 3.5, CAP), (5.0, 10.0, None, None, 3.0, CAP), (10.0, 12.0, None, None, 4.0, CAP),
              (12.0, 13.0, None, None, 1.2, CAP), (13.0, 14.3, None, None, 1.2, CAP), (14.3, 16.2, None, None, 3.5, CAP)])),
    ("Y aparece otra vez… en el campo de sus pesadillas.",
     [(8, 2, 450)]),
    ("¡Pero esta vez, un zombi se le echa encima!",
     [(8, 3, 250), (9, 0, 250), (9, 1, 200)]),
    ("Con su salud de cero coma siete… y aun así, ¡no piensa dejarse despreciar!",
     [(9, 2, 300), (9, 3, 380)]),
    ("Agarra una piedra… ¡y le aplasta la cabeza!",
     [(9, 3, 1000), (10, 0, 330), (10, 1, 470), (10, 0, 1000)]),
    ("Y entonces, una niebla negra le entra en el cuerpo. ¿Y qué ve?… Los recuerdos del zombi, de cuando era soldado.",
     [(10, 3, 250), (11, 2, 450), (11, 0, 700), (11, 1, 350)]),
    ("Y lo entiende: ¡matar monstruos no solo le da sus recuerdos… también su fuerza!",
     [(11, 2, 1050), (13, 0, 500), (13, 1, 550)]),
    ("¿Hasta dónde crees que llegará Lu Sheng?… Te leo en comentarios. Y si la vas a leer, apúntala en Manga Tracker, la app para trackear lo que lees.",
     [(13, 0, 1150), (12, 2, 700), (13, 1, 600, 1.3)]),
]
GANCHO = "ROBA PODER A LOS MONSTRUOS"  # ≤ 8 palabras, en pantalla desde el segundo 0
TITULO = "INICIANDO SESIÓN EN 10.000 AÑOS EN EL FUTURO · CAP. 1"
VOZ = "qw"
VOZ_PERFIL = "locutor"
MUSICA = "epica"   # ambiente de la música (pipeline/comun/musica.py)
CLAVE = {"monstruo", "monstruos", "fuerza", "pesadilla", "pesadillas", "lu", "sheng", "reencarnó", "trescientos", "grietas", "cielo",
         "humanidad", "poder", "artes", "marciales", "problema", "salud", "siete", "ocho", "durmiendo", "ruinas", "doscientos",
         "examen", "cajas", "padre", "veinte", "mil", "hermana", "nueve", "igual", "entrenar", "seis", "rendido", "zombi",
         "despreciar", "piedra", "cabeza", "niebla", "recuerdos", "soldado", "comentarios", "manga", "tracker", "capítulo",
         "gratis", "planificado", "registro", "listas", "estadísticas", "medallas"}
SUBS = [("trackear", "trakear"), ("Lu Sheng", "Lu Shen"), ("Manga Tracker", "Manga Tráker"), ("manhwa", "manjua"), ("manhua", "manjúa")]
