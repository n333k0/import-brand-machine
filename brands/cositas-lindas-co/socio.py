"""Cositas Lindas Co. · the launch in one page, for the partner (2026-12-03). Writes socio-v001.html.
A presentation, not new design: every screen is a capture of the real kit pages (newsletter, instagram, historias, ads, headers,
the shop and the two fake doors) in media/socio/, placed in phone, laptop and browser frames drawn in CSS (site/socio.css).
Long screens (feeds, mails) scroll by themselves inside the phone; the shop plays as a recorded scroll.
Re-capture the screens after the kit changes (scratchpad scripts cap.js, shop.js, frames.js), then:  python3 socio.py"""
from build_site import flor, esc, FONTS, write
import socio_drops

V = '12'  # bump when site/socio.css changes
LOGO = '<span class="lw"><span class="k">C</span>ositas Lindas <span class="k">C</span>o.</span>'
S = 'media/socio/'


# ---------------------------------------------------------------- devices
def sbar(cls=''):
    return (f'<div class="sb {cls}"><b>9:41</b><span><i class="sg"><i></i><i></i><i></i><i></i></i><i class="wf"></i><i class="bt"></i></span></div>')


def phone(screen, cls='', bar=True):
    return (f'<div class="dp {cls}"><div class="dp-s">{sbar() if bar else ""}{screen}</div><i class="dp-i"></i></div>')


def still(src, pos='top', web=False):
    return f'<img class="fill{" web" if web else ""}" src="{S}{src}" alt="" loading="lazy" style="object-position:{pos}">'


def roll(*srcs, top=''):
    """A tall screen that scrolls by itself when in view."""
    im = ''.join(f'<img src="{S}{s}" alt="" loading="lazy">' for s in srcs)
    return f'{top}<div class="roll"><div class="roll-t">{im}</div></div>'


def video(name, poster):
    return (f'<video class="fill" src="{S}{name}" poster="{S}{poster}" muted loop playsinline preload="metadata" data-auto></video>')


def ig_top():
    return ('<div class="app-ig"><b>Inicio</b><span><i class="hrt"></i><i class="snd"></i></span></div>')


def mail_top(subject, pre):
    return (f'<div class="app-ml"><div class="ml-b"><span>‹ Recibidos</span><span>⌃ ⌄</span></div>'
            f'<div class="ml-h">{flor("ml-av", "var(--mostaza)")}<div><b>Cositas Lindas Co.</b><strong>{subject}</strong><small>{pre}</small></div></div></div>')


def laptop(screen, cls=''):
    return f'<div class="dl {cls}"><div class="dl-l"><div class="dl-s">{screen}</div><i class="dl-n"></i></div><div class="dl-b"><i></i></div></div>'


def window(src, url='cositaslindas.co'):
    return (f'<div class="dw"><div class="dw-b"><i></i><i></i><i></i><span>{url}</span></div><img src="{S}{src}" alt="" loading="lazy"></div>')


# ---------------------------------------------------------------- blocks
def sec(id_, n, kicker, title, lead, body, bg, cls=''):
    return (f'<section class="sc {cls}" id="{id_}" style="--bg:var(--{bg})"><div class="sc-h"><span class="sc-n">{n:02d}</span><div>'
            f'<span class="mn">{kicker}</span><h2>{title}</h2><p>{lead}</p></div></div>{body}</section>\n')


def cap(n, name, line, href=None):
    a = f'<a class="go" href="{href}">ver en grande ↗</a>' if href else ''
    return f'<div class="cp"><span class="mn">{n}</span><b>{name}</b><p>{line}</p>{a}</div>'


def build():
    nav = [('estrategia', 'Estrategia'), ('tienda', 'Tienda'), ('instagram', 'Instagram'), ('historias', 'Historias'), ('anuncios', 'Anuncios'),
           ('newsletter', 'Newsletter'), ('web', 'Web'), ('reservas', 'Reservas')] + socio_drops.NAV + [('decidir', 'Qué decidimos')]
    top = (f'<header class="tb"><a class="tb-l" href="#top">{flor("tb-f", "var(--mostaza)")}{LOGO}</a>'
           f'<nav>{"".join(f"<a href=#{a}>{t}</a>" for a, t in nav)}</nav><span class="tb-t">para el socio</span></header>\n')

    # hero
    hero = (f'<section class="hr" id="top"><div class="hr-t"><span class="mn">cositas lindas co. · drop 01 · diciembre 2026</span>'
            f'<h1>el lanzamiento, todo junto</h1>'
            f'<p>La tienda, la estrategia, siete feeds, historias, anuncios y mails; y ahora cómo se dropea: el calendario, "nuevo drop", las ventas por mensaje, '
            f'campañas con chiste, ocho imanes de contactos, el plan de cada drop, doce mails y doce anuncios más.</p>'
            f'<div class="hr-k"><span><b>5</b>cositas</span><span><b>$9.900</b>desde</span><span><b>4</b>semanas para abrir</span><span><b>60</b>reservas = traemos</span></div></div>'
            f'<div class="hr-v">{laptop(video("tienda-compu.mp4", "tienda-compu.jpg"))}'
            f'{phone(video("tienda-tel.mp4", "tienda-tel.jpg"), "hr-p1", False)}{phone(roll("feed-4.jpg"), "hr-p2")}</div></section>\n')

    idx = ('<section class="ix"><div class="ix-g">' + ''.join(
        f'<a href="#{a}"><span class="mn">{k + 1:02d}</span><b>{t}</b></a>' for k, (a, t) in enumerate(nav)) + '</div></section>\n')

    # 01 estrategia
    st = [('4 semanas', 'para abrir', 'Calentar una semana antes, abrir con poca plata, probar dos semanas y escalar o cortar.', 'mostaza'),
          ('5 escalones', 'de testeo', 'Encuesta, puerta falsa, anuncio de prueba, lista y preventa. Un producto sube solo si pasó el anterior.', 'chicle'),
          ('12 KPIs', 'con semáforo', 'Del clic en el anuncio a la reseña, cada uno con su rojo, ámbar y verde. Se miran los lunes.', 'pileta'),
          ('30% en 14 días', 'es que pica', 'Si una cosita vende el 30% de su tanda en dos semanas, se recompra ese día. La segunda tanda ya está negociada.', 'pasto')]
    weeks = [('semana −1', 'calentar', 'feed de intriga, club con 10%, 15 a 20 creadoras con su código'),
             ('día 0', 'abrir', 'mail, historias y 12 posts; anuncios solo a quien ya nos conoce, USD 10 por día'),
             ('semanas 1–2', 'aprender', 'seis anuncios con USD 100 a 250 cada uno, 5 a 7 días, contra la tabla de KPIs'),
             ('semanas 3–4', 'escalar o cortar', '+20% cada 3 días a lo que gana; puerta falsa de enero; última llamada')]
    s1 = ('<div class="stt">' + ''.join(f'<div style="--c:var(--{c})"><b>{a}</b><span class="mn">{b}</span><p>{t}</p></div>' for a, b, t, c in st) + '</div>'
          '<div class="wk">' + ''.join(f'<div><span class="mn">{a}</span><b>{b}</b><p>{t}</p></div>' for a, b, t in weeks) + '</div>'
          '<a class="bt1" href="estrategia-v001.html">Ver la estrategia completa, con las calculadoras</a>')
    # 00 · real-photo mockups (generated photos with blank screens, the real captures composited in perspective)
    def ph(src, w, h, tag):
        return (f'<figure class="pf" style="flex:{w/h:.3f} 1 0"><img src="{S}{src}.jpg" width="{w}" height="{h}" loading="lazy" '
                f'alt="{tag}"><figcaption class="mn">{tag}</figcaption></figure>')
    W, P = (1536, 1024), (1122, 1402)
    rows = [[('foto-escritorio', *W, 'la tienda en compu y en el teléfono'), ('foto-drop', *P, 'nuevo drop: el espejito')],
            [('foto-perfil', *P, 'el perfil'), ('foto-feed', *P, 'el feed'), ('foto-llameya', *P, 'llame ya: el infomercial')],
            [('foto-chat', *P, 'la fila por mensaje'), ('foto-bazar', *P, 'todo por dos pesos'), ('foto-anuncio', *P, 'un anuncio en historias')],
            [('foto-compu', *W, 'el inicio de la tienda'), ('foto-historias', *W, 'una tanda de historias'), ('foto-mail', *P, 'el mail del lanzamiento')],
            [('foto-drop1-compu', *W, 'la tienda de drops'), ('foto-drop1-tel', *W, 'drops: la home, la ruleta y los regalos')]]
    if __import__('os').path.exists(__import__('os').path.join(socio_drops.HERE, S, 'foto-drop2-compu.jpg')):
        rows.append([('foto-drop2-compu', *W, 'la tienda que es un juego'), ('foto-drop2-tel', *W, 'la ruleta que salta y los juegos')])
    s0 = '<div class="pg">' + ''.join('<div class="pr">' + ''.join(ph(*f) for f in r) + '</div>' for r in rows) + '</div>'
    body = sec('real', 0, 'en la vida real', 'así se ve en la mano',
               'Las mismas piezas de abajo, puestas en fotos: la tienda, el perfil, el nuevo drop, el infomercial, la fila por mensaje, el mail y las historias, como las va a ver la gente.',
               s0, 'papel')
    body += sec('estrategia', 1, 'lo que le importa al negocio', 'abrir, probar, medir y traer más',
               'El plan corto. La versión completa tiene la escalera de testeo con umbrales, los doce KPIs, la cuenta de cuánto podemos gastar por venta y la calculadora que avisa cuándo recomprar.',
               s1, 'crema')

    # 02 tienda
    s2 = (f'<div class="stage">{laptop(video("tienda-compu.mp4", "tienda-compu.jpg"), "big")}</div>'
          '<div class="trio3">' + ''.join(f'<figure>{phone(still(i, web=True))}<figcaption><b>{t}</b><span>{d}</span></figcaption></figure>' for i, t, d in [
              ('shop-home.jpg', 'la home', 'slider vendedor, las cinco con precio, combos'), ('shop-producto.jpg', 'el producto', 'galería, colores, cuotas y la píldora de compra'),
              ('shop-carrito.jpg', 'el carrito', 'descuentos por cantidad y envío gratis desde $50.000')]) + '</div>'
          '<div class="lk"><a href="index.html">Abrir la tienda</a><a href="web-producto.html">El Brisa</a><a href="web-carrito.html">El carrito</a><a href="drop-v001.html">La tienda de drops</a></div>')
    body += sec('tienda', 2, 'la web', 'la tienda ya está andando',
                'Así se ve hoy, en la compu y en el teléfono: el video es la tienda real scrolleada de arriba a abajo. Cuotas, transferencia, WhatsApp, avisos de compra y carrito; falta conectar el cobro.',
                s2, 'tinta', 'dark')

    # 03 instagram
    feeds = [(1, 'ajedrez', 'foto, color, foto: se lee como una tienda'), (2, 'una fila por cosita', 'campaña, precio y detalle, una fila por semana'),
             (3, 'panorama', 'cada fila es una escena entera partida en tres'), (4, 'solo fotos, por color', 'nada de texto, del amarillo al verde: el de revista'),
             (5, 'tipográfico', 'frases, precios y reseñas: una marca que habla'), (6, 'marco crema', 'todas con marco y número, como un catálogo de museo'),
             (7, 'lanzamiento en doce', 'la semana de apertura en orden: intriga, pistas, tienda abierta')]
    g = ''.join(f'<figure>{phone(roll(f"feed-{n}.jpg"))}{cap(f"feed {n:02d}", name, line)}</figure>' for n, name, line in feeds)
    g += f'<figure>{phone(roll("post-1.jpg", "post-2.jpg", "post-3.jpg", "post-4.jpg", top=ig_top()))}{cap("posts", "posts sueltos", "novedad, reserva, combo y una pregunta para que comenten")}</figure>'
    cars = [(1, 'los cinco, con precio', 'portada y una cosita por slide'), (2, 'el test', '¿cuál es tu cosita? una situación por slide'),
            (3, 'reseñas', 'cuatro reseñas y el puntaje'), (4, 'la campaña', 'los personajes, uno por slide')]
    c = ''.join(f'<figure>{phone(roll(f"car-{n}.jpg", top=ig_top()))}{cap(f"carrusel {n:02d}", name, line)}</figure>' for n, name, line in cars)
    s3 = (f'<div class="g4">{g}</div><h3 class="sub">cuatro carruseles</h3><div class="g4">{c}</div>'
          '<a class="bt1" href="instagram-v001.html">Ver los feeds en grande, con el orden de publicación</a>')
    body += sec('instagram', 3, 'el perfil', 'siete feeds para elegir uno',
                'Cada teléfono es el perfil con doce posts y se va scrolleando solo. Elegimos un camino para el lanzamiento; los otros quedan para los meses que siguen.',
                s3, 'chicle')

    # 04 historias
    T = [('lanzamiento en tres', 'intriga, foto y tienda abierta, el jueves a las 10', 'pileta'), ('encuestas', 'votación, quiz y termómetro: deciden el próximo post', 'mostaza'),
         ('producto y precio', 'una por cosita con el link directo a comprar', 'uva'), ('reseñas', 'la reseña grande y la cosita al lado', 'chicle'),
         ('reservá enero', 'la puerta falsa: reserva sin pagar y cuenta regresiva', 'mostaza'), ('la caja', 'cómo llega, el regalo y el envío', 'pileta')]
    s4 = '<div class="g2">' + ''.join(
        f'<figure class="fld" style="--fb:var(--{f})"><div class="tr">' + ''.join(phone(still(f'hist-{i}-{k}.jpg'), '', False) for k in (1, 2, 3)) + f'</div>{cap(f"camino {i:02d}", n, d)}</figure>'
        for i, (n, d, f) in enumerate(T, 1)) + '</div><a class="bt1" href="historias-v001.html">Ver las historias y las destacadas</a>'
    body += sec('historias', 4, 'historias', 'seis tandas de tres historias',
                'Con los stickers de Instagram dibujados donde van: link, encuesta, cuenta regresiva, preguntas. El logo queda debajo de lo que tapa Instagram arriba.',
                s4, 'papel')

    # 05 anuncios
    A = [('precio grande', 'el precio manda, para quien ya nos vio', 'retargeting · visitas de 30 días', 'mostaza'),
         ('la reseña', 'confianza antes que precio', 'frío · 25 a 45, deco y regalos', 'lila'),
         ('se corta la luz', 'el problema del verano, no el producto', 'frío · CABA y GBA, días de calor', 'pileta'),
         ('el combo', 'tres cositas, 10% off: sube el ticket', 'parecidos a compradores (1%)', 'menta'),
         ('foto de verdad', 'estilo foto de cliente: el que mejor anda en Reels', 'frío · 18 a 34', 'chicle'),
         ('reservá enero', 'la puerta falsa con plata: si pasa el 8%, se trae', 'frío + seguidores', 'uva')]
    s5 = '<div class="g2">' + ''.join(
        f'<figure class="fld ad" style="--fb:var(--{f})"><div class="du">{phone(roll(f"ad-{i}-feed.jpg", f"ad-{i}-sq.jpg", top=ig_top()))}'
        f'{phone(still(f"ad-{i}-story.jpg"), "", False)}</div>'
        f'{cap(f"anuncio {i:02d} · feed y historia", n, d)}<p class="aud"><span class="mn">público</span>{a}<span class="mn">prueba</span>USD 100 a 250 · 5 a 7 días</p></figure>'
        for i, (n, d, a, f) in enumerate(A, 1)) + '</div><a class="bt1" href="ads-v001.html">Ver los anuncios con el texto, el título y el botón</a>'
    s5 += ('<h3 class="sub">doce más, para cada drop</h3><p class="sub-l">Ocho en el feed (con su texto y su botón) y cuatro en historias. '
           'Se prueban de a cuatro, contra el mismo público, con USD 15 por día cada uno; el que gana sigue.</p>' + socio_drops.sec_ads(None))
    body += sec('anuncios', 5, 'meta ads', 'dieciocho anuncios para probar',
                'Seis caminos para abrir, en feed, historia y cuadrado, y doce más para cada drop. Los que pasan el 1% de clic y el 5% de carrito siguen con más plata.',
                s5, 'tinta', 'dark')

    # 06 newsletter
    N = [(1, 'llegaron las cositas', 'Llegaron las cositas (son cinco)', 'Ventiladores sin cable desde $9.900'),
         (2, 'una cosita por carta', 'Cinco personajes y un verano', 'La abuela tenista, el barman de día y más'),
         (3, 'reservá enero', 'Lo próximo lo elegís vos', 'Reservá gratis el reloj flip o el espejito'),
         (4, 'para regalar, por precio', 'Regalos que entran en la cartera', 'Desde $9.900, con caja de regalo'),
         (5, 'bienvenida al club', 'Bienvenida al Club Cosita (adentro hay un 10%)', 'Tu código de bienvenida'),
         (6, 'última llamada', 'Quedan 12 cuellitos', 'La primera tanda se termina el domingo')]
    s6 = ('<div class="g3">' + ''.join(f'<figure>{phone(roll(f"nl-{i}.jpg", top=mail_top(esc(s), esc(p))))}{cap(f"mail {i:02d}", n, s)}</figure>' for i, n, s, p in N)
          + '</div><a class="bt1" href="newsletter-v001.html">Ver los mails en la compu y en el teléfono</a>')
    s6 += ('<h3 class="sub">doce más: las secuencias de cada drop</h3><p class="sub-l">Bienvenida, drop, carrito y después de comprar, y los mails de campaña. '
           'Cortos, con la cosita en foto y un solo botón.</p>' + socio_drops.sec_mails(None))
    body += sec('newsletter', 6, 'club cosita', 'dieciocho mails',
                'Seis para el lanzamiento (campaña, reservas, regalos, bienvenida, última llamada) y doce para cada drop. El teléfono los muestra como llegan, y se leen solos.',
                s6, 'menta')

    # 07 web headers
    H = [(1, 'foto y tarjeta', 'la campaña a todo lo ancho y el precio en una tarjeta'), (2, 'panel partido', 'mitad color con el precio, mitad foto: el más vendedor'),
         (3, 'tríptico', 'tres fotos, tres cositas'), (4, 'palabra gigante', 'el nombre enorme y las cinco con precio abajo'),
         (5, 'drop 02, reservas', 'el header de la puerta falsa con cuenta regresiva'), (6, 'slider de drops', 'tres héroes que pasan solos cada 5 segundos')]
    s7 = ('<div class="g2">' + ''.join(f'<figure class="wv">{window(f"head-{i}.jpg")}{phone(still(f"head-{i}-m.jpg", web=True), "wv-p")}{cap(f"header {i:02d}", n, d)}</figure>'
                                   for i, n, d in H) + socio_drops.headers2(cap) + socio_drops.headers3(cap) + '</div><a class="bt1" href="headers-v001.html">Ver los primeros seis en grande</a>')
    body += sec('web', 7, 'el principio de la tienda', 'doce headers con las fotos nuevas',
                'Solo diseño: cómo se vería la primera pantalla con la campaña nueva, en compu y en teléfono. Elegimos uno y se arma en la tienda.', s7, 'crema')

    # 08 reservas
    flow = [('1', 'la clienta reserva', 'en la página de la cosita, sin pagar: elige color y deja nombre y WhatsApp'),
            ('2', 'cae en la planilla', 'cada reserva llega a un Google Form con su planilla: producto, color, nombre, WhatsApp y hora'),
            ('3', 'contamos', 'si una cosita pasa el 8% de las visitas o llega a 60 reservas, la traemos'),
            ('4', 'preventa', 'les escribimos primero, con 15% off, antes de abrir al resto')]
    s8 = (f'<div class="rv"><div class="rv-p">{phone(still("res-flip.jpg", web=True))}{phone(still("res-espejo.jpg", web=True))}</div>'
          '<ol class="rv-f">' + ''.join(f'<li><span>{a}</span><div><b>{b}</b><p>{t}</p></div></li>' for a, b, t in flow) + '</ol></div>'
          '<div class="lk"><a href="reservar-reloj-flip.html">Reservar el reloj flip</a><a href="reservar-espejito.html">Reservar el espejito</a></div>')
    body += sec('reservas', 8, 'drop 02 · enero', 'la puerta falsa ya funciona',
                'Dos cositas que todavía no trajimos, el reloj flip pastel y el espejito ondulado, con su página de reserva. Antes de pedirlas a la fábrica, medimos si la gente las quiere.',
                s8, 'uva', 'dark')

    # 09 decidir
    D = [('un feed', 'de los siete, para el lanzamiento'), ('un header', 'para la primera pantalla de la tienda'),
         ('los anuncios de la prueba', 'tres o cuatro de los seis, con USD 100 a 250 cada uno'), ('la fecha de apertura', 'el día 0, un jueves a las 10'),
         ('el presupuesto del mes 1', 'anuncios, creadoras y cajas de regalo'), ('la segunda tanda', 'precio por cantidad y proforma de GZ Yunmai lista para firmar'),
         ('el cobro', 'con qué pasarela cobramos cuotas y transferencia'), ('enero', 'si el reloj flip y el espejito entran a la puerta falsa con anuncios')]
    s9 = ('<div class="dc">' + ''.join(f'<label><input type="checkbox" data-d="{k}"><span></span><div><b>{a}</b><p>{b}</p></div></label>' for k, (a, b) in enumerate(D))
          + '</div><p class="dc-n">Las marcas que pongas quedan guardadas en este navegador.</p>')
    body += socio_drops.all_sections(sec)
    body += sec('decidir', 14, 'para la reunión', 'qué decidimos juntos', 'Ocho decisiones para pasar del diseño a la apertura.', s9, 'mostaza')

    foot = ('<footer class="ft"><div>' + flor('ft-f', 'var(--mostaza)') + LOGO + '<p>El lanzamiento, todo junto · 3 de diciembre de 2026</p></div><nav>'
            + ''.join(f'<a href="{h}">{t}</a>' for h, t in [('estrategia-v001.html', 'Estrategia'), ('index.html', 'Tienda'), ('instagram-v001.html', 'Instagram'),
                                                            ('historias-v001.html', 'Historias'), ('ads-v001.html', 'Anuncios'), ('newsletter-v001.html', 'Newsletter'),
                                                            ('headers-v001.html', 'Headers'), ('reservar-reloj-flip.html', 'Reservas')]) + '</nav></footer>\n')

    js = r'''<script>(function(){
var io=new IntersectionObserver(function(es){es.forEach(function(e){var t=e.target;
 if(t.tagName==="VIDEO"){if(e.isIntersecting){t.play().catch(function(){})}else t.pause();return}
 t.classList.toggle("on",e.isIntersecting)})},{rootMargin:"0px 0px -10% 0px"});
var still=matchMedia("(prefers-reduced-motion: reduce)").matches;
document.querySelectorAll("video[data-auto]").forEach(function(v){if(!still)io.observe(v)});
function fit(r){var t=r.querySelector(".roll-t"),d=t.scrollHeight-r.clientHeight;if(d<20){r.classList.add("no");return}
 r.style.setProperty("--d",-d+"px");r.style.setProperty("--t",Math.max(8,d/(r.clientWidth*.12))+"s")}
document.querySelectorAll(".roll").forEach(function(r){var ims=r.querySelectorAll("img"),n=ims.length;
 function go(){if(--n<=0){fit(r);if(!still)io.observe(r)}}if(!n){n=1;go()}ims.forEach(function(i){i.loading="eager";if(i.complete)go();else{i.onload=go;i.onerror=go}})});
addEventListener("resize",function(){document.querySelectorAll(".roll").forEach(fit)});
var K="clc-socio-decide",st={};try{st=JSON.parse(localStorage.getItem(K))||{}}catch(e){}
document.querySelectorAll("[data-d]").forEach(function(c){c.checked=!!st[c.dataset.d];c.addEventListener("change",function(){st[c.dataset.d]=c.checked;localStorage.setItem(K,JSON.stringify(st))})});
var tb=document.querySelector(".tb");addEventListener("scroll",function(){tb.classList.toggle("sm",scrollY>40)},{passive:true});
})();</script>'''

    title = 'Cositas Lindas Co. · el lanzamiento, todo junto'
    desc = 'Para el socio: la tienda, la estrategia, los feeds, historias, anuncios y mails, y el sistema de drops con sus campañas, mensajes, imanes y plan, en una página.'
    og = 'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/og/socio.jpg?v=1'
    head = (f'<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{og}">'
            f'<meta name="twitter:card" content="summary_large_image">{FONTS}<link href="https://fonts.googleapis.com/css2?family=Jost:wght@600;800;900&family=Bowlby+One&family=Caveat+Brush&family=Instrument+Serif&display=swap" rel="stylesheet"><link rel="stylesheet" href="site/socio.css?v={V}"><link rel="stylesheet" href="site/drops.css?v={V}"></head>\n<body class="so">\n')
    write('socio-v001.html', head + top + '<main>\n' + hero + idx + body + '</main>\n' + foot + js
          + '\n<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')


if __name__ == '__main__':
    build()
