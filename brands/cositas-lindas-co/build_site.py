"""Cositas Lindas Co. · brand #3 of Brand Machine (2026-12-02): cool, cute design objects, launching with one product,
the wireless retro fan "Brisa" (supplier model F17). Writes the launch shop (home, product, cart) and the brand manual.
Media: build_media.py (caption-free clips from the supplier video) and build_colors.py (the fan in each colour).
Shared look: site/clc.css + site/clc.js. Run: python3 brands/cositas-lindas-co/build_site.py"""
import html, json, math, os, re
from catalog import PRODUCTS, BY_ID, js_products

HERE = os.path.dirname(os.path.abspath(__file__))
esc = lambda s: html.escape(s, quote=True)
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=DM+Mono:wght@500&family=League+Spartan:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
V = '80'  # bump when site/clc.css or site/clc.js change

PRICE, FREE = 44900, 50000
WAS = 54900  # list price shown struck through
RATING, NREV = '4,9', 128  # demo social proof (the footer says reviews are samples)
OFF = round((WAS - PRICE) / WAS * 100)
# id, name shown, plastic colour (swatch), block colour behind it, ink on that block
# the fan exists in beige and green only (supplier catalog GZ Yunmai, model YMF-052, 2026-12-02): real photos of each
# colour in media/fotos/color-<id>.jpg, cut from the supplier catalog (_src/catalogo-yunmai/)
# id, name shown, plastic colour (swatch), block colour behind it, ink on that block
COLORS = [('beige', 'Beige', '#D6C2AE', '#F2BD1D', '#141114'), ('verde', 'Verde', '#A4A88A', '#EA7FA8', '#141114')]
PAL = [('Mostaza', '#F2BD1D', 'el color de la marca'), ('Chicle', '#EA7FA8', 'ofertas y regalos'), ('Pileta', '#4C9DCC', 'aire y verano'),
       ('Pasto', '#22A84E', 'beneficios, todo bien'), ('Mandarina', '#EB7A2F', 'detalles y estrellas'), ('Uva', '#7B4ECB', 'el Club Cosita'),
       ('Durazno', '#D9A08F', 'fondo suave'), ('Tinta', '#141114', 'texto y manifiesto'), ('Crema', '#FFF3E0', 'el papel de todo')]


def flor(cls='flor', fill='currentColor'):
    """the five-petal flower (the brand's shape: badges, stickers, the monogram)"""
    c = ''.join(f'<circle cx="{50 + 24 * math.cos(math.radians(k * 72 - 90)):.1f}" cy="{50 + 24 * math.sin(math.radians(k * 72 - 90)):.1f}" r="25"/>' for k in range(5))
    return f'<svg class="{cls}" viewBox="0 0 100 100" aria-hidden="true"><g fill="{fill}">{c}<circle cx="50" cy="50" r="28"/></g></svg>'


LOGO = '<span class="logo-w"><span class="k">C</span>ositas Lindas <span class="k">C</span>o.</span>'  # C and o kerned closer
# the main home is index.html (the bazaar with every product; web-v002.html is its frozen first draft); web-v001.html is the Brisa's own landing
# owner, 2026-12-02: the favourites are hidden for now (kept in bazar.py); the combos, with photos, sit under the five cositas
SHOW_COMBOS = True
SHOW_FAVS = False
SHOW_SOON = False  # 'lo que viene' on the Brisa buy page, hidden (owner, 2026-12-02): only 'más cositas'
NAV = [('Tienda', 'index.html#tienda'), ('El Brisa', 'web-v001.html')] + ([('Combos', 'index.html#combo')] if SHOW_COMBOS else []) + [('Para regalar', 'index.html#regalo'), ('Ayuda', 'index.html#ayuda')]
CART_N = '<b data-n>0</b>'


def head(title, desc, og='og.jpg?v=2', alt='Cositas Lindas Co.: el Brisa, ventilador retro sin cable, con su caja'):
    """og: each page shares its own thumbnail (media/og/<slug>.jpg, made by og.py); the Brisa pages keep media/og.jpg"""
    img = f'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/{og}'
    return (f'<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Cositas Lindas Co."><meta property="og:locale" content="es_AR">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">'
            f'<meta property="og:image" content="{img}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta property="og:image:alt" content="{esc(alt)}">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:image" content="{img}">'
            f'<meta name="theme-color" content="#F2BD1D">{FONTS}<link rel="stylesheet" href="site/clc.css?v={V}"></head>\n<body class="clc">\n')


def ann():
    items = ['<b>Primera tanda</b> · cinco cositas', 'Desde $9.900', 'Envío gratis desde $50.000', '3 cuotas sin interés', '10% off pagando por transferencia',
             'Combo de 3: 10% off', 'Cambios gratis por 30 días']
    s = ''.join(f'<span>{t}</span>{flor("af", c)}' for t, c in zip(items, ['var(--chicle)', 'var(--mostaza)', 'var(--pileta)', 'var(--pasto)', 'var(--mandarina)', 'var(--durazno)', 'var(--uva)']))
    return f'<div class="ann" aria-label="Avisos"><div>{s * 4}</div></div>\n'  # four copies: the strip never shows a gap


def header():
    nav = ''.join(f'<a href="{h}">{t}</a>' for t, h in NAV)
    links = list(NAV) + [('Carrito', 'web-carrito.html')]
    mnav = (''.join(f'<a href="{h}" style="--i:{k}">{t}</a>' for k, (t, h) in enumerate(links))
            + f'<div class="mx" style="--i:{len(links)}"><a href="https://www.instagram.com/cositaslindas.co/" target="_blank" rel="noopener">Instagram</a>'
              '<a href="https://wa.me/?text=Hola%20Cositas%20Lindas" target="_blank" rel="noopener">Contacto</a></div>')
    return (f'<header class="hd"><a class="lg" href="index.html" aria-label="Cositas Lindas Co., inicio">{LOGO}</a><nav aria-label="Principal">{nav}</nav>'
            f'<div style="justify-self:end;display:flex;gap:8px;align-items:center"><a class="cart" href="web-carrito.html">Carrito {CART_N}</a>'
            f'<button class="burger" aria-label="Menú" aria-expanded="false"><i></i><i></i><i></i></button></div></header>\n'
            f'<div class="mnav">{mnav}</div>\n')


def foot(p=None):
    shop = ''.join(f'<a href="{x["page"]}">{x["name"].capitalize()}</a>' for x in PRODUCTS)
    if p:
        pill = (f'<a class="fbuy" href="{p["page"]}#comprar" aria-label="Comprar {p["name"]}"><img src="{p["card"]}" alt="">'
                f'<span class="fp"><b>{money(p["price"])}</b><s>{money(p["was"])}</s><i class="fo">{round((p["was"] - p["price"]) / p["was"] * 100)}% off</i></span>'
                f'<span class="fpay"><span class="q"><b>3 cuotas sin interés</b> de {money(p["price"] / 3)}</span><span class="t"><b>{money(p["price"] * .9)}</b> por transferencia</span></span>'
                f'<span class="fc">Comprar</span></a>')
    else:
        pill = ''  # the floating buy pill lives only on product pages
    return (f'<footer class="ft"><div><div class="lgb">{LOGO}</div><small>Objetos lindos para la casa y el escritorio, traídos de a tandas y con nombre propio.</small></div>'
            f'<div><h4>Tienda</h4><a href="index.html#tienda">Todas las cositas</a>{shop}<a href="web-carrito.html">Carrito</a></div>'
            f'<div><h4>Ayuda</h4><a href="index.html#ayuda">Preguntas</a><a href="index.html#ayuda">Envíos y cambios</a><a href="https://wa.me/?text=Hola%20Cositas%20Lindas" target="_blank" rel="noopener">WhatsApp</a></div>'
            f'<div><h4>La marca</h4><a href="manual-v001.html">Manual de marca</a><a href="index.html#club">Club Cosita</a><a href="web-v001.html#manifiesto">Manifiesto</a></div></footer>\n'
            + pill +
            '<a class="wa" href="https://wa.me/?text=Hola%20Cositas%20Lindas%2C%20quiero%20consultar" target="_blank" rel="noopener" aria-label="Escribinos por WhatsApp">'
            '<svg viewBox="0 0 32 32" width="28" height="28" fill="currentColor" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.9-1.7l-.4-.3-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5 9.9 9.9 5.2 16 5.2s11 4.7 11 10.6-4.9 10.6-11 10.6zm6-7.9c-.3-.2-1.9-1-2.2-1.1-.3-.1-.5-.2-.7.2-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.1-.3-.2-.6-.4z"/></svg></a>\n')


def tail(p=None, extra=''):
    data = {'free': FREE, 'products': js_products()}
    if p:
        data.update({'pid': p['id'], 'price': p['price'], 'name': p['short'], 'colors': [{'id': i, 'name': n, 'sw': sw} for i, n, sw in p['colors']]})
    return (f'<script>window.CLC={json.dumps(data, ensure_ascii=False)}</script><script src="site/clc.js?v={V}"></script>{extra}\n'
            '<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')


def money(n):
    return '$' + f'{n:,.0f}'.replace(',', '.')


def preloader():
    name = 'Cositas Lindas Co.'
    sp = ''.join('<span class="sp"></span>' if ch == ' ' else f'<span style="--i:{k}">{esc(ch)}</span>' for k, ch in enumerate(name))
    bars = ''.join(f'<i style="--i:{k};--c:{c[1]}"></i>' for k, c in enumerate(PAL[:7]))
    return f'<div class="pre" aria-hidden="true">{flor("fl")}<div class="nm">{sp}</div><div class="bars">{bars}</div></div>\n'


def badge(text, color='var(--uva)'):
    return f'<div class="badge">{flor("", color)}<b>{text}</b></div>'


def pays(price=None):
    """payment options as two coloured pills, one line each: they catch the eye without taking room
    (instalments in green, transfer discount in blue)"""
    price = price or PRICE
    return (f'<div class="pays"><div class="q"><b>3 cuotas sin interés</b>&nbsp;de {money(price / 3)}</div>'
            f'<div class="t"><b>{money(price * .9)}</b>&nbsp;por transferencia</div></div>')


def buybox(h='h2', intro=True, p=None):
    p = p or PRODUCTS[0]
    # real photos only (tinted colour views were rejected): the chosen colour first, then the product in use and the clips
    th = p['thumbs']
    ct = lambda full: ' class="ct"' if '{c}' in full else ''
    thumbs = ''.join(f'<button type="button" data-v="{v}" data-full="{full}"{ct(full)} aria-label="Ver foto {k + 1}"><img src="{src}" alt="" loading="lazy"></button>'
                     for k, (v, src, full) in enumerate(th))
    sw = ''.join(f'<button type="button" style="--c:{s}" aria-label="Color {n}" title="{n}"></button>' for i, n, s in p['colors'])
    off = round((p['was'] - p['price']) / p['was'] * 100)
    two = 'Llevate 2 con 15% off: uno para regalar'
    return (f'<div class="buy"><div class="gal"><div class="main"></div><div class="th">{thumbs}</div></div>'
            f'<div class="info"><span class="mono kk">{"Cosita Nº 1 · Primera tanda" if p["id"] == "brisa" else p["kind"] + " · Primera tanda"}</span><{h}>{p["name"]}</{h}>'
            f'<a class="stars" href="index.html#resenas">★★★★★ <small>{RATING} · {NREV} reseñas</small></a>'
            + (f'<p style="font-size:1.12rem;max-width:40ch">{p["intro"]}</p>' if intro else '') +
            f'<div class="price"><b>{money(p["price"])}</b><s>{money(p["was"])}</s><span class="off">{off}% off</span></div>'
            + pays(p['price']) +
            f'<div class="sw">{sw}</div><p class="cname">Color: <b>{p["colors"][0][1]}</b></p>'
            f'<div class="stock"><span>Quedan pocos de la primera tanda</span><div class="bar"><i style="--w:28%"></i></div></div>'
            f'<div class="addrow"><div class="qty"><button type="button" data-d="-1" aria-label="Uno menos">−</button><span>1</span><button type="button" data-d="1" aria-label="Uno más">+</button></div>'
            f'<button type="button" class="btn add">Agregar al carrito</button></div>'
            f'<button type="button" class="btn two">{two}</button><p class="ok" aria-live="polite"></p>'
            f'<div class="perks"><div><b>Envío gratis</b>desde {money(FREE)} a todo el país</div><div><b>Cambios gratis</b>por 30 días, sin vueltas</div>'
            f'<div><b>Garantía</b>de 6 meses en el motor y la batería</div><div><b>Para regalar</b>con tarjetita escrita a mano</div></div></div></div>')


MANI = ['Cositas Lindas es una manera de mirar la casa.',
        'Creemos que un objeto chiquito puede cambiarte la tarde: el ventilador que suena a verano en lo de la abuela, la taza que elegiste por el color, la lámpara que prendés aunque sea de día.',
        'Las buscamos por el mundo, las traemos de a tandas y les ponemos nombre. Que el escritorio sea un lugar lindo para estar. Que el calor se pase con estilo. Que regalar sea fácil.',
        'Cositas lindas, para darse gustos chiquitos todos los días.']
DET = [('macro', 'teclas de antes', 'Cuatro teclas como las de una máquina de escribir. Apretás, hace clic y sale el viento.', 'var(--mandarina)', 'var(--tinta)'),
       ('tilt', 'mira para donde estés', 'El cabezal se inclina con la mano y oscila solo para repartir el aire.', 'var(--pileta)', 'var(--tinta)'),
       ('sleep', 'siesta con timer', 'Programalo de 1 a 4 horas y dormite tranqui: se apaga solo.', 'var(--uva)', 'var(--crema)'),
       ('grille', 'se limpia en un minuto', 'La rejilla de adelante sale entera para sacarle el polvo.', 'var(--pasto)', 'var(--crema)')]
SPECS = [('4', 'velocidades con teclas de clic'), ('180°', 'oscila solo, de lado a lado'), ('1–4 h', 'timer para la siesta'), ('4000', 'mAh de batería recargable'),
         ('USB-C', 'se carga como hoy, se siente como los 80'), ('0', 'cables mientras lo usás')]
REVS = [('Lo tengo en el escritorio y todos me preguntan de dónde es. Encima no hace ruido.', 'Martina', 'Brisa verde', 'var(--chicle)', 'var(--tinta)'),
        ('Me lo llevo del living a la pieza sin buscar enchufe. Las teclas son lo más.', 'Juan', 'Brisa beige', 'var(--pileta)', 'var(--tinta)'),
        ('Lo compré para regalar y terminé comprando otro para mí. El verde es divino.', 'Sofi', 'Brisa beige', 'var(--mostaza)', 'var(--tinta)'),
        ('El timer de la siesta me cambió el verano. Llegó en dos días a Rosario.', 'Lucas', 'Brisa verde', 'var(--pasto)', 'var(--crema)')]
FAQ = [('¿Cuánto dura la batería?', 'Tiene 4000 mAh. Rinde más en la velocidad baja que en la alta; con la primera tanda publicamos la medición real de cada velocidad.'),
       ('¿Cómo se carga?', 'Con el cable USB-C que viene en la caja, en cualquier cargador de celu o en la compu. Mientras carga lo podés usar.'),
       ('¿Hace ruido?', 'Es muy silencioso en las velocidades bajas, pensado para dormir la siesta al lado.'),
       ('¿Cuánto tarda el envío?', 'En CABA llega en 24 a 48 h, en GBA en 2 a 3 días y al resto del país en 3 a 6 días. Gratis desde $50.000.'),
       ('¿Cómo pago?', 'Con tarjeta en 3 cuotas sin interés, con Mercado Pago o por transferencia con 10% off.'),
       ('¿Y si no me gusta el color?', 'Lo cambiás gratis dentro de los 30 días, sin vueltas. Escribinos por WhatsApp.')]


PARTS = {}  # blocks of the Brisa landing reused on its buy page (owner, 2026-12-02)


def home():
    ims = ''.join(f'<video class="seq{" on" if k == 0 else ""}" src="media/clips/{c}.mp4" poster="media/clips/{c}.jpg" muted loop playsinline'
                  f'{" autoplay" if k == 0 else ""} preload="{"auto" if k == 0 else "none"}"></video>' for k, c in enumerate(['tilt', 'sleep']))
    hero = (f'<section class="hero" id="top"><div class="pn"><h1><span class="ln"><span style="--d:.05s">viento</span></span><span class="ln"><span style="--d:.15s">a favor</span></span></h1>'
            f'<p class="sb">El ventilador retro sin cable: se carga por <span class="nw">USB-C</span> y se siente como los 80.</p>'
            f'<a class="hr" href="#resenas"><span>★★★★★</span> <b>{RATING}</b> · {NREV} reseñas<i class="wl"> · </i><em class="wt"><b>+600</b> en la lista de espera</em></a>'
            f'<div class="hp"><div class="row"><b>{money(PRICE)}</b><s>{money(WAS)}</s><span class="off">{OFF}% off</span></div>'
            + '</div>' + pays() +
            f'<div class="btns"><a class="btn" href="web-producto.html#comprar">Comprar el Brisa</a><a class="btn ghost" href="#detalles">Ver los detalles</a></div></div>'
            f'<div class="fx" aria-label="El Brisa en uso">{ims}{badge("nuevo<br>nuevito")}</div></section>\n')
    buy = f'<section id="comprar" data-rise>{buybox()}</section>\n'
    cards = ''.join(f'<a class="pc" href="web-producto.html?c={i}" style="--bg:{sw};--fg:var(--tinta)"><img src="media/fotos/color-{i}.jpg" alt="El Brisa en {n.lower()}" loading="lazy">'
                    f'<div class="nm"><b>{n.lower()}</b><span>Brisa <br>{money(PRICE)}</span></div></a>' for i, n, sw, b, fg in COLORS)
    cards += f'<a class="cta" href="web-producto.html#comprar"><b>¿cuál es<br>el tuyo?</b><span>Dos colores, una sola tanda. Cuando se terminan, se terminan.</span><span class="btn light">Elegir color</span></a>'
    cols = (f'<section class="cols" id="colores"><div class="sh" data-rise><h2>beige<br>o verde</h2><p>Dos colores suaves, como los ventiladores de antes. '
            f'Elegí uno para tu escritorio y otro para regalar.</p></div><div class="cg two" data-rise>{cards}</div></section>\n')
    ic = flor('ic')
    w1 = ''.join(f'<span{" class=br" if t[0].isupper() else ""}>{ic}{t}</span>' for t in ['Cositas Lindas', 'viento a favor', 'siesta con timer', 'teclas de antes'] * 2)
    w2 = ''.join(f'<span>{ic}{t}</span>' for t in ['sin cable', 'beige o verde', 'para regalar', 'chiquito y poderoso'] * 2)
    words = f'<section class="words" aria-hidden="true"><div class="row">{w1}</div><div class="row">{w2}</div></section>\n'
    mani = ('<section class="mani" id="manifiesto"><div class="in">'
            + ''.join(f'<p>{esc(p)}</p>' for p in MANI) + f'<div class="sig">{flor()}{LOGO}</div></div></section>\n')
    det = ''.join(f'<figure style="--bg:{bg};--fg:{fg}"><video src="media/clips/{c}.mp4" poster="media/clips/{c}.jpg" muted loop playsinline preload="none" data-auto></video>'
                  f'<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for c, t, d, bg, fg in DET)
    dets = (f'<section class="det" id="detalles"><div class="sh" data-rise><h2>los detalles<br>que enamoran</h2><p>Lo diseñaron como los ventiladores de antes y lo armaron con todo lo de ahora.</p></div>'
            f'<div class="g" data-rise>{det}</div></section>\n')
    specs = ''.join(f'<div><b>{a}</b><span>{b}</span></div>' for a, b in SPECS)
    specs = f'<section class="specs"><div class="sh" data-rise><h2>chiquito<br>y poderoso</h2><p>Todo lo que tiene el Brisa, en seis números.</p></div><div class="g" data-rise>{specs}</div></section>\n'
    # the long story (owner, 2026-12-02): the box shot and the keys detail clip, big, the things he likes most
    unbox = ('<section class="unbox" id="caja"><div class="tx" data-rise><span class="mono">Lo que viene</span><h2>abrí<br>la caja</h2>'
             '<p>El Brisa, su cable USB-C y el manual, en una caja blanca que ya parece regalo. Si es para alguien, sumamos la tarjetita escrita a mano.</p>'
             '<a class="btn" href="web-producto.html#comprar">Comprar el Brisa</a></div>'
             '<figure class="ph" data-rise><img src="media/fotos/caja.jpg" alt="El Brisa blanco junto a su caja, el cable USB-C y el manual" loading="lazy">'
             '<figcaption>todo lo que viene</figcaption></figure>'
             '<figure class="ph" data-rise><video src="media/clips/keys.mp4" poster="media/clips/keys.jpg" muted loop playsinline preload="none" data-auto></video>'
             '<figcaption>clic, clic, aire</figcaption></figure></section>\n')
    gift = ('<section class="gift" id="regalo" data-rise><div class="ph"><img src="media/fotos/te.jpg" alt="Una señora con anteojos de sol sirve té en una cafetería pastel, con el Brisa en la mesa" loading="lazy"></div>'
            '<div class="tx"><span class="mono">Para regalar</span><h2>un regalo<br>que da aire</h2><p>Viene en su caja con el cable USB-C. Si es para regalar, le sumamos una tarjetita escrita a mano con lo que quieras decir.</p>'
            '<ul><li>Llevando 2, el segundo con 15% off</li><li>Tarjetita escrita a mano, gratis</li><li>Cambio de color sin vueltas</li></ul>'
            '<a class="btn" href="web-producto.html#comprar" style="align-self:flex-start">Regalar un Brisa</a></div></section>\n')
    revs = ''.join(f'<article style="--bg:{bg};--fg:{fg}"><div>★★★★★</div><p>{esc(t)}</p><small>{w} · {c}</small></article>' for t, w, c, bg, fg in REVS)
    revs = (f'<section class="revs" id="resenas"><div class="sh" data-rise><h2>lo que dicen<br>en casa</h2><p><b>★★★★★ {RATING} de 5</b> en {NREV} reseñas. Acá van algunas.</p></div>'
            f'<div class="g" data-rise>{revs}</div></section>\n')
    ben = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in [('envío gratis', f'Desde {money(FREE)} a todo el país.'), ('3 cuotas', 'Sin interés con todas las tarjetas.'),
                                                           ('10% off', 'Pagando por transferencia.'), ('cambios', 'Gratis por 30 días.')])
    ben = f'<section class="ben" data-rise><div class="g">{ben}</div></section>\n'
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
    faq = f'<section class="faq" id="ayuda"><div data-rise><span class="mono kk">Ayuda</span><h2>preguntas<br>lindas</h2></div><div data-rise>{faq}</div></section>\n'
    club = (f'<section class="club" id="club"><span class="mono">Club Cosita</span><h2>sumate al club</h2>'
            '<p>Te avisamos antes que a nadie cuando llega una tanda nueva y te regalamos 10% en tu primera compra.</p>'
            '<form><input type="email" required placeholder="tu mail" aria-label="Tu mail"><button class="btn" type="submit">Quiero mi 10%</button></form><p class="done" aria-live="polite"></p></section>\n')
    parade = '<div class="endv ph4"><img src="media/fotos/peluqueria.jpg" alt="Una señora lee bajo el secador de pelo, con el Brisa en un carrito al lado" loading="lazy"></div>'
    end = (f'<section class="end"><div class="et"><h2 data-rise>llevate<br>uno lindo</h2><p data-rise>El calor llega igual. Que te encuentre con un Brisa en el escritorio.</p>'
           f'<a class="btn" href="web-producto.html#comprar">Elegí tu color</a></div>{parade}</section>\n')
    PARTS.update(words=words, dets=dets, specs=specs, revs=revs, ben=ben)
    body = (head('Cositas Lindas Co. · El Brisa, ventilador retro sin cable', 'Cositas Lindas Co.: objetos lindos para la casa. Primera tanda: el Brisa, ventilador retro sin cable en beige y verde.')
            + preloader() + ann() + header() + '<main>\n' + hero + dets + specs + unbox + cols + revs + ben + words + mani + gift + faq + club + end + more(PRODUCTS[0]) + '</main>\n' + foot(PRODUCTS[0]) + tail(PRODUCTS[0]))
    return body


def product():
    if not PARTS:
        home()
    specs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in [('Modelo', 'Brisa (F17)'), ('Velocidades', '4, con teclas mecánicas'), ('Oscilación', 'Automática, de lado a lado'),
                    ('Inclinación', 'Cabezal regulable a mano'), ('Timer', '1, 2, 3 o 4 horas'), ('Batería', '4000 mAh, recargable'), ('Carga', 'USB-C (cable incluido)'),
                    ('En la caja', 'Ventilador, cable USB-C y manual'), ('Garantía', '6 meses')])
    soon = ''.join(f'<div style="--bg:{bg};--fg:{fg}"><span class="mono">Cosita Nº {n} · pronto</span><b>{t}</b></div>' for n, t, bg, fg in
                   [(2, 'una taza que da ganas', 'var(--chicle)', 'var(--tinta)'), (3, 'una lámpara para prender de día', 'var(--pileta)', 'var(--tinta)'), (4, 'un reloj que no apura', 'var(--uva)', 'var(--crema)')])
    main = (f'<section class="pg"><div class="crumbs mono"><a href="index.html">Inicio</a> / <a href="index.html#tienda">Tienda</a> / El Brisa · <a href="web-v001.html">su historia</a></div><div id="comprar">{buybox("h1")}</div></section>\n'
            + PARTS['dets'] + PARTS['specs'] + PARTS['revs'] + PARTS['ben'] +
            f'<section class="fsec"><div class="faq ficha"><div><span class="mono kk">Ficha</span><h2>todo sobre<br>el brisa</h2></div>'
            f'<div><table class="tabl">{specs}</table><form class="ship" style="margin-top:28px"><input inputmode="numeric" maxlength="4" placeholder="Tu código postal" aria-label="Código postal"><button class="btn light" type="submit">Calcular envío</button></form>'
            f'<p class="shipr" aria-live="polite"></p></div></div></section>\n'
            + (f'<section class="soon"><div class="sh"><h2>lo que viene</h2><p>Cositas Lindas va a tener más cositas. Estas son las próximas tandas que estamos buscando.</p></div><div class="g">{soon}</div></section>\n' if SHOW_SOON else ''))
    return (head('El Brisa · Ventilador retro sin cable · Cositas Lindas Co.', 'El Brisa: ventilador retro sin cable, recargable por USB-C, en beige y verde.')
            + ann() + header() + '<main>\n' + main + more(PRODUCTS[0]) + '</main>\n' + foot(PRODUCTS[0]) + tail(PRODUCTS[0]))


def card(p, k=0):
    """a product card (same look for every product, no colour per product): real photo, discount chip, name, line,
    price, colour dots, quick add"""
    off = round((p['was'] - p['price']) / p['was'] * 100)
    dots = ''.join(f'<i style="--c:{sw}" title="{n}"></i>' for i, n, sw in p['colors'])
    return (f'<article class="pcard" data-tags="{" ".join(p["tags"])}" style="--k:{k}">'
            f'<a class="ph" href="{p["page"]}"><img src="{p["card"]}" alt="{esc(p["name"].capitalize())}" loading="lazy"><span class="offc">{off}% off</span></a>'
            f'<div class="tx"><a href="{p["page"]}"><h3>{p["name"]}</h3></a><p>{p["line"]}</p>'
            f'<div class="pr"><b>{money(p["price"])}</b><s>{money(p["was"])}</s></div>'
            f'<div class="row"><span class="dots" aria-label="Colores">{dots}</span><button type="button" class="qa" data-p="{p["id"]}">Agregar</button></div></div></article>')


def more(p):
    cards = ''.join(card(x, k) for k, x in enumerate(y for y in PRODUCTS if y['id'] != p['id']))
    return (f'<section class="more"><div class="sh"><h2>más<br>cositas</h2><p>Sumá otra y armá tu combo: llevando 3 cositas distintas, 10% off en todo.</p></div>'
            f'<div class="pg4">{cards}</div><p class="ok qaok" aria-live="polite"></p></section>\n')


def cartpage():
    main = ('<section class="pg"><div class="crumbs mono"><a href="web-v001.html">Inicio</a> / Carrito</div><h1 style="font-size:clamp(3rem,8vw,7rem);margin-bottom:.4em">tu carrito</h1>'
            '<div class="cartp"><div class="items"></div><aside class="sum"><div class="free"></div>'
            '<div class="l"><span>Subtotal</span><span class="s-sub"></span></div><div class="l"><span>Llevando 2: 15% off</span><span class="s-two"></span></div><div class="l"><span>Combo de 3 cositas: 10% off</span><span class="s-combo"></span></div>'
            '<div class="l"><span>Código</span><span class="s-code"></span></div><div class="l"><span>Envío</span><span class="s-ship"></span></div>'
            '<div class="l t"><span>Total</span><span class="s-tot"></span></div><div class="l"><span>Por transferencia (10% off)</span><b class="s-tr"></b></div>'
            '<form class="code"><input placeholder="Código de descuento" aria-label="Código de descuento"><button class="btn ghost" type="submit">Usar</button></form><p class="codem mono" aria-live="polite"></p>'
            '<button class="btn pay" type="button" style="width:100%;height:58px;background:var(--pasto)">Pagar con Mercado Pago</button><p class="paym demo" aria-live="polite"></p>'
            '<p class="demo cnote">3 cuotas sin interés · cambios gratis por&nbsp;30&nbsp;días</p></aside></div></section>\n')
    return (head('Carrito · Cositas Lindas Co.', 'Tu carrito de Cositas Lindas Co.', 'og/home.jpg?v=1', 'Cositas Lindas Co.: aire lindo a precio de bazar') + ann() + header() + '<main>\n' + main + '</main>\n' + foot() + tail())


def write(name, s):
    assert '#fff"' not in s.lower() and '#ffffff' not in s.lower(), name
    open(os.path.join(HERE, name), 'w').write(s)
    print('ok', name, len(s))


if __name__ == '__main__':
    write('web-v001.html', home())
    write('web-producto.html', product())
    write('web-carrito.html', cartpage())
    import build_manual
    write('manual-v001.html', build_manual.page())
    import bazar
    bazar.build(write)
    import research
    write('proximos-productos-v002.html', research.page())
