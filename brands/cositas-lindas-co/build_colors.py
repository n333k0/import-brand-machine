"""Cositas Lindas Co. · the F17 fan shown in each colour of the launch, from the cut-outs of the supplier's white fan.
The supplier lists it in white only: these are digital previews (the white plastic tinted, the orange key untouched)
until the colours are confirmed and photographed. Run: python3 brands/cositas-lindas-co/build_colors.py"""
import os
import numpy as np
from PIL import Image
HERE = os.path.dirname(os.path.abspath(__file__))
CUT = os.path.join(HERE, 'media', 'cut')
OUT = os.path.join(HERE, 'media', 'fan')
SRC = {'34': '002-H7219313.png', 'frente': 'front-9.6.pn.png'}
# colour name: plastic colour (the name is what the shop shows)
COLORS = {'nube': None, 'manteca': '#F7DF8C', 'chicle': '#F6A9C8', 'pileta': '#9FD3F0', 'menta': '#A8E2BE', 'lavanda': '#C9B5F0', 'mandarina': '#F7B07A',
          'beige': '#D6C2AE', 'verde': '#A4A88A'}  # the two colours sold (2026-12-02); tints only for graphics, never shop photos


def tint(im, hexc):
    a = np.asarray(im.convert('RGBA')).astype(np.float32)
    rgb, al = a[..., :3], a[..., 3:]
    mx, mn = rgb.max(-1), rgb.min(-1)
    sat = (mx - mn) / np.maximum(mx, 1)
    lum = (rgb @ np.array([.299, .587, .114]))[..., None]
    c = np.array([int(hexc[i:i + 2], 16) for i in (1, 3, 5)], np.float32)
    ref = np.percentile(lum[al[..., 0] > 200], 92)
    shade = np.clip(lum / ref, 0, 1.12) ** 1.15
    out = np.clip(c * shade + np.maximum(shade - 1, 0) * 255, 0, 255)
    keep = np.clip((sat - .28) / .2, 0, 1)[..., None]  # the orange key and its glints stay as they are
    rgb2 = out * (1 - keep) + rgb * keep
    return Image.fromarray(np.concatenate([rgb2, al], -1).astype(np.uint8), 'RGBA')


os.makedirs(OUT, exist_ok=True)
for view, f in SRC.items():
    im = Image.open(os.path.join(CUT, f)).convert('RGBA')
    im = im.crop(im.getbbox())
    for name, hx in COLORS.items():
        o = im if hx is None else tint(im, hx)
        o.save(os.path.join(OUT, f'fan-{view}-{name}.webp'), quality=88)
    print('ok', view)
