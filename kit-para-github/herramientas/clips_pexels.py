#!/usr/bin/env python3
"""Baja clips cortos de Pexels (gratis, con la clave del alumno) y guarda el credito de cada uno.

Uso:  py clips_pexels.py CARPETA clave1="consulta 1" clave2="consulta 2" ...
Ejemplo: py herramientas/clips_pexels.py videos/mi-video/img c_ciudad="city traffic night" c_dinero="counting money"

- La clave se lee de herramientas/clave-pexels.txt (el alumno la pega ahi, nunca en el chat)
  o de la variable de entorno PEXELS_API_KEY.
- Solo clips horizontales de al menos 1280 px y 5 s.
- Cada clip se corta a 4,5 s, sin audio, 1920x1080, y se guarda como img/<clave>.webm.
- El credito va al credits.json de la carpeta de arriba (el mismo que usa fotos_wikimedia.py).
- Las consultas funcionan mejor en ingles. Claves cortas, en minusculas, que empiecen con c_.
"""
import json, os, shutil, subprocess, sys, tempfile, time, urllib.error, urllib.parse, urllib.request

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

API = "https://api.pexels.com/videos/search"
HERE = os.path.dirname(os.path.abspath(__file__))
KEY_FILE = os.path.join(HERE, "clave-pexels.txt")


def clave():
    k = os.environ.get("PEXELS_API_KEY", "").strip()
    if not k and os.path.exists(KEY_FILE):
        k = open(KEY_FILE, encoding="utf-8-sig").read().strip()
    if not k:
        print("FALTA LA CLAVE: pega tu clave de Pexels en herramientas/clave-pexels.txt y guarda el archivo.")
        sys.exit(2)
    return k


def get(url, key=None, binary=False):
    h = {"User-Agent": "MetodoMastersVideoTool/0.1 (educational use)"}
    if key:
        h["Authorization"] = key
    err = None
    for i in range(4):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers=h), timeout=60) as r:
                d = r.read()
                return d if binary else json.loads(d)
        except urllib.error.HTTPError as e:
            if e.code in (401, 403):
                print("CLAVE INVALIDA: revisa que copiaste bien tu clave de Pexels.")
                sys.exit(3)
            err = e
            time.sleep(3 * (i + 1))
        except Exception as e:
            err = e
            time.sleep(2 * (i + 1))
    raise err


def elegir(q, key):
    p = dict(query=q, orientation="landscape", per_page=15)
    j = get(API + "?" + urllib.parse.urlencode(p), key)
    for v in j.get("videos", []):
        if (v.get("duration") or 0) < 5:
            continue
        files = [f for f in v.get("video_files", []) if (f.get("width") or 0) >= 1280
                 and (f.get("width") or 0) > (f.get("height") or 0) and "mp4" in (f.get("file_type") or "")]
        if not files:
            continue
        f = min(files, key=lambda f: abs((f.get("width") or 0) - 1920))
        return dict(link=f["link"], artist=((v.get("user") or {}).get("name") or "")[:40],
                    page=v.get("url", ""), dur=v["duration"])
    return None


def main():
    if len(sys.argv) < 3:
        print(__doc__)
        sys.exit(1)
    if not shutil.which("ffmpeg"):
        print("FALTA FFMPEG: escribe /instalar para dejarlo listo.")
        sys.exit(4)
    folder, items = sys.argv[1], sys.argv[2:]
    key = clave()
    os.makedirs(folder, exist_ok=True)
    cpath = os.path.join(os.path.dirname(os.path.abspath(folder).rstrip("/\\")) or ".", "credits.json")
    cred = json.load(open(cpath, encoding="utf-8")) if os.path.exists(cpath) else {}
    for it in items:
        k, q = it.split("=", 1)
        try:
            c = elegir(q, key)
            if not c:
                print(f"{k} NINGUNO (ningun clip horizontal y largo para: {q})")
                continue
            with tempfile.TemporaryDirectory() as tmp:
                src = os.path.join(tmp, "src.mp4")
                with open(src, "wb") as fh:
                    fh.write(get(c["link"], binary=True))
                start = "1" if c["dur"] >= 7 else "0"
                out = os.path.join(folder, k + ".webm")
                cmd = ["ffmpeg", "-y", "-loglevel", "error", "-ss", start, "-i", src, "-t", "4.5", "-an",
                       "-vf", "scale=1920:1080:force_original_aspect_ratio=increase,crop=1920:1080,fps=30",
                       "-c:v", "libvpx-vp9", "-b:v", "0", "-crf", "34", "-deadline", "realtime", "-cpu-used", "8", out]
                subprocess.run(cmd, check=True)
            cred[k] = [c["page"], c["artist"], "Pexels"]
            print(f"{k} OK 4.5s | {c['artist']} | Pexels")
            time.sleep(0.5)
        except subprocess.CalledProcessError:
            print(f"{k} ERROR al cortar el clip con ffmpeg")
        except Exception as e:
            print(f"{k} ERROR {e}")
    json.dump(cred, open(cpath, "w", encoding="utf-8"), indent=0, ensure_ascii=False)


if __name__ == "__main__":
    main()
