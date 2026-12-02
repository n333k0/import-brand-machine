"""INU by ikon · inner pages of the animated web (2026-12-01): shop, one page per product, cart and help.
Every web-animada version links here (header, product cards, buttons, footer), so every click lands somewhere real.
Shared: web/anim.css (header, buttons, versions menu) + web/shop.css + web/shop.js (cart in the browser, demo only).
Run through build_web.py (it calls build_shop at the end), or alone: python3 brands/inu-by-ikon/g4/build_web_shop.py"""
import os
from build_web import BRAND, FONTS, LK, COLORS, PAGES, esc, no_white

ROPE = [c for c in COLORS]
SIZES = ['XS', 'S', 'M', 'L', 'XL']
CATS = [('sogas', 'Sogas y correas', 'Soga de escalada trenzada, con mosquetón de metal. La correa es lo primero que hacemos.'),
        ('collares', 'Collares y arneses', 'Trenzados en la misma soga, con hebilla de metal. Del XS al XL.'),
        ('kits', 'Kits', 'Correa y collar del mismo color, en su caja. El kit sale más barato que por separado.'),
        ('regalos', 'Regalos y accesorios', 'Cajas con moño, chapitas grabadas y juguetes de soga.')]
COMMON = [('Envío y cambios', 'En CABA y GBA llega en 24 a 48 horas; al resto del país, por correo. Tenés 30 días para cambiar talle o color.'),
          ('Cuidado', 'Va al lavarropas con agua fría, dentro de una funda. Se seca al aire en una tarde.')]
# slug, name, one-liner, price, photos, tag, categories, size label, sizes, colours, text, facts
CATALOG = [
    ('correa-soga', 'Correa de soga 1,8 m', 'Soga de escalada trenzada', 54000,
     ['images/_thumbs/42-product-coil-butter.jpg', 'images/_thumbs/41-product-leashes-white.jpg', 'images/_thumbs/03-pov-pink-leash.jpg', 'images/_thumbs/04-leashes-lamp.jpg'],
     'Más vendida', ['sogas'], 'Largo', ['1,2 m', '1,8 m', '2,5 m'], ROPE,
     'La correa de todos los días. Soga de escalada trenzada de 10 mm, mosquetón de metal macizo y una manija que no lastima la mano aunque tire.',
     [('Material', 'Soga de escalada trenzada de 10 mm. Mosquetón y anilla de metal macizo.'), ('Medidas', '1,2 m, 1,8 m o 2,5 m de largo. Para perros de hasta 60 kg.')]),
    ('correa-manos-libres', 'Correa manos libres', 'Cruzada al pecho', 55000,
     ['images/_thumbs/46-product-crossbody-hook.jpg', 'images/_thumbs/08-crossbody-blue.jpg', 'images/_thumbs/57-manos-ocupadas-cafe-cobalt.jpg', 'images/_thumbs/58-manos-ocupadas-mate-sage.jpg'],
     '', ['sogas'], 'Largo', ['Regulable de 1,2 a 2 m'], ROPE,
     'Va cruzada al pecho o a la cintura y te deja las dos manos libres: el mate, el café, la bolsita. Se regula en un segundo.',
     [('Material', 'Soga de escalada trenzada de 10 mm, dos mosquetones de metal y regulador.'), ('Medidas', 'Regulable de 1,2 a 2 m. Se usa cruzada, a la cintura o como correa común.')]),
    ('correa-corta', 'Correa corta de ciudad', 'Para cruzar y para el subte', 42000,
     ['images/_thumbs/47-product-hand-knot.jpg', 'images/_thumbs/40-product-heart-knot.jpg', 'images/_thumbs/41-product-leashes-white.jpg'],
     '', ['sogas'], 'Largo', ['80 cm'], ROPE,
     'Ochenta centímetros con un nudo de agarre firme: para cruzar la calle, el ascensor y el subte. Liviana, entra en un bolsillo.',
     [('Material', 'Soga de escalada trenzada de 10 mm y mosquetón de metal.'), ('Medidas', '80 cm de largo. Para perros de hasta 60 kg.')]),
    ('collar-trenzado', 'Collar trenzado', 'Hebilla de metal', 24000,
     ['images/_thumbs/44-product-collar-macro.jpg', 'images/_thumbs/45-product-collar-tower.jpg', 'images/_thumbs/49-product-collar-grid.jpg'],
     '', ['collares'], 'Talle', SIZES, ROPE,
     'El collar trenzado en la misma soga que la correa, con hebilla y anilla de metal. Combina con todo lo demás.',
     [('Material', 'Soga de escalada trenzada, hebilla y anilla de metal.'), ('Medidas', 'Del XS (20 a 26 cm de cuello) al XL (50 a 62 cm). Mirá la guía de talles.')]),
    ('arnes-soga', 'Arnés de soga', 'Del XS al XL', 48000,
     ['images/_thumbs/48-product-harness-basenji.jpg', 'images/_thumbs/43-product-set-grid.jpg'],
     'Nuevo', ['collares'], 'Talle', SIZES, ROPE,
     'Arnés de pecho en soga de escalada: reparte el tirón y no aprieta el cuello. Se pone por la cabeza y cierra con una hebilla.',
     [('Material', 'Soga de escalada trenzada, hebilla y anilla de metal.'), ('Medidas', 'Del XS al XL según el contorno de pecho. Mirá la guía de talles.')]),
    ('kit-correa-collar', 'Kit correa + collar', 'En caja de regalo', 74900,
     ['images/_thumbs/50-product-gift-box.jpg', 'images/_thumbs/43-product-set-grid.jpg', 'images/_thumbs/92-product-gama-completa.jpg'],
     'Regalo', ['kits', 'regalos'], 'Talle del collar', SIZES, ROPE,
     'Correa de 1,8 m y collar del mismo color, en su caja con moño y tarjeta. Sale menos que comprarlos por separado.',
     [('Qué trae', 'Correa de soga de 1,8 m, collar trenzado y caja de regalo con tarjeta.'), ('Medidas', 'Elegís el talle del collar; la correa es de 1,8 m.')]),
    ('set-completo', 'Set completo', 'Correa, collar, arnés y bolsita', 119000,
     ['images/_thumbs/43-product-set-grid.jpg', 'images/_thumbs/92-product-gama-completa.jpg', 'images/_thumbs/50-product-gift-box.jpg'],
     '', ['kits'], 'Talle', SIZES, ROPE,
     'Todo del mismo color: correa, collar, arnés y porta bolsitas. Para salir completo desde el primer día.',
     [('Qué trae', 'Correa de 1,8 m, collar, arnés y porta bolsitas, en caja.'), ('Medidas', 'Elegís un talle para collar y arnés.')]),
    ('chapita-grabada', 'Chapita grabada', 'Con su nombre y tu teléfono', 15000,
     ['fotos-v3/_thumbs/57-tag-metal-inu.jpg'],
     '', ['regalos'], 'Terminación', ['Plateada', 'Dorada'], [],
     'Chapita de metal grabada con su nombre de un lado y tu teléfono del otro. Se engancha en la anilla del collar.',
     [('Material', 'Metal grabado a láser, con argolla.'), ('Grabado', 'Nos pasás el nombre y el teléfono por WhatsApp después de la compra.')]),
    ('juguete-soga', 'Juguete de soga', 'Nudo para tironear', 12000,
     ['fotos-v3/_thumbs/71-soga-juguete.jpg'],
     '', ['regalos'], 'Tamaño', ['Chico', 'Grande'], [c for c in COLORS if c[0] in ('Manteca', 'Rosa chicle', 'Cobalto', 'Lima')],
     'Un nudo de la misma soga para tironear en la plaza. Aguanta mordidas y va al lavarropas.',
     [('Material', 'Soga de escalada trenzada con nudos.'), ('Medidas', 'Chico: 25 cm. Grande: 40 cm.')]),
]
BY_SLUG = {c[0]: c for c in CATALOG}
# versions built by their own builder (not in PAGES), listed in the versions menu too
# floating WhatsApp button, on every page of every version (no number yet: it opens WhatsApp with the message written)
WA = ('<a class="wa" href="https://wa.me/?text=Hola%20INU%2C%20quiero%20consultar%20por%20una%20correa" target="_blank" rel="noopener" aria-label="Escribinos por WhatsApp">'
      '<svg viewBox="0 0 32 32" width="30" height="30" fill="currentColor" aria-hidden="true"><path d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.9 2 7L3 29l6.4-2c2 1.1 4.3 1.7 6.6 1.7 7.2 0 13-5.7 13-12.8S23.2 3 16 3zm0 23.4c-2.1 0-4.1-.6-5.9-1.7l-.4-.3-3.8 1.2 1.2-3.7-.3-.4c-1.2-1.8-1.8-3.8-1.8-5.9C5 9.9 9.9 5.2 16 5.2s11 4.7 11 10.6-4.9 10.6-11 10.6zm6-7.9c-.3-.2-1.9-1-2.2-1.1-.3-.1-.5-.2-.7.2-.2.3-.8 1-.9 1.2-.2.2-.3.2-.6.1-.3-.2-1.4-.5-2.6-1.6-1-.9-1.6-1.9-1.8-2.2-.2-.3 0-.5.1-.7l.5-.6c.2-.2.2-.3.3-.6.1-.2 0-.4 0-.6l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.1-.9.4-.3.3-1.2 1.1-1.2 2.8s1.2 3.2 1.4 3.5c.2.2 2.4 3.6 5.8 5 .8.3 1.4.5 1.9.7.8.3 1.5.2 2.1.1.6-.1 1.9-.8 2.2-1.5.3-.7.3-1.4.2-1.5-.1-.1-.3-.2-.6-.4z"/></svg></a>')
EXTRA = [dict(n=20, name='Tienda calma · Correas'), dict(n=21, name='Tienda calma · Videos'), dict(n=22, name='Tienda editorial · Manos libres'), dict(n=23, name='Perro boca abajo · Tienda de colores'), dict(n=24, name='Ellas pasean · Tienda editorial')]
# the colour each main photo shows
MAIN = {'correa-soga': 'Cobalto', 'correa-corta': 'Lila', 'collar-trenzado': 'Esmeralda', 'arnes-soga': 'Esmeralda', 'kit-correa-collar': 'Esmeralda', 'set-completo': 'Mandarina', 'juguete-soga': 'Manteca', 'correa-manos-libres': 'Rosa chicle'}
ALIAS = {'Correa de soga': 'correa-soga', 'Manos libres': 'correa-manos-libres', 'Kit regalo': 'kit-correa-collar'}
REVIEWS = [('Lo paseo dos veces por día y está igual que el primer día.', 'Caro', 'con Milo, galgo'),
           ('Llegó en una caja hermosa. El color es igual al de la foto.', 'Fede', 'con Tita, frenchie'),
           ('Tira como un tractor y ni se enteró. Encima se lava.', 'Nico', 'con Bruno, dálmata')]


def plink(name):
    """the product page for a product name used on the home pages"""
    for c in CATALOG:
        if c[1] == name:
            return f'web-producto-{c[0]}.html'
    return f'web-producto-{ALIAS[name]}.html'


money = lambda n: '$' + f'{n:,}'.replace(',', '.')
CART_ICON = ('<a class="cartb" href="web-carrito.html" aria-label="Carrito"><svg viewBox="0 0 24 24" width="20" height="20" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round">'
             '<path d="M5 8h14l-1.2 11.2a2 2 0 0 1-2 1.8H8.2a2 2 0 0 1-2-1.8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></svg><b data-cart-n hidden>0</b></a>')


def header(home=False):
    colores = '#colores' if home else 'web-tienda.html#colores'
    logo = LK if home else f'<a class="home" data-home href="web-animada-v016.html" aria-label="Inicio">{LK}</a>'
    return (f'<header class="hd">{logo}<nav><a href="web-tienda.html#sogas">Sogas</a><a href="web-tienda.html#collares">Collares</a><a href="web-tienda.html#kits">Kits</a>'
            f'<a href="{colores}">Colores</a><a href="web-tienda.html#regalos">Regalos</a></nav><div class="hdr-r">{CART_ICON}<a class="btn" href="web-tienda.html">Tienda</a></div></header>')


def vers(cur=None, bg='#C3A6E6', fg='#4A1332'):
    return (f'<nav class="vers" style="background:{bg};color:{fg}" aria-label="Versiones de la web animada">' + ''.join(
        f'<a href="web-animada-v{q["n"]:03d}.html"{" class=on" if q["n"] == cur else ""}>v{q["n"]} · {esc(q["name"])}</a>' for q in PAGES + EXTRA) + '</nav>')


FOOT = ('<footer class="ft"><div>' + LK + '<p style="max-width:30ch;margin-top:14px">Sogas de escalada para perros, diseñadas por ikon en Buenos Aires.</p></div>'
        '<div><b>Tienda</b><a href="web-tienda.html#sogas">Sogas</a><a href="web-tienda.html#collares">Collares</a><a href="web-tienda.html#kits">Kits</a><a href="web-tienda.html#colores">Colores</a></div>'
        '<div><b>Ayuda</b><a href="web-ayuda.html#talles">Guía de talles</a><a href="web-ayuda.html#envios">Envíos</a><a href="web-ayuda.html#cambios">Cambios</a><a href="web-ayuda.html#preguntas">Preguntas</a></div>'
        '<div><b>INU</b><a href="web-ayuda.html#historia">La historia</a><a href="web-ayuda.html#contacto">Instagram</a><a href="web-ayuda.html#contacto">WhatsApp</a><a href="web-ayuda.html#historia">ikon</a></div>'
        '<small>Borrador para presentar · precios, reseñas y condiciones de ejemplo. El carrito no cobra.</small></footer>')


def card(c):
    slug, n, d, pr, ph, tag, cats, sl, sizes, cols, txt, facts = c
    dots = ''.join(f'<i style="background:{h}"></i>' for _, h, _ in cols[:6])
    return (f'<a class="prod" href="web-producto-{slug}.html"><div class="im"><img src="{ph[0]}" alt="{esc(n)}" loading="lazy">'
            + (f'<span class="tag">{esc(tag)}</span>' if tag else '') + '<span class="add">Ver</span></div>'
            f'<div class="row"><span>{esc(n)}</span><span>{money(pr)}</span></div><div class="sub">{esc(d)}</div><div class="dots">{dots}</div></a>')


def page(title, body, desc=''):
    doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · {esc(title)}</title><meta name="robots" content="noindex">{FONTS}
<link rel="stylesheet" href="store/lockup.css"><link rel="stylesheet" href="web/anim.css?v=82"><link rel="stylesheet" href="web/shop.css?v=13"></head>
<body class="inner">
{header()}
<main>{body}</main>
{FOOT}
{vers()}
<div class="toast" role="status" aria-live="polite"></div>
{WA}
<script src="store/lockup.js" defer></script><script src="web/shop.js?v=4"></script>
<script>/* the logo and "Inicio" go back to the web version you came from */(function(){{var m=(document.referrer||'').match(/web-animada-v\\d+[^/?#]*\\.html/),h;try{{if(m)localStorage.setItem('inuHome',m[0]);h=localStorage.getItem('inuHome');}}catch(e){{h=m&&m[0];}}if(h)document.querySelectorAll('[data-home]').forEach(function(a){{a.setAttribute('href',h);}});}})();</script>
<script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    return doc


def write(f, doc):
    no_white(doc, f)
    open(os.path.join(BRAND, f), 'w').write(doc)
    print('wrote', f)


def shop_page():
    chips = ''.join(f'<a href="#{k}">{esc(t)}</a>' for k, t, _ in CATS) + '<a href="#colores">Colores</a>'
    secs = ''
    for k, t, d in CATS:
        items = ''.join(card(c) for c in CATALOG if k in c[6])
        secs += f'<section class="shop cat" id="{k}"><div class="hdr"><h2 class="anton">{esc(t)}</h2><p>{esc(d)}</p></div><div class="grid">{items}</div></section>'
    pal = ''.join(f'<a href="web-producto-correa-soga.html?c={esc(n)}" style="background:{h};color:{t}"><span>{esc(n)}</span></a>' for n, h, t in COLORS)
    body = (f'<section class="top vid"><video src="videos/cielo-02-salchicha.mp4" poster="fotos-v3/_thumbs/poster-cielo-02-salchicha.jpg" muted loop playsinline autoplay preload="metadata"></video>'
            f'<div class="tx"><p class="crumb"><a data-home href="web-animada-v016.html">Inicio</a> / Tienda</p><h1 class="anton">La tienda</h1>'
            f'<p>Todo en soga de escalada, en diez colores. Envío a todo el país y 6 cuotas sin interés.</p></div></section><nav class="chips catbar">{chips}</nav>{secs}'
            f'<section class="pal" id="colores"><div class="hdr"><h2 class="bagel">diez colores</h2><p>Tocá un color para ver la correa en ese color.</p></div><div class="g">{pal}</div></section>')
    write('web-tienda.html', page('Tienda', body))


def product_page(c):
    slug, n, d, pr, ph, tag, cats, sl, sizes, cols, txt, facts = c
    thumbs = ''.join(f'<button type="button"{" class=on" if i == 0 else ""} data-src="{p}"><img src="{p}" alt="" loading="lazy"></button>' for i, p in enumerate(ph)) if len(ph) > 1 else ''
    first = next((i for i, x in enumerate(cols) if x[0] == MAIN.get(slug)), 0)  # the colour in the photo is the one selected
    sw = ''.join(f'<button type="button" class="sw{" on" if i == first else ""}" data-name="{esc(cn)}" style="background:{h}" aria-label="{esc(cn)}"></button>' for i, (cn, h, _) in enumerate(cols))
    colrow = (f'<div class="opt"><b>Color: <span data-color>{esc(cols[first][0])}</span></b><div class="sws">{sw}</div></div>') if cols else ''
    sz = ''.join(f'<button type="button" class="sz{" on" if i == (len(sizes) // 2 if len(sizes) > 2 else 0) else ""}">{esc(s)}</button>' for i, s in enumerate(sizes))
    guide = '<a class="guide" href="web-ayuda.html#talles">Guía de talles</a>' if sl.startswith('Talle') else ''
    acc = ''.join(f'<details{" open" if i == 0 else ""}><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for i, (q, r) in enumerate(facts + COMMON))
    rel = [x for x in CATALOG if x[0] != slug and (set(x[6]) & set(cats))][:2] + [x for x in CATALOG if x[0] != slug and not (set(x[6]) & set(cats))][:2]
    revs = ''.join(f'<article><div class="stars">★★★★★</div><p>{esc(t)}</p><small>{esc(w)} · {esc(dd)}</small></article>' for t, w, dd in REVIEWS)
    cat = next(t for k, t, _ in CATS if k == cats[0])
    body = (f'<section class="pp" data-slug="{slug}" data-name="{esc(n)}" data-price="{pr}" data-img="{ph[0]}">'
            f'<div class="gal"><div class="main"><img src="{ph[0]}" alt="{esc(n)}">' + (f'<span class="tag">{esc(tag)}</span>' if tag else '') + f'</div><div class="th">{thumbs}</div></div>'
            f'<div class="info"><p class="crumb"><a data-home href="web-animada-v016.html">Inicio</a> / <a href="web-tienda.html#{cats[0]}">{esc(cat)}</a></p>'
            f'<h1 class="anton">{esc(n)}</h1><div class="stars">★★★★★<small>reseñas de ejemplo</small></div>'
            f'<div class="price">{money(pr)}<small>6 cuotas sin interés de {money(round(pr / 6))}</small></div><p class="txt">{esc(txt)}</p>'
            f'{colrow}<div class="opt"><b>{esc(sl)}</b>{guide}<div class="szs">{sz}</div></div>'
            f'<div class="buyrow"><div class="qty"><button type="button" data-q="-1" aria-label="Menos">−</button><span>1</span><button type="button" data-q="1" aria-label="Más">+</button></div>'
            f'<button type="button" class="btn add">Agregar al carrito</button></div>'
            f'<ul class="trust"><li>Envío gratis desde $60.000</li><li>Cambio de talle y color en 30 días</li><li>Soga de escalada de verdad</li></ul>'
            f'<div class="acc">{acc}</div></div></section>'
            f'<section class="rel shop"><div class="hdr"><h2 class="anton">Combina con</h2><p><a href="web-tienda.html">Ver toda la tienda →</a></p></div><div class="grid">{"".join(card(x) for x in rel)}</div></section>'
            f'<section class="prevs"><h2 class="bagel">la #INUfam</h2><div class="g">{revs}</div><small>Reseñas de ejemplo para el diseño · todavía no hay ventas</small></section>')
    write(f'web-producto-{slug}.html', page(n, body))


def cart_page():
    best = ''.join(card(BY_SLUG[s]) for s in ('correa-soga', 'collar-trenzado', 'correa-manos-libres', 'kit-correa-collar'))
    body = ('<section class="cartp"><p class="crumb"><a data-home href="web-animada-v016.html">Inicio</a> / Carrito</p><h1 class="anton">Tu próximo paseo</h1>'
            '<div class="cols"><div class="items" data-items></div><aside class="sum" data-sum hidden>'
            '<div class="bar"><p data-free></p><i><b data-freebar></b></i></div>'
            '<div class="ln"><span>Subtotal</span><span data-sub></span></div><div class="ln"><span>Envío</span><span data-ship></span></div>'
            '<div class="ln tot"><span>Total</span><span data-tot></span></div><p class="cuotas" data-cuotas></p>'
            '<button type="button" class="btn go" data-go>Finalizar compra</button>'
            '<p class="done" data-done hidden>Esto es un borrador: acá seguiría el pago con Mercado Pago o tarjeta. No se cobró nada.</p>'
            '<a class="more" href="web-tienda.html">Seguir comprando</a></aside></div>'
            '<div class="empty" data-empty hidden><p>Todavía no hay nada para salir. Elegí una soga y arrancamos.</p><a class="btn" href="web-tienda.html">Ir a la tienda</a></div></section>'
            f'<section class="rel shop"><div class="hdr"><h2 class="anton">Los más elegidos</h2><p><a href="web-tienda.html">Ver toda la tienda →</a></p></div><div class="grid">{best}</div></section>')
    write('web-carrito.html', page('Carrito', body))


def help_page():
    from build_web import FAQ
    rows = [('XS', '20 a 26 cm', '30 a 38 cm', 'Chihuahua, yorkie'), ('S', '26 a 32 cm', '38 a 48 cm', 'Pug, frenchie, salchicha'), ('M', '32 a 40 cm', '48 a 60 cm', 'Beagle, border collie, shiba'),
            ('L', '40 a 50 cm', '60 a 76 cm', 'Labrador, golden, dálmata'), ('XL', '50 a 62 cm', '76 a 92 cm', 'Ovejero, gran danés, terranova')]
    tab = ''.join(f'<tr><td><b>{a}</b></td><td>{b}</td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in rows)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for q, r in FAQ)
    body = ('<section class="help"><p class="crumb"><a data-home href="web-animada-v016.html">Inicio</a> / Ayuda</p><h1 class="anton">Ayuda</h1>'
            '<nav class="chips"><a href="#talles">Guía de talles</a><a href="#envios">Envíos</a><a href="#cambios">Cambios</a><a href="#preguntas">Preguntas</a><a href="#historia">La historia</a><a href="#contacto">Contacto</a></nav>'
            f'<article id="talles"><h2 class="anton">Guía de talles</h2><p>Medí el cuello y el pecho con un centímetro, sin apretar. Si queda entre dos talles, elegí el más grande.</p>'
            f'<div class="tw"><table><thead><tr><th>Talle</th><th>Cuello</th><th>Pecho (arnés)</th><th>Por ejemplo</th></tr></thead><tbody>{tab}</tbody></table></div></article>'
            '<article id="envios"><h2 class="anton">Envíos</h2><p>En CABA y GBA llega en 24 a 48 horas hábiles. Al resto del país, por correo, en 3 a 6 días. El envío es gratis desde $60.000.</p></article>'
            '<article id="cambios"><h2 class="anton">Cambios</h2><p>Tenés 30 días para cambiar talle o color. Escribinos por WhatsApp y coordinamos el retiro: el envío del cambio va por nuestra cuenta.</p></article>'
            f'<article id="preguntas"><h2 class="anton">Preguntas</h2><div class="acc">{faq}</div></article>'
            '<article id="historia"><h2 class="anton">La historia</h2><p>INU es la marca de sogas para perros de ikon, el estudio de diseño de Buenos Aires. Usamos soga de escalada porque es liviana, no se corta y no lastima la mano, y la hacemos en diez colores para que combine con todo.</p></article>'
            '<article id="contacto"><h2 class="anton">Contacto</h2><p>WhatsApp e Instagram de ejemplo: todavía no están abiertos. Cuando estén, van acá con su link.</p></article></section>')
    write('web-ayuda.html', page('Ayuda', body))


def build_shop():
    shop_page()
    for c in CATALOG:
        product_page(c)
    cart_page()
    help_page()


if __name__ == '__main__':
    build_shop()
