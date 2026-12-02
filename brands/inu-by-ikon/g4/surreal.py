"""INU by ikon · surreal campaign lines (2026-12-01), from the owner's Pinterest board (clouds, things raining
from the sky, stacks like the princess and the pea, type walls with the dog in a window).
Made only from what we already have: cut-out dogs on their own photo colour, the sky photos, product cut-outs.
Rules kept: big titles on the vertical centre or behind the dog, never over a face; flat backgrounds; no shadows."""
import json, os, random
import g4
from g4 import art, big, cut, lockup, badge, esc, BG, CUTS, src_of, story_top, own, P, cloud

PROD = {  # product cut-outs: width/height
    '40-product-heart-knot': (781, 1083), '42-product-coil-butter': (782, 1048),
    '46-product-crossbody-hook': (518, 1065), '44-product-collar-macro': (779, 457)}


def prod(k, left, top, w, rot=0, z=0, op=1):
    return (f'<img src="{g4.PRE}cutouts/products/{k}.webp" alt="" loading="lazy" style="position:absolute;left:{left}cqw;top:{top}cqw;'
            f'width:{w}cqw;transform:rotate({rot}deg);z-index:{z};opacity:{op}">')


def rain_items(seed, n, h, w=100):
    r = random.Random(seed)
    ks = list(PROD)
    out = ''
    for i in range(n):
        k = ks[i % len(ks)]
        size = r.uniform(9, 17) * (0.6 if k == '44-product-collar-macro' else 1)
        out += prod(k, r.uniform(-4, w - 10), r.uniform(-6, h * .72), size, r.uniform(-50, 50), 0 if i % 3 else 3)
    return out


def title_above(lines, ink, H, ch, story, cls, fit):
    """title centred in the free space between the lockup and the top of the dog, sized to fit there"""
    top0 = 24 if story else 13
    free = max(10, H - ch - top0 - 3)
    cy = top0 + free / 2
    mx = free * .86 / (len(lines) * .86)
    return big(lines, cls=cls, top=cy, fit=fit, color=ink, uniform=True, maxs=round(mx, 1),
               extra='transform:translateY(-50%);line-height:.84;z-index:1'), cy + free / 2


def sub(text, color, bottom=7, size=3.2):
    return (f'<div style="position:absolute;left:8cqw;right:8cqw;bottom:{bottom}cqw;z-index:5;text-align:center;'
            f'font:500 {size}cqw/1.3 Poppins;color:{color}">{esc(text)}</div>')


# ---------- line 1 · llueven sogas ----------
def rain(k, lines, ink, line, ratio='', seed=1, ch=None, story=False, cls='g-cond'):
    pal = own(k, ink)
    H = {'': 125, 'r916': 177.8, 'r169': 56.25}[ratio.split()[0] if ratio else '']
    wide = ratio == 'r169'
    ch = ch or (H * (.58 if not story else .5))
    if wide:
        t = big(lines, cls=cls, fit=60, color=ink, uniform=True, maxs=9, extra='top:50%;transform:translateY(-50%);line-height:.84;z-index:1')
        limit = H
    else:
        t, limit = title_above(lines, ink, H, ch, story, cls, 86)
    # an ordered rain: same size, alternating tilt, placed in slots around the dog and outside the title band
    ks = list(PROD)
    if wide:
        slots = [(4, 6), (16, 30), (6, 42), (28, 8), (70, 6), (84, 28), (90, 6), (76, 40)]
        size = 7
    else:
        top0 = limit if not wide else 0
        slots = ([] if story else [(4, 4), (82, 4)]) + [(x, top0 + dy) for x, dy in [(2, 6), (84, 4), (6, 30), (80, 32), (2, 56), (86, 58)]]
        size = 12
    items = ''
    for i, (x, y) in enumerate(slots):
        kk = ks[(i + seed) % len(ks)]
        w = size * (0.7 if kk == '44-product-collar-macro' else 1)
        items += prod(kk, x, y, w, (-24 if i % 2 else 24) + (seed % 3) * 6, 0)
    top = story_top(color=ink) if story else ''
    lk = lockup(ink, 4.6 if not wide else 2.2, 'left:50%;transform:translateX(-50%);top:' + ('15cqw;' if story else '5cqw;' if not wide else '2.4cqw;'))
    return art(top + items + t + cut(k, 'c', 0, height=ch) + sub(line, ink, 4 if wide else 7, 1.5 if wide else 3.2) + lk,
               pal, ratio, label=' '.join(lines))


# ---------- line 2 · con la cabeza en las nubes (sky photos + flat white clouds) ----------
def clouds(n, H, seed, color='#FBEAD0', base=None):
    r = random.Random(seed)
    out = ''
    for i in range(n):
        w = r.uniform(38, 70)
        out += (f'<svg viewBox="0 0 100 100" preserveAspectRatio="none" style="position:absolute;left:{r.uniform(-20, 80):.1f}cqw;'
                f'top:{(base if base is not None else H * .78) + r.uniform(-6, 10):.1f}cqw;width:{w:.1f}cqw;height:{w * .55:.1f}cqw;z-index:2" aria-hidden="true">'
                f'<path d="{cloud(seed=r.uniform(0, 3), amp=.14, n=7)}" fill="{color}"/></svg>')
    return out


SKYBB = json.load(open(os.path.join(g4.BRAND, 'cutouts', 'sky-bb.json')))


def sky(k, lines, line, ink='#FBEAD0', ratio='', pos=None, title_top=30, story=False, cls='g-round', ccolor='#FBEAD0', nclouds=5):
    """sky photo + flat white clouds. Where the dog is in the photo is known (sky-bb.json), so the photo is placed to leave
    the most sky above the head and the title is centred in that free sky, sized to fit: never on the head."""
    rk = ratio.split()[0] if ratio else ''
    H = {'': 125, 'r916': 177.8, 'r169': 56.25}[rk]
    from PIL import Image
    iw, ih = Image.open(os.path.join(g4.BRAND, src_of(k))).size
    disp_h = 100 * ih / iw if ih / iw > H / 100 else H
    top0 = 24 if story else 13
    if k in SKYBB and rk != 'r169':
        x0, y0, x1, y1 = SKYBB[k]
        off = min(0, (H - 3) - y1 * disp_h)          # push the photo up only as far as the dog's feet allow
        off = max(off, H - disp_h)
        posy = 0 if disp_h <= H else off / (H - disp_h) * 100
        dog_top = off + y0 * disp_h
        free = max(12, dog_top - top0 - 3)
        n = len(lines)
        if free * .8 / n >= 10:
            t = big(lines, cls=cls, top=top0 + free / 2, fit=80, color=ink, uniform=True, maxs=round(free * .8 / n, 1),
                    extra='transform:translateY(-50%);line-height:.84;z-index:3')
        else:  # too little sky above the head for a readable title: big and centred on the piece (owner 2026-12-01)
            t = big(lines, cls=cls, top=H / 2, fit=86, color=ink, uniform=True, maxs=22,
                    extra='transform:translateY(-50%);line-height:.84;z-index:3')
        pos = f'50% {posy:.1f}%'
    elif rk == 'r169':
        t = split_words(lines[0], lines[1], ink, cls)
        pos = pos or '50% 50%'
    else:
        t = big(lines, cls=cls, top=title_top, fit=80, color=ink, uniform=True, extra='line-height:.84;z-index:3')
        pos = pos or '50% 50%'
    img = f'<img class="ph" src="{g4.PRE}{src_of(k)}" alt="" loading="lazy" style="object-position:{pos};filter:saturate(1.12) contrast(1.04)">'
    top = story_top(color='#FBEAD0') if story else ''
    lk = lockup(ink, 3.6 if rk != 'r169' else 1.8, 'left:50%;transform:translateX(-50%);top:' + ('15cqw;' if story else '5cqw;' if rk != 'r169' else '2.4cqw;'))
    s = (f'<div style="position:absolute;left:0;right:0;bottom:{3 if rk == "r169" else 6}cqw;z-index:5;text-align:center;'
         f'font:600 {1.5 if rk == "r169" else 3.2}cqw/1.3 Poppins;color:#07399C">{esc(line)}</div>')
    return art(img + top + t + clouds(nclouds, H, len(k), ccolor, H - (14 if rk != 'r169' else 9)) + s + lk, 'fl-sky', ratio, label=' '.join(lines))


def split_words(a, b, ink, cls, side=28):
    """web hero title: one word each side of the dog, same size, on the vertical centre"""
    return (f'<div data-uniform style="position:absolute;inset:0;z-index:3">'
            f'<div class="{cls}" style="position:absolute;left:5cqw;width:{side}cqw;top:50%;transform:translateY(-50%);text-align:center;color:{ink};line-height:.84">'
            f'<span data-fit="{side * .9:.1f}" data-max="15" style="display:block;white-space:nowrap">{esc(a)}</span></div>'
            f'<div class="{cls}" style="position:absolute;right:5cqw;width:{side}cqw;top:50%;transform:translateY(-50%);text-align:center;color:{ink};line-height:.84">'
            f'<span data-fit="{side * .9:.1f}" data-max="15" style="display:block;white-space:nowrap">{esc(b)}</span></div></div>')


# ---------- line 3 · hocicos (type wall, the dog in a window) ----------
def snoots(k, word, wall='#111', bg='#FBEAD0', win='#FFD43B', ratio='', rows=None, photo=False, pos='50% 40%', story=False, line=''):
    H = {'': 125, 'r916': 177.8, 'r169': 56.25}[ratio.split()[0] if ratio else '']
    rows = rows or int(H / 13.5)
    fs = 15.5 if ratio != 'r169' else 7.6
    w = ''.join(f'<span style="display:block;font-size:{fs}cqw;line-height:.86;white-space:nowrap">{esc(word)}</span>' for _ in range(rows))
    wall_ = (f'<div class="g-heavy" style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);text-align:center;color:{wall};z-index:0">{w}</div>')
    ww = 52 if ratio != 'r169' else 22
    wh = ww * 1.22
    inner = (f'<img src="{g4.PRE}{src_of(k)}" alt="" loading="lazy" style="width:100%;height:100%;object-fit:cover;object-position:{pos}">' if photo
             else f'<img src="{g4.PRE}cutouts/{k}.webp" alt="" loading="lazy" style="position:absolute;left:50%;bottom:0;height:96%;transform:translateX(-50%);max-width:none">')
    box = (f'<div style="position:absolute;left:{50 - ww / 2}cqw;top:calc(50% - {wh / 2}cqw);width:{ww}cqw;height:{wh}cqw;border-radius:{ww * .09}cqw;'
           f'background:{win};overflow:hidden;z-index:2">{inner}</div>')
    top = story_top(color=wall) if story else ''
    lk = lockup(wall, 4.6 if ratio != 'r169' else 2.2, 'left:50%;transform:translateX(-50%);bottom:' + ('5cqw;' if ratio != 'r169' else '2.4cqw;'))
    l = (f'<div style="position:absolute;left:0;right:0;bottom:{12 if ratio != "r169" else 6}cqw;z-index:5;text-align:center">'
         f'<span style="background:{win};color:{wall};font:600 {3.2 if ratio != "r169" else 1.4}cqw/1 Poppins;padding:.8em 1.4em;border-radius:99px">{esc(line)}</span></div>') if line else ''
    return art(wall_ + box + top + l + lk, 'company', ratio, label=word, extra=f'--bg:{bg}')


# ---------- line 4 · la pila (stacks, the princess and the pea) ----------
def pila(k, left_word, right_word, ink, line, ratio='', ch=None, story=False, cls='g-cond'):
    pal = own(k, ink)
    H = {'': 125, 'r916': 177.8, 'r169': 56.25}[ratio.split()[0] if ratio else '']
    ch = ch or H * (.6 if ratio != 'r169' else .9)
    if ratio == 'r169':
        t = (f'<div data-uniform style="position:absolute;inset:0;z-index:3">'
             f'<div class="{cls}" style="position:absolute;left:5cqw;width:26cqw;top:50%;transform:translateY(-50%);text-align:center;color:{ink}"><span data-fit="24" data-max="12" style="display:block;white-space:nowrap">{esc(left_word)}</span></div>'
             f'<div class="{cls}" style="position:absolute;right:5cqw;width:26cqw;top:50%;transform:translateY(-50%);text-align:center;color:{ink}"><span data-fit="24" data-max="12" style="display:block;white-space:nowrap">{esc(right_word)}</span></div></div>')
    else:  # title in the free space above the stack, never behind it
        t, _ = title_above([left_word, right_word], ink, H, ch, story, cls, 86)
    top = story_top(color=ink) if story else ''
    lk = lockup(ink, 4.6 if ratio != 'r169' else 2.2, 'left:50%;transform:translateX(-50%);top:' + ('15cqw;' if story else '5cqw;' if ratio != 'r169' else '2.4cqw;'))
    b = badge(bc=P[pal]['acc'], bt=P[pal]['bg'], size=18 if ratio != 'r169' else 8, pos='right:5cqw;bottom:16cqw;' if ratio != 'r169' else 'right:4cqw;top:4cqw;', core='knot')
    return art(top + t + cut(k, 'c', 0, height=ch) + b + sub(line, ink, 4 if ratio == 'r169' else 7, 1.5 if ratio == 'r169' else 3.2) + lk,
               pal, ratio, label=f'{left_word} {right_word}')


# ---------- line 5 · detalles chicos (editorial serif, small logo, warm grade) ----------
SERIF = "font-family:'Instrument Serif',Georgia,serif;font-weight:400;letter-spacing:-.01em;line-height:.92"


def editorial(k, top_line, bottom_line, line, ink='#FBEAD0', ratio='', pos='50% 50%', story=False, centred=False):
    """photo full bleed with a warm grade, a serif headline in two parts (top left, bottom right) and a tiny logo, like the
    'Small Details / Big Style' reference. centred=True puts both parts on the vertical centre (for the web)."""
    rk = ratio.split()[0] if ratio else ''
    wide = rk == 'r169'
    img = (f'<img class="ph" src="{g4.PRE}{src_of(k)}" alt="" loading="lazy" style="object-position:{pos};'
           f'filter:sepia(.12) saturate(1.1) contrast(1.03) brightness(1.02)">')
    fs = 15 if not wide else 7.5
    if centred:
        t = (f'<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);z-index:3;text-align:center;{SERIF};'
             f'font-size:{fs}cqw;color:{ink}">{esc(top_line)}<br><i>{esc(bottom_line)}</i></div>')
    else:
        y0 = 24 if story else 8
        t = (f'<div style="position:absolute;left:6cqw;top:{y0}cqw;z-index:3;{SERIF};font-size:{fs}cqw;color:{ink}">{esc(top_line)}</div>'
             f'<div style="position:absolute;right:6cqw;bottom:{14 if not wide else 8}cqw;z-index:3;text-align:right;{SERIF};font-style:italic;'
             f'font-size:{fs}cqw;color:{ink}">{esc(bottom_line)}</div>')
    small = (f'<div style="position:absolute;right:6cqw;bottom:{8 if not wide else 4.4}cqw;z-index:3;text-align:right;'
             f'font:500 {2.3 if not wide else 1.1}cqw/1.35 Poppins;color:{ink};max-width:40cqw">{esc(line)}</div>') if not centred else (
             f'<div style="position:absolute;left:0;right:0;bottom:4cqw;z-index:3;text-align:center;font:500 1.2cqw/1.3 Poppins;color:{ink}">{esc(line)}</div>')
    top = story_top(color=ink) if story else ''
    lk = lockup(ink, 2.6 if not wide else 1.4, ('left:6cqw;bottom:8cqw;' if not wide else 'left:4cqw;top:3cqw;'))
    return art(img + top + t + small + lk, 'company', ratio, label=f'{top_line} {bottom_line}')


# ---------- line 6 · flash (night flash clips and photos, big title at the bottom, under the dog) ----------
def flash(kind, name, lines, ink='#FBEAD0', line='', ratio='', pos='50% 40%', story=False, cls='g-round', acc='#FF3EA5', at='bottom'):
    """night flash clip or photo. Everything sits at the foot, stacked and spaced: title, then the small line, then a
    bigger lockup at the very bottom (owner's note: logo a bit bigger and down in these stories)."""
    rk = ratio.split()[0] if ratio else ''
    wide = rk == 'r169'
    m = g4.full(kind, name, pos)
    if wide:
        t = split_words(lines[0], lines[1], ink, cls)
        s = (f'<div style="position:absolute;left:0;right:0;bottom:3cqw;z-index:4;text-align:center;font:600 1.4cqw/1.3 Poppins;color:{acc}">{esc(line)}</div>')
        lk = lockup('#FBEAD0', 1.8, 'left:50%;transform:translateX(-50%);top:2.4cqw;')
    else:
        t = big(lines, cls=cls, bottom=24, fit=84, color=ink, uniform=True, extra='line-height:.82;z-index:3')
        s = (f'<div style="position:absolute;left:0;right:0;bottom:16cqw;z-index:4;text-align:center;font:600 3cqw/1.3 Poppins;color:{acc}">{esc(line)}</div>')
        lk = lockup('#FBEAD0', 6, 'left:50%;transform:translateX(-50%);bottom:6cqw;')
    top = story_top(color='#FBEAD0') if story else ''
    return art(m + top + t + s + lk, 'company', ratio, label=' '.join(lines), extra='--bg:#111')
