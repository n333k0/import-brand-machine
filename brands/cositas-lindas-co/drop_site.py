"""Cositas Lindas Co. · la tienda de drops (drop-v001.html, 2026-12-03).
The consumer side of the drop machine: a rotating word in the hero (word and colour change together, and two cards
change with it), giant words that slide with the scroll, eight drop cards that stack as you scroll, the gondola with
every cosita, a category list whose photo follows the cursor, a working wheel, a discount pop-up, the queue, a quiz,
the infomercial, reviews and the club. Demo only: nothing is charged and nothing is sent anywhere.
Look: site/drop.css + site/drop.js. Run: python3 brands/cositas-lindas-co/drop_site.py"""
import json, math, os
from build_site import flor, esc, FONTS, LOGO
from socio_drops import PR, money

HERE = os.path.dirname(os.path.abspath(__file__))
V = '4'  # bump when site/drop.css or site/drop.js change
OUT = 'drop-v001.html'
OG = 'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/og/drop.jpg?v=1'
D, P = 'media/drop/', 'media/socio/p/'

COL = {'mostaza': '#F2BD1D', 'chicle': '#EA7FA8', 'pileta': '#4C9DCC', 'pasto': '#22A84E', 'mandarina': '#EB7A2F',
       'uva': '#7B4ECB', 'durazno': '#D9A08F', 'tinta': '#141114', 'crema': '#FFF3E0', 'lila': '#C9B3E2',
       'cielo': '#BFE0F2', 'menta': '#BFE3CF'}


def was(p):  # the struck price: about a quarter more, ending in 900
    return int(round(p * 1.27 / 1000.0)) * 1000 - 100


def pic(pid, k=0):
    return PR[pid][3][k] if len(PR[pid][3]) > k else PR[pid][3][0]


def im(src, alt='', cls='', pos='', eager=False):
    st = f' style="object-position:{pos}"' if pos else ''
    return (f'<img src="{src}" alt="{esc(alt)}"' + (f' class="{cls}"' if cls else '') + st
            + ('' if eager else ' loading="lazy"') + ' decoding="async">')


# ---- the cositas: id -> category, line, sticker, stock ----------------------------------------------------------
LINE = {
    'brisa': 'El ventilador que tu abuela te va a querer robar. Sin cable, con onda.',
    'brisita': 'Entra en la cartera. Sale en todas las fotos.',
    'cuellito': 'Manos libres, nuca fresca, dignidad intacta.',
    'pinzita': 'Se agarra de lo que sea. Como tu ex, pero útil.',
    'llaverito': 'Un ventilador del tamaño de un chisme.',
    'espejo': 'Ondulado, como el pelo después de la siesta.',
    'flip': 'Hace clac cada minuto. Terapia barata.',
    'teclado': 'Los mails aburridos nunca sonaron tan lindo.',
    'camara': 'Fotos con grano de verdad, no de filtro.',
    'parlante': 'Chiquito, rosa, y pone cumbia como uno grande.',
    'rulos': 'Rulos de peluquería, dormida. Cero plancha.',
    'neceser': 'Una nube donde entra todo menos tus problemas.',
    'incienso': 'El humo cae como cascada. Las visitas, también.',
    'lavamini': 'Burbujas rosas en cámara lenta. Mejor que el celular.',
    'medusa': 'Una mascota que no come ni opina.',
    'nube': 'Luz de macaron. No se come (lo intentamos).',
    'hongovidrio': 'Un hongo que no te hace ver cosas. Solo lindo.',
    'blind': 'No sabés cuál te toca. Ese es el chiste.',
    'cubos': 'Tu valija ordenada como nunca tu vida.',
    'alfombra': 'Ajedrez pastel. Jaque mate al piso feo.',
}
CAT = {'brisa': 'aire', 'brisita': 'aire', 'cuellito': 'aire', 'pinzita': 'aire', 'llaverito': 'aire',
       'lavamini': 'luz', 'medusa': 'luz', 'nube': 'luz', 'hongovidrio': 'luz',
       'flip': 'escritorio', 'teclado': 'escritorio', 'camara': 'tech', 'parlante': 'tech',
       'espejo': 'pelo', 'rulos': 'pelo', 'neceser': 'viaje', 'cubos': 'viaje',
       'incienso': 'casa', 'alfombra': 'casa', 'blind': 'sorpresa'}
STICK = {'brisa': ('top ventas', 'mostaza'), 'llaverito': ('menos de 10 lucas', 'chicle'), 'espejo': ('nuevo', 'pasto'),
         'flip': ('hace clac', 'pileta'), 'lavamini': ('quedan 7', 'mandarina'), 'medusa': ('rara de verdad', 'uva'),
         'blind': ('agotado', 'tinta'), 'alfombra': ('viene en barco', 'pileta'), 'teclado': ('quedan 4', 'mandarina'),
         'camara': ('nuevo', 'pasto'), 'rulos': ('-35%', 'chicle'), 'nube': ('quedan 9', 'mandarina')}
STOCK = {'brisa': 23, 'brisita': 17, 'cuellito': 12, 'pinzita': 9, 'llaverito': 31, 'espejo': 14, 'flip': 11, 'teclado': 4,
         'camara': 8, 'parlante': 15, 'rulos': 19, 'neceser': 13, 'incienso': 10, 'lavamini': 7, 'medusa': 6, 'nube': 9,
         'hongovidrio': 5, 'blind': 0, 'cubos': 16, 'alfombra': 3}
ORDER = ['espejo', 'flip', 'lavamini', 'brisita', 'medusa', 'llaverito', 'camara', 'teclado', 'nube', 'brisa',
         'parlante', 'rulos', 'hongovidrio', 'cuellito', 'neceser', 'incienso', 'pinzita', 'cubos', 'alfombra', 'blind']

CATS = [  # key, name, photo, colour, little line
    ('aire', 'Aire', D + 'brisita-muneca.jpg', 'pileta', 'ventiladores que no pesan'),
    ('luz', 'Luz', P + 'lavamini-3.jpg', 'chicle', 'lámparas con personalidad'),
    ('escritorio', 'Escritorio', P + 'flip-2.jpg', 'pasto', 'para mirar la hora sin culpa'),
    ('tech', 'Tech de antes', P + 'camara-1.jpg', 'uva', 'botones que hacen ruido'),
    ('pelo', 'Pelo y cartera', P + 'espejo-2.jpg', 'mandarina', 'para el espejo y la salida'),
    ('casa', 'Casa', P + 'alfombra-2.jpg', 'mostaza', 'el living con chiste'),
    ('viaje', 'Viaje', P + 'cubos-2.jpg', 'pileta', 'valija ordenada, vida no'),
    ('sorpresa', 'Sorpresa', P + 'blind-1.jpg', 'chicle', 'no sabés qué te toca'),
]

# ---- hero: the word changes, its colour changes, and both cards change with it ------------------------------------
HERO = [  # word, colour, ink on it, life photo, product id, product photo, card colour
    ('lindas', 'chicle', 'tinta', P + 'espejo-2.jpg', 'espejo', P + 'espejo-1.jpg', 'menta'),
    ('raras', 'uva', 'crema', P + 'medusa-1.jpg', 'medusa', P + 'medusa-2.jpg', 'lila'),
    ('chiquitas', 'mandarina', 'tinta', D + 'llaverito-manos.jpg', 'llaverito', 'media/productos/llaverito-cuatro.jpg', 'crema'),
    ('que soplan', 'pileta', 'crema', D + 'brisita-neon.jpg', 'brisita', 'media/productos/brisita-beige.jpg', 'cielo'),
    ('que hacen clac', 'pasto', 'crema', P + 'flip-2.jpg', 'flip', P + 'flip-1.jpg', 'mostaza'),
]

# ---- the eight drops --------------------------------------------------------------------------------------------
DROPS = [  # n, title, line, colour, ink, state, when, main photo, products
    ('01', 'Los que soplan', 'Cinco ventiladores que entran en una mano y en todas las fotos. El drop que empezó todo.',
     'mostaza', 'tinta', 'live', 'ya está', D + 'cinco-cielo.jpg', ['brisa', 'brisita', 'llaverito']),
    ('02', 'Clac y espejito', 'El reloj que hace clac y el espejo ondulado. Para el escritorio y para mirarte de reojo.',
     'cielo', 'tinta', 'res', 'jueves 20 h', P + 'flip-2.jpg', ['flip', 'espejo']),
    ('03', 'Escritorio de revista', 'Teclado de máquina de escribir, camarita con grano y un parlante del tamaño de un alfajor.',
     'lila', 'tinta', 'res', 'jueves 18/12', P + 'teclado-1.jpg', ['teclado', 'camara', 'parlante']),
    ('04', 'Pelo y cartera', 'Rulos sin calor, el neceser nube y el llaverito que sopla. Salís divina y sin transpirar.',
     'chicle', 'tinta', 'soon', 'enero', P + 'neceser-2.jpg', ['rulos', 'neceser', 'llaverito']),
    ('05', 'La casa se prende', 'Lámparas que parecen postres y hongos que no te hacen ver nada raro. Bueno, un poco.',
     'mandarina', 'tinta', 'soon', 'enero', P + 'nube-1.jpg', ['nube', 'hongovidrio']),
    ('06', 'Las de barco', 'Lo grande viene por mar: la alfombra ajedrez y los cubos de valija. Tarda más, sale menos.',
     'pileta', 'crema', 'soon', 'febrero', P + 'alfombra-1.jpg', ['alfombra', 'cubos']),
    ('07', 'Invierno tibio', 'Lava rosa, humo en cascada y una medusa que brilla. Para cuando afuera hace frío y adentro, onda.',
     'uva', 'crema', 'soon', 'marzo', P + 'lavamini-1.jpg', ['lavamini', 'incienso', 'medusa']),
    ('08', 'Caja sorpresa', 'Doce personajes, una caja, cero pistas. Se fue en 9 minutos. Volvé el próximo drop.',
     'tinta', 'crema', 'out', 'vuelve en abril', P + 'blind-1.jpg', ['blind']),
]
STATE = {'live': ('Ya está', 'Comprar'), 'res': ('Reservá', 'Reservar mi lugar'), 'soon': ('Próximamente', 'Avisame'),
         'out': ('Agotado', 'Avisame si vuelve')}

WHEEL = [  # prize, colour, ink
    ('10% OFF', 'mostaza', 'tinta'), ('Envío gratis', 'chicle', 'tinta'), ('15% OFF', 'pileta', 'crema'),
    ('Llaverito de regalo', 'pasto', 'crema'), ('Otra vuelta', 'crema', 'tinta'), ('20% OFF', 'uva', 'crema'),
    ('2x1 llaveritos', 'mandarina', 'tinta'), ('Caja con moño', 'lila', 'tinta')]

REVIEWS = [
    ('Meli', 'Caballito', 'flip', 'Compré el reloj flip para el escritorio y ahora miro la hora todo el tiempo. Productividad cero, felicidad mil.'),
    ('Juli', 'Rosario', 'lavamini', 'La lava mini es lo único en casa que se mueve más lento que mi novio. La amo igual. A la lava.'),
    ('Sofi', 'La Plata', 'blind', 'Pedí la caja sorpresa y me tocó justo la que quería. Lloré. Bueno, un poco.'),
    ('Tomi', 'Palermo', 'llaverito', 'El llaverito me salvó en el 60 a las seis de la tarde. Le debo la vida y una birra.'),
    ('Caro', 'Córdoba', 'brisita', 'Llegó en dos días, con moño, y la chica del WhatsApp me contestó con stickers. Diez.'),
    ('Flor', 'Mendoza', 'espejo', 'Me hice la que no lo quería y entré igual a la fila. Puesto 31. Orgullo nacional.'),
]

QUIZ = [
    ('Un domingo ideal es…', [('Siesta con ventilador en la cara', 'aire'), ('Ordenar el escritorio por colores', 'escritorio'),
                              ('Bañera, humo y una lámpara rara', 'luz')]),
    ('En tu cartera hay…', [('Catorce cosas que no usás', 'pelo'), ('Un cargador y mucha fe', 'tech'),
                            ('Un caramelo de 2009', 'sorpresa')]),
    ('Tus amigas dicen que sos…', [('Intensa, pero linda', 'luz'), ('La que organiza el viaje', 'viaje'),
                                   ('Un poquito rara', 'sorpresa')]),
]
QRES = {'aire': ('brisita', 'Sos una brisita', 'Chiquita, fresca y siempre en la cartera de alguien.'),
        'escritorio': ('flip', 'Sos un reloj flip', 'Puntual, prolija y con un clac que enamora.'),
        'luz': ('lavamini', 'Sos una lava mini', 'Lenta, rosa e hipnótica. Nadie te deja de mirar.'),
        'pelo': ('espejo', 'Sos un espejito ondulado', 'Te mirás de reojo y te encantás. Bien ahí.'),
        'tech': ('camara', 'Sos una camarita', 'Analógica de alma. Tus fotos tienen grano y opinión.'),
        'viaje': ('cubos', 'Sos los cubos de valija', 'Todo en su lugar. Menos el corazón.'),
        'sorpresa': ('blind', 'Sos una caja sorpresa', 'Nadie sabe qué va a salir. Ni vos. Ese es el chiste.')}


def chip(txt, c, ink='tinta'):
    return f'<span class="chip" style="--c:var(--{c});--i:var(--{ink})">{esc(txt)}</span>'


def stars():
    return '<span class="stars" aria-label="5 de 5">★★★★★</span>'


# ---- page pieces ------------------------------------------------------------------------------------------------
def ann():
    items = ['Nuevo drop el jueves 20 h', 'Envío gratis desde $50.000', '3 cuotas sin interés', 'Cambio sin drama',
             'Te contesta una persona por WhatsApp', 'Si pica, se agota']
    row = ''.join(f'<span>{esc(t)}</span>{flor("af")}' for t in items)
    return f'<div class="ann" role="note"><div class="ann-t">{row}{row}</div></div>'


NAV = [('Drops', '#drops'), ('Góndola', '#gondola'), ('Ruleta', '#ruleta'), ('La fila', '#fila'), ('Club', '#club')]


def header():
    links = ''.join(f'<a href="{h}">{t}</a>' for t, h in NAV[:2]) + f'<span class="hd-g"><a href="#regalos">Regalos</a>{gift_menu()}</span>' + ''.join(f'<a href="{h}">{t}</a>' for t, h in NAV[2:])
    bag = ('<button class="bag" type="button" aria-label="Ver la bolsa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 12H6.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
           '<path d="M9 8V6.5a3 3 0 0 1 6 0V8" fill="none" stroke="currentColor" stroke-width="2"/></svg><b class="bag-n">0</b></button>')
    return (f'<header class="hd"><a class="lg" href="#top" aria-label="Cositas Lindas Co., arriba">{LOGO}</a>'
            f'<nav class="hd-n" aria-label="Principal">{links}</nav>'
            f'<div class="hd-r"><a class="btn sm hd-cta" href="#club">Avisame</a>{bag}'
            '<button class="burger" type="button" aria-label="Abrir el menú" aria-expanded="false"><i></i><i></i></button></div></header>'
            '<div class="mm" aria-hidden="true"><nav>' + ''.join(f'<a href="{h}" style="--d:{k}">{t}</a>' for k, (t, h) in enumerate(NAV[:2] + [('Regalos', '#regalos')] + NAV[2:] + [('Categorías', '#categorias'), ('¿Qué cosita sos?', '#quiz')]))
            + '</nav><div class="mm-b"><a href="https://www.instagram.com/" rel="noopener">Instagram</a><a href="#club">Contacto</a></div></div>')


def hero():
    words = ''.join(f'<span class="w{" on" if k == 0 else ""}" style="--c:var(--{c})">{esc(w)}</span>' for k, (w, c, *_r) in enumerate(HERO))
    life = ''.join(f'<figure class="hc-a{" on" if k == 0 else ""}">{im(a, PR[p][0], eager=(k == 0))}</figure>' for k, (w, c, i, a, p, b, bc) in enumerate(HERO))
    prod = ''.join(f'<figure class="hc-b{" on" if k == 0 else ""}" style="--c:var(--{bc})"><span class="hb-im">{im(b, PR[p][0], eager=(k == 0))}</span>'
                   f'<figcaption><span class="mono">cositas {esc(w)}</span><b>{esc(PR[p][1])}</b>'
                   f'<span class="pr"><s>{money(was(PR[p][2]))}</s> {money(PR[p][2])}</span></figcaption></figure>'
                   for k, (w, c, i, a, p, b, bc) in enumerate(HERO))
    cd = ''.join(f'<span><b data-cd="{u}">00</b><i>{l}</i></span>' for u, l in [('d', 'días'), ('h', 'horas'), ('m', 'min'), ('s', 'seg')])
    return (f'<section class="hero" id="top"><div class="hero-t">'
            f'<p class="mono kick">{flor("kf")} Tienda de drops · traemos poquito, se va rápido</p>'
            f'<h1><span class="h1a">cositas</span><span class="rot" aria-live="polite">{words}</span></h1>'
            '<p class="lede">Cosas lindas, raras y chiquitas que no vas a encontrar en otro lado. Llegan de a tandas. '
            'Cuando se terminan, se terminan. Y se terminan.</p>'
            f'<div class="cd" aria-label="Cuenta regresiva al próximo drop"><span class="mono cd-l">Próximo drop · Clac y espejito</span><div class="cd-n">{cd}</div></div>'
            '<div class="hero-b"><a class="btn" href="#club">Avisame por WhatsApp</a><a class="btn ghost" href="#gondola">Ver lo que hay</a></div>'
            f'<p class="proof">{stars()} <b>4,9</b> · 1.284 personas ya están en la fila</p></div>'
            f'<div class="hero-c" aria-label="Cositas que cambian con la palabra"><div class="hc-l">{life}</div><div class="hc-p">{prod}</div>'
            f'<span class="sticker s1">{flor("sf")}<em>nuevo<br>drop</em></span></div></section>')


def perks():
    P_ = [('3 cuotas', 'sin interés'), ('Envío 24/48 h', 'a todo el país'), ('Garantía', '6 meses, sin vueltas'),
          ('WhatsApp', 'te contesta una persona'), ('Caja con moño', 'si es para regalar')]
    return '<div class="perks">' + ''.join(f'<span><b>{a}</b> {b}</span>' for a, b in P_) + '</div>'


def bigwords():
    r1 = [('Lindas', 'chicle', P + 'espejo-3.jpg'), ('Raras', 'uva', P + 'medusa-1.jpg'), ('Chiquitas', 'mandarina', D + 'pies-llaverito.jpg'),
          ('Lindas', 'chicle', P + 'lavamini-3.jpg'), ('Raras', 'uva', P + 'hongovidrio-2.jpg')]
    r2 = [('Que soplan', 'pileta', D + 'brisita-mano-rosa.jpg'), ('Que hacen clac', 'mostaza', P + 'flip-1.jpg'), ('Que brillan', 'chicle', P + 'nube-2.jpg'),
          ('Que soplan', 'pileta', D + 'pinzita-azulejo.jpg'), ('Que hacen clac', 'mostaza', P + 'teclado-2.jpg')]
    row = lambda r: ''.join(f'<span class="bw" style="--c:var(--{c})">{esc(t)}</span><span class="bw-p">{im(s, "")}</span>' for t, c, s in r)
    return ('<section class="big" id="manifiesto" aria-label="Lo que traemos"><div class="big-r" data-dir="-1">' + row(r1) + row(r1) + '</div>'
            '<div class="big-r" data-dir="1">' + row(r2) + row(r2) + '</div>'
            '<div class="big-m"><p class="mono">01 · el manifiesto corto</p><p class="big-s">No somos un bazar infinito. Somos <em>ocho drops</em> por temporada, '
            'elegidos uno por uno, con <em>stock contado con los dedos</em>. Si te gusta, no lo pienses tanto: el que duda, '
            'mira la historia de otra.</p></div></section>')


def drops():
    cards = []
    for k, (n, t, line, c, ink, st, when, ph, prods) in enumerate(DROPS):
        lab, cta = STATE[st]
        ps = ''.join(f'<a class="dk-pp" href="#p-{p}">{im(pic(p), PR[p][0])}<span><b>{esc(PR[p][1])}</b><i>{money(PR[p][2])}</i></span></a>' for p in prods)
        frm = min(PR[p][2] for p in prods)
        stamp = '<span class="stamp">Agotado<small>en 9 minutos</small></span>' if st == 'out' else ''
        cards.append(
            f'<article class="dk st-{st}" style="--c:var(--{c});--i:var(--{ink});--k:{k}"><div class="dk-in">'
            f'<div class="dk-t"><p class="dk-top"><span class="mono">Drop {n}</span><span class="state">{lab} · {esc(when)}</span></p>'
            f'<h3>{esc(t)}</h3><p class="dk-l">{esc(line)}</p><div class="dk-ps">{ps}</div>'
            f'<div class="dk-b"><span class="dk-fr"><i class="mono">desde</i> {money(frm)}</span><a class="btn {"inv" if ink == "crema" else ""}" href="{"#gondola" if st == "live" else "#club"}">{cta}</a></div></div>'
            f'<figure class="dk-m">{im(ph, t)}{stamp}<span class="dk-n">{n}</span></figure></div></article>')
    return ('<section class="drops" id="drops"><div class="sec-h"><p class="mono">02 · el calendario</p>'
            '<h2 class="nd">Nuevo drop</h2><p class="sec-s">Ocho drops. Ninguno vuelve igual. Bajá y mirá cómo se apilan, '
            'como las ganas de comprarlos todos.</p></div><div class="dk-list">' + ''.join(cards) + '</div></section>')


def gondola():
    cards = []
    for p in ORDER:
        name, short, price, _ = PR[p]
        s = STICK.get(p)
        stk = STOCK[p]
        out = stk == 0
        bar = '' if out else f'<span class="stk"><i style="width:{max(8, min(100, stk * 3))}%"></i></span><span class="mono stk-l">{"quedan " + str(stk) if stk < 12 else "hay stock"}</span>'
        cards.append(
            f'<article class="gp{" out" if out else ""}" id="p-{p}" data-cat="{CAT[p]}" data-id="{p}"><figure>{im(pic(p), name)}'
            + (f'<span class="sk" style="--c:var(--{s[1]})">{esc(s[0])}</span>' if s else '')
            + f'</figure><div class="gp-t"><h3>{esc(short)}</h3><p>{esc(LINE[p])}</p>'
            f'<p class="pr"><s>{money(was(price))}</s><b>{money(price)}</b><span class="off">-{round((1 - price / was(price)) * 100)}%</span></p>{bar}'
            f'<button class="btn sm add" type="button"{" disabled" if out else ""}>{"Agotado" if out else "Sumar a la bolsa"}</button></div></article>')
    tabs = '<button class="tab on" data-f="all" type="button">Todo</button>' + ''.join(f'<button class="tab" data-f="{k}" type="button">{esc(n)}</button>' for k, n, *_ in CATS)
    return ('<section class="gond" id="gondola"><div class="sec-h left"><p class="mono">03 · la góndola</p>'
            '<h2>Todo lo que hay hoy<span class="dot">.</span></h2><p class="sec-s">Veinte cositas, precios de verdad, '
            'stock de verdad. Lo que dice "quedan 4" es porque quedan 4.</p></div>'
            f'<div class="tabs" role="tablist">{tabs}</div><div class="g-grid">' + ''.join(cards) + '</div></section>')


def categories():
    rows = ''.join(
        f'<a class="cm-r" href="#gondola" data-f="{k}" data-src="{src}" style="--c:var(--{c})"><span class="cm-i">{im(src, n)}</span>'
        f'<span class="cm-n">{esc(n)}</span><span class="cm-s">{esc(s)}</span><span class="mono cm-k">{sum(1 for v in CAT.values() if v == k):02d}</span>'
        '<span class="cm-a" aria-hidden="true">→</span></a>' for k, n, src, c, s in CATS)
    return ('<section class="cats" id="categorias"><div class="sec-h left"><p class="mono">04 · por dónde empezar</p>'
            '<h2>Elegí tu<br>vicio<span class="dot">.</span></h2></div>'
            f'<div class="cm">{rows}</div><figure class="cm-ph" aria-hidden="true"><img alt=""></figure></section>')


# ---- para regalar: guides by who, when, budget and vibe (each guide = a headline and its cositas) ---------------------
S = 'media/s/'
GIFT_AX = [('quien', 'Para quién'), ('cuando', 'Para cuándo'), ('plata', 'Cuánta plata'), ('onda', 'Qué onda')]
GIFTS = [  # axis, key, tile label, tile photo, photo position, guide headline, cositas
    ('quien', 'mama', 'Mamá', S + 'brisa-pronostico-en-el-living-v.jpg', '50% 30%', '8 regalos para mamá que no son otra bata', ['espejo', 'lavamini', 'nube', 'neceser', 'incienso', 'flip', 'brisa', 'rulos']),
    ('quien', 'abuela', 'La abuela', S + 'brisa-tenista-abuela-v.jpg', '50% 35%', '4 regalos para la abuela que juega mejor que vos', ['brisa', 'flip', 'parlante', 'incienso']),
    ('quien', 'amiga', 'Tu amiga', S + 'cuellito-baile-en-la-fila-v.jpg', '50% 30%', '8 regalos para la amiga que comparte todo menos el postre', ['brisita', 'espejo', 'rulos', 'neceser', 'cuellito', 'llaverito', 'camara', 'blind']),
    ('quien', 'pareja', 'Tu novio, tu novia', S + 'brisita-gafas-espejadas-v.jpg', '50% 30%', '8 regalos para tu pareja (o lo que sea que son)', ['camara', 'parlante', 'teclado', 'lavamini', 'medusa', 'flip', 'espejo', 'nube']),
    ('quien', 'oficina', 'El de la oficina', S + 'brisita-siesta-de-escritorio-v.jpg', '50% 45%', '8 regalos para el escritorio de al lado que no parecen chupamedias', ['flip', 'teclado', 'pinzita', 'brisita', 'parlante', 'hongovidrio', 'camara', 'lavamini']),
    ('quien', 'todo', 'El que tiene todo', S + 'llaverito-joyero-v.jpg', '50% 50%', '8 regalos para el que tiene todo (menos esto)', ['medusa', 'hongovidrio', 'teclado', 'camara', 'lavamini', 'blind', 'alfombra', 'nube']),
    ('quien', 'viaja', 'La que viaja', D + 'valija.jpg', '50% 50%', '4 regalos para la que tiene la valija siempre a medio hacer', ['cubos', 'neceser', 'cuellito', 'llaverito']),
    ('quien', 'vos', 'Vos', D + 'siesta.jpg', '50% 40%', 'Porque te lo merecés y nadie te lo va a regalar: 8 para vos', ['lavamini', 'nube', 'espejo', 'rulos', 'brisita', 'incienso', 'medusa', 'neceser']),
    ('cuando', 'cumple', 'Cumpleaños', S + 'cinco-de-gala-v.jpg', '50% 50%', '8 regalos de cumple que no van a terminar en un cajón', ['camara', 'espejo', 'lavamini', 'brisa', 'parlante', 'nube', 'medusa', 'blind']),
    ('cuando', 'madre', 'Día de la Madre', S + 'la-marca-de-los-ruleros-v.jpg', '50% 30%', '8 regalos para el Día de la Madre que le van a durar más que el enojo', ['rulos', 'espejo', 'neceser', 'incienso', 'nube', 'brisa', 'lavamini', 'flip']),
    ('cuando', 'invisible', 'Amigo invisible', S + 'combo-regalo-v.jpg', '50% 50%', '8 regalos de amigo invisible por menos de 30 lucas y cero vergüenza', ['llaverito', 'blind', 'brisita', 'rulos', 'neceser', 'pinzita', 'espejo', 'cuellito']),
    ('cuando', 'amor', 'San Valentín', S + 'labios-v.jpg', '50% 45%', '8 regalos de San Valentín más lindos que el mensaje que le mandaste', ['lavamini', 'nube', 'camara', 'espejo', 'parlante', 'medusa', 'flip', 'hongovidrio']),
    ('cuando', 'mudanza', 'Casa nueva', D + 'familia-vitrina.jpg', '50% 50%', '8 regalos para la casa nueva (que todavía tiene cajas)', ['alfombra', 'incienso', 'hongovidrio', 'nube', 'lavamini', 'flip', 'cubos', 'parlante']),
    ('cuando', 'egresados', 'Egresados', D + 'llaverito-aventura.jpg', '50% 30%', '4 regalos para el viaje de egresados (lo que pase allá, queda allá)', ['llaverito', 'cuellito', 'cubos', 'camara']),
    ('cuando', 'fiestas', 'Navidad y Reyes', S + 'cinco-en-el-fichin-v.jpg', '50% 50%', '8 regalos para el arbolito que hacen quedar como Papá Noel', ['brisa', 'camara', 'teclado', 'lavamini', 'medusa', 'flip', 'llaverito', 'blind']),
    ('cuando', 'porque', 'Porque sí', S + 'brisita-cielo-lavanda-v.jpg', '50% 40%', '8 regalos porque sí, que son los mejores', ['brisita', 'espejo', 'nube', 'llaverito', 'hongovidrio', 'rulos', 'medusa', 'pinzita']),
    ('plata', 'p15', 'Hasta $20.000', D + 'llaverito-manos.jpg', '50% 50%', 'Hasta 20 lucas: quedás bien y llegás a fin de mes', None),
    ('plata', 'p30', 'Hasta $30.000', D + 'brisita-muneca.jpg', '50% 50%', 'Hasta 30 lucas: el regalo que parece más caro', None),
    ('plata', 'p50', 'Hasta $50.000', S + 'correo-aereo-v.jpg', '50% 50%', 'Hasta 50 lucas: para alguien que te importa en serio', None),
    ('plata', 'pmas', 'Sin techo', S + 'cinco-en-el-fichin-v.jpg', '50% 50%', 'Sin techo: por esto no llego a fin de mes', None),
    ('onda', 'risa', 'Para reírse', S + 'llamada-en-espera-v.jpg', '50% 30%', '8 regalos que hacen reír antes de abrirlos', ['blind', 'medusa', 'flip', 'hongovidrio', 'llaverito', 'pinzita', 'nube', 'parlante']),
    ('onda', 'retro', 'Retro', P + 'teclado-2.jpg', '50% 50%', '4 regalos que parecen de los 80 y cargan por USB-C', ['teclado', 'camara', 'flip', 'parlante']),
    ('onda', 'brillan', 'Que brillan', P + 'nube-2.jpg', '50% 50%', '4 regalos que brillan más que tu ex en Instagram', ['lavamini', 'medusa', 'nube', 'hongovidrio']),
    ('onda', 'soplan', 'Que soplan', D + 'brisita-neon.jpg', '50% 50%', '4 ventiladores para regalar en pleno enero', ['brisa', 'brisita', 'cuellito', 'llaverito']),
    ('onda', 'cartera', 'Para la cartera', S + 'llaverito-bolso-de-marea-v.jpg', '50% 50%', '8 cositas que entran en la cartera (y en el presupuesto)', ['llaverito', 'espejo', 'brisita', 'neceser', 'rulos', 'pinzita', 'cuellito', 'blind']),
    ('onda', 'casa', 'Para la casa', P + 'alfombra-2.jpg', '50% 50%', '8 regalos para la casa que no son otra vela', ['alfombra', 'incienso', 'nube', 'lavamini', 'hongovidrio', 'flip', 'parlante', 'medusa']),
]
BUDGET = {'p15': (0, 20000), 'p30': (20001, 30000), 'p50': (30001, 50000), 'pmas': (50001, 10 ** 9)}


def gift_ids(key, ids):
    if ids:
        return ids
    lo, hi = BUDGET[key]
    r = sorted([p for p in ORDER if lo <= PR[p][2] <= hi], key=lambda p: PR[p][2])
    return r[:8] if len(r) >= 8 else r[:4]


def saves(p, key):  # a steady, made-up-looking number of hearts per cosita and guide
    return 37 + (sum(map(ord, p + key)) * 53) % 1900


def gift_card(p, key):
    name, short, price, _ = PR[p]
    out = STOCK[p] == 0
    return (f'<article class="gc gp" data-id="{p}"><figure>{im(pic(p), name)}'
            f'<button class="gc-h" type="button" aria-label="Guardar {esc(short)}" aria-pressed="false">♥</button></figure>'
            f'<div class="gc-t"><h4>{esc(short)}</h4><p>{esc(LINE[p])}</p>'
            f'<p class="gc-p"><b>{money(price)}</b><span class="gc-s mono">♥ <i>{saves(p, key)}</i> guardados</span></p>'
            f'<button class="btn sm add" type="button"{" disabled" if out else ""}>{"Vuelve en abril" if out else "Lo quiero"}</button></div></article>')


def gifts():
    ax = ''.join(f'<button class="ga{" on" if k == 0 else ""}" type="button" data-a="{a}">{esc(t)}</button>' for k, (a, t) in enumerate(GIFT_AX))
    tiles = ''.join(f'<button class="gt{" on" if k == 0 else ""}" type="button" data-a="{a}" data-g="{key}"{"" if a == "quien" else " hidden"}>'
                    f'<span class="gt-i">{im(src, lab, pos=pos)}</span><b>{esc(lab)}</b></button>'
                    for k, (a, key, lab, src, pos, h, ids) in enumerate(GIFTS))
    res = ''.join(f'<div class="gr{" on" if k == 0 else ""}" data-g="{key}"{"" if k == 0 else " hidden"}><div class="gr-h"><p class="mono">guía de regalos · {esc(lab.lower())}</p>'
                  f'<h3>{esc(h)}</h3></div><div class="gr-g">' + ''.join(gift_card(p, key) for p in gift_ids(key, ids)) + '</div></div>'
                  for k, (a, key, lab, src, pos, h, ids) in enumerate(GIFTS))
    return ('<section class="gift" id="regalos"><div class="sec-h left gift-h"><div><p class="mono">05 · para regalar</p>'
            '<h2>Por esto no llego a fin de mes<span class="dot">.</span></h2><p class="sec-s">Regalos para toda la gente que querés, y para la suegra. '
            'Elegí para quién, para cuándo, cuánta plata o qué onda, y te armamos la lista. Todos van con caja y moño si lo pedís.</p></div>'
            '<button class="btn gift-rnd" type="button">Sorprendeme</button></div>'
            f'<div class="gift-ax" role="tablist">{ax}</div><div class="gift-t">{tiles}</div><div class="gift-r">{res}</div></section>')


def gift_menu():
    cols = ''.join(f'<div><p class="mono">{esc(t)}</p>' + ''.join(f'<a href="#regalos" data-g="{key}">{esc(lab)}</a>' for a2, key, lab, *_ in GIFTS if a2 == a) + '</div>'
                   for a, t in GIFT_AX)
    return (f'<div class="mega" aria-label="Regalos"><div class="mega-in">{cols}<figure class="mega-ph">{im(S + "combo-regalo-v.jpg", "Cositas para regalar")}'
            '<figcaption><b>¿No sabés qué regalar?</b><a class="btn sm" href="#regalos" data-g="rnd">Sorprendeme</a></figcaption></figure></div></div>')


def wheel_svg():
    n = len(WHEEL)
    segs, labels = [], []
    for k, (t, c, ink) in enumerate(WHEEL):
        a0, a1 = math.radians(k * 360 / n - 90), math.radians((k + 1) * 360 / n - 90)
        x0, y0, x1, y1 = 100 + 98 * math.cos(a0), 100 + 98 * math.sin(a0), 100 + 98 * math.cos(a1), 100 + 98 * math.sin(a1)
        segs.append(f'<path d="M100 100 L{x0:.2f} {y0:.2f} A98 98 0 0 1 {x1:.2f} {y1:.2f}Z" fill="{COL[c]}"/>')
        mid = k * 360 / n + 180 / n
        words = t.split(' ')
        tsp = ''.join(f'<tspan x="0" dy="{0 if j == 0 else 11}">{esc(w)}</tspan>' for j, w in enumerate(words))
        labels.append(f'<g transform="rotate({mid:.1f} 100 100) translate(100 {38 - 5 * (len(words) - 1)})"><text fill="{COL[ink]}" text-anchor="middle">{tsp}</text></g>')
    return ('<svg class="wh" viewBox="0 0 200 200" aria-hidden="true"><g class="wh-g">' + ''.join(segs) + ''.join(labels)
            + '</g><circle cx="100" cy="100" r="98" fill="none" stroke="#141114" stroke-width="3"/></svg>')


def ruleta():
    return ('<section class="rul" id="ruleta"><div class="rul-t"><p class="mono">06 · la ruleta</p><h2>Girá.<br>Ganás seguro<span class="dot">.</span></h2>'
            '<p class="sec-s">Una vuelta por persona. Todas las porciones tienen premio, hasta la que dice "otra vuelta", '
            'que es un premio para los ansiosos.</p>'
            '<div class="rul-out" hidden><p class="mono">te tocó</p><p class="rul-p"></p>'
            '<form class="rul-f" novalidate><label for="rul-w">Tu WhatsApp, para guardarte el premio 48 h</label>'
            '<div class="fld"><input id="rul-w" type="tel" inputmode="tel" placeholder="11 5555 5555" autocomplete="tel"><button class="btn" type="submit">Guardármelo</button></div></form>'
            '<p class="rul-ok" hidden></p></div>'
            '<p class="mono rul-small">Una vuelta por persona por drop. <button class="lnk rul-reset" type="button">Girar de nuevo</button></p></div>'
            f'<div class="rul-w"><div class="wheel">{wheel_svg()}<span class="pin" aria-hidden="true"></span>'
            '<button class="spin" type="button">Girar</button></div></div></section>')


def tele():
    return ('<section class="tele" id="llame"><div class="tv"><div class="tv-s">' + im(D + 'neon-cereza.jpg', 'El Brisa bajo el neón')
            + '<span class="scan" aria-hidden="true"></span><span class="tv-live mono">● en vivo</span>'
            '<span class="tv-pr"><s>$54.900</s><b>$44.900</b></span></div><div class="tv-k"><i></i><i></i><i></i></div></div>'
            '<div class="tele-t"><p class="mono">07 · un mensaje de nuestros auspiciantes (nosotros)</p>'
            '<h2 class="tv-h">¡Llame<br>ya!</h2><p class="tv-n">0800-COSITAS</p>'
            '<p class="tv-q">¿Cansada de ventiladores que pesan como una heladera? ¿Harta de lámparas sin personalidad? '
            '<b>¡Se terminó!</b></p><p class="tv-mas">Pero espere, <span>hay más</span></p>'
            '<ul class="tv-l"><li>+ un llaverito de regalo</li><li>+ envío gratis a todo el país</li><li>+ caja con moño, sin cargo</li></ul>'
            '<a class="btn big" href="#gondola">Lo quiero ya</a><p class="mono tv-f">*El 0800 es un chiste. Escribinos por WhatsApp, que atendemos de verdad.</p></div>'
            '<div class="tv-tk" aria-hidden="true"><div>' + ('<span>LLAME YA · 0800-COSITAS · PERO ESPERE, HAY MÁS · </span>' * 6) + '</div></div></section>')


def fila():
    return ('<section class="fila" id="fila"><div class="fl-t"><p class="mono">08 · la fila</p><h2>Tu lugar<br>en la fila<span class="dot">.</span></h2>'
            '<p class="sec-s">El drop 02 tiene 300 unidades y 1.284 personas esperando. Hacé la cuenta. '
            'Cada amiga que entra con tu link te pasa diez lugares adelante.</p>'
            '<ul class="fl-r"><li><b>Top 50</b> 15% off en todo el drop</li><li><b>Top 10</b> envío gratis y caja con moño</li><li><b>El #1</b> el drop entero, de regalo</li></ul></div>'
            '<div class="tk"><div class="tk-h"><span class="mono">Cositas Lindas Co. · drop 02</span>' + flor('tf') + '</div>'
            '<p class="mono">tu número</p><p class="tk-n">#<span class="fl-n">0214</span></p>'
            '<div class="tk-bar"><i class="fl-bar"></i></div><p class="mono tk-s"><span class="fl-left">214</span> personas adelante · abre el jueves 20 h</p>'
            '<div class="tk-b"><button class="btn fl-inv" type="button">Invitar a una amiga (+10)</button><button class="btn ghost fl-copy" type="button">Copiar mi link</button></div>'
            '<p class="tk-msg mono" aria-live="polite"></p>'
            f'<figure class="tk-ph">{im(D + "club-del-viento.jpg", "Dos amigos con sus cositas", pos="50% 60%")}</figure></div></section>')


def quiz():
    qs = ''.join(f'<fieldset class="qz-q{" on" if k == 0 else ""}" data-k="{k}"><legend><span class="mono">{k + 1}/3</span> {esc(q)}</legend>'
                 + ''.join(f'<button type="button" data-v="{v}">{esc(t)}</button>' for t, v in opts) + '</fieldset>' for k, (q, opts) in enumerate(QUIZ))
    return ('<section class="quiz" id="quiz"><div class="sec-h"><p class="mono">09 · test serio</p><h2>¿Qué cosita sos?</h2>'
            '<p class="sec-s">Tres preguntas. Cero ciencia. Mucha precisión.</p></div>'
            f'<div class="qz"><div class="qz-qs">{qs}</div><div class="qz-r" hidden><figure><img alt=""></figure><div><p class="mono">el resultado</p><h3></h3><p class="qz-l"></p>'
            '<p class="pr"><b></b></p><div class="qz-b"><button class="btn add" type="button">La quiero</button><button class="btn ghost qz-again" type="button">Otra vez</button></div></div></div></div></section>')


def reviews():
    cards = ''.join(
        f'<figure class="rv" style="--c:var(--{["mostaza", "chicle", "cielo", "menta", "lila", "durazno"][k]})"><blockquote>“{esc(t)}”</blockquote>'
        f'<figcaption>{im(f"media/caras/{k + 1}.jpg", n, "face")}<span><b>{esc(n)}</b><i>{esc(w)} · compró {esc(PR[p][1].lower())}</i></span>{stars()}</figcaption>'
        f'<span class="rv-p">{im(pic(p), PR[p][0])}</span></figure>' for k, (n, w, p, t) in enumerate(REVIEWS))
    return ('<section class="revs" id="resenas"><div class="sec-h"><p class="mono">10 · lo que dicen</p><h2>4,9 de 5<span class="dot">.</span> '
            '<span class="soft">y el 0,1 fue el correo.</span></h2></div>'
            f'<div class="rv-g">{cards}</div></section>')


def club():
    return ('<section class="club" id="club"><figure class="club-ph">' + im(D + 'siesta-limpia.jpg', 'Siesta con la Brisita', pos='50% 58%') + f'<span class="club-lg" aria-hidden="true">{LOGO}</span></figure>'
            '<div class="club-t"><p class="mono">11 · el club cosita</p><h2>Enterate<br>antes que tu<br>amiga envidiosa<span class="dot">.</span></h2>'
            '<ul><li>Te avisamos 24 h antes que al resto</li><li>10% en todo, siempre</li><li>Una cosita de regalo en tu cumple</li></ul>'
            '<form class="club-f" novalidate><label for="cl-w" class="sr">Tu WhatsApp o tu mail</label><div class="fld"><input id="cl-w" type="text" placeholder="Tu WhatsApp o tu mail">'
            '<button class="btn" type="submit">Quiero entrar</button></div><p class="club-ok mono" hidden>Adentro. Te escribimos antes del jueves.</p></form></div></section>')


def footer():
    cols = [('Tienda', [('Drops', '#drops'), ('Góndola', '#gondola'), ('Regalos', '#regalos'), ('Categorías', '#categorias')]),
            ('Jugar', [('Ruleta', '#ruleta'), ('La fila', '#fila'), ('¿Qué cosita sos?', '#quiz')]),
            ('Ayuda', [('Envíos y cambios', '#club'), ('WhatsApp', '#club'), ('Instagram', 'https://www.instagram.com/')])]
    c = ''.join(f'<div><p class="mono">{t}</p>' + ''.join(f'<a href="{h}">{esc(x)}</a>' for x, h in ls) + '</div>' for t, ls in cols)
    return (f'<footer class="ft"><div class="ft-c">{c}<div class="ft-pay"><p class="mono">Pagás como quieras</p><span class="pay g">3 cuotas sin interés</span>'
            '<span class="pay b">10% por transferencia</span></div></div>'
            f'<p class="ft-w" aria-label="Cositas Lindas Co.">{LOGO}</p>'
            '<p class="ft-s mono">Cositas Lindas Co. · Buenos Aires · drops todos los jueves</p></footer>')


def floating():
    return ('<div class="pill" aria-label="Próximo drop"><span class="mono">drop 02 en</span><b class="pill-cd">00:00:00</b><a class="btn sm" href="#club">Avisame</a></div>'
            '<a class="wa" href="#club" aria-label="Escribinos por WhatsApp"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3.2a8.8 8.8 0 0 0-7.6 13.2L3.2 20.8l4.5-1.2A8.8 8.8 0 1 0 12 3.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/><path d="M9 8.5c0 3.5 2.800 6.5 6.500 6.500l.9-1.700-1.900-.9-.9.8c-1.100-.5-2.100-1.500-2.600-2.600l.8-.9-.9-1.900z" fill="currentColor"/></svg></a>'
            '<div class="toast" aria-live="polite"><img alt="" class="face"><p><b></b><span></span></p></div>'
            '<div class="pop" role="dialog" aria-modal="true" aria-labelledby="pop-h" hidden><div class="pop-b"><button class="pop-x" type="button" aria-label="Cerrar">×</button>'
            f'<figure>{im(D + "brisita-naranja.jpg", "La Brisita en la mano")}</figure><div class="pop-t"><p class="mono">pará, pará</p>'
            '<h2 id="pop-h">¿Te vas<br>así nomás?</h2><p>Te regalamos <b>10% en tu primera cosita</b>. No es por lástima, es marketing.</p>'
            '<p class="pop-code"><span>COSITA10</span><button class="lnk pop-copy" type="button">copiar</button></p>'
            '<form class="pop-f" novalidate><label for="pop-m" class="sr">Tu mail</label><input id="pop-m" type="email" placeholder="tu@mail.com"><button class="btn" type="submit">Quiero mi 10%</button></form>'
            '<button class="lnk pop-no" type="button">No, gracias, me gusta pagar de más</button><p class="pop-ok mono" hidden>Listo, es tuyo. Usalo cuando quieras.</p></div></div></div>'
            '<aside class="drawer" aria-label="Tu bolsa" hidden><div class="dr-b"><div class="dr-h"><h2>Tu bolsa</h2><button class="pop-x dr-x" type="button" aria-label="Cerrar">×</button></div>'
            '<ul class="dr-l"></ul><p class="dr-e">Vacía. Como la góndola el jueves a las 20:09.</p><div class="dr-f"><p class="dr-t"><span>Total</span><b>$0</b></p>'
            '<p class="mono dr-free"></p><a class="btn" href="#club">Ir a pagar</a><button class="lnk dr-clear" type="button">Vaciar</button></div></div></aside>')


def page():
    data = {'p': {p: {'n': PR[p][1], 'name': PR[p][0], 'price': PR[p][2], 'img': pic(p), 'line': LINE[p]} for p in PR},
            'q': QRES, 'w': [w[0] for w in WHEEL],
            'toasts': [['Caro', 'Palermo', 'lavamini'], ['Juli', 'Rosario', 'espejo'], ['Meli', 'Caballito', 'flip'], ['Sofi', 'La Plata', 'brisita'],
                       ['Tomi', 'Córdoba', 'llaverito'], ['Flor', 'Mendoza', 'medusa'], ['Agus', 'Mar del Plata', 'camara'], ['Lu', 'Tigre', 'nube']]}
    title = 'Cositas Lindas Co. · la tienda de drops'
    desc = 'Cositas lindas, raras y chiquitas que llegan de a tandas y se agotan. Ocho drops, la ruleta, la fila y el club.'
    head = ('<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex"><meta name="theme-color" content="#FFF3E0">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{OG}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            f'{FONTS}<link href="https://fonts.googleapis.com/css2?family=Jost:wght@600;800;900&display=swap" rel="stylesheet">'
            f'<link rel="stylesheet" href="site/drop.css?v={V}"></head>\n<body class="dp-site">\n')
    body = (ann() + header() + '<main>' + hero() + perks() + bigwords() + drops() + gondola() + categories() + gifts() + ruleta() + tele()
            + fila() + quiz() + reviews() + club() + '</main>' + footer() + floating())
    tail = (f'\n<script id="dp-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>'
            f'\n<script src="site/drop.js?v={V}" defer></script>'
            '\n<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')
    return head + body + tail


if __name__ == '__main__':
    with open(os.path.join(HERE, OUT), 'w') as f:
        f.write(page())
    print('wrote', OUT)
