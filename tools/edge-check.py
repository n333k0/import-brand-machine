"""Brand Machine · edge check (owner, 2026-12-07: "no me gustan esos píxeles al costado").
Screenshots and crops used on our pages must not carry a 1-3 px line of another colour on an edge (a border, the
next block bleeding in). Usage: python3 tools/edge-check.py <page.html> [more pages]  -> lists images with a stray edge."""
import os, re, sys
from PIL import Image

def edge_line(im):
    im = im.convert('RGB'); w, h = im.size
    if w < 40 or h < 40: return []
    px = im.load(); bad = []
    def mean(pts):
        n = len(pts); return [sum(px[p][k] for p in pts) / n for k in range(3)]
    sides = {'top': (lambda i, d: (i, d), w), 'bottom': (lambda i, d: (i, h - 1 - d), w),
             'left': (lambda i, d: (d, i), h), 'right': (lambda i, d: (w - 1 - d, i), h)}
    for side, (at, n) in sides.items():
        idx = range(n // 10, n - n // 10, max(1, n // 60))
        edge = mean([at(i, 0) for i in idx]); inner = mean([at(i, 5) for i in idx])
        if max(abs(a - b) for a, b in zip(edge, inner)) > 38:
            # a real line, not a photo running to the edge: the next rows must agree with each other
            r6, r8 = mean([at(i, 6) for i in idx]), mean([at(i, 8) for i in idx])
            if max(abs(a - b) for a, b in zip(r6, r8)) < 12: bad.append(side)
    return bad

for page in sys.argv[1:]:
    base = os.path.dirname(os.path.abspath(page)); html = open(page).read(); found = 0
    for src in sorted(set(re.findall(r'(?:src|href)="([^"]+\.(?:jpg|jpeg|png|webp))', html))):
        f = os.path.normpath(os.path.join(base, src.split('?')[0]))
        if not os.path.exists(f): continue
        try: b = edge_line(Image.open(f))
        except Exception: continue
        if b: found += 1; print(f'{os.path.relpath(f)}: line on {", ".join(b)}')
    print(f'edge-check {page}: {found} images with a stray edge')
