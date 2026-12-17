# Resumen del capítulo 1 de "Mi esposa me esperaba en el campo de trigo" (17/12/2026).
# Hojas de lectura = tramos de 3000 px de la tira (cum.npy uniforme, preparar.py). Marca de agua: LEGIONSCANS (5 sellos tapados a mano).
# Tomas elegidas para que mande el DIBUJO (Xavi, 17/12): sin cajas de narración ni bocadillos, zoom sobre la figura cuando hace falta.
CAP = "procesadas/grabacion_2026-12-16_anuncio.mp4"   # grabación de Xavi para el anuncio de mitad (16/12)
LINEAS = [
    ("¡Se casó con su primer amor… y poco después, desapareció para siempre!",
     [(4, 3, 1000, 1.4), (0, 1, 1020, 1.2), (15, 1, 330, 1.1)]),
    ("Elric tenía catorce años cuando su padre le dio una orden: ¡te vas a casar!",
     [(0, 3, 1065, 1.8), (0, 3, 360, 1.2)]),
    ("Su prometida era Tiria, de la familia del barón Wibin. Dieciséis años… y preciosa.",
     [(2, 3, 380), (2, 1, 1050, 1.2)]),
    ("Pero una noble así… ¿casándose con el hijo de un simple comerciante? No tenía sentido.",
     [(2, 2, 640, 1.2), (2, 1, 440, 1.8)]),
    ("Su pelo era dorado, como los campos de trigo de Wibin… y sus ojos, verdes como brotes nuevos.",
     [(3, 0, 560, 1.5), (3, 1, 1000)]),
    ("Fue su primer amor.",
     [(4, 0, 650), (4, 1, 500)]),
    ("Intercambiaron los anillos… y se casaron.",
     [(4, 3, 400, 1.2), (5, 1, 1030, 1.6)]),
    ("Pero esa noche, una criada le contó la verdad.",
     [(6, 1, 1060, 1.3), (6, 2, 600, 1.2)]),
    ("La familia Wibin estaba ahogada en deudas. ¡Y su padre las pagó… a cambio de esta boda!",
     [(6, 3, 450, 1.1), (7, 0, 620, 1.3)]),
    ("¿Eso significa que ella… fue vendida?",
     [(7, 1, 660, 1.3), (7, 2, 1030, 1.1)]),
    ("¡Por cierto! Si te está gustando, apúntala en Manga Tracker, la app para trackear lo que lees… y guárdala en tu lista con un solo toque. Ahí llevas el registro de todo el manga, manhwa, manhua y anime que sigues: tus listas, tus amigos, tus estadísticas… ¡y hasta medallas! Solo para trackear… y gratis.",
     ("APP", [(0.0, 5.0, None, None, 3.5, CAP), (5.0, 10.0, None, None, 3.0, CAP), (10.0, 12.0, None, None, 4.0, CAP),
              (12.0, 13.0, None, None, 1.2, CAP), (13.0, 14.3, None, None, 1.2, CAP), (14.3, 16.2, None, None, 3.5, CAP)])),
    ("Elric salió corriendo a disculparse con ella…",
     [(8, 0, 720), (8, 1, 220, 1.2), (8, 2, 500)]),
    ("Pero al abrir la puerta… la encontró llorando, sola, sobre la cama.",
     [(8, 3, 320), (9, 0, 670, 1.3), (9, 1, 1000), (9, 2, 730, 1.2)]),
    ("Y en ese momento, decidió anular el matrimonio.",
     [(9, 3, 900, 1.2), (10, 1, 640, 1.2)]),
    ("Pero su padre lo cortó en seco: ¡ahora somos nobles, compórtate como uno!",
     [(11, 0, 780, 1.2), (11, 1, 900, 2.2)]),
    ("Para él, Elric solo era una herramienta… el hijo que nació a costa de la vida de su madre.",
     [(11, 2, 980, 1.1), (11, 3, 880, 1.4)]),
    ("Así que tomó una decisión: desaparecer. Por la chica que vendieron por dinero… y para arruinar los planes de su padre.",
     [(12, 1, 250, 1.1), (12, 2, 800, 1.1), (12, 3, 950, 1.2)]),
    ("Bajo la lluvia, cruzó los campos de trigo… y se marchó.",
     [(13, 0, 750), (13, 0, 1050), (13, 1, 120, 1.2)]),
    ("Sin dejar de preguntarse… ¿por qué lloraba Lady Tiria? ¿Por haber sido vendida?… ¿O porque no soportaba verle a él?",
     [(13, 1, 820, 1.5), (9, 1, 1000, 1.3), (13, 2, 660, 1.2)]),
    ("Llegó a una fortaleza… y allí se dio un nuevo nombre: Kashar.",
     [(13, 3, 780), (14, 0, 200, 1.5), (14, 1, 640, 1.5), (14, 2, 250, 1.1)]),
    ("Se hizo mercenario… y pasó diez años en el campo de batalla.",
     [(14, 3, 800), (15, 0, 650, 1.3)]),
    ("Hasta que todos lo conocieron como… ¡el demonio de la espada!",
     [(15, 1, 330)]),
    ("Pero nadie sabía su secreto… que aquel demonio era Elric.",
     [(15, 1, 450, 1.4), (0, 1, 1020, 1.2)]),
    ("¿Crees que su esposa lo sigue esperando?… Te leo en comentarios. Y si la vas a leer, apúntala en Manga Tracker, la app para trackear lo que lees.",
     [(2, 3, 380, 1.3), (4, 0, 650, 1.2)]),
]
GANCHO = "SE CASÓ… Y DESAPARECIÓ"
TITULO = "MI ESPOSA ME ESPERABA EN EL CAMPO DE TRIGO · CAP. 1"
VOZ = "qw"
VOZ_PERFIL = "locutor"
MUSICA = "drama"   # ambiente de la música (pipeline/comun/musica.py)
CLAVE = {"primer", "amor", "desapareció", "elric", "catorce", "padre", "casar", "tiria", "wibin", "preciosa", "noble", "comerciante",
         "sentido", "dorado", "trigo", "verdes", "anillos", "casaron", "criada", "verdad", "deudas", "boda", "vendida", "disculparse",
         "llorando", "cama", "anular", "nobles", "herramienta", "madre", "desaparecer", "dinero", "planes", "lluvia", "kashar",
         "mercenario", "diez", "demonio", "espada", "secreto", "esposa", "esperando", "comentarios", "manga", "tracker", "gratis",
         "registro", "listas", "estadísticas", "medallas"}
SUBS = [("trackear", "trakear"), ("Wibin", "Uíbin"), ("Elric", "Élric"), ("Kashar", "Kashár"), ("Lady", "Léidi"),
        ("Manga Tracker", "Manga Tráker"), ("manhwa", "manjua"), ("manhua", "manjúa")]
