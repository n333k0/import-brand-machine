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
V = '7'  # bump when site/drop.css or site/drop.js change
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
# the face photos (media/caras/N.jpg): 1, 3, 5, 7 women; 2, 4, 6 men; 8 an older woman. A name always gets a face of its gender.
FACE = {'Caro': 1, 'Juli': 3, 'Meli': 5, 'Sofi': 7, 'Tomi': 2, 'Flor': 8, 'Agus': 4, 'Lu': 3}
TOASTS = [['Caro', 'Palermo', 'lavamini'], ['Juli', 'Rosario', 'espejo'], ['Meli', 'Caballito', 'flip'], ['Sofi', 'La Plata', 'brisita'],
          ['Tomi', 'Córdoba', 'llaverito'], ['Flor', 'Mendoza', 'medusa'], ['Agus', 'Mar del Plata', 'camara'], ['Lu', 'Tigre', 'nube']]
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
    ('plata', 'p15', 'Hasta 20 lucas', D + 'llaverito-manos.jpg', '50% 50%', 'Hasta 20 lucas: quedás bien y llegás a fin de mes', None),
    ('plata', 'p30', 'Hasta 30 lucas', D + 'brisita-muneca.jpg', '50% 50%', 'Hasta 30 lucas: el regalo que parece más caro', None),
    ('plata', 'p50', 'Hasta 50 lucas', S + 'correo-aereo-v.jpg', '50% 50%', 'Hasta 50 lucas: para alguien que te importa en serio', None),
    ('plata', 'pmas', 'Sin techo', S + 'brisa-servicio-a-la-habitacion-v.jpg', '50% 55%', 'Sin techo: por esto no llego a fin de mes', None),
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
        f'<figcaption>{im(f"media/caras/{FACE.get(n, 7)}.jpg", n, "face")}<span><b>{esc(n)}</b><i>{esc(w)} · compró {esc(PR[p][1].lower())}</i></span>{stars()}</figcaption>'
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
            'order': ORDER, 'g': {key: ids for a, key, lab, src, pos, h, ids in GIFTS if a == 'quien'},
            'q': QRES, 'w': [w[0] for w in WHEEL],
            'toasts': [t + [FACE[t[0]]] for t in TOASTS]}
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


# =================================================================================================================
# ten more shops of this kind: drop-v013.html … drop-v022.html (owner, 2026-12-03: "probando diferentes headers…
# mandale mecha, jugá fuerte"). Same data, same bag, same JS; each one has its own header (from the header library in
# headers-v001.html and socio-v001.html, all straight and still), its own palette, its own section order, its own joke
# category names and its own way of putting the gift guides to work. One run of this file writes v001 and v013–v022.
# =================================================================================================================
SH, SP = 'media/socio/h/', 'media/socio/p/'
DOT, DESDE, ON = '<span class="dot">.</span>', '<i class="mono">desde</i>', ' class="on"'
GOND_L = 'Veinte cositas, precios de verdad, stock de verdad. Lo que dice "quedan 4" es porque quedan 4.'
CAT_KEYS = ['aire', 'luz', 'escritorio', 'tech', 'pelo', 'casa', 'viaje', 'sorpresa']
CAT_PH = {k: src for k, n, src, c, s in CATS}
CAT_COL = {k: c for k, n, src, c, s in CATS}
COMBOS = [('Combo oficina', 'Para fingir productividad con estilo', ['flip', 'teclado', 'pinzita'], 'cielo'),
          ('Combo siesta', 'Para no hacer nada, pero divina', ['brisita', 'nube', 'rulos'], 'lila'),
          ('Combo cartera', 'Para salir y volver igual de linda', ['llaverito', 'espejo', 'neceser'], 'durazno')]
BEST = [('brisa', 412), ('lavamini', 287), ('flip', 251), ('brisita', 236), ('espejo', 198)]
PEOPLE = ['mama', 'abuela', 'amiga', 'pareja', 'oficina', 'vos']


def tr(p):  # the transfer price: 10% off, rounded down to the hundred
    return int(p * 0.9 / 100) * 100


def cuota(p):
    return int(math.ceil(p / 30.0)) * 10


def combo_price(ids):
    return int(round(sum(PR[p][2] for p in ids) * 0.85 / 1000.0)) * 1000 - 100


def pbox(price, frm=False, w=None):
    w = w or was(price)
    return (f'<div class="xp">{DESDE if frm else ""}<b>{money(price)}</b><s>{money(w)}</s>'
            f'<span class="off">-{round((1 - price / w) * 100)}%</span></div>'
            f'<div class="xpay"><span class="q">3 cuotas sin interés de {money(cuota(price))}</span><span class="t">{money(tr(price))} por transferencia</span></div>')


def pict(base, pd='50% 50%', pm='50% 50%', alt='', eager=True, folder=S):
    """a campaign photo: the horizontal cut on computers, the vertical one on phones"""
    mv = f'{folder}{base}-v.jpg' if os.path.exists(os.path.join(HERE, f'{folder}{base}-v.jpg')) else f'{folder}{base}-h.jpg'
    return (f'<picture><source media="(max-width:900px)" srcset="{mv}"><img src="{folder}{base}-h.jpg" alt="{esc(alt)}" '
            f'style="--pd:{pd};--pm:{pm}"' + ('' if eager else ' loading="lazy"') + ' decoding="async"></picture>')


def xtext(h, tag='h1'):
    b1 = (f'<button class="btn add-h" type="button" data-add="{h["pid"]}">Sumar a la bolsa</button>' if h.get('pid')
          else f'<a class="btn" href="{h.get("href", "#gondola")}">{esc(h.get("btn", "Ver todo"))}</a>')
    b2 = f'<a class="btn ghost" href="{h.get("href2", "#gondola")}">{esc(h.get("btn2", "Ver las veinte"))}</a>'
    return (f'<p class="mono xk">{flor("kf")} {esc(h["kick"])}</p><{tag} class="xt">{h["title"]}</{tag}><p class="xl">{esc(h["line"])}</p>'
            f'{pbox(h["price"], h.get("frm", False), h.get("was"))}<div class="xb">{b1}{b2}</div>'
            f'<p class="proof">{stars()} <b>4,9</b> · 1.284 reseñas</p>')


def countdown(lab='Próximo drop'):
    cd = ''.join(f'<span><b data-cd="{u}">00</b><i>{l}</i></span>' for u, l in [('d', 'días'), ('h', 'horas'), ('m', 'min'), ('s', 'seg')])
    return f'<div class="cd"><span class="mono cd-l">{esc(lab)}</span><div class="cd-n">{cd}</div></div>'


def pcard(p, rank=None, extra=''):
    name, short, price, _ = PR[p]
    s = STICK.get(p)
    stk = STOCK[p]
    out = stk == 0
    bar = '' if out else f'<span class="stk"><i style="width:{max(8, min(100, stk * 3))}%"></i></span><span class="mono stk-l">{"quedan " + str(stk) if stk < 12 else "hay stock"}</span>'
    lab = (f'<span class="sk rk">Nº{rank}</span>' if rank else (f'<span class="sk" style="--c:var(--{s[1]})">{esc(s[0])}</span>' if s else ''))
    return (f'<article class="gp{" out" if out else ""}" data-cat="{CAT[p]}" data-id="{p}" data-pr="{price}"><figure>{im(pic(p), name)}{lab}</figure>'
            f'<div class="gp-t"><h3>{esc(short)}</h3><p>{esc(LINE[p])}</p>{extra}'
            f'<p class="pr"><s>{money(was(price))}</s><b>{money(price)}</b><span class="off">-{round((1 - price / was(price)) * 100)}%</span></p>{bar}'
            f'<button class="btn sm add" type="button"{" disabled" if out else ""}>{"Agotado" if out else "Sumar a la bolsa"}</button></div></article>')


def xsec(kick, title, line='', left=False, extra=''):
    return (f'<div class="sec-h{" left" if left else ""} xs-h"><div><p class="mono">{esc(kick)}</p><h2>{title}</h2>'
            + (f'<p class="sec-s">{esc(line)}</p>' if line else '') + f'</div>{extra}</div>')


# ---- the ten headers ----------------------------------------------------------------------------------------------
def h_card(v):
    h = v['h']
    return (f'<section class="xh xh-card side-{h.get("side", "r")}" id="top"><figure class="xh-ph">{pict(h["ph"], h["pd"], h["pm"], h["alt"])}</figure>'
            f'<div class="xh-c" style="--c:var(--{h["cc"]})">{xtext(h)}</div></section>')


def h_split(v):
    h = v['h']
    return (f'<section class="xh xh-split" id="top"><div class="xh-c" style="--c:var(--{h["cc"]})">{xtext(h)}</div>'
            f'<figure class="xh-ph">{pict(h["ph"], h["pd"], h["pm"], h["alt"])}</figure></section>')


def h_trip(v):
    h = v['h']
    cols = ''.join(f'<figure class="xh-tp">{im(S + f + "-v.jpg", PR[p][0], pos=pos, eager=True)}'
                   f'<a class="tg" href="#gondola" style="--c:var(--{c})"><b>{esc(PR[p][1])}</b> {money(PR[p][2])}</a></figure>'
                   for f, pos, p, c in h['cols'])
    return (f'<section class="xh xh-trip" id="top"><div class="xh-c" style="--c:var(--{h["cc"]})">{xtext(h)}</div>'
            f'<div class="xh-tps">{cols}</div></section>')


def h_giant(v):
    h = v['h']
    row = ''.join(f'<a class="xg-c" href="#p-{p}"><span class="xg-i">{im(pic(p), PR[p][0], eager=True)}</span><b>{esc(PR[p][1])}</b>'
                  f'<span class="xg-p"><s>{money(was(PR[p][2]))}</s> {money(PR[p][2])}</span></a>' for p in h['row'])
    return (f'<section class="xh xh-giant" id="top"><p class="mono xk">{flor("kf")} {esc(h["kick"])}</p>'
            f'<h1 class="xg-w"><span class="xg-dk"><span class="fitw">cositas lindas</span></span><span class="xg-mo"><span class="fitw">cositas</span><span class="fitw">lindas</span></span></h1>'
            f'<div class="xg-m"><p class="xl">{esc(h["line"])}</p>{pbox(h["price"], True)}<div class="xb"><a class="btn" href="#gondola">Ver las veinte</a>'
            f'<a class="btn ghost" href="#buscador">Buscar un regalo</a></div></div><div class="xg-row">{row}</div></section>')


def h_bento(v):
    h = v['h']
    tiles = ''.join(f'<a class="bt-p" href="#p-{p}" style="--c:var(--{c})"><span class="bt-i">{im(pic(p), PR[p][0], eager=True)}</span>'
                    f'<span class="bt-t"><b>{esc(PR[p][1])}</b><span><s>{money(was(PR[p][2]))}</s> {money(PR[p][2])}</span></span></a>'
                    for p, c in h['tiles'])
    return (f'<section class="xh xh-bento" id="top"><div class="bt-a"><p class="mono xk">{flor("kf")} {esc(h["kick"])}</p><h1 class="xt">{h["title"]}</h1>'
            f'<p class="xl">{esc(h["line"])}</p>{countdown("Abre en")}<div class="bt-q"><span class="mono">quedan 112 de 300 lugares</span><span class="stk"><i style="width:37%"></i></span></div>'
            f'{pbox(h["price"], True)}<div class="xb"><a class="btn inv" href="#gondola">Reservar mi lugar</a></div></div>'
            f'<figure class="bt-ph">{pict(h["ph"], h["pd"], h["pm"], h["alt"])}</figure><div class="bt-ps">{tiles}</div></section>')


def h_pola(v):
    h = v['h']
    pols = ''.join(f'<figure class="pl">{im(S + f + "-v.jpg", PR[p][0], pos=pos, eager=True)}<figcaption><b>{esc(PR[p][1])}</b> {money(PR[p][2])}</figcaption></figure>'
                   for f, pos, p in h['pols'])
    return (f'<section class="xh xh-pola" id="top"><div class="pl-t" style="--c:var(--{h["tc"]})">{pols}</div>'
            f'<div class="xh-c" style="--c:var(--{h["cc"]})">{xtext(h)}</div></section>')


def h_count(v):
    h = v['h']
    return (f'<section class="xh xh-count" id="top"><figure class="xh-ph">{pict(h["ph"], h["pd"], h["pm"], h["alt"])}</figure>'
            f'<div class="xc-bar"><div class="xc-t"><p class="mono xk">{flor("kf")} {esc(h["kick"])}</p><h1 class="xt">{h["title"]}</h1><p class="xl">{esc(h["line"])}</p></div>'
            f'<div class="xc-m">{countdown("Se termina en")}<div class="xc-q"><span class="mono">quedan 37 de 300</span><span class="stk"><i style="width:12%"></i></span>'
            f'<span class="proof">{stars()} <b>4,9</b> · 1.284 reseñas</span></div></div><div class="xc-p">{pbox(h["price"])}'
            f'<button class="btn add-h" type="button" data-add="{h["pid"]}">Sumar a la bolsa</button></div></div></section>')


def h_shelf(v):
    h = v['h']
    def row(ids):
        return '<div class="sh-row">' + ''.join(
            f'<a class="sh-i" href="#p-{p}"><span class="sh-im">{im(pic(p), PR[p][0], eager=True)}</span><span class="sh-tag">{money(PR[p][2])}</span>'
            f'<b>{esc(PR[p][1])}</b></a>' for p in ids) + '</div><div class="sh-board" aria-hidden="true"></div>'
    return (f'<section class="xh xh-shelf" id="top"><div class="sh-h"><p class="mono xk">{flor("kf")} {esc(h["kick"])}</p>'
            f'<h1 class="sh-sign">{h["title"]}</h1><p class="xl">{esc(h["line"])}</p>{pbox(h["price"], True)}'
            f'<div class="xb"><a class="btn" href="#gondola">Ver la góndola entera</a><a class="btn ghost" href="#combos">Armar un combo</a></div></div>'
            f'<div class="sh-sh">{row(h["r1"])}{row(h["r2"])}</div></section>')


def h_stick(v):
    h = v['h']
    return (f'<section class="xh xh-stick" id="top"><figure class="xh-ph">{pict(h["ph"], h["pd"], h["pm"], h["alt"])}</figure>'
            f'<div class="xh-c">{xtext(h)}<span class="xs-st" aria-hidden="true">{flor("sf")}<em>{money(h["price"])}<small>en 3 cuotas</small></em></span></div></section>')


def h_slider(v):
    sl = []
    for s in v['h']['slides']:
        kind = s['kind']
        tx = xtext(s, 'h1' if not sl else 'h2')
        if kind == 'panel':
            sl.append(f'<div class="xsl-s k-panel"><div class="xh-c" style="--c:var(--{s["cc"]})">{tx}</div><figure class="xh-ph">{pict(s["ph"], s["pd"], s["pm"], s["alt"], not sl)}</figure></div>')
        else:
            sl.append(f'<div class="xsl-s k-{kind} side-{s.get("side", "r")}"><figure class="xh-ph">{pict(s["ph"], s["pd"], s["pm"], s["alt"], not sl)}</figure>'
                      f'<div class="xh-c" style="--c:var(--{s["cc"]})">{tx}</div></div>')
    dots = ''.join(f'<button type="button" aria-label="Ir a la {k + 1}"{ON if k == 0 else ""}></button>' for k in range(len(sl)))
    return (f'<section class="xh xh-slider" id="top"><div class="xsl"><div class="xsl-v"><div class="xsl-t">{"".join(sl)}</div></div>'
            f'<div class="xsl-c"><button class="xsl-p" type="button" aria-label="Anterior">←</button><span class="xsl-d">{dots}</span>'
            f'<button class="xsl-n" type="button" aria-label="Siguiente">→</button></div></div></section>')


HEROS = {'card': h_card, 'split': h_split, 'trip': h_trip, 'giant': h_giant, 'bento': h_bento, 'pola': h_pola,
         'count': h_count, 'shelf': h_shelf, 'stick': h_stick, 'slider': h_slider}


# ---- merchandising blocks -----------------------------------------------------------------------------------------
def s_best(v):
    cards = ''.join(pcard(p, k + 1, f'<p class="mono sold">{n} vendidos esta semana</p>') for k, (p, n) in enumerate(BEST))
    return (f'<section class="xbest" id="mas">{xsec("los que más se llevan", v["t_best"] + DOT, "Los cinco que más salieron esta semana. Si dudás, empezá por acá.")}'
            f'<div class="xrow">{cards}</div></section>')


def s_gond(v):
    names = v['cats']
    tabs = '<button class="tab on" data-f="all" type="button">Todo</button>' + ''.join(
        f'<button class="tab" data-f="{k}" type="button">{esc(names[k])}</button>' for k in CAT_KEYS)
    chips = ''
    if v.get('chips'):
        chips = '<div class="pchips"><span class="mono">cuánta plata:</span>' + ''.join(
            f'<button class="pchip{" on" if lo == 0 and hi > 10 ** 8 else ""}" type="button" data-lo="{lo}" data-hi="{hi}">{esc(t)}</button>'
            for t, lo, hi in [('Toda', 0, 999999999), ('Hasta 20 lucas', 0, 20000), ('Hasta 30 lucas', 0, 30000),
                              ('Hasta 50 lucas', 0, 50000), ('Sin techo', 50001, 999999999)]) + '</div>'
    cards = ''.join(pcard(p).replace('<article class="gp', f'<article id="p-{p}" class="gp', 1) for p in v.get('order_p', ORDER))
    return (f'<section class="gond" id="gondola">{xsec("la góndola", v["t_gond"] + DOT, GOND_L, True)}'
            f'<div class="tabs" role="tablist">{tabs}</div>{chips}<div class="g-grid">{cards}</div></section>')


def s_cats(v):
    names = v['cats']
    rows = ''.join(
        f'<a class="cm-r" href="#gondola" data-f="{k}" data-src="{CAT_PH[k]}" style="--c:var(--{CAT_COL[k]})"><span class="cm-i">{im(CAT_PH[k], names[k])}</span>'
        f'<span class="cm-n">{esc(names[k])}</span><span class="mono cm-k">{sum(1 for x in CAT.values() if x == k):02d}</span>'
        '<span class="cm-a" aria-hidden="true">→</span></a>' for k in CAT_KEYS)
    return (f'<section class="cats xcats" id="categorias">{xsec("por dónde empezar", "Elegí tu<br>vicio" + DOT, "", True)}'
            f'<div class="cm">{rows}</div><figure class="cm-ph" aria-hidden="true"><img alt=""></figure></section>')


def s_gift(v):
    axes = v.get('axes', [a for a, t in GIFT_AX])
    ax = ''.join(f'<button class="ga{" on" if k == 0 else ""}" type="button" data-a="{a}">{esc(t)}</button>' for k, (a, t) in enumerate(GIFT_AX) if a in axes)
    first = next(key for a, key, *_ in GIFTS if a == axes[0])
    tiles = ''.join(f'<button class="gt{" on" if key == first else ""}" type="button" data-a="{a}" data-g="{key}"{"" if a == axes[0] else " hidden"}>'
                    f'<span class="gt-i">{im(src, lab, pos=pos)}</span><b>{esc(lab)}</b></button>'
                    for a, key, lab, src, pos, h, ids in GIFTS if a in axes)
    res = ''.join(f'<div class="gr{" on" if key == first else ""}" data-g="{key}"{"" if key == first else " hidden"}><div class="gr-h"><p class="mono">guía de regalos · {esc(lab.lower())}</p>'
                  f'<h3>{esc(h)}</h3></div><div class="gr-g">' + ''.join(gift_card(p, key) for p in gift_ids(key, ids)) + '</div></div>'
                  for a, key, lab, src, pos, h, ids in GIFTS if a in axes)
    axrow = f'<div class="gift-ax" role="tablist">{ax}</div>' if len(axes) > 1 else '<div class="gift-ax"></div>'
    return (f'<section class="gift" id="regalos"><div class="sec-h left gift-h xs-h"><div><p class="mono">para regalar</p>'
            f'<h2>{v["t_gift"]}<span class="dot">.</span></h2><p class="sec-s">{esc(v.get("l_gift", "Elegí y te armamos la lista. Todos van con caja y moño si lo pedís."))}</p></div>'
            f'<button class="btn gift-rnd" type="button">Sorprendeme</button></div>{axrow}<div class="gift-t">{tiles}</div><div class="gift-r">{res}</div></section>')


def s_ticket(v):
    keys = v.get('tickets', ['amiga', 'oficina', 'vos', 'pmas'])
    G = {key: (lab, h, gift_ids(key, ids)) for a, key, lab, src, pos, h, ids in GIFTS}
    tabs = ''.join(f'<button class="tkt-tab{" on" if k == 0 else ""}" type="button">{esc(G[key][0])}</button>' for k, key in enumerate(keys))
    recs = ''
    for k, key in enumerate(keys):
        lab, h, ids = G[key]
        ids = ids[:6]
        tot = sum(PR[p][2] for p in ids)
        lines = ''.join(f'<li><span>{esc(PR[p][1])}</span><i></i><b>{money(PR[p][2])}</b></li>' for p in ids)
        recs += (f'<div class="tkt-r"{"" if k == 0 else " hidden"}><p class="tkt-top">{LOGO}<span class="mono">ticket nº 00{214 + k * 37} · para: {esc(lab.lower())}</span></p>'
                 f'<ul>{lines}</ul><p class="tkt-s"><span>Subtotal</span><b>{money(tot)}</b></p><p class="tkt-s"><span>Descuento por quererte (10% transferencia)</span><b>-{money(tot - tr(tot))}</b></p>'
                 f'<p class="tkt-t"><span>Total</span><b>{money(tr(tot))}</b></p><p class="mono tkt-v">vuelto: $0 · no llego a fin de mes · gracias, vuelva prontos</p>'
                 f'<button class="btn" type="button" data-add="{" ".join(p for p in ids if STOCK[p])}">Sumar todo a la bolsa</button></div>')
    return (f'<section class="tkt" id="ticket"><div class="tkt-in"><div class="tkt-l">{xsec("el ticket de la vergüenza", v.get("t_ticket", "Por esto no<br>llego a fin<br>de mes") + DOT, "Elegí para quién y mirá el ticket. Spoiler: vale cada peso.", True)}'
            f'<div class="tkt-tabs">{tabs}</div></div><div class="tkt-p">{recs}</div></div></section>')


def s_sueldo(v):
    ids = ['brisita', 'llaverito', 'espejo', 'flip', 'lavamini', 'camara', 'teclado', 'nube', 'medusa', 'parlante', 'rulos', 'hongovidrio']
    chips = ''.join(f'<button class="sld-c" type="button" aria-pressed="false" data-id="{p}" data-pr="{PR[p][2]}">{im(pic(p), PR[p][0])}<b>{esc(PR[p][1])}</b><span>{money(PR[p][2])}</span></button>' for p in ids)
    return (f'<section class="sld" id="sueldo"><div class="sld-in">{xsec("simulador sin culpa", "Dilapido<br>mi sueldo" + DOT, "Poné cuánto cobrás, tocá lo que te llevarías y mirá cuánto del sueldo se va en cositas lindas.", True)}'
            f'<div class="sld-b"><label class="sld-r"><span class="mono">mi sueldo</span><b class="sld-v">$900.000</b>'
            f'<input type="range" min="300000" max="3000000" step="50000" value="900000" aria-label="Tu sueldo"></label>'
            f'<div class="sld-g">{chips}</div><div class="sld-meter"><p><span class="mono">en la bolsa</span><b class="sld-t">$0</b><span class="sld-pct">0%</span></p>'
            f'<span class="sld-bar"><i></i></span><p class="sld-m"></p><button class="btn sld-add" type="button">Sumar lo elegido</button></div></div></div></section>')


def s_finder(v):
    G = {key: (lab, src, pos) for a, key, lab, src, pos, h, ids in GIFTS}
    who = ''.join(f'<button class="gfd-w" type="button" data-who="{k}"><span>{im(G[k][1], G[k][0], pos=G[k][2])}</span><b>{esc(G[k][0])}</b></button>' for k in PEOPLE)
    money_ = ''.join(f'<button class="btn ghost" type="button" data-max="{m}">{esc(t)}</button>' for t, m in
                     [('Hasta 20 lucas', 20000), ('Hasta 30 lucas', 30000), ('Hasta 50 lucas', 50000), ('Sin techo', 999999999)])
    return (f'<section class="gfd" id="buscador"><div class="gfd-in">{xsec("el buscador de regalos", v.get("t_finder", "¿Para quién<br>es el regalo?") + DOT, "Dos preguntas y te damos la lista. Sin vueltas, sin bata.")}'
            f'<div class="gfd-s"><p class="mono">1/2 · para quién</p><div class="gfd-ws">{who}</div></div>'
            f'<div class="gfd-s" hidden><p class="mono">2/2 · cuánta plata</p><div class="gfd-ms">{money_}</div><button class="lnk gfd-back" type="button">volver</button></div>'
            f'<div class="gfd-r" hidden><h3 class="gfd-h"></h3><div class="gfd-g"></div><button class="lnk gfd-back" type="button">buscar otro regalo</button></div></div></section>')


def s_combos(v):
    cards = ''
    for t, l, ids, c in COMBOS:
        tot = sum(PR[p][2] for p in ids)
        pr = combo_price(ids)
        ph = ''.join(f'<span>{im(pic(p), PR[p][0])}</span>' for p in ids)
        cards += (f'<article class="cb" style="--c:var(--{c})"><div class="cb-ph">{ph}</div><h3>{esc(t)}</h3><p>{esc(l)}</p>'
                  f'<p class="cb-l">{" + ".join(esc(PR[p][1]) for p in ids)}</p><p class="pr"><s>{money(tot)}</s><b>{money(pr)}</b><span class="off">-15%</span></p>'
                  f'<button class="btn" type="button" data-add="{" ".join(ids)}">Sumar el combo</button></article>')
    return f'<section class="cbs" id="combos">{xsec("de a tres sale mejor", "Armá tu<br>combo" + DOT, "Tres cositas que se llevan bien, 15% menos. Como las amigas, pero más baratas.")}<div class="cb-g">{cards}</div></section>'


def s_agota(v):
    ids = sorted([p for p in ORDER if 0 < STOCK[p] < 12], key=lambda p: STOCK[p])[:4]
    cards = ''.join(f'<article class="ag gp" data-id="{p}"><figure>{im(pic(p), PR[p][0])}</figure><div class="ag-t"><p class="ag-n">quedan <b>{STOCK[p]}</b></p>'
                    f'<span class="stk"><i style="width:{STOCK[p] * 8}%"></i></span><h3>{esc(PR[p][1])}</h3><p class="pr"><s>{money(was(PR[p][2]))}</s><b>{money(PR[p][2])}</b></p>'
                    f'<button class="btn sm add" type="button">Sumar a la bolsa</button></div></article>' for p in ids)
    return f'<section class="agota" id="seagota">{xsec("lo que se agota", "Corré" + DOT, "Lo que queda en la góndola de estas cuatro cabe en una mano. Literal.")}<div class="ag-g">{cards}</div></section>'


def s_compare(v):
    opts = ''.join(f'<option value="{p}">{esc(PR[p][1])} · {money(PR[p][2])}</option>' for p in ORDER if STOCK[p])
    col = ('<div class="cmp-c"><select aria-label="Elegí una cosita">{o}</select><figure><img alt=""></figure><h3 class="cmp-n"></h3><p class="cmp-l"></p>'
           '<dl><dt>Precio</dt><dd class="cmp-p"></dd><dt>En 3 cuotas</dt><dd class="cmp-c3"></dd><dt>Para</dt><dd class="cmp-k"></dd><dt>Stock</dt><dd class="cmp-q"></dd></dl>'
           '<button class="btn sm cmp-add" type="button">Sumar a la bolsa</button></div>')
    a = col.replace('{o}', opts.replace(f'value="{v.get("cmp", ("flip", "lavamini"))[0]}"', f'value="{v.get("cmp", ("flip", "lavamini"))[0]}" selected'))
    b = col.replace('{o}', opts.replace(f'value="{v.get("cmp", ("flip", "lavamini"))[1]}"', f'value="{v.get("cmp", ("flip", "lavamini"))[1]}" selected'))
    return (f'<section class="cmpw" id="comparar">{xsec("no sé cuál", "Comparalas" + DOT, "Poné dos cositas una al lado de la otra. Después llevate las dos, como todos.")}'
            f'<div class="cmp">{a}<span class="cmp-vs" aria-hidden="true">vs</span>{b}<p class="cmp-v mono"></p></div></section>')


def s_edit(v, k=0):
    ph, pos, kick, title, line, pid, c = v['edit'][k]
    return (f'<section class="edit"><div class="ed-in" style="--c:var(--{c})"><div class="ed-t"><p class="mono">{esc(kick)}</p><h2>{title}</h2><p class="sec-s">{esc(line)}</p>'
            f'<p class="pr ed-p"><b>{money(PR[pid][2])}</b><s>{money(was(PR[pid][2]))}</s></p><div class="xb"><button class="btn" type="button" data-add="{pid}">Sumar a la bolsa</button>'
            f'<a class="btn ghost" href="#gondola">Ver más cositas</a></div></div><figure class="ed-ph">{im(ph, PR[pid][0], pos=pos)}</figure></div></section>')


def s_edit2(v):
    return s_edit(v, 1)


def s_club(v):
    ph, pos = v['club']
    return ('<section class="club xclub" id="club"><figure class="club-ph">' + im(ph, 'El club cosita', pos=pos) + '</figure>'
            '<div class="club-t"><p class="mono">el club cosita</p><h2>Enterate<br>antes que tu<br>amiga envidiosa<span class="dot">.</span></h2>'
            '<ul><li>Te avisamos 24 h antes que al resto</li><li>10% en todo, siempre</li><li>Una cosita de regalo en tu cumple</li></ul>'
            '<form class="club-f" novalidate><label for="cl-w" class="sr">Tu WhatsApp o tu mail</label><div class="fld"><input id="cl-w" type="text" placeholder="Tu WhatsApp o tu mail">'
            '<button class="btn" type="button" onclick="this.form.requestSubmit()">Quiero entrar</button></div><p class="club-ok mono" hidden>Adentro. Te escribimos antes del jueves.</p></form></div></section>')


SECS = {'perks': lambda v: perks(), 'best': s_best, 'gond': s_gond, 'cats': s_cats, 'gift': s_gift, 'ticket': s_ticket, 'sueldo': s_sueldo,
        'finder': s_finder, 'combos': s_combos, 'agota': s_agota, 'compare': s_compare, 'edit': s_edit, 'edit2': s_edit2,
        'drops': lambda v: drops(), 'big': lambda v: bigwords(), 'rul': lambda v: ruleta(), 'tele': lambda v: tele(), 'fila': lambda v: fila(),
        'quiz': lambda v: quiz(), 'revs': lambda v: reviews(), 'club': s_club}
ANCHOR = {'best': ('Más vendidos', '#mas'), 'gond': ('Góndola', '#gondola'), 'cats': ('Categorías', '#categorias'), 'gift': ('Regalos', '#regalos'),
          'ticket': ('El ticket', '#ticket'), 'sueldo': ('Mi sueldo', '#sueldo'), 'finder': ('Regalos', '#buscador'), 'combos': ('Combos', '#combos'),
          'agota': ('Se agota', '#seagota'), 'compare': ('Comparar', '#comparar'), 'drops': ('Drops', '#drops'), 'rul': ('Ruleta', '#ruleta'),
          'tele': ('Llame ya', '#llame'), 'fila': ('La fila', '#fila'), 'quiz': ('¿Qué cosita sos?', '#quiz'), 'revs': ('Reseñas', '#resenas'), 'club': ('Club', '#club')}


def v_header(v):
    nav = [ANCHOR[s] for s in v['nav']]
    bag = ('<button class="bag" type="button" aria-label="Ver la bolsa"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 8h14l-1.2 12H6.2z" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"/>'
           '<path d="M9 8V6.5a3 3 0 0 1 6 0V8" fill="none" stroke="currentColor" stroke-width="2"/></svg><b class="bag-n">0</b></button>')
    links = ''
    for t, h in nav:
        if t == 'Regalos' and v.get('mega'):
            links += f'<span class="hd-g"><a href="{h}">Regalos</a>{gift_menu()}</span>'
        else:
            links += f'<a href="{h}">{esc(t)}</a>'
    row2 = ''
    if v['hd'] == 'rows':
        if v.get('row2') == 'people':
            G = {key: lab for a, key, lab, *_ in GIFTS}
            row2 = ('<nav class="hd2" aria-label="Regalos por persona"><span class="mono">regalos para</span>'
                    + ''.join(f'<a href="#regalos" data-g="{k}">{esc(G[k])}</a>' for k in ['mama', 'abuela', 'amiga', 'pareja', 'oficina', 'todo', 'viaja', 'vos']) + '</nav>')
        else:
            row2 = ('<nav class="hd2" aria-label="Categorías"><span class="mono">góndola</span>'
                    + ''.join(f'<a href="#gondola" data-f="{k}">{esc(v["cats"][k])}</a>' for k in CAT_KEYS) + '</nav>')
    lg = f'<a class="lg" href="#top" aria-label="Cositas Lindas Co., arriba">{LOGO}</a>'
    nv = f'<nav class="hd-n" aria-label="Principal">{links}</nav>'
    rt = (f'<div class="hd-r"><a class="btn sm hd-cta" href="#club">Avisame</a>{bag}'
          '<button class="burger" type="button" aria-label="Abrir el menú" aria-expanded="false"><i></i><i></i></button></div>')
    inner = (nv + lg + rt) if v['hd'] == 'center' else (lg + nv + rt)
    mm = ('<div class="mm" aria-hidden="true"><nav>' + ''.join(f'<a href="{h}" style="--d:{k}">{esc(t)}</a>' for k, (t, h) in enumerate(nav))
          + '</nav><div class="mm-b"><a href="https://www.instagram.com/" rel="noopener">Instagram</a><a href="#club">Contacto</a></div></div>')
    return f'<header class="hd hd-{v["hd"]}{" hd-dark" if v.get("dark") else ""}">{inner}{row2}</header>' + mm


def v_footer(v):
    have = [s for s in v['order'] if s in ANCHOR]
    shop = [ANCHOR[s] for s in have if s in ('best', 'gond', 'cats', 'combos', 'agota', 'compare', 'drops')]
    play = [ANCHOR[s] for s in have if s in ('gift', 'finder', 'ticket', 'sueldo', 'rul', 'tele', 'fila', 'quiz')]
    cols = [('Tienda', shop), ('Regalos y juegos', play), ('Ayuda', [('Envíos y cambios', '#club'), ('WhatsApp', '#club'), ('Instagram', 'https://www.instagram.com/')])]
    c = ''.join(f'<div><p class="mono">{t}</p>' + ''.join(f'<a href="{h}">{esc(x)}</a>' for x, h in ls) + '</div>' for t, ls in cols)
    return (f'<footer class="ft"><div class="ft-c">{c}<div class="ft-pay"><p class="mono">Pagás como quieras</p><span class="pay g">3 cuotas sin interés</span>'
            '<span class="pay b">10% por transferencia</span></div></div>'
            f'<p class="ft-w" aria-label="Cositas Lindas Co.">{LOGO}</p>'
            '<p class="ft-s mono">Cositas Lindas Co. · Buenos Aires · drops todos los jueves</p></footer>')


def v_ann(v):
    row = ''.join(f'<span>{esc(t)}</span>{flor("af")}' for t in v['ann'])
    return f'<div class="ann" role="note"><div class="ann-t">{row}{row}{row}</div></div>'


SEC_BG = {'big': 'tinta', 'gift': 'lila', 'rul': 'chicle', 'tele': 'mostaza', 'quiz': 'menta', 'club': 'uva', 'ticket': 'pileta', 'sueldo': 'mostaza',
          'finder': 'menta', 'drops': None, 'gond': None, 'best': None, 'cats': None, 'combos': None, 'agota': None, 'compare': None, 'edit': None,
          'edit2': None, 'perks': None, 'fila': None, 'revs': None}
SEC_ID = {'gift': '#regalos', 'rul': '#ruleta', 'tele': '#llame', 'quiz': '#quiz', 'club': '#club', 'ticket': '#ticket', 'sueldo': '#sueldo', 'finder': '#buscador', 'big': '#manifiesto'}


def v_style(v):
    """the palette of the variant and the colour of each coloured band; two neighbouring bands never share a colour"""
    pal = v['pal']
    css = ':root{' + ''.join(f'--{k}:{c};' for k, c in pal.items()) + '}'
    bgs = []
    for s in v['order']:
        c = v.get('sec', {}).get(s, SEC_BG.get(s))
        bgs.append(c)
        if c and s in SEC_ID:
            ink = 'crema' if c in ('tinta', 'uva', 'pileta', 'pasto') else 'tinta'
            css += f'{SEC_ID[s]}{{background:var(--{c});color:var(--{ink})}}'
    for a, b in zip(bgs, bgs[1:]):
        assert not (a and a == b), (v['n'], a)
    return f'<style>{css}</style>'


def vpage(v):
    gl = {key: ids for a, key, lab, src, pos, h, ids in GIFTS if a == 'quien'}
    data = {'p': {p: {'n': PR[p][1], 'name': PR[p][0], 'price': PR[p][2], 'img': pic(p), 'line': LINE[p], 'stock': STOCK[p], 'cat': v['cats'][CAT[p]]} for p in PR},
            'order': ORDER, 'g': gl, 'q': QRES, 'w': [w[0] for w in WHEEL],
            'toasts': [t + [FACE[t[0]]] for t in TOASTS]}
    title, desc = v['title'], v['desc']
    head = ('<!doctype html><html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex"><meta name="theme-color" content="{v["pal"]["bg"]}">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{OG}">'
            '<meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta name="twitter:card" content="summary_large_image">'
            f'{FONTS}<link href="https://fonts.googleapis.com/css2?family=Jost:wght@600;800;900&display=swap" rel="stylesheet">'
            f'<link rel="stylesheet" href="site/drop.css?v={V}">{v_style(v)}</head>\n<body class="dp-site xv x{v["n"]}">\n')
    body = v_ann(v) + v_header(v) + '<main>' + HEROS[v['hero']](v) + ''.join(SECS[s](v) for s in v['order']) + '</main>' + v_footer(v) + floating()
    tail = (f'\n<script id="dp-data" type="application/json">{json.dumps(data, ensure_ascii=False)}</script>'
            f'\n<script src="site/drop.js?v={V}" defer></script>'
            '\n<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')
    html = head + body + tail
    assert '<svg class="drw' not in html
    return html


def T(s):  # the order every variant shows its eight categories in
    return dict(zip(CAT_KEYS, s))


VARIANTS = [
    {'n': '013', 'hero': 'card', 'hd': 'pill', 'mega': True,
     'title': 'Cositas Lindas Co. · el brisa en el cielo', 'desc': 'El Brisa sobre una columna en el cielo: teclas de antes, aire de ahora. Veinte cositas con precio, guías de regalo y el club.',
     'pal': {'bg': '#F3ECFA', 'papel': '#FFFBF4'},
     'h': {'ph': 'brisa-cielo-de-mediodia', 'pd': '18% 50%', 'pm': '50% 62%', 'alt': 'El Brisa sobre una columna, en el cielo', 'cc': 'crema',
           'kick': 'el brisa · el más vendido', 'title': 'teclas de antes,<br>aire de ahora', 'line': 'Tres velocidades, ocho horas de batería y cero cables. El ventilador que tu abuela te va a querer robar.',
           'price': 44900, 'pid': 'brisa'},
     'ann': ['El Brisa vuelve a estar en stock', 'Envío gratis desde $50.000', '3 cuotas sin interés', 'Caja con moño si es para regalar', 'Te contesta una persona por WhatsApp'],
     'nav': ['best', 'gond', 'gift', 'drops', 'club'], 'order': ['perks', 'best', 'gond', 'gift', 'edit', 'drops', 'tele', 'revs', 'club'],
     't_best': 'Lo que todos se llevan', 't_gond': 'Todo lo que hay hoy', 't_gift': 'Por esto no llego a fin de mes',
     'l_gift': 'Regalos para toda la gente que querés, y para la suegra. Elegí para quién, para cuándo, cuánta plata o qué onda.',
     'cats': T(['Para no transpirar', 'Lámparas con opinión', 'Para hacer que trabajás', 'Botones que suenan', 'Para la cartera infinita', 'El living con chiste', 'Valija prolija', 'Ni idea, sorprendeme']),
     'edit': [(SH + 'solarium-h.jpg', '70% 50%', 'vacaciones en miniatura', 'Tomá sol en<br>tu escritorio', 'El Brisa sopla y la bañista no se queja. Para la oficina que no tiene ventana.', 'brisa', 'chicle')],
     'sec': {'tele': 'mostaza'}, 'club': (D + 'cuellito-sol.jpg', '50% 30%')},

    {'n': '014', 'hero': 'split', 'hd': 'center',
     'title': 'Cositas Lindas Co. · el ticket de la vergüenza', 'desc': 'El cuellito en lila y lima, la góndola con veinte cositas y el ticket de todo lo que no deberías comprarte (y vas a comprar).',
     'pal': {'bg': '#FFF6D9', 'papel': '#FFFCF2'},
     'h': {'ph': 'cuellito-lila-y-lima', 'pd': '50% 40%', 'pm': '50% 28%', 'alt': 'Una señora con el cuellito colgado, en lila y lima', 'cc': 'lila',
           'kick': 'el cuellito · manos libres', 'title': 'cuello fresco,<br>dignidad intacta', 'line': 'Se cuelga, sopla y no despeina. Para el bondi, la oficina y la fila del banco.',
           'price': 29900, 'pid': 'cuellito'},
     'ann': ['Llegó el cuellito en tres colores', '3 cuotas sin interés', 'Envío 24/48 h a todo el país', 'Cambio sin drama', 'Si pica, se agota'],
     'nav': ['gond', 'ticket', 'combos', 'rul', 'club'], 'order': ['perks', 'gond', 'ticket', 'combos', 'cats', 'rul', 'revs', 'club'],
     't_gond': 'La góndola', 'tickets': ['mama', 'amiga', 'oficina', 'pmas'],
     'cats': T(['Aire de bolsillo', 'Velador con drama', 'Escritorio de revista', 'Nostalgia con USB-C', 'Peinate que salimos', 'Casa con onda', 'Me voy de viaje', 'La lotería']),
     'sec': {'ticket': 'pileta', 'rul': 'chicle', 'club': 'uva'}, 'club': (D + 'abuela-canal.jpg', '50% 30%')},

    {'n': '015', 'hero': 'trip', 'hd': 'rows', 'row2': 'people',
     'title': 'Cositas Lindas Co. · regalos para toda tu gente', 'desc': 'Tres fotos, tres cositas, y las guías de regalo como menú: para mamá, la abuela, tu amiga, tu pareja, la oficina y vos.',
     'pal': {'bg': '#FDEBF1', 'papel': '#FFFAF6'},
     'h': {'cc': 'chicle', 'kick': 'verano 2027 · aire para llevar', 'title': 'tres maneras<br>de no transpirar', 'line': 'En la mano, colgado o enganchado. Elegí tu manera y no te despeines nunca más.',
           'price': 9900, 'frm': True, 'href': '#gondola', 'btn': 'Ver los ventiladores', 'href2': '#regalos', 'btn2': 'Buscar un regalo',
           'cols': [('brisita-pinball', '50% 45%', 'brisita', 'mostaza'), ('llaverito-tetris', '50% 55%', 'llaverito', 'cielo'), ('pinzita-vermut', '50% 55%', 'pinzita', 'menta')]},
     'ann': ['Regalos para toda tu gente, con caja y moño', '3 cuotas sin interés', 'Envío gratis desde $50.000', 'Cambio sin drama', 'Nuevo drop el jueves 20 h'],
     'nav': ['gift', 'gond', 'agota', 'quiz', 'club'], 'order': ['gift', 'gond', 'agota', 'big', 'quiz', 'revs', 'fila', 'club'],
     't_gond': 'Todo, con precio', 't_gift': 'Un regalo para cada persona', 'axes': ['quien', 'cuando'],
     'l_gift': 'Arriba de todo están las personas. Tocá una y te armamos la lista, con caja y moño si lo pedís.',
     'cats': T(['Viento a favor', 'Luz de novela', 'Oficina feliz', 'Tech de la abuela', 'Espejito, espejito', 'Decoración con chiste', 'Vacaciones prolijas', 'Caja misteriosa']),
     'sec': {'gift': 'lila', 'quiz': 'menta'}, 'club': (S + 'cuellito-retrato-con-ruleros-s.jpg', '50% 30%')},

    {'n': '016', 'hero': 'giant', 'hd': 'pill',
     'title': 'Cositas Lindas Co. · la tienda entera en una pantalla', 'desc': 'Cositas lindas, en grande. Las cinco más buscadas con precio en la primera pantalla y un buscador de regalos de dos preguntas.',
     'pal': {'bg': '#EAF5FB', 'papel': '#FFFDF8'},
     'h': {'kick': 'veinte cositas · desde $9.900', 'line': 'Lindas, raras y chiquitas. Llegan de a tandas y se van rápido.', 'price': 9900,
           'row': ['brisa', 'flip', 'lavamini', 'camara', 'espejo']},
     'ann': ['Veinte cositas, una tienda', 'Desde $9.900', '3 cuotas sin interés', 'Envío gratis desde $50.000', 'Te contesta una persona por WhatsApp'],
     'nav': ['finder', 'gond', 'drops', 'combos', 'club'], 'order': ['finder', 'gond', 'edit', 'drops', 'combos', 'revs', 'club'],
     't_gond': 'Las veinte', 't_finder': '¿Para quién<br>es el regalo?',
     'cats': T(['Soplan', 'Brillan', 'Hacen clac', 'Hacen ruido', 'Te peinan', 'Decoran', 'Viajan', 'Sorprenden']),
     'edit': [(SH + 'motel-h.jpg', '50% 50%', 'el llaverito', 'Cabe en la llave<br>del hotel', 'Y en la tuya. Un ventilador del tamaño de un chisme que se engancha en todo.', 'llaverito', 'lila')],
     'sec': {'finder': 'mostaza', 'club': 'pileta'}, 'club': (SH + 'brisita-v.jpg', '50% 40%')},

    {'n': '017', 'hero': 'bento', 'hd': 'center',
     'title': 'Cositas Lindas Co. · dilapido mi sueldo', 'desc': 'El drop 02 en un bento: cuenta regresiva, cuatro cositas con precio, filtros por plata y el simulador para dilapidar el sueldo sin culpa.',
     'pal': {'bg': '#EDF6EF', 'papel': '#FFFCF5'},
     'h': {'kick': 'drop 02 · jueves 20 h', 'title': 'nuevo<br>drop', 'line': 'El reloj que hace clac, el espejo ondulado, el teclado de antes y la camarita con grano.',
           'price': 29900, 'ph': 'combo-oficina', 'pd': '50% 45%', 'pm': '50% 40%', 'alt': 'Tres amigas en la oficina con sus cositas',
           'tiles': [('flip', 'cielo'), ('espejo', 'menta'), ('teclado', 'chicle'), ('camara', 'lila')]},
     'ann': ['Drop 02: el jueves 20 h', 'Reservá sin pagar', '3 cuotas sin interés', 'Envío 24/48 h', 'Si pica, se agota'],
     'nav': ['gond', 'sueldo', 'gift', 'best', 'club'], 'order': ['gond', 'sueldo', 'gift', 'best', 'tele', 'revs', 'club'], 'chips': True,
     't_gond': 'Filtrá por plata', 't_best': 'Los cinco de siempre', 't_gift': 'Regalos según tu bolsillo', 'axes': ['plata'],
     'l_gift': 'Cuatro bolsillos, cuatro listas. Ninguna te deja sin comer.',
     'cats': T(['Calor, no', 'Para mirar fijo', 'Productividad cero', 'Analógico pero lindo', 'Salgo divina', 'Casa de revista', 'Valija de influencer', 'A ciegas']),
     'sec': {'sueldo': 'mostaza', 'gift': 'chicle', 'tele': 'cielo'}, 'club': (D + 'siesta-limpia.jpg', '50% 58%')},

    {'n': '018', 'hero': 'pola', 'hd': 'pill', 'mega': True,
     'title': 'Cositas Lindas Co. · el verano en tres fotos', 'desc': 'Tres polaroids derechitas sobre la mesa lila, las fechas para regalar y veinte cositas con precio.',
     'pal': {'bg': '#FBEDE4', 'papel': '#FFFBF6'},
     'h': {'tc': 'lila', 'cc': 'mostaza', 'kick': 'el álbum de este verano', 'title': 'el verano<br>en tres fotos', 'line': 'Un llaverito con peluca, un cuellito con perlas y un Brisa debajo de la mesa. Así se ve la temporada.',
           'price': 9900, 'frm': True, 'href': '#mas', 'btn': 'Ver los más vendidos', 'href2': '#regalos', 'btn2': 'Fechas para regalar',
           'pols': [('llaverito-peluca-roja', '50% 38%', 'llaverito'), ('perlas-y-cuellito', '50% 45%', 'cuellito'), ('brisa-bajo-la-mesa', '50% 22%', 'brisa')]},
     'ann': ['Fechas para regalar: cumple, madre, amigo invisible', '3 cuotas sin interés', 'Caja con moño sin cargo', 'Envío gratis desde $50.000', 'Cambio sin drama'],
     'nav': ['best', 'gond', 'gift', 'fila', 'club'], 'order': ['best', 'gond', 'gift', 'edit', 'fila', 'quiz', 'revs', 'club'],
     't_best': 'Los favoritos', 't_gond': 'La góndola completa', 't_gift': 'Para cada fecha, una lista', 'axes': ['cuando', 'quien'],
     'l_gift': 'Cumple, Día de la Madre, amigo invisible, San Valentín o porque sí. Elegí la fecha y listo.',
     'cats': T(['Chau calor', 'Lucecitas para llorar lindo', 'Escritorio de revista', 'Juguetes para grandes', 'Pelo de peluquería', 'El nido', 'La que viaja liviana', 'Ruleta rusa (pero linda)']),
     'edit': [(SH + 'cabina-h.jpg', '40% 40%', 'la pinzita', 'Abierto todo<br>el verano', 'Se engancha en la remera, en el bolso o en la reposera, y te sigue a la pileta.', 'pinzita', 'pileta')],
     'sec': {'gift': 'menta', 'quiz': 'cielo', 'club': 'uva'}, 'club': (S + 'brisita-la-cartera-tiene-viento-s.jpg', '50% 40%')},

    {'n': '019', 'hero': 'count', 'hd': 'pill', 'dark': True,
     'title': 'Cositas Lindas Co. · el verano se agota', 'desc': 'La valija en el pasto y una barra negra con la cuenta regresiva y cuántas quedan. Lo que se agota primero, la góndola y los drops.',
     'pal': {'bg': '#F4F1EA', 'papel': '#FFFCF6'},
     'h': {'ph': 'equipaje-de-verano', 'pd': '50% 62%', 'pm': '50% 60%', 'alt': 'Piernas con medias rojas arriba de una valija turquesa en el pasto',
           'kick': 'drop 01 · los que soplan', 'title': 'el verano<br>se agota', 'line': 'Quedan 37 brisitas de 300. Después, hasta el drop que viene.', 'price': 19900, 'pid': 'brisita'},
     'ann': ['Quedan 37 brisitas', 'Se termina el jueves 20 h', '3 cuotas sin interés', 'Envío gratis desde $50.000', 'Si pica, se agota'],
     'nav': ['agota', 'gond', 'drops', 'ticket', 'club'], 'order': ['agota', 'gond', 'drops', 'ticket', 'rul', 'revs', 'club'],
     't_gond': 'Mientras haya', 't_ticket': 'Dilapido<br>mi sueldo', 'tickets': ['vos', 'pareja', 'todo', 'pmas'],
     'cats': T(['Antitranspirantes', 'Lámparas antibajón', 'Antiaburrimiento', 'Antiguos', 'Antifrizz', 'Antifeo', 'Antidesorden', 'Antirrutina']),
     'sec': {'ticket': 'uva', 'rul': 'mostaza', 'club': 'chicle'}, 'club': (S + 'combo-viajero-s.jpg', '50% 40%')},

    {'n': '020', 'hero': 'shelf', 'hd': 'rows', 'row2': 'cats',
     'title': 'Cositas Lindas Co. · precios de bazar', 'desc': 'La góndola en el header: diez cositas en dos estantes con su precio colgado, combos de a tres y el simulador para dilapidar el sueldo.',
     'pal': {'bg': '#F2F7E6', 'papel': '#FFFDF6'},
     'h': {'kick': 'el bazar de las cositas', 'title': 'precios de bazar,<br>cositas de diseño', 'line': 'Todo con precio a la vista, como en la góndola del barrio. Pero más lindo.',
           'price': 9900, 'r1': ['llaverito', 'blind', 'brisita', 'rulos', 'neceser'], 'r2': ['espejo', 'nube', 'parlante', 'incienso', 'cubos']},
     'ann': ['Precios de bazar', '3 cuotas sin interés', '10% por transferencia', 'Combos de a tres: 15% menos', 'Te contesta una persona por WhatsApp'],
     'nav': ['gond', 'combos', 'sueldo', 'cats', 'club'], 'order': ['perks', 'combos', 'gond', 'sueldo', 'cats', 'tele', 'revs', 'club'],
     't_gond': 'La góndola',
     'cats': T(['Aire a precio de bazar', 'Luz de bazar', 'Escritorio de bazar', 'Bazar tecnológico', 'Peluquería de bazar', 'Bazar de living', 'Bazar de valija', 'Bazar sorpresa']),
     'sec': {'sueldo': 'chicle', 'tele': 'mostaza', 'club': 'pileta'}, 'club': (SH + 'llaverito-v.jpg', '50% 50%')},

    {'n': '021', 'hero': 'stick', 'hd': 'center',
     'title': 'Cositas Lindas Co. · ¿cuál me llevo?', 'desc': 'El cuellito en el cielo rosa con el precio en una flor quieta, el comparador de cositas y las guías por onda.',
     'pal': {'bg': '#EEF0FB', 'papel': '#FFFCF7'},
     'h': {'ph': 'cuellito-cielo-rosa', 'pd': '30% 60%', 'pm': '50% 70%', 'alt': 'El cuellito sobre una caja roja en el cielo rosa',
           'kick': 'el cuellito · en el cielo', 'title': 'aire rosa<br>para el cuello', 'line': 'Se cuelga como un collar y sopla como una brisa. Tres velocidades, ocho horas.', 'price': 29900, 'pid': 'cuellito'},
     'ann': ['¿No sabés cuál? Comparalas', '3 cuotas sin interés', 'Envío gratis desde $50.000', 'Caja con moño', 'Cambio sin drama'],
     'nav': ['gond', 'compare', 'gift', 'finder', 'club'], 'order': ['gond', 'compare', 'gift', 'finder', 'big', 'revs', 'club'],
     't_gond': 'Todas las cositas', 't_gift': 'Regalos según la onda', 'axes': ['onda', 'plata'], 't_finder': '¿Y si es<br>para regalar?',
     'l_gift': 'Para reírse, retro, que brillan, que soplan, para la cartera o para la casa.',
     'cats': T(['Para el bondi', 'Para la mesa de luz', 'Para el home office', 'Para el nostálgico', 'Para el espejo', 'Para el living', 'Para la valija', 'Para el curioso']),
     'sec': {'gift': 'menta', 'finder': 'mostaza', 'club': 'uva'}, 'cmp': ('lavamini', 'medusa'), 'club': (SH + 'portera-v.jpg', '50% 50%')},

    {'n': '022', 'hero': 'slider', 'hd': 'pill', 'mega': True,
     'title': 'Cositas Lindas Co. · cuatro vidrieras', 'desc': 'Un slider que vende: el llaverito, la pinzita, el cuellito y el combo, cada cinco segundos. Más vendidos, combos y la guía de regalos completa.',
     'pal': {'bg': '#F7F1E8', 'papel': '#FFFCF7'},
     'h': {'slides': [
         {'kind': 'panel', 'cc': 'pileta', 'ph': 'llaverito-club-de-los-pines', 'pd': '60% 40%', 'pm': '50% 40%', 'alt': 'Una chica con el llaverito colgado de la mochila',
          'kick': 'el llaverito', 'title': 'el aire más<br>chiquito', 'line': 'Se engancha en la mochila, en las llaves o en el cinturón.', 'price': 9900, 'pid': 'llaverito'},
         {'kick': 'la pinzita', 'kind': 'card', 'cc': 'crema', 'side': 'r', 'ph': 'pinzita-en-el-cubertero', 'pd': '20% 50%', 'pm': '50% 50%', 'alt': 'La pinzita en un cubertero, sobre naranja',
          'title': 'se engancha<br>en todo', 'line': 'En la remera, en el monitor o en el cubertero. Sopla donde la pongas.', 'price': 29900, 'pid': 'pinzita'},
         {'kind': 'panel', 'cc': 'lila', 'ph': 'cuellito-parada-del-60', 'pd': '42% 40%', 'pm': '50% 35%', 'alt': 'Un chico con el cuellito en la parada del colectivo',
          'kick': 'el cuellito', 'title': 'manos libres,<br>cuello fresco', 'line': 'Para la parada del 60 a las seis de la tarde.', 'price': 29900, 'pid': 'cuellito'},
         {'kind': 'panel', 'cc': 'chicle', 'ph': 'cinco-en-el-tablero', 'pd': '50% 55%', 'pm': '50% 60%', 'alt': 'Los cinco ventiladores sobre un tablero',
          'kick': 'combo de a tres', 'title': 'armá<br>tu combo', 'line': 'Tres cositas que se llevan bien, 15% menos.', 'price': combo_price(['flip', 'teclado', 'pinzita']), 'was': sum(PR[p][2] for p in ['flip', 'teclado', 'pinzita']),
          'href': '#combos', 'btn': 'Ver los combos', 'href2': '#gondola', 'btn2': 'Ver todo'}]},
     'ann': ['Cuatro vidrieras, veinte cositas', '3 cuotas sin interés', 'Combos de a tres: 15% menos', 'Envío gratis desde $50.000', 'Caja con moño'],
     'nav': ['best', 'gond', 'combos', 'gift', 'club'], 'order': ['best', 'gond', 'combos', 'edit', 'gift', 'quiz', 'revs', 'club'],
     't_best': 'Lo más llevado', 't_gond': 'Todo lo que hay', 't_gift': 'Por esto no llego a fin de mes',
     'cats': T(['Sudar es de otra época', 'Luces que no son de Navidad', 'El escritorio que te merecés', 'Antes era mejor', 'Divina sin plancha', 'La casa de tus historias', 'Lo que no entra, entra', 'Que sea lo que sea']),
     'edit': [(SH + 'patinadora-h.jpg', '62% 50%', 'la brisita', 'Patina sola,<br>sopla sola', 'Chiquita, liviana y siempre en la cartera de alguien. Ahora en la tuya.', 'brisita', 'menta')],
     'sec': {'gift': 'lila', 'quiz': 'mostaza', 'club': 'pasto'}, 'club': (SH + 'pileta-v.jpg', '50% 50%')},
]
for _v in VARIANTS:
    _v['n'] = _v['n']
    _v.setdefault('t_gond', 'Todo lo que hay hoy')


def check_guides():
    """every guide shows 4 or 8 cositas, and a headline that counts them says the same number"""
    for a, key, lab, src, pos, h, ids in GIFTS:
        n = len(gift_ids(key, ids))
        assert n in (4, 8), (key, n)
        if h[0].isdigit():
            assert h.startswith(str(n) + ' '), (key, h)

if __name__ == '__main__':
    check_guides()
    with open(os.path.join(HERE, OUT), 'w') as f:
        f.write(page())
    print('wrote', OUT)
    for v in VARIANTS:  # drop-v013 … drop-v022
        out = f'drop-v{v["n"]}.html'
        with open(os.path.join(HERE, out), 'w') as f:
            f.write(vpage(v))
        print('wrote', out)
