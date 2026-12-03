"""Cositas Lindas Co. · la feria de drops, option 2 (drop-v002.html, 2026-12-03).
A second, louder take on the drop shop: the hero is a slot machine of real product photos ("tirá la palanca"), the
spin-the-wheel opens as a pop-up on arrival (and from the floating gift button), flash deals with a countdown, a prize bar
that fills as the bag fills, a photo wall with a giant price sticker, the gondola with every cosita, price ladders, a game
zone (wheel, scratch card, surprise box, daily check-in with cositas puntos), reviews with faces and the club.
Everything lives in localStorage: nothing is charged and nothing is sent anywhere.
Data comes from drop_site.py (LINE, CAT, STOCK, STICK, ORDER, REVIEWS) and socio_drops.py (PR, prices).
Look: site/drop2.css + site/drop2.js. Run: python3 brands/cositas-lindas-co/drop_site2.py"""
import json, math, os
from build_site import flor, esc, FONTS, LOGO
from socio_drops import PR, money
from drop_site import LINE, CAT, STICK, STOCK, ORDER, REVIEWS, COL, was, im, stars

HERE = os.path.dirname(os.path.abspath(__file__))
V = '6'  # bump when site/drop2.css or site/drop2.js change
OUT = 'drop-v002.html'
OG = 'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/og/drop.jpg?v=1'
D, P, S, H, Q = 'media/drop/', 'media/socio/p/', 'media/s/', 'media/socio/h/', 'media/productos/'

# the clean square shot of each cosita (product visible, light background where there is one)
PIC = {'brisa': 'media/fotos/color-beige.jpg', 'brisita': Q + 'brisita-beige.jpg', 'cuellito': Q + 'cuellito-trio.jpg',
       'pinzita': Q + 'pinzita-blanco.jpg', 'llaverito': Q + 'llaverito-rosa.jpg', 'espejo': P + 'espejo-3.jpg', 'flip': P + 'flip-1.jpg',
       'teclado': P + 'teclado-1.jpg', 'camara': P + 'camara-1.jpg', 'parlante': P + 'parlante-2.jpg', 'rulos': P + 'rulos-1.jpg',
       'neceser': P + 'neceser-1.jpg', 'incienso': P + 'incienso-1.jpg', 'lavamini': P + 'lavamini-2.jpg', 'medusa': P + 'medusa-2.jpg',
       'nube': P + 'nube-1.jpg', 'hongovidrio': P + 'hongovidrio-1.jpg', 'blind': P + 'blind-1.jpg', 'cubos': P + 'cubos-1.jpg',
       'alfombra': P + 'alfombra-1.jpg'}
TABS = [('all', 'Todo'), ('aire', 'Aire'), ('luz', 'Luz'), ('escritorio', 'Escritorio'), ('tech', 'Tech de antes'), ('pelo', 'Pelo y cartera'),
        ('casa', 'Casa'), ('viaje', 'Viaje'), ('sorpresa', 'Sorpresa')]


def off(p):
    return round((1 - PR[p][2] / was(PR[p][2])) * 100)


def flash(price):  # the lightning price: about a fifth off, ending in 900
    return int(price * 0.8 / 1000) * 1000 + 900 if price >= 9000 else price


def watching(p):  # a steady starting number of people looking (the script makes it breathe)
    return 6 + (sum(map(ord, p)) * 7) % 38


def coin(cls='coin'):
    return f'<span class="{cls}" aria-hidden="true"><i>$</i></span>'


# ---- the slot machine: eight symbols, each a real product photo ---------------------------------------------------
REEL = ['flip', 'lavamini', 'camara', 'espejo', 'llaverito', 'medusa', 'parlante', 'neceser']
REEL_PIC = {'flip': P + 'flip-1.jpg', 'lavamini': P + 'lavamini-2.jpg', 'camara': P + 'camara-1.jpg', 'espejo': P + 'espejo-4.jpg',
            'llaverito': Q + 'llaverito-rosa.jpg', 'medusa': P + 'medusa-2.jpg', 'parlante': P + 'parlante-1.jpg', 'neceser': P + 'neceser-1.jpg'}
COL_A = [S + 'brisita-gafas-espejadas-v.jpg', P + 'espejo-1.jpg', S + 'llaverito-peluca-roja-v.jpg', P + 'nube-1.jpg',
         S + 'cuellito-aerobics-lunar-v.jpg', P + 'lavamini-1.jpg', D + 'siesta.jpg']
COL_B = [S + 'cinco-en-el-cielo-v.jpg', P + 'flip-2.jpg', S + 'pinzita-paraguas-adentro-v.jpg', P + 'hongovidrio-1.jpg',
         S + 'llaverito-joyero-v.jpg', P + 'alfombra-2.jpg', H + 'cabina-v.jpg']
# photo wall: no faces (a price sticker floats over it)
WALL = [[S + 'brisa-cielo-de-mediodia-v.jpg', P + 'espejo-2.jpg', S + 'llaverito-cielo-dorado-v.jpg', P + 'nube-2.jpg', S + 'cinco-de-gala-v.jpg',
         P + 'lavamini-3.jpg', S + 'pinzita-vermut-v.jpg', P + 'flip-3.jpg'],
        [S + 'cuellito-cielo-rosa-v.jpg', P + 'hongovidrio-2.jpg', S + 'llaverito-tetris-v.jpg', P + 'cubos-2.jpg', S + 'un-postre-con-marca-v.jpg',
         P + 'incienso-2.jpg', S + 'pinzita-cielo-de-tormenta-v.jpg', P + 'neceser-2.jpg'],
        [S + 'brisita-cielo-lavanda-v.jpg', P + 'alfombra-1.jpg', S + 'llaverito-y-sorbete-v.jpg', P + 'camara-2.jpg', S + 'pinzita-en-el-cubertero-v.jpg',
         P + 'medusa-1.jpg', S + 'cinco-en-la-vidriera-v.jpg', P + 'rulos-2.jpg']]

FLASH = ['lavamini', 'flip', 'camara', 'espejo', 'medusa', 'brisita']
SOLD = {'lavamini': 86, 'flip': 72, 'camara': 64, 'espejo': 91, 'medusa': 58, 'brisita': 79}

LADDER = [  # label, price cap, photo, position, colour, line
    ('Hasta 10 lucas', 10000, S + 'llaverito-lo-que-sale-del-bolsillo-v.jpg', '50% 55%', 'chicle', 'Para quedar bien sin pedir prestado.'),
    ('Hasta 30 lucas', 30000, S + 'pinzita-desayuno-en-la-pileta-v.jpg', '50% 50%', 'pileta', 'El regalo que parece más caro.'),
    ('Hasta 50 lucas', 50000, S + 'brisa-servicio-a-la-habitacion-v.jpg', '50% 60%', 'mandarina', 'Para alguien que te importa en serio.'),
    ('Sin techo', 10 ** 9, P + 'teclado-2.jpg', '50% 50%', 'uva', 'Por esto no llego a fin de mes.'),
]

# wheel: every slice wins something. prize, kind, value, colour, ink, weight
WHEEL = [('15% OFF', 'pct', 15, 'mostaza', 'tinta', 18), ('Envío gratis', 'ship', 0, 'chicle', 'tinta', 18),
         ('300 puntos', 'coins', 300, 'pileta', 'crema', 16), ('Llaverito de regalo', 'gift', 0, 'pasto', 'crema', 8),
         ('10% OFF', 'pct', 10, 'lila', 'tinta', 20), ('20% OFF', 'pct', 20, 'uva', 'crema', 6),
         ('Caja con moño', 'box', 0, 'mandarina', 'tinta', 10), ('500 puntos', 'coins', 500, 'cielo', 'tinta', 4)]
CHECKIN = [10, 20, 30, 50, 80, 120, 300]
BOXES = [('chicle', 'lavamini'), ('pileta', 'camara'), ('mostaza', 'espejo')]
MILES = [(25000, 'Caja con moño'), (50000, 'Envío gratis'), (80000, 'Llaverito de regalo')]
GOAL = 80000


# ---- page pieces ------------------------------------------------------------------------------------------------
def ann():
    items = ['Ofertas relámpago hasta las 00 h', 'Envío gratis desde $50.000', '3 cuotas sin interés', 'Girá la ruleta: todas las porciones ganan',
             'Cada cosita suma 50 puntos', 'Te contesta una persona por WhatsApp']
    row = ''.join(f'<span>{esc(t)}</span>{flor("af")}' for t in items)
    return f'<div class="ann" role="note"><div class="ann-t">{row}{row}</div></div>'


NAV = [('Relámpago', '#relampago'), ('Góndola', '#gondola'), ('Juegos', '#juegos'), ('Club', '#club')]


def header():
    links = ''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)
    bag = ('<button class="bag" type="button" aria-label="Ver la bolsa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 12H6.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
           '<path d="M9 8V6.5a3 3 0 0 1 6 0V8" fill="none" stroke="currentColor" stroke-width="2"/></svg><b class="bag-n">0</b><span class="bag-c" hidden>%</span></button>')
    return (f'<header class="hd"><div class="hd-in"><a class="lg" href="#top" aria-label="Cositas Lindas Co., arriba">{LOGO}</a>'
            f'<nav class="hd-n" aria-label="Principal">{links}</nav>'
            f'<div class="hd-r"><button class="coins" type="button" aria-label="Tus cositas puntos">{coin()}<b class="coins-n">0</b><span class="coins-l">puntos</span></button>{bag}'
            '<button class="burger" type="button" aria-label="Abrir el menú" aria-expanded="false"><i></i><i></i></button></div>'
            '<span class="hd-bar" aria-hidden="true"><i></i></span></div></header>'
            '<div class="mm" aria-hidden="true"><nav>' + ''.join(f'<a href="{h}" style="--d:{k}">{t}</a>' for k, (t, h) in enumerate(NAV + [('Precios', '#precios'), ('Opiniones', '#opiniones')]))
            + '</nav><div class="mm-b"><a href="https://www.instagram.com/" rel="noopener">Instagram</a><a href="#club">Contacto</a></div></div>')


def reel(k):
    seq = REEL[k * 3:] + REEL[:k * 3]
    cells = ''.join(f'<span class="sym" data-id="{p}">{im(REEL_PIC[p], PR[p][1], eager=True)}</span>' for p in seq * 4)
    return f'<div class="reel" data-k="{k}"><div class="strip" data-order="{",".join(seq)}">{cells}</div></div>'


def marquee_col(pics, cls):
    tiles = ''.join(f'<span class="mq-t">{im(s, "", eager=True)}</span>' for s in pics)
    return f'<div class="mq {cls}" aria-hidden="true"><div class="mq-in">{tiles}{tiles}</div></div>'


def hero():
    bulbs = '<span class="bulbs" aria-hidden="true">' + '<i></i>' * 14 + '</span>'
    row = ''.join(f'<span class="mq-t">{im(s, "", eager=True)}</span>' for s in COL_A + COL_B)
    return (
        '<section class="hero" id="top"><div class="hero-in">'
        '<div class="hero-t">'
        f'<p class="mono kick">{flor("kf")} La feria de cositas<span class="kk"> · premios todos los días</span></p>'
        '<h1><span class="l1">Tirá la</span><span class="l2">palanca<span class="dot">.</span></span>'
        '<span class="hs s-a wob" style="--c:var(--chicle)">-40%</span></h1>'
        '<p class="lede">Cositas lindas, raras y chiquitas. Tirás, ganás puntos y te llevás lo que salga con descuento. '
        'Si salen tres iguales, festejamos todos.</p>'
        '<div class="hero-p"><span class="big-tag wob"><small>todo desde</small><b>$9.900</b></span>'
        '<div class="hero-pp"><span class="cuotas">3 cuotas sin interés</span><span class="transf">10% off por transferencia</span>'
        f'<p class="proof">{stars()} <b>4,9</b> · 2.317 opiniones</p></div></div>'
        '<div class="hero-b"><a class="btn" href="#gondola">Ver las 20 cositas</a><button class="btn ghost open-wheel" type="button">Girar la ruleta</button></div>'
        '</div>'
        '<div class="hero-m">' + marquee_col(COL_A, 'up') +
        '<div class="slot" aria-label="La tragacositas"><span class="hs s-b wob" style="--c:var(--pileta);--i:var(--crema)">3 tiradas<br>gratis</span><div class="slot-top"><p class="slot-name">La tragacositas</p>' + bulbs + '</div>'
        '<div class="reels">' + reel(0) + reel(1) + reel(2) + '<span class="payline" aria-hidden="true"></span></div>'
        '<p class="slot-msg" aria-live="polite">Tres iguales: <b>500 puntos</b>. Dos iguales: <b>100</b>. Ninguna: combo con descuento.</p>'
        '<div class="slot-b"><button class="btn pull" type="button">Tirar<span class="pull-n">· te quedan 3</span></button>'
        '<button class="btn inv slot-add" type="button" hidden>Llevate los tres</button></div>'
        '<span class="lever" aria-hidden="true"><i></i></span></div>'
        + marquee_col(COL_B, 'down') + '</div></div>'
        f'<div class="mq-row" aria-hidden="true"><div class="mq-in">{row}{row}</div></div></section>')


def relampago():
    cards = []
    for p in FLASH:
        name, short, price, _ = PR[p]
        fp = flash(price)
        cards.append(
            f'<article class="fc" data-id="{p}" data-pr="{fp}"><figure>{im(PIC[p], name)}<span class="fc-off">-{round((1 - fp / was(price)) * 100)}%</span></figure>'
            f'<div class="fc-t"><h3>{esc(short)}</h3><p class="fc-pr"><b>{money(fp)}</b><s>{money(was(price))}</s></p>'
            f'<div class="sold"><i style="width:{SOLD[p]}%"></i><span>vendido {SOLD[p]}%</span></div>'
            f'<p class="eye mono"><span class="eye-d"></span><b data-w="{watching(p)}">{watching(p)}</b> mirando ahora</p>'
            '<button class="btn sm add" type="button">Lo quiero</button></div></article>')
    cd = ''.join(f'<span><b data-fl="{u}">00</b><i>{l}</i></span>' for u, l in [('h', 'horas'), ('m', 'min'), ('s', 'seg')])
    return ('<section class="flash" id="relampago"><div class="fl-in"><div class="fl-h"><div><p class="mono">01 · hasta las 00 h</p>'
            '<h2>Ofertas<br>relámpago</h2></div>'
            f'<div class="fl-cd" aria-label="Terminan en"><p class="mono">terminan en</p><div>{cd}</div></div></div>'
            '<div class="fl-g">' + ''.join(cards) + '</div></div></section>')


def premios():
    pins = ''.join(f'<span class="pin-m" style="--x:{m / GOAL * 100:.2f}%" data-m="{m}"><i></i><span class="pin-l"><b>{money(m)}</b><span>{esc(t)}</span></span></span>'
                   for m, t in MILES)
    return ('<section class="prz" aria-label="La barra de premios"><div class="prz-in"><div class="prz-t"><p class="mono">02 · la barra de premios</p>'
            '<h2>Llenás la bolsa,<br>se llena la barra<span class="dot">.</span></h2><p class="prz-s">Cada cosita que sumás empuja la barra. Los premios se ponen solos en la bolsa.</p></div>'
            f'<div class="prz-b"><div class="track"><i class="fill"></i>{pins}</div><p class="prz-msg">Sumá tu primera cosita y empezamos a regalar.</p></div></div></section>')


def wall():
    rows = ''.join(f'<div class="wl-r" style="--d:{k}"><div class="wl-in">' + ''.join(f'<span class="wl-t">{im(s, "", eager=True)}</span>' for s in r) * 2 + '</div></div>'
                   for k, r in enumerate(WALL))
    return ('<section class="wall" aria-label="Veinte cositas">' + rows +
            f'<div class="wl-s wob"><span>{flor("wl-f")}</span><em>Todo<br>desde<br><b>$9.900</b></em></div></section>')


def gondola():
    cards = []
    for p in ORDER:
        name, short, price, _ = PR[p]
        s = STICK.get(p)
        stk = STOCK[p]
        out = stk == 0
        bar = ('' if out else f'<span class="stk"><i style="width:{max(8, min(100, stk * 3))}%"></i></span>'
               f'<span class="mono stk-l">{"quedan " + str(stk) if stk < 12 else "hay stock"} · <b data-w="{watching(p)}">{watching(p)}</b> mirando</span>')
        cards.append(
            f'<article class="gp{" out" if out else ""}" id="p-{p}" data-cat="{CAT[p]}" data-id="{p}" data-pr="{price}"><figure>{im(PIC[p], name)}'
            + (f'<span class="sk wob" style="--c:var(--{s[1]});--i:var(--{"crema" if s[1] in ("tinta", "uva", "pileta") else "tinta"})">{esc(s[0])}</span>' if s else '')
            + f'</figure><div class="gp-t"><h3>{esc(short)}</h3><p class="gp-l">{esc(LINE[p])}</p>'
            f'<p class="pr"><b>{money(price)}</b><s>{money(was(price))}</s><span class="off">-{off(p)}%</span></p>{bar}'
            f'<button class="btn sm add" type="button"{" disabled" if out else ""}>{"Vuelve en abril" if out else "Sumar a la bolsa"}</button></div></article>')
    tabs = ''.join(f'<button class="tab{" on" if k == "all" else ""}" data-f="{k}" type="button">{esc(n)}</button>' for k, n in TABS)
    return ('<section class="gond" id="gondola"><div class="sec-h"><p class="mono">03 · la góndola</p>'
            '<h2>Veinte cositas,<br>cero aburridas<span class="dot">.</span></h2><p class="sec-s">Precios de verdad, stock de verdad. '
            'Cada cosita que sumás a la bolsa te da 50 puntos. Lo que dice "quedan 4" es porque quedan 4.</p></div>'
            f'<div class="tabs" role="tablist" aria-label="Filtrar">{tabs}</div><p class="g-note mono" hidden></p><div class="g-grid">' + ''.join(cards) + '</div></section>')


def cnt(cap):
    n = sum(1 for p in ORDER if PR[p][2] <= cap and STOCK[p])
    return f'{n} cosita' + ('' if n == 1 else 's')


def precios():
    cards = ''.join(
        f'<a class="ld" href="#gondola" data-max="{cap}" style="--c:var(--{c})"><figure>{im(src, lab, pos=pos)}'
        f'<span class="ld-s wob" style="--r:{(-1) ** k * 5}deg">{esc(lab)}</span></figure>'
        f'<span class="ld-t"><b>{esc(line)}</b><span class="mono">{cnt(cap)} →</span></span></a>'
        for k, (lab, cap, src, pos, c, line) in enumerate(LADDER))
    return ('<section class="ladder" id="precios"><div class="sec-h"><p class="mono">04 · precios que dan risa</p>'
            '<h2>¿Cuánta plata<br>tenés hoy?</h2><p class="sec-s">Elegí el techo y te mostramos lo que entra. Sin juzgar.</p></div>'
            f'<div class="ld-g">{cards}</div></section>')


def wheel_svg():
    n = len(WHEEL)
    segs, labels = [], []
    for k, (t, kind, v, c, ink, w) in enumerate(WHEEL):
        a0, a1 = math.radians(k * 360 / n - 90), math.radians((k + 1) * 360 / n - 90)
        x0, y0, x1, y1 = 100 + 96 * math.cos(a0), 100 + 96 * math.sin(a0), 100 + 96 * math.cos(a1), 100 + 96 * math.sin(a1)
        segs.append(f'<path d="M100 100 L{x0:.2f} {y0:.2f} A96 96 0 0 1 {x1:.2f} {y1:.2f}Z" fill="{COL[c]}"/>')
        mid = k * 360 / n + 180 / n
        words = t.split(' ')
        if len(words) == 3:
            words = [words[0], ' '.join(words[1:])]
        tsp = ''.join(f'<tspan x="0" dy="{0 if j == 0 else 10.5}">{esc(w)}</tspan>' for j, w in enumerate(words))
        labels.append(f'<g transform="rotate({mid:.1f} 100 100) translate(100 {34 - 5 * (len(words) - 1)})"><text fill="{COL[ink]}" text-anchor="middle">{tsp}</text></g>')
    dots = ''.join(f'<circle cx="{100 + 99 * math.cos(math.radians(k * 22.5)):.2f}" cy="{100 + 99 * math.sin(math.radians(k * 22.5)):.2f}" r="2.4" class="wd"/>' for k in range(16))
    return ('<svg class="wh" viewBox="-4 -4 208 208" aria-hidden="true"><circle cx="100" cy="100" r="103" fill="#141114"/><g class="wh-g">' + ''.join(segs) + ''.join(labels)
            + '</g>' + dots + '</svg>')


def wheel_modal():
    return ('<div class="wm" id="ruleta" role="dialog" aria-modal="true" aria-labelledby="wm-h" hidden><div class="wm-b">'
            '<button class="x wm-x" type="button" aria-label="Cerrar">×</button>'
            '<div class="wm-t"><p class="mono">bienvenida a la feria</p><h2 id="wm-h">Girá y<br>ganá seguro</h2>'
            '<p class="wm-s">Todas las porciones tienen premio. Una vuelta por persona.</p></div>'
            f'<div class="wm-w"><div class="wheel">{wheel_svg()}<span class="wpin" aria-hidden="true"></span>'
            '<button class="spin" type="button">Girar</button></div></div>'
            '<div class="cpn" hidden><div class="cpn-in"><p class="mono">te ganaste</p><p class="cpn-p"></p><p class="cpn-c mono"></p>'
            '<p class="cpn-e mono">vence en <b class="cpn-t">23:59:59</b></p></div>'
            '<button class="btn stick" type="button">Pegarlo en la bolsa</button></div>'
            '<button class="lnk wm-no" type="button">Ahora no, gracias</button></div></div>')


def juegos():
    days = ''.join(f'<button class="ck-d" type="button" data-k="{k}" disabled><span class="mono">día {k + 1}</span>{coin("coin sm")}<b>+{v}</b></button>'
                   for k, v in enumerate(CHECKIN))
    boxes = ''.join(f'<button class="bx" type="button" data-k="{k}" style="--c:var(--{c})"><span class="bx-f"><b>?</b><span class="mono">caja {k + 1}</span></span>'
                    f'<span class="bx-b">{im(PIC[p], PR[p][1])}<span class="bx-l"><b>{esc(PR[p][1])}</b><i>-30%</i></span></span></button>'
                    for k, (c, p) in enumerate(BOXES))
    return ('<section class="games" id="juegos"><div class="sec-h"><p class="mono">05 · zona de juegos</p>'
            '<h2>Jugá, juntá<br>puntos, gastalos<span class="dot">.</span></h2>'
            f'<p class="sec-s">Cada punto es un peso de descuento en la bolsa. Tenés <b class="coins-n">0</b> puntos, o sea <b class="coins-pesos">$0</b>.</p></div>'
            '<div class="gm-g">'
            '<article class="gm gm-ck" style="--c:var(--mostaza)"><div class="gm-h"><p class="mono">todos los días</p><h3>Pasá a saludar</h3>'
            '<p>Entrás, tocás, cobrás. Siete días seguidos y el séptimo vale 300.</p></div>'
            f'<div class="ck">{days}</div><p class="gm-msg mono ck-msg" aria-live="polite"></p></article>'
            '<article class="gm gm-sc" style="--c:var(--chicle)"><div class="gm-h"><p class="mono">una por día</p><h3>La raspadita</h3>'
            '<p>Raspá con el dedo o el mouse. Abajo siempre hay algo.</p></div>'
            '<div class="sc"><div class="sc-prize"><p class="mono">te tocó</p><b class="sc-p">200 puntos</b></div><canvas class="sc-c" aria-label="Raspadita: raspá para descubrir el premio"></canvas></div>'
            '<p class="gm-msg mono sc-msg" aria-live="polite"></p></article>'
            '<article class="gm gm-bx" style="--c:var(--lila)"><div class="gm-h"><p class="mono">abrí una sola</p><h3>La caja sorpresa</h3>'
            '<p>Tres cajas, una cosita con 30% adentro de cada una. Elegís una, y no hay vuelta atrás.</p></div>'
            f'<div class="bxs">{boxes}</div><div class="bx-r"><p class="gm-msg mono bx-msg" aria-live="polite"></p><button class="btn sm bx-add" type="button" hidden>Sumarla con 30%</button></div></article>'
            '<article class="gm gm-wh" style="--c:var(--tinta);--i:var(--crema)"><div class="gm-h"><p class="mono">la de siempre</p><h3>La ruleta</h3>'
            '<p>Ocho porciones, ocho premios. El cupón se pega solo en la bolsa.</p></div>'
            f'<div class="gm-whw">{im(S + "cinco-en-el-fichin-h.jpg", "Las cinco cositas que soplan, en el fichín", pos="50% 60%")}</div>'
            '<div class="gm-whb"><p class="gm-msg mono wh-msg"></p><button class="btn inv open-wheel" type="button">Girar la ruleta</button></div></article>'
            '</div></section>')


def billboard():
    return ('<section class="bill" aria-label="Pero espere, hay más"><div class="bill-in">'
            f'<figure class="bill-ph">{im(H + "verano-h.jpg", "El Brisa bajo el neón, con una cereza y un helado")}</figure>'
            '<div class="bill-t"><p class="mono">06 · un mensaje de nosotros</p><h2>Pero espere,<br>hay más<span class="dot">.</span></h2>'
            '<ul><li><b>Llevate 2</b> y la segunda va con 15%</li><li><b>Desde $25.000</b> caja con moño, gratis</li>'
            '<li><b>Desde $50.000</b> envío gratis a todo el país</li><li><b>Desde $80.000</b> un llaverito de regalo</li></ul>'
            '<a class="btn" href="#gondola">Lo quiero ya</a></div></div></section>')


def reviews():
    cards = ''.join(
        f'<figure class="rv"><span class="rv-p">{im(PIC[p], PR[p][0])}</span><blockquote>“{esc(t)}”</blockquote>'
        f'<figcaption>{im(f"media/caras/{k + 1}.jpg", n, "face")}<span><b>{esc(n)}</b><i>{esc(w)} · compró {esc(PR[p][1].lower())}</i></span>{stars()}</figcaption></figure>'
        for k, (n, w, p, t) in enumerate(REVIEWS))
    return ('<section class="revs" id="opiniones"><div class="sec-h"><p class="mono">07 · lo que dicen</p><h2>4,9 de 5<span class="dot">.</span></h2>'
            '<p class="sec-s">El 0,1 que falta fue el correo. Ya hablamos con él.</p></div>'
            f'<div class="rv-g">{cards}</div></section>')


def club():
    return ('<section class="club" id="club"><div class="club-in"><div class="club-t"><p class="mono">08 · el club cosita</p>'
            '<h2>300 puntos<br>por entrar<span class="dot">.</span></h2>'
            '<ul><li>Te avisamos de cada drop 24 h antes</li><li>Doble puntos los jueves</li><li>Una cosita de regalo en tu cumple</li></ul>'
            '<form class="club-f" novalidate><label for="cl-w" class="sr">Tu WhatsApp o tu mail</label><div class="fld"><input id="cl-w" type="text" placeholder="Tu WhatsApp o tu mail" autocomplete="email">'
            '<button class="btn" type="submit">Quiero entrar</button></div><p class="club-ok mono" hidden></p></form></div>'
            f'<figure class="club-ph">{im(H + "motel-h.jpg", "El llaverito bajo el neón del club")}</figure></div></section>')


OW = ' class="open-wheel"'


def footer():
    cols = [('Tienda', [('Relámpago', '#relampago'), ('Góndola', '#gondola'), ('Precios', '#precios')]),
            ('Jugar', [('Ruleta', '#ruleta'), ('Raspadita', '#juegos'), ('Caja sorpresa', '#juegos'), ('Pasá a saludar', '#juegos')]),
            ('Ayuda', [('Envíos y cambios', '#club'), ('WhatsApp', '#club'), ('Instagram', 'https://www.instagram.com/')])]
    c = ''.join(f'<div><p class="mono">{t}</p>' + ''.join(f'<a href="{h}"{OW if h == "#ruleta" else ""}>{esc(x)}</a>' for x, h in ls) + '</div>' for t, ls in cols)
    return (f'<footer class="ft"><div class="ft-c">{c}<div class="ft-pay"><p class="mono">Pagás como quieras</p><span class="cuotas">3 cuotas sin interés</span>'
            '<span class="transf">10% off por transferencia</span></div></div>'
            f'<p class="ft-w" aria-label="Cositas Lindas Co.">{LOGO}</p>'
            '<p class="ft-s mono">Cositas Lindas Co. · Buenos Aires · drops todos los jueves</p></footer>')


def floating():
    return ('<button class="gift" type="button" aria-label="Abrir la ruleta de premios"><span class="gift-w">' + flor('gift-f') + '</span><b>Ruleta</b></button>'
            '<a class="wa" href="#club" aria-label="Escribinos por WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.2 20.8l4.5-1.2A8.8 8.8 0 1 0 12 3.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 8.5c0 3.5 2.8 6.5 6.5 6.5l.9-1.7-1.9-.9-.9.8c-1.1-.5-2.1-1.5-2.6-2.6l.8-.9-.9-1.9z" fill="currentColor"/></svg></a>'
            '<div class="toast" aria-live="polite"><img alt="" class="face"><p><b></b><span></span></p></div>'
            + wheel_modal() +
            '<aside class="drawer" aria-label="Tu bolsa" hidden><div class="dr-b"><div class="dr-h"><h2>Tu bolsa</h2><button class="x dr-x" type="button" aria-label="Cerrar">×</button></div>'
            '<div class="dr-prog"><div class="track sm"><i class="fill"></i></div><p class="mono dr-pm"></p></div>'
            '<ul class="dr-l"></ul><p class="dr-e">Vacía. Como la góndola el jueves a las 20:09.</p>'
            '<div class="dr-cp" hidden><span class="dr-cpt"></span><button class="lnk dr-cpx" type="button">sacar</button></div>'
            '<div class="dr-f"><label class="dr-pts"><input type="checkbox" class="dr-use"> <span>Usar mis <b class="coins-n">0</b> puntos</span></label>'
            '<dl class="dr-sum"></dl><a class="btn" href="#club">Pedir por WhatsApp</a><button class="lnk dr-clear" type="button">Vaciar</button></div></div></aside>'
            '<div class="fx" aria-hidden="true"></div>')


def page():
    data = {'p': {p: {'n': PR[p][1], 'name': PR[p][0], 'price': PR[p][2], 'img': PIC[p], 'line': LINE[p]} for p in PR},
            'w': [{'t': t, 'k': kind, 'v': v, 'wt': w} for t, kind, v, c, ink, w in WHEEL],
            'reel': REEL, 'ck': CHECKIN, 'box': [p for c, p in BOXES], 'miles': MILES, 'goal': GOAL,
            'toasts': [['Caro', 'Palermo', 'lavamini'], ['Juli', 'Rosario', 'espejo'], ['Meli', 'Caballito', 'flip'], ['Sofi', 'La Plata', 'brisita'],
                       ['Tomi', 'Córdoba', 'llaverito'], ['Flor', 'Mendoza', 'medusa'], ['Agus', 'Mar del Plata', 'camara'], ['Lu', 'Tigre', 'nube']]}
    title = 'Cositas Lindas Co. · la feria de drops'
    desc = 'Cositas lindas, raras y chiquitas con premios todos los días: la tragacositas, la ruleta, la raspadita, ofertas relámpago y cositas puntos.'
    head = ('<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex"><meta name="theme-color" content="#F2BD1D">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{OG}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            f'{FONTS}<link href="https://fonts.googleapis.com/css2?family=Jost:wght@600;800;900&display=swap" rel="stylesheet">'
            f'<link rel="stylesheet" href="site/drop2.css?v={V}"></head>\n<body class="d2">\n')
    body = (ann() + header() + '<main>' + hero() + relampago() + premios() + wall() + gondola() + precios() + juegos() + billboard()
            + reviews() + club() + '</main>' + footer() + floating())
    tail = (f'\n<script id="d2-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>'
            f'\n<script src="site/drop2.js?v={V}" defer></script>'
            '\n<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')
    return head + body + tail


if __name__ == '__main__':
    with open(os.path.join(HERE, OUT), 'w') as f:
        f.write(page())
    print('wrote', OUT)
