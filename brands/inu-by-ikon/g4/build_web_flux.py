"""INU by ikon · web animada v20 "Tienda calma" (2026-12-01).
The owner's reference: a calm, editorial shop home (fluxwoodlighting.com): full-bleed photo with a thin centred title, a slim rail on the
left with the menu button and the vertical logo, round icons top right, intro text, product grid, split feature blocks on a pale tint,
Instagram grid, reviews with a rating card, and a pale footer with a giant wordmark. Same content as v19 (leash first) and more,
plus a floating WhatsApp button bottom right.
Shared: web/flux.css + web/shop.js (cart count, home memory). Run through build_web.py, or alone."""
import os
from build_web import BRAND, LK, COLORS, BEHIND, FAQ, esc, no_white, TINT_L
from build_web_shop import CATALOG, BY_SLUG, money, vers, CART_ICON, WA

FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Bagel+Fat+One&family=Jost:wght@300;400;500&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">')

WA_ICON = WA[WA.index('<svg'):WA.index('</svg>') + 6].replace('width="30" height="30"', 'width="20" height="20"')
IG_ICON = ('<svg viewBox="0 0 24 24" width="19" height="19" fill="none" stroke="currentColor" stroke-width="1.8" aria-hidden="true">'
           '<rect x="3" y="3" width="18" height="18" rx="5"/><circle cx="12" cy="12" r="4.2"/><circle cx="17.4" cy="6.6" r="1.1" fill="currentColor" stroke="none"/></svg>')
FEATURES = [  # split blocks, one per leash (v19's landings, calmer)
    ('correa-soga', 'Pensada para el paseo de todos los días', 'images/_thumbs/42-product-coil-butter.jpg',
     'Soga de escalada trenzada de 10 mm, mosquetón de metal macizo y una manija que no lastima la mano aunque tire. Liviana, firme y se lava en el lavarropas.',
     ['1,2 m, 1,8 m o 2,5 m de largo', 'Para perros de hasta 60 kg', 'En diez colores']),
    ('correa-manos-libres', 'Las dos manos libres', 'images/_thumbs/57-manos-ocupadas-cafe-cobalt.jpg',
     'Se lleva cruzada al pecho o a la cintura: el mate, el café, la bolsita. Se regula en un segundo y se convierte en correa común cuando hace falta.',
     ['Regulable de 1,2 a 2 m', 'Dos mosquetones de metal', 'Para correr, caminar o tomar algo']),
    ('correa-corta', 'Corta, para la ciudad', 'images/_thumbs/47-product-hand-knot.jpg',
     'Ochenta centímetros con un nudo de agarre firme: para cruzar la calle, el ascensor y el subte. Entra en un bolsillo.',
     ['80 cm de largo', 'Nudo de agarre', 'Combina con todos los collares'])]
REVS = [('Lo paseo dos veces por día y la soga está igual que el primer día. Y me la elogian en la plaza.', 'Caro', 'con Milo, galgo', 'hace 2 semanas'),
        ('Pedí el kit de regalo y llegó en una caja hermosa. El color es igual al de la foto.', 'Fede', 'con Tita, frenchie', 'hace 1 mes'),
        ('La cruzada me cambió el mate de las seis: camino con las dos manos libres.', 'Juli', 'con Rocco, golden', 'hace 1 mes'),
        ('Tira como un tractor y la correa ni se enteró. Encima se lava.', 'Nico', 'con Bruno, dálmata', 'hace 2 meses')]
HERO = [  # three columns of studio clips that change one after another (black bars cut off by bg.json)
    ['08-dalmatian-jump', '17-mujer-bernes', '09-shiba-wave'],
    ['10-corgi-wiggle', '18-mujer-terranova'],
    ['23-flash-pasto', '04-three-dachshunds', '02-tug-of-war']]
IG = ['images/_thumbs/17-poodle-sky.jpg', 'images/_thumbs/39-palermo-amigas.jpg', 'images/_thumbs/52-bike-cobalt.jpg', 'images/_thumbs/31-dalmatian-jump-cobalt.jpg',
      'images/_thumbs/53-park-mate-friends.jpg', 'images/_thumbs/65-corgi-behind-pink.jpg', 'images/_thumbs/75-labrador-spiral-tangerine.jpg', 'images/_thumbs/86-golden-bandana-cobalt.jpg']


SLIDES = [
    ['33-pug-pink', '65-corgi-behind-pink', '36-shiba-highfive-plum'],
    ['66-saint-bernard-hat-cobalt', '85-tres-patas-salto-pink', '83-mujer-terranova-plum'],
    ['18-dane-chihuahua-plum', '67-vizsla-catch-lilac', '86-golden-bandana-cobalt']]
IMG = {k: 'images/_thumbs/' + k + '.jpg' for t in SLIDES for k in t}


def build():
    for n in (20, 21):
        build_one(n)


def build_one(n):
    menu = ''.join(f'<a href="{h}">{esc(t)}</a>' for t, h in [('Sogas y correas', 'web-tienda.html#sogas'), ('Collares y arneses', 'web-tienda.html#collares'),
                   ('Kits', 'web-tienda.html#kits'), ('Colores', '#colores'), ('Regalos', 'web-tienda.html#regalos'), ('Ayuda', 'web-ayuda.html'), ('Carrito', 'web-carrito.html')])
    grid = ''.join(f'<a class="pc" href="web-producto-{c[0]}.html"><div class="im"><img src="{c[4][0]}" alt="{esc(c[1])}" loading="lazy">'
                   + (f'<span>{esc(c[5])}</span>' if c[5] else '') + f'</div><b>{esc(c[1])}</b><small>Desde {money(c[3])}</small></a>' for c in CATALOG[:8])
    feats = ''
    for i, (slug, t, im, d, pts) in enumerate(FEATURES):
        c = BY_SLUG[slug]
        feats += (f'<section class="feat{" rv" if i % 2 else ""} rise"><div class="ph"><img src="{im}" alt="{esc(c[1])}" loading="lazy"></div><div class="tx">'
                  f'<small>{esc(c[1])} · {money(c[3])}</small><h2>{esc(t)}</h2><p>{esc(d)}</p><ul>{"".join(f"<li>{esc(x)}</li>" for x in pts)}</ul>'
                  f'<a class="pill dark" href="web-producto-{slug}.html">Ver la correa</a></div></section>')
    behind = ''.join(f'<div class="rise"><i>{n}</i><b>{esc(t)}</b><p>{esc(d)}</p></div>' for n, t, d in BEHIND)
    # each colour: a pill; tapping it opens a panel with the leash in that colour and the link (desktop: hover shows the leash)
    cols = ''.join(f'<a href="web-producto-correa-soga.html?c={esc(n)}" data-c="{esc(n)}"><i style="background:{h}"></i><span>{esc(n)}</span>'
                   f'<img class="lp" src="cutouts/products/42-product-coil-butter.webp" alt="Correa {esc(n.lower())}" loading="lazy" style="filter:{TINT_L[n]}">'
                   f'<em>Correa {esc(n.lower())} · Ver →</em></a>' for n, h, _ in COLORS)
    ig = ''.join(f'<a href="#fam"><img src="{p}" alt="" loading="lazy"></a>' for p in IG)
    revs = ''.join(f'<article><div class="who"><span class="av">{w[0]}</span><div><b>{esc(w)}</b><small>{esc(dd)} · {esc(when)}</small></div></div>'
                   f'<div class="st">★★★★★</div><p>{esc(t)}</p></article>' for t, w, dd, when in REVS)
    import json
    bg = json.load(open(os.path.join(BRAND, 'videos', 'bg.json')))
    def vid(k, i):
        m = bg.get(k, dict(h=1664, top=56, bot=56)); vis = m['h'] - m['top'] - m['bot']  # the clip without its black bars
        return (f'<video class="{"on" if i == 0 else ""}" muted playsinline loop preload="{"auto" if i == 0 else "none"}" poster="videos/_posters/anim-{k}.jpg"{" autoplay" if i == 0 else ""}'
                f' style="height:{m["h"] / vis * 100 + 1:.2f}%;top:{-m["top"] / vis * 100 - .5:.2f}%"><source src="videos/anim-{k}.mp4?v=2" type="video/mp4"></video>')
    if n == 20:
        hero = '<div class="sl">' + ''.join(f'<div class="sd{" on" if i == 0 else ""}">' + ''.join(
            f'<img src="{IMG[k]}" alt="" {"" if i == 0 else "loading=lazy "}>' for k in trio) + '</div>' for i, trio in enumerate(SLIDES)) + '</div>'
        hero += '<div class="dots">' + ''.join(f'<button type="button" aria-label="Foto {i + 1}"{" class=on" if i == 0 else ""}></button>' for i in range(len(SLIDES))) + '</div>'
    else:
        hero = '<div class="cl">' + ''.join('<div class="slot">' + ''.join(vid(k, i) for i, k in enumerate(col)) + '</div>' for col in HERO) + '</div>'
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for q, r in FAQ)
    doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Web animada v{n} · Tienda calma · {'Correas' if n == 20 else 'Videos'}</title><meta name="robots" content="noindex">{FONTS}
<link rel="stylesheet" href="store/lockup.css"><link rel="stylesheet" href="web/anim.css?v=82"><link rel="stylesheet" href="web/flux.css?v=30"></head>
<body class="flux">
<aside class="rail"><button class="burger" type="button" aria-label="Abrir el menú" aria-expanded="false"><i></i><i></i></button><a class="vlogo" href="#top" aria-label="INU by ikon">{LK}</a></aside>
<a class="shopnow pill" href="web-tienda.html">Comprar</a>
<div class="tr">{CART_ICON}</div>
<nav class="menu" aria-label="Menú" hidden><div>{menu}</div></nav>
<main id="top">
<section class="fh{' photos' if n == 20 else ''}">{hero}<h1>Sogas de escalada<br>para perros</h1><span class="bl">Hecho en Buenos Aires</span><span class="br">Diseño de ikon</span></section>
<section class="intro rise"><h2>Correas de soga de escalada, hechas en Buenos Aires</h2>
<p>Una buena correa se nota en la mano: no pesa, no raspa, no se corta. Las hacemos con soga de escalada, la misma que aguanta a una persona colgada, y herrajes de metal macizo.</p>
<p>Cada pieza se arma a mano y sale en caja. Correas, collares, arneses y kits en diez colores que combinan entre sí, con cambio de talle sin vueltas y envío a todo el país. Precios de ejemplo para el diseño.</p>
<a class="pill" href="web-tienda.html">Ver toda la tienda</a></section>
<section class="grid8"><div class="g">{grid}</div></section>
{feats}
<section class="behind2"><h2 class="rise">Lo que hay detrás de cada soga</h2><div class="g">{behind}</div></section>
<section class="cols2" id="colores"><h2 class="rise">Diez colores</h2><p>Tocá uno para ver la correa en ese color.</p><div class="g">{cols}</div></section>
<section class="steps2"><h2 class="rise">Así llega</h2><div class="g">
<div class="rise"><i>1</i><b>Elegís color y largo</b><p>Del XS al XL, en diez colores. Te ayudamos con el talle por WhatsApp.</p></div>
<div class="rise"><i>2</i><b>Lo armamos en caja</b><p>Correa, collar y bolsita, con moño y tarjeta si es regalo.</p></div>
<div class="rise"><i>3</i><b>Sale a pasear</b><p>Envío a todo el país en 24 a 72 horas. Si no le queda, lo cambiamos.</p></div></div></section>
<section class="ig2" id="fam"><h2 class="rise">Sumate a la #INUfam en Instagram</h2><div class="g">{ig}</div><div class="row"><a class="pill" href="web-ayuda.html#contacto">Seguir en Instagram</a></div></section>
<section class="revs2"><h2 class="rise">Lo que dicen</h2><div class="wrap"><div class="score"><b>EXCELENTE</b><div class="st">★★★★★</div><small>Reseñas de ejemplo<br>todavía no hay ventas</small></div><div class="track">{revs}</div></div></section>
<section class="faq2"><h2 class="rise">Preguntas frecuentes</h2><div class="l">{faq}</div></section>
<section class="news2"><h2 class="rise">Novedades y un 10% en tu primera compra</h2><form onsubmit="this.querySelector('button').textContent='¡Listo! (de ejemplo)';return false"><input type="email" placeholder="tu@email.com" aria-label="Tu email"><button class="pill dark" type="submit">Quiero mi 10%</button></form></section>
</main>
<footer class="ff"><div class="top"><h2>Sogas de escalada<br>hechas en Buenos Aires</h2><div class="soc"><a href="web-ayuda.html#contacto" aria-label="Instagram">{IG_ICON}</a><a href="https://wa.me/?text=Hola%20INU%2C%20quiero%20consultar%20por%20una%20correa" target="_blank" rel="noopener" aria-label="WhatsApp">{WA_ICON}</a></div></div>
<nav class="links"><a href="web-tienda.html">Tienda</a><a href="web-ayuda.html#talles">Guía de talles</a><a href="web-ayuda.html#envios">Envíos</a><a href="web-ayuda.html#cambios">Cambios</a><a href="web-ayuda.html#preguntas">Preguntas</a><a href="web-ayuda.html#historia">La historia</a></nav>
<div class="word" aria-hidden="true">{LK}</div><small>Borrador para presentar · precios, reseñas y condiciones de ejemplo.</small></footer>
{vers(n)}
{WA}
<script>
(function(){{var b=document.querySelector('.burger'),m=document.querySelector('.menu');
b.addEventListener('click',function(){{var o=m.hidden;m.hidden=!o;b.setAttribute('aria-expanded',o);document.body.classList.toggle('open',o);}});
m.addEventListener('click',function(e){{if(e.target.tagName==='A'||e.target===m){{m.hidden=true;b.setAttribute('aria-expanded',false);document.body.classList.remove('open');}}}});
var io=new IntersectionObserver(function(es){{es.forEach(function(e){{if(e.isIntersecting){{e.target.classList.add('in');io.unobserve(e.target);}}}});}},{{rootMargin:'0px 0px -8% 0px'}});
document.querySelectorAll('.rise').forEach(function(el){{io.observe(el);}});}})();
(function(){{var d=[].slice.call(document.querySelectorAll('.fh .sd')),b=[].slice.call(document.querySelectorAll('.fh .dots button')),i=0,t;if(!d.length)return;
function go(n){{d[i].classList.remove('on');b[i].classList.remove('on');i=n;d[i].classList.add('on');b[i].classList.add('on');clearTimeout(t);t=setTimeout(function(){{go((i+1)%d.length);}},4800);}}
b.forEach(function(x,k){{x.addEventListener('click',function(){{go(k);}});}});t=setTimeout(function(){{go(1);}},4800);}})();
(function(){{var sl=[].slice.call(document.querySelectorAll('.fh .slot')),k=0;if(matchMedia('(prefers-reduced-motion: reduce)').matches)return;
sl.forEach(function(s){{s.i=0;var v=s.querySelectorAll('video');v[1]&&(v[1].preload='auto');}});
setInterval(function(){{var s=sl[k];k=(k+1)%sl.length;if(getComputedStyle(s).display==='none')return;var v=s.querySelectorAll('video'),n=(s.i+1)%v.length;
if(v[n].readyState<2){{v[n].preload='auto';v[n].load();return;}}v[n].currentTime=0;v[n].play().catch(function(){{}});v[n].classList.add('on');v[s.i].classList.remove('on');
var o=v[s.i];setTimeout(function(){{o.pause();var m=v[(n+1)%v.length];if(m.preload!=='auto'){{m.preload='auto';m.load();}}}},900);s.i=n;}},1600);}})();
(function(){{var l=document.querySelector('.vlogo'),h=document.querySelector('.fh');
function on(){{var r=l.getBoundingClientRect(),y=r.top+r.height/2;document.body.classList.toggle('onhero',innerWidth>860&&y<h.getBoundingClientRect().bottom);}}
on();addEventListener('scroll',on,{{passive:true}});addEventListener('resize',on);}})();
(function(){{var cs=[].slice.call(document.querySelectorAll('.cols2 .g a'));
cs.forEach(function(a){{a.addEventListener('click',function(e){{if(a.classList.contains('on'))return;e.preventDefault();cs.forEach(function(x){{x.classList.remove('on');}});a.classList.add('on');}});}});}})();
(function(){{var w=document.querySelector('.ff .word'),l=w&&w.querySelector('.lk');if(!l)return;
function fit(){{w.style.fontSize='100px';var r=l.getBoundingClientRect().width;w.style.fontSize=(100*w.clientWidth/r)+'px';}}
fit();addEventListener('resize',fit);document.fonts&&document.fonts.ready.then(fit);setTimeout(fit,800);}})();
</script>
<script src="store/lockup.js" defer></script><script src="web/shop.js?v=2"></script>
<script src="../../hub/nav.js?v=3" data-pos="bottom" defer></script>
</body></html>"""
    f = f'web-animada-v{n:03d}.html'
    no_white(doc, f)
    open(os.path.join(BRAND, f), 'w').write(doc)
    print('wrote', f)


if __name__ == '__main__':
    build()
