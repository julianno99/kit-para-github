#!/usr/bin/env python3
"""Descarga fotos libres de Wikimedia Commons (sin clave) y guarda el credito de cada una.

Uso:  py herramientas/fotos_wikimedia.py CARPETA clave1="consulta 1" clave2="consulta 2" ...
Ejemplo: py herramientas/fotos_wikimedia.py proyecto/img zr1x="Corvette ZR1X" revuelto="Lamborghini Revuelto"

Reglas (las mismas del motor de Masters Editor):
- Solo licencias CC BY, CC BY-SA, CC0 y dominio publico.
- Solo fotos horizontales de al menos 1600 px de ancho.
- Se descartan logos, emblemas, interiores y motores (salvo que la consulta los pida).
- Se guarda img/<clave>.jpg (max 1600 px) y se agrega al credits.json de la carpeta.
"""
import io, json, os, re, sys, time, urllib.error, urllib.parse, urllib.request
from PIL import Image

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

API = "https://commons.wikimedia.org/w/api.php"
UA = {"User-Agent": "MetodoMastersVideoTool/0.1 (educational use)"}
OK_LIC = re.compile(r"^(CC BY|CC0|Public domain|PD)", re.I)
BAD = re.compile(r"interior|dashboard|engine|logo|badge|emblem", re.I)


def get(url, binary=False):
    for i in range(5):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30) as r:
                d = r.read()
                return d if binary else json.loads(d)
        except urllib.error.HTTPError as e:
            err = e
            wait = int(e.headers.get("Retry-After", 0) or 0) if e.code == 429 else 0
            time.sleep(max(wait, 3 * (i + 1)))
        except Exception as e:
            err = e
            time.sleep(1.5 * (i + 1))
    raise err


def search(q, n=10):
    p = dict(action="query", format="json", generator="search", gsrnamespace=6, gsrlimit=n, gsrsearch=q,
             prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1920)
    j = get(API + "?" + urllib.parse.urlencode(p))
    out = []
    for pg in (j.get("query") or {}).get("pages", {}).values():
        i = pg["imageinfo"][0]
        m = i.get("extmetadata", {})
        lic = (m.get("LicenseShortName") or {}).get("value", "")
        art = re.sub(r"<[^>]+>", "", (m.get("Artist") or {}).get("value", "")).strip()[:40]
        out.append(dict(title=pg["title"][5:], w=i["width"], h=i["height"], lic=lic, artist=art, url=i["thumburl"]))
    return out


def pick(q):
    want_inside = bool(BAD.search(q))
    for c in search(q):
        if not OK_LIC.match(c["lic"] or ""):
            continue
        if c["w"] < 1600 or c["w"] <= c["h"] * 1.15:
            continue
        if BAD.search(c["title"]) and not want_inside:
            continue
        return c
    return None


def main():
    folder, items = sys.argv[1], sys.argv[2:]
    os.makedirs(folder, exist_ok=True)
    cpath = os.path.join(os.path.dirname(os.path.abspath(folder).rstrip("/\\")) or ".", "credits.json")
    cred = json.load(open(cpath, encoding="utf-8")) if os.path.exists(cpath) else {}
    for it in items:
        k, q = it.split("=", 1)
        try:
            c = pick(q)
            if not c:
                print(f"{k} NINGUNA (ninguna foto libre y buena para: {q})")
                continue
            im = Image.open(io.BytesIO(get(c["url"], True))).convert("RGB")
            if im.width > 1600:
                im = im.resize((1600, round(im.height * 1600 / im.width)))
            im.save(os.path.join(folder, k + ".jpg"), quality=82)
            cred[k] = [c["title"], c["artist"], c["lic"]]
            time.sleep(1.0)  # cortesia: no saturar a Wikimedia
            print(f"{k} OK {im.width}x{im.height} | {c['title'][:50]} | {c['lic']}")
        except Exception as e:
            print(f"{k} ERROR {e}")
    json.dump(cred, open(cpath, "w", encoding="utf-8"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
