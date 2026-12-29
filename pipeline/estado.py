"""Cola de publicaciones (estado.json en la raíz del repo).

Uso:
  python3 pipeline/estado.py alta <id> <post.json> [estilo=resumen]   # añade videos/<id>.mp4 con el título/texto/primer comentario de post.json
  python3 pipeline/estado.py registrar <lote> <textos.json> animado   # reserva: alta de un lote animado (videos/<lote>_*.mp4)
  python3 pipeline/estado.py elegir <n> [anuncio|gancho]           # los n siguientes vídeos sin publicar (JSON); con tipo, solo anuncios puros o solo vídeos de gancho
  python3 pipeline/estado.py marcar <id> <YYYY-MM-DDTHH:MM>        # registra que <id> se ha programado para esa fecha
  python3 pipeline/estado.py desmarcar <id> <YYYY-MM-DDTHH:MM>
  python3 pipeline/estado.py quedan [anuncio|gancho]               # nº de vídeos aún sin publicar (de ese tipo)
  python3 pipeline/estado.py resumen
Reglas: nunca se repite un vídeo; se publica en orden de alta.
"""
import json, os, sys, glob

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
EST = os.path.join(ROOT, "estado.json")
COMENTARIO_APP = "📲 Manga Tracker: lleva tu anime, manga, manhwa y novelas en una sola app. Gratis en Play Store, link en mi perfil 👆"
RAW = "https://raw.githubusercontent.com/Mangatrackerr/manga-tracker-videos/main/videos/"


def load():
    if os.path.exists(EST):
        return json.load(open(EST, encoding="utf-8"))
    return {"blogId": "7829643", "zona": "Europe/Madrid",
            "horarios": ["14:30", "18:00", "21:00"], "videos": []}


def save(e):
    json.dump(e, open(EST, "w", encoding="utf-8"), ensure_ascii=False, indent=1)


def registrar(lote, textos_path, estilo="clasico"):
    e = load(); textos = json.load(open(textos_path, encoding="utf-8"))
    ids = {v["id"] for v in e["videos"]}
    # orden: primero todas las versiones "chico" de cada tema, luego las "chica"
    nuevos = []
    temas = list(textos.items())
    # clásico: primero todos los "chico" y luego los "chica".
    # gancho: primera pasada alternando voz por tema (chica, chico, chica…), segunda pasada con la otra voz.
    if estilo in ("animado", "anuncio", "3d", "real"):   # una sola voz por tema: se respeta el orden del json
        orden = [(v, tema, t) for tema, t in temas for v in ("chico", "chica") if os.path.exists(os.path.join(ROOT, "videos", f"{lote}_{tema}_{v}.mp4"))]
    elif estilo in ("gancho", "satira"):
        orden = [(v, tema, t) for pas in (0, 1) for i, (tema, t) in enumerate(temas) for v in [("chica", "chico")[(i + pas) % 2]]]
    else:
        orden = [(v, tema, t) for v in ("chico", "chica") for tema, t in temas]
    for voz, tema, t in orden:
        if True:
            vid = f"{lote}_{tema}_{voz}"
            if vid in ids or not os.path.exists(os.path.join(ROOT, "videos", vid + ".mp4")):
                continue
            nuevos.append({"id": vid, "lote": lote, "tema": f"{lote}_{tema}", "voz": voz,
                           "url": RAW + vid + ".mp4", "titulo": t["titulo"], "texto": t["texto"], "estilo": estilo,
                           "tipo": t.get("tipo", "app"), "formato": t.get("formato", "2d"),
                           "primer_comentario": t.get("primer_comentario", COMENTARIO_APP), "programado": []})
    e["videos"] += nuevos; save(e); print(f"registrados {len(nuevos)}")


def alta(vid, post_path, estilo="resumen"):
    e = load(); p = json.load(open(post_path, encoding="utf-8"))
    if any(v["id"] == vid for v in e["videos"]): sys.exit(f"ya existe {vid}")
    if not os.path.exists(os.path.join(ROOT, "videos", vid + ".mp4")): sys.exit(f"falta videos/{vid}.mp4")
    e["videos"].append({"id": vid, "lote": estilo, "tema": vid, "voz": "chico", "url": RAW + vid + ".mp4", "titulo": p["titulo"],
                        "texto": p["texto"], "primer_comentario": p.get("primer_comentario", ""), "estilo": estilo, "tipo": "app", "programado": []})
    save(e); print("ok")


def es_anuncio(v): return v.get("tipo") == "anuncio"


def elegir(n, tipo=None):
    """Desde el 14/11/2026: SIN resubidas. Solo temas que nunca se han publicado (con ninguna voz).
    De cada tema se usa UNA sola versión (la primera registrada). Si faltan, avisa para crear un lote nuevo."""
    e = load(); vs = e["videos"]
    usados = {v["tema"] for v in vs if v["programado"]}
    prio = {"resumen": 0, "animado": 1, "satira": 2, "gancho": 3, "clasico": 4}
    libres = [v for v in vs if v["tema"] not in usados and not v.get("descartado")]
    if tipo == "anuncio": libres = [v for v in libres if es_anuncio(v)]
    elif tipo == "gancho": libres = [v for v in libres if not es_anuncio(v)]
    libres.sort(key=lambda v: prio.get(v.get("estilo", "clasico"), 9))  # estable: respeta orden de alta
    out, temas = [], set()
    for v in libres:
        if len(out) >= n: break
        if v["tema"] in temas: continue
        out.append(v); temas.add(v["tema"])
    if len(out) < n:
        print(f"AVISO: solo hay {len(out)} temas nuevos sin publicar; hace falta crear un lote nuevo", file=sys.stderr)
    print(json.dumps(out, ensure_ascii=False, indent=1))


def quedan(tipo=None):
    e = load(); vs = e["videos"]
    usados = {v["tema"] for v in vs if v["programado"]}
    libres = [v for v in vs if v["tema"] not in usados and not v.get("descartado")]
    if tipo == "anuncio": libres = [v for v in libres if es_anuncio(v)]
    elif tipo == "gancho": libres = [v for v in libres if not es_anuncio(v)]
    print(len({v["tema"] for v in libres}))


def desmarcar(vid, fecha):
    e = load()
    for v in e["videos"]:
        if v["id"] == vid and fecha in v["programado"]:
            v["programado"].remove(fecha); save(e); print("ok"); return
    sys.exit(f"no existe {vid} en {fecha}")


def marcar(vid, fecha):
    e = load()
    for v in e["videos"]:
        if v["id"] == vid:
            v["programado"].append(fecha); save(e); print("ok"); return
    sys.exit(f"no existe {vid}")


def resumen():
    e = load(); vs = e["videos"]
    print(f"{len(vs)} vídeos | sin programar: {sum(1 for v in vs if not v['programado'])}")
    fechas = sorted(f for v in vs for f in v["programado"])
    print("última programación:", fechas[-1] if fechas else "ninguna")


if __name__ == "__main__":
    c = sys.argv[1]
    {"alta": lambda: alta(sys.argv[2], sys.argv[3], *sys.argv[4:5]),
     "registrar": lambda: registrar(sys.argv[2], sys.argv[3], *sys.argv[4:5]),
     "desmarcar": lambda: desmarcar(sys.argv[2], sys.argv[3]),
     "elegir": lambda: elegir(int(sys.argv[2]), *sys.argv[3:4]),
     "marcar": lambda: marcar(sys.argv[2], sys.argv[3]),
     "quedan": lambda: quedan(*sys.argv[2:3]),
     "resumen": resumen}[c]()
