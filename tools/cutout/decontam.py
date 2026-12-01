"""Removes the colour halo the studio background leaves on the edges of a cut-out dog.

For every cut-out in brands/inu-by-ikon/cutouts/ it rebuilds the background behind the edge from the
original photo (normalised blur of the pixels outside the dog), then
  1. un-mixes semi-transparent edge pixels: F = (C - (1 - a) * B) / a
  2. pulls opaque pixels in a thin ring along the edge away from the background colour (spill removal)
  3. trims the alpha by one more pixel.
Runs on the backup copies, so it can be re-run safely:
  python3 tools/cutout/decontam.py <backup_dir>
"""
import json, os, sys
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'brands', 'inu-by-ikon')
CUT = os.path.join(ROOT, 'cutouts')
SRC_DIRS = ['images', 'fotos-v3', 'zoom']


def source(k):
    for d in SRC_DIRS:
        for ext in ('png', 'jpg', 'webp'):
            p = os.path.join(ROOT, d, f'{k}.{ext}')
            if os.path.exists(p):
                return p
    raise FileNotFoundError(k)


def run(k, backup):
    meta = json.load(open(os.path.join(CUT, 'cutouts.json')))[k]
    cut = np.asarray(Image.open(os.path.join(backup, f'{k}.webp')).convert('RGBA')).astype(np.float32) / 255
    src = Image.open(source(k)).convert('RGB').resize((meta['W'], meta['H']), Image.LANCZOS)
    x0, y0, x1, y1 = meta['bb']
    C = np.asarray(src.crop((x0, y0, x1, y1))).astype(np.float32) / 255
    a = cut[..., 3]
    h, w = a.shape
    C = C[:h, :w]
    # background estimate: pixels clearly outside the dog, spread inwards by normalised blur
    known = (ndimage.binary_dilation(a > 0.02, iterations=6) == 0).astype(np.float32)
    if known.sum() < 50:  # dog fills the crop: fall back to the photo border
        full = np.asarray(src).astype(np.float32) / 255
        edge = np.concatenate([full[:8].reshape(-1, 3), full[-8:].reshape(-1, 3), full[:, :8].reshape(-1, 3), full[:, -8:].reshape(-1, 3)])
        B = np.broadcast_to(np.median(edge, 0), C.shape).copy()
    else:
        s = 24
        num = np.stack([ndimage.gaussian_filter(C[..., c] * known, s) for c in range(3)], -1)
        den = ndimage.gaussian_filter(known, s)[..., None]
        B = num / np.maximum(den, 1e-4)
        # far from any known pixel: use the global median background
        med = np.median(C[known > 0], 0)
        wgt = np.clip(den * 20, 0, 1)
        B = B * wgt + med * (1 - wgt)
    F = cut[..., :3].copy()
    semi = (a > 0.02) & (a < 0.98)
    aa = a[semi][:, None]
    F[semi] = np.clip((C[semi] - (1 - aa) * B[semi]) / aa, 0, 1)
    # spill ring: opaque pixels within 4px of the edge; remove the part of the colour that points to the background
    inside = a >= 0.98
    ring = inside & ~ndimage.binary_erosion(inside, iterations=4)
    core = ndimage.binary_erosion(inside, iterations=4)
    if core.sum() > 100:
        # colour of the nearest core pixel
        _, (iy, ix) = ndimage.distance_transform_edt(~core, return_indices=True)
        near = F[iy, ix]
        dist_bg = np.linalg.norm(F - B, axis=-1)
        dist_core = np.linalg.norm(F - near, axis=-1)
        t = np.clip(dist_core / (dist_core + dist_bg + 1e-4), 0, 1) * 0.85  # how much this pixel looks like background
        F[ring] = F[ring] * (1 - t[ring][:, None]) + near[ring] * t[ring][:, None]
    # trim one more pixel of alpha
    a2 = ndimage.grey_erosion(a, size=(3, 3))
    a2 = ndimage.gaussian_filter(a2, 0.5)
    out = np.dstack([F, a2])
    Image.fromarray((out * 255).round().astype(np.uint8), 'RGBA').save(os.path.join(CUT, f'{k}.webp'), quality=88, method=6)


if __name__ == '__main__':
    backup = sys.argv[1]
    keys = [f[:-5] for f in sorted(os.listdir(backup)) if f.endswith('.webp')]
    for k in keys:
        try:
            run(k, backup); print('ok', k)
        except Exception as e:
            print('skip', k, e)
