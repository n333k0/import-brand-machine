"""INU by ikon · web animada v23 and v24 (2026-12-02): the line of heroes-v002 that the owner liked ("perro boca abajo",
"ellas pasean, ellos posan"): a classic shop header over the hero (logo, links, a "Carrito (0)" pill), League Spartan
condensed capitals or lowercase with Instrument Serif italics, flat colour panels next to studio photos. Two complete shops
in that line, on cream, with new motion (words rising, slow push-in on photos, a running band, cards that swap photo on
hover, a lookbook you can drag). Shared: web/line.css + web/shop.js. Run through build_web.py, or alone."""
import os
from build_web import BRAND, LK, COLORS, BEHIND, FAQ, esc, no_white, TINT_L, subl, sentences
from build_web_shop import CATALOG, BY_SLUG, money, vers, CART_ICON, WA, FOOT

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Instrument+Serif:ital@0;1&family=League+Spartan:wght@600;700;800;900&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">')
T, P = 'images/_thumbs/', 'pinterest/_thumbs/'
REVS = [('Lo paseo dos veces por día y la soga está igual que el primer día. Y me la elogian en la plaza.', 'Caro', 'con Milo, galgo'),
        ('Pedí el kit de regalo y llegó en una caja hermosa. El color es igual al de la foto.', 'Fede', 'con Tita, frenchie'),
        ('La cruzada me cambió el mate de las seis: camino con las dos manos libres.', 'Juli', 'con Rocco, golden'),
        ('Tira como un tractor y la correa ni se enteró. Encima se lava.', 'Nico', 'con Bruno, dálmata')]


def words(text):
    """split a title into words that rise one after another (line breaks with |)"""
    out, k = [], 0
    for li, line in enumerate(text.split('|')):
        ws = []
        for w in line.split(' '):
            ws.append(f'<span class="w"><span style="--d:{k * 70}ms">{esc(w)}</span></span>')
            k += 1
        out.append(' '.join(ws))
    return '<br>'.join(out)


def header(dark=False):
    nav = ''.join(f'<a href="{h}">{t}</a>' for t, h in [('Correas', 'web-tienda.html#sogas'), ('Collares', 'web-tienda.html#collares'),
                  ('Arneses', 'web-producto-arnes-soga.html'), ('Kits', 'web-tienda.html#kits'), ('Colores', '#colores')])
    return (f'<header class="hn{" dk" if dark else ""}"><a class="logo" href="#top" aria-label="INU by ikon">{LK}</a><nav>{nav}</nav>'
            f'<a class="cartp" href="web-carrito.html">Carrito (<span data-cart-n>0</span>)</a>'
            f'<button class="burger" type="button" aria-label="Menú" aria-expanded="false"><i></i><i></i></button></header>'
            f'<div class="mmenu" hidden>{nav}<a href="web-carrito.html">Carrito</a><a href="web-ayuda.html">Ayuda</a></div>')


def best(title, bg, fg, btn):
    cards = ''
    for c in CATALOG[:4]:
        slug, n, d, pr, ph, tag = c[:6]
        alt = ph[1] if len(ph) > 1 else ph[0]
        cards += (f'<a class="pc" href="web-producto-{slug}.html"><div class="im"><img src="{ph[0]}" alt="{esc(n)}" loading="lazy"><img class="b" src="{alt}" alt="" loading="lazy">'
                  + (f'<span class="tag">{esc(tag)}</span>' if tag else '') + f'</div><div class="nm"><b>{esc(n)}</b><span>{money(pr)}</span></div>'
                  f'<small>{esc(d)}</small><span class="add" style="background:{btn};color:{bg}">Agregar al carrito</span></a>')
    return (f'<section class="best" style="--bg:{bg};--fg:{fg}"><h2 class="fx">{esc(title)}</h2><div class="g">{cards}</div>'
            f'<a class="btn" style="background:{fg};color:{bg}" href="web-tienda.html">Ver toda la tienda</a></section>')


def colours():
    cols = ''.join(f'<a href="web-producto-correa-soga.html?c={esc(n)}" style="--c:{h}"><i></i><span>{esc(n)}</span>'
                   f'<img class="lp" src="cutouts/products/42-product-coil-butter.webp" alt="Correa {esc(n.lower())}" loading="lazy" style="filter:{TINT_L[n]}">'
                   f'<em>Correa {esc(n.lower())} · Ver →</em></a>' for n, h, _ in COLORS)
    return f'<section class="cols" id="colores"><h2 class="fx">Diez colores</h2><p><span class="se">con nombre de barrio.</span> Tocá uno para ver la correa.</p><div class="g">{cols}</div></section>'


def split(img, pos, bg, fg, kick, title, cls, sub, cta, href, rev=False, vid=None):
    m = (f'<video src="{vid}" poster="{img}" autoplay muted loop playsinline preload="metadata" style="object-position:{pos}"></video>' if vid
         else f'<img src="{img}" alt="" loading="lazy" style="object-position:{pos}">')
    return (f'<section class="split{" rv" if rev else ""}"><div class="ph kb">{m}</div><div class="pl" style="--bg:{bg};--fg:{fg}">'
            f'<p class="kk">{esc(kick)}</p><h2 class="{cls}">{title}</h2><p class="sb">{subl(sub)}</p><a class="btn" style="background:{fg};color:{bg}" href="{href}">{esc(cta)}</a></div></section>')


def common_tail(news_bg, news_fg):
    behind = ''.join(f'<div><i>{n}</i><b>{esc(t)}</b><p>{esc(d)}</p></div>' for n, t, d in BEHIND[:6])
    revs = ''.join(f'<article><div class="st">★★★★★</div><p>{esc(t)}</p><b>{esc(w)}</b><small>{esc(dd)}</small></article>' for t, w, dd in REVS)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for q, r in FAQ)
    return (f'<section class="behind"><h2 class="fx">Lo que hay detrás <span class="se">de cada soga</span></h2><div class="g">{behind}</div></section>'
            f'<section class="revs"><h2 class="fx">Lo que dicen</h2><div class="g drag">{revs}</div><small class="ex">Reseñas de ejemplo para el diseño · todavía no hay ventas</small></section>'
            f'<section class="faq"><h2 class="fx">Preguntas</h2><div class="l">{faq}</div></section>'
            f'<section class="news" style="--bg:{news_bg};--fg:{news_fg}"><h2 class="fx">10% en tu <span class="se">primera</span> compra</h2><p>Novedades, colores nuevos y salidas de la semana.</p>'
            f'<form onsubmit="this.querySelector(\'button\').textContent=\'¡Listo! (de ejemplo)\';return false"><input type="email" placeholder="tu@email.com" aria-label="Tu email"><button type="submit">Quiero mi 10%</button></form></section>')


def page(n, name, body, dark_header):
    doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Web animada v{n} · {esc(name)}</title><meta name="robots" content="noindex">{FONTS}
<link rel="stylesheet" href="store/lockup.css"><link rel="stylesheet" href="web/line.css?v=12"></head>
<body class="line">
<div class="ann" aria-label="Avisos"><div>{'<span>Envío gratis desde $60.000</span><span>6 cuotas sin interés</span><span>Cambios gratis por 30 días</span><span>10% en tu primera compra</span>' * 2}</div></div>
{header(dark_header)}
<main id="top">{body}</main>
{FOOT}
{vers(n)}
{WA}
<script>
(function(){{
var hn=document.querySelector('.hn'),b=document.querySelector('.burger'),m=document.querySelector('.mmenu');
function sc(){{hn.classList.toggle('solid',scrollY>40);}}sc();addEventListener('scroll',sc,{{passive:true}});
b.addEventListener('click',function(){{var o=m.hidden;m.hidden=!o;b.setAttribute('aria-expanded',o);document.body.classList.toggle('mopen',o);}});
m.addEventListener('click',function(e){{if(e.target.tagName==='A'){{m.hidden=true;document.body.classList.remove('mopen');}}}});
var cs=[].slice.call(document.querySelectorAll('.cols .g a'));
cs.forEach(function(a){{a.addEventListener('click',function(e){{if(a.classList.contains('on'))return;e.preventDefault();cs.forEach(function(x){{x.classList.remove('on');}});a.classList.add('on');}});}});
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -10% 0px'}});
document.querySelectorAll('main > section:not(.top1)').forEach(function(el){{el.classList.add('rise');io.observe(el);}});
document.querySelectorAll('.drag').forEach(function(t){{var d=false,x0=0,s0=0,mv=false;
t.addEventListener('pointerdown',function(e){{if(e.pointerType!=='mouse')return;d=true;mv=false;x0=e.clientX;s0=t.scrollLeft;t.classList.add('grab');e.preventDefault();}});
addEventListener('pointermove',function(e){{if(!d)return;var dx=e.clientX-x0;if(Math.abs(dx)>4)mv=true;t.scrollLeft=s0-dx;}});
addEventListener('pointerup',function(){{d=false;t.classList.remove('grab');}});
t.addEventListener('click',function(e){{if(mv){{e.preventDefault();e.stopPropagation();}}}},true);}});
requestAnimationFrame(function(){{document.body.classList.add('ready');}});
}})();
</script>
<script src="store/lockup.js" defer></script><script src="web/shop.js?v=2"></script>
<script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
    f = f'web-animada-v{n:03d}.html'
    no_white(doc, f)
    open(os.path.join(BRAND, f), 'w').write(doc)
    print('wrote', f)


def v23():
    plum, orange, sky, yellow, red, cobalt = '#4A1332', '#FC6A21', '#5CB9E5', '#FED869', '#C00615', '#07399C'
    hero = (f'<section class="top1 split hero"><div class="ph kb"><img src="{P}77-yoga-beagle.jpg" alt="Hombre y beagle haciendo perro boca abajo" style="object-position:50% 55%"></div>'
            f'<div class="pl" style="--bg:{orange};--fg:#111"><p class="kk">Arnés de soga</p><h1 class="fx">{words("Perro|boca|abajo.")}</h1>'
            f'<p class="sb">{subl("Arnés que reparte el tirón. $42.000 o 6 × $7.000.")}</p><a class="btn" style="background:#111;color:{yellow}" href="web-producto-arnes-soga.html">Ver el arnés</a></div></section>')
    band = (f'<div class="band" style="--bg:{plum};--fg:{yellow}"><div>' + '<span>Soga de escalada</span><i>✺</i><span class="se">diez colores</span><i>✺</i><span>Hecho en Buenos Aires</span><i>✺</i><span class="se">cambios gratis</span><i>✺</i>' * 3 + '</div></div>')
    tiles = ''.join(f'<a class="tile" href="{h}" style="--bg:{bg};--fg:{fg}"><div class="ph kb"><img src="{img}" alt="" loading="lazy"></div><b class="fx">{t}</b><span>{esc(s)} →</span></a>'
                    for t, s, img, bg, fg, h in [('Correas', 'Desde $42.000', T + '42-product-coil-butter.jpg', yellow, '#111', 'web-tienda.html#sogas'),
                                                  ('Collares', 'Desde $24.000', T + '45-product-collar-tower.jpg', sky, '#111', 'web-tienda.html#collares'),
                                                  ('Arneses', 'Desde $48.000', T + '48-product-harness-basenji.jpg', red, '#FBEAD0', 'web-producto-arnes-soga.html'),
                                                  ('Kits', 'Desde $74.900', T + '50-product-gift-box.jpg', plum, '#FBEAD0', 'web-tienda.html#kits')])
    body = (hero + band + best('Los más elegidos', '#FBEAD0', '#111', orange)
            + f'<section class="cats"><h2 class="fx">Para cada <span class="se">paseo</span></h2><div class="g">{tiles}</div></section>'
            + split(P + '75-golden-nariz.jpg', '50% 45%', cobalt, '#FBEAD0', 'Collar trenzado · 10 barrios', 'olfato<br><span class="se">de barrio.</span>', 'fu lo', 'Collar de soga de escalada con chapita. Desde $24.000 o 6 × $4.000.', 'Comprar collar', 'web-producto-collar-trenzado.html', rev=True)
            + colours()
            + split(P + '79-chihuahua-cartera.jpg', '50% 45%', '#FF3EA5', '#FBEAD0', 'Collares y chapitas', 'TODO LO<br>QUE CUELGA.', 'fx', 'Collares, correas, chapitas y alguna cosa que no cuelga.', 'Ver la línea', 'web-tienda.html')
            + common_tail(plum, yellow)
            + split(P + '80-collie-medialuna.jpg', '50% 100%', yellow, red, 'Desayuno con correa', 'LA MEDIALUNA<br>ESPERA.<br><span class="se">Vos también.</span>', 'fx', 'El collar se queda puesto. La medialuna, no se sabe.', 'Ver collares', 'web-tienda.html#collares', rev=True))
    page(23, 'Perro boca abajo · Tienda de colores', body, dark_header=True)


def v24():
    plum, sky, butter, emerald, lilac = '#4A1332', '#7BB5DA', '#FED869', '#015F3D', '#C3A6E6'
    hero = (f'<section class="top1 full"><video class="kb" src="videos/reel-02-mujeres-y-perros.mp4" poster="{T}79-mujer-pomerania-butter.jpg" autoplay muted loop playsinline preload="metadata"></video>'
            f'<div class="ht"><p class="kk">Gente con perro</p><h1 class="fu lo">{words("ellas pasean.")}<br><span class="se">{words("ellos posan.")}</span></h1>'
            f'<p class="sb">{subl("Correas de soga de escalada, en diez colores. Para salir con estilo.")}</p><a class="btn" style="background:#FBEAD0;color:#111" href="web-tienda.html">Ver la colección</a></div></section>')
    looks = [('78-mujer-weimaraner-sky', 'Sol y Lupo', 'Correa de soga · cielo', 'correa-soga', 'Cielo'),
             ('79-mujer-pomerania-butter', 'Marta y Coco', 'Correa manos libres · cobalto', 'correa-manos-libres', 'Cobalto'),
             ('80-mujer-bernes-emerald', 'Juli y Oso', 'Arnés de soga · lila', 'arnes-soga', 'Lila'),
             ('81-embarazada-galgo-lilac', 'Ana y Viento', 'Correa corta · mandarina', 'correa-corta', 'Mandarina'),
             ('83-mujer-terranova-plum', 'Lu y Bruma', 'Collar trenzado · cielo', 'collar-trenzado', 'Cielo')]
    look = ''.join(f'<a class="lk2" href="web-producto-{s}.html?c={c}"><div class="ph"><img src="{T}{k}.jpg" alt="" loading="lazy"></div><b class="se">{esc(n)}</b><span>{esc(p)} →</span></a>'
                   for k, n, p, s, c in looks)
    shop = ''.join(f'<a class="sl" href="web-producto-{s}.html"><img src="{BY_SLUG[s][4][0]}" alt="" loading="lazy"><div><b>{esc(BY_SLUG[s][1])}</b><small>{money(BY_SLUG[s][3])}</small></div><span>Ver</span></a>'
                   for s in ('correa-manos-libres', 'collar-trenzado', 'chapita-grabada'))
    body = (hero
            + f'<section class="state"><p class="fu lo">un paseo es lo más lindo del día.<br class="mbr"> <span class="se">que se note en la mano.</span></p></section>'
            + f'<section class="look"><div class="hd"><h2 class="fx">El lookbook</h2><p><span class="se">Arrastrá</span> para ver cada paseo. Tocá uno para ver su correa.</p></div><div class="g drag">{look}</div></section>'
            + best('Los más elegidos', '#FBEAD0', '#111', plum)
            + f'<section class="stl split rv"><div class="ph kb"><img src="{T}83-mujer-terranova-plum.jpg" alt="" loading="lazy" style="object-position:40% 35%"></div>'
              f'<div class="pl" style="--bg:{plum};--fg:#FBEAD0"><p class="kk">Comprá el look</p><h2 class="fu lo">el look <span class="se">de Lu y Bruma.</span></h2><div class="list">{shop}</div></div></section>'
            + colours()
            + split(T + '80-mujer-bernes-emerald.jpg', '50% 40%', emerald, butter, 'Para los grandes', 'PERROS GRANDES,<br><span class="se">sogas firmes.</span>', 'fx', 'Soga de escalada de 10 mm y mosquetón de metal macizo. Hasta 60 kg.', 'Ver correas', 'web-tienda.html#sogas')
            + common_tail(lilac, plum)
            + split(T + '88-nena-gran-danes-lilac.jpg', '50% 40%', lilac, plum, 'Para toda la familia', 'salen juntos.<br><span class="se">vuelven juntos.</span>', 'fu lo', 'Correas, collares y arneses en diez colores. Armá el kit de la casa.', 'Armá tu kit', 'web-tienda.html#kits', rev=True))
    page(24, 'Ellas pasean · Tienda editorial', body, dark_header=False)


def build():
    v23()
    v24()


if __name__ == '__main__':
    build()
