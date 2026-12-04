"""Cositas Lindas Co. · la feria de drops: the gamified shops (drop-v002.html … drop-v012.html, 2026-12-03).
v002 is the first one ("la tienda que es un juego": the tragacositas slot machine on a wall of photos). v003–v012 are
the same full shop (wheel pop-up on arrival, cositas puntos, bag drawer with coupon, games) with a different header from
the header library, a different game in the hero, a different palette and a different section order (VARIANTS).
Owner's rules for all of them (2026-12-03): nothing wobbles or moves on its own (no idle wiggle, no tilt, hovers change
colour only), products always clearly seen, flat backgrounds, the header logo is the wordmark alone.
Everything lives in localStorage (one key prefix per page): nothing is charged and nothing is sent anywhere.
Data comes from drop_site.py (LINE, CAT, STOCK, STICK, ORDER, REVIEWS) and socio_drops.py (PR, prices).
Look: site/drop2.css + site/drop2.js. Run: python3 brands/cositas-lindas-co/drop_site2.py (writes every variant)."""
import json, math, os
from build_site import flor, esc, FONTS, LOGO
from socio_drops import PR, money
from drop_site import LINE, CAT, STICK, STOCK, ORDER, REVIEWS, COL, was, im, stars

HERE = os.path.dirname(os.path.abspath(__file__))
V = '20'  # bump when site/drop2.css or site/drop2.js change
OG = 'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/og/drop.jpg?v=1'
D, P, S, H, Q = 'media/drop/', 'media/socio/p/', 'media/s/', 'media/socio/h/', 'media/productos/'
DARK = ('tinta', 'uva', 'pileta', 'pasto')

# the clean square shot of each cosita (product visible, light background where there is one)
PIC = {'brisa': 'media/fotos/color-beige.jpg', 'brisita': Q + 'brisita-beige.jpg', 'cuellito': Q + 'cuellito-trio.jpg',
       'pinzita': Q + 'pinzita-blanco.jpg', 'llaverito': Q + 'llaverito-rosa.jpg', 'espejo': P + 'espejo-3.jpg', 'flip': P + 'flip-1.jpg',
       'teclado': P + 'teclado-1.jpg', 'camara': P + 'camara-1.jpg', 'parlante': P + 'parlante-2.jpg', 'rulos': P + 'rulos-1.jpg',
       'neceser': P + 'neceser-1.jpg', 'incienso': P + 'incienso-1.jpg', 'lavamini': P + 'lavamini-2.jpg', 'medusa': P + 'medusa-2.jpg',
       'nube': P + 'nube-1.jpg', 'hongovidrio': P + 'hongovidrio-1.jpg', 'blind': P + 'blind-1.jpg', 'cubos': P + 'cubos-1.jpg',
       'alfombra': P + 'alfombra-1.jpg'}
TABS = [('all', 'Todo'), ('aire', 'Aire'), ('luz', 'Luz'), ('escritorio', 'Escritorio'), ('tech', 'Tech de antes'), ('pelo', 'Pelo y cartera'),
        ('casa', 'Casa'), ('viaje', 'Viaje'), ('sorpresa', 'Sorpresa')]
XSVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 6l12 12M18 6L6 18" fill="none" stroke="currentColor" stroke-width="2.4" '
        'stroke-linecap="round"/></svg>')


def off(p):
    return round((1 - PR[p][2] / was(PR[p][2])) * 100)


def flash(price):  # the lightning price: about a fifth off, ending in 900
    return int(price * 0.8 / 1000) * 1000 + 900 if price >= 9000 else price


def pct(price, p):  # a discounted price rounded to the hundred
    return int(round(price * (100 - p) / 100 / 100.0)) * 100


def watching(p):  # a steady starting number of people looking
    return 6 + (sum(map(ord, p)) * 7) % 38


def coin(cls='coin'):
    return f'<span class="{cls}" aria-hidden="true"><i>$</i></span>'


class Num:  # section numbers follow each variant's order ("01 ·", "02 ·" …)
    n = 0

    @classmethod
    def next(cls):
        cls.n += 1
        return f'{cls.n:02d}'


# ---- data shared by every variant ---------------------------------------------------------------------------------
REEL = ['flip', 'lavamini', 'camara', 'espejo', 'llaverito', 'medusa', 'parlante', 'neceser']
REEL_PIC = {'flip': P + 'flip-1.jpg', 'lavamini': P + 'lavamini-2.jpg', 'camara': P + 'camara-1.jpg', 'espejo': P + 'espejo-4.jpg',
            'llaverito': Q + 'llaverito-rosa.jpg', 'medusa': P + 'medusa-2.jpg', 'parlante': P + 'parlante-1.jpg', 'neceser': P + 'neceser-1.jpg'}
# v002: the wall behind the slot machine (static, no faces near the machine's middle)
HWALL = [S + 'cinco-en-la-vidriera-v.jpg', P + 'espejo-1.jpg', S + 'llaverito-joyero-v.jpg', P + 'nube-1.jpg',
         P + 'lavamini-1.jpg', S + 'cinco-en-el-cielo-v.jpg', P + 'flip-2.jpg', P + 'hongovidrio-1.jpg',
         S + 'marca-en-hielo-v.jpg', P + 'alfombra-2.jpg', S + 'zapato-en-bandeja-v.jpg', P + 'camara-2.jpg']  # no faces: the machine sits on top
WALL = [[S + 'brisa-cielo-de-mediodia-v.jpg', P + 'espejo-2.jpg', S + 'llaverito-cielo-dorado-v.jpg', P + 'nube-2.jpg', S + 'cinco-de-gala-v.jpg',
         P + 'lavamini-3.jpg', S + 'pinzita-vermut-v.jpg', P + 'flip-3.jpg'],
        [S + 'cuellito-cielo-rosa-v.jpg', P + 'hongovidrio-2.jpg', S + 'llaverito-tetris-v.jpg', P + 'cubos-2.jpg', S + 'un-postre-con-marca-v.jpg',
         P + 'incienso-2.jpg', S + 'pinzita-cielo-de-tormenta-v.jpg', P + 'neceser-2.jpg'],
        [S + 'brisita-cielo-lavanda-v.jpg', P + 'alfombra-1.jpg', S + 'llaverito-y-sorbete-v.jpg', P + 'camara-2.jpg', S + 'pinzita-en-el-cubertero-v.jpg',
         P + 'medusa-1.jpg', S + 'cinco-en-la-vidriera-v.jpg', P + 'rulos-2.jpg']]

FLASH = ['lavamini', 'flip', 'camara', 'espejo', 'medusa', 'brisita']
SOLD = {'lavamini': 86, 'flip': 72, 'camara': 64, 'espejo': 91, 'medusa': 58, 'brisita': 79, 'nube': 67, 'parlante': 74, 'teclado': 81}

LADDER = [  # label, price cap, photo, position, colour, line
    ('Hasta 10 lucas', 10000, S + 'llaverito-lo-que-sale-del-bolsillo-v.jpg', '50% 55%', 'chicle', 'Para quedar bien sin pedir prestado.'),
    ('Hasta 30 lucas', 30000, S + 'pinzita-desayuno-en-la-pileta-v.jpg', '50% 50%', 'pileta', 'El regalo que parece más caro.'),
    ('Hasta 50 lucas', 50000, S + 'brisa-servicio-a-la-habitacion-v.jpg', '50% 60%', 'mandarina', 'Para alguien que te importa en serio.'),
    ('Sin techo', 10 ** 9, S + 'cinco-en-el-tablero-v.jpg', '50% 62%', 'uva', 'Por esto no llego a fin de mes.'),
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
LOT = ['flip', 'lavamini', 'camara', 'espejo', 'medusa', 'nube', 'parlante', 'rulos', 'neceser']


# ---- shared bits of every hero --------------------------------------------------------------------------------------
def pay(center=False):
    return (f'<div class="hero-pp{" c" if center else ""}"><span class="cuotas">3 cuotas sin interés</span><span class="transf">10% off por transferencia</span>'
            f'<p class="proof">{stars()} <b>4,9</b> · 2.317 opiniones</p></div>')


def tag(small='todo desde', big='$9.900', cls=''):
    return f'<span class="big-tag{(" " + cls) if cls else ""}"><small>{small}</small><b>{big}</b></span>'


def btns(a=('Ver las 20 cositas', '#gondola'), wheel=True):
    return (f'<div class="hero-b"><a class="btn" href="{a[1]}">{a[0]}</a>'
            + ('<button class="btn ghost open-wheel" type="button">Girar la ruleta</button>' if wheel else '') + '</div>')


def kick(t, extra=''):
    return f'<p class="mono kick">{flor("kf")} {t}' + (f'<span class="kk"> · {extra}</span>' if extra else '') + '</p>'


def title(l1, l2, cls=''):
    return f'<h1 class="ht{(" " + cls) if cls else ""}"><span class="l1">{l1}</span><span class="l2">{l2}<span class="dot">.</span></span></h1>'


# ---- heroes ------------------------------------------------------------------------------------------------------
def reel(k):
    seq = REEL[k * 3:] + REEL[:k * 3]
    cells = ''.join(f'<span class="sym" data-id="{p}">{im(REEL_PIC[p], PR[p][1], eager=True)}</span>' for p in seq * 4)
    return f'<div class="reel" data-k="{k}"><div class="strip" data-order="{",".join(seq)}">{cells}</div></div>'


def hero_slot(v):
    bulbs = '<span class="bulbs" aria-hidden="true">' + '<i></i>' * 14 + '</span>'
    wall = ''.join(f'<span class="hw-t">{im(s, "", eager=True)}</span>' for s in HWALL)
    return (
        '<div class="hero-in">'
        '<div class="hero-t">' + kick('La feria de cositas', 'premios todos los días') +
        '<h1 class="ht"><span class="l1">Tirá la</span><span class="l2">palanca<span class="dot">.</span></span></h1>'
        '<p class="lede">Cositas lindas, raras y chiquitas. Tirás, ganás puntos y te llevás lo que salga con descuento. '
        'Si salen tres iguales, festejamos todos.</p>'
        f'<div class="hero-p">{tag()}{pay()}</div>{btns()}</div>'
        f'<div class="hero-m"><div class="hw" aria-hidden="true">{wall}</div>'
        '<div class="slot" aria-label="La tragacositas"><span class="hs s-b">3 tiradas gratis</span><div class="slot-top"><p class="slot-name">La tragacositas</p>' + bulbs + '</div>'
        '<div class="reels">' + reel(0) + reel(1) + reel(2) + '<span class="payline" aria-hidden="true"></span></div>'
        '<p class="slot-msg" aria-live="polite">Tres iguales: <b>500 puntos</b>. Dos iguales: <b>100</b>. Ninguna: combo con descuento.</p>'
        '<div class="slot-b"><button class="btn pull" type="button">Tirar<span class="pull-n">· te quedan 3</span></button>'
        '<button class="btn inv slot-add" type="button" hidden>Llevate los tres</button></div>'
        '<span class="lever" aria-hidden="true"><i></i></span></div></div></div>')


def hero_scratch(v):  # header "panel partido": colour panel with the price, the big scratch card on a campaign photo
    return (
        '<div class="hero-in split">'
        '<div class="hero-t">' + kick('Raspá y ganá', 'una por día') + title('Raspá', 'y ganá', 'xl') +
        '<p class="lede">Abajo de la pintura hay un descuento de verdad para hoy. Raspá con el dedo o el mouse y se pega solo en tu bolsa.</p>'
        f'<div class="hero-p">{tag("todo desde", "$9.900")}{pay()}</div>{btns()}</div>'
        '<div class="hsc sc-x" data-g="hsc">'
        f'<div class="hsc-ph">{im(S + "pinzita-batalla-de-mesa-h.jpg", "La pinzita en una batalla de damas", pos="40% 50%", eager=True)}</div>'
        '<div class="sc-prize hsc-p"><p class="mono">te tocó</p><b class="sc-p"></b><p class="sc-l mono"></p></div>'
        '<canvas class="sc-c" aria-label="Raspadita gigante: raspá para descubrir el premio"></canvas>'
        '<p class="hsc-m mono sc-msg" aria-live="polite"></p></div></div>')


CLAW = ['lavamini', 'medusa', 'nube', 'camara', 'parlante', 'espejo', 'hongovidrio', 'flip', 'neceser', 'rulos']


def hero_claw(v):  # header "tríptico": text column, the claw machine, a vertical campaign photo
    pos = [(8, 6), (24, 2), (40, 7), (56, 3), (72, 6), (88, 2), (16, 24), (34, 22), (60, 23), (80, 25)]
    toys = ''.join(f'<span class="toy" data-id="{p}" style="--x:{x}%;--y:{y}%">{im(PIC[p], PR[p][1], eager=True)}</span>' for p, (x, y) in zip(CLAW, pos))
    return (
        '<div class="hero-in tri">'
        '<div class="hero-t">' + kick('La grúa de cositas', 'tres intentos por día') + title('Agarrá', 'la tuya', 'lg') +
        '<p class="lede">Mové la grúa, bajala y lo que agarres te lo llevás con 25% menos. Si se resbala, ganás puntos igual.</p>'
        f'<div class="hero-p">{tag()}{pay()}</div>{btns()}</div>'
        '<div class="claw" data-g="claw"><div class="cl-top"><p class="slot-name">La grúa</p><p class="mono cl-n">te quedan 3</p></div>'
        f'<div class="cl-box"><span class="cl-arm" style="--x:50%"><i class="cl-rope"></i><span class="cl-hook"><i></i><i></i></span></span>'
        f'<div class="cl-pile">{toys}</div></div>'
        '<div class="cl-ctrl"><button class="btn sm inv cl-l" type="button" aria-label="Mover a la izquierda">◀</button>'
        '<button class="btn cl-go" type="button">Bajar la grúa</button>'
        '<button class="btn sm inv cl-r" type="button" aria-label="Mover a la derecha">▶</button></div>'
        '<p class="cl-msg" aria-live="polite">Movela con las flechas y bajala arriba de lo que quieras.</p>'
        '<button class="btn sm inv cl-add" type="button" hidden>Sumarla con 25%</button></div>'
        f'<figure class="tri-ph">{im(S + "cuellito-fichin-v.jpg", "El cuellito al lado del fichín", pos="50% 50%", eager=True)}</figure></div>')


BINGO = ['flip', 'lavamini', 'camara', 'espejo', 'medusa', 'nube', 'parlante', 'rulos', 'neceser', 'brisita', 'llaverito', 'cuellito',
         'teclado', 'hongovidrio', 'cubos', 'incienso']


def hero_bingo(v):  # header "palabra gigante": the giant word, the bingo card, the ball
    cells = ''.join(f'<button class="bg-c" type="button" data-id="{p}" disabled>{im(PIC[p], PR[p][1], eager=True)}<span>{esc(PR[p][1])}</span></button>' for p in BINGO)
    return (
        '<div class="hero-in bingo">'
        '<div class="bg-word"><p class="mono kick c">' + flor('kf') + ' Bingo de cositas · todos los días</p><h1 class="giant" data-fit>Bingo<span class="dot">.</span></h1></div>'
        f'<div class="bg-card" data-g="bingo"><div class="bg-hd"><span>B</span><span>I</span><span>N</span><span>G</span></div><div class="bg-grid">{cells}</div></div>'
        '<div class="bg-side"><div class="ball"><span class="ball-n">?</span><span class="ball-l mono">sacá la primera</span></div>'
        '<p class="bg-msg" aria-live="polite">Doce bolillas por día. Línea completa: <b>20% OFF</b> y 300 puntos.</p>'
        '<button class="btn bg-go" type="button">Sacar bolilla</button><p class="mono bg-left"></p>'
        f'<div class="bg-sell">{tag()}{pay()}</div>{btns(wheel=False)}</div></div>')


MEMO = ['lavamini', 'flip', 'medusa', 'camara', 'espejo', 'nube']


def hero_memory(v):  # header "bento de drop": the drop panel on the left, the memory cards in a bento
    cards = ''.join(f'<button class="mc" type="button" data-id="{p}" aria-label="Carta"><span class="mc-b">{flor("mc-fl")}</span>'
                    f'<span class="mc-f">{im(PIC[p], PR[p][1], eager=True)}</span></button>' for p in MEMO * 2)
    return (
        '<div class="hero-in bento">'
        '<div class="bento-l">' + kick('Memoria de cositas') + title('Encontrá', 'los pares', 'md') +
        '<p class="lede">Seis pares de cositas. Dalos vuelta de a dos. En diez movimientos o menos te ganás 300 puntos.</p>'
        '<div class="mm-st"><span><b class="mm-mv">0</b><i>movimientos</i></span><span><b class="mm-pr">0/6</b><i>pares</i></span>'
        '<span><b>300</b><i>puntos</i></span></div>'
        '<div class="mm-in"><p class="mono">en juego</p><div>' + ''.join(f'<span>{im(PIC[p], PR[p][1], eager=True)}<b>{esc(PR[p][1])}</b></span>' for p in MEMO) + '</div></div>'
        f'<div class="hero-p">{tag()}{pay()}</div>{btns()}</div>'
        f'<div class="memo" data-g="memo">{cards}</div>'
        '<p class="mm-msg mono" aria-live="polite">Tocá dos cartas.</p></div>')


HBOX = [('chicle', 'medusa', 35), ('mostaza', 'flip', 25), ('lila', 'hongovidrio', 30)]


def hero_box(v):  # header "foto y tarjeta": a full campaign photo, the cream card with three gift boxes on the free side
    boxes = ''.join(f'<button class="bx" type="button" data-k="{k}" data-id="{p}" data-off="{o}" style="--c:var(--{c})"><span class="bx-f"><span class="rib"></span><b>?</b></span>'
                    f'<span class="bx-b">{im(PIC[p], PR[p][1], eager=True)}<span class="bx-l"><b>{esc(PR[p][1])}</b><i>-{o}%</i></span></span></button>'
                    for k, (c, p, o) in enumerate(HBOX))
    return (
        '<div class="hero-in photo">'
        f'<figure class="hp-ph">{im(S + "brisa-cielo-de-mediodia-h.jpg", "El Brisa en una columna, en el cielo", pos="30% 50%", eager=True)}</figure>'
        '<div class="hp-card">' + kick('Abrí la cajita', 'una por día') + title('¿Qué hay', 'adentro?', 'md') +
        '<p class="lede">Tres cajitas, una cosita con descuento en cada una. Elegís una y no hay vuelta atrás.</p>'
        f'<div class="bxs hbx" data-g="hbox">{boxes}</div><div class="bx-r"><p class="gm-msg mono bx-msg" aria-live="polite"></p>'
        '<button class="btn sm bx-add" type="button" hidden>Sumarla</button></div>'
        f'<div class="hero-p row">{tag()}{pay()}</div></div></div>')


HDEALS = ['nube', 'parlante', 'teclado']


def hero_count(v):  # header "cuenta regresiva": the full photo and a black bar with the clock and the deals
    deals = ''.join(
        f'<article class="cb-d" data-id="{p}" data-pr="{flash(PR[p][2])}">{im(PIC[p], PR[p][1], eager=True)}<div><b>{esc(PR[p][1])}</b>'
        f'<p class="cb-pr"><em>{money(flash(PR[p][2]))}</em><s>{money(was(PR[p][2]))}</s></p>'
        f'<span class="sold"><i style="width:{SOLD[p]}%"></i><span>vendido {SOLD[p]}%</span></span></div>'
        '<button class="btn sm add" type="button">Lo quiero</button></article>' for p in HDEALS)
    cd = ''.join(f'<span><b data-fl="{u}">00</b><i>{l}</i></span>' for u, l in [('h', 'horas'), ('m', 'min'), ('s', 'seg')])
    return (
        '<div class="hero-in count">'
        f'<figure class="hp-ph">{im(S + "brisa-tablero-gigante-h.jpg", "El Brisa en un tablero gigante", pos="50% 45%", eager=True)}</figure>'
        '<div class="cb-card">' + kick('Relámpago', 'hasta las 00 h') + title('Corré', 'que vuela', 'md') +
        f'<p class="lede">Tres precios que se terminan a la medianoche. Lo que dice vendido es lo que se vendió.</p>{pay()}</div>'
        f'<div class="cb-bar" data-g="count"><div class="cb-cd"><p class="mono">termina en</p><div class="fl-cd">{cd}</div></div><div class="cb-ds">{deals}</div></div></div>')


GUESS = ['lavamini', 'camara', 'medusa', 'flip', 'teclado', 'hongovidrio', 'parlante']
SHELF = ['nube', 'incienso', 'rulos', 'neceser', 'cubos']


def hero_guess(v):  # header "góndola": the sign, the guess-the-price game, the shelf
    shelf = ''.join(f'<div class="g3-c">{im(PIC[p], PR[p][1], eager=True)}<b>{esc(PR[p][1])}</b><em>{money(PR[p][2])}</em></div>' for p in SHELF)
    return (
        '<div class="hero-in gondh">'
        '<div class="g3-s"><p class="mono">el precio justo · uno por día</p><h1>¿Cuánto cuesta<span class="dot">?</span></h1>'
        '<p>Adiviná el precio. Si le pegás cerca, te lo llevás con hasta 25% menos.</p></div>'
        '<div class="gs" data-g="guess"><figure class="gs-ph"><img alt="" src="" decoding="async"><figcaption class="gs-n"></figcaption></figure>'
        '<div class="gs-t"><p class="mono">tu precio</p><output class="gs-v">$30.000</output>'
        '<input class="gs-r" type="range" min="5000" max="100000" step="1000" value="30000" aria-label="Tu precio">'
        '<div class="gs-s mono"><span>$5.000</span><span>$100.000</span></div>'
        '<button class="btn gs-go" type="button">Ese es mi precio</button><p class="gs-msg" aria-live="polite"></p>'
        '<button class="btn inv sm gs-add" type="button" hidden>Sumarla</button></div></div>'
        f'<div class="g3-r"><p class="mono">en la góndola, con precio</p><div class="g3-row">{shelf}</div>{pay()}{btns(("Ver las 20 cositas", "#gondola"))}</div></div>')


PLINKO = [('50 puntos', 'coins', 50), ('10% OFF', 'pct', 10), ('150 puntos', 'coins', 150), ('25% OFF', 'pct', 25),
          ('150 puntos', 'coins', 150), ('Envío gratis', 'ship', 0), ('50 puntos', 'coins', 50)]


def hero_plinko(v):  # header "sticker de precio": the photo with the title on the free sky, the price flower, the plinko board
    pegs = ''.join(f'<i style="--x:{((c + .5) / 7 if r % 2 == 0 else c / 7) * 100:.2f}%;--y:{(r + .7) / 7.2 * 100:.2f}%"></i>'
                   for r in range(6) for c in (range(7) if r % 2 == 0 else range(1, 7)))
    slots = ''.join(f'<span class="pk-s{" hi" if k == 3 else ""}">{esc(t)}</span>' for k, (t, kd, vv) in enumerate(PLINKO))
    return (
        '<div class="hero-in plk"><div class="pk-l">'
        '<div class="pk-t">' + kick('Plinko cosita', 'tres por día') + title('Soltá', 'la bolita', 'md') +
        '<p class="lede">Cae, rebota y donde para, ganás: puntos, envío gratis o hasta 25% menos.</p>' + btns() + '</div>'
        f'<div class="pk-ph">{im(S + "cuellito-cielo-rosa-h.jpg", "El cuellito en un cielo rosa", pos="50% 8%", eager=True)}'
        f'<span class="pk-st">{flor("pk-f")}<span><small>todo desde</small><b>$9.900</b></span></span></div></div>'
        f'<div class="plinko" data-g="plinko"><div class="pk-hd"><p class="slot-name">Plinko cosita</p><p class="mono pk-n">te quedan 3</p></div>'
        f'<div class="pk-b"><div class="pk-pegs">{pegs}</div><span class="pk-ball" aria-hidden="true"></span><div class="pk-slots">{slots}</div></div>'
        '<p class="pk-msg" aria-live="polite">Tocá soltar. La bolita elige sola.</p><button class="btn pk-go" type="button">Soltar</button>'
        f'{pay(True)}</div></div>')


GROUP = 'brisita'
GSTEP = [0, 10, 15, 25]


def hero_group(v):  # header "polaroids", but straight: the yellow card with the group price, three photo cards
    p = GROUP
    steps = ''.join(f'<li data-n="{n}"><span>{"sola" if n == 0 else ("con " + str(n) + " amiga" + ("s" if n > 1 else ""))}</span><b>{money(pct(PR[p][2], o))}</b></li>'
                    for n, o in enumerate(GSTEP))
    pols = ''.join(f'<figure class="pol">{im(S + f, alt, pos=pos, eager=True)}<figcaption>{t}</figcaption></figure>' for f, pos, alt, t in [
        ('brisita-fuera-de-menu-v.jpg', '50% 55%', 'La brisita fuera de menú', 'para la cena'),
        ('brisita-estudio-de-unas-v.jpg', '50% 50%', 'La brisita en el estudio de uñas', 'para secar las uñas'),
        ('brisita-siesta-de-escritorio-v.jpg', '50% 50%', 'La brisita en la siesta de escritorio', 'para la siesta')])
    return (
        '<div class="hero-in group">'
        '<div class="gr-card" data-g="group">' + kick('Compra en grupo', 'la brisita') + title('Sumá amigas,', 'baja el precio', 'md') +
        f'<p class="lede">Sola, la brisita sale {money(PR[p][2])}. Cada amiga que sumás la baja. Con tres, 25% menos para todas.</p>'
        f'<ol class="gr-st">{steps}</ol>'
        '<form class="gr-f" novalidate><label class="sr" for="gr-n">El nombre de tu amiga</label><div class="fld"><input id="gr-n" type="text" placeholder="El nombre de tu amiga" maxlength="18">'
        '<button class="btn" type="submit">Sumarla</button></div></form><div class="gr-fr" aria-live="polite"></div>'
        f'<div class="gr-b"><button class="btn gr-buy" type="button" data-id="{p}">Comprar a {money(PR[p][2])}</button><button class="btn ghost gr-copy" type="button">Copiar el link</button></div>'
        f'{pay()}</div><div class="pols">{pols}</div></div>')


BOTTLE = ['flip', 'lavamini', 'camara', 'espejo', 'medusa', 'nube', 'parlante', 'llaverito']


def hero_bottle(v):  # header "la ruleta en el header": the pinball photo on the left, the bottle game on the purple panel
    ring = ''.join(f'<span class="bt-i" data-id="{p}" style="--a:{k * 45}deg">{im(PIC[p], PR[p][1], eager=True)}</span>' for k, p in enumerate(BOTTLE))
    bottle = ('<svg class="bt-b" viewBox="0 0 40 120" aria-hidden="true"><path d="M15 4h10v22c0 6 9 10 9 22v62a6 6 0 0 1-6 6H12a6 6 0 0 1-6-6V48c0-12 9-16 9-22z" '
              'fill="var(--pasto)" stroke="var(--tinta)" stroke-width="3"/><rect x="13" y="0" width="14" height="9" rx="3" fill="var(--chicle)" stroke="var(--tinta)" stroke-width="3"/></svg>')
    return (
        '<div class="hero-in bottle">'
        f'<figure class="hp-ph">{im(S + "brisita-pinball-h.jpg", "La brisita en un pinball", pos="55% 50%", eager=True)}</figure>'
        '<div class="bt-pan">' + kick('La botellita', 'dos vueltas por día') + title('Girá', 'la botella', 'md') +
        '<p class="lede">Donde apunta, 20% menos. Así de simple.</p>'
        f'<div class="bt" data-g="bottle"><div class="bt-ring">{ring}</div><button class="bt-spin" type="button" aria-label="Girar la botella">{bottle}</button></div>'
        '<p class="bt-msg" aria-live="polite">Tocá la botella.</p><button class="btn inv sm bt-add" type="button" hidden>Sumarla con 20%</button>'
        f'{pay(True)}</div></div>')


HEROES = {'slot': hero_slot, 'scratch': hero_scratch, 'claw': hero_claw, 'bingo': hero_bingo, 'memory': hero_memory, 'box': hero_box,
          'count': hero_count, 'guess': hero_guess, 'plinko': hero_plinko, 'group': hero_group, 'bottle': hero_bottle}


def hero(v):
    return f'<section class="hero h-{v["hero"]}" id="top">{HEROES[v["hero"]](v)}</section>'


# ---- page pieces ------------------------------------------------------------------------------------------------
def ann():
    items = ['Ofertas relámpago hasta las 00 h', 'Envío gratis desde $50.000', '3 cuotas sin interés', 'Girá la ruleta: todas las porciones ganan',
             'Cada cosita suma 50 puntos', 'Te contesta una persona por WhatsApp']
    row = ''.join(f'<span>{esc(t)}</span>{flor("af")}' for t in items)
    return f'<div class="ann" role="note"><div class="ann-t">{row}{row}</div></div>'


NAV = [('Relámpago', '#relampago'), ('Góndola', '#gondola'), ('Juegos', '#juegos'), ('Club', '#club')]


IDS = {'flash': '#relampago', 'gond': '#gondola', 'juegos': '#juegos', 'club': '#club', 'precios': '#precios', 'revs': '#opiniones'}


def has(v, h):  # every in-page link must land on a section this variant has
    return not h.startswith('#') or h in ('#top', '#ruleta') or h in [IDS.get(k) for k in v['order']]


def header(v):  # the wordmark alone (owner 2026-12-03: no flower next to it)
    links = ''.join(f'<a href="{h}">{t}</a>' for t, h in NAV if has(v, h))
    bag = ('<button class="bag" type="button" aria-label="Ver la bolsa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 12H6.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
           '<path d="M9 8V6.5a3 3 0 0 1 6 0V8" fill="none" stroke="currentColor" stroke-width="2"/></svg><b class="bag-n">0</b><span class="bag-c" hidden>%</span></button>')
    return (f'<header class="hd"><div class="hd-in"><a class="lg" href="#top" aria-label="Cositas Lindas Co., arriba">{LOGO}</a>'
            f'<nav class="hd-n" aria-label="Principal">{links}</nav>'
            f'<div class="hd-r"><button class="coins" type="button" aria-label="Tus cositas puntos"><b class="coins-n">0</b><span class="coins-l">puntos</span></button>{bag}'
            '<button class="burger" type="button" aria-label="Abrir el menú" aria-expanded="false"><i></i><i></i></button></div>'
            '<span class="hd-bar" aria-hidden="true"><i></i></span></div></header>'
            '<div class="mm" aria-hidden="true"><nav>' + ''.join(f'<a href="{h}" style="--d:{k}">{t}</a>' for k, (t, h) in enumerate([x for x in NAV + [('Precios', '#precios'), ('Opiniones', '#opiniones')] if has(v, x[1])]))
            + '</nav><div class="mm-b"><a href="https://www.instagram.com/" rel="noopener">Instagram</a><a href="#club">Contacto</a></div></div>')


def relampago(v):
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
    return (f'<section class="flash" id="relampago"><div class="fl-in"><div class="fl-h"><div><p class="mono">{Num.next()} · hasta las 00 h</p>'
            '<h2>Ofertas<br>relámpago</h2></div>'
            f'<div class="fl-cd" aria-label="Terminan en"><p class="mono">terminan en</p><div>{cd}</div></div></div>'
            '<div class="fl-g">' + ''.join(cards) + '</div></div></section>')


def premios(v):
    pins = ''.join(f'<span class="pin-m" style="--x:{m / GOAL * 100:.2f}%" data-m="{m}"><i></i><span class="pin-l"><b>{money(m)}</b><span>{esc(t)}</span></span></span>'
                   for m, t in MILES)
    return (f'<section class="prz" aria-label="La barra de premios"><div class="prz-in"><div class="prz-t"><p class="mono">{Num.next()} · la barra de premios</p>'
            '<h2>Llenás la bolsa,<br>se llena la barra<span class="dot">.</span></h2><p class="prz-s">Cada cosita que sumás empuja la barra. Los premios se ponen solos en la bolsa.</p></div>'
            f'<div class="prz-b"><div class="track"><i class="fill"></i>{pins}</div><p class="prz-msg">Sumá tu primera cosita y empezamos a regalar.</p></div></div></section>')


def wall(v):
    rows = ''.join(f'<div class="wl-r" style="--d:{k}"><div class="wl-in">' + ''.join(f'<span class="wl-t">{im(s, "")}</span>' for s in r) * 2 + '</div></div>'
                   for k, r in enumerate(WALL))
    return ('<section class="wall" aria-label="Veinte cositas">' + rows +
            f'<div class="wl-s"><span>{flor("wl-f")}</span><em>Todo<br>desde<br><b>$9.900</b></em></div></section>')


def gondola(v):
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
            + (f'<span class="sk" style="--c:var(--{s[1]});--i:var(--{"crema" if s[1] in DARK else "tinta"})">{esc(s[0])}</span>' if s else '')
            + f'</figure><div class="gp-t"><h3>{esc(short)}</h3><p class="gp-l">{esc(LINE[p])}</p>'
            f'<p class="pr"><b>{money(price)}</b><s>{money(was(price))}</s><span class="off">-{off(p)}%</span></p>{bar}'
            f'<button class="btn sm add" type="button"{" disabled" if out else ""}>{"Vuelve en abril" if out else "Sumar a la bolsa"}</button></div></article>')
    tabs = ''.join(f'<button class="tab{" on" if k == "all" else ""}" data-f="{k}" type="button">{esc(n)}</button>' for k, n in TABS)
    return (f'<section class="gond" id="gondola"><div class="sec-h"><p class="mono">{Num.next()} · la góndola</p>'
            '<h2>Veinte cositas,<br>cero aburridas<span class="dot">.</span></h2><p class="sec-s">Precios de verdad, stock de verdad. '
            'Cada cosita que sumás a la bolsa te da 50 puntos. Lo que dice "quedan 4" es porque quedan 4.</p></div>'
            f'<div class="tabs" role="tablist" aria-label="Filtrar">{tabs}</div><p class="g-note mono" hidden></p><div class="g-grid">' + ''.join(cards) + '</div></section>')


def cnt(cap):
    n = sum(1 for p in ORDER if PR[p][2] <= cap and STOCK[p])
    return f'{n} cosita' + ('' if n == 1 else 's')


def precios(v):
    cards = ''.join(
        f'<a class="ld" href="#gondola" data-max="{cap}" style="--c:var(--{c})"><figure>{im(src, lab, pos=pos)}'
        f'<span class="ld-s">{esc(lab)}</span></figure>'
        f'<span class="ld-t"><b>{esc(line)}</b><span class="mono">{cnt(cap)} →</span></span></a>'
        for lab, cap, src, pos, c, line in LADDER)
    return (f'<section class="ladder" id="precios"><div class="sec-h"><p class="mono">{Num.next()} · precios que dan risa</p>'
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
            f'<button class="x wm-x" type="button" aria-label="Cerrar">{XSVG}</button>'
            '<div class="wm-t"><p class="mono">bienvenida a la feria</p><h2 id="wm-h">Girá y<br>ganá seguro</h2>'
            '<p class="wm-s">Todas las porciones tienen premio. Una vuelta por persona.</p></div>'
            f'<div class="wm-w"><div class="wheel">{wheel_svg()}<span class="wpin" aria-hidden="true"></span>'
            '<button class="spin" type="button">Girar</button></div></div>'
            '<div class="cpn" hidden><div class="cpn-in"><p class="mono">te ganaste</p><p class="cpn-p"></p><p class="cpn-c mono"></p>'
            '<p class="cpn-e mono">vence en <b class="cpn-t">23:59:59</b></p></div>'
            '<button class="btn stick" type="button">Pegarlo en la bolsa</button></div>'
            '<button class="lnk wm-no" type="button">Ahora no, gracias</button></div></div>')


# the game zone: each variant picks its own cards (never the game its hero already plays)
def g_ck(v):
    days = ''.join(f'<button class="ck-d" type="button" data-k="{k}" disabled><span class="mono">día {k + 1}</span>{coin("coin sm")}<b>+{x}</b></button>'
                   for k, x in enumerate(CHECKIN))
    return ('<article class="gm gm-ck" style="--c:var(--mostaza)"><div class="gm-h"><p class="mono">todos los días</p><h3>Pasá a saludar</h3>'
            '<p>Entrás, tocás, cobrás. Siete días seguidos y el séptimo vale 300.</p></div>'
            f'<div class="ck">{days}</div><p class="gm-msg mono ck-msg" aria-live="polite"></p></article>')


def g_sc(v):
    return ('<article class="gm gm-sc" style="--c:var(--chicle)"><div class="gm-h"><p class="mono">una por día</p><h3>La raspadita</h3>'
            '<p>Raspá con el dedo o el mouse. Abajo siempre hay algo.</p></div>'
            '<div class="sc sc-x" data-g="sc"><div class="sc-prize"><p class="mono">te tocó</p><b class="sc-p"></b></div><canvas class="sc-c" aria-label="Raspadita: raspá para descubrir el premio"></canvas></div>'
            '<p class="gm-msg mono sc-msg" aria-live="polite"></p></article>')


def g_bx(v):
    boxes = ''.join(f'<button class="bx" type="button" data-k="{k}" data-id="{p}" data-off="30" style="--c:var(--{c})"><span class="bx-f"><span class="rib"></span><b>?</b></span>'
                    f'<span class="bx-b">{im(PIC[p], PR[p][1])}<span class="bx-l"><b>{esc(PR[p][1])}</b><i>-30%</i></span></span></button>'
                    for k, (c, p) in enumerate(BOXES))
    return ('<article class="gm gm-bx" style="--c:var(--lila)"><div class="gm-h"><p class="mono">abrí una sola</p><h3>La caja sorpresa</h3>'
            '<p>Tres cajas, una cosita con 30% adentro de cada una. Elegís una, y no hay vuelta atrás.</p></div>'
            f'<div class="bxs" data-g="box">{boxes}</div><div class="bx-r"><p class="gm-msg mono bx-msg" aria-live="polite"></p><button class="btn sm bx-add" type="button" hidden>Sumarla con 30%</button></div></article>')


def g_wh(v):
    return ('<article class="gm gm-wh" style="--c:var(--tinta);--i:var(--crema)"><div class="gm-h"><p class="mono">la de siempre</p><h3>La ruleta</h3>'
            '<p>Ocho porciones, ocho premios. El cupón se pega solo en la bolsa.</p></div>'
            f'<div class="gm-whw">{im(v["whph"][0], v["whph"][1], pos="50% 55%")}</div>'
            '<div class="gm-whb"><p class="gm-msg mono wh-msg"></p><button class="btn inv open-wheel" type="button">Girar la ruleta</button></div></article>')


def g_lot(v):
    nums = ''.join(f'<button class="lt-n" type="button" data-id="{p}" aria-pressed="false">{im(PIC[p], PR[p][1])}<b>{k + 1:02d}</b></button>' for k, p in enumerate(LOT))
    return ('<article class="gm gm-lt" style="--c:var(--cielo)"><div class="gm-h"><p class="mono">un billete por día</p><h3>La quiniela cosita</h3>'
            '<p>Marcá tres cositas y sorteamos tres. Una igual: 50 puntos. Dos: 200. Las tres: 25% OFF.</p></div>'
            f'<div class="lt" data-g="lot"><div class="lt-g">{nums}</div></div>'
            '<div class="bx-r"><p class="gm-msg mono lt-msg" aria-live="polite">Marcá tres.</p><button class="btn sm lt-go" type="button" disabled>Sortear</button></div></article>')


GAMES = {'ck': g_ck, 'sc': g_sc, 'bx': g_bx, 'wh': g_wh, 'lot': g_lot}


def juegos(v):
    return (f'<section class="games" id="juegos"><div class="sec-h"><p class="mono">{Num.next()} · zona de juegos</p>'
            '<h2>Jugá, juntá<br>puntos, gastalos<span class="dot">.</span></h2>'
            f'<p class="sec-s">Cada punto es un peso de descuento en la bolsa. Tenés <b class="coins-n">0</b> puntos, o sea <b class="coins-pesos">$0</b>.</p></div>'
            '<div class="gm-g">' + ''.join(GAMES[g](v) for g in v['games']) + '</div></section>')


def billboard(v):
    src, alt = v['bill']
    return ('<section class="bill" aria-label="Pero espere, hay más"><div class="bill-in">'
            f'<figure class="bill-ph">{im(src, alt)}</figure>'
            f'<div class="bill-t"><p class="mono">{Num.next()} · un mensaje de nosotros</p><h2>Pero espere,<br>hay más<span class="dot">.</span></h2>'
            '<ul><li><b>Llevate 2</b> y la segunda va con 15%</li><li><b>Desde $25.000</b> caja con moño, gratis</li>'
            '<li><b>Desde $50.000</b> envío gratis a todo el país</li><li><b>Desde $80.000</b> un llaverito de regalo</li></ul>'
            '<a class="btn" href="#gondola">Lo quiero ya</a></div></div></section>')


# every face with a name of the same gender (owner 2026-12-03): caras 1, 3, 5, 7, 8 are women; 2, 4, 6 are men
FACE = {'Meli': 1, 'Juli': 3, 'Sofi': 5, 'Tomi': 4, 'Caro': 7, 'Flor': 8, 'Agus': 2, 'Lu': 1, 'Nico': 6}
TOASTS = [('Caro', 'Palermo', 'lavamini'), ('Juli', 'Rosario', 'espejo'), ('Nico', 'Caballito', 'flip'), ('Sofi', 'La Plata', 'brisita'),
          ('Tomi', 'Córdoba', 'llaverito'), ('Flor', 'Mendoza', 'medusa'), ('Agus', 'Mar del Plata', 'camara'), ('Lu', 'Tigre', 'nube')]


def reviews(v):
    cards = ''.join(
        f'<figure class="rv"><span class="rv-p">{im(PIC[p], PR[p][0])}</span><blockquote>“{esc(t)}”</blockquote>'
        f'<figcaption>{im(f"media/caras/{FACE[n]}.jpg", n, "face")}<span><b>{esc(n)}</b><i>{esc(w)} · compró {esc(PR[p][1].lower())}</i></span>{stars()}</figcaption></figure>'
        for k, (n, w, p, t) in enumerate(REVIEWS))
    return (f'<section class="revs" id="opiniones"><div class="sec-h"><p class="mono">{Num.next()} · lo que dicen</p><h2>4,9 de 5<span class="dot">.</span></h2>'
            '<p class="sec-s">El 0,1 que falta fue el correo. Ya hablamos con él.</p></div>'
            f'<div class="rv-g">{cards}</div></section>')


def club(v):
    src, alt = v['club']
    return (f'<section class="club" id="club"><div class="club-in"><div class="club-t"><p class="mono">{Num.next()} · el club cosita</p>'
            '<h2>300 puntos<br>por entrar<span class="dot">.</span></h2>'
            '<ul><li>Te avisamos de cada drop 24 h antes</li><li>Doble puntos los jueves</li><li>Una cosita de regalo en tu cumple</li></ul>'
            '<form class="club-f" novalidate><label for="cl-w" class="sr">Tu WhatsApp o tu mail</label><div class="fld"><input id="cl-w" type="text" placeholder="Tu WhatsApp o tu mail" autocomplete="email">'
            '<button class="btn" type="submit">Quiero entrar</button></div><p class="club-ok mono" hidden></p></form></div>'
            f'<figure class="club-ph">{im(src, alt)}</figure></div></section>')


SECTIONS = {'flash': relampago, 'prz': premios, 'wall': wall, 'gond': gondola, 'precios': precios, 'juegos': juegos,
            'bill': billboard, 'revs': reviews, 'club': club}
OW = ' class="open-wheel"'


def footer(v):
    cols = [('Tienda', [('Relámpago', '#relampago'), ('Góndola', '#gondola'), ('Precios', '#precios')]),
            ('Jugar', [('Ruleta', '#ruleta'), ('Juegos', '#juegos'), ('Club cosita', '#club')]),
            ('Ayuda', [('Envíos y cambios', '#club'), ('WhatsApp', '#club'), ('Instagram', 'https://www.instagram.com/')])]
    c = ''.join(f'<div><p class="mono">{t}</p>' + ''.join(f'<a href="{h}"{OW if h == "#ruleta" else ""}>{esc(x)}</a>' for x, h in ls if has(v, h)) + '</div>' for t, ls in cols)
    return (f'<footer class="ft"><div class="ft-c">{c}<div class="ft-pay"><p class="mono">Pagás como quieras</p><span class="cuotas">3 cuotas sin interés</span>'
            '<span class="transf">10% off por transferencia</span></div></div>'
            f'<p class="ft-w" aria-label="Cositas Lindas Co."><span class="ft-wi">{LOGO}</span></p>'
            '<p class="ft-s mono">Cositas Lindas Co. · Buenos Aires · drops todos los jueves</p></footer>')


def floating():
    return ('<button class="gift" type="button" aria-label="Abrir la ruleta de premios">' + flor('gift-f') + '<b>Ruleta</b></button>'
            '<a class="wa" href="#club" aria-label="Escribinos por WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.2 20.8l4.5-1.2A8.8 8.8 0 1 0 12 3.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 8.5c0 3.5 2.8 6.5 6.5 6.5l.9-1.7-1.9-.9-.9.8c-1.1-.5-2.1-1.5-2.6-2.6l.8-.9-.9-1.9z" fill="currentColor"/></svg></a>'
            '<div class="toast" aria-live="polite"><img alt="" class="face"><p><b></b><span></span></p></div>'
            + wheel_modal() +
            f'<aside class="drawer" aria-label="Tu bolsa" hidden><div class="dr-b"><div class="dr-h"><h2>Tu bolsa</h2><button class="x dr-x" type="button" aria-label="Cerrar">{XSVG}</button></div>'
            '<div class="dr-prog"><div class="track sm"><i class="fill"></i></div><p class="mono dr-pm"></p></div>'
            '<ul class="dr-l"></ul><p class="dr-e">Vacía. Como la góndola el jueves a las 20:09.</p>'
            '<div class="dr-cp" hidden><span class="dr-cpt"></span><button class="lnk dr-cpx" type="button">sacar</button></div>'
            '<div class="dr-f"><label class="dr-pts"><input type="checkbox" class="dr-use"> <span>Usar mis <b class="coins-n">0</b> puntos</span></label>'
            '<dl class="dr-sum"></dl><a class="btn" href="#club">Pedir por WhatsApp</a><button class="lnk dr-clear" type="button">Vaciar</button></div></div></aside>'
            '<div class="fx" aria-hidden="true"></div>')


# ---- the variants ---------------------------------------------------------------------------------------------------
# pal: page, hero, flash, prz (prize bar), bill (billboard), club, accent (the dot and small marks)
VARIANTS = [
    dict(k='d2', out='drop-v002.html', hero='slot', title='Cositas Lindas Co. · la feria de drops',
         desc='Cositas lindas, raras y chiquitas con premios todos los días: la tragacositas, la ruleta, la raspadita, ofertas relámpago y cositas puntos.',
         pal=dict(page='crema', hero='mostaza', flash='chicle', prz='tinta', bill='uva', club='lila', accent='chicle'),
         order=['flash', 'prz', 'wall', 'gond', 'precios', 'juegos', 'bill', 'revs', 'club'], games=['ck', 'sc', 'bx', 'wh'],
         bill=(H + 'verano-h.jpg', 'El Brisa bajo el neón, con una cereza y un helado'), club=(H + 'motel-h.jpg', 'El llaverito bajo el neón del club'),
         whph=(S + 'cinco-en-el-fichin-h.jpg', 'Las cinco cositas que soplan, en el fichín')),
    dict(k='d3', out='drop-v003.html', hero='scratch', title='Cositas Lindas Co. · raspá y ganá',
         desc='Una raspadita gigante con un descuento de verdad por día, la góndola con veinte cositas, la ruleta y cositas puntos.',
         pal=dict(page='crema', hero='chicle', flash='pileta', prz='uva', bill='mostaza', club='menta', accent='uva'),
         order=['gond', 'flash', 'prz', 'juegos', 'revs', 'precios', 'bill', 'club'], games=['ck', 'lot', 'bx', 'wh'],
         bill=(H + 'solarium-h.jpg', 'El Brisa y una bañista en miniatura'), club=(H + 'pileta-h.jpg', 'La pinzita en la pileta en miniatura'),
         whph=(S + 'cinco-en-el-cielo-h.jpg', 'Las cinco cositas en columnas, en el cielo')),
    dict(k='d4', out='drop-v004.html', hero='claw', title='Cositas Lindas Co. · la grúa de cositas',
         desc='La grúa de peluches pero con cositas: mové, bajá y lo que agarrás te lo llevás con 25% menos. Y la góndola, la ruleta y los puntos.',
         pal=dict(page='papel', hero='pileta', flash='mostaza', prz='tinta', bill='chicle', club='cielo', accent='mandarina'),
         order=['flash', 'gond', 'juegos', 'wall', 'precios', 'revs', 'bill', 'club'], games=['sc', 'ck', 'lot', 'wh'],
         bill=(H + 'portera-h.jpg', 'El Brisa gigante y una portera'), club=(H + 'llaverito-h.jpg', 'El llaverito sobre un mantel a cuadros'),
         whph=(S + 'cinco-de-gala-h.jpg', 'Las cinco cositas de gala')),
    dict(k='d5', out='drop-v005.html', hero='bingo', title='Cositas Lindas Co. · bingo de cositas',
         desc='Un bingo con fotos de cositas: doce bolillas por día, línea completa con 20% OFF. La góndola, la ruleta y cositas puntos.',
         pal=dict(page='crema', hero='lila', flash='mandarina', prz='uva', bill='pasto', club='durazno', accent='chicle'),
         order=['prz', 'gond', 'flash', 'revs', 'juegos', 'precios', 'bill', 'club'], games=['bx', 'sc', 'ck', 'wh'],
         bill=(S + 'los-cinco-productos-h.jpg', 'Los cinco ventiladores sobre un escenario verde'), club=(H + 'equilibrio-h.jpg', 'La pinzita en equilibrio sobre una raqueta'),
         whph=(S + 'cinco-en-la-vidriera-h.jpg', 'Las cinco cositas en la vidriera')),
    dict(k='d6', out='drop-v006.html', hero='memory', title='Cositas Lindas Co. · memoria de cositas',
         desc='Un juego de memoria con cositas: seis pares, diez movimientos, 300 puntos. Y la góndola, ofertas relámpago y la ruleta.',
         pal=dict(page='crema', hero='chicle', flash='lila', prz='pileta', bill='tinta', club='mostaza', accent='pileta'),
         order=['flash', 'gond', 'bill', 'juegos', 'wall', 'revs', 'precios', 'club'], games=['lot', 'ck', 'bx', 'wh'],
         bill=(S + 'cinco-en-el-tablero-h.jpg', 'Las cinco cositas en un tablero'), club=(H + 'patinadora-h.jpg', 'La brisita con una patinadora en miniatura'),
         whph=(S + 'combo-oficina-h.jpg', 'Las cositas en la oficina')),
    dict(k='d7', out='drop-v007.html', hero='box', title='Cositas Lindas Co. · abrí la cajita',
         desc='Tres cajitas con una cosita con descuento adentro: elegís una. La góndola, ofertas relámpago, la ruleta y cositas puntos.',
         pal=dict(page='papel', hero='cielo', flash='pasto', prz='chicle', bill='pileta', club='lila', accent='pasto'),
         order=['gond', 'prz', 'precios', 'flash', 'juegos', 'revs', 'bill', 'club'], games=['sc', 'lot', 'ck', 'wh'],
         bill=(S + 'marca-en-hielo-h.jpg', 'El logo en un bloque de hielo'), club=(H + 'cuellito-h.jpg', 'El cuellito con un pomelo'),
         whph=(S + 'pinzita-sombra-portatil-h.jpg', 'La pinzita bajo una sombrilla')),
    dict(k='d8', out='drop-v008.html', hero='count', title='Cositas Lindas Co. · relámpago hasta las 00 h',
         desc='Tres precios relámpago que se terminan a la medianoche, la góndola con veinte cositas, juegos, la ruleta y cositas puntos.',
         pal=dict(page='crema', hero='tinta', flash='mandarina', prz='mostaza', bill='uva', club='cielo', accent='mandarina'),
         order=['gond', 'juegos', 'prz', 'flash', 'wall', 'revs', 'bill', 'club'], games=['bx', 'sc', 'ck', 'lot'],
         bill=(S + 'un-postre-con-marca-h.jpg', 'Un postre de gelatina con la marca'), club=(H + 'brisita-h.jpg', 'La brisita con un lápiz labial'),
         whph=(S + 'cinco-en-el-fichin-h.jpg', 'Las cinco cositas en el fichín')),
    dict(k='d9', out='drop-v009.html', hero='guess', title='Cositas Lindas Co. · el precio justo',
         desc='Adiviná el precio de una cosita por día y llevátela con hasta 25% menos. La góndola, la ruleta, juegos y cositas puntos.',
         pal=dict(page='crema', hero='mostaza', flash='uva', prz='pileta', bill='chicle', club='menta', accent='uva'),
         order=['flash', 'precios', 'gond', 'prz', 'juegos', 'bill', 'revs', 'club'], games=['ck', 'bx', 'lot', 'wh'],
         bill=(S + 'cinco-en-la-vidriera-h.jpg', 'Las cinco cositas en la vidriera'), club=(S + 'llaverito-joyero-h.jpg', 'El llaverito en un joyero'),
         whph=(S + 'cinco-de-gala-h.jpg', 'Las cinco cositas de gala')),
    dict(k='d10', out='drop-v010.html', hero='plinko', title='Cositas Lindas Co. · plinko cosita',
         desc='Soltá la bolita, rebota y donde para ganás: puntos, envío gratis o hasta 25% OFF. La góndola, la ruleta y cositas puntos.',
         pal=dict(page='crema', hero='chicle', flash='cielo', prz='tinta', bill='mandarina', club='lila', accent='chicle'),
         order=['gond', 'flash', 'juegos', 'precios', 'prz', 'revs', 'bill', 'club'], games=['sc', 'bx', 'ck', 'wh'],
         bill=(S + 'zapato-en-bandeja-h.jpg', 'El Brisa y un zapato en una bandeja'), club=(S + 'llaverito-y-sorbete-h.jpg', 'El llaverito, un zapato y una gelatina'),
         whph=(S + 'cinco-en-el-cielo-h.jpg', 'Las cinco cositas en el cielo')),
    dict(k='d11', out='drop-v011.html', hero='group', title='Cositas Lindas Co. · compra en grupo',
         desc='Sumá amigas y baja el precio: la brisita con hasta 25% menos para todas. La góndola, juegos, la ruleta y cositas puntos.',
         pal=dict(page='crema', hero='menta', flash='chicle', prz='pasto', bill='uva', club='mostaza', accent='pasto'),
         order=['flash', 'gond', 'revs', 'juegos', 'prz', 'precios', 'bill', 'club'], games=['lot', 'sc', 'bx', 'wh'],
         bill=(S + 'pinzita-vermut-h.jpg', 'La pinzita en la hora del vermut'), club=(S + 'equipaje-de-verano-h.jpg', 'Una valija celeste con la marca'),
         whph=(S + 'cinco-en-el-tablero-h.jpg', 'Las cinco cositas en un tablero')),
    dict(k='d12', out='drop-v012.html', hero='bottle', title='Cositas Lindas Co. · la botellita',
         desc='Girá la botella: donde apunta, 20% menos. La góndola, ofertas relámpago, juegos, la ruleta y cositas puntos.',
         pal=dict(page='papel', hero='uva', flash='mostaza', prz='tinta', bill='pileta', club='chicle', accent='uva'),
         order=['gond', 'wall', 'flash', 'juegos', 'prz', 'bill', 'revs', 'precios', 'club'], games=['ck', 'sc', 'lot', 'bx'],
         bill=(S + 'cinco-de-gala-h.jpg', 'Las cinco cositas de gala'), club=(S + 'llaverito-cielo-dorado-h.jpg', 'El llaverito en un cielo dorado'),
         whph=(S + 'cinco-en-el-cielo-h.jpg', 'Las cinco cositas en el cielo')),
]


def palette(pal):
    css = [f'--tag:var(--{"mostaza" if pal["hero"] in ("chicle", "mandarina") else "chicle"})']
    for key, c in pal.items():
        css.append(f'--{key}:var(--{c})')
        if key != 'accent':
            dark = c in DARK
            css.append(f'--{key}-i:var(--{"crema" if dark else "tinta"})')
            css.append(f'--{key}-a:var(--{"mostaza" if dark else "tinta"})')
            css.append(f'--{key}-b:var(--{"tinta" if dark else "crema"})')
    return ';'.join(css)


def page(v):
    Num.n = 0
    data = {'k': v['k'], 'p': {p: {'n': PR[p][1], 'name': PR[p][0], 'price': PR[p][2], 'img': PIC[p], 'line': LINE[p]} for p in PR},
            'w': [{'t': t, 'k': kind, 'v': x, 'wt': w} for t, kind, x, c, ink, w in WHEEL],
            'reel': REEL, 'ck': CHECKIN, 'miles': MILES, 'goal': GOAL, 'guess': GUESS, 'gstep': GSTEP,
            'plinko': [{'t': t, 'k': kd, 'v': x} for t, kd, x in PLINKO], 'bingo': BINGO,
            'toasts': [[n, c, p, FACE[n]] for n, c, p in TOASTS]}
    tc = COL[v['pal']['hero']]
    head = ('<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{esc(v["title"])}</title><meta name="description" content="{esc(v["desc"])}"><meta name="robots" content="noindex"><meta name="theme-color" content="{tc}">'
            f'<meta property="og:title" content="{esc(v["title"])}"><meta property="og:description" content="{esc(v["desc"])}"><meta property="og:image" content="{OG}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            f'{FONTS}<link href="https://fonts.googleapis.com/css2?family=Jost:wght@600;800;900&display=swap" rel="stylesheet">'
            f'<link rel="stylesheet" href="site/drop2.css?v={V}"></head>\n<body class="d2 v-{v["hero"]}" style="{palette(v["pal"])}">\n')
    body = ann() + header(v) + '<main>' + hero(v) + ''.join(SECTIONS[s](v) for s in v['order']) + '</main>' + footer(v) + floating()
    tail = (f'\n<script id="d2-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>'
            f'\n<script src="site/drop2.js?v={V}" defer></script>'
            '\n<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')
    return head + body + tail


if __name__ == '__main__':
    for v in VARIANTS:
        with open(os.path.join(HERE, v['out']), 'w') as f:
            f.write(page(v))
        print('wrote', v['out'])
