"""Cositas Lindas Co. · case mockups. Composites our artwork onto the blank photos generated with ChatGPT
(media/caso/gen). Artwork comes from the artboard page (python3 caso.py art), shot with Playwright, so the logo and
type are the real ones (an image model never draws them).
Run: python3 caso.py art && python3 caso_mock.py
"""
import os, subprocess, json
import numpy as np
from PIL import Image, ImageFilter, ImageChops
from scipy import ndimage as ndi

HERE = os.path.dirname(os.path.abspath(__file__))
G = os.path.join(HERE, 'media/caso/gen/')
A = os.path.join(HERE, 'media/caso/art/')
OUT = os.path.join(HERE, 'media/caso/')
PW = '/Users/mymac/.npm/_npx/e41f203b7505f1fb/node_modules/playwright'
IDS = ['wall', 'st0', 'st1', 'st2', 'st3', 'bb', 'flag', 'lg-cream', 'lg-ink', 'mono-ink', 'tape', 'hm', 'hl', 'metro', 'wallh', 'h0', 'h1', 'h2', 'ht', 'sign']


def shoot():
    js = ("const {chromium}=require('%s');(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:2700,height:1400}});"
          "await p.goto('http://localhost:4191/brands/cositas-lindas-co/media/caso/art/art.html',{waitUntil:'networkidle'});await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(1200);"
          "for(const id of %s){await p.locator('#'+id).screenshot({path:'%s'+id+'.png'})}await b.close()})()" % (PW, json.dumps(IDS), A))
    subprocess.run(['node', '-e', js], check=True)


def up(im, k=2):
    return im.resize((im.width * k, im.height * k), Image.LANCZOS)


def shade_of(base, box):
    """how the light falls on a blank white surface: its grey level, normalised to its brightest part"""
    g = np.asarray(base.crop(box).convert('L')).astype(np.float32)
    g = ndi.gaussian_filter(g, 1.2)
    return np.clip(g / np.percentile(g, 97), 0, 1.04)[..., None]


def onto(base, art, box, mode='mul'):
    x0, y0, x1, y1 = box
    a = np.asarray(art.convert('RGB').resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
    s = shade_of(base, box)
    out = np.clip(a * s, 0, 255).astype(np.uint8)
    base.paste(Image.fromarray(out), (x0, y0))


def save(im, name, w=2800, q=86):
    if im.width > w:
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.convert('RGB').save(OUT + name, quality=q, optimize=True, progressive=True)
    print(name, im.size, os.path.getsize(OUT + name) // 1024, 'KB')


def stage():
    im = Image.open(G + 'stage-b/stage-b.png').convert('RGB')
    a = np.asarray(im).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = (g > 150) & (r < 140) & (b < 140)
    a[green] = (10, 9, 10)
    # green spill on the keyboard, bezel and pedestal rim: pull green down to the average of red and blue
    spill = (g > np.maximum(r, b) * 1.08)
    spill[:560] &= ndi.binary_dilation(green, iterations=6)[:560]
    spill[700:] = False
    m = (r + b) / 2
    a[..., 1] = np.where(spill, m * 1.02, g)
    save(up(Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))), 'stage.jpg', 2800, 88)


def poster():
    base = up(Image.open(G + 'poster-b/poster-b.png').convert('RGB'))
    onto(base, Image.open(A + 'wall.png'), (446 * 2, 65 * 2, 1081 * 2 + 1, 954 * 2 + 1))
    save(base, 'm-poster.jpg')


def street():
    base = up(Image.open(G + 'street-b/street-b.png').convert('RGB'))
    for i, x in enumerate([136, 503, 869, 1235]):
        onto(base, Image.open(A + f'st{i}.png'), (x * 2, 200 * 2, (x + 335) * 2, 641 * 2))
    save(base, 'm-street.jpg')


def billboard():
    base = up(Image.open(G + 'billboard-b/billboard-b.png').convert('RGB'))
    onto(base, Image.open(A + 'bb.png'), (191 * 2, 127 * 2, 1485 * 2, 608 * 2))
    save(base, 'm-billboard2.jpg')


def panel(name, boxes, arts, out):
    base = up(Image.open(G + name + '/out.png').convert('RGB'))
    for (x0, y0, x1, y1), a in zip(boxes, arts):
        onto(base, Image.open(A + a + '.png'), (x0 * 2, y0 * 2, x1 * 2, y1 * 2))
    save(base, out)


def screen(name, art, out):
    """a lit screen: the artwork replaces the green, following the mask's own (rounded) edge"""
    im = up(Image.open(G + name + '/out.png').convert('RGB'))
    a = np.asarray(im).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = ndi.binary_fill_holes(ndi.binary_opening((g > 140) & (r < 150) & (b < 150) & (g > np.maximum(r, b) * 1.25), iterations=2))
    lab, n = ndi.label(green)
    green = lab == (1 + np.argmax(ndi.sum(green, lab, range(1, n + 1))))
    ys, xs = np.where(green)
    x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
    art = np.asarray(Image.open(A + art + '.png').convert('RGB').resize((x1 - x0, y1 - y0), Image.LANCZOS)).astype(np.float32)
    full = np.zeros_like(a); full[y0:y1, x0:x1] = art
    m = ndi.gaussian_filter(ndi.binary_dilation(green, iterations=3).astype(np.float32), 1.2)[..., None]
    near = ndi.binary_dilation(green, iterations=40) & ~green
    spill = near & (g > np.maximum(r, b) * 1.06)
    a[..., 1] = np.where(spill, (r + b) / 2 * 1.02, g)
    save(Image.fromarray(np.clip(a * (1 - m) + full * m, 0, 255).astype(np.uint8)), out, 2800, 88)


def screens(name, arts, out):
    """several lit screens: the biggest green areas take the artworks (cropped from the top to each screen's shape);
    smaller green areas under them are their reflections on a glossy surface"""
    im = up(Image.open(G + name + '/out.png').convert('RGB'))
    a = np.asarray(im).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    green = ndi.binary_opening((g > 140) & (r < 150) & (b < 150) & (g > np.maximum(r, b) * 1.25), iterations=2)
    lab, n = ndi.label(green)
    regs = sorted([(int((lab == k + 1).sum()), k + 1, sl) for k, sl in enumerate(ndi.find_objects(lab))], reverse=True)
    regs = [x for x in regs if x[0] > 4000]
    main = sorted(regs[:len(arts)], key=lambda x: x[2][1].start)
    full = np.zeros_like(a); mask = np.zeros(a.shape[:2], bool)
    placed = []
    for (_, k, sl), art in zip(main, arts):
        reg = ndi.binary_fill_holes(lab == k)
        ys, xs = np.where(reg); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        w, h = x1 - x0, y1 - y0
        art = art.convert('RGB'); ah = round(art.width * h / w)
        art = art.crop((0, 0, art.width, min(art.height, ah))).resize((w, h), Image.LANCZOS)
        full[y0:y1, x0:x1] = np.asarray(art); mask |= reg; placed.append((x0, x1, y1, art))
    for (_, k, sl) in regs[len(arts):]:
        reg = lab == k
        ys, xs = np.where(reg); x0, x1, y0, y1 = xs.min(), xs.max() + 1, ys.min(), ys.max() + 1
        src = min(placed, key=lambda p: abs((p[0] + p[1]) / 2 - (x0 + x1) / 2))[3]
        ref = src.transpose(Image.FLIP_TOP_BOTTOM).crop((0, 0, src.width, max(1, round(src.width * (y1 - y0) / (x1 - x0))))).resize((x1 - x0, y1 - y0), Image.LANCZOS)
        full[y0:y1, x0:x1] = np.asarray(ref).astype(np.float32) * .28; mask |= reg
    mk = ndi.gaussian_filter(ndi.binary_dilation(mask, iterations=3).astype(np.float32), 1.2)[..., None]
    near = ndi.binary_dilation(mask, iterations=40) & ~mask
    spill = near & (g > np.maximum(r, b) * 1.06)
    a[..., 1] = np.where(spill, (r + b) / 2 * 1.02, g)
    # fill art under the feathered edge so no black halo shows
    idx = ndi.distance_transform_edt(~mask, return_distances=False, return_indices=True)
    full = full[idx[0], idx[1]]
    save(Image.fromarray(np.clip(a * (1 - mk) + full * mk, 0, 255).astype(np.uint8)), out, 2800, 88)


def flag():
    fab = up(Image.open(G + 'fabric-a/fabric-a.png').convert('L'))
    W, H = fab.size
    L = np.asarray(fab).astype(np.float32) / 255
    Ls = ndi.gaussian_filter(L, 9)
    gy, gx = np.gradient(ndi.gaussian_filter(L, 16))
    art = np.asarray(Image.open(A + 'flag.png').convert('RGB').resize((W, H), Image.LANCZOS)).astype(np.float32)
    k = 2600
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    sx, sy = np.clip(xx + gx * k, 0, W - 1), np.clip(yy + gy * k, 0, H - 1)
    warped = np.stack([ndi.map_coordinates(art[..., c], [sy, sx], order=1) for c in range(3)], -1)
    lo, hi = np.percentile(Ls, 2), np.percentile(Ls, 99)
    t = np.clip((Ls - lo) / (hi - lo), 0, 1)[..., None]
    shade = 0.42 + 0.66 * t
    spec = np.clip(t - 0.72, 0, 1) * 150
    out = np.clip(warped * shade + spec * np.array([1, .97, .94]), 0, 255).astype(np.uint8)
    save(Image.fromarray(out), 'm-flag.jpg')


def trim(im, bg):
    """crop an artboard shot to its ink"""
    im = im.convert('RGB').crop((6, 6, im.width - 6, im.height - 6))
    d = ImageChops.difference(im, Image.new('RGB', im.size, bg)).point(lambda v: 255 if v > 40 else 0)
    return im.crop(d.getbbox())


def put(base, art, cx, cy, w, mode, rot=0, op=1.0):
    """place a trimmed mark centred at (cx, cy), w px wide; 'mul' = dark ink on a light surface, 'scr' = light ink on dark"""
    a = art.convert('RGB').resize((w, round(art.height * w / art.width)), Image.LANCZOS)
    if rot:
        a = a.rotate(rot, expand=True, resample=Image.BICUBIC, fillcolor=(255, 255, 255) if mode == 'mul' else (0, 0, 0))
    x, y = round(cx - a.width / 2), round(cy - a.height / 2)
    reg = base.crop((x, y, x + a.width, y + a.height))
    if op < 1:
        a = Image.blend(Image.new('RGB', a.size, (255, 255, 255) if mode == 'mul' else (0, 0, 0)), a, op)
    base.paste(ImageChops.multiply(reg, a) if mode == 'mul' else ImageChops.screen(reg, a), (x, y))


def flor_png(size, color):
    import math
    from PIL import ImageDraw
    s = size * 4
    im = Image.new('RGB', (s, s), (255, 255, 255)); d = ImageDraw.Draw(im)
    for k in range(5):
        cx, cy = s / 2 + .24 * s * math.cos(math.radians(k * 72 - 90)), s / 2 + .24 * s * math.sin(math.radians(k * 72 - 90))
        d.ellipse([cx - .25 * s, cy - .25 * s, cx + .25 * s, cy + .25 * s], fill=color)
    d.ellipse([s * .22, s * .22, s * .78, s * .78], fill=color)
    return im.resize((size, size), Image.LANCZOS)


def pack():
    base = up(Image.open(G + 'pack-b/pack-b.png').convert('RGB'))
    cream = trim(Image.open(A + 'lg-cream.png'), (0, 0, 0))
    ink = trim(Image.open(A + 'lg-ink.png'), (255, 255, 255))
    mono = trim(Image.open(A + 'mono-ink.png'), (255, 255, 255))
    tape = trim(Image.open(A + 'tape.png'), (255, 255, 255))
    put(base, cream, 340 * 2, 300 * 2, 560, 'scr', op=.92)                 # inside the lid
    put(base, flor_png(250, (234, 127, 168)), 318 * 2, 700 * 2, 250, 'mul')  # sticker on the tissue
    put(base, ink, 318 * 2, 700 * 2, 180, 'mul')
    put(base, ink, 805 * 2, 235 * 2, 400, 'mul')                           # card
    put(base, mono, 805 * 2, 315 * 2, 250, 'mul', op=.8)
    put(base, tape.crop((0, 0, tape.width * 2 // 3, tape.height)), 785 * 2, 500 * 2, 440, 'mul')  # tape
    put(base, flor_png(170, (242, 189, 29)), 714 * 2, 691 * 2, 170, 'mul')  # round stickers
    put(base, flor_png(170, (20, 17, 20)), 850 * 2, 691 * 2, 170, 'mul')
    put(base, ink, 714 * 2, 860 * 2, 200, 'mul')                           # hang tag
    put(base, flor_png(560, (20, 17, 20)), 1237 * 2, 600 * 2, 560, 'mul', op=.93)  # tote
    put(base, ink, 1237 * 2, 850 * 2, 620, 'mul', op=.93)
    save(base, 'm-pack.jpg')


if __name__ == '__main__':
    shoot()
    stage(); poster(); street(); billboard(); flag(); pack()
    panel('metro-b', [(137, 258, 1535, 644)], ['metro'], 'm-metro.jpg')
    panel('wallh-a', [(229, 198, 1462, 642)], ['wallh'], 'm-wallh.jpg')
    panel('hoard-a', [(50, 290, 559, 612), (582, 290, 1092, 612), (1115, 290, 1624, 612)], ['h0', 'h1', 'h2', 'ht', 'sign'], 'm-hoard.jpg')
    screen('monitor-a', 'hm', 'm-monitor.jpg'); screen('laptop-a', 'hl', 'm-laptop.jpg')
    SOC = os.path.join(HERE, 'media/socio/')
    screens('tablet-a', [Image.open(A + 'ht.png')], 'm-tablet.jpg')
    screens('phones2-a', [Image.open(SOC + 'nl-1.jpg'), Image.open(SOC + 'nl-4.jpg')], 'm-phones.jpg')
    screens('phonehand-a', [Image.open(SOC + 'nl-6.jpg')], 'm-hand.jpg')
    panel('shop-a', [(308, 66, 1363, 316)], ['sign'], 'm-shop.jpg')
