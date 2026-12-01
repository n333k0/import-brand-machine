#!/usr/bin/env python3
"""Scan the project folders and write hub/data.js for index.html.

Run from anywhere:  python3 hub/build_hub_data.py
Re-run after adding images or videos; nothing else needs editing.

Reads (never writes) brands/inu-by-ikon/{images,videos} and
brands/_other-products/images. Writes only hub/data.js, hub/site.js and, for the few
clips that open on a letterboxed frame, a poster JPG in hub/posters/.
Paths in the output are relative to the project root.

hub/data.js  window.HUB       images, videos (with real aspect, via ffprobe), other products
hub/site.js  window.HUB_SITE  every page of the site, its menu group, whether the file exists
                              yet, and the 8-stop presentation route. index.html and hub/nav.js
                              both read it, so a page switches from "en construcción" to live
                              the next time this script runs after its file lands.
"""
import json
import re
import shutil
import subprocess
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brands" / "inu-by-ikon"
IMAGES = BRAND / "images"
THUMBS = IMAGES / "_thumbs"
VIDEOS = BRAND / "videos"
OTHER = ROOT / "brands" / "_other-products" / "images"
OUT = ROOT / "hub" / "data.js"
SITE_OUT = ROOT / "hub" / "site.js"
POSTERS = ROOT / "hub" / "posters"

SITUATIONS = {3, 5, 8, 51, 52, 53, 54, 55}
PRODUCT = set(range(41, 49))
IMG_EXT = {".png", ".jpg", ".jpeg", ".webp"}

try:
    from PIL import Image  # optional: only used to pick a black or white lockup
except Exception:  # pragma: no cover
    Image = None


def rel(p: Path) -> str:
    return p.relative_to(ROOT).as_posix()


def label_of(stem: str) -> str:
    return re.sub(r"^\d+-", "", stem).replace("-", " ").replace("_", " ").strip()


def v003_map() -> dict:
    """{filename: (group, tone)} as decided by hand in directions-v003.html.
    group comes from the section the image sits in, tone is the black/white lockup."""
    f = BRAND / "directions-v003.html"
    if not f.exists():
        return {}
    html = f.read_text(encoding="utf-8", errors="ignore")
    out = {}
    for sec in html.split("<section")[1:]:
        head = re.search(r"<h2>\s*([^<]+)", sec)
        title = (head.group(1) if head else "").strip().lower()
        group = ("shoots" if title.startswith("photo") else "product" if title.startswith("product")
                 else "situations" if title.startswith("situation") else None)
        for tone, name in re.findall(r'<figure class="[^"]*?(dark|light)[^"]*"><a href="images/([^"]+)"', sec):
            out[name] = (group, tone)
    return out


def tone_of(img: Path, known: dict) -> str:
    """'light' = white lockup (dark photo corner), 'dark' = black lockup."""
    if img.name in known:
        return known[img.name][1]
    if Image is None:
        return "dark"
    try:
        with Image.open(img) as im:
            im = im.convert("L")
            w, h = im.size
            box = im.crop((int(w * .04), int(h * .03), int(w * .46), int(h * .13)))
            px = list(box.resize((24, 6)).getdata())
            return "light" if sum(px) / len(px) < 140 else "dark"
    except Exception:
        return "dark"


def size_of(img: Path):
    if Image is None:
        return None
    try:
        with Image.open(img) as im:
            return list(im.size)
    except Exception:
        return None


def scan_images() -> dict:
    groups = {"shoots": [], "product": [], "situations": []}
    if not IMAGES.is_dir():
        return groups
    known = v003_map()
    for f in sorted(IMAGES.iterdir()):
        if f.name.startswith(("_", ".")) or f.suffix.lower() != ".png" or not f.is_file():
            continue
        m = re.match(r"^(\d+)-", f.name)
        if not m:
            continue
        n = int(m.group(1))
        if f.name in known and known[f.name][0]:
            key = known[f.name][0]
        elif n in SITUATIONS:
            key = "situations"
        elif n in PRODUCT or "product" in f.stem or "leashes" in f.stem:
            key = "product"   # 04-leashes-lamp is a product still, as in directions-v003
        else:
            key = "shoots"
        thumb = THUMBS / (f.stem + ".jpg")
        probe = thumb if thumb.exists() else f
        item = {
            "src": rel(f),
            "thumb": rel(thumb) if thumb.exists() else rel(f),
            "n": m.group(1),
            "label": label_of(f.stem),
            "tone": tone_of(probe, known),
        }
        size = size_of(probe)
        if size:
            item["w"], item["h"] = size
        groups[key].append(item)
    return groups


def probe_video(f: Path) -> dict:
    """Real frame size, plus the picture area when black bars are baked into the file.
    aspect = width / height of the picture itself, which is the box the page gives the clip."""
    out = {}
    if not shutil.which("ffprobe"):
        return out
    try:
        r = subprocess.run(
            ["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries",
             "stream=width,height:format=duration", "-of", "json", str(f)],
            capture_output=True, text=True, timeout=30)
        j = json.loads(r.stdout or "{}")
        st = (j.get("streams") or [{}])[0]
        w, h = int(st.get("width") or 0), int(st.get("height") or 0)
        if not (w and h):
            return out
        out.update(w=w, h=h, aspect=round(w / h, 4))
        dur = float((j.get("format") or {}).get("duration") or 0)
        if dur:
            out["duration"] = round(dur, 1)
    except Exception:
        return out
    if not shutil.which("ffmpeg"):
        return out
    try:   # letterbox baked into the file? measure the picture area on a second of frames
        r = subprocess.run(
            ["ffmpeg", "-hide_banner", "-ss", "1", "-i", str(f), "-vf", "cropdetect=24:2:0",
             "-frames:v", "30", "-f", "null", "-"],
            capture_output=True, text=True, timeout=60)
        crops = re.findall(r"crop=(\d+):(\d+):(\d+):(\d+)", r.stderr)
        if crops:
            cw, ch, cx, cy = map(int, max(set(crops), key=crops.count))
            # ignore slivers under 1.5%: that is encoder edge noise, not a bar
            if cw and ch and ((w - cw) / w > .015 or (h - ch) / h > .015):
                out["crop"] = {"w": cw, "h": ch, "x": cx, "y": cy}
                out["aspect"] = round(cw / ch, 4)
    except Exception:
        pass
    try:   # some clips carry bars on their opening frames only: find the first clean frame,
           # so the page can rest on it (#t=) instead of on a letterboxed frame 0
        want_h = out.get("crop", {}).get("h", h)
        r = subprocess.run(
            ["ffmpeg", "-hide_banner", "-i", str(f), "-vf", "cropdetect=limit=24:round=2:reset=1:skip=0",
             "-frames:v", "20", "-f", "null", "-"],
            capture_output=True, text=True, timeout=60)
        rows = re.findall(r"\bt:([0-9.]+).*?crop=\d+:(\d+):", r.stderr)
        if rows and int(rows[0][1]) < want_h * .985:
            for t, ch in rows:
                if int(ch) >= want_h * .985:
                    out["start"] = round(float(t) + .02, 2)
                    break
    except Exception:
        pass
    return out


def clean_poster(f: Path, item: dict):
    """A clip whose frame 0 is letterboxed gets a poster taken from its first clean frame
    (written to hub/posters/, the video file is not touched), so the tile never rests on bars."""
    out = POSTERS / (f.stem + ".jpg")
    try:
        if not out.exists() or out.stat().st_mtime < f.stat().st_mtime:
            POSTERS.mkdir(parents=True, exist_ok=True)
            vf = "scale=720:-2"
            c = item.get("crop")
            if c:
                vf = f"crop={c['w']}:{c['h']}:{c['x']}:{c['y']}," + vf
            subprocess.run(
                ["ffmpeg", "-hide_banner", "-loglevel", "error", "-y", "-ss", str(item["start"] + .1),
                 "-i", str(f), "-frames:v", "1", "-vf", vf, "-q:v", "3", str(out)],
                capture_output=True, timeout=60)
        return rel(out) if out.exists() else None
    except Exception:
        return None


def scan_videos() -> dict:
    groups = {"reels": [], "influencer": [], "animated": []}
    if not VIDEOS.is_dir():
        return groups
    for f in sorted(VIDEOS.iterdir()):
        if f.name.startswith(("_", ".")) or f.suffix.lower() != ".mp4":
            continue
        stem = f.stem
        if stem.startswith("reel-"):
            key, kind, label = "reels", "Reel con música", label_of(stem[5:])
        elif stem.startswith("anim-"):
            key, kind, label = "animated", "Animated still", label_of(stem[5:])
        elif stem.startswith("cielo-"):
            key, kind, label = "animated", "Cielo animado", label_of(stem[6:])
        elif stem.startswith("voice-"):
            key, kind, label = "influencer", "Voice retest", label_of(stem[6:])
        else:
            key, kind, label = "influencer", "Influencer test", label_of(stem)
        item = {"src": rel(f), "label": label, "kind": kind}
        m = re.match(r"^(?:reel-|anim-|voice-)?(\d+)-", stem)
        if m:
            item["n"] = m.group(1)
        item.update(probe_video(f))
        for cand in (VIDEOS / f"{stem}-frame.jpg", VIDEOS / f"{stem}.jpg"):
            if cand.exists():
                item["poster"] = rel(cand)
                break
        if "start" in item and "poster" not in item:
            made = clean_poster(f, item)
            if made:
                item["poster"] = made
        groups[key].append(item)
    return groups


def scan_other() -> dict:
    out = {"groups": []}
    if not OTHER.is_dir():
        return out
    buckets = {}
    for f in sorted(OTHER.iterdir()):
        if f.name.startswith(("_", ".")) or f.suffix.lower() not in IMG_EXT or not f.is_file():
            continue
        prefix = re.sub(r"[-_ ]?\d+$", "", f.stem) or f.stem
        thumb = OTHER / "_thumbs" / (f.stem + ".jpg")
        buckets.setdefault(prefix, []).append({
            "src": rel(f),
            "thumb": rel(thumb) if thumb.exists() else rel(f),
            "label": f.stem.replace("-", " "),
        })
    for prefix in sorted(buckets):
        out["groups"].append({
            "key": prefix,
            "label": prefix.replace("-", " "),
            "items": buckets[prefix],
        })
    return out


# ------------------------------------------------------------------ the site map
# One list for the hub menu, the sub-page pill (hub/nav.js) and the link checker.
# (id, path from the project root, menu label, group, stop on the presentation route)
B = "brands/inu-by-ikon/"
GROUPS = [
    ("marca", "Marca"), ("contenido", "Contenido"), ("negocio", "Negocio"),
    ("tienda", "Tienda"), ("otras", "Otras marcas"), ("importacion", "Importación"),
]
PAGES = [
    # Marca
    ("inu", "index.html#inu", "INU by ikon", "marca", 2),
    ("logos-v002", B + "logos-v002.html", "Logos · 114 opciones", "marca", 2),
    ("logos-v001", B + "launch-kit-v001.html#logo", "Logos v001 · seis opciones", "marca", 2),
    ("manual", B + "launch-kit-v001.html#manual", "Manual de marca", "marca", 2),
    ("narrativas", B + "narrativas-v001.html", "Narrativas", "marca", 3),
    ("narrativas-v002", B + "narrativas-v002.html", "Más narrativas", "marca", 3),
    # Contenido
    ("imagenes", "index.html#images", "Imágenes", "contenido", 4),
    ("galeria", B + "directions-v003.html", "Galería completa", "contenido", 4),
    ("videos", "index.html#videos", "Videos", "contenido", 4),
    ("feeds", B + "feeds-v001.html", "Feeds de Instagram (12 perfiles)", "contenido", 5),
    ("campanas", B + "campanas-v001.html", "Campañas", "contenido", 5),
    ("tiendas-v2", B + "store-v2/index.html", "Más tiendas (con video)", "tienda", 6),
    ("heroes-v2", B + "heroes-v002.html", "Heroes v2", "tienda", 6),
    ("heroes-v3", B + "heroes-v003.html", "Heroes v3: cielo animado, blanco y negro, desde la correa", "tienda", 6),
    ("tiendas-v3", B + "store-v3/index.html", "Tiendas v3: siete formatos nuevos con video", "tienda", 6),
    ("fotos-v3", B + "fotos-v3.html", "Fotos v3: cielo, gente que hace, color, producto (84)", "contenido", 4),
    ("stories-v1", B + "stories-v001.html", "Stories y reels de a tres", "contenido", 5),
    ("campanas-v3", B + "campanas-v003.html", "Campañas v3: Mirá para arriba, Blanco y negro, Desde la correa, Gente que hace", "contenido", 5),
    ("feeds-v2", B + "feeds-v002.html", "Feeds grandes de Instagram v2", "contenido", 5),
    ("brand-kit", B + "brand-kit-v001.html", "Brand kit: logos, chapitas, papelería, packaging", "marca", 2),
    ("walking-economy", "index.html#walking", "Walking economy: la idea madre de todas las marcas", "marca", 1),
    ("grafica-v4", B + "grafica-v004.html", "Gráfica v4: tipografía atrás del perro, zoom con badge, forma corrida", "marca", 2),
    ("brand-kit-v2", B + "brand-kit-v002.html", "Brand kit v2: calle, refugio, stickers, remeras, gorras, tote", "marca", 2),
    ("stories-v2", B + "stories-v002.html", "Stories v2: doce tríos sobre color", "contenido", 5),
    ("feeds-v3", B + "feeds-v003.html", "Feeds v3: seis grillas con la gráfica nueva", "contenido", 5),
    ("stories-v3", B + "stories-v003.html", "Stories v3: animadas, tipografía futura y zooms", "contenido", 5),
    ("brand-kit-v3", B + "brand-kit-v003.html", "Brand kit v3: case con mockups fotográficos", "marca", 2),
    ("campanas-surreales", B + "campanas-surreales-v001.html", "Campañas surreales: seis líneas", "contenido", 5),
    ("heroes-v4", B + "heroes-v004.html", "Heroes v4: web con video en loop", "tienda", 3),
    ("narrativas-campana", B + "narrativas-campana-v001.html", "Narrativas en modo campaña: manifiestos y guiones", "marca", 3),
    ("diseno-grafico-v2", B + "diseno-grafico-v002.html", "Diseño gráfico v2: perros que hablan, cintas, reseñas", "contenido", 5),
    ("heroes", B + "heroes-v001.html", "Heroes y headers web", "tienda", 6),
    ("campanas-graficas", B + "campanas-graficas-v001.html", "Campañas gráficas: stories, perros que hablan, afiches", "contenido", 5),
    ("referencias-campanas", B + "referencias-campanas-v001.html", "Referencias de campañas", "contenido", 5),
    ("exploracion", B + "exploracion-v004.html", "Exploración del tablero (afiches, mockups, producto)", "contenido", 5),
    ("campania", B + "store/campania.html", "Campaña Manos libres", "contenido", 5),
    ("campania-futura", B + "store/campania-futura.html", "Campaña · versión Futura", "contenido", 5),
    ("instagram", B + "instagram-v002.html", "Instagram", "contenido", 5),
    ("instagram-a", B + "instagram-v002-a.html", "Instagram · versión A", "contenido", 5),
    ("instagram-b", B + "instagram-v002-b-futura.html", "Instagram · versión B Futura", "contenido", 5),
    # Negocio
    ("plan-ceo", "company/plan-ceo-v001.html", "Plan del dueño", "negocio", 7),
    ("gtm", B + "gtm-v001.html", "Roadmap y go-to-market", "negocio", 7),
    ("competencia", B + "competencia-v001.html", "Competencia", "negocio", 7),
    ("herramientas", "tools/index.html", "Herramientas", "negocio", 7),
    ("validacion-precio", "tools/validacion-precio.html", "Validación de precio", "negocio", 7),
    ("calculadora", "tools/calculadora.html", "Calculadora de margen", "negocio", 7),
    ("puntaje-producto", "tools/puntaje-producto.html", "Puntaje de producto", "negocio", 7),
    ("stock-reposicion", "tools/stock-reposicion.html", "Stock y reposición", "negocio", 7),
    ("plan-contenido", "tools/plan-contenido.html", "Plan de contenido", "negocio", 7),
    ("simulador-campana", "tools/simulador-campana.html", "Simulador de campaña", "negocio", 7),
    ("costo-creativo", "tools/costo-creativo.html", "Costo por creatividad", "negocio", 7),
    ("preguntas-socio", "company/preguntas-socio-v001.html", "Preguntas del socio", "negocio", 7),
    ("checklist", B + "launch-kit-v001.html#checklist", "Checklist de lanzamiento", "negocio", 7),
    # Tienda
    ("store", B + "store/index.html", "Tienda · inicio", "tienda", 6),
    ("store-producto", B + "store/producto.html", "Tienda · producto", "tienda", 6),
    ("store-kit", B + "store/kit.html", "Tienda · armá tu kit", "tienda", 6),
    ("landing-pages", B + "landing-pages-v001.html", "Landing pages de campaña", "tienda", 6),
    ("captures", B + "captures.html", "Capturas", "tienda", 6),
    ("web-v001", B + "launch-kit-v001.html#web", "Conceptos web v001", "tienda", 6),
    # Otras marcas
    ("primer-vistazo", "company/primer-vistazo-v001.html", "Primer vistazo a las próximas marcas", "otras", 8),
    ("asado", "brands/asado-kit/caso-asado-v001.html", "Asado · marca #2", "otras", 8),
    ("proximas-marcas", "company/proximas-marcas-v001.html", "Próximas marcas", "otras", 8),
    ("research", "index.html#products", "Research de productos", "otras", 8),
    # Importación
    ("importacion", "index.html#import", "Reglas de importación", "importacion", 8),
]
# The route to walk someone through the project: 8 stops, one line each.
JOURNEY = [
    ("La máquina", "index.html#cover", "El loop de siete pasos: encontrar, validar, importar, marcar, vender."),
    ("La marca", "index.html#inu", "INU by ikon en una pantalla, y 114 logos para aprobar o descartar."),
    ("La historia", B + "narrativas-v001.html", "De qué habla INU: las narrativas y sus creatividades."),
    ("El contenido", "index.html#contenido", "Fotos, cielos animados, reels con música, stories y campañas."),
    ("Instagram y campaña", B + "instagram-v002.html", "El perfil del día uno y la campaña Manos libres."),
    ("La tienda", B + "store/index.html", "Prototipo navegable: inicio, producto y armá tu kit."),
    ("El negocio", B + "gtm-v001.html", "Roadmap, salida al mercado, precio y margen."),
    ("Lo que sigue", "brands/asado-kit/caso-asado-v001.html", "Marca #2 desde cero, próximas marcas y cómo se importa."),
]


def exists(path: str) -> bool:
    return (ROOT / path.split("#")[0]).is_file()


def site_map() -> dict:
    return {
        "generated": date.today().isoformat(),
        "groups": [{"id": g, "label": label} for g, label in GROUPS],
        "pages": [
            {"id": i, "href": href, "label": label, "group": group, "stop": stop, "exists": exists(href)}
            for i, href, label, group, stop in PAGES
        ],
        "journey": [
            {"n": n + 1, "title": t, "href": href, "line": line, "exists": exists(href)}
            for n, (t, href, line) in enumerate(JOURNEY)
        ],
    }


def main():
    data = {
        "generated": date.today().isoformat(),
        "images": scan_images(),
        "videos": scan_videos(),
        "other": scan_other(),
    }
    OUT.write_text(
        "/* Generated by hub/build_hub_data.py. Do not edit by hand; re-run the script. */\n"
        "window.HUB = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    site = site_map()
    SITE_OUT.write_text(
        "/* Generated by hub/build_hub_data.py. Do not edit by hand; edit PAGES / JOURNEY there and re-run. */\n"
        "window.HUB_SITE = " + json.dumps(site, indent=1, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    im, vi = data["images"], data["videos"]
    print(f"wrote {rel(OUT)} and {rel(SITE_OUT)}")
    print("images  shoots %d · product %d · situations %d" % (len(im["shoots"]), len(im["product"]), len(im["situations"])))
    print("videos  reels %d · influencer %d · animated %d" % (len(vi["reels"]), len(vi["influencer"]), len(vi["animated"])))
    barred = [v["src"].split("/")[-1] for g in vi.values() for v in g if "crop" in v]
    print("        baked-in bars found in %d clips (cropped by the page, files untouched)" % len(barred))
    print("other   " + (", ".join(f"{g['key']} {len(g['items'])}" for g in data["other"]["groups"]) or "none yet"))
    live = [p["id"] for p in site["pages"] if p["exists"]]
    wait = [p["href"] for p in site["pages"] if not p["exists"]]
    print("pages   %d live · %d en construcción" % (len(live), len(wait)))
    for w in wait:
        print("        waiting for " + w)


if __name__ == "__main__":
    main()
