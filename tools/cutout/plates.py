"""Builds tiny 'wall plates' so a studio clip can sit on a flat background with no visible edge.

The studio wall in each clip is not one flat colour (lighter in the middle, darker at the edges), so a
single background colour always leaves a seam. A plate copies the wall colour exactly where the clip ends:
  <clip>-h.png  hero plate (64 x 135): each row carries the colour of the clip's left edge on the left and
                its right edge on the right, blended across the middle; stretched to the 16:9 hero.
  <clip>-s.png  story plate (108 x 2): each column carries the colour of the clip's top edge; stretched
                upwards above the clip in a 9:16 story.
No blur of the dog and no duplicated image: only edge colours, smoothed.
Run: python3 tools/cutout/plates.py
"""
import json, os, subprocess, tempfile
import numpy as np
from PIL import Image
from scipy import ndimage

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'brands', 'inu-by-ikon')
OUT = os.path.join(ROOT, 'plates')


def frames(name, v):
    out = []
    with tempfile.TemporaryDirectory() as d:
        for t in (0.9, 2.0, 3.1, 4.2):
            p = os.path.join(d, f'{t}.png')
            subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', str(t), '-i', os.path.join(ROOT, 'videos', f'anim-{name}.mp4'),
                            '-frames:v', '1', p], check=True)
            im = np.asarray(Image.open(p).convert('RGB')).astype(np.float32)
            out.append(im[v['top'] + 8: im.shape[0] - v['bot'] - 8, v['left'] + 1:])
    return out


def plates(fr, key, hero_frac):
    # hero: per-row edge colours (median over frames of the outer 10 px)
    L = np.median(np.stack([f[:, 2:12].mean(1) for f in fr]), 0)
    R = np.median(np.stack([f[:, -12:-2].mean(1) for f in fr]), 0)
    L = ndimage.gaussian_filter1d(L, 12, axis=0); R = ndimage.gaussian_filter1d(R, 12, axis=0)
    H = 135
    L = np.stack([np.interp(np.linspace(0, len(L) - 1, H), np.arange(len(L)), L[:, c]) for c in range(3)], 1)
    R = np.stack([np.interp(np.linspace(0, len(R) - 1, H), np.arange(len(R)), R[:, c]) for c in range(3)], 1)
    W = 64
    # left half = left-edge colours, right half = right-edge colours; the switch sits under the clip,
    # so the plate works for a centred clip and for one moved up to ~15% to either side
    xs = np.linspace(0, 1, W)
    t = np.clip((xs - .46) / .08, 0, 1)[None, :, None]
    hero = L[:, None, :] * (1 - t) + R[:, None, :] * t
    Image.fromarray(hero.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, f'{key}-h.png'))
    # story: per-column colours of the top edge
    T = np.median(np.stack([f[2:10].mean(0) for f in fr]), 0)
    T = ndimage.gaussian_filter1d(T, 10, axis=0)
    T = np.stack([np.interp(np.linspace(0, len(T) - 1, 108), np.arange(len(T)), T[:, c]) for c in range(3)], 1)
    story = np.repeat(T[None], 2, 0)
    Image.fromarray(story.clip(0, 255).astype(np.uint8)).save(os.path.join(OUT, f'{key}-s.png'))


if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    vb = json.load(open(os.path.join(ROOT, 'videos', 'bg.json')))
    for name, v in vb.items():
        fr = frames(name, v)
        h, w = fr[0].shape[:2]
        plates(fr, name, (56.25 * w / h) / 100)  # clip at full hero height
        print('ok', name)
    # photos used in stories
    for k in ['17-poodle-sky', '63-sheepdog-stack-pink', '72-boxer-closeup-plum', '33-pug-pink', '14-frenchie-red', '31-dalmatian-jump-cobalt']:
        im = np.asarray(Image.open(os.path.join(ROOT, 'images', '_thumbs', f'{k}.jpg')).convert('RGB')).astype(np.float32)
        plates([im], k, (56.25 * im.shape[1] / im.shape[0]) / 100)
        print('ok', k)
