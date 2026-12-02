"""INU by ikon · Gráfica v4 component library (Python → static HTML).
Used by g4/build_g4.py. Every function returns an HTML string for one piece (.art).
Sizes are in cqw of the piece, so a piece looks the same at any width.
Big type lines carry data-fit="<percent of width>"; g4/fit.js sizes them after fonts load.
"""
import json, math, os, html

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.dirname(HERE)
CUTS = json.load(open(os.path.join(BRAND, 'cutouts', 'cutouts.json')))
PRE = ''  # path prefix from the page to brands/inu-by-ikon/, set by the page builder


def src_of(k):
    for p in (f'images/_thumbs/{k}.jpg', f'fotos-v3/_thumbs/{k}.jpg', f'zoom/{k}.jpg'):
        if os.path.exists(os.path.join(BRAND, p)):
            return p
    raise KeyError(k)


def esc(s):
    return html.escape(s, quote=True)


# ---------- palettes (dissonant pairs from the references) ----------
P = {
    'company': dict(bg='#ECEAE6', ink='#111', acc='#E1001A'),
    'awaw': dict(bg='#FBEAD0', ink='#FF3EA5', acc='#FF3EA5'),
    'awaw-green': dict(bg='#0E9F57', ink='#FBEAD0', acc='#FF3EA5'),
    'awaw-pink': dict(bg='#FF3EA5', ink='#FBEAD0', acc='#0E9F57'),
    'bow-lime': dict(bg='#A6C83A', ink='#F3EBD3', acc='#2F5E2E'),
    'bow-green': dict(bg='#4E8F55', ink='#F3EBD3', acc='#D2468F'),
    'bow-cream': dict(bg='#F1E9D2', ink='#D2468F', acc='#2F5E2E'),
    'fl-sky': dict(bg='#A9E3F5', ink='#6B3A2E', acc='#F47FB5'),
    'fl-yellow': dict(bg='#FFF04D', ink='#6B3A2E', acc='#F47FB5'),
    'fl-brown': dict(bg='#6B3A2E', ink='#FFF04D', acc='#F47FB5'),
    'fl-pink': dict(bg='#F9A8CF', ink='#6B3A2E', acc='#FFF04D'),
    'pet': dict(bg='#FF8FC0', ink='#111', acc='#FFD43B'),
    'pet-cobalt': dict(bg='#1F3FD1', ink='#FFF04D', acc='#FF8FC0'),
    'pet-lime': dict(bg='#D7F264', ink='#111', acc='#FF3EA5'),
    'paw': dict(bg='#FDEFC7', ink='#4A0E0E', acc='#F7B526'),
    'paw-pink': dict(bg='#F79BC0', ink='#4A0E0E', acc='#F7B526'),
    'red-cream': dict(bg='#C10715', ink='#FBEAD0', acc='#FBEAD0'),
    'cobalt-pink': dict(bg='#07399C', ink='#FF8FC0', acc='#FF8FC0'),
    'plum-lime': dict(bg='#4A1332', ink='#D7F264', acc='#D7F264'),
    'tan-lilac': dict(bg='#FC6A21', ink='#C3A6E6', acc='#4A1332'),
}


# each cut-out sits best on the colour of its own photo (no halo on the hair): bg sampled from the photo
BG = json.load(open(os.path.join(BRAND, 'cutouts', 'bg.json')))
FAMILY = [  # (words in the photo name, ink, accent) · ink is the big type, accent the badge / doodles
    (('sky', 'celeste', 'cielo'), '#07399C', '#FF3EA5'),
    (('pink', 'rosa'), '#FBEAD0', '#D7F264'),
    (('cobalt', 'cobalto'), '#FF8FC0', '#FFD43B'),
    (('lilac',), '#4A1332', '#FC6A21'),
    (('emerald',), '#FF8FC0', '#FBEAD0'),
    (('butter',), '#C10715', '#07399C'),
    (('red', 'rojo'), '#FBEAD0', '#FFD43B'),
    (('plum',), '#D7F264', '#FF8FC0'),
    (('byn',), '#E1001A', '#111'),
]


def own(k, ink=None, acc=None):
    """palette name for a piece on the cut-out's own background colour"""
    i, a = '#111', '#FF3EA5'
    if k.startswith('z'):
        i, a = '#FF3EA5', '#0E9F57'
    else:
        for words, wi, wa in FAMILY:
            if any(w in k for w in words):
                i, a = wi, wa
                break
    name = f'own:{k}:{ink or i}:{acc or a}'
    P[name] = dict(bg=BG[k], ink=ink or i, acc=acc or a)
    return name


def style(p, extra=''):
    c = P[p]
    return f'--bg:{c["bg"]};--ink:{c["ink"]};--acc:{c["acc"]};{extra}'


# ---------- shared bits ----------
def lockup(color=None, size=6, pos='', stack=False, cls=''):
    st = f'font-size:{size}cqw;{pos}' + (f'color:{color};' if color else '')
    k = ' stack' if stack else ''
    return (f'<span class="lk{k} {cls}" style="{st}" aria-label="INU by ikon"><span class="inu">INU</span>'
            f'<span class="lk-by"><span class="by">BY</span><span class="ik" role="img" aria-label="ikon"></span></span></span>')


def cut(k, left, bottom=None, width=60, top=None, extra='', cls='', height=None):
    if height is not None:
        width = height * CUTS[k]['w'] / CUTS[k]['h']
        if left == 'c':
            left = round((100 - width) / 2, 2)
    v = f'left:{left}cqw;width:{width}cqw;'
    v += f'top:{top}cqw;' if top is not None else f'bottom:{bottom if bottom is not None else 0}cqw;'
    return (f'<div class="cut {cls}" style="{v}{extra}"><img src="{PRE}cutouts/{k}.webp" alt="" loading="lazy" '
            f'width="{CUTS[k]["w"]}" height="{CUTS[k]["h"]}"></div>')


def big(lines, cls='g-cond', top=None, bottom=None, fit=94, color=None, extra='', align='center', gap=0, uniform=False, maxs=None):
    pos = (f'top:{top}cqw;' if top is not None else '') + (f'bottom:{bottom}cqw;' if bottom is not None else '')
    col = f'color:{color};' if color else ''
    mx = f' data-max="{maxs}"' if maxs else ''
    inner = ''.join(f'<span data-fit="{fit}"{mx} style="margin-bottom:{gap}cqw">{esc(l)}</span>' for l in lines)
    u = ' data-uniform' if uniform else ''
    return f'<div class="big {cls}"{u} style="{pos}{col}text-align:{align};{extra}">{inner}</div>'


PAW = ('<svg viewBox="0 0 100 100" fill="currentColor" aria-hidden="true"><ellipse cx="50" cy="66" rx="22" ry="18"/>'
       '<ellipse cx="22" cy="40" rx="9" ry="12"/><ellipse cx="40" cy="24" rx="9" ry="12"/>'
       '<ellipse cx="60" cy="24" rx="9" ry="12"/><ellipse cx="78" cy="40" rx="9" ry="12"/></svg>')
KNOT = ('<svg viewBox="0 0 100 100" fill="none" stroke="currentColor" stroke-width="7" stroke-linecap="round" aria-hidden="true">'
        '<path d="M14 64c10-30 36-34 44-14s-8 34-22 22 6-44 30-40 26 30 20 44"/></svg>')
_badge_n = [0]


def badge(text='INU BY IKON · SOGA DE ESCALADA · BUENOS AIRES · ', bc='#FF3EA5', bt='#FBEAD0',
          size=24, pos='left:6cqw;bottom:8cqw;', core='paw'):
    _badge_n[0] += 1
    i = f'bdg{_badge_n[0]}'
    ico = PAW if core == 'paw' else KNOT
    return (f'<div class="badge" style="--bc:{bc};--bt:{bt};width:{size}cqw;{pos}" aria-label="{esc(text.strip(" ·"))}">'
            f'<svg class="ring" viewBox="0 0 100 100" aria-hidden="true"><defs><path id="{i}" d="M50,50 m-37,0 a37,37 0 1,1 74,0 a37,37 0 1,1 -74,0"/></defs>'
            f'<text><textPath href="#{i}">{esc(text * 2)[:120]}</textPath></text></svg><span class="core">{ico}</span></div>')


def star(pts=12, inner=.62):
    s = []
    for j in range(pts * 2):
        r = 50 if j % 2 == 0 else 50 * inner
        a = math.pi * j / pts - math.pi / 2
        s.append(f'{50 + r * math.cos(a):.1f},{50 + r * math.sin(a):.1f}')
    return f'<svg viewBox="0 0 100 100" aria-hidden="true"><polygon points="{" ".join(s)}" fill="currentColor"/></svg>'


def cloud(n=9, amp=.1, rx=48, ry=46, seed=0):
    """scalloped blob as an SVG path in a 0..100 box"""
    pts = []
    for j in range(180):
        t = 2 * math.pi * j / 180
        r = 1 + amp * abs(math.cos(n * t / 2 + seed))
        pts.append((50 + rx * r * math.cos(t) / (1 + amp), 50 + ry * r * math.sin(t) / (1 + amp)))
    return 'M' + ' L'.join(f'{x:.1f},{y:.1f}' for x, y in pts) + 'Z'


def blobshape(color, w, h, pos, text='', tcls='g-cond', tsize=8, tcolor='#6B3A2E', kind='cloud', seed=0):
    if kind == 'pill':
        sh = '<rect x="1" y="1" width="98" height="98" rx="49" ry="49"/>'
    elif kind == 'ellipse':
        sh = '<ellipse cx="50" cy="50" rx="49" ry="49"/>'
    else:
        sh = f'<path d="{cloud(seed=seed)}"/>'
    return (f'<div class="blob" style="width:{w}cqw;height:{h}cqw;{pos}"><svg viewBox="0 0 100 100" preserveAspectRatio="none" '
            f'fill="{color}" aria-hidden="true">{sh}</svg><b class="{tcls}" style="font-size:{tsize}cqw;color:{tcolor}">{esc(text)}</b></div>')


DOODLES = {
    'collar': '<ellipse cx="50" cy="38" rx="34" ry="13"/><path d="M16 38v8c0 7 15 13 34 13s34-6 34-13v-8"/><path d="M50 59v8"/><circle cx="50" cy="76" r="9"/><path d="M46 76h8"/>',
    'hydrant': '<path d="M34 88h32M38 88V40h24v48M34 40h32M40 40c0-12 4-18 10-18s10 6 10 18M50 22v-6M38 56h-8v12h8M62 56h8v12h-8"/><circle cx="50" cy="62" r="5"/>',
    'bone': '<path d="M30 58 58 30M24 54a8 8 0 1 1 8-12 8 8 0 1 1 12 8M62 34a8 8 0 1 1 12 8 8 8 0 1 1-8 12M40 74 74 40"/>',
    'ball': '<circle cx="50" cy="50" r="30"/><path d="M24 36c14 6 14 22 0 28M76 36c-14 6-14 22 0 28"/>',
    'lamp': '<path d="M50 6v30M38 36h24l12 24H26z"/><path d="M44 66a6 6 0 0 0 12 0"/>',
    'leash': '<path d="M20 20c30 0 40 20 30 34s-26 8-20-6 34-12 42 8 0 30-14 36"/><path d="M56 92l6-10 6 4-6 10z"/>',
    'bowl': '<path d="M18 52h64l-8 24H26z"/><path d="M34 52c0-6 6-10 16-10s16 4 16 10"/>',
    'heart': '<path d="M50 80S18 60 18 38a16 16 0 0 1 32-6 16 16 0 0 1 32 6c0 22-32 42-32 42z"/>',
}


def doodle(name, size=20, pos='', color='currentColor', rot=0):
    return (f'<svg class="doodle" viewBox="0 0 100 100" style="width:{size}cqw;height:{size}cqw;{pos}color:{color};'
            f'transform:rotate({rot}deg)" aria-hidden="true">{DOODLES[name]}</svg>')


def art(inner, pal, ratio='', cls='', label='', extra=''):
    r = f' {ratio}' if ratio else ''
    return f'<div class="art{r} {cls}" style="{style(pal, extra)}" role="img" aria-label="{esc(label)}">{inner}</div>'


def story_top(bars=3, on=1, color='#FBEAD0', who='ikonlamps', t='2 h'):
    b = ''.join(f'<i class="{"on" if j < on else ""}"></i>' for j in range(bars))
    return (f'<div class="sc-top" style="color:{color}"><div class="sc-bars">{b}</div>'
            f'<div class="sc-who"><img src="{PRE}logo/ikon-ig-avatar.jpg" alt="">{who} <em>{t}</em></div></div>')


# ---------- recipe 1 · type behind the dog (Good Company) ----------
def company(k, lines, pal='company', ratio='r916', corners=None, side=None, mid=None, ch=118, cx='c',
            top=12, label='', fit=90, color=None, lk=True, lkcolor=None, align='center'):
    corners = corners or ['Paseo comunitario', 'Gente · perros · onda', 'Más que una vuelta', 'Nuevos amigos, colas de verdad']
    mc = ''.join(f'<div class="mc {c}">{esc(t)}</div>' for c, t in zip(['tl', 'tr'], corners))
    s = big(lines, top=top, fit=fit, color=color or 'var(--acc)', uniform=True, align=align, extra='left:5cqw;right:5cqw')
    sd = f'<div class="side" style="right:5cqw;top:{top + 1}cqw;font-size:4.4cqw">{"<br>".join(esc(x) for x in side)}</div>' if side and align == 'left' else ''
    md = f'<div class="mid" style="bottom:30cqw">{esc(mid[0])}<small>{esc(mid[1])}</small></div>' if mid else ''
    l = lockup(lkcolor or 'var(--acc)', 3.4, 'left:50%;transform:translateX(-50%);top:4.6cqw;') if lk else ''
    return art(mc + s + sd + cut(k, cx, 0, height=ch) + md + l, pal, ratio, label=label or ' '.join(lines))


# ---------- recipe 2 · funny zoom on cream + round badge (awaw) ----------
def awaw(k, word, pal='awaw', ratio='r43', ch=58, cutx='c', top=4, badge_pos='left:6cqw;bottom:8cqw;',
         bc=None, bt=None, label='', lkpos='right:5cqw;bottom:5cqw;', fit=92, size_badge=20, ownbg=True):
    if ownbg and k in BG:
        pal = own(k, P[pal]['ink'] if P[pal]['ink'] != '#FBEAD0' else None, P[pal]['acc'])
    c = P[pal]
    s = big([word], cls='g-round', top=top, fit=fit, color='var(--ink)', maxs=48)
    b = badge(bc=bc or c['acc'], bt=bt or c['bg'], size=size_badge, pos=badge_pos)
    return art(s + cut(k, cutx, 0, height=ch) + b + lockup('var(--ink)', 3.6, lkpos), pal, ratio, label=label or word)


# ---------- recipe 3 · card trio pieces ----------
def card_text(k, lead, it, pal='awaw-pink', ch=78, cutx='c'):
    c = P[pal]
    t = (f'<div class="g-light" style="position:absolute;left:8cqw;top:10cqw;right:30cqw;z-index:3;font-size:9cqw;color:{c["ink"]}">'
         f'<span style="display:block;font-size:9cqw;margin-bottom:2cqw">↘</span>{esc(lead)}<br><i>{esc(it)}</i></div>')
    b = badge(bc=c['ink'], bt=c['bg'], size=24, pos='right:5cqw;top:5cqw;')
    return art(t + b + cut(k, cutx, 0, height=ch), pal, 'r34 round', label=f'{lead} {it}')


def card_word(k, word, pal='awaw-green', ch=92, cutx='c', top=12):
    c = P[pal]
    s = big([word], cls='g-round', top=top, fit=112, color=c['ink'])
    b = badge(bc=c['acc'], bt=c['ink'], size=17, pos='right:8cqw;bottom:18cqw;')
    return art(s + cut(k, cutx, 0, height=ch) + b, pal, 'r34 round', label=word)


def card_badges(k, word, pal='awaw-pink', ch=70, cutx='c'):
    c = P[pal]
    s = big([word], cls='g-round', top=46, fit=112, color=c['ink'])
    bs = (badge(bc=c['ink'], bt=c['acc'], size=34, pos='left:33cqw;top:9cqw;') +
          badge(bc=c['ink'], bt=c['acc'], size=17, pos='left:-5cqw;top:6cqw;') +
          badge(bc=c['ink'], bt=c['acc'], size=17, pos='right:-5cqw;top:-4cqw;') +
          badge(bc=c['ink'], bt=c['acc'], size=15, pos='right:-3cqw;bottom:-3cqw;'))
    return art(s + bs + cut(k, cutx, 0, height=ch), pal, 'r34 round', label=word)


# ---------- recipe 4 · story trio pieces (Bow Wow) ----------
def st_type(lines, pal='bow-lime', dood='collar', dpos='left:10cqw;top:24cqw;', lk=True, rot=-12, fit=84, top=40, k=None, ch=78, lead=1.0):
    """type story; with k, a cut-out dog stands at the bottom on its own photo colour and the type moves up"""
    if k:
        pal = own(k, P[pal]['ink'] if pal.startswith('own:') else None)
    c = P[pal]
    s = big(lines, cls='g-cond', top=top if not k else 30, fit=fit if not k else 80, color=c['ink'], uniform=True,
            extra=f'line-height:{lead}')
    dog = cut(k, 'c', 9, height=ch) if k else ''  # lifted off the bottom; may overlap the type
    lkp = 'bottom:9cqw;' if not k else 'top:19cqw;'
    l = lockup(c['ink'] if k else c['acc'], 5.4 if k else 7, 'left:50%;transform:translateX(-50%);' + lkp) if lk else ''
    dd = doodle(dood, 22 if not k else 16, 'position:absolute;' + (dpos if not k else 'right:7cqw;bottom:74cqw;'), c['acc'], rot)
    return art(story_top(color=c['ink']) + dd + s + dog + l, pal, 'r916 round', label=' '.join(lines))


def st_photo(k, pal='bow-green', lk=True, word=None, word_top=19, dog_h=132, ink=None, acc=None, maxs=62):
    src = src_of(k)
    c = P[pal]
    l = lockup('#FBEAD0', 8.5, 'left:50%;transform:translateX(-50%);bottom:30cqw;', cls='') if lk else ''
    w = big([word], cls='g-cond', top=30, fit=92, color=c['ink']) if word else ''
    if word:
        pal = own(k, ink, acc)
        c = P[pal]
        w = big([word], cls='g-round', top=word_top, fit=84, color=c['ink'], maxs=maxs)
        lk = lockup(c['ink'], 6, 'left:50%;transform:translateX(-50%);bottom:7cqw;')
        return art(story_top(color=c['ink']) + w + cut(k, 'c', 0, height=dog_h) + lk, pal, 'r916 round', label=word)
    return art(story_top(color='#FBEAD0', on=2) + f'<img class="ph" src="{PRE}{src}" alt="" loading="lazy">' +
               f'<div data-logo-host style="position:absolute;inset:0;z-index:4">{l}</div>', pal, 'r916 round', label='foto')


def st_stamp(lines, pal='bow-cream', dood='hydrant', fit=84, k=None, ch=74, lead=1.0):
    if k:
        pal = own(k)
    c = P[pal]
    s = big(lines, cls='g-cond', top=36 if not k else 29, fit=fit if not k else 82, color=c['ink'], uniform=True, extra=f'line-height:{lead}')
    b = badge(bc='transparent' if not k else c['acc'], bt=c['acc'] if not k else c['bg'], size=26 if not k else 22,
              pos='right:6cqw;top:17cqw;' if not k else 'right:5cqw;bottom:66cqw;', core='knot')
    dog = cut(k, 'c', 9, height=ch) if k else doodle(dood, 24, 'position:absolute;left:8cqw;bottom:10cqw;', c['acc'], 0)
    return art(story_top(color=c['ink'] if k else c['acc'], on=3) + b + s + dog, pal, 'r916 round', label=' '.join(lines))


# ---------- recipe 5 · blob mask with the dog breaking out (Petiscos) ----------
BLOBS = {
    'oval': 'M0.5,0.02 C0.82,0.02 1,0.25 0.98,0.52 C0.96,0.8 0.75,0.99 0.47,0.98 C0.2,0.97 0.01,0.78 0.02,0.5 C0.03,0.22 0.2,0.02 0.5,0.02Z',
    'bean': 'M0.3,0.05 C0.55,-0.02 0.95,0.1 0.97,0.45 C0.99,0.8 0.7,0.98 0.45,0.95 C0.2,0.92 0.02,0.75 0.04,0.48 C0.06,0.25 0.12,0.1 0.3,0.05Z',
    'rock': 'M0.12,0.18 C0.3,0.0 0.75,0.02 0.92,0.2 C1.02,0.36 0.98,0.7 0.85,0.86 C0.68,1.0 0.3,1.0 0.12,0.84 C-0.02,0.7 -0.02,0.32 0.12,0.18Z',
    'squircle': 'M0.5,0 C0.92,0 1,0.08 1,0.5 C1,0.92 0.92,1 0.5,1 C0.08,1 0,0.92 0,0.5 C0,0.08 0.08,0 0.5,0Z',
}


def blob_defs():
    return ('<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' +
            ''.join(f'<clipPath id="g4-{k}" clipPathUnits="objectBoundingBox"><path d="{d}"/></clipPath>' for k, d in BLOBS.items()) +
            '</defs></svg>')


def popout(k, L, T, W, shape='oval', shift=(0, 0), scale_h=1.0):
    """original photo clipped to a blob + the cut-out dog on top, aligned, so the head breaks out of the shape.
    The blob window is the photo box shifted by `shift` (cqw) and squashed vertically by scale_h."""
    m = CUTS[k]
    H = W * m['H'] / m['W']
    x0, y0, x1, y1 = m['bb']
    sx, sy = shift
    bh = H * scale_h
    clip = (f'<div class="blobwrap" style="left:{L + sx}cqw;top:{T + sy + (H - bh)}cqw;width:{W}cqw;height:{bh}cqw;'
            f'clip-path:url(#g4-{shape});-webkit-clip-path:url(#g4-{shape})">'
            f'<img class="ph" src="{PRE}{src_of(k)}" alt="" loading="lazy" style="left:{-sx}cqw;top:{-(sy + (H - bh))}cqw;'
            f'width:{W}cqw;height:{H}cqw;inset:auto"></div>')
    co = cut(k, L + x0 / m['W'] * W, None, (x1 - x0) / m['W'] * W, top=T + y0 / m['H'] * H)
    return clip + co


def petiscos(k, top_lines, bot_lines, pal='pet', rep='qualidade que seu pet ama!', W=78, L=11, T=17, shape='oval',
             shift=(3, 10), scale_h=.72, ratio='', label='', title_cls='g-round', title_y=20):
    c = P[pal]
    solo = not bot_lines  # all the copy on top: stars and lockup move out of the way
    if solo:  # title centred in the pink space between the repeated line and the dog's head, in the rounded face
        # the title keeps its size and place; the dog and the circle can rise until the ears tuck over the last line
        t = big(top_lines, cls=title_cls, top=title_y, fit=84, color=c['ink'], uniform=True, maxs=11,
                extra='transform:translateY(-50%);line-height:.86')
    else:
        t = big(top_lines, cls='g-heavy', top=8, fit=80, color=c['ink'], uniform=True)
    b = big(bot_lines, cls='g-heavy', bottom=8, fit=80, color=c['ink'], extra='z-index:3', uniform=True)
    r1 = f'<div class="rep" style="top:2.4cqw;color:{c["ink"]}"><span>{esc(rep)}</span><span>{esc(rep)}</span></div>'
    r2 = f'<div class="rep" style="bottom:2.4cqw;color:{c["ink"]}"><span>{esc(rep)}</span><span>{esc(rep)}</span></div>'
    s1 = f'<div class="star" style="--sc:{c["acc"]};width:20cqw;height:20cqw;right:2cqw;top:{62 if solo else 12}cqw">{star()}</div>'
    s2 = f'<div class="star" style="--sc:{c["acc"]};width:16cqw;height:16cqw;left:3cqw;top:44cqw">{star(10, .55)}</div>'
    s3 = f'<div class="star" style="--sc:{c["acc"]};width:22cqw;height:22cqw;left:-5cqw;bottom:14cqw">{star(12, .6)}</div>'
    return art(r1 + r2 + t + popout(k, L, T, W, shape, shift, scale_h) + b + s1 + s2 + s3 +
               lockup(c['ink'], 3.4, 'left:50%;transform:translateX(-50%);bottom:8cqw;' if solo else 'right:5cqw;top:43cqw;'), pal, ratio, label=label or ' '.join(top_lines + bot_lines))


# ---------- recipe 6 · type walls, blobs, loops (Fluffy) ----------
def fl_wall(word, label_text, small, pal='fl-pink', rows=11):
    c = P[pal]
    w = '<div class="wall g-cond" style="color:{0}">{1}</div>'.format(
        c['bg'] if False else '#FF4FA0', ''.join(f'<span style="font-size:9.6cqw">{esc((word + " ") * 3)}</span>' for _ in range(rows)))
    b = blobshape('#FFF04D', 46, 30, 'left:27cqw;top:35cqw;', label_text, 'g-cond', 8, '#6B3A2E', seed=.4)
    s = blobshape('#6B3A2E', 40, 12, 'left:50cqw;top:58cqw;padding:0 3cqw', small, 'g-light', 2.4, '#FFF04D', kind='pill')
    return art(w + b + s, 'fl-sky', label=word, extra='--bg:#A9E3F5')


def fl_stack(a, amp, b, pal='fl-sky'):
    c = P[pal]
    x = (blobshape('#FFF04D', 84, 30, 'left:8cqw;top:9cqw;', a, 'g-cond', 9.5, c['ink'], seed=0) +
         blobshape('#F47FB5', 74, 26, 'left:14cqw;top:38cqw;', b, 'g-cond', 9.5, c['ink'], kind='ellipse') +
         blobshape('#A9E3F5', 13, 13, 'left:44cqw;top:31cqw;z-index:3', amp, 'g-cond', 7, c['ink'], kind='ellipse') +
         f'<div style="position:absolute;left:10cqw;right:10cqw;top:66cqw;height:24cqw;border-radius:3cqw;background:#6B3A2E;'
         f'background-image:radial-gradient(#F9A8CF 18%,transparent 20%);background-size:3cqw 3cqw;display:grid;place-items:center" '
         f'class="g-cond"><span style="color:#FFF04D;font-size:9cqw">LA SOGA</span></div>' +
         lockup(c['ink'], 3, 'left:5cqw;bottom:3.4cqw;'))
    return art(x, pal, label=f'{a} {amp} {b}', extra='--bg:#A9E3F5')


def fl_question(lines, foot, pal='fl-brown'):
    c = P[pal]
    t = big(lines, cls='g-cond', top=16, fit=74, color=c['ink'], uniform=True)
    q = f'<div class="g-cond" style="position:absolute;left:0;right:0;top:66cqw;text-align:center;font-size:30cqw;color:{c["acc"]}">?</div>'
    f = f'<p style="position:absolute;left:20cqw;right:20cqw;bottom:9cqw;text-align:center;font:400 2.8cqw/1.35 Poppins;color:{c["ink"]}">{esc(foot)}</p>'
    return art(t + q + f + lockup(c['ink'], 3, 'left:5cqw;top:4cqw;'), pal, label=' '.join(lines))


LOOP = ('<svg class="dash" viewBox="0 0 100 125" preserveAspectRatio="none" aria-hidden="true"><path d="M8 30 C30 20 40 50 28 62 '
        'S10 40 30 38 S70 60 58 80 S40 96 60 100 S90 90 94 118" fill="none" stroke="{0}" stroke-width=".9" stroke-dasharray="3 2.2"/></svg>')


def fl_split(top, bottom, bubble1, bubble2, pal='fl-yellow'):
    c = P[pal]
    t = f'<div class="g-cond" style="position:absolute;left:6cqw;top:6cqw;z-index:2;font-size:30cqw;line-height:.84;color:{c["ink"]}">{"<br>".join(esc(x) for x in top)}</div>'
    b = f'<div class="g-cond" style="position:absolute;right:6cqw;bottom:6cqw;z-index:2;text-align:right;font-size:30cqw;line-height:.84;color:{c["ink"]}">{"<br>".join(esc(x) for x in bottom)}</div>'
    return art(LOOP.format(c['acc']) + t + b +
               blobshape('#A9E3F5', 30, 20, 'right:8cqw;top:12cqw;', bubble1, 'g-light', 2.5, c['ink'], kind='ellipse') +
               blobshape(c['acc'], 34, 22, 'left:8cqw;bottom:32cqw;', bubble2, 'g-light', 2.5, c['ink'], kind='ellipse'),
               pal, label=' '.join(top + bottom))


def photo_tile(k, pal='fl-sky', pos='50% 40%', zoom=1.0):
    return art(f'<img class="ph" src="{PRE}{src_of(k)}" alt="" loading="lazy" style="object-position:{pos};transform:scale({zoom})">',
               pal, label='foto')


# ---------- recipe 7 · stories with a diagonal colour cut (pawhome) ----------
def paw_cut(k, lines, cta, pal='paw-pink', pos='50% 30%'):
    c = P[pal]
    panel = (f'<div style="position:absolute;left:0;right:0;bottom:0;height:52%;z-index:2;background:{c["bg"]};'
             f'clip-path:polygon(0 18%,48% 0,100% 22%,100% 100%,0 100%)"></div>')
    t = big(lines, cls='g-cond', bottom=24, fit=78, color=c['ink'], extra='z-index:3')
    return art(story_top(color='#FBEAD0') + f'<img class="ph" src="{PRE}{src_of(k)}" alt="" loading="lazy" style="object-position:{pos}">' +
               panel + t + f'<span class="cta out" style="bottom:10cqw;color:{c["ink"]}">{esc(cta)}</span>', pal, 'r916 round',
               label=' '.join(lines))


def paw_over(k, lines, small, pal='paw', pos='50% 35%', color='#F7B526'):
    sh = 'z-index:3;text-shadow:none'
    t = big(lines[:2], cls='g-cond', top=86, fit=62, color=color, extra=sh, uniform=True)
    m = f'<div style="position:absolute;left:0;right:0;top:122cqw;z-index:3;text-align:center;font:600 8cqw/1 Poppins;color:{color};text-shadow:none">{esc(small)}</div>'
    t2 = big(lines[2:], cls='g-cond', top=131, fit=62, color=color, extra=sh, uniform=True)
    return art(story_top(color='#FBEAD0') + f'<img class="ph" src="{PRE}{src_of(k)}" alt="" loading="lazy" style="object-position:{pos}">' +
               t + m + t2, pal, 'r916 round', label=' '.join(lines))


def paw_photo_cta(k, line, cta, pal='paw', pos='50% 40%'):
    c = P[pal]
    t = f'<div style="position:absolute;left:0;right:0;bottom:24cqw;z-index:3;text-align:center;font:500 4.6cqw/1.2 Poppins;color:{c["ink"]}">{esc(line)}</div>'
    grad = '<div style="position:absolute;inset:0;z-index:1;background:linear-gradient(transparent 55%,rgba(253,239,199,.95) 82%)"></div>'
    return art(story_top(color='#FBEAD0') + f'<img class="ph" src="{PRE}{src_of(k)}" alt="" loading="lazy" style="object-position:{pos}">' + grad + t +
               f'<span class="cta fill" style="bottom:10cqw;--cb:{c["bg"]};--ct:{c["ink"]};border:.4cqw solid {c["ink"]}">{esc(cta)}</span>',
               pal, 'r916 round', label=line)


def board(pieces, color, cls=''):
    return f'<div class="board {cls}" style="--fb:{color}">{"".join(pieces)}</div>'


# ---------- recipe 8 · media stories (looping video or tight studio photo on its own colour) ----------
VBG = json.load(open(os.path.join(BRAND, 'videos', 'bg.json')))
_PBG = {}
PHOTO_PLATES = {'17-poodle-sky', '63-sheepdog-stack-pink', '72-boxer-closeup-plum', '33-pug-pink', '14-frenchie-red', '31-dalmatian-jump-cobalt'}


def photo_bg(k):
    """background colour of a studio photo, sampled from its top corners"""
    if k not in _PBG:
        from PIL import Image
        im = Image.open(os.path.join(BRAND, src_of(k))).convert('RGB').resize((60, 75))
        px = [im.getpixel((x, y)) for y in range(0, 8) for x in list(range(0, 6)) + list(range(54, 60))]
        px.sort(key=sum)
        r, g, b = px[len(px) // 2]
        _PBG[k] = f'#{r:02X}{g:02X}{b:02X}'
    return _PBG[k]


def media(kind, name, bottom=0, width=100, left=None, fade=14, extra='', pos=None, zoom=1.0):
    """a clip or photo placed in the piece; video letterbox bars are cropped; the top edge fades into the background"""
    if kind == 'video':
        v = VBG[name]
        pad = 6  # px trimmed past the letterbox on both ends, so no dark line shows
        H = v['h'] - v['top'] - v['bot'] - 2 * pad if v['top'] or v['bot'] else v['h']
        ar = f'{v["w"]}/{H}'
        mt = f'margin-top:{-(v["top"] + (pad if v["top"] else 0)) / v["w"] * 100:.3f}%'
        el = (f'<video src="{PRE}videos/anim-{name}.mp4?v=2" poster="{PRE}fotos-v3/_thumbs/poster-anim-{name}.jpg?v=2" '
              f'autoplay muted loop playsinline preload="metadata" style="display:block;width:100%;{mt}"></video>')
    else:
        ar = '4/5'
        op = f'object-position:{pos};' if pos else ''
        el = (f'<img src="{PRE}{src_of(name)}" alt="" loading="lazy" style="display:block;width:100%;height:100%;object-fit:cover;{op}'
              f'transform:scale({zoom});transform-origin:{(pos or "50% 0").split()[0]} 0">')
    lf = f'left:{left}cqw;' if left is not None else f'left:{(100 - width) / 2}cqw;'
    if fade and width < 100:  # a smaller clip also fades softly at the sides into the wall
        mk = f'linear-gradient(transparent,#000 {fade}%),linear-gradient(90deg,transparent,#000 9%,#000 91%,transparent)'
        mask = f'-webkit-mask-image:{mk};mask-image:{mk};-webkit-mask-composite:source-in;mask-composite:intersect;'
    else:
        mask = (f'-webkit-mask-image:linear-gradient(transparent,#000 {fade}%);mask-image:linear-gradient(transparent,#000 {fade}%);' if fade else '')
    return (f'<div class="mwrap" style="{lf}width:{width}cqw;bottom:{bottom}cqw;aspect-ratio:{ar};{mask}{extra}">{el}</div>')


def full(kind, name, pos='50% 50%', zoom=1.0):
    """the clip or photo filling the whole piece (no fade). Video letterbox bars are pushed outside the frame."""
    if kind == 'video':
        v = VBG[name]
        bar = (max(v['top'], v['bot']) + 6) / v['h']
        e = bar / (1 - 2 * bar) * 100 if v['top'] or v['bot'] else 0
        el = (f'<video src="{PRE}videos/anim-{name}.mp4?v=2" poster="{PRE}fotos-v3/_thumbs/poster-anim-{name}.jpg?v=2" autoplay muted loop playsinline '
              f'preload="metadata" style="position:absolute;left:0;width:100%;top:{-e:.2f}%;height:{100 + 2 * e:.2f}%;object-fit:cover;object-position:{pos}"></video>')
    else:
        el = (f'<img src="{PRE}{src_of(name)}" alt="" loading="lazy" style="position:absolute;inset:0;width:100%;height:100%;object-fit:cover;'
              f'object-position:{pos};transform:scale({zoom});transform-origin:{pos.split()[0]} 0">')
    return f'<div class="mwrap" style="inset:0">{el}</div>'


LK_TOP = 28  # lockup below the Instagram top safe zone (about 250 px of 1920 = 23cqw), plus air


def m_story(kind, name, lines, ink, acc='#FFD43B', cls='g-round', fit=86, top=None, word2=None, copy=None,
            bg=None, width=100, on=1, badge_on=True, lk_color=None, maxs=None, lead=None, pos='50% 50%', zoom=1.0, drop=None, at='top', head=0, fade=None,
            lift=0, bx=0, by=0, arch=None, patch=None):
    """9:16 story: lockup just below the IG safe zone, the title right under it, the clip below the title.
    The title is sized to the space that is left above the clip, so it never sits on the dog's head."""
    bg = bg or (VBG[name].get('edge_top', VBG[name]['bg']) if kind == 'video' else photo_bg(name))
    lead = lead or (.7 if cls == 'g-round' else .92)  # condensed lines get a little air, rounded lines sit tight
    n = len(lines)
    t0 = LK_TOP + {'g-round': 6, 'g-futura': 8.5, 'g-heavy': 8}.get(cls, 6.5)  # title right under the lockup; faces with tall caps need a bit more
    clip_h = width * 1.25 if kind == 'photo' else width * (VBG[name]['h'] - VBG[name]['top'] - VBG[name]['bot']) / VBG[name]['w']
    ptop = 60
    if at == 'bottom':  # dog's head high in the frame: the title goes under it, never on the face
        t = big(lines, cls=cls, bottom=10, fit=fit, color=ink, uniform=True, maxs=maxs, extra=f'line-height:{lead};z-index:3')
        drop = 0 if drop is None else drop
    else:
        target = ({1: 34, 2: 27, 3: 18} if kind == 'photo' else {1: 28, 2: 23, 3: 16}).get(n, 13)  # big headline, small lockup
        ink_h = 1.02 if cls == 'g-round' else .92  # real height of a line of ink per cqw of font size (rounded face is taller)
        if drop is None:  # lower the clip just enough for the title at its wished size
            need = t0 + n * target * ink_h + 4 - (177.8 - clip_h) - head
            drop = max(0, min(60 if kind == 'photo' else 42, need))
        ptop = 177.8 - clip_h + drop + head                 # where the dog starts
        mx = (ptop - t0 - 4) / (n * ink_h)
        if maxs:
            mx = min(mx, maxs)
        if at == 'above':  # dog low in the clip: the title is centred in the free wall between lockup and head
            free = ptop - t0
            t = big(lines, cls=cls, top=t0 + free / 2, fit=fit, color=ink, uniform=True, maxs=round(free * .9 / (n * lead), 1),
                    extra=f'transform:translateY(-50%);line-height:{lead};z-index:3')
        else:
            t = big(lines, cls=cls, top=t0, fit=fit, color=ink, uniform=True, maxs=round(mx, 1), extra=f'line-height:{lead};z-index:3')
    fd = fade if fade is not None else (0 if kind == 'photo' else 12)  # no fade when a head reaches the top edge of the clip
    # lift: raise the clip without changing the title size · arch: the clip inside a portal (round top) on a wall of that colour
    ex = f'border-radius:{width / 2:.1f}cqw {width / 2:.1f}cqw 0 0;overflow:hidden;' if arch else ''
    m = media(kind, name, -drop + lift, width, pos=pos if kind == 'photo' else None, zoom=zoom, fade=0 if arch else fd, extra=ex)
    if patch:  # (left, top, width, height, colour) in % of the clip: paints over something printed in the clip (e.g. a logo on a prop)
        pl_, pt_, pw_, ph_, pc_ = patch
        m = m.replace('</div>', f'<i style="position:absolute;left:{pl_}%;top:{pt_}%;width:{pw_}%;height:{ph_}%;background:{pc_};border-radius:1.2cqw;z-index:2"></i></div>', 1)
    cp = (f'<span class="cta" style="bottom:7cqw;z-index:4;background:{ink};color:{bg};font-size:3.4cqw;padding:2.2cqw 4.6cqw">'
          f'{esc(copy)}</span>') if copy else ''
    # the badge sits at the right where the dog starts, so title, dog and badge read as one block
    # the badge sits at the right, stepping a little onto the last line of the title (owner's rule)
    bpos = {'top': f'right:{4 + bx}cqw;top:{max(ptop - 15, 44) - by:.1f}cqw;' if at != 'bottom' else '', 'bottom': 'right:4cqw;bottom:34cqw;',
            'above': f'right:4cqw;top:{ptop - 15:.1f}cqw;'}[at]
    b = badge(bc=acc, bt=bg, size=15 if at == 'above' else 19, pos=bpos) if badge_on else ''
    lk = lockup(lk_color or ink, 5.6, f'left:50%;transform:translateX(-50%);top:{LK_TOP}cqw;')
    pl = f';background:{plate(name, "s")},{bg}' if (kind == 'video' or name in PHOTO_PLATES) and not arch else ''
    if arch:
        bg = arch
    return art(story_top(color=ink, on=on) + m + t + cp + b + lk, 'company', 'r916 round',
               label=' '.join(lines), extra=f'--bg:{bg}{pl}')


def plate(name, kind='h'):
    """CSS background that copies the clip's wall colour at its edges (see tools/cutout/plates.py)"""
    return f"url('{PRE}plates/{name}-{kind}.png') 0 0/100% 100% no-repeat"


# web heroes: where the small line goes for clips whose bottom centre is a face or a dark prop · (bottom in cqw, colour)
SUB_SPOT = {'22-cucha': (24.6, '#FBEAD0')}
HERO_SCALE = {'22-cucha': .89}  # the beagle on the doghouse clears the menu  # on the blue front of the doghouse, above the arch, in cream


def web_hero(kind, name, left_word, right_word, sub, cta, ink, acc='#FFD43B', bg=None, cls='g-cond', url='inu.ikon.com.ar',
             layout='split', shift=0, scale=1.0, side=30, fade=20):
    """browser mockup on a full-screen studio wall (the wall plate matches the clip's edges, so the clip fuses in).
    layout: split = one word each side of the dog · left / right = both words stacked on one side, dog off-centre ·
    top = the line across the top. The button is always bottom centre, with its line right above it."""
    bg = bg or VBG.get(name, {}).get('edge_side', '#ddd')
    v = VBG.get(name, {'w': 4, 'h': 5, 'top': 0, 'bot': 0})
    ar = v['w'] / (v['h'] - v['top'] - v['bot'])
    if scale == 1.0 and name in HERO_SCALE:  # clips whose top dog would sit under the menu: a bit smaller, so it comes down
        scale = HERO_SCALE[name]
    if layout == 'top' and scale == 1.0:
        scale = .74  # smaller dog, so the title line never sits on a face
    vh = 56.25 * scale
    vw = vh * ar
    if layout == 'left':
        shift = shift or 14
    elif layout == 'right':
        shift = shift or -14
    cx = 50 + shift
    mk = f'linear-gradient(90deg,transparent,#000 {fade}%,#000 {100 - fade}%,transparent)'
    if scale < 1:  # the clip no longer reaches the top: fade its top edge into the wall colour too
        mk += ',linear-gradient(transparent,#000 14%)'
        comp = '-webkit-mask-composite:source-in;mask-composite:intersect;'
    else:
        comp = ''
    m = (f'<div style="position:absolute;left:{cx - vw / 2:.2f}cqw;width:{vw:.2f}cqw;bottom:0;height:{vh:.2f}cqw;z-index:1;'
         f'-webkit-mask-image:{mk};mask-image:{mk};{comp}">{full(kind, name)}</div>')
    nav = (f'<div style="position:absolute;left:4cqw;right:4cqw;top:3cqw;z-index:5;display:flex;justify-content:space-between;'
           f'align-items:center;font:500 1.25cqw/1 Poppins;color:{ink}">'
           f'{lockup(ink, 2.2, "position:static;")}<span style="display:flex;gap:2.6cqw"><span>Sogas</span><span>Kits</span>'
           f'<span>Barrios</span><span>Nosotros</span></span><span>Carrito (0)</span></div>')

    def word(t, css, fitp, mx=14):
        return (f'<div class="{cls}" style="position:absolute;{css};text-align:center;color:{ink};line-height:.86">'
                f'<span data-fit="{fitp:.1f}" data-max="{mx}" style="white-space:nowrap;display:block">{esc(t)}</span></div>')
    sd = 0
    if layout == 'split':
        sd = min(side, 50 - vw / 2 - 6)
        w = (word(left_word, f'left:5cqw;width:{sd}cqw;top:50%;transform:translateY(-50%)', sd * .9) +
             word(right_word, f'right:5cqw;width:{sd}cqw;top:50%;transform:translateY(-50%)', sd * .9))
    elif layout in ('left', 'right'):
        sd = cx - vw / 2 - 5 if layout == 'left' else 100 - (cx + vw / 2) - 5
        pos = 'left:4cqw' if layout == 'left' else 'right:4cqw'
        w = (f'<div style="position:absolute;{pos};width:{sd:.2f}cqw;top:50%;transform:translateY(-50%)">'
             + word(left_word, 'position:relative', sd * .92, 16).replace('position:absolute;', '')
             + word(right_word, 'position:relative', sd * .92, 16).replace('position:absolute;', '') + '</div>')
    else:  # top
        sd = 0
        w = word(f'{left_word} {right_word}', 'left:0;right:0;top:7.4cqw', 70, 7.4)
    w = f'<div data-uniform style="position:absolute;inset:0;z-index:3;pointer-events:none">{w}</div>'
    # button bottom centre with its line right above; with the dog moved to one side, both centre under the title column
    if layout in ('left', 'right'):
        colc = (4 + sd / 2) if layout == 'left' else (100 - 4 - sd / 2)
        hx = f'left:{colc:.2f}cqw;transform:translateX(-50%);'
    else:
        hx = 'left:50%;transform:translateX(-50%);'
    sb, sc = SUB_SPOT.get(name, (8.6, ink))  # some clips need the line elsewhere (never over a face, always readable)
    s = (f'<div style="position:absolute;{hx}bottom:{sb}cqw;z-index:3;text-align:center;white-space:nowrap;font:500 1.45cqw/1.3 Poppins;color:{sc}">{esc(sub)}</div>')
    c = (f'<span class="cta fill" style="{hx}bottom:3.4cqw;font-size:1.4cqw;padding:1cqw 2.6cqw;--cb:{ink};--ct:{bg};z-index:4">{esc(cta)}</span>')
    bar = (f'<div class="wb-bar"><i></i><i></i><i></i><span>{esc(url)}</span></div>')
    frame = art(m + nav + w + s + c, 'company', 'r169', label=f'{left_word} {right_word}',
                extra=f"--bg:{bg};background:url('{PRE}plates/{name}-h.png') 0 100%/100% {scale * 100:.1f}% no-repeat,{v.get('edge_top', bg)}")
    return f'<div class="web">{bar}{frame}</div>'


def phone(inner, notch=True):
    """phone frame around a 9:16 piece (keeps the dynamic island visible on desktop too)"""
    n = '<i class="ph-isl"></i>' if notch else ''
    return f'<div class="phone">{n}{inner}</div>'


def web_blocks(kind, name, w1, w2, sub, cta, ink, block_bg, page_bg='#FBEAD0', cls='g-cond', layout='blocks', url='inu.ikon.com.ar', flip=False):
    """web hero made of rounded blocks: the clip shows whole in its own block (no blending), the title sits in a block of
    another colour. layout 'blocks' = two halves; 'bento' = big clip block + title block + small block with line and button."""
    vb = VBG.get(name, {}).get('edge_side', '#ddd')
    g = 1.2  # gap and padding, cqw
    nav = (f'<div style="position:absolute;left:4cqw;right:4cqw;top:2.2cqw;z-index:5;display:flex;justify-content:space-between;'
           f'align-items:center;font:500 1.2cqw/1 Poppins;color:{ink}">{lockup(ink, 2, "position:static;")}'
           f'<span style="display:flex;gap:2.4cqw"><span>Sogas</span><span>Kits</span><span>Barrios</span></span><span>Carrito (0)</span></div>')
    top, H = 6.4, 56.25
    bh = H - top - g
    def title(width):
        return (f'<div data-uniform data-stack class="{cls}" style="text-align:center;color:{ink};line-height:.84;width:100%">'
                f'<span data-fit="{width * .9:.1f}" data-max="10" style="display:block;white-space:nowrap">{esc(w1)}</span>'
                f'<span data-fit="{width * .9:.1f}" data-max="10" style="display:block;white-space:nowrap">{esc(w2)}</span></div>')
    def foot():
        return (f'<p style="margin:1.4cqw 0 0;font:500 1.3cqw/1.3 Poppins;color:{ink};text-align:center">{esc(sub)}</p>'
                f'<span style="display:inline-block;margin-top:1.2cqw;padding:.9cqw 2.4cqw;border-radius:99px;background:{ink};color:{block_bg};font:600 1.3cqw/1 Poppins">{esc(cta)}</span>')
    clip = lambda l, t, w, h: (f'<div style="position:absolute;left:{l}cqw;top:{t}cqw;width:{w}cqw;height:{h}cqw;border-radius:1.6cqw;overflow:hidden;background:{vb}">{full(kind, name)}</div>')
    if layout == 'equal':
        bw = (100 - 3 * g) / 2
        tl, cl = (g, 2 * g + bw) if not flip else (2 * g + bw, g)
        v = VBG.get(name, {'w': 3, 'h': 4, 'top': 0, 'bot': 0})
        cw = bh * v['w'] / (v['h'] - v['top'] - v['bot'] - 12)
        mk = 'linear-gradient(90deg,transparent,#000 14%,#000 86%,transparent)'
        body = (f'<div style="position:absolute;left:{tl}cqw;top:{top}cqw;width:{bw}cqw;height:{bh}cqw;border-radius:1.6cqw;background:{block_bg};'
                f'display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 4cqw">{title(bw - 10)}{foot()}</div>'
                f'<div style="position:absolute;left:{cl}cqw;top:{top}cqw;width:{bw}cqw;height:{bh}cqw;border-radius:1.6cqw;overflow:hidden;'
                f'background:url(\'{PRE}plates/{name}-h.png\') 0 0/100% 100% no-repeat,{vb}">'
                f'<div style="position:absolute;left:{(bw - cw) / 2:.2f}cqw;top:0;width:{cw:.2f}cqw;height:100%;-webkit-mask-image:{mk};mask-image:{mk}">{full(kind, name)}</div></div>')
    elif layout == 'blocks':
        v = VBG.get(name, {'w': 3, 'h': 4, 'top': 0, 'bot': 0})
        cw = bh * v['w'] / (v['h'] - v['top'] - v['bot'] - 12)  # the clip block keeps the clip's own shape: the dog is never cropped
        bw = 100 - 3 * g - cw
        tl, cl = (g, 2 * g + bw) if not flip else (2 * g + cw, g)
        body = (f'<div style="position:absolute;left:{tl}cqw;top:{top}cqw;width:{bw}cqw;height:{bh}cqw;border-radius:1.6cqw;background:{block_bg};'
                f'display:flex;flex-direction:column;align-items:center;justify-content:center;padding:0 4cqw">{title(bw - 10)}{foot()}</div>'
                + clip(cl, top, cw, bh))
    else:  # bento
        cw = 56
        rw = 100 - 3 * g - cw
        th = bh * .62
        body = (clip(g, top, cw, bh)
                + f'<div style="position:absolute;left:{2 * g + cw}cqw;top:{top}cqw;width:{rw}cqw;height:{th}cqw;border-radius:1.6cqw;background:{block_bg};display:flex;align-items:center;justify-content:center;padding:0 2cqw">{title(rw - 4)}</div>'
                + f'<div style="position:absolute;left:{2 * g + cw}cqw;top:{top + th + g}cqw;width:{rw}cqw;height:{bh - th - g}cqw;border-radius:1.6cqw;background:{ink};display:flex;flex-direction:column;align-items:center;justify-content:center">'
                + f'<p style="margin:0;font:500 1.3cqw/1.3 Poppins;color:{block_bg};text-align:center;padding:0 2cqw">{esc(sub)}</p>'
                + f'<span style="display:inline-block;margin-top:1cqw;padding:.9cqw 2.4cqw;border-radius:99px;background:{block_bg};color:{ink};font:600 1.3cqw/1 Poppins">{esc(cta)}</span></div>')
    frame = art(nav + body, 'company', 'r169', label=f'{w1} {w2}', extra=f'--bg:{page_bg}')
    return f'<div class="web"><div class="wb-bar"><i></i><i></i><i></i><span>{esc(url)}</span></div>{frame}</div>'
