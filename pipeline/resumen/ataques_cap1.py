# Resumen del capítulo 1 de "Mis ataques básicos lo roban todo" (17/12/2026).
# Hojas de lectura = tramos de 3000 px de la tira (cum.npy de preparar.py). Tomas elegidas por el DIBUJO, no por los bocadillos (Xavi, 17/12).
CAP = "procesadas/grabacion_2026-12-16_anuncio.mp4"   # grabación de Xavi para el anuncio de mitad (16/12)
LINEAS = [
    ("¡Con simples ataques básicos… puede robarlo todo!",
     [(4, 0, 800), (7, 1, 450), (5, 1, 700)]),
    ("Lin Yebai estuvo a punto de llegar a la cima de «Bajo los dioses»… luchando contra el Cerbero del Infierno.",
     [(0, 1, 330), (0, 1, 520, 1.3), (0, 2, 330), (0, 3, 380)]),
    ("Pero la bestia lo destroza… y él solo puede pensar en una persona: Qingge.",
     [(0, 3, 1000), (1, 0, 900, 1.2), (1, 1, 300, 1.3)]),
    ("¡Y de repente, se despierta gritando en su cuarto!",
     [(1, 3, 420, 1.3), (1, 3, 920)]),
    ("Es veinte de marzo de dos mil treinta y seis… el día en que abre el juego. ¿Ha renacido?",
     [(2, 1, 250), (2, 0, 700), (3, 0, 200, 1.2)]),
    ("Y Qingge está viva. En su vida pasada, ella se convirtió en una estatua de hielo… buscándolo en una zona prohibida llena de monstruos.",
     [(2, 2, 720, 1.2), (2, 3, 130, 1.5), (2, 3, 650)]),
    ("Esta vez, no permitirá que la tragedia se repita.",
     [(3, 0, 600, 1.5), (1, 1, 960, 1.2)]),
    ("Se pone el casco… y entra en «Bajo los dioses».",
     [(3, 1, 430, 1.3), (3, 2, 820, 1.3), (3, 3, 230)]),
    ("Y al tocar la piedra del despertar… ¡le aparece un talento oculto de grado superdivino: las Manos del Hurto Arcano!",
     [(3, 3, 880, 1.3), (4, 0, 950, 1.3), (4, 1, 260), (4, 1, 860, 1.5)]),
    ("Con cada ataque básico, puede robar atributos al enemigo… ¡e incluso su identidad, o su vida!",
     [(4, 2, 560, 1.6), (7, 1, 500, 1.3)]),
    ("Elige la clase más rápida atacando, el arquero… y se pone de nombre Ye Tiandi.",
     [(5, 0, 850), (5, 1, 700), (6, 0, 230)]),
    ("¡Por cierto! Si te está gustando, apúntala en Manga Tracker, la app para trackear lo que lees… y guárdala en tu lista con un solo toque. Ahí llevas el registro de todo el manga, manhwa, manhua y anime que sigues: tus listas, tus amigos, tus estadísticas… ¡y hasta medallas! Solo para trackear… y gratis.",
     ("APP", [(0.0, 5.0, None, None, 3.5, CAP), (5.0, 10.0, None, None, 3.0, CAP), (10.0, 12.0, None, None, 4.0, CAP),
              (12.0, 13.0, None, None, 1.2, CAP), (13.0, 14.3, None, None, 1.2, CAP), (14.3, 16.2, None, None, 3.5, CAP)])),
    ("En la aldea de principiantes, todos se pelean por los monstruos de nivel uno.",
     [(5, 3, 700), (6, 0, 1100), (6, 1, 230)]),
    ("Pero él va directo a la montaña trasera: al matorral de las bolas de espinas. ¡Tienen tanta vida y defensa… que son perfectas para entrenar su talento!",
     [(6, 2, 900), (6, 3, 720, 1.4), (6, 3, 1110)]),
    ("Sus flechas solo les quitan cinco de vida… pero no ha venido a hacer daño. ¡Ha venido a robar!",
     [(7, 0, 300), (7, 0, 830, 1.4), (7, 1, 450)]),
    ("Cada flecha le roba ataque y vida… ¡y su talento sube a nivel dos! Ahora, además, puede robar objetos.",
     [(7, 2, 260), (7, 2, 700), (7, 3, 500, 1.4)]),
    ("Entonces llegan dos jugadores… y le exigen que se largue de su zona.",
     [(8, 2, 400, 1.3), (8, 1, 650, 1.3), (8, 2, 1180, 1.5)]),
    ("Él se niega… ¡y el tipo le ataca por la espalda!",
     [(8, 3, 620), (9, 0, 160)]),
    ("Pero Ye Tiandi responde con una sola flecha… ¡y le quita más de doscientos puntos de vida!",
     [(9, 0, 520), (9, 0, 900, 1.6)]),
    ("¡Piedad, jefe!… Y su compañera solo puede gritar: ¡es un monstruo!",
     [(9, 1, 170), (9, 1, 700, 1.3)]),
    ("¿Hasta dónde crees que llegará con este talento?… Te leo en comentarios. Y si la vas a leer, apúntala en Manga Tracker, la app para trackear lo que lees.",
     [(5, 1, 700, 1.3), (4, 0, 780, 1.3)]),
]
GANCHO = "SUS ATAQUES BÁSICOS LO ROBAN TODO"
TITULO = "MIS ATAQUES BÁSICOS LO ROBAN TODO · CAP. 1"
VOZ = "qw"
VOZ_PERFIL = "locutor"   # acción / juego / épica
MUSICA = "epica"   # ambiente de la música (pipeline/comun/musica.py)
CLAVE = {"básicos", "robarlo", "todo", "cima", "dioses", "cerbero", "infierno", "bestia", "qingge", "cuarto", "juego", "renacido",
         "viva", "hielo", "monstruos", "tragedia", "casco", "superdivino", "hurto", "arcano", "atributos", "identidad", "vida",
         "arquero", "tiandi", "aldea", "espinas", "defensa", "robar", "nivel", "objetos", "espalda", "flecha", "doscientos", "piedad",
         "monstruo", "talento", "comentarios", "manga", "tracker", "gratis", "registro", "listas", "estadísticas", "medallas", "trackear"}
SUBS = [("trackear", "trakear"), ("Lin Yebai", "Lin Yebái"), ("Qingge", "Chingué"), ("Ye Tiandi", "Ye Tiandí"),
        ("Manga Tracker", "Manga Tráker"), ("manhwa", "manjua"), ("manhua", "manjúa")]
