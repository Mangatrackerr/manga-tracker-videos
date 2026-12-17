# Resumen del capítulo 1 de "La resurrección del catastrófico héroe" (17/12/2026).
# Mismo formato que casado_cap1.py. Hojas de lectura = tramos de 3000 px de la tira (cum.npy uniforme, preparar.py).
# Petición de Xavi (17/12): mandan las IMÁGENES, no los bocadillos ni las cajas de narración (tomas encuadradas sobre el dibujo).
CAP = "procesadas/grabacion_2026-12-16_anuncio.mp4"   # grabación de Xavi para el anuncio de mitad (16/12)
LINEAS = [
    ("¡Era el héroe más fuerte del planeta… y sus propios compañeros lo traicionaron!",
     [(18, 3, 860, 1.15), (3, 3, 470, 1.2), (6, 1, 150, 1.2)]),
    ("Este es Lee Gun, el Despertado número trece.",
     [(0, 3, 1020, 1.25), (1, 0, 930, 1.3)]),
    ("Un día, mientras se zampa un plato de pollo frito, su compañero Hugo le suelta: ¡vas a morir mañana!",
     [(0, 1, 1110, 1.25), (0, 2, 770, 1.25), (1, 1, 1190, 1.4)]),
    ("¿Y él?… Ni se despeina. Ha matado más catástrofes que los doce santos juntos.",
     [(1, 1, 340, 1.5), (1, 2, 820, 1.2)]),
    ("Pero… ¿cómo empezó todo?",
     [(1, 3, 880)]),
    ("A finales del siglo veinte apareció la Torre del Diablo… y arrinconó a la humanidad.",
     [(2, 0, 760), (1, 3, 1050, 1.2)]),
    ("Entonces surgieron doce dioses, los Espíritus Sagrados, que eligieron a doce despertados para darles su poder.",
     [(2, 1, 930), (2, 2, 830)]),
    ("Pero apareció uno más, sin la bendición de ningún dios: ¡el decimotercero!",
     [(2, 3, 1010), (3, 0, 380, 1.3)]),
    ("Era más fuerte que todos los santos juntos… ¡arrasaba hordas de monstruos él solo!",
     [(3, 2, 720), (3, 1, 800, 1.45)]),
    ("Juntos asaltaron la Torre del Diablo para acabar con su jefe: ¡Ojo Rojo!",
     [(6, 0, 300), (6, 1, 960)]),
    ("Pero los santos solo pensaban en el dinero… y en cobrar una recompensa enorme.",
     [(4, 1, 1150, 1.3), (5, 0, 230, 1.35), (4, 3, 350, 1.25)]),
    ("¡Por cierto! Si te está gustando, apúntala en Manga Tracker, la app para trackear lo que lees… y guárdala en tu lista con un solo toque. Ahí llevas el registro de todo el manga, manhwa, manhua y anime que sigues: tus listas, tus amigos, tus estadísticas… ¡y hasta medallas! Solo para trackear… y gratis.",
     ("APP", [(0.0, 5.0, None, None, 3.5, CAP), (5.0, 10.0, None, None, 3.0, CAP), (10.0, 12.0, None, None, 4.0, CAP),
              (12.0, 13.0, None, None, 1.2, CAP), (13.0, 14.3, None, None, 1.2, CAP), (14.3, 16.2, None, None, 3.5, CAP)])),
    ("En la batalla, Ojo Rojo lo arrasó todo con fuego… ¡y todos salieron corriendo!",
     [(7, 0, 720), (7, 2, 900), (8, 2, 900), (8, 3, 520, 1.15)]),
    ("Lee Gun se quedó para acabar con él… y lo consiguió.",
     [(9, 2, 300), (10, 0, 300, 1.1)]),
    ("Pero entonces… lo apuñalaron por la espalda y lo arrojaron a una trampa.",
     [(10, 3, 720), (11, 0, 80, 1.4)]),
    ("¡Una trampa donde los monstruos aparecen sin parar!",
     [(11, 1, 900), (11, 2, 600), (11, 3, 260, 1.25)]),
    ("Sin saber cuánto tiempo pasaba, solo pensaba en una cosa: sobrevivir… y vengarse.",
     [(12, 1, 300), (12, 1, 1050), (12, 2, 1000)]),
    ("Veinte años después…",
     [(13, 0, 560, 1.25)]),
    ("El último monstruo le suplica piedad… pero Lee Gun lo aplasta sin dudar.",
     [(13, 1, 1000, 1.4), (13, 2, 700), (13, 3, 220, 1.4)]),
    ("Por fin, la trampa se rompe…",
     [(14, 0, 330, 1.25), (14, 1, 300)]),
    ("Mientras tanto, en una ciudad en ruinas, dos chicos huyen de una manada de monstruos.",
     [(15, 1, 600), (15, 3, 560), (15, 2, 780, 1.3)]),
    ("¡No tienen escapatoria!… hasta que la Torre del Diablo se derrumba delante de ellos.",
     [(16, 2, 800), (16, 3, 1120), (17, 0, 250), (17, 3, 300)]),
    ("Y de entre los escombros sale un hombre…",
     [(18, 1, 320), (18, 0, 230, 1.25)]),
    ("¡Lee Gun ha vuelto! Y viene a por los que lo traicionaron.",
     [(18, 2, 1180, 1.5), (18, 3, 860)]),
    ("¿Qué crees que les hará a los santos?… Te leo en comentarios. Y si la vas a leer, apúntala en Manga Tracker, la app para trackear lo que lees.",
     [(18, 3, 860, 1.35), (12, 2, 1000, 1.2)]),
]
GANCHO = "LO TRAICIONARON… Y HA VUELTO"
TITULO = "LA RESURRECCIÓN DEL CATASTRÓFICO HÉROE · CAP. 1"
VOZ = "qw"
VOZ_PERFIL = "locutor"   # acción épica, venganza
MUSICA = "oscura_epica"   # ambiente de la música (pipeline/comun/musica.py)
CLAVE = {"héroe", "fuerte", "traicionaron", "lee", "gun", "trece", "pollo", "hugo", "morir", "mañana", "catástrofes", "santos",
         "torre", "diablo", "humanidad", "dioses", "despertados", "poder", "decimotercero", "monstruos", "solo", "ojo", "rojo",
         "dinero", "recompensa", "fuego", "corriendo", "consiguió", "espalda", "trampa", "parar", "sobrevivir", "vengarse", "veinte",
         "piedad", "aplasta", "rompe", "ruinas", "escapatoria", "derrumba", "escombros", "vuelto", "comentarios", "manga", "tracker",
         "gratis", "registro", "listas", "estadísticas", "medallas", "trackear"}
SUBS = [("trackear", "trakear"), ("Lee Gun", "Li Gun"), ("Manga Tracker", "Manga Tráker"), ("manhwa", "manjua"), ("manhua", "manjúa")]
