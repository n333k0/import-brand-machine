"""INU by ikon · web animada v22 "Tienda editorial · Manos libres" (2026-12-02).
The owner liked the split hero of store/campania.html (announcement bar, classic menu, a colour panel with the big title next to
the photo, both in rounded blocks) and asked for a complete e-commerce web in that format, with the best of the full versions
and the campaign's content, on cream (anything white becomes a lighter cream).
Shared: web/card.css + web/shop.js (cart, home memory). Run through build_web.py, or alone."""
import os
from PIL import Image
from build_web import BRAND, LK, COLORS, BEHIND, FAQ, esc, no_white, TINT_L, subl, sentences
from build_web_shop import CATALOG, BY_SLUG, money, vers, CART_ICON, WA, FOOT

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Poppins:wght@400;500;600;700;800&display=swap" rel="stylesheet">')
T = 'images/_thumbs/'


def pbg(name):
    """the flat studio colour of a photo, sampled from its top corners"""
    im = Image.open(os.path.join(BRAND, T + name + '.jpg')).convert('RGB').resize((60, 75))
    px = sorted([im.getpixel((x, y)) for y in range(0, 8) for x in list(range(0, 6)) + list(range(54, 60))], key=sum)
    r, g, b = px[len(px) // 2]
    return f'#{r:02X}{g:02X}{b:02X}'


def ink(hexc):
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return '#2A1A22' if (r * .299 + g * .587 + b * .114) > 150 else '#FBEAD0'


POSTERS = [('74-dachshund-speed-sky', 'Salí con correa, volvé con piropos.'), ('75-labrador-spiral-tangerine', 'Tu perro ya tiene barrio.')]
FRASES = [('72-boxer-closeup-plum', 'Soga de escalada para veredas porteñas.'), ('38-rescue-shake-butter', 'El mate en la mano, el perro a la cintura.'),
          ('37-wolfhound-yorkie-emerald', 'Una correa que se cruza como una bandolera.'), ('76-chihuahua-throne-pink', 'Diez barrios. Elegile uno.')]
BARRIOS = [('14-frenchie-red', 'Lunes', 'San Telmo'), ('17-poodle-sky', 'Martes', 'Belgrano'), ('33-pug-pink', 'Miércoles', 'Chacarita'),
           ('06-afghan-emerald', 'Jueves', 'Saavedra'), ('36-shiba-highfive-plum', 'Viernes', 'Almagro'), ('15-greyhound-lilac', 'Sábado', 'Retiro')]
REVS = [('Lo paseo dos veces por día y la soga está igual que el primer día. Y me la elogian en la plaza.', 'Caro', 'con Milo, galgo'),
        ('Pedí el kit de regalo y llegó en una caja hermosa. El color es igual al de la foto.', 'Fede', 'con Tita, frenchie'),
        ('La cruzada me cambió el mate de las seis: camino con las dos manos libres.', 'Juli', 'con Rocco, golden'),
        ('Tira como un tractor y la correa ni se enteró. Encima se lava.', 'Nico', 'con Bruno, dálmata')]


def build():
    nav = ''.join(f'<a href="{h}">{t}</a>' for t, h in [('Correas', 'web-tienda.html#sogas'), ('Collares', 'web-tienda.html#collares'),
                  ('Arneses', 'web-producto-arnes-soga.html'), ('Kits', 'web-tienda.html#kits'), ('Manos libres', 'web-producto-correa-manos-libres.html')])
    best = ''
    for c in CATALOG[:4]:
        slug, n, d, pr, ph, tag = c[:6]
        best += (f'<a class="pc" href="web-producto-{slug}.html"><div class="im"><img src="{ph[0]}" alt="{esc(n)}" loading="lazy">'
                 + (f'<span class="tag">{esc(tag)}</span>' if tag else '') + f'</div><div class="nm"><b>{esc(n)}</b><span>{money(pr)}</span></div>'
                 f'<div class="st">★★★★★ <small>reseñas de ejemplo</small></div><span class="add">Agregar al carrito</span></a>')
    posters = ''.join(f'<figure class="poster" style="--pb:{pbg(k)};--pi:{ink(pbg(k))}"><img src="{T}{k}.jpg" alt="" loading="lazy"><figcaption>{esc(t)}</figcaption><span class="plk">{LK}</span></figure>'
                      for k, t in POSTERS)
    frases = ''.join(f'<figure class="frase" style="--pb:{pbg(k)};--pi:{ink(pbg(k))}"><img src="{T}{k}.jpg" alt="" loading="lazy"><figcaption>{esc(t)}</figcaption></figure>'
                     for k, t in FRASES)
    behind = ''.join(f'<div><i>{n}</i><b>{esc(t)}</b><p>{esc(d)}</p></div>' for n, t, d in BEHIND)
    cols = ''.join(f'<a href="web-producto-correa-soga.html?c={esc(n)}" style="--c:{h}"><i></i><span>{esc(n)}</span>'
                   f'<img class="lp" src="cutouts/products/42-product-coil-butter.webp" alt="Correa {esc(n.lower())}" loading="lazy" style="filter:{TINT_L[n]}">'
                   f'<em>Correa {esc(n.lower())} · Ver →</em></a>' for n, h, _ in COLORS)
    barrios = ''.join(f'<figure><img src="{T}{k}.jpg" alt="" loading="lazy"><figcaption><small>{d}</small><b>{b}</b></figcaption></figure>' for k, d, b in BARRIOS)
    revs = ''.join(f'<article><div class="st">★★★★★</div><p>{esc(t)}</p><b>{esc(w)}</b><small>{esc(dd)}</small></article>' for t, w, dd in REVS)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for q, r in FAQ)
    red, cobalt = '#C00615', '#07399C'
    doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Web animada v22 · Tienda editorial · Manos libres</title><meta name="robots" content="noindex">{FONTS}
<link rel="stylesheet" href="store/lockup.css"><link rel="stylesheet" href="web/card.css?v=14"></head>
<body class="card">
<div class="ann" aria-label="Avisos"><div><span>Envío gratis en CABA desde $60.000</span><span>6 cuotas sin interés</span><span>Cambios gratis por 30 días</span><span>10% en tu primera compra</span><span>Envío gratis en CABA desde $60.000</span><span>6 cuotas sin interés</span><span>Cambios gratis por 30 días</span><span>10% en tu primera compra</span></div></div>
<header class="top"><a class="logo" href="#top" aria-label="INU by ikon">{LK}</a><nav>{nav}</nav>{CART_ICON}</header>
<main id="top">
<section class="hero"><div class="panel" style="--bg:{red}"><h1>Manos<br>libres</h1><div class="pf"><p>Cruzate la correa<br class="mbr"> y dejá las manos libres:<br class="mbr"> para el mate, el café,<br class="mbr"> el celular y la medialuna.</p>
<div class="btns"><a class="btn" href="web-tienda.html#kits">Armá tu kit</a><a class="btn ghost" href="web-producto-correa-manos-libres.html">Ver la correa</a></div></div></div>
<div class="ph" style="--bg:{cobalt}"><img src="{T}57-manos-ocupadas-cafe-cobalt.jpg" alt="Correa cruzada al cuerpo con las manos ocupadas y el perro al lado"></div></section>
<section class="intro"><div class="tx"><h2>En esta ciudad siempre falta una mano.</h2><p>Hay mate, termo, medialunas, la SUBE y un perro que vio una paloma. La correa de INU se cruza al cuerpo y te devuelve las dos.</p>
<p>Soga de escalada de 10 mm, mosquetones de metal y diez colores con nombre de barrio, para que el paseo de las ocho deje de ser un malabar.</p>
<a class="btn dark" href="web-producto-correa-manos-libres.html">Ver la correa manos libres</a></div><div class="ph"><img src="{T}58-manos-ocupadas-mate-sage.jpg" alt="Mate en una mano, la correa cruzada y el perro saltando" loading="lazy"></div></section>
<section class="best"><h2>Los más elegidos</h2><div class="g">{best}</div><a class="btn dark" href="web-tienda.html">Ver toda la tienda</a></section>
<section class="posters"><div class="hd"><h2>Los afiches</h2><p>El texto va directo sobre el color de la foto. A la calle, a las historias y a la puerta de la veterinaria.</p></div><div class="g">{posters}</div></section>
<section class="behind"><h2>Lo que hay detrás de cada soga</h2><div class="g">{behind}</div></section>
<section class="frases"><div class="hd"><h2>Cuatro frases</h2><p>Cuando el perro ocupa toda la foto, la frase baja a una franja del mismo color.</p></div><div class="g">{frases}</div></section>
<section class="cols" id="colores"><h2>Diez colores, diez barrios</h2><p>Tocá uno para ver la correa en ese color.</p><div class="g">{cols}</div></section>
<section class="barrios"><div class="hd"><h2>Un barrio por día</h2><p>La semana previa sale un retrato por día, sin nombre de producto. El que adivina el barrio se lleva el primer aviso.</p></div><div class="g">{barrios}</div></section>
<section class="pase"><div class="ph"><img src="{T}68-six-dogs-behind-red.jpg" alt="Seis perros con las correas de colores" loading="lazy"></div><div class="tx"><small>En la calle</small><h2>Los paseadores estrenan primero</h2>
<p>Cinco paseadores de Palermo, Villa Crespo y Colegiales salen cada mañana con el set completo. Si ves ocho perros combinados en una sola mano, ya sabés de dónde vienen las correas.</p>
<p>También van treinta kits de regalo a perros del barrio, cada uno en el color de su cuadra, con un solo pedido: filmar el primer paseo.</p><a class="btn dark" href="web-tienda.html#kits">Ver los kits</a></div></section>
<section class="revs"><h2>Lo que dicen</h2><div class="g">{revs}</div><small class="ex">Reseñas de ejemplo para el diseño · todavía no hay ventas</small></section>
<section class="steps"><h2>Así llega</h2><div class="g"><div><i>1</i><b>Elegís color y largo</b><p>Del XS al XL, en diez colores. Te ayudamos con el talle por WhatsApp.</p></div>
<div><i>2</i><b>Lo armamos en caja</b><p>Correa, collar y bolsita, con moño y tarjeta si es regalo.</p></div><div><i>3</i><b>Sale a pasear</b><p>Envío a todo el país en 24 a 72 horas. Si no le queda, lo cambiamos.</p></div></div></section>
<section class="faq"><h2>Preguntas frecuentes</h2><div class="l">{faq}</div></section>
<section class="wait" style="--bg:{cobalt}"><h2>Anotate y comprá 48 horas antes</h2><p>{sentences('La lista de espera entra primero. Elige barrio con stock completo y se entera del precio final antes que nadie.')}</p>
<form onsubmit="this.querySelector('button').textContent='¡Listo! (de ejemplo)';return false"><input type="email" placeholder="tu@email.com" aria-label="Tu email"><button type="submit">Avisame</button></form></section>
<section class="end" style="--bg:#C3A6E6"><div class="tx"><h2>Reunión de consorcio.<br>Orden del día: salir.</h2><p>{sentences('Correas de soga de escalada en colores de barrio. Para pasear por Buenos Aires con las manos libres.')}</p>
<a class="btn dark" href="web-tienda.html#kits">Armá tu kit</a></div><div class="ph"><img src="{T}64-dog-circle-butter.jpg" alt="Perros en ronda con correas de colores" loading="lazy"></div></section>
</main>
{FOOT}
{vers(22)}
{WA}
<script>
(function(){{var tp=document.querySelector('.top');function pl(){{tp.classList.toggle('pill',scrollY>60);}}pl();addEventListener('scroll',pl,{{passive:true}});}})();
(function(){{var cs=[].slice.call(document.querySelectorAll('.cols .g a'));
cs.forEach(function(a){{a.addEventListener('click',function(e){{if(a.classList.contains('on'))return;e.preventDefault();cs.forEach(function(x){{x.classList.remove('on');}});a.classList.add('on');}});}});
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
document.querySelectorAll('main > section:not(.hero)').forEach(function(el){{el.classList.add('rise');io.observe(el);}});}})();
</script>
<script src="store/lockup.js" defer></script><script src="web/shop.js?v=2"></script>
<script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    f = 'web-animada-v022.html'
    no_white(doc, f)
    open(os.path.join(BRAND, f), 'w').write(doc)
    print('wrote', f)


if __name__ == '__main__':
    build()
