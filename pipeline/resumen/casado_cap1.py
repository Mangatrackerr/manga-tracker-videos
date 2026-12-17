# Resumen del capítulo 1 de "Cómo me convertí en un hombre casado en otro mundo" (16/12/2026).
# Mismo formato que doncella_cap1.py. Hojas de lectura = tramos de 3000 px de la tira (cum.npy uniforme).
# Ojo: el capítulo tiene un momento de desesperación con un tenedor; no se muestra esa viñeta y la voz solo dice que perdió la esperanza.
CAP = "procesadas/grabacion_2026-12-16_anuncio.mp4"   # grabación de Xavi para el anuncio de mitad (16/12)
LINEAS = [
    ("¡Le pidió a Papá Noel una familia… y despertó encerrado en otro mundo!",
     [(6, 2, 330, 1.15), (9, 3, 1080), (10, 2, 260)]),
    ("Es Nochebuena. Juhwan camina solo, entre familias felices.",
     [(0, 2, 650), (1, 0, 350), (1, 3, 160)]),
    ("Sus padres murieron en un accidente… y desde entonces, siempre ha estado solo.",
     [(1, 2, 280), (3, 0, 330)]),
    ("En la calle ve a un Papá Noel pidiendo limosna… y le da todo lo que lleva.",
     [(2, 1, 1060), (2, 3, 450), (3, 1, 560), (3, 0, 1080)]),
    ("Pero el viejo le agarra la mano… ¡y no puede soltarse!",
     [(3, 2, 600), (3, 3, 700), (4, 1, 200)]),
    ("¡He venido a conceder un deseo a un alma bondadosa! ¡Dime tu deseo!",
     [(4, 1, 1000), (4, 2, 1000), (4, 3, 800)]),
    ("Él contesta: ganar la lotería. ¿Y Papá Noel?… Ese deseo no es sincero.",
     [(5, 0, 1120), (5, 1, 950)]),
    ("Y entonces lo confiesa: quiero una familia. Una esposa como un conejo… y una hija, tan linda como una mangosta.",
     [(5, 0, 420), (5, 2, 420), (5, 2, 860), (5, 3, 1060)]),
    ("¡Papá Noel se vuelve loco! ¡Te encontraré una esposa con el corazón puro como la nieve… y una hija preciosa!",
     [(6, 2, 330), (6, 1, 560), (6, 2, 900)]),
    ("Juhwan sale corriendo, pensando que está chiflado… y se queda dormido en el metro.",
     [(7, 0, 250), (7, 1, 650), (7, 3, 140), (7, 3, 1060)]),
    ("¡Por cierto! Si te está gustando, apúntala en Manga Tracker, la app para trackear lo que lees… y guárdala en tu lista con un solo toque. Ahí llevas el registro de todo el manga, manhwa, manhua y anime que sigues: tus listas, tus amigos, tus estadísticas… ¡y hasta medallas! Solo para trackear… y gratis.",
     ("APP", [(0.0, 5.0, None, None, 3.5, CAP), (5.0, 10.0, None, None, 3.0, CAP), (10.0, 12.0, None, None, 4.0, CAP),
              (12.0, 13.0, None, None, 1.2, CAP), (13.0, 14.3, None, None, 1.2, CAP), (14.3, 16.2, None, None, 3.5, CAP)])),
    ("Pero al despertar… ¡está medio desnudo, encerrado en una jaula, sobre un carruaje!",
     [(9, 1, 150), (9, 2, 900), (9, 3, 250)]),
    ("Gente que habla un idioma que nunca ha oído, soldados con armadura… ¡Ha caído en otro mundo!",
     [(10, 1, 500), (10, 3, 860), (11, 0, 300), (11, 1, 120)]),
    ("Y lo peor: todos en ese carruaje son esclavos… y los llevan para venderlos.",
     [(13, 2, 760), (13, 3, 760), (14, 1, 560)]),
    ("Uno de ellos no aguanta el viaje. Y a él… pueblo tras pueblo, nadie lo compra.",
     [(11, 3, 800), (12, 0, 820), (14, 3, 900), (15, 3, 1000)]),
    ("Hasta que pierde toda la esperanza. ¿Esta es la felicidad de la que hablaba Papá Noel?",
     [(16, 1, 780), (13, 0, 330), (13, 0, 900)]),
    ("Y justo entonces… una chica le ofrece pan entre los barrotes. ¿Y detrás de ella? Una niña rubia, que no deja de mirarlo.",
     [(19, 0, 400), (19, 1, 330), (19, 2, 420), (19, 3, 180, 1.15)]),
    ("¿Serán la esposa y la hija que le prometió Papá Noel?",
     [(19, 0, 1150), (19, 3, 1100)]),
    ("¿Tú qué crees?… Te leo en comentarios. Y si la vas a leer, apúntala en Manga Tracker, la app para trackear lo que lees.",
     [(20, 0, 140), (19, 3, 180, 1.4)]),
]
GANCHO = "PIDIÓ UNA FAMILIA… Y ACABÓ ESCLAVO"
TITULO = "CÓMO ME CONVERTÍ EN UN HOMBRE CASADO EN OTRO MUNDO · CAP. 1"
VOZ = "qw"
VOZ_PERFIL = "joven"
MUSICA = "drama"   # ambiente de la música (pipeline/comun/musica.py)
CLAVE = {"papá", "noel", "familia", "mundo", "nochebuena", "solo", "padres", "accidente", "limosna", "soltarse", "deseo", "lotería",
         "sincero", "esposa", "conejo", "hija", "mangosta", "loco", "nieve", "preciosa", "metro", "jaula", "carruaje", "esclavos",
         "venderlos", "nadie", "esperanza", "felicidad", "pan", "niña", "rubia", "comentarios", "manga", "tracker", "gratis",
         "planificado", "registro", "capítulo", "listas", "estadísticas", "medallas"}
SUBS = [("trackear", "trakear"), ("Juhwan", "Yujuán"), ("Manga Tracker", "Manga Tráker"), ("manhwa", "manjua"), ("manhua", "manjúa")]
