# Personajes distintos para cada vídeo (16/11/2026). Uso: MO.set_look(**LOOKS["nombre"]).
LOOKS = {
 # chico cocinero de ramen: pañuelo rojo, chaqueta blanca, delantal azul marino
 "kenji": dict(skin=(236, 190, 150), hair=(30, 24, 22), hair_l=(70, 58, 52), hair_style="short", hat="bandana", hat_c=(215, 50, 50),
               top="chef", top_c=(248, 248, 250), top_d=(220, 220, 228), top_l=(255, 255, 255), inner=(215, 50, 50), apron=(40, 52, 96),
               bottom="jeans", bottom_c=(40, 40, 52), shoe=(40, 40, 46), sole=(20, 20, 24)),
 # chica de cine: dos moños rosas, chaqueta amarilla, falda vaquera
 "yuna": dict(skin=(250, 214, 190), hair=(240, 120, 170), hair_l=(255, 170, 205), hair_style="buns", lashes=True, iris=(90, 60, 160),
              top="jacket", top_c=(250, 196, 50), top_d=(210, 150, 20), top_l=(255, 220, 110), inner=(40, 36, 60),
              bottom="skirt", bottom_c=(70, 100, 170), socks=(255, 255, 255), shoe=(230, 60, 90), sole=(150, 30, 60), blush=(255, 150, 170)),
 # chica de biblioteca: pelo largo granate, gafas, jersey verde, falda de cuadros
 "aiko": dict(skin=(244, 206, 176), hair=(120, 34, 44), hair_l=(170, 70, 80), hair_style="long", lashes=True, glasses=(40, 30, 40), iris=(60, 120, 80),
              top="sweater", top_c=(70, 140, 100), top_d=(50, 110, 78), top_l=(100, 170, 130), inner=(250, 250, 250),
              bottom="skirt", bottom_c=(110, 70, 60), socks=(40, 36, 50), shoe=(80, 50, 40), sole=(40, 26, 20)),
 # chico de montaña: piel morena, pelo de punta castaño, gorra hacia atrás verde, camiseta naranja con raya
 "taro": dict(skin=(176, 120, 84), hair=(90, 56, 30), hair_l=(130, 90, 54), hair_style="spiky", hat=None,
              top="tee", top_c=(40, 160, 150), top_d=(28, 120, 112), top_l=(70, 190, 180), stripe=(250, 250, 250),
              bottom="shorts", bottom_c=(60, 60, 80), socks=(250, 250, 250), shoe=(250, 200, 40), sole=(150, 110, 20), blush=(200, 110, 90)),
 # chica deportista: pelo corto azul en coleta, chándal rojo con raya blanca
 "mika": dict(skin=(232, 180, 140), hair=(40, 60, 130), hair_l=(80, 110, 190), hair_style="ponytail", lashes=True, hat="headband", hat_c=(255, 255, 255),
              top="jacket", top_c=(220, 50, 60), top_d=(170, 30, 40), top_l=(245, 100, 100), inner=(255, 255, 255),
              bottom="track", bottom_c=(200, 40, 52), stripe=(255, 255, 255), shoe=(255, 255, 255), sole=(60, 60, 80)),
 # ---- lote 2026-11-20x (uno por vídeo) ----
 # oficinista (isekai): pelo rizado negro, gafas, chaqueta gris de traje, camisa blanca, pantalón oscuro
 "ren": dict(skin=(240, 200, 166), hair=(26, 22, 30), hair_l=(66, 60, 80), hair_style="curly", glasses=(30, 30, 40),
             top="jacket", top_c=(110, 116, 130), top_d=(84, 90, 104), top_l=(140, 146, 160), inner=(250, 250, 255),
             bottom="jeans", bottom_c=(46, 48, 60), shoe=(30, 26, 26), sole=(14, 12, 12)),
 # chica de playa (Hawái): pelo largo negro, camiseta de tirantes coral, shorts vaqueros, chanclas amarillas
 "leilani": dict(skin=(196, 140, 100), hair=(24, 18, 20), hair_l=(70, 50, 50), hair_style="long", lashes=True, iris=(70, 40, 20),
                 top="tank", top_c=(255, 120, 100), top_d=(220, 90, 76), top_l=(255, 160, 140), inner=(255, 120, 100),
                 bottom="shorts", bottom_c=(80, 130, 200), socks=(196, 140, 100), shoe=(250, 210, 60), sole=(200, 160, 30), blush=(230, 120, 100)),
 # estudiante del metro: media melena lila, uniforme azul marino con lazo, falda gris
 "sora": dict(skin=(250, 220, 196), hair=(150, 120, 220), hair_l=(190, 165, 245), hair_style="bob", lashes=True, iris=(80, 60, 160),
              top="uniform", top_c=(40, 52, 100), top_d=(28, 38, 76), top_l=(70, 84, 140), inner=(250, 250, 255),
              bottom="skirt", bottom_c=(120, 120, 140), socks=(30, 30, 40), shoe=(60, 40, 30), sole=(30, 20, 14)),
 # chico explorador de bichos: pelo rizado naranja, camiseta verde oliva con raya, pantalón corto beige
 "kaito": dict(skin=(246, 206, 170), hair=(220, 110, 40), hair_l=(250, 160, 90), hair_style="curly",
               top="tee", top_c=(110, 130, 60), top_d=(84, 100, 44), top_l=(140, 160, 84), stripe=(250, 230, 120),
               bottom="shorts", bottom_c=(190, 160, 110), socks=(250, 250, 250), shoe=(120, 80, 50), sole=(60, 40, 24), blush=(250, 150, 120)),
 # barista de la cafetería-librería: coleta castaña, jersey crema, delantal verde
 "nora": dict(skin=(236, 192, 160), hair=(110, 64, 36), hair_l=(160, 104, 66), hair_style="ponytail", lashes=True, iris=(90, 60, 30),
              top="sweater", top_c=(240, 226, 200), top_d=(214, 198, 170), top_l=(252, 242, 222), inner=(240, 226, 200), apron=(50, 110, 80),
              bottom="jeans", bottom_c=(50, 60, 90), shoe=(140, 90, 60), sole=(70, 44, 30)),
 # marinero: pañuelo azul, camiseta de tirantes blanca con raya roja, pantalón de chándal azul
 "hiro": dict(skin=(214, 160, 120), hair=(40, 30, 26), hair_l=(90, 70, 60), hair_style="spiky", hat="bandana", hat_c=(40, 90, 200),
              top="tank", top_c=(250, 250, 250), top_d=(220, 220, 228), top_l=(255, 255, 255), stripe=(220, 50, 60), inner=(250, 250, 250),
              bottom="track", bottom_c=(40, 60, 120), stripe_b=(250, 250, 250), shoe=(250, 250, 250), sole=(80, 80, 96), blush=(220, 130, 110)),
 # chica urbana de neón: pelo corto rosa chicle, chaqueta negra, vaqueros, zapatillas moradas
 "jin": dict(skin=(248, 216, 190), hair=(255, 110, 180), hair_l=(255, 170, 215), hair_style="short", lashes=True, iris=(60, 40, 90),
             top="jacket", top_c=(36, 34, 44), top_d=(24, 22, 30), top_l=(70, 68, 84), inner=(120, 220, 255),
             bottom="jeans", bottom_c=(60, 70, 110), shoe=(150, 90, 230), sole=(80, 40, 140)),
 # chica de gala: pelo largo rubio, chaqueta roja elegante, falda negra
 "mei": dict(skin=(250, 222, 200), hair=(240, 200, 100), hair_l=(255, 230, 160), hair_style="long", lashes=True, iris=(40, 90, 150),
             top="jacket", top_c=(190, 30, 50), top_d=(150, 20, 36), top_l=(225, 70, 84), inner=(30, 26, 34),
             bottom="skirt", bottom_c=(30, 26, 34), socks=(30, 26, 34), shoe=(230, 190, 80), sole=(150, 110, 30)),
 # astrónoma: media melena plateada, gafas, sudadera turquesa, falda azul noche
 "luna": dict(skin=(232, 196, 170), hair=(200, 206, 222), hair_l=(240, 244, 255), hair_style="bob", lashes=True, glasses=(60, 50, 90), iris=(60, 110, 160),
              top="hoodie", top_c=(40, 170, 170), top_d=(28, 130, 130), top_l=(80, 205, 200), inner=(240, 250, 250),
              bottom="skirt", bottom_c=(40, 46, 100), socks=(250, 250, 250), shoe=(40, 40, 60), sole=(20, 20, 30)),
 # chico de karaoke: pelo corto turquesa, cinta roja, camiseta de tirantes amarilla, vaqueros negros
 "dai": dict(skin=(226, 176, 136), hair=(40, 170, 180), hair_l=(110, 215, 220), hair_style="short", hat="headband", hat_c=(230, 40, 60),
             top="tank", top_c=(255, 210, 50), top_d=(220, 170, 20), top_l=(255, 230, 120), inner=(255, 210, 50),
             bottom="jeans", bottom_c=(34, 34, 44), shoe=(250, 250, 250), sole=(230, 40, 60), blush=(240, 140, 110)),
 # ---- lote 2026-11-21y (uno por vídeo) ----
 # chica de la lavandería: moños dobles verde menta, sudadera lila con capucha, pantalón de chándal gris
 "momo": dict(skin=(246, 212, 186), hair=(110, 200, 170), hair_l=(160, 230, 205), hair_style="buns", lashes=True, iris=(50, 110, 90),
              top="hoodie", top_c=(190, 160, 230), top_d=(160, 128, 205), top_l=(215, 190, 245), inner=(250, 250, 255),
              bottom="track", bottom_c=(130, 130, 145), stripe_b=(250, 250, 250), shoe=(250, 250, 250), sole=(150, 150, 170), blush=(255, 160, 170)),
 # chica del futuro: media melena azul eléctrico, chaqueta blanca con interior amarillo, falda azul marino
 "hana": dict(skin=(250, 224, 202), hair=(50, 120, 230), hair_l=(110, 170, 250), hair_style="bob", lashes=True, iris=(40, 80, 170),
              top="jacket", top_c=(245, 246, 250), top_d=(210, 214, 225), top_l=(255, 255, 255), inner=(255, 210, 60),
              bottom="skirt", bottom_c=(30, 50, 110), socks=(255, 255, 255), shoe=(230, 60, 60), sole=(150, 30, 30), blush=(255, 160, 170)),
 # futbolista: pelo de punta negro, cinta blanca, camiseta blanca con raya azul, pantalón corto azul
 "rio": dict(skin=(214, 166, 126), hair=(28, 22, 20), hair_l=(70, 60, 56), hair_style="spiky", hat="headband", hat_c=(250, 250, 250),
             top="tee", top_c=(250, 250, 252), top_d=(215, 218, 228), top_l=(255, 255, 255), stripe=(40, 90, 220),
             bottom="shorts", bottom_c=(40, 90, 220), socks=(250, 250, 250), shoe=(30, 30, 36), sole=(250, 250, 250), blush=(220, 130, 110)),
 # chica de la pizzería: coleta pelirroja, pañuelo rojo, camiseta verde con raya blanca, vaqueros
 "yui": dict(skin=(252, 222, 200), hair=(200, 80, 40), hair_l=(240, 130, 80), hair_style="ponytail", lashes=True, iris=(60, 110, 60), hat="bandana", hat_c=(210, 40, 40),
             top="tee", top_c=(40, 150, 80), top_d=(28, 116, 60), top_l=(80, 185, 115), stripe=(250, 250, 250),
             bottom="jeans", bottom_c=(60, 80, 130), shoe=(250, 250, 250), sole=(210, 40, 40), blush=(250, 150, 140)),
 # chico del parque de cerezos: pelo rizado castaño claro, gafas redondas, jersey rosa palo, pantalón beige
 "takumi": dict(skin=(244, 208, 176), hair=(150, 100, 60), hair_l=(200, 150, 100), hair_style="curly", glasses=(70, 50, 40),
                top="sweater", top_c=(240, 170, 190), top_d=(215, 140, 162), top_l=(250, 200, 215), inner=(250, 250, 250),
                bottom="jeans", bottom_c=(200, 180, 140), shoe=(110, 70, 50), sole=(60, 40, 26)),
 # detective: pelo largo castaño oscuro, gafas, gabardina beige, falda marrón
 "iris": dict(skin=(240, 204, 176), hair=(70, 40, 30), hair_l=(120, 80, 60), hair_style="long", lashes=True, glasses=(30, 30, 30), iris=(90, 60, 40),
              top="jacket", top_c=(200, 170, 120), top_d=(170, 140, 96), top_l=(225, 200, 150), inner=(250, 250, 250),
              bottom="skirt", bottom_c=(100, 64, 44), socks=(40, 36, 40), shoe=(60, 40, 30), sole=(30, 20, 14)),
 # chico gótico del huerto: pelo de punta blanco, chaqueta negra con interior rojo, vaqueros negros
 "kuro": dict(skin=(232, 214, 210), hair=(235, 235, 240), hair_l=(255, 255, 255), hair_style="spiky", iris=(170, 40, 60),
              top="jacket", top_c=(30, 28, 36), top_d=(18, 16, 22), top_l=(64, 60, 74), inner=(190, 30, 50),
              bottom="jeans", bottom_c=(26, 26, 32), shoe=(60, 20, 30), sole=(20, 10, 14)),
 # jugadora de voleibol: coleta negra, cinta naranja, camiseta de tirantes naranja con raya negra, pantalón corto negro
 "nami": dict(skin=(226, 180, 140), hair=(26, 22, 24), hair_l=(70, 62, 66), hair_style="ponytail", lashes=True, iris=(80, 50, 30), hat="headband", hat_c=(255, 140, 30),
              top="tank", top_c=(255, 140, 30), top_d=(225, 110, 20), top_l=(255, 175, 90), stripe=(30, 30, 36), inner=(255, 140, 30),
              bottom="shorts", bottom_c=(30, 30, 36), socks=(250, 250, 250), shoe=(250, 250, 250), sole=(255, 140, 30), blush=(240, 140, 110)),
 # ---- lote 2026-11-27z (uno por vídeo) ----
 # chico de la aldea: pelo corto negro, cinta verde, chaqueta verde oliva, chándal gris
 "goro": dict(skin=(226, 182, 146), hair=(24, 20, 22), hair_l=(66, 60, 64), hair_style="short", hat="headband", hat_c=(60, 140, 80),
              top="jacket", top_c=(100, 120, 70), top_d=(76, 94, 50), top_l=(130, 150, 96), inner=(40, 40, 50),
              bottom="track", bottom_c=(110, 110, 124), stripe_b=(40, 40, 50), shoe=(40, 40, 46), sole=(20, 20, 24)),
 # jueza: media melena granate, chaqueta negra, camisa blanca, falda gris
 "rina": dict(skin=(244, 210, 184), hair=(130, 30, 50), hair_l=(180, 70, 90), hair_style="bob", lashes=True, iris=(90, 40, 50),
              top="jacket", top_c=(30, 28, 36), top_d=(18, 16, 22), top_l=(64, 60, 74), inner=(250, 250, 255),
              bottom="skirt", bottom_c=(110, 110, 124), socks=(30, 30, 36), shoe=(30, 26, 30), sole=(14, 12, 14)),
 # chico del planeta: pelo rizado castaño oscuro, sudadera roja, chándal negro
 "kenta": dict(skin=(200, 150, 112), hair=(70, 44, 30), hair_l=(120, 84, 60), hair_style="curly",
               top="hoodie", top_c=(210, 50, 56), top_d=(170, 34, 40), top_l=(240, 96, 100), inner=(250, 250, 250),
               bottom="track", bottom_c=(30, 30, 38), stripe_b=(250, 250, 250), shoe=(250, 250, 250), sole=(210, 50, 56), blush=(220, 120, 100)),
 # chica del desván: coleta castaña clara, jersey mostaza, vaqueros
 "chiho": dict(skin=(250, 220, 196), hair=(170, 120, 70), hair_l=(210, 165, 110), hair_style="ponytail", lashes=True, iris=(90, 70, 40),
               top="sweater", top_c=(230, 180, 50), top_d=(200, 150, 30), top_l=(245, 205, 100), inner=(250, 250, 250),
               bottom="jeans", bottom_c=(70, 90, 140), shoe=(200, 70, 60), sole=(120, 40, 30), blush=(255, 160, 150)),
 # chica del kiosco: moños negros, chaqueta turquesa, falda blanca
 "aya": dict(skin=(238, 196, 164), hair=(30, 24, 30), hair_l=(76, 66, 80), hair_style="buns", lashes=True, iris=(40, 90, 110),
             top="jacket", top_c=(40, 170, 180), top_d=(28, 130, 140), top_l=(90, 205, 210), inner=(250, 240, 120),
             bottom="skirt", bottom_c=(245, 245, 250), socks=(40, 40, 50), shoe=(40, 40, 50), sole=(20, 20, 24)),
 # montañero: pelo de punta castaño, pañuelo verde, chaqueta naranja, chándal azul
 "sho": dict(skin=(236, 196, 160), hair=(110, 70, 40), hair_l=(160, 110, 70), hair_style="spiky", hat="bandana", hat_c=(40, 150, 90),
             top="jacket", top_c=(250, 130, 40), top_d=(220, 100, 20), top_l=(255, 170, 90), inner=(250, 250, 250),
             bottom="track", bottom_c=(40, 70, 150), stripe_b=(250, 250, 250), shoe=(120, 80, 50), sole=(60, 40, 24), blush=(240, 140, 120)),
 # chica del gimnasio: pelo corto blanco, cinta roja, camiseta de tirantes gris, chándal negro
 "kana": dict(skin=(214, 168, 130), hair=(240, 240, 245), hair_l=(255, 255, 255), hair_style="short", lashes=True, iris=(150, 60, 50), hat="headband", hat_c=(220, 40, 50),
              top="tank", top_c=(130, 134, 146), top_d=(104, 108, 120), top_l=(160, 164, 176), inner=(130, 134, 146),
              bottom="track", bottom_c=(26, 26, 32), stripe_b=(220, 40, 50), shoe=(250, 250, 250), sole=(220, 40, 50), blush=(230, 130, 110)),
 # estudiante del aula: pelo corto azul marino, gafas, uniforme con lazo, pantalón gris
 "yuto": dict(skin=(246, 212, 182), hair=(30, 40, 90), hair_l=(70, 84, 140), hair_style="short", glasses=(40, 40, 50),
              top="uniform", top_c=(60, 64, 76), top_d=(44, 48, 58), top_l=(90, 94, 108), inner=(250, 250, 255),
              bottom="jeans", bottom_c=(110, 112, 124), shoe=(50, 36, 30), sole=(24, 18, 14)),
 # --- lote 2026-12-01a ---
 # impresor: pelo corto pelirrojo, camiseta blanca, delantal azul, vaqueros
 "haru": dict(skin=(246, 210, 180), hair=(200, 80, 40), hair_l=(240, 130, 80), hair_style="short", apron=(50, 90, 160),
              top="tee", top_c=(245, 245, 245), top_d=(215, 215, 220), top_l=(255, 255, 255), inner=(245, 245, 245),
              bottom="jeans", bottom_c=(60, 70, 100), shoe=(60, 40, 30), sole=(30, 20, 14), blush=(240, 150, 130)),
 # chica del videoclub: media melena morada, chaqueta vaquera, falda negra
 "saki": dict(skin=(246, 214, 190), hair=(110, 60, 160), hair_l=(160, 110, 210), hair_style="bob", lashes=True, iris=(90, 60, 130),
              top="jacket", top_c=(80, 120, 180), top_d=(60, 96, 150), top_l=(120, 160, 210), inner=(250, 230, 90),
              bottom="skirt", bottom_c=(34, 30, 40), socks=(250, 250, 250), shoe=(200, 40, 60), sole=(120, 20, 30)),
 # fan de los villanos: pelo de punta negro, chaqueta negra y roja, chándal gris oscuro
 "daichi": dict(skin=(222, 180, 144), hair=(20, 18, 26), hair_l=(70, 60, 90), hair_style="spiky",
                top="jacket", top_c=(30, 28, 36), top_d=(16, 14, 20), top_l=(70, 66, 80), inner=(200, 30, 40),
                bottom="track", bottom_c=(60, 60, 70), stripe_b=(200, 30, 40), shoe=(30, 30, 36), sole=(200, 30, 40)),
 # chica de Navidad: pelo largo castaño, cinta blanca, jersey rojo, vaqueros
 "yuki": dict(skin=(250, 222, 200), hair=(110, 60, 30), hair_l=(160, 100, 60), hair_style="long", lashes=True, iris=(90, 60, 30), hat="headband", hat_c=(250, 250, 250),
              top="sweater", top_c=(200, 40, 50), top_d=(160, 26, 36), top_l=(235, 90, 96), inner=(250, 250, 250),
              bottom="jeans", bottom_c=(50, 60, 100), shoe=(110, 70, 40), sole=(60, 36, 20), blush=(255, 150, 150)),
 # chica del bosque: coleta rubia oscura, chaqueta verde oliva, pantalón corto marrón
 "mio": dict(skin=(240, 200, 166), hair=(190, 150, 70), hair_l=(230, 195, 120), hair_style="ponytail", lashes=True, iris=(70, 110, 60),
             top="jacket", top_c=(110, 130, 60), top_d=(86, 104, 40), top_l=(140, 160, 90), inner=(240, 220, 180),
             bottom="shorts", bottom_c=(120, 80, 50), socks=(240, 240, 240), shoe=(120, 70, 40), sole=(60, 36, 20), blush=(240, 150, 120)),
 # chico del festival: pelo de punta rubio, camiseta negra, vaqueros
 "ryo": dict(skin=(232, 190, 150), hair=(240, 200, 80), hair_l=(255, 230, 140), hair_style="spiky",
             top="tee", top_c=(30, 30, 36), top_d=(18, 18, 22), top_l=(64, 64, 74), inner=(30, 30, 36),
             bottom="jeans", bottom_c=(80, 110, 160), shoe=(250, 250, 250), sole=(40, 40, 46)),
 # chica retro: moños rosas, jersey azul cielo, falda de cuadros (rojo)
 "emi": dict(skin=(244, 206, 176), hair=(240, 130, 170), hair_l=(255, 180, 210), hair_style="buns", lashes=True, iris=(130, 60, 90),
             top="sweater", top_c=(110, 180, 230), top_d=(80, 150, 200), top_l=(150, 210, 250), inner=(250, 250, 250),
             bottom="skirt", bottom_c=(190, 50, 60), socks=(250, 250, 250), shoe=(40, 30, 30), sole=(20, 14, 14), blush=(255, 150, 160)),
 # chico del faro: pelo rizado negro, gafas, jersey azul marino, pantalón beige
 "tomo": dict(skin=(190, 140, 104), hair=(26, 22, 24), hair_l=(70, 60, 64), hair_style="curly", glasses=(40, 40, 50),
              top="sweater", top_c=(30, 44, 90), top_d=(20, 30, 66), top_l=(60, 80, 130), inner=(250, 250, 250),
              bottom="jeans", bottom_c=(200, 180, 140), shoe=(90, 60, 40), sole=(40, 26, 18)),
 # --- lote 2026-12-10b ---
 # chica del mirador: melena larga negra, gorro de lana (cinta) granate, chaqueta mostaza, vaqueros
 "airi": dict(skin=(248, 216, 192), hair=(30, 24, 36), hair_l=(80, 70, 96), hair_style="long", lashes=True, iris=(70, 50, 40), hat="headband", hat_c=(150, 40, 60),
              top="jacket", top_c=(220, 170, 60), top_d=(190, 140, 40), top_l=(245, 200, 100), inner=(250, 250, 250),
              bottom="jeans", bottom_c=(40, 50, 90), shoe=(250, 250, 250), sole=(60, 60, 70), blush=(250, 150, 140)),
 # chico del teatro: pelo corto castaño claro, jersey negro, pantalón gris
 "shin": dict(skin=(236, 196, 160), hair=(150, 100, 60), hair_l=(200, 150, 100), hair_style="short",
              top="sweater", top_c=(36, 34, 40), top_d=(22, 20, 26), top_l=(70, 66, 76), inner=(220, 220, 220),
              bottom="jeans", bottom_c=(110, 110, 120), shoe=(60, 40, 30), sole=(30, 20, 14)),
 # chica del parque: media melena pelirroja, camiseta verde, pantalón corto vaquero
 "kaede": dict(skin=(250, 220, 196), hair=(200, 80, 40), hair_l=(240, 130, 80), hair_style="bob", lashes=True, iris=(60, 110, 70),
               top="tee", top_c=(70, 170, 110), top_d=(50, 140, 86), top_l=(110, 200, 140), inner=(70, 170, 110),
               bottom="shorts", bottom_c=(70, 100, 160), socks=(250, 250, 250), shoe=(240, 240, 240), sole=(200, 60, 60), blush=(255, 150, 140)),
 # chico de la librería: pelo rizado castaño, gafas, delantal de librero, camisa azul
 "kei": dict(skin=(210, 160, 120), hair=(90, 60, 40), hair_l=(140, 100, 70), hair_style="curly", glasses=(30, 30, 40), apron=(60, 110, 80),
             top="tee", top_c=(90, 140, 200), top_d=(70, 116, 170), top_l=(130, 170, 230), inner=(90, 140, 200),
             bottom="jeans", bottom_c=(50, 50, 60), shoe=(90, 60, 40), sole=(40, 26, 18)),
 # chica superviviente: coleta castaña, pañuelo rojo, chaqueta caqui, chándal negro
 "hina": dict(skin=(232, 190, 156), hair=(100, 60, 36), hair_l=(150, 100, 66), hair_style="ponytail", lashes=True, iris=(80, 60, 40), hat="bandana", hat_c=(200, 40, 40),
              top="jacket", top_c=(130, 120, 80), top_d=(104, 96, 60), top_l=(160, 150, 110), inner=(40, 40, 40),
              bottom="track", bottom_c=(36, 36, 40), stripe_b=(200, 40, 40), shoe=(60, 50, 40), sole=(30, 24, 20), blush=(240, 150, 130)),
 # presentadora del debate: moños negros, uniforme azul marino, falda gris
 "sara": dict(skin=(200, 150, 116), hair=(24, 20, 26), hair_l=(70, 60, 76), hair_style="buns", lashes=True, iris=(60, 40, 30),
              top="uniform", top_c=(30, 40, 80), top_d=(20, 28, 60), top_l=(60, 74, 120), inner=(250, 250, 250),
              bottom="skirt", bottom_c=(110, 110, 120), socks=(30, 30, 40), shoe=(30, 26, 30), sole=(14, 12, 14), blush=(230, 130, 120)),
 # chico del mercadillo: pelo de punta blanco, gorra no (cinta azul), sudadera roja, vaqueros
 "jun": dict(skin=(244, 206, 176), hair=(235, 235, 240), hair_l=(255, 255, 255), hair_style="short", hat="headband", hat_c=(60, 120, 220),
             top="hoodie", top_c=(210, 50, 50), top_d=(170, 34, 34), top_l=(240, 100, 96), inner=(250, 250, 250),
             bottom="jeans", bottom_c=(50, 70, 120), shoe=(30, 30, 36), sole=(240, 240, 240)),
 # chico del acuario: pelo azul oscuro de punta, camiseta de tirantes blanca, pantalón de chándal azul
 "nao": dict(skin=(226, 182, 146), hair=(30, 50, 110), hair_l=(70, 100, 170), hair_style="spiky",
             top="tank", top_c=(245, 245, 245), top_d=(210, 210, 214), top_l=(255, 255, 255), inner=(245, 245, 245),
             bottom="track", bottom_c=(40, 80, 160), stripe_b=(250, 250, 250), shoe=(250, 200, 60), sole=(60, 50, 30)),
 # --- lote 2026-12-14c ---
 # chico del autocine: pelo corto negro, gorra roja, cazadora vaquera, pantalón negro
 "koji": dict(skin=(226, 182, 146), hair=(24, 20, 24), hair_l=(70, 60, 70), hair_style="short",
              top="jacket", top_c=(80, 120, 180), top_d=(60, 96, 150), top_l=(120, 160, 210), inner=(250, 250, 250),
              bottom="jeans", bottom_c=(30, 30, 36), shoe=(250, 250, 250), sole=(200, 40, 40)),
 # chico del estudio: pelo rizado castaño oscuro, camiseta morada, chándal gris
 "gen": dict(skin=(200, 150, 112), hair=(60, 40, 30), hair_l=(110, 80, 60), hair_style="curly",
             top="tee", top_c=(120, 70, 190), top_d=(96, 50, 160), top_l=(160, 110, 220), inner=(120, 70, 190),
             bottom="track", bottom_c=(110, 110, 120), stripe_b=(250, 250, 250), shoe=(30, 30, 36), sole=(250, 250, 250)),
 # chica de la parada: melena larga castaña clara, chaqueta amarilla de lluvia, falda azul marino
 "fumi": dict(skin=(250, 222, 200), hair=(170, 120, 80), hair_l=(210, 170, 120), hair_style="long", lashes=True, iris=(70, 90, 120),
              top="jacket", top_c=(250, 210, 60), top_d=(220, 180, 40), top_l=(255, 230, 120), inner=(250, 250, 250),
              bottom="skirt", bottom_c=(30, 40, 80), socks=(250, 250, 250), shoe=(200, 50, 60), sole=(120, 30, 40), blush=(255, 150, 150)),
 # chica del museo: media melena lila, gafas, jersey verde botella, pantalón beige
 "rei": dict(skin=(236, 200, 170), hair=(170, 130, 210), hair_l=(210, 180, 240), hair_style="bob", lashes=True, iris=(60, 60, 80), glasses=(40, 40, 50),
             top="sweater", top_c=(30, 100, 70), top_d=(20, 76, 52), top_l=(60, 140, 100), inner=(250, 250, 250),
             bottom="jeans", bottom_c=(200, 180, 140), shoe=(90, 60, 40), sole=(40, 26, 18), blush=(240, 150, 140)),
 # doctor de la consulta: pelo rizado canoso-negro, bata (uniforme blanco), pantalón azul
 "toshi": dict(skin=(190, 140, 104), hair=(40, 36, 40), hair_l=(110, 104, 110), hair_style="curly", glasses=(30, 30, 40),
               top="uniform", top_c=(245, 245, 248), top_d=(210, 210, 220), top_l=(255, 255, 255), inner=(90, 170, 200),
               bottom="jeans", bottom_c=(60, 90, 150), shoe=(250, 250, 250), sole=(150, 150, 160)),
 # chico del circuito: pelo de punta naranja, cinta negra, mono de piloto (chaqueta roja), pantalón de chándal rojo
 "natsu": dict(skin=(240, 200, 164), hair=(240, 120, 40), hair_l=(255, 170, 90), hair_style="spiky", hat="headband", hat_c=(30, 30, 36),
               top="jacket", top_c=(220, 40, 40), top_d=(180, 26, 26), top_l=(250, 90, 80), inner=(250, 250, 250),
               bottom="track", bottom_c=(200, 30, 30), stripe_b=(250, 250, 250), shoe=(30, 30, 36), sole=(250, 250, 250)),
 # chica de la convención: moños azules, camiseta rosa, pantalón corto negro
 "yua": dict(skin=(244, 210, 184), hair=(60, 120, 220), hair_l=(110, 170, 250), hair_style="buns", lashes=True, iris=(60, 80, 140),
             top="tee", top_c=(250, 130, 170), top_d=(220, 100, 140), top_l=(255, 170, 200), inner=(250, 130, 170),
             bottom="shorts", bottom_c=(30, 30, 36), socks=(250, 250, 250), shoe=(250, 250, 250), sole=(250, 130, 170), blush=(255, 140, 160)),
 # chico del dojo: pelo corto negro de punta, pañuelo blanco, chaqueta de uniforme azul índigo, pantalón negro
 "akira": dict(skin=(214, 168, 128), hair=(20, 18, 22), hair_l=(66, 60, 70), hair_style="spiky", hat="bandana", hat_c=(245, 245, 245),
               top="uniform", top_c=(40, 50, 100), top_d=(28, 36, 76), top_l=(70, 84, 140), inner=(245, 245, 245),
               bottom="track", bottom_c=(24, 24, 30), stripe_b=(24, 24, 30), shoe=(40, 30, 24), sole=(20, 14, 10)),
 # --- lote 2026-12-19d ---
 # chico del coliseo: pelo de punta blanco, cinta roja, camiseta de tirantes negra, chándal azul
 "riku": dict(skin=(222, 176, 136), hair=(235, 235, 240), hair_l=(255, 255, 255), hair_style="spiky", hat="headband", hat_c=(210, 40, 50),
              top="tank", top_c=(30, 30, 36), top_d=(20, 20, 24), top_l=(70, 70, 80), inner=(30, 30, 36),
              bottom="track", bottom_c=(40, 70, 160), stripe_b=(250, 250, 250), shoe=(250, 250, 250), sole=(40, 70, 160)),
 # chico de la habitación a las 3 a. m.: pelo rizado negro, gafas, sudadera verde menta, pantalón corto gris
 "sota": dict(skin=(176, 124, 90), hair=(26, 22, 26), hair_l=(80, 70, 80), hair_style="curly", glasses=(30, 30, 40),
              top="hoodie", top_c=(120, 200, 170), top_d=(90, 170, 140), top_l=(160, 230, 200), inner=(120, 200, 170),
              bottom="shorts", bottom_c=(110, 110, 120), socks=(250, 250, 250), shoe=(60, 60, 70), sole=(250, 250, 250)),
 # chica de la panadería: media melena pelirroja, delantal, camiseta blanca, falda marrón
 "hotaru": dict(skin=(250, 220, 196), hair=(200, 80, 40), hair_l=(240, 130, 80), hair_style="bob", lashes=True, iris=(70, 110, 70),
                top="tee", top_c=(250, 250, 250), top_d=(220, 220, 225), top_l=(255, 255, 255), inner=(250, 250, 250), apron=(240, 170, 90),
                bottom="skirt", bottom_c=(120, 80, 50), socks=(250, 250, 250), shoe=(90, 50, 30), sole=(40, 24, 14), blush=(255, 150, 140)),
 # chico de la plaza en Nochevieja: pelo corto castaño, jersey rojo, vaqueros
 "taiga": dict(skin=(240, 204, 172), hair=(110, 70, 40), hair_l=(160, 110, 70), hair_style="short",
               top="sweater", top_c=(200, 40, 50), top_d=(160, 26, 36), top_l=(240, 90, 90), inner=(250, 250, 250),
               bottom="jeans", bottom_c=(50, 70, 120), shoe=(110, 70, 40), sole=(40, 26, 18)),
 # --- lote 2026-12-21e ---
 # chica del pasillo de taquillas: coleta morada, uniforme azul marino, falda gris
 "suzu": dict(skin=(246, 214, 190), hair=(130, 70, 170), hair_l=(180, 120, 220), hair_style="ponytail", lashes=True, iris=(90, 60, 130),
              top="uniform", top_c=(40, 50, 90), top_d=(28, 36, 66), top_l=(70, 84, 130), inner=(250, 250, 250),
              bottom="skirt", bottom_c=(120, 120, 130), socks=(30, 30, 40), shoe=(60, 40, 30), sole=(30, 20, 14), blush=(255, 150, 160)),
 # chico de la cabaña: pelo largo castaño claro, gorro (cinta) verde, jersey mostaza, pantalón de chándal marrón
 "kazu": dict(skin=(232, 190, 150), hair=(170, 120, 70), hair_l=(210, 165, 110), hair_style="long", hat="headband", hat_c=(40, 120, 80),
              top="sweater", top_c=(220, 170, 50), top_d=(180, 135, 30), top_l=(245, 205, 100), inner=(250, 250, 250),
              bottom="track", bottom_c=(110, 80, 60), stripe_b=(110, 80, 60), shoe=(60, 40, 30), sole=(30, 20, 14)),
 # chico del laboratorio: pelo de punta azul, gafas, bata (chef) blanca, vaqueros
 "hayato": dict(skin=(200, 150, 110), hair=(40, 90, 200), hair_l=(90, 140, 240), hair_style="spiky", glasses=(30, 30, 40),
                top="chef", top_c=(245, 245, 250), top_d=(215, 215, 225), top_l=(255, 255, 255), inner=(245, 245, 250),
                bottom="jeans", bottom_c=(40, 60, 110), shoe=(30, 30, 36), sole=(250, 250, 250)),
 # chica del fuerte de mantas: moños rosas, sudadera lila, pantalón corto azul
 "momiji": dict(skin=(236, 196, 160), hair=(240, 130, 170), hair_l=(255, 180, 210), hair_style="buns", lashes=True, iris=(80, 60, 110),
                top="hoodie", top_c=(180, 150, 230), top_d=(150, 120, 200), top_l=(210, 185, 250), inner=(180, 150, 230),
                bottom="shorts", bottom_c=(70, 100, 180), socks=(250, 250, 250), shoe=(250, 250, 250), sole=(240, 130, 170), blush=(255, 140, 160)),
 # --- lote 2026-12-23f ---
 # chico de la cena de Navidad: pelo corto negro, jersey verde, pantalón marrón
 "noel": dict(skin=(226, 182, 146), hair=(24, 20, 24), hair_l=(70, 60, 70), hair_style="short",
              top="sweater", top_c=(40, 130, 80), top_d=(26, 100, 60), top_l=(80, 170, 110), inner=(250, 250, 250),
              bottom="jeans", bottom_c=(110, 80, 60), shoe=(40, 30, 24), sole=(20, 14, 10)),
 # chica del estudio de fotos: media melena negra, chaqueta amarilla, falda negra
 "ayame": dict(skin=(244, 210, 184), hair=(20, 18, 26), hair_l=(70, 66, 90), hair_style="bob", lashes=True, iris=(60, 40, 30),
               top="jacket", top_c=(250, 200, 50), top_d=(215, 165, 30), top_l=(255, 225, 110), inner=(250, 250, 250),
               bottom="skirt", bottom_c=(30, 30, 40), socks=(250, 250, 250), shoe=(30, 30, 36), sole=(20, 20, 24), blush=(255, 150, 150)),
 # chica del puerto: pelo largo plateado, jersey azul marino, vaqueros claros
 "shiori": dict(skin=(250, 222, 200), hair=(200, 204, 215), hair_l=(240, 242, 250), hair_style="long", lashes=True, iris=(70, 100, 160),
                top="sweater", top_c=(40, 50, 100), top_d=(26, 34, 74), top_l=(70, 84, 140), inner=(250, 250, 250),
                bottom="jeans", bottom_c=(110, 150, 200), shoe=(250, 250, 250), sole=(200, 200, 210), blush=(255, 160, 160)),
 # chico del circo: pelo rizado pelirrojo, cinta roja, camiseta a rayas (tee) azul, chándal negro
 "tetsu": dict(skin=(240, 200, 170), hair=(210, 90, 40), hair_l=(250, 140, 80), hair_style="curly", hat="headband", hat_c=(220, 40, 50),
               top="tee", top_c=(60, 120, 220), top_d=(40, 90, 180), top_l=(110, 160, 250), inner=(60, 120, 220),
               bottom="track", bottom_c=(30, 30, 40), stripe_b=(250, 250, 250), shoe=(220, 40, 50), sole=(250, 250, 250)),
 # --- lote 2026-12-25g ---
 # chica de objetos perdidos: media melena castaña rojiza, chaqueta verde oliva, vaqueros
 "akane": dict(skin=(242, 206, 178), hair=(150, 60, 40), hair_l=(200, 100, 70), hair_style="bob", lashes=True, iris=(90, 50, 30),
               top="jacket", top_c=(110, 120, 60), top_d=(84, 92, 44), top_l=(150, 160, 90), inner=(250, 250, 250),
               bottom="jeans", bottom_c=(60, 80, 130), shoe=(250, 250, 250), sole=(200, 200, 210), blush=(255, 150, 140)),
 # chico de la redacción: pelo de punta negro azulado, gafas, camiseta gris, chándal azul marino
 "kaoru": dict(skin=(236, 196, 162), hair=(30, 34, 60), hair_l=(70, 80, 120), hair_style="spiky", glasses=(30, 30, 40),
               top="tee", top_c=(150, 150, 160), top_d=(120, 120, 130), top_l=(190, 190, 200), inner=(150, 150, 160),
               bottom="track", bottom_c=(30, 40, 80), stripe_b=(250, 250, 250), shoe=(250, 250, 250), sole=(60, 60, 70)),
 # chica del refugio de animales: coleta rubia, delantal verde sobre camiseta blanca, pantalón corto marrón
 "hikari": dict(skin=(248, 216, 190), hair=(240, 200, 90), hair_l=(255, 230, 150), hair_style="ponytail", lashes=True, iris=(60, 120, 90),
                top="tee", top_c=(250, 250, 250), top_d=(220, 220, 225), top_l=(255, 255, 255), inner=(250, 250, 250), apron=(80, 170, 110),
                bottom="shorts", bottom_c=(130, 90, 60), socks=(250, 250, 250), shoe=(130, 90, 60), sole=(60, 40, 30), blush=(255, 150, 150)),
 # chico de la feria en Nochevieja: pelo rizado castaño oscuro, chaqueta azul eléctrico, pantalón negro
 "daigo": dict(skin=(210, 160, 120), hair=(60, 40, 30), hair_l=(110, 80, 60), hair_style="curly",
               top="jacket", top_c=(40, 90, 220), top_d=(26, 66, 180), top_l=(90, 140, 250), inner=(250, 250, 250),
               bottom="jeans", bottom_c=(30, 30, 36), shoe=(250, 250, 250), sole=(40, 40, 46)),
 # --- lote 2026-12-27h ---
 # chica del autobús: pelo largo morado oscuro, sudadera mostaza, vaqueros
 "mirai": dict(skin=(246, 212, 186), hair=(80, 50, 110), hair_l=(130, 90, 170), hair_style="long", lashes=True, iris=(90, 60, 120),
               top="hoodie", top_c=(230, 170, 50), top_d=(200, 140, 30), top_l=(250, 200, 100), inner=(230, 170, 50),
               bottom="jeans", bottom_c=(70, 90, 140), shoe=(250, 250, 250), sole=(200, 200, 210), blush=(255, 150, 150)),
 # chico de la cascada: pelo de punta negro con cinta blanca, camiseta de tirantes roja, chándal gris
 "ryuji": dict(skin=(214, 166, 124), hair=(26, 22, 26), hair_l=(70, 60, 70), hair_style="spiky", hat="headband", hat_c=(250, 250, 250),
               top="tank", top_c=(210, 50, 50), top_d=(170, 30, 30), top_l=(240, 100, 100), inner=(210, 50, 50),
               bottom="track", bottom_c=(110, 110, 120), stripe_b=(250, 250, 250), shoe=(30, 30, 36), sole=(250, 250, 250)),
 # chico del puente: pelo corto blanco, chaqueta roja, vaqueros oscuros
 "kenshin": dict(skin=(240, 204, 172), hair=(235, 235, 240), hair_l=(255, 255, 255), hair_style="short",
                 top="jacket", top_c=(200, 40, 50), top_d=(160, 26, 36), top_l=(240, 90, 100), inner=(30, 30, 36),
                 bottom="jeans", bottom_c=(40, 50, 80), shoe=(30, 30, 36), sole=(250, 250, 250)),
 # chica de la mansión: media melena negra, jersey morado oscuro, falda gris
 "yoru": dict(skin=(250, 226, 206), hair=(18, 16, 24), hair_l=(60, 56, 80), hair_style="bob", lashes=True, iris=(110, 40, 60),
              top="sweater", top_c=(80, 40, 110), top_d=(60, 26, 86), top_l=(120, 70, 150), inner=(250, 250, 250),
              bottom="skirt", bottom_c=(90, 90, 100), socks=(30, 30, 36), shoe=(30, 30, 36), sole=(20, 20, 24), blush=(255, 160, 170)),
 # --- lote 2026-12-29i ---
 # chico del cráter: pelo de punta azul marino, camiseta naranja, pantalón de chándal azul oscuro
 "takeru": dict(skin=(236, 190, 150), hair=(34, 40, 84), hair_l=(70, 84, 150), hair_style="spiky",
                top="tee", top_c=(240, 130, 40), top_d=(200, 100, 26), top_l=(255, 170, 90), inner=(240, 130, 40),
                bottom="track", bottom_c=(30, 40, 90), stripe_b=(240, 130, 40), shoe=(40, 40, 50), sole=(250, 250, 250)),
 # chica del jardín: melena larga lila, camiseta verde menta, pantalón corto vaquero
 "sumire": dict(skin=(248, 220, 196), hair=(170, 130, 210), hair_l=(210, 180, 240), hair_style="long", lashes=True, iris=(90, 60, 140),
                top="tee", top_c=(150, 225, 200), top_d=(110, 190, 165), top_l=(190, 245, 225), inner=(150, 225, 200),
                bottom="shorts", bottom_c=(70, 110, 170), socks=(250, 250, 250), shoe=(250, 250, 252), sole=(200, 120, 160), blush=(255, 160, 170)),
 # chica del kotatsu: moños castaños, gafas, jersey rojo, vaqueros claros
 "kokoro": dict(skin=(244, 212, 184), hair=(110, 70, 44), hair_l=(160, 110, 74), hair_style="buns", lashes=True, glasses=(60, 40, 30), iris=(80, 50, 30),
                top="sweater", top_c=(210, 50, 60), top_d=(170, 34, 44), top_l=(240, 100, 110), inner=(250, 250, 250),
                bottom="jeans", bottom_c=(120, 150, 200), socks=(250, 250, 250), shoe=(250, 250, 252), sole=(200, 60, 70), blush=(255, 150, 150)),
 # chico de la tienda 24 h: pelo rizado castaño, camiseta azul con delantal verde
 "yamato": dict(skin=(226, 180, 140), hair=(90, 56, 36), hair_l=(140, 96, 66), hair_style="curly",
                top="tee", top_c=(70, 110, 200), top_d=(50, 84, 160), top_l=(110, 150, 230), inner=(70, 110, 200), apron=(40, 150, 100),
                bottom="jeans", bottom_c=(40, 44, 60), shoe=(30, 30, 36), sole=(250, 250, 250)),
}
