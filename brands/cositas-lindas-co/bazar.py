"""Cositas Lindas Co. · index.html: the main home (web-v002.html is its frozen first draft), a bazaar with the whole first batch (five cositas), plus one product page
per new product (web-producto-<id>.html). The Brisa keeps its own landing (web-v001.html) and product page (web-producto.html).
Run through build_site.py (it calls build())."""
from build_site import (head, ann, header, foot, tail, buybox, card, more, preloader, flor, badge, pays, money, esc, LOGO, RATING, NREV, FREE, SHOW_COMBOS, SHOW_FAVS)
from catalog import PRODUCTS, BY_ID

CHIPS = [('todo', 'Todo'), ('escritorio', 'Para el escritorio'), ('cartera', 'Para la cartera'), ('cuello', 'Para el cuello'), ('mochila', 'Para la mochila'), ('regalo', 'Para regalar')]
# soft tints of the brand colours (lilac, sky, peach): calm next to the photos, not a jumble (owner, 2026-12-02)
COMBOS = [('combo oficina', 'Para el escritorio y la cartera.', ['brisa', 'brisita', 'llaverito'], '#C9B3E2', 'var(--tinta)'),
          ('combo viajero', 'Colectivo, plaza y paraguas.', ['cuellito', 'pinzita', 'llaverito'], '#A9D0EA', 'var(--tinta)'),
          ('combo regalo', 'Uno para vos, dos para regalar.', ['brisita', 'cuellito', 'llaverito'], '#F4C7A6', 'var(--tinta)')]
# combo photos: other shots than the shop cards above, so no photo shows twice
COMBO_IMG = {'brisa': 'media/fotos/color-beige.jpg', 'brisita': 'media/productos/brisita-beige.jpg', 'cuellito': 'media/productos/cuellito-blanco.jpg',
             'pinzita': 'media/productos/pinzita-trio.jpg', 'llaverito': 'media/productos/llaverito-cuatro.jpg'}
REVS = [('El Brisita entra en la cartera y en la oficina lo paro al lado de la compu. Lo uso todo el día.', 'Martina', 'Brisita beige', 'var(--chicle)', 'var(--tinta)'),
        ('Me colgué el Cuellito en el 60 y llegué al trabajo sin transpirar. La placa fría es lo más.', 'Juan', 'Cuellito blanco', 'var(--pileta)', 'var(--tinta)'),
        ('Compré el combo regalo para mis sobrinas y terminé quedándome un Llaverito rosa.', 'Sofi', 'Combo regalo', 'var(--mostaza)', 'var(--tinta)'),
        ('La Pinzita va enganchada al cochecito. Mi hija duerme la siesta fresquita.', 'Lucía', 'Pinzita verde hielo', 'var(--pasto)', 'var(--crema)')]
FAQ = [('¿Cuánto dura la batería?', 'Depende de la cosita y la velocidad: el Llaverito rinde unas horas y la Pinzita hasta 7. Con la primera tanda publicamos la medición real de cada una.'),
       ('¿Cómo se cargan?', 'Todas con el cable USB-C que viene en la caja, en cualquier cargador de celu o en la compu.'),
       ('¿Qué es el combo de 3?', 'Si llevás 3 cositas distintas, te descontamos 10% en todo. Se aplica solo en el carrito.'),
       ('¿Cuánto tarda el envío?', 'En CABA llega en 24 a 48 h, en GBA en 2 a 3 días y al resto del país en 3 a 6 días. Gratis desde $50.000.'),
       ('¿Cómo pago?', 'Con tarjeta en 3 cuotas sin interés, con Mercado Pago o por transferencia con 10% off.'),
       ('¿Y si no me gusta el color?', 'Lo cambiás gratis dentro de los 30 días, sin vueltas. Escribinos por WhatsApp.')]


HOME_MANI = ['Cositas Lindas es una manera de mirar la casa.',
             'Creemos que un objeto chiquito puede cambiarte la tarde: el ventilador que suena a verano en lo de la abuela, la taza que elegiste por el color.',
             'Las buscamos por el mundo, las traemos de a tandas y les ponemos nombre. Que el escritorio sea un lugar lindo para estar. Que el calor se pase con estilo. Que regalar sea fácil.',
             'Cositas lindas, para darse gustos chiquitos todos los días.']


def collage():
    """slide 1: four real photos (the sharpest of the catalog), rounded, with round price stickers"""
    tiles = [(BY_ID['llaverito'], 'media/productos/llaverito-mochila.jpg', 'var(--mostaza)', -8),
             (BY_ID['cuellito'], 'media/productos/cuellito-hombro.jpg', 'var(--crema)', 6),
             (BY_ID['brisita'], 'media/productos/brisita-beige.jpg', 'var(--pileta)', 7),
             (BY_ID['brisa'], 'media/fotos/color-beige.jpg', 'var(--chicle)', -6)]
    return ''.join(f'<a class="tl" href="{p["page"]}" style="--rot:{r}deg;--k:{k}"><img src="{src}" alt="{esc(p["name"].capitalize())}"><span class="st" style="--sc:{sc}"><small>{p["short"]}</small><b>{money(p["price"])}</b></span></a>'
                   for k, (p, src, sc, r) in enumerate(tiles))


def slide(k, n, bg, fg, kicker, title, line, price, buttons, media, mcls):
    return (f'<div class="sl" role="group" aria-roledescription="diapositiva" aria-label="{k + 1} de {n}"><div class="pn" style="background:{bg};color:{fg}"><span class="mono">{kicker}</span>{title}'
            f'<p class="sb">{line}</p>{price}<div class="btns">{buttons}</div></div><div class="fx {mcls}">{media}</div></div>')


def full(k, n, img, alt, pos, wall, kicker, title, line, price, buttons, var):
    """a full-photo slide: the creative photo fills the rounded slide, the text sits on its free wall (var 'wall')
    or in a cream card (var 'card'); on phones the photo goes first and the text under it, on the wall's colour"""
    return (f'<div class="sl full {var}" role="group" aria-roledescription="diapositiva" aria-label="{k + 1} de {n}" style="--pos:{pos};--wall:{wall}">'
            f'<div class="fx"><img src="{img}" alt="{alt}"></div><div class="pn"><span class="mono">{kicker}</span>{title}'
            f'<p class="sb">{line}</p>{price}<div class="btns">{buttons}</div></div></div>')


def hero():
    low = min(PRODUCTS, key=lambda p: p['price'])
    ll = BY_ID['llaverito']
    off = lambda p: round((p['was'] - p['price']) / p['was'] * 100)
    cheap3 = sorted(PRODUCTS, key=lambda p: p['price'])[:3]
    full3 = sum(p['price'] for p in cheap3)
    # balanced break: two lines of about the same length on desktop ("aire lindo a / precio de bazar"); three on phones
    t1 = ('<h1><span class="ln"><span style="--d:.05s">aire lindo<span class="dk"> a</span></span></span>'
          '<span class="ln"><span style="--d:.15s"><span class="mo">a </span>precio <br class="m">de bazar</span></span></h1>')
    p1 = (f'<a class="hr" href="#resenas"><span>★★★★★</span> <b>{RATING}</b> · {NREV} reseñas<i class="wl"> · </i><em class="wt"><b>Combo de 3:</b> 10% off</em></a>'
          f'<div class="hp"><div class="row"><small class="from">desde</small><b>{money(low["price"])}</b></div></div>' + pays(low['price']))
    p2 = (f'<div class="hp"><div class="row"><small class="from">desde</small><b>{money(full3 * .9)}</b><s>{money(full3)}</s><span class="off">10% off</span></div></div>')
    p3 = (f'<div class="hp"><div class="row"><b>{money(ll["price"])}</b><s>{money(ll["was"])}</s><span class="off">{off(ll)}% off</span></div></div>' + pays(ll['price']))
    trio = ''.join(f'<a class="tl" href="{BY_ID[i]["page"]}" style="--k:{k}"><img src="{src}" alt="{esc(BY_ID[i]["name"].capitalize())}"></a>'
                   for k, (i, src) in enumerate([('pinzita', 'media/productos/pinzita-trio.jpg'), ('cuellito', 'media/productos/cuellito-brazo.jpg'), ('brisita', 'media/productos/brisita-mano.jpg')]))
    br = BY_ID['brisa']
    pb = (f'<div class="hp"><div class="row"><b>{money(br["price"])}</b><s>{money(br["was"])}</s><span class="off">{off(br)}% off</span></div></div>' + pays(br['price']))
    N = 5
    slides = [
        # first (owner's favourite): the Brisa, a colour block on one side, the creative photo on the other (owner, 2026-12-02)
        slide(0, N, '#c9b3e2', 'var(--tinta)', 'El Brisa · beige o verde', '<h2 class="tt" style="--ts:min(6.6vw,14vh);--tm:13vw">la merienda<br>con brisa</h2>',
              'El ventilador retro de escritorio, con teclas de máquina de escribir. Sin cable: se carga por <span class="nw">USB-C</span>.', pb,
              f'<a class="btn" href="{br["page"]}">Comprar el Brisa</a><a class="btn ghost" href="{br["landing"]}">Conocé su historia</a>',
              f'<a class="tl one" href="{br["page"]}"><img src="media/fotos/te.jpg" alt="Una señora con anteojos de sol sirve té en una cafetería pastel, con un ventilador en la mesa" style="object-position:50% 30%"></a>', 'solo'),
        slide(1, N, 'var(--chicle)', 'var(--tinta)', 'Primera tanda · cinco cositas', t1,
              'Ventiladores sin cable para el escritorio, la cartera, el cuello y la mochila. Todos se cargan por <span class="nw">USB-C</span>.', p1,
              '<a class="btn" href="#tienda">Ver las cositas</a><a class="btn ghost" href="#combo">Armá tu combo</a>', collage(), 'clg'),
        slide(2, N, 'var(--pileta)', 'var(--tinta)', 'Combo de 3 · 10% off', '<h2 class="tt" style="--ts:min(9vw,17vh)">armá<br>tu combo</h2>',
              'Llevando tres cositas distintas te descontamos 10% en todo. Se aplica solo en el carrito.', p2,
              '<a class="btn" href="#combo">Ver los combos</a><a class="btn ghost" href="#tienda">Armar el mío</a>', trio, 'trio'),
        full(3, N, 'media/fotos/peluqueria.jpg', 'Una señora lee bajo el secador de pelo, con un ventilador en un carrito al lado', '50% 22%', '#f2b3c8',
             'Para la pelu, la ofi y la siesta', '<h2 class="tt" style="--ts:min(5.4vw,10.5vh);--tm:13vw">fresquita<br>todo el día</h2>',
             'Cinco cositas sin cable, de $9.900 a $44.900. Llevando tres, 10% off en todo.', '',
             '<a class="btn" href="#tienda">Ver las cositas</a><a class="btn ghost" href="#combo">Armá tu combo</a>', 'card'),
        slide(4, N, 'var(--mostaza)', 'var(--tinta)', 'Para regalar · cuatro colores', '<h2 class="tt" style="--ts:min(7.6vw,15vh);--tm:13.5vw">regalitos<br>que soplan</h2>',
              'El Llaverito se cuelga de la mochila y viene en su caja. Si es para regalar, va con tarjetita escrita a mano.', p3,
              f'<a class="btn" href="{ll["page"]}">Comprar el Llaverito</a><a class="btn ghost" href="#regalo">Más regalos</a>',
              '<a class="tl one" href="web-producto-llaverito.html"><img src="media/productos/llaverito-cuatro.jpg" alt="El Llaverito en verde, rosa, blanco y naranja"></a>', 'solo')]
    dots = ''.join(f'<button type="button" aria-label="Ir a la {k + 1}"{" class=on" if k == 0 else ""}></button>' for k in range(len(slides)))
    return (f'<section class="hero bz hs" id="top" aria-roledescription="carrusel" aria-label="Lo nuevo de Cositas Lindas"><div class="trk">{"".join(slides)}</div>'
            f'<div class="ctl"><button type="button" class="pv" aria-label="Anterior"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M19 12H5M11 6l-6 6 6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button><div class="dts">{dots}</div><button type="button" class="nx" aria-label="Siguiente"><svg viewBox="0 0 24 24" width="20" height="20" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"/></svg></button></div></section>\n')


def shop():
    chips = ''.join(f'<button type="button" data-f="{f}"{" class=on" if f == "todo" else ""}>{t}</button>' for f, t in CHIPS)
    cards = ''.join(card(p, k) for k, p in enumerate(PRODUCTS))
    return (f'<section class="shop" id="tienda"><div class="sh" data-rise><h2>las cinco<br>cositas</h2><p>La primera tanda: cinco ventiladores sin cable. Elegí por dónde lo vas a usar.</p></div>'
            f'<div class="chips" role="group" aria-label="Filtrar">{chips}</div>'
            f'<div class="pg5">{cards}</div></section>\n')


def combos():
    out = ''
    for t, d, ids, bg, fg in COMBOS:
        ps = [BY_ID[i] for i in ids]
        full = sum(p['price'] for p in ps)
        # the three cositas as photos, each with its name and price on a cream sticker: you see what you take (owner, 2026-12-02)
        ims = ''.join(f'<a href="{p["page"]}" style="--k:{k}"><img src="{COMBO_IMG[p["id"]]}" alt="{esc(p["name"].capitalize())}" loading="lazy">'
                      f'<span>{p["short"]}<small>{money(p["price"])}</small></span></a>' for k, p in enumerate(ps))
        out += (f'<article style="--bg:{bg};--fg:{fg}"><h3>{t}</h3><p>{d}</p><div class="cph">{ims}</div>'
                f'<div class="cp"><b>{money(full * .9)}</b><s>{money(full)}</s></div><button type="button" class="btn" data-combo="{",".join(ids)}">Llevar el combo</button></article>')
    return (f'<section class="combo" id="combo"><div class="sh" data-rise><h2>armá<br>tu combo</h2><p>Llevando 3 cositas distintas te descontamos 10% en todo. Estos ya vienen armados; '
            f'si querés otros, sumalos al carrito y el descuento se aplica solo.</p></div><div class="g3" data-rise>{out}</div></section>\n')


def fav():
    """two favourites side by side, each a small block (the catalog photos are not big enough to fill half the screen)"""
    def one(n, p, img, alt, bdg, bc, bg, line, b2):
        return (f'<div class="in" style="--bg:{bg}"><div class="ph"><img src="{img}" alt="{alt}" loading="lazy"></div>'
                f'<div class="tx"><span class="mono">Cosita favorita</span><h2>{p["name"]}</h2><p>{line}</p>'
                f'<div class="price"><b>{money(p["price"])}</b><s>{money(p["was"])}</s></div>'
                f'<div class="btns"><a class="btn" href="{p["page"]}">Comprar el {p["short"]}</a>{b2}</div></div></div>')
    br, cu = BY_ID['brisa'], BY_ID['cuellito']
    return ('<section class="fav fav2" data-rise>'
            + one(1, br, 'media/fotos/par.jpg', 'El Brisa en verde y en beige, en una mesa al aire libre', 'favorito', 'var(--uva)', 'var(--mostaza)',
                  'El ventilador retro de escritorio, con teclas de máquina de escribir. En beige o verde.', f'<a class="btn ghost" href="{br["landing"]}">Su historia</a>')
            + one(2, cu, 'media/productos/cuellito-blanco.jpg', 'El Cuellito colgado del cuello', 'manos<br>libres', 'var(--chicle)', 'var(--pileta)',
                  'Se cuelga del cuello y te tira aire en la cara. Para el colectivo, el subte o la fila del banco.', '')
            + '</section>\n')


def home():
    ic = flor('ic')
    w1 = ''.join(f'<span{" class=br" if t[0].isupper() else ""}>{ic}{t}</span>' for t in ['Cositas Lindas', 'aire a precio de bazar', 'cinco cositas', 'sin cable'] * 2)
    w2 = ''.join(f'<span>{ic}{t}</span>' for t in ['para el escritorio', 'para la cartera', 'para el cuello', 'para la mochila'] * 2)
    words = f'<section class="words" aria-hidden="true"><div class="row">{w1}</div><div class="row">{w2}</div></section>\n'
    mani = ('<section class="mani" id="manifiesto"><div class="in">' + ''.join(f'<p>{esc(p)}</p>' for p in HOME_MANI)
            + f'<div class="sig">{flor()}{LOGO}</div></div></section>\n')
    gift = ('<section class="gift" id="regalo" data-rise><div class="ph"><img src="media/fotos/te.jpg" alt="Una señora con anteojos de sol sirve té en una cafetería pastel, con el Brisa en la mesa" loading="lazy"></div>'
            '<div class="tx"><span class="mono">Para regalar</span><h2>regalos<br>que dan aire</h2><p>Cada cosita viene en su caja con el cable USB-C. Si es para regalar, le sumamos una tarjetita escrita a mano.</p>'
            '<ul><li>Desde $9.900, para quedar bien sin gastar de más</li><li>Combo de 3: 10% off en todo</li><li>Tarjetita escrita a mano, gratis</li></ul>'
            '<a class="btn" href="#combo" style="align-self:flex-start">Ver los combos</a></div></section>\n')
    revs = ''.join(f'<article style="--bg:{bg};--fg:{fg}"><div>★★★★★</div><p>{esc(t)}</p><small>{w} · {c}</small></article>' for t, w, c, bg, fg in REVS)
    revs = (f'<section class="revs" id="resenas"><div class="sh" data-rise><h2>lo que dicen<br>en casa</h2><p><b>★★★★★ {RATING} de 5</b> en {NREV} reseñas. Acá van algunas.</p></div>'
            f'<div class="g" data-rise>{revs}</div></section>\n')
    ben = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in [('envío gratis', f'Desde {money(FREE)} a todo el país.'), ('3 cuotas', 'Sin interés con todas las tarjetas.'),
                                                           ('10% off', 'Pagando por transferencia.'), ('cambios', 'Gratis por 30 días.')])
    ben = f'<section class="ben" data-rise><div class="g">{ben}</div></section>\n'
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(a)}</p></details>' for q, a in FAQ)
    faq = f'<section class="faq" id="ayuda"><div data-rise><span class="mono kk">Ayuda</span><h2>preguntas<br>lindas</h2></div><div data-rise>{faq}</div></section>\n'
    club = ('<section class="club" id="club"><span class="mono">Club Cosita</span><h2>sumate al club</h2>'
            '<p>Te avisamos antes que a nadie cuando llega una tanda nueva y te regalamos 10% en tu primera compra.</p>'
            '<form><input type="email" required placeholder="tu mail" aria-label="Tu mail"><button class="btn" type="submit">Quiero mi 10%</button></form><p class="done" aria-live="polite"></p></section>\n')
    end = ('<section class="end"><div class="et"><h2 data-rise>llevate una<br>cosita linda</h2><p data-rise>El calor llega igual. Que te encuentre con una cosita linda cerca.</p>'
           '<a class="btn" href="#tienda">Ver las cositas</a></div><div class="endv ph4"><img src="media/fotos/peluqueria.jpg" alt="Una señora lee bajo el secador de pelo, con un ventilador en un carrito al lado" loading="lazy"></div></section>\n')
    page = (head('Cositas Lindas Co. · Aire lindo a precio de bazar', 'Cositas Lindas Co.: ventiladores sin cable y cositas lindas para la casa, desde $9.900. Primera tanda: cinco cositas.', 'og/home.jpg?v=1', 'Cositas Lindas Co.: aire lindo a precio de bazar, desde $9.900')
            + preloader() + ann() + header() + '<main>\n' + hero() + shop() + (fav() if SHOW_FAVS else '') + (combos() if SHOW_COMBOS else '') + revs + ben + words + mani + gift + faq + club + end + '</main>\n' + foot() + tail())
    if not SHOW_COMBOS:  # the combos block is hidden: its buttons go to the shop
        page = (page.replace('<a class="btn" href="#combo">Ver los combos</a><a class="btn ghost" href="#tienda">Armar el mío</a>', '<a class="btn" href="#tienda">Armar el mío</a>')
                .replace('<a class="btn ghost" href="#combo">Armá tu combo</a>', '').replace('href="#combo" style="align-self:flex-start">Ver los combos', 'href="#tienda" style="align-self:flex-start">Ver las cositas'))
    return page


def product(p):
    specs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in p['specs'])
    main = (f'<section class="pg"><div class="crumbs mono"><a href="index.html">Inicio</a> / <a href="index.html#tienda">Tienda</a> / {p["short"]}</div><div id="comprar">{buybox("h1", True, p)}</div></section>\n'
            f'<section class="fsec"><div class="faq ficha"><div><span class="mono kk">Ficha</span><h2>todo sobre<br>{p["name"]}</h2></div>'
            f'<div><table class="tabl">{specs}</table><form class="ship" style="margin-top:28px"><input inputmode="numeric" maxlength="4" placeholder="Tu código postal" aria-label="Código postal"><button class="btn light" type="submit">Calcular envío</button></form>'
            f'<p class="shipr" aria-live="polite"></p></div></div></section>\n')
    return (head(f'{p["short"]} · {p["kind"]} · Cositas Lindas Co.', f'{p["short"]}: {p["kind"].lower()}, recargable por USB-C. {p["line"]}', f'og/{p["id"]}.jpg?v=1', f'{p["short"]}: {p["kind"].lower()} · Cositas Lindas Co.')
            + ann() + header() + '<main>\n' + main + more(p) + '</main>\n' + foot(p) + tail(p))


def build(write):
    write('index.html', home())
    for p in PRODUCTS[1:]:
        write(p['page'], product(p))
