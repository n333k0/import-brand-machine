#!/usr/bin/env python3
"""Scan the project folders and write hub/data.js for index.html.

Run from anywhere:  python3 hub/build_hub_data.py
Re-run after adding images or videos; nothing else needs editing.

Reads (never writes) brands/inu-by-ikon/{images,videos} and
brands/_other-products/images. Writes only hub/data.js.
Paths in the output are relative to the project root.
"""
import json
import re
from datetime import date
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
BRAND = ROOT / "brands" / "inu-by-ikon"
IMAGES = BRAND / "images"
THUMBS = IMAGES / "_thumbs"
VIDEOS = BRAND / "videos"
OTHER = ROOT / "brands" / "_other-products" / "images"
OUT = ROOT / "hub" / "data.js"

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


def v003_tones() -> dict:
    """Black/white lockup choice already made by hand in directions-v003.html."""
    f = BRAND / "directions-v003.html"
    if not f.exists():
        return {}
    html = f.read_text(encoding="utf-8", errors="ignore")
    found = re.findall(r'<figure class="(dark|light)"><a href="images/([^"]+)"', html)
    return {name: tone for tone, name in found}


def tone_of(img: Path, known: dict) -> str:
    """'light' = white lockup (dark photo corner), 'dark' = black lockup."""
    if img.name in known:
        return known[img.name]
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
    known = v003_tones()
    for f in sorted(IMAGES.iterdir()):
        if f.name.startswith(("_", ".")) or f.suffix.lower() != ".png" or not f.is_file():
            continue
        m = re.match(r"^(\d+)-", f.name)
        if not m:
            continue
        n = int(m.group(1))
        if n in SITUATIONS:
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


def scan_videos() -> dict:
    groups = {"influencer": [], "animated": []}
    if not VIDEOS.is_dir():
        return groups
    for f in sorted(VIDEOS.iterdir()):
        if f.name.startswith(("_", ".")) or f.suffix.lower() != ".mp4":
            continue
        stem = f.stem
        if stem.startswith("anim-"):
            key, kind, label = "animated", "Animated still", label_of(stem[5:])
        elif stem.startswith("voice-"):
            key, kind, label = "influencer", "Voice retest", label_of(stem[6:])
        else:
            key, kind, label = "influencer", "Influencer test", label_of(stem)
        item = {"src": rel(f), "label": label, "kind": kind}
        m = re.match(r"^(\d+)-", stem)
        if m:
            item["n"] = m.group(1)
        for cand in (VIDEOS / f"{stem}-frame.jpg", VIDEOS / f"{stem}.jpg"):
            if cand.exists():
                item["poster"] = rel(cand)
                break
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


def main():
    data = {
        "generated": date.today().isoformat(),
        "images": scan_images(),
        "videos": scan_videos(),
        "other": scan_other(),
        "pages": {
            name: (BRAND / name).exists()
            for name in ("launch-kit-v001.html", "logos-v002.html", "directions-v003.html")
        },
    }
    OUT.write_text(
        "/* Generated by hub/build_hub_data.py. Do not edit by hand; re-run the script. */\n"
        "window.HUB = " + json.dumps(data, indent=1, ensure_ascii=False) + ";\n",
        encoding="utf-8",
    )
    im, vi = data["images"], data["videos"]
    print(f"wrote {rel(OUT)}")
    print("images  shoots %d · product %d · situations %d" % (len(im["shoots"]), len(im["product"]), len(im["situations"])))
    print("videos  influencer %d · animated %d" % (len(vi["influencer"]), len(vi["animated"])))
    print("other   " + (", ".join(f"{g['key']} {len(g['items'])}" for g in data["other"]["groups"]) or "none yet"))
    print("pages   " + ", ".join(f"{k}: {'yes' if v else 'missing'}" for k, v in data["pages"].items()))


if __name__ == "__main__":
    main()
