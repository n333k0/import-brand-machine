"""Cositas Lindas Co. · launch kit pages (2026-12-03): newsletter, Instagram, stories + highlights, ads, web headers, and the two fake-door
reservation pages (reloj flip, espejito). Pieces come from social.py; styles in site/social.css (boards) and site/reserva.css (fake doors).
Run:  python3 social_pages.py"""
import json, math
from build_site import flor, money, esc, write, head, ann, header, foot, tail, V
from social import (C, INK, LOGO, P, SHOTS, LINE, img, ph, m, t_photo, t_word, t_price, t_logo, t_quote, t_drop, t_split, t_frame, t_pano,
                    t_sticker, phone, story, ig_profile, ig_post, browser, intro, path, page, carousel)

BEN = [('envío gratis', 'desde $50.000'), ('3 cuotas', 'sin interés'), ('10% off', 'por transferencia'), ('cambios', 'gratis 30 días')]
ORDER = ['brisa', 'brisita', 'cuellito', 'pinzita', 'llaverito']
PCOL = dict(brisa='mostaza', brisita='chicle', cuellito='pileta', pinzita='pasto', llaverito='mandarina')


def v(bg):
    return f'--b:var(--{bg});--f:var(--{INK[bg]})'


# ======================================================================================== drawn products (fake doors: no photos yet)
def flip_svg(body='lila', cards='crema', ink='tinta', t=('09', '41')):
    """the pastel flip clock, drawn (illustration until the samples arrive)"""
    c, k, i = f'var(--{body})', f'var(--{cards})', f'var(--{ink})'
    def card(x, d):
        return (f'<rect x="{x}" y="70" width="118" height="132" rx="16" fill="{k}"/><rect x="{x}" y="134" width="118" height="4" fill="{c}"/>'
                f'<text x="{x + 59}" y="172" text-anchor="middle" font-family="League Spartan,sans-serif" font-weight="800" font-size="80" fill="{i}" letter-spacing="-2">{d}</text>'
                f'<rect x="{x - 4}" y="128" width="8" height="16" rx="3" fill="{i}"/><rect x="{x + 114}" y="128" width="8" height="16" rx="3" fill="{i}"/>')
    return (f'<svg class="drw" viewBox="0 0 320 260" aria-label="Reloj flip pastel, ilustración"><rect x="20" y="40" width="280" height="190" rx="46" fill="{c}"/>'
            f'<rect x="20" y="40" width="280" height="190" rx="46" fill="none" stroke="{i}" stroke-opacity=".12" stroke-width="3"/>'
            + card(38, t[0]) + card(164, t[1]) +
            f'<rect x="60" y="226" width="44" height="16" rx="8" fill="{i}"/><rect x="216" y="226" width="44" height="16" rx="8" fill="{i}"/>'
            f'<circle cx="270" cy="56" r="0"/></svg>')


def mirror_svg(frame='chicle', glass='cielo', base='mostaza'):
    """the wavy tabletop mirror, drawn (illustration until the samples arrive)"""
    pts = []
    for k in range(181):
        a = 2 * math.pi * k / 180
        r = 1 + .07 * math.sin(6 * a)
        pts.append(f'{160 + 112 * r * math.cos(a):.1f},{150 + 132 * r * math.sin(a):.1f}')
    pin = []
    for k in range(181):
        a = 2 * math.pi * k / 180
        r = 1 + .07 * math.sin(6 * a)
        pin.append(f'{160 + 92 * r * math.cos(a):.1f},{150 + 112 * r * math.sin(a):.1f}')
    return (f'<svg class="drw" viewBox="0 0 320 330" aria-label="Espejito ondulado de mesa, ilustración">'
            f'<rect x="110" y="270" width="100" height="40" rx="14" fill="var(--{base})"/>'
            f'<polygon points="{" ".join(pts)}" fill="var(--{frame})"/><polygon points="{" ".join(pin)}" fill="var(--{glass})"/>'
            f'<clipPath id="mg{frame}"><polygon points="{" ".join(pin)}"/></clipPath><g clip-path="url(#mg{frame})" fill="var(--crema)" fill-opacity=".55">'
            f'<rect x="90" y="-40" width="26" height="400" transform="rotate(28 160 150)"/><rect x="134" y="-40" width="10" height="400" transform="rotate(28 160 150)"/></g></svg>')


def t_door(kind, title, bg='lila', ratio='4/5', small='drop 02 · enero · ilustración'):
    art = flip_svg() if kind == 'flip' else mirror_svg()
    return (f'<div class="tl tdr" style="aspect-ratio:{ratio};{v(bg)}"><div class="tdr-a">{art}</div><b>{title}</b><small>{small}</small></div>')


# ======================================================================================== newsletter
def e_top(pre):
    return (f'<div class="e-pre"><span>{pre}</span><span>ver en el navegador</span></div>'
            f'<div class="e-lg">{flor("e-fl", "var(--mostaza)")}<b>{LOGO}</b></div>'
            '<div class="e-nav"><span>tienda</span><span>combos</span><span>para regalar</span><span>club</span></div>')


def e_hero(slug, pos='50% 50%', ratio='4/3', r=True):
    return f'<div class="e-hero{" r" if r else ""}" style="aspect-ratio:{ratio}">{ph(slug, pos)}</div>'


def e_blk(title, lead='', bg='mostaza', kicker='', btn='', btn_bg='tinta', size=None, extra=''):
    sz = f';--es:{size}' if size else ''
    sm = '' if (lead or btn or extra) else ' e-sm'
    return (f'<div class="e-blk{sm}" style="{v(bg)}{sz}">' + (f'<span class="mn">{kicker}</span>' if kicker else '') + f'<h2>{title}</h2>'
            + (f'<p>{lead}</p>' if lead else '') + extra + (e_btn(btn, btn_bg) if btn else '') + '</div>')


def e_btn(t, bg='tinta'):
    return f'<span class="e-btn" style="{v(bg)}">{t}</span>'


def e_card(pid, slug=None, pos='50% 50%', bg='papel'):
    p = P[pid]
    return (f'<div class="e-pc" style="{v(bg)}"><div class="e-pc-i">{ph(slug or SHOTS[pid][0], pos)}</div><b>{p["name"]}</b><small>{LINE[pid]}</small>'
            f'<span class="e-pr"><em>{m(p["price"])}</em><s>{m(p["was"])}</s></span></div>')


def e_grid(cards, bg='mostaza', cols=2):
    return f'<div class="e-pg" style="{v(bg)};--c:{cols}">{"".join(cards)}</div>'


def e_split(slug, title, lead, bg='chicle', pos='50% 50%', flip=False, btn=''):
    return (f'<div class="e-sp{" fl" if flip else ""}" style="{v(bg)}"><div class="e-sp-i">{ph(slug, pos)}</div><div class="e-sp-t"><h3>{title}</h3><p>{lead}</p>'
            + (e_btn(btn) if btn else '') + '</div></div>')


def e_quote(q, who, bg='lila'):
    return f'<div class="e-q" style="{v(bg)}"><span>★★★★★</span><b>“{q}”</b><small>{who}</small></div>'


def e_ben():
    return '<div class="e-ben">' + ''.join(f'<span><b>{a}</b>{b}</span>' for a, b in BEN) + '</div>'


def e_code(code, line, bg='crema'):
    return f'<div class="e-code" style="{v(bg)}"><small>{line}</small><b>{code}</b></div>'


def e_count(bg='uva', title='se termina el domingo', units=(('02', 'días'), ('14', 'horas'), ('36', 'minutos'))):
    u = ''.join(f'<span><b>{a}</b><small>{b}</small></span>' for a, b in units)
    return f'<div class="e-cd" style="{v(bg)}"><span class="mn">{title}</span><div>{u}</div></div>'


def e_steps(steps, bg='papel'):
    s = ''.join(f'<li><i>{k + 1}</i><b>{a}</b><span>{b}</span></li>' for k, (a, b) in enumerate(steps))
    return f'<ol class="e-st" style="{v(bg)}">{s}</ol>'


def e_ft(line='Te llega porque te sumaste al Club Cosita.'):
    return (f'<div class="e-ft">{flor("e-fl", "var(--mostaza)")}<b>{LOGO}</b><span>instagram · whatsapp · tiktok</span>'
            f'<small>{line} Buenos Aires, Argentina · <u>darme de baja</u></small></div>')


def email(blocks):
    return f'<div class="em">{"".join(blocks)}</div>'


def mail_client(subject, pre, em, sender='Cositas Lindas Co.', when='9:41'):
    return (f'<div class="mc"><div class="mc-b"><i></i><i></i><i></i><span>Bandeja de entrada</span></div>'
            f'<div class="mc-h">{flor("mc-av", "var(--mostaza)")}<div><b>{sender}</b><strong>{subject}</strong><small>{pre}</small></div><time>{when}</time></div>'
            f'<div class="mc-s">{em}</div><button type="button" class="mc-x" data-open>ver mail completo</button></div>')


def inbox(rows):
    r = ''.join(f'<div class="ib-r"><i class="ib-d"></i><b>Cositas Lindas Co.</b><span><strong>{s}</strong> · {p}</span><time>{t}</time></div>' for s, p, t in rows)
    return f'<div class="ib"><div class="ib-h"><b>Principal</b><span>Promociones</span><span>Social</span></div>{r}</div>'


def nl_path(n, name, why, subject, pre, blocks, bg):
    em = email(blocks)
    body = (f'<div class="nlw">{mail_client(subject, pre, em)}<div class="nl-ph">{phone(em, "ph-mail", 300)}'
            f'<p class="cap">el mismo mail en el teléfono: se scrollea</p></div></div>')
    return path(n, name, why, body, bg)


def newsletter():
    pl = []
    # 1 · the launch: los cinco
    pl.append(nl_path(1, 'llegaron las cositas', 'El mail de lanzamiento: una foto de los cinco, una línea, y la tienda entera en dos columnas con precio. '
                      'Es el que se manda primero, a toda la lista, un jueves a las 10.',
                      'Llegaron las cositas (son cinco)', 'Ventiladores sin cable desde $9.900, con 3 cuotas sin interés', [
                          e_top('primera tanda · cinco cositas'),
                          e_hero('cinco-en-el-tablero-h', '50% 60%', '4/3'),
                          e_blk('llegaron las cositas', 'Cinco ventiladores sin cable para la casa, la cartera y el cuello. Chiquitos, lindos y con batería para todo el día.',
                                'mostaza', 'drop 01 · diciembre', 'Ver la tienda'),
                          e_grid([e_card(k, pos='50% 40%') for k in ('brisa', 'brisita', 'cuellito', 'pinzita')], 'mostaza'),
                          e_split('llaverito-bolsito-con-aire-s', 'y el más chiquito', 'El llaverito se engancha en la cartera y sale cuando hace falta. $9.900.', 'chicle', '60% 50%', btn='Quiero uno'),
                          e_quote('Lo llevo colgado de la mochila y en el subte soy la persona más feliz del vagón', 'Juli, Caballito'),
                          e_ben(), e_ft()], 'papel'))
    # 2 · editorial: one cosita per letter
    pl.append(nl_path(2, 'una cosita por carta', 'Editorial de revista: cada cosita con su foto de campaña, su color y una frase. Pocas palabras, mucho personaje. '
                      'Sirve para la segunda semana, cuando ya conocen la tienda.',
                      'Cinco personajes y un verano', 'La abuela tenista, el barman de día y otras cositas de la campaña', [
                          e_top('campaña de verano'),
                          e_blk('cinco personajes y un verano', 'Les dimos un ventilador a cada uno y los dejamos hacer.', 'crema', 'la campaña', size='12cqw'),
                          e_hero('brisa-tenista-abuela-v', '50% 30%', '4/5'),
                          e_blk('la tenista', 'El Brisa: teclas de antes, batería de ahora. $44.900', 'pileta', btn='Ver el Brisa', size='10cqw'),
                          e_hero('brisita-gafas-espejadas-v', '50% 35%', '4/5'),
                          e_blk('el de las gafas', 'El Brisita entra en la cartera y en la mano. $19.900', 'chicle', btn='Ver el Brisita', size='10cqw'),
                          e_hero('pinzita-barman-de-dia-v', '50% 35%', '4/5'),
                          e_blk('el barman de día', 'La Pinzita se engancha en la barra, la silla o el cochecito. $29.900', 'pasto', btn='Ver la Pinzita', size='10cqw'),
                          e_hero('llaverito-peluca-roja-v', '50% 30%', '4/5'),
                          e_blk('la de la peluca', 'El Llaverito, el aire más chiquito. $9.900', 'uva', btn='Ver el Llaverito', size='10cqw'),
                          e_ben(), e_ft()], 'chicle'))
    # 3 · fake door: reservá enero
    door = (f'<div class="e-door">{flip_svg()}<span class="mn">ilustración · las fotos llegan con las muestras</span></div>')
    door2 = (f'<div class="e-door" style="--b:var(--menta)">{mirror_svg()}<span class="mn">ilustración · las fotos llegan con las muestras</span></div>')
    pl.append(nl_path(3, 'reservá enero', 'La puerta falsa: dos cositas que todavía no trajimos. Se reserva gratis; si llegamos a 60 reservas por cosita, '
                      'abrimos la preventa y las traemos en enero. Mide interés de verdad antes de pagarle al proveedor.',
                      'Lo próximo lo elegís vos', 'Reservá gratis el reloj flip o el espejito ondulado para enero', [
                          e_top('drop 02 · enero'),
                          e_blk('lo próximo lo elegís vos', 'Queremos traer dos cositas en enero. Reservá la tuya sin pagar nada: si llegamos a 60 reservas, abrimos la preventa y te avisamos primero.',
                                'uva', 'drop 02 · enero'),
                          door, e_blk('reloj flip pastel', 'Las horas pasan como en los 70. A pila o USB, en lila, menta y manteca. Precio estimado $39.900.', 'lila', btn='Reservar sin pagar', size='10cqw'),
                          door2, e_blk('espejito ondulado', 'De mesa, para el tocador o el escritorio. En rosa, cielo y manteca. Precio estimado $29.900.', 'chicle', btn='Reservar sin pagar', size='10cqw'),
                          e_steps([('reservás', 'Nombre, WhatsApp y color. No pagás nada.'), ('contamos', 'Si llegamos a 60 reservas, lo traemos.'),
                                   ('te avisamos primero', 'Precio de preventa 15% menos, 72 horas para decidir.')]),
                          e_ft('Te llega porque te sumaste al Club Cosita. Reservar no te compromete a comprar.')], 'uva'))
    # 4 · gift guide
    pl.append(nl_path(4, 'para regalar, por precio', 'Guía de regalos ordenada por cuánto querés gastar. Es el mail de Navidad y Reyes; '
                      'cada tramo lleva su foto de regalo y la caja.',
                      'Regalos que entran en la cartera (y en el presupuesto)', 'Desde $9.900, con caja de regalo y tarjeta escrita a mano', [
                          e_top('para regalar'),
                          e_hero('combo-regalo-v', '50% 45%', '4/5'),
                          e_blk('regalos con aire', 'Elegí cuánto querés gastar. Todos van en caja, con moño y una tarjeta escrita a mano.', 'crema', 'navidad y reyes'),
                          e_blk('hasta $10.000', '', 'mandarina', size='9cqw'), e_split('llaverito-joyero-v', 'el llaverito', 'El aire más chiquito, en su joyero. $9.900.', 'mandarina', '50% 55%', btn='Regalar'),
                          e_blk('hasta $30.000', '', 'chicle', size='9cqw'), e_grid([e_card('brisita', 'brisita-pinball-v', '50% 40%'), e_card('pinzita', 'pinzita-en-el-cubertero-v', '50% 50%'),
                                                                               e_card('cuellito', 'perlas-y-cuellito-v', '50% 45%')], 'chicle', 3),
                          e_blk('para quedar muy bien', '', 'mostaza', size='9cqw'), e_split('correo-aereo-v', 'el combo regalo', 'Brisa, Brisita y Llaverito en una sola caja, con 10% off.', 'mostaza', '50% 50%', btn='Armar la caja'),
                          e_code('LLEGAANTES', 'comprando antes del 18 de diciembre llega antes de Navidad', 'papel'),
                          e_ben(), e_ft()], 'mandarina'))
    # 5 · welcome to the club
    pl.append(nl_path(5, 'bienvenida al club', 'El mail automático para cada persona que se suscribe: el código del 10%, qué recibe por estar en el club y una sola foto de marca.',
                      'Bienvenida al Club Cosita (adentro hay un 10%)', 'Tu código de bienvenida y lo que viene', [
                          e_top('club cosita'),
                          e_hero('marca-en-hielo-v', '50% 35%', '1/1'),
                          e_blk('ya sos parte del club', 'Gracias por sumarte. Acá va tu regalo de bienvenida, para usar en cualquier cosita.', 'pileta', 'bienvenida'),
                          e_code('HOLACOSITA', '10% off en tu primera compra'),
                          e_blk('lo que te toca', '', 'papel', size='8cqw', extra='<ul class="e-ul"><li><b>Primero vos.</b> Los drops nuevos te llegan un día antes.</li>'
                                '<li><b>Reservas.</b> Votás qué traemos en la próxima tanda.</li><li><b>Un regalo</b> el día de tu cumple.</li></ul>'),
                          e_split('logo-en-la-lengua-v', 'nos gusta decirlo', 'Cositas Lindas Co. son objetos lindos traídos de a tandas, con nombre propio y garantía acá.', 'mostaza', '50% 30%', True),
                          e_ft()], 'pileta'))
    # 6 · last call
    pl.append(nl_path(6, 'última llamada', 'Para cerrar una tanda: cuenta regresiva, stock real que queda y un solo botón. Corto, se lee en diez segundos.',
                      'Quedan 12 cuellitos', 'La primera tanda se termina el domingo a la noche', [
                          e_top('última llamada'),
                          e_count('pasto', 'la primera tanda se termina en'),
                          e_hero('llamada-en-espera-v', '50% 35%', '4/5', False),
                          e_blk('quedan 12 cuellitos', 'Y 20 brisas. Cuando se terminan, la próxima tanda llega en febrero.', 'pasto', btn='Comprar antes del domingo', btn_bg='tinta'),
                          e_grid([e_card('cuellito', 'cuellito-lila-y-lima-v', '50% 30%', 'crema'), e_card('brisa', 'brisa-servicio-a-la-habitacion-v', '50% 50%', 'crema')], 'pasto'),
                          e_ben(), e_ft()], 'pasto'))

    subj = ''.join(f'<tr><td>{a}</td><td><b>{b}</b></td><td>{c}</td><td>{d}</td></tr>' for a, b, c, d in [
        ('jue 4 dic · 10 h', 'Llegaron las cositas (son cinco)', 'Ventiladores sin cable desde $9.900', 'toda la lista'),
        ('mar 9 dic · 19 h', 'Cinco personajes y un verano', 'La abuela tenista, el barman de día…', 'toda la lista'),
        ('jue 11 dic · 10 h', 'Lo próximo lo elegís vos', 'Reservá gratis el reloj flip o el espejito', 'club + compradores'),
        ('lun 15 dic · 10 h', 'Regalos que entran en la cartera', 'Desde $9.900, en caja y con tarjeta', 'toda la lista'),
        ('al suscribirse', 'Bienvenida al Club Cosita (adentro hay un 10%)', 'Tu código y lo que viene', 'automático'),
        ('vie 19 dic · 18 h', 'Quedan 12 cuellitos', 'La primera tanda se termina el domingo', 'quien abrió y no compró')])
    plan = path(7, 'asuntos y calendario', 'Cómo se ve en la bandeja y cuándo sale cada uno. El asunto dice algo concreto; el preencabezado completa.',
                f'<div class="nl-plan">{inbox([("Llegaron las cositas (son cinco)", "Ventiladores sin cable desde $9.900", "9:41"), ("Lo próximo lo elegís vos", "Reservá gratis el reloj flip", "ayer"), ("Quedan 12 cuellitos", "La primera tanda se termina el domingo", "vie")])}'
                f'<table class="nl-t"><thead><tr><th>cuándo</th><th>asunto</th><th>preencabezado</th><th>a quién</th></tr></thead><tbody>{subj}</tbody></table></div>'
                '<p class="note">Todo es HTML simple de una columna de 600 px: se pasa a Brevo, Mailchimp o Klaviyo bloque por bloque (gratis hasta 300 mails por día en Brevo).</p>', 'crema')
    js = ('<script>document.querySelectorAll("[data-open]").forEach(function(b){b.onclick=function(){var m=b.closest(".mc");m.classList.toggle("open");'
          'b.textContent=m.classList.contains("open")?"achicar":"ver mail completo";};});</script>')
    page('newsletter-v001.html', 'Cositas Lindas Co. · newsletter, seis caminos', 'Seis caminos de newsletter para el lanzamiento: drop, campaña, reservas, regalos, club y última llamada.',
         intro('kit de lanzamiento · newsletter', 'seis mails para lanzar', 'Cada camino es un mail completo con las fotos nuevas: se ve en la compu y en el teléfono. '
               'Se pueden mandar todos, en este orden, entre el 4 y el 21 de diciembre.', ['drop', 'campaña', 'puerta falsa', 'regalos', 'club', 'última llamada'])
         + ''.join(pl) + plan, extra_js=js)


# ======================================================================================== highlight covers (drawn from the flower)
IC = dict(
    aire='<circle cx="12" cy="10" r="6.5"/><circle cx="12" cy="10" r="1.4"/><path d="M12 3.5v5M6.4 13.2l4.3-2.5M17.6 13.2l-4.3-2.5M12 16.5V21M8.5 21h7"/>',
    regalo='<rect x="4" y="10" width="16" height="10" rx="1.5"/><path d="M3 7h18v3H3zM12 7v13M12 7C10 3 6.5 4 7.5 7M12 7c2-4 5.5-3 4.5 0"/>',
    envio='<path d="M2.5 6.5h11v9h-11zM13.5 9.5h4l3 3.2v2.8h-7"/><circle cx="6.5" cy="17" r="1.8"/><circle cx="16.5" cy="17" r="1.8"/>',
    resena='<path d="M12 3.5l2.6 5.3 5.8.8-4.2 4.1 1 5.8L12 16.8l-5.2 2.7 1-5.8L3.6 9.6l5.8-.8z"/>',
    club='<path d="M12 20s-7.5-4.6-7.5-10A4.2 4.2 0 0 1 12 7.6 4.2 4.2 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
    drop='<circle cx="12" cy="12.5" r="7.5"/><path d="M12 8.5v4l2.8 1.8M9.5 2.5h5"/>',
    reserva='<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8.5 3v4M15.5 3v4M9 14.5l2 2 4-4"/>')
HL = [('drops', 'drop', 'uva'), ('el brisa', 'aire', 'mostaza'), ('regalos', 'regalo', 'chicle'), ('envíos', 'envio', 'pileta'), ('reseñas', 'resena', 'mandarina'),
      ('club', 'club', 'pasto'), ('reservas', 'reserva', 'lila')]
HLPH = dict(drops='cinco-en-la-vidriera-v', **{'el brisa': 'brisa-peluqueria-de-cinta-s'}, regalos='combo-regalo-v', **{'envíos': 'correo-aereo-v'}, **{'reseñas': 'cuellito-retrato-con-ruleros-s'},
            club='marca-en-hielo-v', reservas='llaverito-joyero-v')
HLPOS = dict(drops='50% 62%', regalos='50% 40%', club='50% 45%', reservas='35% 50%')


def ico(k):
    return f'<svg class="ic" viewBox="0 0 24 24" aria-hidden="true">{IC[k]}</svg>'


def hc(style, label, icon, col):
    if style == 'flor':      # the flower in the label's colour on cream
        return f'<span class="hc" style="--b:var(--crema)">{flor("hcf", f"var(--{col})")}</span>'
    if style == 'icono':     # a line icon on a flat colour
        return f'<span class="hc" style="{v(col)}">{ico(icon)}</span>'
    if style == 'florico':   # flower on ink, icon inside the flower
        return f'<span class="hc fi" style="--b:var(--tinta);--f:var(--tinta)">{flor("hcf", f"var(--{col})")}{ico(icon)}</span>'
    if style == 'palabra':   # a word on colour
        return f'<span class="hc" style="{v(col)}"><b>{label.split()[-1][:7]}</b></span>'
    if style == 'foto':      # a crop of the campaign photo
        return f'<span class="hc ph-c">{ph(HLPH[label], HLPOS.get(label, "50% 40%"))}</span>'


def hl_set(style):
    return [(lab, hc(style, lab, icn, col)) for lab, icn, col in HL]


# ======================================================================================== Instagram
def plan(posts):
    n = len(posts)
    return '<div class="plan">' + ''.join(f'<div class="gc">{p}<i class="no">{n - k}</i></div>' for k, p in enumerate(posts)) + '</div>'


def feed(posts, hls='florico'):
    return (f'<div class="feed"><div class="col">{phone(ig_profile(posts, hl_set(hls)), "", 330)}<p class="cap">el perfil en el teléfono: se scrollea</p></div>'
            f'<div>{plan(posts)}<p class="cap">el número es el orden de publicación: el 1 sale primero y queda abajo a la derecha</p></div></div>')


def instagram():
    R = '3/4'
    f1 = [t_photo('brisa-peluqueria-de-cinta-s', '55% 50%', ratio=R), t_word('teclas de antes', 'mostaza', R, 'el brisa · $44.900'),
          t_photo('brisita-la-cartera-tiene-viento-s', '50% 50%', ratio=R),
          t_word('entra en la cartera', 'chicle', R, 'el brisita · $19.900', 'mostaza'), t_photo('cuellito-retrato-con-ruleros-s', '50% 40%', ratio=R),
          t_word('manos libres', 'pileta', R, 'el cuellito · $29.900', 'mostaza'),
          t_photo('pinzita-la-esquina-del-monitor-s', '55% 50%', ratio=R), t_word('se engancha', 'pasto', R, 'la pinzita · $29.900', 'mostaza'),
          t_photo('llaverito-bolsito-con-aire-s', '55% 50%', ratio=R),
          t_word('desde $9.900', 'uva', R, 'cinco cositas', 'mostaza'), t_photo('cinco-en-la-vidriera-v', '50% 62%', ratio=R),
          t_word('llegaron las cositas', 'mandarina', R, 'drop 01', 'mostaza')]
    f2 = []
    for pid, (a, b), bg in [('brisa', ('brisa-tenista-abuela-v', 'brisa-cielo-de-mediodia-v'), 'mostaza'), ('brisita', ('brisita-gafas-espejadas-v', 'brisita-pinball-v'), 'chicle'),
                            ('cuellito', ('cuellito-aerobics-lunar-v', 'perlas-y-cuellito-v'), 'pileta'), ('pinzita', ('pinzita-barman-de-dia-v', 'pinzita-en-el-cubertero-v'), 'pasto')]:
        f2 += [t_photo(a, '50% 30%', ratio=R), t_price(pid, bg, R, SHOTS[pid][0], '50% 45%'), t_photo(b, '50% 55%', ratio=R)]
    f3 = []
    for slug in ('cinco-en-el-tablero-h', 'brisa-merienda-en-la-cancha-h', 'pinzita-sombra-portatil-h', 'llaverito-club-de-los-pines-h'):
        f3 += [t_pano(slug, i, 3, R) for i in range(3)]
    f4 = [t_photo(s, pos, ratio=R) for s, pos in [
        ('marca-en-hielo-v', '50% 40%'), ('la-marca-de-los-ruleros-v', '50% 30%'), ('llaverito-joyero-v', '50% 50%'),
        ('brisa-peluqueria-de-cinta-s', '50% 50%'), ('pinzita-barman-de-dia-v', '50% 30%'), ('brisita-fuera-de-menu-v', '50% 55%'),
        ('cuellito-aerobics-lunar-v', '50% 35%'), ('pinzita-desayuno-en-la-pileta-v', '50% 45%'), ('llaverito-peluca-roja-v', '50% 30%'),
        ('brisa-pronostico-en-el-living-v', '50% 40%'), ('perlas-y-cuellito-v', '50% 50%'), ('brisita-pinball-v', '50% 45%')]]
    f5 = [t_word('cositas lindas', 'tinta', R, 'para la casa y la cartera', 'mostaza'), t_photo('cuellito-lila-y-lima-v', '50% 30%', ratio=R),
          t_quote('Me salvó la siesta', 'Marta, Banfield', 'lila', R),
          t_price('llaverito', 'mostaza', R, 'llaverito-y-sorbete-v', '50% 55%'), t_word('el aire más chiquito', 'chicle', R, '', 'mostaza'),
          t_photo('equilibrio-de-tenis-v', '50% 60%', ratio=R),
          t_word('3 cuotas sin interés', 'pasto', R, 'en todo', 'mostaza'), t_logo('crema', R, 'objetos lindos traídos de a tandas'),
          t_word('se corta la luz, ¿y?', 'pileta', R, 'todo va con batería', 'mostaza'),
          t_photo('zapato-en-bandeja-v', '50% 45%', ratio=R), t_quote('Lo llevo colgado en el subte y soy feliz', 'Juli, Caballito', 'papel', R),
          t_word('llegaron', 'mandarina', R, 'drop 01 · cinco cositas', 'mostaza', '24cqw')]
    caps = ['nº 01 · el brisa', 'nº 02 · el brisita', 'nº 03 · el cuellito', 'nº 04 · la pinzita', 'nº 05 · el llaverito', 'nº 06 · los cinco']
    f6 = [t_frame(s, c, 'crema', R, pos) for s, c, pos in [
        ('brisa-servicio-a-la-habitacion-v', caps[0], '50% 50%'), ('brisita-estudio-de-unas-v', caps[1], '50% 50%'), ('cuellito-llamada-absurda-v', caps[2], '50% 35%'),
        ('pinzita-vermut-v', caps[3], '50% 50%'), ('llaverito-tetris-v', caps[4], '50% 50%'), ('cinco-de-gala-v', caps[5], '50% 60%'),
        ('brisa-tablero-gigante-v', 'el brisa en el tablero', '50% 60%'), ('brisita-cielo-lavanda-v', 'el brisita en el cielo', '50% 55%'),
        ('cuellito-fichin-v', 'el cuellito en el fichín', '50% 45%'), ('pinzita-batalla-de-mesa-v', 'la pinzita en la mesa', '50% 50%'),
        ('llaverito-cielo-dorado-v', 'el llaverito al sol', '50% 55%'), ('cinco-en-el-fichin-v', 'los cinco en escena', '50% 60%')]]
    f7 = [t_photo('cinco-en-el-tablero-v', '50% 60%', 'ya están', R, 'mostaza'), t_word('ya están', 'mostaza', R, 'cositaslindas.co', 'chicle'),
          t_price('brisa', 'papel', R, 'brisa-merienda-en-la-cancha-h', '30% 50%'),
          t_drop(1, 'jueves 4', 'mañana a las 10', 'los-cinco-productos-v', 'uva', R, '50% 50%'), t_word('mañana', 'uva', R, '10 h · la tienda abre', 'mostaza'),
          t_sticker('brisita-oficina-al-reves-h', 'pistas', 'mostaza', R, '65% 50%', 'br'),
          t_sticker('cuellito-baile-en-la-fila-v', '¿adivinás?', 'chicle', R, '50% 40%', 'br'), t_word('¿qué será?', 'chicle', R, 'pista 2', 'mostaza'),
          t_sticker('pinzita-paraguas-adentro-v', 'pista 1', 'pileta', R, '50% 50%', 'br'),
          t_word('algo llega el jueves', 'tinta', R, 'activá las notificaciones', 'mostaza'), t_photo('labios-v', '50% 40%', ratio=R), t_logo('mostaza', R, 'llega el jueves 4 de diciembre')]
    paths = [
        (1, 'ajedrez', 'Foto, color, foto: cada cosita con su frase en un cuadro liso. El perfil se lee como una tienda.', f1, 'papel', 'florico'),
        (2, 'una fila por cosita', 'Cada fila es un producto: campaña, precio, detalle. Se publica de a tres, una fila por semana.', f2, 'mostaza', 'icono'),
        (3, 'panorama', 'Cuatro fotos horizontales partidas en tres: cada fila es una escena entera. Se publican las tres juntas.', f3, 'pileta', 'foto'),
        (4, 'solo fotos, por color', 'Nada de texto: las fotos ordenadas por el color del fondo, del amarillo al verde. El más de revista.', f4, 'chicle', 'flor'),
        (5, 'tipográfico', 'Más palabra que foto: frases, precios, reseñas y el logo, para una marca que habla.', f5, 'crema', 'palabra'),
        (6, 'marco crema', 'Todas con el mismo marco y un número: la colección como catálogo de museo.', f6, 'lila', 'florico'),
        (7, 'lanzamiento en doce', 'La semana del lanzamiento, en orden: intriga, pistas, cuenta regresiva y la tienda abierta.', f7, 'uva', 'icono')]
    body = ''.join(path(n, name, why, feed(posts, hls), bg) for n, name, why, posts, bg, hls in paths)
    # carousels
    F = '4/5'
    c1 = [t_word('cinco cositas para el verano', 'mostaza', F, 'deslizá', 'chicle')] + [t_price(k, PCOL[k], F, SHOTS[k][0], '50% 45%') for k in ORDER]
    c2 = [t_word('¿cuál es tu cosita?', 'chicle', F, 'un test en seis', 'mostaza')] + [t_split(s, t, PCOL[k], F, pos, sm) for k, s, t, pos, sm in [
        ('brisa', 'brisa-pronostico-en-el-living-h', 'si el calor te agarra en el living', '60% 40%', 'el brisa · $44.900'),
        ('brisita', 'brisita-oficina-al-reves-h', 'si vivís con la cartera', '70% 50%', 'el brisita · $19.900'),
        ('cuellito', 'cuellito-parada-del-60-h', 'si esperás el colectivo', '50% 35%', 'el cuellito · $29.900'),
        ('pinzita', 'pinzita-sombra-portatil-h', 'si te vas a la plaza', '75% 40%', 'la pinzita · $29.900'),
        ('llaverito', 'llaverito-club-de-los-pines-h', 'si querés aire en el bolsillo', '55% 40%', 'el llaverito · $9.900')]]
    c3 = [t_quote(q, w, bg, F) for q, w, bg in [('Me salvó la siesta', 'Marta, Banfield', 'lila'), ('Lo llevo colgado de la mochila y soy la más feliz del subte', 'Juli, Caballito', 'mostaza'),
                                                  ('Lo compré para mí y terminé regalando dos', 'Caro, Rosario', 'chicle'), ('Silencioso de verdad, lo uso para dormir', 'Nico, Córdoba', 'pileta')]] + [t_logo('tinta', F, '4,9 de 5 · 212 reseñas')]
    c4 = [t_photo(s, pos, tag, F, bg) for s, pos, tag, bg in [('brisa-tenista-abuela-v', '50% 30%', 'la tenista', 'mostaza'), ('pinzita-barman-de-dia-v', '50% 30%', 'el barman de día', 'pasto'),
                                                              ('llaverito-peluca-roja-v', '50% 30%', 'la de la peluca', 'chicle'), ('cuellito-lila-y-lima-v', '50% 30%', 'la del cuellito', 'pileta'),
                                                              ('brisita-gafas-espejadas-v', '50% 30%', 'el de las gafas', 'mostaza')]]
    cars = [('los cinco, con precio', 'Primero la portada, después una por cosita con precio y cuotas.', c1, 'Llegaron las cositas 🌼 Deslizá para ver las cinco, con precio. Link en la bio.'),
            ('el test', '¿Cuál es tu cosita? Cada slide es una situación y su ventilador.', c2, '¿Cuál es la tuya? Contanos en comentarios 👇'),
            ('reseñas', 'Cuatro reseñas reales en colores lisos y cierre con el puntaje.', c3, 'Lo que dicen en casa ★★★★★'),
            ('la campaña', 'Los personajes de la campaña, uno por slide, con su nombre.', c4, 'Cinco personajes y un verano. ¿Con cuál te quedás?')]
    cbody = '<div class="posts">' + ''.join(f'<div class="pc">{ig_post(carousel(sl), cap)}<b>{t}</b><p>{w}</p></div>' for t, w, sl, cap in cars) + '</div>'
    body += path(8, 'carruseles', 'Cuatro carruseles para guardar y compartir. Se pueden pasar con las flechas.', cbody, 'mandarina')
    singles = [(t_sticker('brisa-cielo-de-mediodia-v', 'nuevo nuevito', 'chicle', F, '50% 45%', 'tl'), 'El Brisa en el cielo. Teclas de antes, batería de ahora.'),
               (t_door('flip', 'reservá el reloj flip', 'lila', F), 'Lo próximo lo elegís vos. Reservá gratis para enero, link en la bio.'),
               (t_split('combo-viajero-s', 'el combo viajero', 'pasto', F, '50% 45%', '3 cositas · 10% off'), 'Brisita, Cuellito y Llaverito para irse de viaje.'),
               (t_word('¿cuántos grados hacen donde estás?', 'pileta', F, 'contestá en comentarios', 'mostaza', '14cqw'), 'Una pregunta para que comenten. La respuesta más caliente se lleva un Llaverito.')]
    sbody = '<div class="posts">' + ''.join(f'<div class="pc">{ig_post(m_, cap)}</div>' for m_, cap in singles) + '</div>'
    body += path(9, 'posts sueltos', 'Para el día a día entre carruseles: novedad, reserva, combo y una pregunta.', sbody, 'papel')
    page('instagram-v001.html', 'Cositas Lindas Co. · Instagram, siete feeds', 'Siete caminos de feed de Instagram, carruseles y posts para el lanzamiento.',
         intro('kit de lanzamiento · instagram', 'siete feeds para elegir', 'Cada camino son doce posts en el perfil, como se ven en el teléfono, y el mismo grid grande con el orden de '
               'publicación. Instagram ahora muestra el grid en 3:4: todo está pensado para ese recorte.', ['ajedrez', 'filas', 'panorama', 'color', 'tipográfico', 'marco', 'lanzamiento', 'carruseles'])
         + body)



# ======================================================================================== stories
def lk():
    return f'<span class="sx-lk">{flor("sx-f", "var(--mostaza)")}{LOGO}</span>'


def sx(title='', sub='', bg='mostaza', photo=None, stk='', pos='50% 50%', size=None, top='', art=''):
    """a 9:16 story: lockup under the safe zone, title right under it, photo block or art in the lower part, sticker at the bottom"""
    sz = f';--ts:{size}' if size else ''
    cen = '' if (photo or art or top) else ' sx-c'
    pic = f'<div class="sx-p">{ph(photo, pos)}</div>' if photo else ''
    a = f'<div class="sx-art">{art}</div>' if art else ''
    return (f'<div class="sx{cen}" style="{v(bg)}{sz}">{lk()}{top}' + (f'<h3>{title}</h3>' if title else '') + (f'<p>{sub}</p>' if sub else '')
            + pic + a + stk + '</div>')


def sx_full(photo, pos='50% 50%', stk='', tag=''):
    """photo-led story: the photo fills the frame, the lockup goes bottom centre"""
    t = f'<span class="sx-tag">{tag}</span>' if tag else ''
    return f'<div class="sx sx-full">{ph(photo, pos)}{t}{stk}<span class="sx-lk sx-lkb">{flor("sx-f", "var(--mostaza)")}{LOGO}</span></div>'


def k_link(t='cositaslindas.co'):
    return f'<span class="k-link"><i>↗</i>{t}</span>'


def k_poll(q, a, b, pa=62):
    return (f'<div class="k-poll"><b>{q}</b><span style="--w:{pa}%"><em>{a}</em><i>{pa}%</i></span><span style="--w:{100 - pa}%"><em>{b}</em><i>{100 - pa}%</i></span></div>')


def k_count(t, sub='recordármelo', digits=('06', '14', '33')):
    d = '<i>:</i>'.join(f'<i>{x}</i>' for x in digits)
    return f'<div class="k-cd"><small>{t}</small><div>{d}</div><span>{sub}</span></div>'


def k_q(t, hint='escribí algo…'):
    return f'<div class="k-q"><b>{t}</b><span>{hint}</span></div>'


def k_slider(t, e='🥵'):
    return f'<div class="k-sl"><b>{t}</b><div><i></i><em>{e}</em></div></div>'


def k_quiz(t, opts, ok=1):
    o = ''.join(f'<span class="{"ok" if k == ok else ""}">{x}</span>' for k, x in enumerate(opts))
    return f'<div class="k-qz"><b>{t}</b>{o}</div>'


def k_price(pid):
    p = P[pid]
    return f'<span class="k-pr"><b>{p["name"]}</b><em>{m(p["price"])}</em><small>3 cuotas sin interés</small></span>'


def trio(stories, field='chicle', w=270):
    ph_ = ''.join(phone(story(x, 3, k + 1), '', w) for k, x in enumerate(stories))
    return f'<div class="field" style="--fb:var(--{field})"><div class="trio">{ph_}</div></div>'


def historias():
    T = [
        ('lanzamiento en tres', 'Intriga, foto y tienda abierta. Se suben juntas el jueves a las 10.', [
            sx('algo llega el jueves', 'activá el recordatorio', 'tinta', stk=k_count('drop 01 · jueves 10 h'), size='17cqw'),
            sx_full('cinco-en-la-vidriera-v', '50% 55%', k_link('ver las cinco')),
            sx('ya están', 'cinco cositas desde $9.900', 'mostaza', 'los-cinco-productos-v', k_link('cositaslindas.co'), '50% 45%')], 'pileta', 'papel'),
        ('encuestas', 'Para que contesten: una votación, un quiz y el termómetro. Lo que votan decide el próximo post.', [
            sx('¿cuál te llevás?', '', 'chicle', None, k_poll('¿cuál te llevás?', 'el brisa', 'el brisita'), top=f'<div class="sx-2">{ph("brisa-peluqueria-de-cinta-s", "60% 50%")}{ph("brisita-la-cartera-tiene-viento-s", "50% 40%")}</div>'),
            sx('¿cuántas velocidades tiene la pinzita?', '', 'pileta', 'pinzita-desayuno-en-la-pileta-v', k_quiz('¿cuántas velocidades?', ['2', '4', '6'], 1), '50% 45%', '11cqw'),
            sx('¿cuánto calor hace?', 'mové la carita', 'mostaza', 'cuellito-aerobics-lunar-v', k_slider('¿cuánto calor hace?'), '50% 35%', '13cqw')], 'mostaza', 'chicle'),
        ('producto y precio', 'Una por cosita: foto, nombre, precio y el link directo a comprar.', [
            sx('el brisa', 'teclas de antes, batería de ahora', 'mostaza', 'brisa-tenista-abuela-v', k_price('brisa') + k_link('comprar el brisa'), '50% 35%'),
            sx('la pinzita', 'se engancha donde haga falta', 'pasto', 'pinzita-barman-de-dia-v', k_price('pinzita') + k_link('comprar la pinzita'), '50% 30%'),
            sx('el llaverito', 'el aire más chiquito', 'chicle', 'llaverito-peluca-roja-v', k_price('llaverito') + k_link('comprar el llaverito'), '50% 30%')], 'uva', 'pileta'),
        ('reseñas', 'Capturas de lo que dicen, pasadas en limpio: la reseña grande y la cosita al lado.', [
            sx('“me salvó la siesta”', 'Marta, Banfield · el brisa', 'lila', 'brisa-pronostico-en-el-living-v', k_link('ver reseñas'), '50% 40%', '13cqw'),
            sx('“soy la más feliz del subte”', 'Juli, Caballito · el llaverito', 'mostaza', 'llaverito-bolso-de-marea-v', k_link('ver reseñas'), '50% 45%', '12cqw'),
            sx('“regalé dos”', 'Caro, Rosario · el brisita', 'pileta', 'brisita-fuera-de-menu-v', k_link('ver reseñas'), '50% 50%', '14cqw')], 'chicle', 'lila'),
        ('reservá enero', 'La puerta falsa en historias: dos cositas que todavía no están, reserva sin pagar y una fecha de cierre.', [
            sx('lo próximo lo elegís vos', 'reservá gratis, sin pagar nada', 'uva', stk=k_q('¿qué más querés que traigamos?'), size='15cqw',
               art=f'<div class="sx-duo">{flip_svg()}{mirror_svg()}</div>'),
            sx('reloj flip pastel', '$39.900 estimado · enero', 'lila', stk=k_link('reservar sin pagar'), art=flip_svg(), size='13cqw'),
            sx('espejito ondulado', '$29.900 estimado · enero', 'menta', stk=k_count('las reservas cierran', 'avisame', ('18', '04', '51')) + k_link('reservar sin pagar'), art=mirror_svg(), size='13cqw')], 'mostaza', 'uva'),
        ('la caja', 'Detrás de escena: cómo llega, cómo se arma el regalo, qué preguntan.', [
            sx_full('correo-aereo-v', '50% 50%', k_q('¿a dónde te lo mandamos?', 'tu ciudad')),
            sx('así llega', 'caja, moño y tarjeta escrita a mano', 'chicle', 'combo-regalo-v', k_link('armar un regalo'), '50% 45%'),
            sx('envío gratis', 'desde $50.000, a todo el país', 'pasto', 'equipaje-de-verano-v', k_link('cómo comprar'), '50% 50%')], 'pileta', 'chicle')]
    body = ''.join(path(n + 1, name, why, trio(st, field), bg) for n, (name, why, st, field, bg) in enumerate(T))
    sets = [('flor', 'la flor del logo en el color de cada tema, sobre crema'), ('florico', 'la flor sobre negro con el icono adentro'),
            ('icono', 'un icono de línea sobre color liso'), ('palabra', 'la palabra sola en el color'), ('foto', 'un recorte de la campaña')]
    hl = ''.join(f'<div class="hls"><div class="hls-r">' + ''.join(f'<div class="hl hl-b">{c}<small>{t}</small></div>' for t, c in hl_set(st)) + f'</div><p class="cap">{d}</p></div>'
                 for st, d in sets)
    body += path(len(T) + 1, 'destacadas', 'Cinco juegos de tapas para las historias destacadas, todos dibujados a partir de la flor del logo. Se elige uno y se usa en todas.', hl, 'papel')
    page('historias-v001.html', 'Cositas Lindas Co. · historias y destacadas', 'Seis caminos de historias y cinco juegos de destacadas para el lanzamiento.',
         intro('kit de lanzamiento · historias', 'historias y destacadas', 'Cada camino son tres historias seguidas, en el teléfono, con los stickers de Instagram dibujados donde van. '
               'El logo queda debajo de la zona que tapa Instagram y lo importante, arriba de la de abajo.', ['lanzamiento', 'encuestas', 'precio', 'reseñas', 'reservas', 'la caja', 'destacadas'])
         + body)


# ======================================================================================== ads
def ads():
    F = '4/5'
    A = [
        ('precio grande', 'El precio manda: foto del producto, precio tachado y cuotas. Para gente que ya nos vio.',
         t_price('brisa', 'mostaza', F, 'brisa-peluqueria-de-cinta-s', '55% 50%'),
         sx('el brisa', 'teclas de antes, batería de ahora', 'mostaza', 'brisa-merienda-en-la-cancha-h', k_price('brisa') + k_link('comprar'), '35% 50%'),
         t_price('llaverito', 'chicle', '1/1', 'llaverito-bolsito-con-aire-s', '55% 50%'),
         ('El Brisa: el ventilador de los 80 que se carga por USB-C. $44.900 o 3 cuotas sin interés de $14.967.', 'Teclas de antes, batería de ahora', 'Comprar', 'retargeting: visitaron la tienda 30 días')),
        ('la reseña', 'Una reseña real en grande al lado de la foto. Para frío: confianza antes que precio.',
         t_split('brisa-pronostico-en-el-living-h', '“me salvó la siesta”', 'lila', F, '70% 40%', 'Marta, Banfield · ★★★★★'),
         sx('“lo uso para dormir”', 'Nico, Córdoba · el cuellito', 'lila', 'cuellito-retrato-con-ruleros-s', k_link('ver reseñas'), '50% 40%', '13cqw'),
         t_quote('Lo compré para mí y terminé regalando dos', 'Caro, Rosario', 'mostaza', '1/1'),
         ('4,9 de 5 en 212 reseñas. Ventiladores sin cable, lindos y silenciosos, con 30 días de cambio.', 'Lo que dicen en casa', 'Ver más', 'público frío: 25 a 45, deco y regalos, AMBA')),
        ('se corta la luz', 'El argumento del verano: todo va con batería. Habla del problema, no del producto.',
         t_split('pinzita-sombra-portatil-h', 'se corta la luz y vos tan fresca', 'pileta', F, '78% 40%', 'todo va con batería'),
         sx('¿se cortó la luz?', 'la pinzita sigue hasta 7 horas', 'tinta', 'pinzita-paraguas-adentro-v', k_link('ver las cinco'), '50% 40%', '14cqw'),
         t_word('¿se cortó la luz?', 'tinta', '1/1', 'las cositas siguen', 'mostaza'),
         ('Cuando se corta la luz, las cositas siguen: van con batería y se cargan como el celu. Desde $9.900.', 'Aire sin enchufe', 'Comprar', 'público frío: CABA y GBA, intereses hogar, días de calor')),
        ('el combo', 'Tres cositas, 10% off. Sube el ticket y se entiende en un segundo.',
         t_split('combo-oficina-h', 'tres cositas, 10% off', 'pasto', F, '40% 50%', 'el combo oficina'),
         sx('el combo viajero', 'brisita + cuellito + llaverito', 'pasto', 'combo-viajero-s', k_link('armar el combo'), '50% 45%'),
         t_split('combo-viajero-s', 'combo viajero', 'pasto', '1/1', '50% 40%', '10% off'),
         ('Llevate tres cositas y pagá 10% menos. Brisita, Cuellito y Llaverito: el combo para irse de viaje.', 'Tres cositas, 10% off', 'Comprar', 'compradores parecidos (lookalike 1%)')),
        ('foto de verdad', 'Estilo de foto de cliente: una escena, una frase corta y nada de diseño encima. Es el que mejor anda en Reels.',
         t_photo('cuellito-parada-del-60-h', '50% 35%', 'esperando el 60 sin transpirar', F, 'mostaza'),
         sx_full('cuellito-baile-en-la-fila-v', '50% 40%', k_link('el cuellito'), 'en la fila del banco'),
         t_photo('llaverito-club-de-los-pines-h', '62% 40%', 'la mochila con aire', '1/1', 'chicle'),
         ('Esperando el 60 sin transpirar 🙌 El Cuellito va colgado, no hace ruido y dura todo el día. $29.900.', 'Manos libres, cuello fresco', 'Comprar', 'público frío: 18 a 34, Reels y stories')),
        ('reservá enero', 'La prueba de la puerta falsa con plata: 100 a 200 dólares por cosita, 5 a 7 días. Si el clic pasa el 1% y reserva el 8%, se trae.',
         t_door('flip', 'reservá el reloj flip', 'lila', F),
         sx('espejito ondulado', 'reservá gratis para enero', 'menta', stk=k_link('reservar sin pagar'), art=mirror_svg(), size='13cqw'),
         t_door('mirror', 'reservá el espejito', 'menta', '1/1'),
         ('¿Lo traemos? Reservá gratis el reloj flip pastel para enero. Si llegamos a 60 reservas, abrimos la preventa con 15% off.', 'Reservá sin pagar', 'Registrarte', 'público frío + seguidores, medir clic y reservas'))]
    body = ''
    for n, (name, why, feed_t, st, sq, (txt, ttl, cta, aud)) in enumerate(A, 1):
        cp = (f'<dl class="adc"><dt>texto principal</dt><dd>{txt}</dd><dt>título</dt><dd>{ttl}</dd><dt>botón</dt><dd>{cta}</dd><dt>público</dt><dd>{aud}</dd></dl>')
        b = (f'<div class="adw"><div class="pc"><span class="mn">feed 4:5</span>{ig_post(feed_t, txt, True, cta)}</div>'
             f'<div class="pc col"><span class="mn">historia 9:16</span>{phone(story(st, 1, 1, time="Publicidad"), "", 260)}</div>'
             f'<div class="pc"><span class="mn">cuadrado 1:1</span>{ig_post(sq, txt, True, cta)}{cp}</div></div>')
        body += path(n, name, why, b, ['papel', 'mostaza', 'pileta', 'pasto', 'chicle', 'uva'][n - 1])
    page('ads-v001.html', 'Cositas Lindas Co. · anuncios, seis caminos', 'Seis caminos de anuncios para Meta: feed, historia y cuadrado, con el texto de cada uno.',
         intro('kit de lanzamiento · ads', 'seis anuncios', 'Cada camino viene en feed 4:5, historia 9:16 y cuadrado 1:1, con el texto, el título, el botón y a quién se le muestra. '
               'En Argentina el clic sale cerca de USD 0,90: con 100 a 250 dólares por camino ya se sabe cuál funciona.', ['precio', 'reseña', 'sin luz', 'combo', 'foto real', 'reservas'])
         + body)


# ======================================================================================== web headers (design only)
def wh():
    a = ''.join(f'<span>{t}</span>{flor("wh-af", f"var(--{c})")}' for t, c in [('Primera tanda · cinco cositas', 'chicle'), ('Desde $9.900', 'pileta'), ('3 cuotas sin interés', 'pasto'),
                                                                              ('Envío gratis desde $50.000', 'mandarina')] * 2)
    return (f'<div class="wh-a">{a}</div><div class="wh-h"><b>{LOGO}</b><nav><span>Tienda</span><span>El Brisa</span><span>Combos</span><span>Para regalar</span><span>Ayuda</span></nav>'
            f'<span class="wh-c">Carrito <i>0</i></span></div>')


def btns(a='Ver las cinco', b='Para regalar'):
    return f'<div class="hx-b"><span class="hb1">{a}</span><span class="hb2">{b}</span></div>'


def pay():
    return '<div class="hx-p"><span class="q">3 cuotas sin interés</span><span class="t"><b>10% off</b> por transferencia</span></div>'


def hero(kind):
    if kind == 'tarjeta':
        return (f'<div class="hx hx1">{ph("pinzita-sombra-portatil-h", "62% 40%")}<div class="hx-card"><span class="mn">drop 01 · primera tanda</span>'
                f'<h2>llegaron las cositas</h2><p>Cinco ventiladores sin cable para la casa, la cartera y el cuello.</p><div class="hx-pr"><em>desde $9.900</em><s>$12.900</s><i>23% off</i></div>{pay()}{btns()}</div></div>')
    if kind == 'partido':
        return (f'<div class="hx hx2"><div class="hx-pan" style="{v("mostaza")}"><span class="mn">el brisa · nuevo</span><h2>teclas de antes, batería de ahora</h2>'
                f'<div class="hx-pr"><em>$44.900</em><s>$54.900</s><i>18% off</i></div>{pay()}{btns("Comprar el Brisa", "Ver las cinco")}</div>'
                f'<div class="hx-ph">{ph("brisa-merienda-en-la-cancha-h", "50% 50%")}</div></div>')
    if kind == 'triptico':
        cols = ''.join(f'<div class="hx-ph">{ph(s, pos)}<span class="tg" style="{v(c)}">{t}</span></div>' for s, pos, t, c in [
            ('brisita-fuera-de-menu-v', '50% 55%', 'el brisita · $19.900', 'chicle'), ('cuellito-aerobics-lunar-v', '50% 35%', 'el cuellito · $29.900', 'pileta'),
            ('pinzita-desayuno-en-la-pileta-v', '50% 45%', 'la pinzita · $29.900', 'pasto')])
        return (f'<div class="hx hx3"><div class="hx-pan" style="{v("chicle")}"><span class="mn">verano 2027</span><h2>aire para llevar</h2>'
                f'<p>Tres maneras de no transpirar: en la mano, en el cuello o enganchado.</p>{btns()}</div>{cols}</div>')
    if kind == 'gigante':
        cards = ''.join(f'<div class="hx-pc"><div class="hx-ph">{ph(SHOTS[k][0], "50% 45%")}</div><b>{P[k]["name"]}</b><em>{m(P[k]["price"])}</em></div>' for k in ORDER)
        return (f'<div class="hx hx4"><h2>cositas<br>lindas</h2><p class="hx-l">cinco ventiladores sin cable · desde $9.900 · 3 cuotas sin interés</p><div class="hx-row">{cards}</div></div>')
    if kind == 'reserva':
        return (f'<div class="hx hx5"><div class="hx-pan" style="{v("uva")}"><span class="mn">drop 02 · enero</span><h2>lo próximo lo elegís vos</h2>'
                f'<p>Reservá gratis el reloj flip o el espejito. Si llegamos a 60 reservas, los traemos.</p>'
                f'<div class="hx-cd"><span><b>18</b>días</span><span><b>04</b>horas</span><span><b>51</b>min</span></div>{btns("Reservar sin pagar", "Cómo funciona")}</div>'
                f'<div class="hx-art" style="{v("lila")}">{flip_svg()}<small>ilustración · fotos reales con las muestras</small></div>'
                f'<div class="hx-art" style="{v("menta")}">{mirror_svg()}<small>ilustración · fotos reales con las muestras</small></div></div>')
    if kind == 'slider':
        sl = []
        for slug, pos, kick, title, price, bg in [('llaverito-club-de-los-pines-h', '58% 40%', 'el llaverito', 'el aire más chiquito', '$9.900', 'lila'),
                                                  ('cuellito-parada-del-60-h', '45% 35%', 'el cuellito', 'manos libres, cuello fresco', '$29.900', 'crema'),
                                                  ('brisita-oficina-al-reves-h', '70% 50%', 'el brisita', 'entra en la cartera', '$19.900', 'mostaza')]:
            sl.append(f'<div class="hx hx1 hx6">{ph(slug, pos)}<div class="hx-card" style="{v(bg)}"><span class="mn">{kick}</span><h2>{title}</h2>'
                      f'<div class="hx-pr"><em>{price}</em></div>{btns("Comprar", "Ver las cinco")}</div></div>')
        return carousel(sl, '16/7')


def m_hero(slug, pos, kicker, title, line, price, bg='mostaza', btn='Ver las cinco'):
    return (f'<div class="mh"><div class="mh-h"><b>{LOGO}</b><span class="wh-c"><i>0</i></span><span class="mh-bg"><i></i><i></i></span></div>'
            f'<div class="mh-ph">{ph(slug, pos)}</div><div class="mh-t" style="{v(bg)}"><span class="mn">{kicker}</span><h2>{title}</h2><p>{line}</p>'
            f'<div class="hx-pr"><em>{price}</em></div><div class="hx-p"><span class="q">3 cuotas sin interés</span></div><span class="hb1">{btn}</span></div></div>')


def headers():
    H = [('tarjeta', 'foto y tarjeta', 'La foto de campaña a todo lo ancho y una tarjeta crema con el precio sobre el cielo libre, nunca sobre la cara.',
          m_hero('pinzita-sombra-portatil-h', '78% 40%', 'drop 01', 'llegaron las cositas', 'Cinco ventiladores sin cable.', 'desde $9.900', 'crema'), 'papel'),
         ('partido', 'panel partido', 'Mitad color con el precio, mitad foto. Es el más vendedor: el precio se ve antes que nada.',
          m_hero('brisa-merienda-en-la-cancha-h', '62% 50%', 'el brisa', 'teclas de antes, batería de ahora', 'Se carga por USB-C.', '$44.900', 'mostaza', 'Comprar'), 'mostaza'),
         ('triptico', 'tríptico', 'Tres fotos verticales, tres cositas, y el texto en la primera columna.',
          m_hero('cuellito-aerobics-lunar-v', '50% 35%', 'verano 2027', 'aire para llevar', 'En la mano, en el cuello o enganchado.', 'desde $19.900', 'chicle'), 'chicle'),
         ('gigante', 'palabra gigante', 'El nombre enorme y los cinco con precio debajo: la tienda entera en la primera pantalla.',
          m_hero('cinco-en-la-vidriera-v', '50% 60%', 'cinco cositas', 'cositas lindas', 'Ventiladores sin cable.', 'desde $9.900', 'pileta'), 'crema'),
         ('reserva', 'drop 02, reservas', 'El header para la puerta falsa: cuenta regresiva, las dos ilustraciones y un solo botón.',
          m_hero('llaverito-joyero-v', '50% 50%', 'drop 02 · enero', 'lo próximo lo elegís vos', 'Reservá gratis el reloj flip o el espejito.', 'sin pagar', 'uva', 'Reservar'), 'uva'),
         ('slider', 'slider de drops', 'Tres héroes que pasan solos cada 5 segundos, con flechas. Cada uno con su tarjeta de color.',
          m_hero('llaverito-club-de-los-pines-h', '58% 40%', 'el llaverito', 'el aire más chiquito', 'Se engancha en la mochila.', '$9.900', 'lila', 'Comprar'), 'pileta')]
    body = ''
    for n, (k, name, why, mob, bg) in enumerate(H, 1):
        b = (f'<div class="hw"><div>{browser(wh() + hero(k), "cositaslindas.co")}<p class="cap">compu · 1440 px</p></div>'
             f'<div class="col">{phone(mob, "ph-web", 260)}<p class="cap">teléfono · 390 px</p></div></div>')
        body += path(n, name, why, b, bg)
    page('headers-v001.html', 'Cositas Lindas Co. · headers para la web', 'Seis direcciones de header para la tienda, en compu y teléfono. Solo diseño.',
         intro('kit de lanzamiento · web', 'seis headers', 'Cómo se vería el principio de la tienda con las fotos nuevas, en compu y en teléfono, con la barra de avisos y el menú de hoy. '
               'Es solo diseño: cuando elijas uno, se arma en la web.', ['foto y tarjeta', 'panel partido', 'tríptico', 'palabra gigante', 'reservas', 'slider']) + body,
         extra_js='<script>document.querySelectorAll(".hw .car").forEach(function(c){setInterval(function(){c.querySelector(".car-n").click()},5000)});</script>')



# ======================================================================================== fake doors (real shop pages, nothing is charged)
# Google Form that receives the reservations: 'action' is .../formResponse, the rest are its entry ids (entry.123…). Empty = only saved in the browser.
GFORM = dict(action='https://docs.google.com/forms/d/e/1FAIpQLSdaAr9criVrgflDzybvUqlFm0lQfwe0L3On1kMeWy5gIWcJAA/formResponse',
             producto='entry.1917022286', color='entry.1179647909', nombre='entry.1520944464', wa='entry.1316165595')
RES = {
    'flip': dict(file='reservar-reloj-flip.html', name='el reloj flip', short='reloj flip', kind='Reloj flip pastel de mesa', price=39900,
                 line='las horas pasan como en los 70', intro='Un reloj de escritorio con tarjetas que se dan vuelta cada minuto, en colores pastel. '
                 'Va a pila o por USB, sin enchufe, y hace ese clac suave que se escucha de lejos.',
                 colors=[('lila', 'Lila', '#C9B3E2'), ('menta', 'Menta', '#BFE3CF'), ('manteca', 'Manteca', '#F4DE9B')], bg='uva', art='lila',
                 facts=[('Tamaño', 'Unos 12 × 9 × 9 cm'), ('Funciona', 'A pila o por USB'), ('Colores', 'Lila, menta y manteca'), ('Llega', 'Enero 2027, si se llena'),
                        ('Precio estimado', '$39.900'), ('Preventa', '15% menos para quien reservó')],
                 other='espejo'),
    'espejo': dict(file='reservar-espejito.html', name='el espejito', short='espejito ondulado', kind='Espejito ondulado de mesa', price=29900,
                   line='el tocador con onda', intro='Un espejo de mesa con el borde ondulado, para el tocador, el escritorio o la mesa de luz. '
                   'En Mercado Libre solo hay ondulados de cuerpo entero: este es chiquito y entra en cualquier lado.',
                   colors=[('chicle', 'Rosa', '#EA7FA8'), ('cielo', 'Cielo', '#BFE0F2'), ('manteca', 'Manteca', '#F4DE9B')], bg='chicle', art='menta',
                   facts=[('Tamaño', 'Unos 22 × 16 cm'), ('Base', 'Se para solo en la mesa'), ('Colores', 'Rosa, cielo y manteca'), ('Llega', 'Enero 2027, si se llena'),
                          ('Precio estimado', '$29.900'), ('Preventa', '15% menos para quien reservó')],
                   other='flip')}


def reserva(key):
    r = RES[key]
    o = RES[r['other']]
    art = flip_svg(body='rb') if key == 'flip' else mirror_svg(frame='rb', glass='lila')
    sw = ''.join(f'<label class="rv-sw"><input type="radio" name="color" value="{n}"{" checked" if k == 0 else ""} data-c="{hx}"><i style="background:{hx}"></i>{n}</label>'
                 for k, (_, n, hx) in enumerate(r['colors']))
    facts = ''.join(f'<div><span class="mono">{a}</span><b>{b}</b></div>' for a, b in r['facts'])
    steps = ''.join(f'<li><i>{k + 1}</i><b>{a}</b><p>{b}</p></li>' for k, (a, b) in enumerate([
        ('Reservás', 'Dejás tu nombre, tu WhatsApp y el color. No pagás nada y no te compromete a comprar.'),
        ('Contamos', f'Si llegamos a 60 reservas antes del 20 de diciembre, encargamos {r["name"]} a la fábrica.'),
        ('Te escribimos primero', 'Te mandamos el precio final de preventa, 15% menos, y tenés 72 horas para decidir.'),
        ('Llega en enero', 'Lo despachamos a todo el país, con envío gratis desde $50.000 y cambios por 30 días.')]))
    faq = ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in [
        ('¿Tengo que pagar algo para reservar?', 'No. Reservar es gratis y no te obliga a comprar. Solo nos sirve para saber cuántos traer.'),
        ('¿Qué pasa si no llegan a 60 reservas?', 'Te escribimos igual para contarte, y no lo traemos en esta tanda. No perdés nada.'),
        ('¿Cuándo llegaría?', 'Si se llena antes del 20 de diciembre, en la segunda mitad de enero. Te avisamos la fecha exacta al abrir la preventa.'),
        ('¿Puedo cambiar el color después?', 'Sí. Cuando abramos la preventa elegís de nuevo el color, o te bajás si ya no lo querés.')])
    body = (ann() + header() +
            f'<main class="rv" style="--rb:var(--{r["colors"][0][0]})">'
            f'<section class="rv-hero"><div class="rv-art" style="--b:var(--{r["art"]})"><span class="rv-chip">drop 02 · enero</span>{art}'
            f'<small class="mono">ilustración · las fotos reales llegan con las muestras</small></div>'
            f'<div class="rv-box"><span class="mono">{r["kind"]}</span><h1>reservá {r["name"]}</h1><p class="rv-l">{r["line"]}</p><p>{r["intro"]}</p>'
            f'<div class="rv-pr"><span><small class="mono">precio estimado</small><b>{money(r["price"])}</b></span><span><small class="mono">preventa para quien reserva</small>'
            f'<b>{money(round(r["price"] * .85 / 100) * 100)}</b></span></div>'
            f'<form class="rv-f" data-k="{key}" data-nm="{r["short"]}"><fieldset><legend class="mono">color</legend><div class="rv-sws">{sw}</div></fieldset>'
            f'<label class="rv-in"><span class="mono">tu nombre</span><input name="nombre" required autocomplete="given-name" placeholder="Cómo te llamás"></label>'
            f'<label class="rv-in"><span class="mono">tu whatsapp</span><input name="wa" required inputmode="tel" autocomplete="tel" placeholder="11 2345 6789"></label>'
            f'<button class="btn" type="submit">Reservar sin pagar</button><p class="rv-n">Gratis y sin compromiso. Te escribimos solo por esta reserva.</p></form>'
            f'<div class="rv-ok" hidden><b>¡listo!</b><p></p><a class="btn" href="index.html">Ver las cositas</a></div></div></section>'
            f'<section class="rv-steps"><h2>cómo funciona</h2><ol>{steps}</ol></section>'
            f'<section class="rv-facts"><h2>lo que sabemos</h2><div class="g">{facts}</div></section>'
            f'<section class="faq rv-faq"><h2>preguntas</h2><div>{faq}</div></section>'
            f'<section class="rv-next" style="--b:var(--{o["bg"]})"><span class="mono">también en el drop 02</span><h2>{o["name"]}</h2><p>{o["line"]}</p>'
            f'<a class="btn" href="{o["file"]}">Reservar {o["name"]}</a></section></main>' + foot())
    gf = json.dumps(GFORM if GFORM.get('action') else None)
    js = ('<script>(function(){var G=' + gf + ',f=document.querySelector(".rv-f"),m=document.querySelector(".rv"),b=f.querySelector("button");'
          'f.addEventListener("change",function(e){if(e.target.name==="color")m.style.setProperty("--rb",e.target.dataset.c);});'
          'function done(r){var ok=document.querySelector(".rv-ok");ok.querySelector("p").textContent="Reservaste el "+f.dataset.nm+" en "+r.c.toLowerCase()+", "+r.n+". Te escribimos por WhatsApp cuando abramos la preventa.";f.hidden=true;ok.hidden=false;}'
          'f.addEventListener("submit",function(e){e.preventDefault();var d=new FormData(f),r={k:f.dataset.nm,c:d.get("color"),n:d.get("nombre"),w:d.get("wa"),t:Date.now()};'
          'try{var a=JSON.parse(localStorage.getItem("clc-reservas")||"[]");a.push({k:r.k,c:r.c,n:r.n,t:r.t});localStorage.setItem("clc-reservas",JSON.stringify(a));}catch(x){}'
          'if(!G){done(r);return;}b.disabled=true;b.textContent="Reservando…";var q=new URLSearchParams();q.append(G.producto,r.k);q.append(G.color,r.c);q.append(G.nombre,r.n);q.append(G.wa,r.w);'
          'fetch(G.action,{method:"POST",mode:"no-cors",body:q}).then(function(){done(r)}).catch(function(){b.disabled=false;b.textContent="Reservar sin pagar";'
          'f.querySelector(".rv-n").textContent="No pudimos guardar la reserva. Probá de nuevo o escribinos por WhatsApp.";});});})();</script>')
    h = head(f'Reservá {r["name"]} · Cositas Lindas Co.', f'{r["kind"]} para enero. Reservá gratis, sin pagar: si llegamos a 60 reservas, lo traemos.', 'og/estudio-v3.jpg?v=1',
             f'Cositas Lindas Co.: reservá {r["name"]}')
    h = h.replace('</head>', '<link rel="stylesheet" href="site/reserva.css?v=2"></head>')
    write(r['file'], h + body + tail(extra=js))


if __name__ == '__main__':
    reserva('flip')
    reserva('espejo')
    newsletter()
    instagram()
    historias()
    ads()
    headers()
