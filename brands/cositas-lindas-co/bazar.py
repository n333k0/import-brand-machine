"""Cositas Lindas Co. · web-v002: the main home, a bazaar with the whole first batch (five cositas), plus one product page
per new product (web-producto-<id>.html). The Brisa keeps its own landing (web-v001.html) and product page (web-producto.html).
Run through build_site.py (it calls build())."""
from build_site import (head, ann, header, foot, tail, buybox, card, more, preloader, flor, badge, pays, money, esc, LOGO, RATING, NREV, FREE)
from catalog import PRODUCTS, BY_ID

CHIPS = [('todo', 'Todo'), ('escritorio', 'Para el escritorio'), ('cartera', 'Para la cartera'), ('cuello', 'Para el cuello'), ('mochila', 'Para la mochila'), ('regalo', 'Para regalar')]
COMBOS = [('combo oficina', 'Para el escritorio y la cartera.', ['brisa', 'brisita', 'llaverito'], 'var(--pileta)', 'var(--tinta)'),
          ('combo viajero', 'Colectivo, plaza y paraguas.', ['cuellito', 'pinzita', 'llaverito'], 'var(--chicle)', 'var(--tinta)'),
          ('combo regalo', 'Uno para vos, dos para regalar.', ['brisita', 'cuellito', 'llaverito'], 'var(--uva)', 'var(--crema)')]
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


def hero():
    low = min(PRODUCTS, key=lambda p: p['price'])
    tiles = [(BY_ID['llaverito'], 'media/productos/llaverito-mochila.jpg', 'var(--mandarina)', -8),
             (BY_ID['cuellito'], 'media/productos/cuellito-hombro.jpg', 'var(--pileta)', 6),
             (BY_ID['brisita'], 'media/productos/brisita-mano.jpg', 'var(--chicle)', 7),
             (BY_ID['brisa'], 'media/fotos/par.jpg', 'var(--mostaza)', -6)]
    col = ''.join(f'<a class="tl" href="{p["page"]}" style="--bg:{bg};--r:{r}deg;--k:{k}"><img src="{src}" alt="{esc(p["name"].capitalize())}"><span class="st"><small>{p["short"]}</small><b>{money(p["price"])}</b></span></a>'
                  for k, (p, src, bg, r) in enumerate(tiles))
    return (f'<section class="hero bz" id="top"><div class="pn"><span class="mono">Primera tanda · cinco cositas</span>'
            f'<h1><span class="ln"><span style="--d:.05s">aire lindo</span></span><span class="ln"><span style="--d:.15s">a precio</span></span><span class="ln"><span style="--d:.25s">de bazar</span></span></h1>'
            f'<p class="sb">Ventiladores sin cable para el escritorio, la cartera, el cuello y la mochila. Todos se cargan por <span class="nw">USB-C</span>.</p>'
            f'<a class="hr" href="#resenas"><span>★★★★★</span> <b>{RATING}</b> · {NREV} reseñas<i class="wl"> · </i><em class="wt"><b>Combo de 3:</b> 10% off</em></a>'
            f'<div class="hp"><div class="row"><small class="from">desde</small><b>{money(low["price"])}</b><s>{money(low["was"])}</s><span class="off">{round((low["was"] - low["price"]) / low["was"] * 100)}% off</span></div></div>'
            + pays(low['price']) +
            f'<div class="btns"><a class="btn" href="#tienda">Ver las cositas</a><a class="btn ghost" href="#combo">Armá tu combo</a></div></div>'
            f'<div class="fx clg" aria-label="Las cositas de la primera tanda">{col}</div></section>\n')


def shop():
    chips = ''.join(f'<button type="button" data-f="{f}"{" class=on" if f == "todo" else ""}>{t}</button>' for f, t in CHIPS)
    cards = ''.join(card(p, k) for k, p in enumerate(PRODUCTS))
    soon = ('<article class="pcard soonc" data-tags="escritorio regalo"><div class="ph"><span class="fl">' + flor('', 'var(--crema)') + '</span><span class="mono">Cosita Nº 6 · pronto</span></div>'
            '<div class="tx"><h3>una lámpara para prender de día</h3><p>La estamos buscando para la próxima tanda: recargable, para la mesa de luz y los cortes de luz.</p>'
            '<div class="row"><a class="qa" href="#club">Avisame</a></div></div></article>')
    return (f'<section class="shop" id="tienda"><div class="sh" data-rise><h2>la primera<br>tanda</h2><p>Cinco cositas que traen aire. Elegí por dónde la vas a usar.</p></div>'
            f'<div class="chips" role="group" aria-label="Filtrar">{chips}</div>'
            f'<div class="pg3">{cards}{soon}</div></section>\n')


def combos():
    out = ''
    for t, d, ids, bg, fg in COMBOS:
        ps = [BY_ID[i] for i in ids]
        full = sum(p['price'] for p in ps)
        # names as stickers (the photos are already in the grid above: no photo twice on a page)
        ims = ''.join(f'<a href="{p["page"]}" style="--k:{k}">{p["short"]}<small>{money(p["price"])}</small></a>' for k, p in enumerate(ps))
        out += (f'<article style="--bg:{bg};--fg:{fg}"><h3>{t}</h3><p>{d}</p><div class="ims">{ims}</div>'
                f'<div class="cp"><b>{money(full * .9)}</b><s>{money(full)}</s></div><button type="button" class="btn light" data-combo="{",".join(ids)}">Llevar el combo</button></article>')
    return (f'<section class="combo" id="combo"><div class="sh" data-rise><h2>armá<br>tu combo</h2><p>Llevando 3 cositas distintas te descontamos 10% en todo. Estos ya vienen armados; '
            f'si querés otros, sumalos al carrito y el descuento se aplica solo.</p></div><div class="g3" data-rise>{out}</div></section>\n')


def fav():
    p = BY_ID['brisa']
    return (f'<section class="fav" data-rise><div class="ph"><img src="media/fotos/color-verde.jpg" alt="El Brisa verde en un escritorio" loading="lazy">{badge("el<br>favorito", "var(--uva)")}</div>'
            f'<div class="tx"><span class="mono">Cosita Nº 1</span><h2>el brisa</h2><p>El ventilador retro de escritorio, con teclas de máquina de escribir. En beige o verde.</p>'
            f'<div class="price"><b>{money(p["price"])}</b><s>{money(p["was"])}</s></div>'
            f'<div class="btns"><a class="btn" href="{p["page"]}">Comprar el Brisa</a><a class="btn ghost" href="{p["landing"]}">Conocé su historia</a></div></div></section>\n')


def home():
    ic = flor('ic')
    w1 = ''.join(f'<span{" class=br" if t[0].isupper() else ""}>{ic}{t}</span>' for t in ['Cositas Lindas', 'aire a precio de bazar', 'cinco cositas', 'sin cable'] * 2)
    w2 = ''.join(f'<span>{ic}{t}</span>' for t in ['para el escritorio', 'para la cartera', 'para el cuello', 'para la mochila'] * 2)
    words = f'<section class="words" aria-hidden="true"><div class="row">{w1}</div><div class="row">{w2}</div></section>\n'
    gift = ('<section class="gift" id="regalo" data-rise><div class="ph"><img src="media/fotos/te.jpg" alt="Una señora con anteojos de sol sirve té en una cafetería pastel, con un ventilador en la mesa" loading="lazy"></div>'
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
    end = ('<section class="end"><div class="et"><h2 data-rise>llevate<br>una linda</h2><p data-rise>El calor llega igual. Que te encuentre con una cosita linda cerca.</p>'
           '<a class="btn" href="#tienda">Ver las cositas</a></div><div class="endv ph4"><img src="media/fotos/peluqueria.jpg" alt="Una señora lee bajo el secador de pelo, con un ventilador en un carrito al lado" loading="lazy"></div></section>\n')
    return (head('Cositas Lindas Co. · Aire lindo a precio de bazar', 'Cositas Lindas Co.: ventiladores sin cable y cositas lindas para la casa, desde $9.900. Primera tanda: cinco cositas.')
            + preloader() + ann() + header() + '<main>\n' + hero() + shop() + combos() + words + fav() + gift + revs + ben + faq + club + end + '</main>\n' + foot() + tail())


def product(p):
    specs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in p['specs'])
    main = (f'<section class="pg"><div class="crumbs mono"><a href="web-v002.html">Inicio</a> / <a href="web-v002.html#tienda">Tienda</a> / {p["short"]}</div><div id="comprar">{buybox("h1", True, p)}</div></section>\n'
            f'<section class="fsec"><div class="faq ficha"><div><span class="mono kk">Ficha</span><h2>todo sobre<br>{p["name"]}</h2></div>'
            f'<div><table class="tabl">{specs}</table><form class="ship" style="margin-top:28px"><input inputmode="numeric" maxlength="4" placeholder="Tu código postal" aria-label="Código postal"><button class="btn light" type="submit">Calcular envío</button></form>'
            f'<p class="shipr" aria-live="polite"></p></div></div></section>\n')
    return (head(f'{p["short"]} · {p["kind"]} · Cositas Lindas Co.', f'{p["short"]}: {p["kind"].lower()}, recargable por USB-C. {p["line"]}')
            + ann() + header() + '<main>\n' + main + more(p) + '</main>\n' + foot(p) + tail(p))


def build(write):
    write('web-v002.html', home())
    for p in PRODUCTS[1:]:
        write(p['page'], product(p))
