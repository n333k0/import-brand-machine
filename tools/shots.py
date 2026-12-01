"""Crops the visual pieces of every presentation page into small JPGs (hub/shots/), for the home's
"todo lo que exploramos" gallery and the theme pages.
Input: a JSON made by tools/_work/shot-runner.html ({page: {h, boxes: [[x, y, w, h], ...]}}), measured at 1440 px wide.
Each page is screenshotted once by headless Chrome at 1440 × page height (so lazy images load), then the boxes are
cropped. Pages with no visual box get their first screen instead.
Run: python3 tools/shots.py <shots.json> [base_url]
"""
import json, os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'hub' / 'shots'
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'


def slug(p):
    return re.sub(r'[^a-z0-9]+', '-', p.lower().replace('.html', '')).strip('-')


def shoot(url, h, dst):
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars', '--mute-audio',
                    f'--window-size=1440,{h}', '--virtual-time-budget=9000', f'--screenshot={dst}', url],
                   stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)


def main():
    data = json.load(open(sys.argv[1]))
    base = sys.argv[2] if len(sys.argv) > 2 else 'http://localhost:4180/'
    OUT.mkdir(parents=True, exist_ok=True)
    index = {}
    tmp = tempfile.mkdtemp()

    def one(item):
        page, v = item
        if 'err' in v:
            return page, []
        boxes = [b for b in (v.get('boxes') or []) if b[3] < 2000][:8]  # skip giant blocks (long captures)
        h = max(900, min(16000, max([b[1] + b[3] for b in boxes] + [900]) + 40))
        png = os.path.join(tmp, slug(page) + '.png')
        try:
            shoot(base + page, h, png)
            im = Image.open(png).convert('RGB')
        except Exception as e:
            print('skip', page, e)
            return page, []
        files = []
        for i, (x, y, w, hh) in enumerate(boxes or [[0, 0, 1440, 900]]):
            c = im.crop((x, y, min(x + w, im.width), min(y + hh, im.height)))
            if c.width < 50 or c.height < 50:
                continue
            c.thumbnail((900, 900))
            name = f'{slug(page)}-{i}.jpg'
            c.save(OUT / name, quality=82, optimize=True)
            files.append({'src': f'hub/shots/{name}', 'w': c.width, 'h': c.height, 'fallback': not boxes})
        print(page, len(files), flush=True)
        return page, files

    with ThreadPoolExecutor(max_workers=6) as ex:
        for page, files in ex.map(one, data.items()):
            index[page] = files
    (OUT / 'index.json').write_text(json.dumps(index, indent=1), encoding='utf-8')


if __name__ == '__main__':
    main()
