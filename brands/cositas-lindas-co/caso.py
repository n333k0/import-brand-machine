"""Cositas Lindas Co. · caso de marca v001 (2026-12-05).
A portfolio case page in the manner of the DROP identity case on Behance (owner's reference): black first, big
full-width plates, device mockups, type and colour plates, posters, guideline slides, social grid, components,
photographic mockups. Everything shown is ours: the two shops, the campaign photos, League Spartan + DM Mono.

Run: python3 caso.py            -> presentacion-de-marca.html (v001, v002 frozen as archive)
     python3 caso.py art        -> also writes the artboard page used by caso_mock.py (posters, billboard, flag)
Photographic mockups: blank photos generated with ChatGPT (media/caso/gen), artwork composited by caso_mock.py.
"""
import math, os, sys
from PIL import Image
from build_site import flor, LOGO, FONTS, esc

HERE = os.path.dirname(os.path.abspath(__file__))
V = '8'
S, SO, DR, SH, CA, PR = 'media/s/', 'media/socio/', 'media/drop/', 'media/caso/shots/', 'media/caso/', 'media/productos/'
ART = len(sys.argv) > 1 and sys.argv[1] == 'art'
USED = []


import numpy as np
TRIM_ALL = os.environ.get("TRIM_ALL") == "1"


def trim_edges(im):
    """cut a 1-6 px line of another colour off any side (a border or the next block caught in a screenshot);
    owner 2026-12-07: no stray pixels on the sides. tools/edge-check.py finds what is left."""
    a = np.asarray(im, dtype=np.int16); h, w = a.shape[:2]
    if w < 60 or h < 60: return im
    def rows(side, d):
        if side == 't': return a[d, w // 10: -w // 10]
        if side == 'b': return a[h - 1 - d, w // 10: -w // 10]
        if side == 'l': return a[h // 10: -h // 10, d]
        return a[h // 10: -h // 10, w - 1 - d]
    cut = {}
    for side in 'tblr':
        ref = rows(side, 8).mean(0); k = 0
        for d in range(6, -1, -1):
            if np.abs(rows(side, d).mean(0) - ref).max() > 14: k = d + 1; break
        if k and np.abs(rows(side, 7).mean(0) - ref).max() < 10: cut[side] = k + 1
    if not cut: return im
    return im.crop((cut.get('l', 0), cut.get('t', 0), w - cut.get('r', 0), h - cut.get('b', 0)))


def web(src, w=1400, q=84):
    """a lighter copy of a big image for the page (media/caso/web/), remade when the source changes"""
    out = f'{CA}web/{os.path.basename(src).rsplit(".", 1)[0]}-{w}.jpg'
    dst = os.path.join(HERE, out); s = os.path.join(HERE, src)
    if not os.path.exists(dst) or os.path.getmtime(s) > os.path.getmtime(dst) or TRIM_ALL:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        im = Image.open(s).convert('RGB')
        if '/shots/' in src or '/socio/' in src or '/social/' in src:   # screenshots, never photos
            im = trim_edges(im)
        if im.width > w:
            im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(dst, quality=q, optimize=True, progressive=True)
    return out


def img(src, w=1400, alt='', cls='', style=''):
    USED.append(src)
    return f'<img src="{web(src, w)}" alt="{esc(alt)}" loading="lazy"{f" class={chr(34)}{cls}{chr(34)}" if cls else ""}{f" style={chr(34)}{style}{chr(34)}" if style else ""}>'


def vid(mp4, poster):
    return f'<video data-play muted loop playsinline preload="none" poster="{poster}"><source src="{mp4}" type="video/mp4"></video>'


def lb(n, t, r=False):
    return f'<span class="lb mono{" r" if r else ""}">{n:02d} · {t}</span>'


def tab(inner, w, v=False):
    return f'<div class="tab{" v" if v else ""}" style="--w:{w}">{inner}</div>'


def ph(inner, w):
    return f'<div class="ph" style="--w:{w}">{inner}</div>'


def flor_img(src, uid, w=900, dx=None):
    c = ''.join(f'<circle cx="{50 + 24 * math.cos(math.radians(k * 72 - 90)):.1f}" cy="{50 + 24 * math.sin(math.radians(k * 72 - 90)):.1f}" r="25"/>' for k in range(5))
    USED.append(src)
    return (f'<svg viewBox="0 0 100 100" aria-hidden="true"><defs><clipPath id="{uid}">{c}<circle cx="50" cy="50" r="28"/></clipPath></defs>'
            f'<image href="{web(src, w)}" {f"x={chr(34)}{dx}{chr(34)} width={chr(34)}150{chr(34)}" if dx is not None else "width=" + chr(34) + "100" + chr(34)} height="100" preserveAspectRatio="xMidYMid slice" clip-path="url(#{uid})"/></svg>')


# ---------- pieces ----------
def pst(photo, bg, ink, pos='50% 30%', line='Nuevo drop', flat=False, top='var(--crema)', ar=''):
    return (f'<div class="pst{" flat" if flat else ""}" style="--b:{bg};--i:{ink};--p:{pos};--t:{top}{ar}"><div class="im">{img(S + photo, 1000)}</div>'
            f'<div class="tp">{LOGO}<span>©2026</span></div><div class="wd">cositas</div>'
            f'<div class="ft"><b>{line}</b><span>Jueves 20 h<u>Buenos Aires</u></span><span>Cosas lindas, raras y chiquitas. Llegan de a tandas y se agotan.<u>cositaslindas.co</u></span></div></div>')


WALL = [('llegó', 'f', '--mostaza', 'el brisa', 'c', '--chicle', 'clic'), ('se agota', 'p', '--lila', 'cuellito', 'f', '--mandarina', 'ya'),
        ('pinzita', 'f', '--chicle', 'nuevo drop', 'h', '--mostaza', 'so'), ('clac', 'c', '--pileta', 'llaverito', 'f', '--lila', 'jueves'),
        ('brisita', 'p', '--mandarina', 'aire lindo', 'f', '--mostaza', 'a'), ('raras', 'f', '--lila', 'chiquitas', 'c', '--chicle', 'lindas'),
        ('veinte', 'h', '--mostaza', 'cositas', 'f', '--pileta', 'cero'), ('llegó', 'c', '--chicle', 'el brisa', 'f', '--mostaza', 'clic'),
        ('se agota', 'f', '--mandarina', 'cuellito', 'p', '--lila', 'ya')]


HEROES = [
    ('pinzita-sombra-portatil-h.jpg', 'sombra portátil,<br>brisa incluida.', 'La pinzita se agarra de la sombrilla, la reposera o el cochecito.', 'cd', 'var(--mostaza)', '60% 40%'),
    ('brisita-oficina-al-reves-h.jpg', 'la oficina,<br>pero al revés.', 'El brisita entra en una mano y aguanta la reunión entera.', '', 'var(--crema)', '50% 50%'),
    ('cuellito-parada-del-60-h.jpg', 'esperando el 60,<br>fresquito.', 'El cuellito se cuelga y te deja las manos libres.', 'cd', 'var(--lila)', '60% 40%'),
    ('llaverito-club-de-los-pines-h.jpg', 'el club<br>de los pines.', 'El llaverito va en la mochila, al lado de tus pines.', 'cd', 'var(--chicle)', '60% 40%'),
    ('cuellito-llamada-absurda-h.jpg', 'atendé,<br>es el verano.', 'El cuellito llega de a tandas, los jueves a las 20, y se agota.', 'sp', 'var(--pileta)', '50% 50%'),
    ('pinzita-cielo-de-tormenta-h.jpg', 'que venga<br>la tormenta.', 'La pinzita gira, se inclina y no afloja.', 'sp', 'var(--tinta)', '50% 50%'),
]


def hero(k, ar='16/9'):
    """a shop header: nav pill, one big 80s photo and the selling text on its free wall"""
    photo, t, p, kind, c, pos = HEROES[k]
    dark = c == 'var(--tinta)'
    return (f'<div class="hh {kind}{" dk" if dark else ""}" style="--ar:{ar};--c:{c};--p:{pos}"><div class="im">{img(S + photo, 1600)}</div>'
            f'<div class="nv">{LOGO}<span class="lk"><u>Drops</u><u>Cositas</u><u>Combos</u><u>Club</u></span><b>Carrito · 2</b></div>'
            f'<div class="tx"><span class="mono">Drop 0{k + 2} · jueves 20 h</span><h4>{t}</h4><p>{p}</p><b class="bt">Ver el drop</b></div></div>')


def wide(kind):
    """horizontal street pieces"""
    if kind == 'metro':
        return (f'<div class="wd3" style="aspect-ratio:1398/386"><div class="im">{img(S + "llaverito-y-sorbete-h.jpg", 1600)}</div>'
                f'<div class="mid">{LOGO}<h4>aire lindo<br>a precio de bazar<sup>©</sup></h4><span class="mono">Nuevo drop · jueves 20 h · cositaslindas.co</span></div>'
                f'<div class="im">{img(S + "correo-aereo-h.jpg", 1600)}</div></div>')
    if kind == 'wallh':
        return (f'<div class="wdf" style="aspect-ratio:1233/444">{img(S + "marca-en-hielo-h.jpg", 2000)}'
                f'<div class="t">{LOGO}<h4>se derrite<br>por vos.</h4><span class="mono">Nuevo drop · jueves 20 h</span></div><div class="st">se<br>agota</div></div>')
    if kind == 'h0':
        return f'<div class="wdp" style="--c:var(--mostaza)"><div class="im">{img(S + "equilibrio-de-tenis-h.jpg", 1600)}</div><div class="ft">{LOGO}<span class="mono">Cosas lindas, raras y chiquitas</span></div></div>'
    if kind == 'h1':
        return (f'<div class="wdp ty"><div class="tp">{LOGO}<span class="mono">©2026</span></div><h4>nuevo drop<br><em>jueves 20 h</em></h4>'
                f'<div class="ft"><span class="mono">Llegan de a tandas</span><span class="mono">cositaslindas.co</span></div>{flor("flor", "var(--chicle)")}</div>')
    return f'<div class="wdp" style="--c:var(--lila)"><div class="im">{img(S + "brisita-cielo-lavanda-h.jpg", 1600)}</div><div class="ft">{LOGO}<span class="mono">Se agotan rápido</span></div></div>'


def shape(k, c):
    return flor('flor', f'var({c})') if k == 'f' else f'<i class="{k}" style="--c:var({c})"></i>'


def wall(flat=True):
    rows = ''.join(f'<div style="--o:{[-4, -22, -9, -30, -2, -17, -26, -12, -20][i]}cqw">{a}{shape(k1, c1)}{b}{shape(k2, c2)}{c}{shape(k1, c2)}{a}</div>'
                   for i, (a, k1, c1, b, k2, c2, c) in enumerate(WALL))
    return f'<div class="pst wall{" flat" if flat else ""}"><div class="tp">{LOGO}</div><div class="rows">{rows}</div></div>'


def billboard():
    return (f'<div class="bb big">{LOGO}<h4>llegó<br>el drop.</h4><span class="mono">Jueves 20 h · se agota rápido · cositaslindas.co</span>'
            f'<div class="st">{flor("sf", "var(--chicle)")}<b>nuevo<br>nuevito</b></div><div class="ph2">{img(S + "cinco-en-el-tablero-h.jpg", 2000)}</div></div>')


def sign():
    f = lambda c: flor("flor", c)
    return f'<div class="sgn">{f("var(--chicle)")}{f("var(--mostaza)")}{LOGO}{f("var(--pileta)")}{f("var(--uva)")}</div>'


def flag():
    return (f'<div class="flag"><div class="t">cosas lindas, <span>raras</span><br><span>y chiquitas.</span> ©2026<small>Llegan de a tandas · Buenos Aires</small></div>'
            f'<div class="pl">cositas{flor("flor", "#17141a")}lindas{flor("flor", "#17141a")}co.</div></div>')


def post_photo(photo, pos='center', chip='', stk='', src=S):
    extra = (f'<span class="chip">{chip}</span>' if chip else '') + (f'<div class="stkr">{flor("", "var(--mostaza)")}<b>{stk}</b></div>' if stk else '')
    return f'<div class="post">{img(src + photo, 900, style=f"--p:{pos}")}{extra}</div>'


def post_type(bg, ink, title, foot='cositaslindas.co', e='var(--lila)', small=False, k=None):
    st = f'--b:{bg};--i:{ink};--e:{e}' + (f';--k:{k}' if k is not None else '')
    return (f'<div class="post" style="{st}"><div class="hd">{LOGO}<span>©2026</span></div><div class="tl{" s" if small else ""}">{title}</div>'
            f'<div class="ft"><span>{foot}</span>{flor("flor", "currentColor")}</div></div>')


def sl(inner, bg='var(--tinta)', ink='var(--crema)', l='Manual de marca', r='Cositas Lindas Co.', cls=''):
    return f'<div class="sl {cls}" style="--b:{bg};--i:{ink}"><div class="h"><span>{l}</span><span>{r}</span></div>{inner}</div>'


def slides():
    P = lambda f, w=700: web(S + f, w)
    for f in ['brisita-estudio-de-unas-h.jpg', 'la-marca-de-los-ruleros-h.jpg', 'brisa-merienda-en-la-cancha-h.jpg', 'cuellito-lila-y-lima-h.jpg', 'llaverito-tetris-h.jpg',
              'pinzita-desayuno-en-la-pileta-h.jpg', 'cinco-de-gala-h.jpg', 'perlas-y-cuellito-h.jpg', 'brisita-pinball-h.jpg', 'cuellito-fichin-h.jpg', 'pinzita-en-el-cubertero-h.jpg']:
        USED.append(S + f)
    sw = lambda c, n, i='var(--tinta)': f'<div style="--c:{c};--i2:{i}">{n}</div>'
    words = lambda rows: '<div class="rowsw">' + ''.join(f'<div style="--o:{o}cqw;--c:var({c})">{a}{flor("flor", f"var({c})")}{b}{flor("flor", f"var({c})")}{a}</div>' for a, b, c, o in rows) + '</div>'
    out = [
        sl('<div class="n">manual<br>de marca</div>', 'var(--lila)', 'var(--tinta)', 'Cositas Lindas Co.', '2026'),
        sl(f'<div class="side"><small>04</small>fotos</div><img class="stk" src="{P("pinzita-en-el-cubertero-h.jpg")}" style="--r:-9deg;--x:-34%" alt="" loading="lazy">'
           f'<img class="stk" src="{P("cuellito-fichin-h.jpg")}" style="--r:5deg;--x:38%;--y:4%" alt="" loading="lazy"><img class="stk" src="{P("brisita-pinball-h.jpg")}" style="--r:-2deg" alt="" loading="lazy">'),
        sl('<div class="q"><small>Qué</small><span>Objetos nuevos con alma vieja, traídos de a tandas.</span></div>'),
        sl(words([('cosas lindas', 'raras', '--mostaza', -6), ('chiquitas', 'que hacen clic', '--chicle', -30)])),
        sl(f'<img class="bg" src="{P("brisita-estudio-de-unas-h.jpg", 900)}" alt="" loading="lazy">', l='05 · La marca en uso'),
        sl('<div class="side"><small>03</small>color</div><div class="grid" style="grid-template-columns:repeat(3,1fr)">' + sw('var(--mostaza)', 'Mostaza') + sw('var(--chicle)', 'Chicle') + sw('var(--pileta)', 'Pileta')
           + sw('var(--pasto)', 'Pasto') + sw('var(--mandarina)', 'Mandarina') + sw('var(--uva)', 'Uva', 'var(--crema)') + '</div>', 'var(--crema)', 'var(--tinta)'),
        sl(f'<div class="n"><small>05</small>la marca<br>en uso</div><img class="half" src="{P("la-marca-de-los-ruleros-h.jpg", 900)}" alt="" loading="lazy">', 'var(--mostaza)', 'var(--tinta)'),
        sl('<div class="side"><small>04</small>fotos</div><div class="grid" style="grid-template-columns:repeat(4,1fr);grid-template-rows:1fr 1fr">'
           + ''.join(f'<img src="{P(f, 400)}" alt="" loading="lazy" style="padding:0">' for f in ['brisa-merienda-en-la-cancha-h.jpg', 'cuellito-lila-y-lima-h.jpg', 'llaverito-tetris-h.jpg', 'pinzita-desayuno-en-la-pileta-h.jpg',
                                                                                                'cinco-de-gala-h.jpg', 'perlas-y-cuellito-h.jpg', 'brisita-pinball-h.jpg', 'cuellito-fichin-h.jpg']) + '</div>'),
        sl('<div class="side"><small>02</small>escala<br>del logo</div><div class="lgs">' + ''.join(f'<span style="font-size:{s}cqw">{LOGO}</span>' for s in [9, 6.4, 4.4, 3, 2, 1.3]) + '</div>'),
        sl('<div class="side"><small>01</small>tipografía</div><div class="abc">AaBbCcDdEeFfGgHhIiJjKkLlMmNnÑñOoPpQqRrSsTtUuVvWwXxYyZz 1234567890 $%&amp;</div>'),
        sl('<div class="lst">' + ''.join(f'<div><small>{i:02d}</small><span>{t}</span></div>' for i, t in enumerate(['El prólogo', 'El logo', 'La tipografía', 'El color', 'Las fotos', 'La marca en uso'])) + '</div>',
           'var(--lila)', 'var(--tinta)'),
        sl(words([('nuevo drop', 'jueves 20 h', '--tinta', -18), ('se agota', 'rápido', '--tinta', -4)]), 'var(--mandarina)', 'var(--tinta)'),
        sl(f'<div class="n"><small>01</small>el logo</div><div class="ctr" style="left:30%">{flor("flor", "var(--mostaza)")}</div>'),
        sl('<div class="fan3">' + pst('brisa-cielo-de-mediodia-v.jpg', 'var(--tinta)', 'var(--crema)', '50% 20%') + pst('cuellito-retrato-con-ruleros-s.jpg', 'var(--chicle)', 'var(--tinta)', '50% 10%')
           + pst('llaverito-peluca-roja-v.jpg', 'var(--mostaza)', 'var(--tinta)', '50% 20%') + '</div>', 'var(--carbon)', l='06 · Afiches'),
        sl(f'<div class="ctr"><div style="position:relative;width:100%;height:100%;overflow:hidden">'
           + ''.join(f'<i style="position:absolute;left:50%;top:50%;width:{d}%;aspect-ratio:1;border-radius:50%;background:var({c});transform:translate(-50%,-50%)"></i>'
                     for d, c in [(120, '--mandarina'), (86, '--lila'), (62, '--gris'), (44, '--mostaza'), (30, '--tinta')])
           + f'<span style="position:absolute;left:50%;top:50%;transform:translate(-50%,-46%);font-size:3.4cqw;color:var(--crema)">{LOGO}</span></div></div>', l='', r=''),
        sl('<div class="dots">' + ''.join(flor('flor', 'var(--tinta)' if (i * 7) % 5 else 'var(--crema)') for i in range(60)) + '</div>', 'var(--lila)', 'var(--tinta)', '02 · La flor'),
        sl(f'<div class="n"><small>02</small>la flor</div><div class="ctr" style="left:36%"><svg viewBox="-6 -6 112 112" style="width:44cqw" class="cons">{cons_inner()}</svg></div>'),
        sl('<div class="q"><small>Tono</small><span>Hablamos como una amiga que te muestra lo que encontró.</span></div>', 'var(--chicle)', 'var(--tinta)'),
    ]
    return ''.join(out)


def cons_inner():
    pts = [(50 + 24 * math.cos(math.radians(k * 72 - 90)), 50 + 24 * math.sin(math.radians(k * 72 - 90))) for k in range(5)]
    g = ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25"/>' for x, y in pts)
    gd = (''.join(f'<circle class="gd" cx="{x:.1f}" cy="{y:.1f}" r="25"/><line class="gd" x1="50" y1="50" x2="{50 + (x - 50) * 2.04:.1f}" y2="{50 + (y - 50) * 2.04:.1f}"/>' for x, y in pts)
          + '<circle class="gd" cx="50" cy="50" r="49"/><circle class="gd" cx="50" cy="50" r="24"/><circle class="gd" cx="50" cy="50" r="28"/>')
    p = ''.join(f'<circle class="pt" cx="{x:.1f}" cy="{y:.1f}" r="1.3"/>' for x, y in pts) + '<circle class="pt" cx="50" cy="50" r="1.3"/>'
    return f'<g class="fl">{g}<circle cx="50" cy="50" r="28"/></g>{gd}{p}'


def big_slide():
    cards = [('var(--mostaza)', 'var(--tinta)', 'Mostaza', '#F2BD1D'), ('var(--chicle)', 'var(--tinta)', 'Chicle', '#EA7FA8'), ('var(--lila)', 'var(--tinta)', 'Lila', '#C9B3E2'),
             ('var(--crema)', 'var(--tinta)', 'Crema', '#FFF3E0'), ('var(--gris)', 'var(--tinta)', 'Gris tibio', '#DDD8D0'), ('#2B272B', 'var(--crema)', 'Carbón', '#1D1A1D')]
    return sl('<div class="txt"><b>03 color<br>en dosis</b>El negro manda. El color entra en piezas chicas: un sello, un precio, una píldora, la franja de un afiche. '
              'Así las fotos, que ya son muy coloridas, tienen dónde descansar.</div><div class="cards">'
              + ''.join(f'<div style="--c:{c};--i2:{i}"><span>{n}</span><small>HEX {h}</small></div>' for c, i, n, h in cards) + '</div><span class="pg">045 / 080</span>',
              l='Cositas Lindas Co.', r='El color · 03', cls='pal2')


def sheet_type():
    pairs = [('el brisa', 'Cosita Nº 1'), ('el brisita', 'Cosita Nº 2'), ('el cuellito', 'Cosita Nº 3'), ('la pinzita', 'Cosita Nº 4'), ('el llaverito', 'Cosita Nº 5'), ('nuevo drop', 'Jueves 20 h')]
    return ('<div class="sheet"><div class="hd"><span>Manual de marca</span><span>Cositas Lindas Co.</span><span>Tipografía © 2026</span></div><h3>Tipografía</h3><h4>Familias</h4>'
            '<div class="two"><div><small>Principal · títulos, precios y botones, siempre en minúsculas</small><div class="fam">League Spartan<span>ExtraBold</span><span>SemiBold</span></div></div>'
            '<div><small>Secundaria · etiquetas chicas, fechas y códigos, en mayúsculas</small><div class="fam m">DM Mono<span>Medium</span></div></div></div>'
            '<h4 style="margin-top:7cqw">Pares</h4><div class="pairs">' + ''.join(f'<div><b>{a}</b><i>{b}</i></div>' for a, b in pairs) + '</div></div>')


def sheet_buttons():
    def col(t, d, rows):
        return f'<div><h4>{t}</h4><p>{d}</p>' + ''.join(f'<div class="bt"><div>{a}</div><div class="dk">{a}</div></div>' for a in rows) + '</div>'
    return ('<div class="sheet"><div class="hd"><span>Manual de marca</span><span>Cositas Lindas Co.</span><span>Botones © 2026</span></div><h3>Botones</h3><div class="btns">'
            + col('Primario', 'Para comprar. Uno por pantalla, siempre píldora.', ['<span>Comprar el Brisa</span>', '<span class="h">Comprar el Brisa</span>', '<span>Carrito <em>2</em></span>', '<span class="off">Sin stock</span>'])
            + col('Secundario', 'Para mirar más. Contorno fino, se llena al pasar.', ['<span class="g">Ver las cositas</span>', '<span class="gh">Ver las cositas</span>', '<span class="g">Elegir color</span>', '<span class="g off">Elegir color</span>'])
            + col('Terciario', 'Texto solo, para avisos y pagos.', ['<span class="t">Llevate 2 con 15% off</span>', '<span class="th">Llevate 2 con 15% off</span>', '<span class="pg">3 cuotas sin interés</span>', '<span class="t off">Avisame</span>'])
            + '</div></div>')


def sheet_colors():
    row = lambda cs: '<div class="sw">' + ''.join(f'<div style="--c:{c}"></div>' for c in cs) + '</div>'
    return ('<div class="sheet"><div class="hd"><span>Manual de marca</span><span>Cositas Lindas Co.</span><span>Color © 2026</span></div><h3>Color</h3>'
            '<h4>Primarios</h4>' + row(['var(--tinta)', 'var(--mostaza)', 'var(--crema)']) + '<h4>Acentos</h4>' + row(['var(--chicle)', 'var(--lila)', 'var(--pileta)'])
            + row(['var(--pasto)', 'var(--mandarina)', 'var(--uva)']) + '<h4>Neutros</h4>' + row(['var(--carbon)', 'var(--gris)', 'var(--durazno)']) + '</div>')


def page():
    n = iter(range(1, 60))
    o = []
    A = o.append
    L = lambda t, r=False: lb(next(n), t, r)
    f_m = flor('fl', 'currentColor')

    # 01 cover
    A(f'<section class="sec k cover"><div class="top">{LOGO}<span class="mono"><b>Marca</b>Cositas Lindas Co.<br>Buenos Aires, Argentina</span>'
      f'<span class="mono"><b>Alcance</b>Identidad · Tienda online<br>Tienda de drops · Campañas<br>Redes · Mails · Packaging</span><span class="mono"><b>Año</b>2026</span></div>'
      f'<h1><span class="a">cosas lindas,</span><span class="a in">raras y chiquitas</span><span>que llegan</span><span class="in">de a tandas.</span></h1>'
      f'<div class="bot"><span class="mono">Identidad de marca y dos tiendas · hecho en Brand Machine</span>{f_m}</div></section>')

    # 02 stage film
    led1 = f'<i>nuevo drop{flor("flor")}algo llega el jueves{flor("flor")}</i>' * 4
    led2 = f'<i>cosas lindas, raras y chiquitas{flor("flor", "var(--chicle)")}</i>' * 4
    A(f'<section class="sec flush stage"><img src="{CA}stage.jpg" alt="Un escenario oscuro: una notebook sobre una columna muestra la tienda de Cositas Lindas Co." loading="eager">'
      f'<div class="led" aria-hidden="true"><div class="r1">{led1}</div><div class="r2">{led2}</div></div>'
      f'<div class="scr">{vid(SO + "tienda-compu.mp4", SO + "tienda-compu.jpg")}</div>'
      f'<span class="cap mono">La tienda, en vivo</span><span class="cap r mono">cositaslindas.co</span></section>')

    # 03 intro + tablet
    A(f'<section class="sec gr intro">{L("Tienda de drops")}<div class="say wrap rv"><p class="big">Una marca de objetos chiquitos con nombre propio. Llegan de a tandas, los jueves a las 20, y se agotan.</p>'
      f'<div class="cols"><p><b>La marca</b>Forma de antes, tecnología de ahora. Un logotipo en minúsculas, una flor de cinco pétalos y nueve colores que acá entran de a poco, sobre negro.</p>'
      f'<p><b>La web</b>Dos tiendas con el mismo ADN. Una para comprar tranquilo. Otra que es un juego: ruleta, raspadita, bingo y una fila para el próximo drop.</p></div></div>'
      f'<div class="rv">{tab(vid(SO + "drop1-desk.mp4", SO + "drop1-desk.jpg"), "min(78vw,1400px)")}</div></section>')

    # 04 screens grid
    scr = ['drop-v001', 'drop-v002', 'index', 'drop-v014', 'drop-v013', 'drop-v022', 'drop-v008', 'drop-v017', 'drop-v021', 'drop-v003', 'drop-v019', 'drop-v015',
           'web-v001', 'drop-v012', 'drop-v018']
    A(f'<section class="sec li">{L("Diseño web · 15 pantallas")}<div class="screens wrap">' + ''.join(f'<div class="rv d{i % 3}">{img(SH + "c-" + p + ".jpg", 1200, "Portada de una de las tiendas")}</div>' for i, p in enumerate(scr))
      + '</div></section>')
    # 04b the big-photo headers, right under the screens
    CAM = ['Foto y tarjeta', 'Mitad y mitad', 'Tríptico', 'Palabra gigante', 'Drop y reservas', 'Slider de drops']
    A(f'<section class="sec cr">{L("Portadas · seis caminos")}<div class="heros wrap">' + ''.join(f'<figure class="cam rv d{i % 2}">{img(SH + f"hc-{i}.jpg", 1600, "Portada de la tienda: " + t.lower())}<figcaption class="mono"><b>Camino 0{i + 1}</b>{t}</figcaption></figure>' for i, t in enumerate(CAM))
      + '</div></section>')
    bw = lambda k, i: f'<div class="bw rv d{i % 2}"><div class="bar"><i></i><i></i><i></i><b>cositaslindas.co</b></div>{hero(k)}</div>'
    A(f'<section class="sec k">{L("Portadas de la tienda · una por drop")}<div class="heros wrap">{bw(0, 0)}{bw(1, 1)}{bw(4, 0)}{bw(3, 1)}</div></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-monitor.jpg" alt="Un monitor en un escritorio oscuro muestra la portada de la tienda: esperando el 60, fresquito" loading="lazy"><span class="cap mono">Portada · drop 04</span><span class="cap r mono">Escritorio</span></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-laptop.jpg" alt="Una notebook sobre un pedestal negro, con fondo mostaza, muestra la portada: que venga la tormenta" loading="lazy"></section>')

    A(f'<section class="sec flush mock"><img src="{CA}m-tablet.jpg" alt="Una tablet sobre fondo lila muestra la portada: sombra portátil, brisa incluida" loading="lazy"><span class="cap mono" style="color:var(--tinta)">Portada · tablet</span></section>')
    # 04c the intro: letters drop, seven bars lift the curtain
    name = ''.join('<span class="sp"></span>' if ch == ' ' else f'<span style="--i:{k}">{ch}</span>' for k, ch in enumerate('Cositas Lindas Co.'))
    BARS = ['var(--mostaza)', 'var(--chicle)', 'var(--pileta)', 'var(--pasto)', 'var(--mandarina)', 'var(--uva)', 'var(--lila)']
    bars = ''.join(f'<i style="--i:{k};--c:{c}"></i>' for k, c in enumerate(BARS))
    A(f'<section class="sec k" style="--b:#4E464C">{L("La intro · así arranca la tienda")}<div class="wrap intro2"><div class="bw rv"><div class="bar"><i></i><i></i><i></i><b>cositaslindas.co</b></div>'
      f'<div class="plo">{img(SH + "c-index.jpg", 1600, "La tienda, apenas termina la intro")}<div class="plk">{flor("fl")}<div class="nm">{name}</div></div><div class="bars">{bars}</div></div></div>'
      f'<p class="mono">01 caen las letras · 02 gira la flor · 03 suben siete barras de color · 04 se levanta el telón</p></div></section>')
    # 04d motion board
    wd = 'lindas' + flor("flor", "var(--mostaza)") + 'raras' + flor("flor", "var(--chicle)") + 'chiquitas' + flor("flor", "var(--pileta)")
    dig = lambda a: '<span class="dg"><i>' + '</i><i>'.join(a) + '</i></span>'
    tiles = [
        ('Intro · barras', 'k', f'<div class="t-bars">{bars}</div>'),
        ('Intro · anillos', 'mandarina', '<div class="t-rings">' + ''.join(f'<i style="--n:{k};--c:{c}"></i>' for k, c in enumerate(['var(--lila)', 'var(--mostaza)', 'var(--chicle)', 'var(--pileta)'])) + '</div>'),
        ('La flor', 'crema', f'<div class="t-flor">{flor("flor")}</div>'),
        ('Letras que caen', 'uva', '<div class="t-let">' + ''.join(f'<span style="--i:{k}">{ch}</span>' for k, ch in enumerate('clac.')) + '</div>'),
        ('Cinta de palabras', 'lila', f'<div class="t-run"><div>{wd}{wd}</div><div class="b">{wd}{wd}</div></div>'),
        ('Cuenta del drop', 'mostaza', f'<div class="t-cnt">{dig(["03"])}<u>:</u>{dig(["08", "07"])}<u>:</u>{dig(["14", "13", "12", "11", "10", "09", "08"])}</div>'),
        ('Aviso de compra', 'pileta', f'<div class="t-toast"><div>{img("media/caras/1.jpg", 120)}<p><b>Sofi de Rosario</b>se llevó un Brisa beige</p></div></div>'),
        ('Quedan pocas', 'chicle', '<div class="t-stock"><b>quedan 4</b><div><i></i></div><span class="mono">de 300 · se agota</span></div>'),
    ]
    A(f'<section class="sec gr">{L("Movimiento · ocho piezas")}<div class="mboard wrap">' + ''.join(f'<figure class="mt rv d{i % 4}"><div class="mq" style="--b:var(--{"tinta" if b == "k" else b})">{h}</div><figcaption class="mono">{i + 1:02d} · {t}</figcaption></figure>' for i, (t, b, h) in enumerate(tiles))
      + '</div></section>')

    # 05 scattered devices (the calm shop)
    A(f'<section class="sec gr">{L("La tienda")}<div class="scatter wrap">'
      f'<div class="a rv">{tab(img(SH + "index-d01.jpg", 1400, "Las cinco cositas, en la tienda"), "min(46vw,820px)")}</div>'
      f'<div class="b rv d1">{ph(img(SH + "web-v001-m00.jpg", 700, "El Brisa en el teléfono"), "min(17vw,300px)")}</div>'
      f'<div class="c rv">{tab(img(SH + "web-producto-d03.jpg", 1400, "Todo sobre el Brisa"), "min(62vw,1100px)")}</div>'
      f'<div class="d rv">{ph(img(SH + "index-m02.jpg", 700, "Armá tu combo"), "min(17vw,300px)")}{ph(img(SH + "index-m04.jpg", 700, "El manifiesto"), "min(17vw,300px)")}</div>'
      f'<div class="e rv d1">{tab(img(SH + "index-d06.jpg", 1400, "Preguntas lindas"), "min(52vw,920px)")}</div></div></section>')

    # 06 drops phones (video)
    A(f'<section class="sec gr">{L("La tienda que es un juego")}<div class="prow up rv">'
      + ''.join(ph(vid(f'{SO}drop{k}-tel.mp4', f'{SO}drop{k}-tel.jpg'), 'clamp(120px,19.5vw,360px)') for k in [5, 2, 1, 12, 20]) + '</div></section>')

    # 07 emblem and wordmark
    A(f'<section class="sec c2">{L("Emblema y logotipo")}<div class="emblem wrap"><div class="rv"><svg viewBox="-12 -12 124 124" class="cons"><rect class="gd" x="-10" y="-10" width="120" height="120" rx="27"/>{cons_inner()}'
      f'<text x="-10" y="-12.6">La flor</text><text x="110" y="-12.6" text-anchor="end">5 pétalos · 72°</text></svg></div>'
      f'<div class="rv d1"><div class="wordm">{LOGO}<i style="top:7cqw"></i><i style="top:9.5cqw"></i><i style="top:15.6cqw"></i><i style="bottom:7cqw"></i>'
      f'<i class="v" style="--x:0"></i><i class="v" style="--x:100%"></i><span class="tg" style="left:0;top:2.6cqw">Altura de mayúscula</span><span class="tg" style="right:0;top:2.6cqw">League Spartan ExtraBold · −0,05 em</span>'
      f'<span class="tg" style="left:0;bottom:2.6cqw">Línea de base</span><span class="tg" style="right:0;bottom:2.6cqw">Par C–o · −0,085 em</span></div></div></div></section>')

    # packaging, right after the logo (owner 2026-12-07: branding mockups higher up)
    A(f'<section class="sec flush mock"><img src="{CA}m-pack.jpg" alt="El packaging: caja negra con papel de seda, tarjeta, cinta, stickers, etiqueta y bolsa de tela con la flor" loading="lazy"><span class="cap mono">Packaging</span></section>')
    # 08 typography
    ring = '<div class="ring3d" aria-hidden="true"><div>' + ''.join(f'<svg viewBox="0 0 100 100">{cons_fl()}</svg>' for _ in range(5)) + '</div></div>'
    rows1 = [('Título', 'League Spartan ExtraBold', 'viento a favor', 'clamp(2.4rem,8vw,9.6rem)', 800), ('Subtítulo', 'League Spartan Bold', 'Se carga como hoy, se siente como los 80.', 'clamp(1.4rem,3.6vw,4.4rem)', 700),
             ('Texto', 'League Spartan Regular', 'Las buscamos por el mundo, las traemos de a tandas y les ponemos nombre. Que el escritorio sea un lugar lindo para estar, que el calor se pase con estilo.', 'clamp(1rem,1.7vw,2rem)', 400)]
    A(f'<section class="sec k type1">{L("Tipografía")}<div class="wrap"><div class="meta mono"><span><b>Familia</b>League Spartan</span><span><b>Uso</b>Títulos, precios, botones</span><span><b>Fundición</b>The League of Moveable Type</span><span><b>Pesos</b>Regular a ExtraBold</span></div>'
      f'<div style="position:relative"><div class="giant rv">League Spartan</div>{ring}<p class="pang rv d1">El veloz murciélago hindú comía feliz cardillo y kiwi. La cigüeña tocaba el saxofón detrás del palenque de paja.</p></div>'
      f'<div class="spec">' + ''.join(f'<div class="row"><span class="mono">{a}</span><span class="mono">{b}</span><p style="font-size:{s};font-weight:{w};{"letter-spacing:-.02em;line-height:1.2" if w == 400 else "text-transform:lowercase" if w == 800 else ""}">{t}</p></div>' for a, b, t, s, w in rows1)
      + '</div></div></section>')
    rows2 = [('Etiqueta', 'DM Mono Medium', 'Cosita Nº 1 · primera tanda', 'clamp(1.4rem,4.6vw,5.6rem)'), ('Dato', 'DM Mono Medium', 'Envío gratis desde $50.000', 'clamp(1.1rem,3vw,3.6rem)'),
             ('Código', 'DM Mono Medium', 'Drop 02 · jueves 20 h · quedan 4', 'clamp(.9rem,1.9vw,2.3rem)')]
    A(f'<section class="sec k type2"><div class="wrap"><div class="side"><div class="mono" style="opacity:.65"><b style="display:block;font-weight:500;opacity:.6;margin-bottom:.4em">Familia</b>DM Mono<br><br>'
      f'<b style="display:block;font-weight:500;opacity:.6;margin-bottom:.4em">Uso</b>Etiquetas, fechas, códigos</div><div class="giant rv">DM Mono</div></div>'
      f'<div class="spec">' + ''.join(f'<div class="row"><span class="mono">{a}</span><span class="mono">{b}</span><p style="font-size:{s}">{t}</p></div>' for a, b, t, s in rows2) + '</div></div></section>')

    # 09 type sheet
    A(f'<section class="sec ye"><div class="wrap rv" style="max-width:1280px">{sheet_type()}</div></section>')

    # 10 palette
    sw = lambda c, i, nm, code, hx, rgb: f'<div class="swc" style="--c:{c};--i:{i}"><b>{nm}<small>{code}</small></b><span>{hx}<br>RGB {rgb}</span></div>'
    A(f'<section class="sec c2">{L("Paleta primaria y secundaria")}<div class="wrap"><div class="pal rv">'
      + sw('var(--mostaza)', 'var(--tinta)', 'Mostaza', 'C — 001', '#F2BD1D', '242, 189, 29') + sw('var(--chicle)', 'var(--tinta)', 'Chicle', 'C — 002', '#EA7FA8', '234, 127, 168')
      + sw('var(--crema)', 'var(--tinta)', 'Crema', 'C — 003', '#FFF3E0', '255, 243, 224') + '</div>'
      f'<div class="rings rv">' + ''.join(f'<i style="--n:{k};--c:var(--{c})"></i>' for k, c in enumerate(['lila', 'mostaza', 'chicle', 'pileta', 'gris'])) + f'<b></b>{LOGO}</div>'
      '<div class="pal s rv">' + sw('var(--lila)', 'var(--tinta)', 'Lila', 'C — 004', '#C9B3E2', '201, 179, 226') + sw('var(--pileta)', 'var(--tinta)', 'Pileta', 'C — 005', '#4C9DCC', '76, 157, 204')
      + sw('var(--pasto)', 'var(--tinta)', 'Pasto', 'C — 006', '#22A84E', '34, 168, 78') + sw('var(--mandarina)', 'var(--tinta)', 'Mandarina', 'C — 007', '#EB7A2F', '235, 122, 47')
      + sw('var(--uva)', 'var(--crema)', 'Uva', 'C — 008', '#7B4ECB', '123, 78, 203') + sw('var(--durazno)', 'var(--tinta)', 'Durazno', 'C — 009', '#D9A08F', '217, 160, 143') + '</div></div></section>')

    # 11 posters rail
    ps = [pst('brisa-cielo-de-mediodia-v.jpg', 'var(--tinta)', 'var(--crema)', '50% 20%'), pst('cuellito-retrato-con-ruleros-s.jpg', 'var(--chicle)', 'var(--tinta)', '50% 10%', 'Se agota'),
          pst('llaverito-peluca-roja-v.jpg', 'var(--mostaza)', 'var(--tinta)', '50% 20%', 'Llegó'), pst('pinzita-barman-de-dia-v.jpg', 'var(--crema)', 'var(--tinta)', '50% 30%', 'Quedan 4'),
          pst('brisita-gafas-espejadas-v.jpg', 'var(--uva)', 'var(--crema)', '50% 30%', 'Jueves')]
    A(f'<section class="sec li">{L("Afiches")}<div class="railbox"><div class="rail">{"".join(ps) * 2}</div></div></section>')

    # 12 guideline slides + 13 big slide
    A(f'<section class="sec gr">{L("Manual de marca")}<div class="slides wrap">{slides()}</div></section>')
    A(f'<section class="sec gr" style="padding-top:0"><div class="bigslide rv">{big_slide()}</div></section>')

    # 14 social
    grid = [post_type('var(--tinta)', 'var(--crema)', 'nuevo drop <em>jueves 20 h</em>', 'Se agota rápido'), post_photo('brisita-la-cartera-tiene-viento-s.jpg', '50% 30%'),
            post_photo('brisa-pronostico-en-el-living-h.jpg', '50% 40%', chip='el brisa · $44.900'),
            post_photo('combo-viajero-s.jpg', '50% 30%', stk='combo<br>viajero'), post_type('var(--lila)', 'var(--tinta)', '“me salvó <em>la siesta”</em>', 'Marta, Banfield', 'rgba(20,17,20,.45)'),
            post_photo('llaverito-bolsito-con-aire-s.jpg'),
            post_photo('pinzita-la-esquina-del-monitor-s.jpg'), post_photo('labios-s.jpg', '50% 60%'), post_type('var(--mostaza)', 'var(--tinta)', '¿se cortó <em>la luz?</em>', 'Las cositas siguen', 'rgba(20,17,20,.45)')]
    A(f'<section class="sec cr">{L("Redes")}<div class="wrap"><div class="soc-txt"><span></span><p class="rv">En redes mostramos las cositas en escenas raras: una abuela tenista, un zapato en bandeja, el logo en la lengua. Foto grande, una línea corta y la flor.</p></div>'
      f'<div class="posts">' + ''.join(f'<div class="rv d{i % 3}">{p}</div>' for i, p in enumerate(grid)) + '</div></div></section>')
    fan = [post_type('var(--tinta)', 'var(--crema)', 'cinco cositas <em>para el verano</em>', k=0), post_photo('equipaje-de-verano-h.jpg', '42% 50%'), post_type('var(--chicle)', 'var(--tinta)', '¿cuál es <em>tu cosita?</em>', e='var(--crema)', k=2),
           post_photo('zapato-en-bandeja-h.jpg', '50% 50%'), post_type('var(--uva)', 'var(--crema)', 'lo próximo <em>lo elegís vos</em>', e='var(--mostaza)', k=4), post_photo('un-postre-con-marca-h.jpg', '60% 50%'),
           post_type('var(--crema)', 'var(--tinta)', 'aire lindo a <em>precio de bazar</em>', e='var(--mandarina)', k=6), post_photo('brisa-tenista-abuela-h.jpg', '30% 40%', chip='el brisa · sin cable')]
    fan = [p.replace('class="post"', f'class="post" style="--k:{i}"', 1) if 'style="--b' not in p.split('>', 1)[0] else p.replace('style="', f'style="--k:{i};', 1) for i, p in enumerate(fan)]
    A(f'<section class="sec ye"><div class="fanbox rv">{"".join(fan)}</div></section>')

    # 15 shapes
    CONS_O = cons_inner().replace('class="fl"', 'class="fl" style="fill:none;stroke:var(--crema);stroke-width:.6"')
    A(f'<section class="sec k">{L("Sistema de formas")}<div class="shapes wrap"><div class="rv">'
      '<div class="rowsh"><div class="mono"><b>[01] Píldora</b><span>Botones, etiquetas y menú flotante<br>Radio: la mitad del alto</span></div><svg viewBox="0 0 120 34"><line class="gd" x1="0" y1="5" x2="120" y2="5"/><line class="gd" x1="0" y1="29" x2="120" y2="29"/><line class="gd" x1="22" y1="0" x2="22" y2="34"/><line class="gd" x1="98" y1="0" x2="98" y2="34"/><rect class="o" x="10" y="5" width="100" height="24" rx="12"/><circle class="pt" cx="22" cy="17" r=".9"/><circle class="pt" cx="98" cy="17" r=".9"/></svg></div>'
      '<div class="rowsh"><div class="mono"><b>[02] Tarjeta</b><span>Bloques de color y fotos<br>Radio: 30 px</span></div><svg viewBox="0 0 120 46"><line class="gd" x1="0" y1="5" x2="120" y2="5"/><line class="gd" x1="0" y1="41" x2="120" y2="41"/><line class="gd" x1="18" y1="0" x2="18" y2="46"/><line class="gd" x1="102" y1="0" x2="102" y2="46"/><rect class="o" x="10" y="5" width="100" height="36" rx="8"/><circle class="gd" cx="18" cy="13" r="8"/><circle class="pt" cx="18" cy="13" r=".9"/><circle class="pt" cx="102" cy="33" r=".9"/></svg></div>'
      f'<div class="rowsh"><div class="mono"><b>[03] Flor</b><span>Sellos, stickers y el monograma<br>Cinco círculos a 72°</span></div><svg viewBox="-40 -4 180 108" class="cons">{CONS_O}</svg></div></div>'
      f'<div class="compo rv d1"><div class="pcard"><div class="tx"><span class="mono">Cosita Nº 1</span>{flor("fl", "currentColor")}<h4>teclas de antes, batería de ahora.</h4></div>'
      f'<div class="im">{img(S + "brisa-peluqueria-de-cinta-s.jpg", 1000, "Una señora con ruleros toma el té junto al Brisa")}<div class="cta"><span>Ver el Brisa</span><i>→</i></div></div></div></div></div></section>')

    # 16 grid system
    cols = lambda k: '<div class="cols" style="--n:%d">%s</div>' % (k, '<i></i>' * k)
    A(f'<section class="sec gr gridsys">{L("Grilla")}<div class="wrap"><div class="tx"><span></span><div class="rv"><p>La tienda se lee sobre 12 columnas en escritorio, 8 en tablet y 4 en el teléfono. Bloques de color pleno, radios grandes y ninguna sombra.</p>'
      '<table><tr><td>Escritorio · 1440 px</td><td>12 columnas<br>Margen 40 px<br>Calle 20 px</td></tr><tr><td>Tablet · 834 px</td><td>8 columnas<br>Margen 24 px<br>Calle 16 px</td></tr><tr><td>Teléfono · 390 px</td><td>4 columnas<br>Margen 14 px<br>Calle 12 px</td></tr></table></div></div>'
      f'<span class="mono gl">Escritorio</span><div class="gframe rv">{img(SH + "web-v001-d03.jpg", 1600, "El Brisa en beige o verde, con la grilla encima")}{cols(12)}</div>'
      f'<div class="gpair"><div><span class="mono">Teléfono</span><div class="gframe rv" style="--pad:3.6%;--gap:3.1%">{img(SH + "grid-tel.jpg", 780, "Las cinco cositas en el teléfono, con la grilla de 4 columnas")}{cols(4)}</div></div>'
      f'<div><span class="mono">Tablet</span><div class="gframe rv d1" style="--pad:2.9%;--gap:1.9%">{img(SH + "grid-tab.jpg", 1600, "Las cinco cositas en tablet, con la grilla de 8 columnas")}{cols(8)}</div></div></div></div></section>')

    # 17 logo scale / formats
    fm = lambda ar, cls, a, b: f'<div class="rv"><div class="fmt {cls}" style="--ar:{ar}"><i></i>{LOGO}</div><div class="mono"><span>{a}</span><span>{b}</span></div></div>'
    A(f'<section class="sec k">{L("El logo en cada formato")}<div class="scale wrap">' + fm('9/16', '', 'Historia', '1080 × 1920') + fm('4/5', 'b', 'Posteo', '1080 × 1350')
      + fm('1/1', 'c', 'Sello', '1080 × 1080') + fm('16/9', 'b', 'Banner', '1920 × 1080') + '</div></section>')

    # 18 numbers
    bars = ''.join(f'<i style="--h:{h}%"></i>' for h in [34, 52, 41, 68, 60, 83, 74, 100, 88, 95])
    dots = ''.join(f'<i{" class=o" if i >= 22 else ""}></i>' for i in range(24))
    pal = ''.join(f'<i style="--k:var(--{c})"></i>' for c in ['mostaza', 'chicle', 'pileta', 'pasto', 'mandarina', 'uva', 'durazno', 'tinta', 'crema'])
    A(f'<section class="sec gr">{L("La fábrica en números")}<div class="nums wrap">'
      f'<div class="num rv" style="--c:var(--mostaza)"><span class="mono">Tiendas de drops</span><b>22</b><p>Veintidós versiones de la tienda que es un juego, cada una con su mecánica.</p><div class="viz dots">{dots}</div><a class="go" href="drop-v001.html">Ver un drop →</a></div>'
      f'<div class="num rv d1" style="--c:var(--lila)"><span class="mono">Fotos de campaña</span><b>107</b><p>Ciento siete fotos en siete tandas, todas con el producto real a la vista.</p><div class="viz">{bars}</div><a class="go" href="instagram-v001.html">Ver las redes →</a></div>'
      f'<div class="num rv d2" style="--c:#DDF3C4"><span class="mono">Colores</span><b>9</b><p>Nueve colores con nombre. Acá entran de a uno, sobre negro, gris y crema.</p><div class="viz pal">{pal}</div><a class="go" href="manual-v001.html">Ver el manual →</a></div></div></section>')

    # 19 design system sheets
    A(f'<section class="sec ye">{L("Sistema de diseño")}<div class="wrap rv" style="max-width:1280px">{sheet_buttons()}</div></section>')
    A(f'<section class="sec gr">{L("Hojas del sistema")}<div class="sheets3 wrap"><div class="rv">{sheet_buttons()}</div><div class="rv d1">{sheet_type()}</div><div class="rv d2">{sheet_colors()}</div></div></section>')

    # 20 photo + card
    A(f'<section class="sec flush pcover" style="background:#c80c17">{img(S + "combo-oficina-h.jpg", 2000, "Cuatro oficinistas ochentosos festejan alrededor de las cositas de la marca")}'
      f'<div class="kcard rv"><h3>aire lindo a <em>precio de bazar©</em></h3>{img(S + "logo-en-la-lengua-v.jpg", 700, "El logo de la marca apoyado en una lengua")}'
      f'<p class="mono">Cositas Lindas Co. · ©2026<br>Cosas lindas, raras y chiquitas</p></div></section>')

    # 21 photo archive (where DROP shows its Figma file)
    th = sorted(f for f in os.listdir(os.path.join(HERE, DR)) if f.endswith('.jpg'))[:24]
    sd = [('Todas las tandas', '107', 0), ('Tanda 01', '26', 1), ('Tanda 02', '19', 0), ('Tanda 03', '14', 0), ('Tanda 04', '17', 0), ('Tanda 05', '61', 0), ('Tanda 06', '49', 0), ('Tanda 07', '42', 0)]
    A(f'<section class="sec li">{L("El archivo de fotos")}<div class="lbx wrap rv"><div class="bar"><i></i><i></i><i></i><b>Cositas Lindas Co. / Fotos / Tanda 01</b><span>24 de 26</span></div>'
      '<div class="sd"><b>Tandas</b>' + ''.join(f'<span{" class=on" if on else ""}>{a}<em style="font-style:normal">{b}</em></span>' for a, b, on in sd)
      + '<b>Productos</b><span>El Brisa</span><span>El Brisita</span><span>El Cuellito</span><span>La Pinzita</span><span>El Llaverito</span></div>'
      '<div class="th">' + ''.join(img(DR + f, 360, cls='sel' if i == 10 else '') for i, f in enumerate(th)) + '</div></div></section>')

    # 22 poster on the wall
    A(f'<section class="sec flush mock"><img src="{CA}m-poster.jpg" alt="Un afiche negro de Cositas Lindas Co. lleno de palabras, colgado en una pared de hormigón" loading="lazy"><span class="cap mono">Afiche · 60 × 80 cm</span></section>')

    # 23 stories row
    A(f'<section class="sec gr">{L("Historias")}<div class="prow rv">' + ''.join(ph(img(SO + f + '.jpg', 700, 'Historia de Instagram'), 'clamp(120px,19.5vw,360px)') for f in ['hist-1-1', 'hist-3-2', 'hist-2-1', 'hist-5-3', 'hist-6-3'])
      + '</div><div class="prow up rv" style="padding-bottom:0">' + ''.join(ph(f'<div class="scroll" style="--vh:73.9%;--t:{t}s">{img(SO + f + ".jpg", 700, "El perfil de Instagram")}</div>', 'clamp(120px,19.5vw,360px)')
                                                                           for f, t in [('feed-2', 30), ('feed-5', 36), ('feed-1', 33), ('feed-6', 38), ('feed-4', 31)]) + '</div></section>')

    # 24 floating components
    it = [
        ('<div class="fcard" style="--x:3%;--y:8%;--c:var(--mostaza);--r:-4deg;--t:8s;width:24cqw"><small>Cosita Nº 1</small>el brisa<b>$44.900<s>$54.900</s></b><span class="cu">3 cuotas sin interés</span></div>'),
        (f'<div class="ftag" style="--x:31%;--y:5%;--c:var(--chicle);--t:10s">{flor("flor", "var(--tinta)")}nuevo nuevito</div>'),
        ('<div class="fcard" style="--x:55%;--y:3%;--c:var(--carbon);--i:var(--crema);--t:11s;--r:3deg;box-shadow:inset 0 0 0 1px rgba(255,243,224,.2)"><small>Próximo drop · jueves 20 h</small><div class="cd"><i>05</i><i>02</i><i>06</i><i>14</i></div></div>'),
        (f'<div class="fstk" style="--x:82%;--y:6%;--s:15cqw;--t:9s">{flor("", "var(--lila)")}<b>se<br>agota</b></div>'),
        (f'<div class="ftoast" style="--x:5%;--y:46%;--t:12s"><img src="media/caras/1.jpg" alt="" loading="lazy"><span><b>Sofi</b> de Rosario se llevó un Brisa beige<small>hace 11 minutos</small></span></div>'),
        (f'<div class="fcard" style="--x:36%;--y:27%;--c:var(--crema);--t:9.5s;width:21cqw">{img(PR + "llaverito-rosa.jpg", 600, "El Llaverito rosa")}el llaverito<b style="font-size:3.4cqw">$9.900</b></div>'),
        ('<div class="fwheel" style="--x:62%;--y:33%"><b>GIRAR</b></div>'),
        (f'<div class="ftag" style="--x:84%;--y:44%;--c:var(--pasto);--i:var(--crema);--t:8.5s;--r:5deg">envío gratis</div>'),
        ('<div class="fcard" style="--x:3%;--y:66%;--c:var(--lila);--t:10.5s;--r:3deg;width:22cqw"><small>Club Cosita</small>10% off en tu<br>primera cosita<div class="bar"><i></i></div></div>'),
        (f'<div class="fpill" style="--x:30%;--y:84%;--t:9s"><img src="{web(PR + "brisita-mano.jpg", 300)}" alt="" loading="lazy">$19.900 <s>$24.900</s><span>Comprar</span></div>'),
        (f'<div class="ftag" style="--x:61%;--y:79%;--c:var(--mostaza);--t:11.5s;--r:-4deg">{flor("flor", "var(--tinta)")}quedan 4</div>'),
        ('<div class="fcard" style="--x:80%;--y:66%;--c:var(--mandarina);--t:8s;--r:-3deg;width:17cqw"><small>Tu lugar en la fila</small><b>#0214</b></div>'),
    ]
    USED.append(PR + 'brisita-mano.jpg')
    MP = [(4, 1), (55, 0), (50, 14), (8, 14), (6, 27), (50, 35), (2, 39), (10, 60), (6, 69), (12, 90), (56, 62), (58, 73)]
    it = [x.replace('style="', f'style="--mx:{mx}%;--my:{my}%;', 1) for x, (mx, my) in zip(it, MP)]
    A(f'<section class="sec k" style="overflow:hidden">{L("Componentes")}<div class="float wrap">{"".join(it)}</div></section>')

    # 25 long page
    A(f'<section class="sec ye" style="--b:#F9E7A8">{L("La página completa")}<div class="longp wrap"><p class="nt"><span class="mono">Inicio</span>Slider que vende, las cinco cositas, los combos y lo que dicen en casa.</p>'
      f'<div class="win rv">{img(SH + "index-d-full.jpg", 1400, "La página de inicio de la tienda, de arriba abajo")}</div>'
      f'<p class="nt r"><span class="mono">7.418 px de alto</span>Un manifiesto que se prende al leerlo, regalos, preguntas y el club.</p></div></section>')

    # 26 banners
    sh = [('ar', 'brisa-servicio-a-la-habitacion-h.jpg'), ('ci', 'brisita-fuera-de-menu-h.jpg'), ('sq', 'cuellito-cielo-rosa-h.jpg'), ('ci', 'llaverito-joyero-h.jpg'), ('pl', 'pinzita-vermut-h.jpg'), ('fl', 'combo-regalo-v.jpg')]
    def shp(k, f, i):
        return f'<div class="sh {k}">{flor_img(S + f, f"bf{i}", 600) if k == "fl" else img(S + f, 600)}</div>'
    tx = '<div class="tx">cositas lindas<span>raras y chiquitas©</span><small><b style="font-weight:500">Cositas Lindas Co.</b><span style="display:inline;color:inherit">©2026 · Bs. As.</span></small></div>'
    def ban(pair, t, b=False, i=0):
        u = f'<div class="u">{shp(*pair[0], i)}{tx}{shp(*pair[1], i + 1)}{tx}</div>'
        return f'<div class="ban{" b" if b else ""}" style="--t:{t}s">{u}{u.replace("bf", "bg")}</div>'
    A(f'<section class="sec k flush" style="overflow:hidden"><div class="bans">{ban(sh[0:2], 56, i=0)}{ban(sh[2:4], 64, True, 2)}{ban(sh[4:6], 52, i=4)}</div></section>')

    # 27 mails
    ML = [('nl-1', 'Llegaron las cositas'), ('nl-2', 'Una cosita por carta'), ('nl-3', 'Reservá enero'), ('nl-4', 'Para regalar, por precio'), ('nl-5', 'Bienvenida al club'), ('nl-6', 'Última llamada')]
    A(f'<section class="sec gr">{L("Mails · seis envíos")}<div class="mails wrap">' + ''.join(f'<figure class="rv d{i % 3}"><div class="ml" style="--t:{34 + i * 3}s">{img(SO + f + ".jpg", 700, "Mail de la marca: " + t.lower())}</div><figcaption class="mono"><b>0{i + 1}</b>{t}</figcaption></figure>' for i, (f, t) in enumerate(ML))
      + '</div></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-phones.jpg" alt="Dos teléfonos sobre fondo rosa muestran dos mails de la marca" loading="lazy"><span class="cap mono" style="color:var(--tinta)">Mails · en el teléfono</span></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-hand.jpg" alt="Una mano con guante rojo sostiene un teléfono con el mail de última llamada" loading="lazy"></section>')

    # 28 street: billboard + posters
    A(f'<section class="sec flush mock"><img src="{CA}m-billboard2.jpg" alt="Un cartel amarillo de Cositas Lindas Co. en una terraza al atardecer: llegó el drop" loading="lazy"><span class="cap mono">Vía pública</span></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-street.jpg" alt="Cuatro afiches de la marca pegados en una pared de ladrillo, de noche" loading="lazy"><span class="cap r mono">Pegatina · 4 afiches</span></section>')

    # 29 packaging
    A(f'<section class="sec flush mock"><img src="{CA}m-metro.jpg" alt="Un cartel largo de la marca en la pared de un andén de subte" loading="lazy"><span class="cap mono">Subte · andén</span><span class="cap r mono">Formato 3,6 : 1</span></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-wallh.jpg" alt="Un cartel horizontal en una medianera, de noche: se derrite por vos" loading="lazy"><span class="cap mono">Medianera</span></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-hoard.jpg" alt="Tres carteles apaisados de la marca sobre un vallado negro" loading="lazy"><span class="cap r mono">Vallado · 3 piezas</span></section>')
    A(f'<section class="sec flush mock"><img src="{CA}m-shop.jpg" alt="La marquesina iluminada de un local con el logo de Cositas Lindas Co." loading="lazy"><span class="cap mono">Marquesina · local</span></section>')

    # 30 flag (closing mockup)
    A(f'<section class="sec flush mock"><img src="{CA}m-flag.jpg" alt="Una bandera negra de raso con la frase cosas lindas, raras y chiquitas" loading="lazy"></section>')

    # closing
    A(f'<section class="sec k closing"><h2>gracias por<span>mirar cositas.</span></h2>'
      '<div class="mono"><b>Seguir mirando</b><a href="index.html">La tienda →</a><a href="drop-v001.html">La tienda de drops →</a><a href="manual-v001.html">El manual de marca →</a><a href="socio-v001.html">La presentación para el socio →</a></div>'
      '<div class="mono"><b>Créditos</b>Marca, tiendas, fotos y piezas: Brand Machine<br>Fotos de producto: proveedor<br>Tipografías: League Spartan, DM Mono</div>'
      f'<div class="end mono"><span>Cositas Lindas Co. · presentación de marca</span><span>Buenos Aires · diciembre 2026</span></div></section>')
    return '\n'.join(o)


def cons_fl():
    pts = [(50 + 24 * math.cos(math.radians(k * 72 - 90)), 50 + 24 * math.sin(math.radians(k * 72 - 90))) for k in range(5)]
    # one outline: union drawn as overlapping circles (fine for a wire ring)
    return '<g>' + ''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="25"/>' for x, y in pts) + '</g>'


def head(title, desc):
    og = 'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/og/caso.jpg?v=1'
    return (f'<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{esc(title)}</title>'
            f'<meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex"><meta property="og:type" content="website"><meta property="og:site_name" content="Cositas Lindas Co.">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{og}"><meta property="og:image:width" content="1200">'
            f'<meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{og}"><meta name="theme-color" content="#141114">'
            f'{FONTS}<link rel="stylesheet" href="site/caso.css?v={V}"></head>\n<body class="cs">\n')


JS = """<script>
(function(){var d=document.documentElement;d.classList.add('js');
var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{rootMargin:'0px 0px -6% 0px'});
document.querySelectorAll('.rv').forEach(function(el){io.observe(el)});
var vo=new IntersectionObserver(function(es){es.forEach(function(e){var v=e.target;if(e.isIntersecting){if(v.preload==='none'){v.preload='auto'}var p=v.play();if(p&&p.catch)p.catch(function(){})}else{v.pause()}})},{rootMargin:'200px 0px'});
document.querySelectorAll('video[data-play]').forEach(function(v){vo.observe(v)});
window.addEventListener('load',function(){var a=[].slice.call(document.querySelectorAll('img[loading=lazy]')),i=0;(function n(){for(var k=0;k<8&&i<a.length;k++,i++){a[i].loading='eager'}if(i<a.length){setTimeout(n,200)}})()});
})();
</script>"""


def art_page():
    """artboards for the mockups, shot by caso_mock.py"""
    AR = ';aspect-ratio:335/441'
    street = [pst('brisa-tenista-abuela-v.jpg', 'var(--tinta)', 'var(--crema)', '50% 58%', flat=True, ar=AR), pst('cuellito-aerobics-lunar-v.jpg', 'var(--mostaza)', 'var(--tinta)', '50% 20%', 'Se agota', True, ar=AR),
              pst('cuellito-baile-en-la-fila-v.jpg', 'var(--chicle)', 'var(--tinta)', '50% 22%', 'Llegó', True, ar=AR), pst('pinzita-paraguas-adentro-v.jpg', 'var(--lila)', 'var(--tinta)', '50% 30%', 'Jueves', True, ar=AR)]
    WALL_A = wall().replace('class="pst wall flat"', 'class="pst wall flat" style="aspect-ratio:635/889"')
    body = (f'<div id="wall" style="width:1270px">{WALL_A}</div>' + ''.join(f'<div id="st{i}" style="width:1005px">{p}</div>' for i, p in enumerate(street))
            + f'<div id="bb" style="width:2588px">{billboard()}</div><div id="flag" style="width:2400px">{flag()}</div>'
            + f'<div id="hm" style="width:1944px">{hero(2, "972/550")}</div><div id="hl" style="width:1672px">{hero(5, "836/498")}</div>'
            + f'<div id="ht" style="width:1900px">{hero(0, "726/477")}</div><div id="sign" style="width:2110px">{sign()}</div>'
            + f'<div id="metro" style="width:2600px">{wide("metro")}</div><div id="wallh" style="width:2466px">{wide("wallh")}</div>'
            + ''.join(f'<div id="h{i}" style="width:1020px">{wide("h" + str(i))}</div>' for i in range(3))
            + f'<div id="lg-cream" style="display:inline-block;padding:20px;font-size:120px;color:#FFF3E0;background:#000">{LOGO}</div>'
            + f'<div id="lg-ink" style="display:inline-block;padding:20px;font-size:120px;color:#141114;background:#fff">{LOGO}</div>'
            + f'<div id="mono-ink" style="display:inline-block;padding:20px;background:#fff;color:#141114;font:500 40px/1.5 var(--m);letter-spacing:.08em;text-transform:uppercase;text-align:center">Cosas lindas,<br>raras y chiquitas<br>©2026 · Buenos Aires</div>'
            + f'<div id="tape" style="display:inline-flex;gap:60px;padding:14px 20px;font-size:64px;color:#141114;background:#fff;align-items:center">{(LOGO + flor("flor", "#141114")) * 3}</div>')
    return (f'<!doctype html><html><head><meta charset="utf-8">{FONTS}<link rel="stylesheet" href="../../../site/caso.css"><style>body{{margin:0;background:#888;display:flex;flex-direction:column;gap:40px;align-items:flex-start}}</style>'
            f'</head><body class="cs" style="background:#888">{body}</body></html>').replace('src="media/', 'src="../../../media/').replace('href="media/', 'href="../../../media/')


if __name__ == '__main__':
    if ART:
        os.makedirs(os.path.join(HERE, CA, 'art'), exist_ok=True)
        open(os.path.join(HERE, CA, 'art', 'art.html'), 'w').write(art_page())
        print('art page written')
    else:
        html = (head('Cositas Lindas Co. · presentación de marca', 'La identidad, las dos tiendas, las campañas y las piezas de Cositas Lindas Co., en una sola presentación.')
                + page() + '\n' + JS + '\n<script src="../../hub/nav.js?v=6" data-min="1" defer></script>\n</body></html>\n')
        # the main, stable link; caso-v001/v002.html are frozen archive copies with their own CSS
        open(os.path.join(HERE, 'presentacion-de-marca.html'), 'w').write(html)
        print('presentacion-de-marca.html', len(html) // 1024, 'KB')
