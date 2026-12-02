"""INU by ikon · web animada, versions 2+ (2026-12-01). One story site, several covers.
Shared: web/anim.css + web/anim.js (GSAP). Each version = a hero + the same story blocks with its own palette and copy.
Run: python3 brands/inu-by-ikon/g4/build_web.py"""
import html, json, os, re
HERE = os.path.dirname(os.path.abspath(__file__)); BRAND = os.path.dirname(HERE)
VBG = json.load(open(os.path.join(BRAND, 'videos', 'bg.json')))
CBG = json.load(open(os.path.join(BRAND, 'cutouts', 'bg.json')))  # each cut-out's own photo colour


def ink_on(c):
    r, g, b = (int(c[i:i + 2], 16) for i in (1, 3, 5))
    return '#111111' if (r * 299 + g * 587 + b * 114) / 1000 > 150 else '#FBEAD0'
esc = lambda s: html.escape(s, quote=True)


def _S():
    """the inner pages builder (imported late: it imports this module)"""
    import build_web_shop
    return build_web_shop


def cta_href(t):
    """hero buttons go where their words say"""
    return {'Ver correas': 'web-tienda.html#sogas', 'Armá tu kit': 'web-tienda.html#kits', 'Comprar ahora': 'web-tienda.html', 'Ver arneses': 'web-producto-arnes-soga.html', 'Ver el kit': 'web-producto-kit-correa-collar.html'}.get(t, '#linea')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bagel+Fat+One&family=Instrument+Serif:ital@0;1&family=Jost:wght@500;800&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">')
LK = '<span class="lk" aria-label="INU by ikon"><span class="inu">INU</span><span class="lk-by"><span class="by">BY</span><span class="ik" role="img" aria-label="ikon"></span></span></span>'


def wall(clip):
    return f"background:url('plates/{clip}-h.png') 0 0/100% 100% no-repeat,{VBG[clip]['edge_side']}"


def vw(clip, auto=True):
    a = ' autoplay' if auto else ''
    return (f'<div class="vw"><video src="videos/anim-{clip}.mp4?v=2" poster="fotos-v3/_thumbs/poster-anim-{clip}.jpg?v=2" muted loop playsinline{a} preload="metadata"></video></div>')


def barcut(c):
    """the studio clips carry black bars at the top and bottom: make the video taller than its box so the bars fall outside"""
    v = VBG.get(c)
    if not v or not (v['top'] or v['bot']):
        return ''
    bar = (max(v['top'], v['bot']) + 6) / v['h']
    e = bar / (1 - 2 * bar) * 100
    return f'top:{-e:.2f}%;height:{100 + 2 * e:.2f}%'


def sentences(t):
    """closing lines: each sentence on its own line, so no word is left alone at the bottom (owner 2026-12-02)"""
    parts = [x for x in t.replace('. ', '.\n').split('\n') if x]
    return '<br>'.join(esc(x) for x in parts)


def lines(ls):
    return ''.join(f'<span class="ln">{esc(l)}</span>' for l in ls)


def subl(t):
    """hero line: on phones it breaks after its first comma or colon, so it reads as two centred lines"""
    for sep in ('. ', ', ', ': '):
        parts = t.split(sep)
        for n in range(1, len(parts)):  # first cut of this kind that leaves more than one word before it
            a, b = sep.join(parts[:n]), sep.join(parts[n:])
            if len(a.split()) > 1:
                return f'{esc(a)}{sep.strip()}<br class="mbr"> {esc(b)}'
    return esc(t)


def hero(h):
    k = h['kind']; f = h.get('font', 'anton'); fg = h['fg']
    foot = f'<div class="foot{" up" if h.get("up") else ""}"><p>{subl(h.get("sub", ""))}</p><a class="btn" href="{cta_href(h["cta"])}">{esc(h["cta"])}</a></div>'
    if k == 'clip':
        c = h['clip']
        sc = f' style="height:{h["scale"] * 100:.0f}%"' if h.get('scale') else ''
        clipdiv = vw(c).replace('<div class="vw">', '<div class="vw"' + sc + '>', 1)
        if h.get('box'):  # same layout, the clip inside a rounded box on a flat colour
            return (f'<section class="hero cbox" style="--bg:{h["bg"]};--fg:{fg}">{vw(c)}'
                    f'<h1 class="t2 {f} split">{lines(h["title"])}</h1>{foot}</section>')
        return (f'<section class="hero{" mstack" if h.get("mstack") else ""}{" mlow" if h.get("mlow") else ""}" style="--bg:{VBG[c]["edge_side"]};--fg:{fg};{h.get("mvars", "")}"><div class="wall" style="{wall(c)}">{clipdiv}</div>'
                f'<h1 class="t2 {f} split">{lines(h["title"])}</h1>{foot}</section>')
    if k == 'pslider':  # v5: studio photo + a panel of its own colour; photo, title, line and button change together, no hint
        sl = ''
        for i, (img, ttl, sub, cta, bg, fg2, pos) in enumerate(h['slides']):
            tag = 'h1' if i == 0 else 'h2'
            sl += (f'<div class="ps{" on" if i == 0 else ""}" style="--bg:{bg};--fg:{fg2}"><div class="tx"><{tag} class="anton">{lines(ttl)}</{tag}>'
                   f'<p>{subl(sub)}</p><a class="btn" style="background:{fg2};color:{bg}" href="{cta_href(cta)}">{esc(cta)}</a></div>'
                   f'<div class="ph"><img src="images/_thumbs/{img}.jpg" alt="" style="object-position:{pos}"{"" if i == 0 else " loading=lazy"}></div></div>')
        bars = ''.join(f'<button type="button" aria-label="Portada {i + 1}"{" class=on" if i == 0 else ""}><b></b></button>' for i in range(len(h['slides'])))
        return f'<section class="hero pslider">{sl}<div class="pbars">{bars}</div></section>'
    if k == 'slider':
        sl = ''
        for i, (c, t, col, ff) in enumerate(h['slides']):
            sl += (f'<div class="slide{" on" if i == 0 else ""}" style="{wall(c)}">{vw(c, i == 0)}'
                   f'<h2 class="t2 {ff}" style="color:{col}">{lines(t)}</h2></div>')
        dots = '<i><b></b></i>' * len(h['slides'])
        return (f'<section class="hero slider" style="--fg:{fg};--bg:#111" aria-label="Portadas: clic para pasar">{sl}<div class="dots">{dots}</div>'
                f'<span class="hint">Clic para pasar</span><div class="foot" style="bottom:10vh;color:#FBEAD0"><a class="btn" style="background:#FBEAD0;color:#111" href="{cta_href(h["cta"])}">{esc(h["cta"])}</a></div></section>')
    if k == 'bleed':
        m = (f'<video class="media" src="{h["video"]}" poster="{h["poster"]}" muted loop playsinline autoplay preload="metadata" style="object-position:{h.get("pos", "50% 50%")}"></video>'
             if h.get('video') else '' if h.get('seq') else f'<img class="media" src="{h["img"]}" alt="" style="object-position:{h.get("pos", "50% 50%")}">')
        if h.get('seq'):  # a sequence of full-width clips that cross-fade behind the same title
            m = ''.join('<video class="media seq' + (' on' if i == 0 else '') + '" src="videos/anim-' + c + '.mp4?v=2" poster="fotos-v3/_thumbs/poster-anim-' + c + '.jpg?v=2" muted loop playsinline'
                        + (' autoplay' if i == 0 else '') + ' preload="metadata" style="object-position:' + pos + ';' + barcut(c) + '"></video>' for i, (c, pos) in enumerate(h['seq']))
        dim = f'<div style="position:absolute;inset:0;background:rgba(0,0,0,{h.get("dim", 0)})"></div>' if h.get('dim') else ''
        lay = h.get('lay', '')
        btn = f'<a class="btn" style="background:{h.get("btn", fg)};color:{h.get("btnfg", "#111")}" href="{cta_href(h["cta"])}">{esc(h["cta"])}</a>'
        if 'mid' in lay.split() or 'left' in lay.split():  # one block: title, line and button together (centred in the frame, or bottom left)
            return (f'<section class="hero bleed {lay}" style="--bg:#111;--fg:{fg}">{m}{dim}<div class="box"><h1 class="tb {f} split">{lines(h["title"])}</h1>'
                    f'<p>{subl(h["sub"])}</p>{btn}</div></section>')
        return (f'<section class="hero bleed {lay}" style="--bg:#111;--fg:{fg}">{m}{dim}<h1 class="tb {f} split {h.get("at", "")}">{lines(h["title"])}</h1>'
                f'<div class="foot"><p>{subl(h["sub"])}</p>{btn}</div></section>')
    if k == 'splitp':
        m = (f'<video src="{h["video"]}" poster="{h.get("poster", "")}" muted loop playsinline autoplay preload="metadata" style="object-position:{h.get("pos", "50% 50%")}"></video>'
             if h.get('video') else f'<img src="{h["img"]}" alt="" style="object-position:{h.get("pos", "50% 50%")};transform:scale({h.get("zoom", 1)});transform-origin:{h.get("origin", "50% 100%")}">')
        return (f'<section class="hero splitp mtop" style="--bg:{h["bg"]};--fg:{fg};--pw:{h.get("pw", "46vw")}"><div class="panel"><h1 class="{f} split">{lines(h["title"])}</h1>'
                f'<p>{subl(h["sub"])}</p><a class="btn" href="{cta_href(h["cta"])}">{esc(h["cta"])}</a></div><div class="ph">{m}</div></section>')
    if k == 'box':  # flat colour, the clip inside a rounded box on the right, text on the left
        c = h['clip']
        return (f'<section class="hero boxh" style="--bg:{h["bg"]};--fg:{fg}"><div class="tx"><h1 class="{f} split">{lines(h["title"])}</h1>'
                f'<p>{subl(h["sub"])}</p><a class="btn" href="{cta_href(h["cta"])}">{esc(h["cta"])}</a></div>'
                f'<div class="bx"><video src="videos/anim-{c}.mp4?v=2" poster="fotos-v3/_thumbs/poster-anim-{c}.jpg?v=2" muted loop playsinline autoplay preload="metadata"></video></div></section>')
    raise ValueError(k)


# hue shift of the green collar cut-out to show a collar in each colour (approximation until each colour is photographed)
TINT = {'Rosa chicle': 'hue-rotate(230deg) saturate(1.5)', 'Cobalto': 'hue-rotate(125deg) saturate(1.6) brightness(.8)', 'Lima': 'hue-rotate(-28deg) saturate(1.6) brightness(1.25)',
        'Ciruela': 'hue-rotate(225deg) saturate(1.1) brightness(.5)', 'Cielo': 'hue-rotate(95deg) saturate(1.3) brightness(1.3)', 'Manteca': 'hue-rotate(-52deg) saturate(1.5) brightness(1.5)',
        'Mandarina': 'hue-rotate(-78deg) saturate(2) brightness(1.15)', 'Esmeralda': 'hue-rotate(45deg) saturate(1.6) brightness(.9)', 'Lila': 'hue-rotate(170deg) saturate(.8) brightness(1.4)',
        'Rojo': 'hue-rotate(-105deg) saturate(2.2) brightness(.95)'}
# the same for the blue leash cut-out, so some versions show leashes (the first thing INU sells)
TINT_L = {'Rosa chicle': 'hue-rotate(105deg) saturate(1.3) brightness(1.25)', 'Cobalto': 'none', 'Lima': 'hue-rotate(-155deg) saturate(1.2) brightness(1.9)',
          'Ciruela': 'hue-rotate(100deg) saturate(.9) brightness(.6)', 'Cielo': 'hue-rotate(-28deg) saturate(.9) brightness(1.9)', 'Manteca': 'hue-rotate(-180deg) saturate(1.1) brightness(2.2)',
          'Mandarina': 'hue-rotate(-205deg) saturate(1.6) brightness(1.7)', 'Esmeralda': 'hue-rotate(-75deg) saturate(1.2) brightness(1.2)', 'Lila': 'hue-rotate(45deg) saturate(.7) brightness(1.9)',
          'Rojo': 'hue-rotate(130deg) saturate(1.7) brightness(1.2)'}
def _cslug(n):
    return re.sub(r'[^a-z]+', '-', n.lower()).strip('-')


def leash_item(n):
    """real photo for each colour (images/colores, cropped from the product shoots): (img, label, href, price).
    There is no lime leash photographed yet, so lima shows the real lime collar and says so."""
    if n == 'Lima':
        return 'images/colores/correa-lima.jpg', 'Collar lima', 'web-producto-collar-trenzado.html?c=Lima', '$24.000'
    return f'images/colores/correa-{_cslug(n)}.jpg', f'Correa {n.lower()}', f'web-producto-correa-soga.html?c={n}', '$54.000'


def collar_item(n):
    return f'images/colores/collar-{_cslug(n)}.jpg', f'Collar {n.lower()}', f'web-producto-collar-trenzado.html?c={n}', '$24.000'


PRODUCTS = [('Correa de soga 1,8 m', 'Soga de escalada trenzada', '$54.000', 'images/_thumbs/42-product-coil-butter.jpg', 'Más vendida', ['#07399C', '#FF3EA5', '#D7F264', '#E1001A']),
            ('Collar trenzado', 'Hebilla de metal', '$24.000', 'images/_thumbs/44-product-collar-macro.jpg', '', ['#0E9F57', '#FF3EA5', '#07399C', '#C3A6E6']),
            ('Correa manos libres', 'Cruzada al pecho', '$55.000', 'images/_thumbs/46-product-crossbody-hook.jpg', '', ['#FF3EA5', '#07399C', '#D7F264']),
            ('Arnés de soga', 'Del XS al XL', '$48.000', 'images/_thumbs/48-product-harness-basenji.jpg', 'Nuevo', ['#0E9F57', '#FC6A21', '#07399C']),
            ('Kit correa + collar', 'En caja de regalo', '$74.900', 'images/_thumbs/50-product-gift-box.jpg', 'Regalo', ['#0E9F57', '#FF3EA5', '#07399C']),
            ('Chapita grabada', 'Con su nombre y tu teléfono', '$15.000', 'fotos-v3/_thumbs/57-tag-metal-inu.jpg', '', ['#C9C9C9', '#C8A24A']),
            ('Set completo', 'Correa, collar, arnés y bolsita', '$119.000', 'images/_thumbs/43-product-set-grid.jpg', '', ['#FC6A21', '#0E9F57', '#07399C']),
            ('Juguete de soga', 'Nudo para tironear', '$12.000', 'fotos-v3/_thumbs/71-soga-juguete.jpg', '', ['#FED968', '#FF3EA5'])]
COLORS = [('Rosa chicle', '#FF3EA5', '#FBEAD0'), ('Cobalto', '#07399C', '#FBEAD0'), ('Lima', '#D7F264', '#111'), ('Ciruela', '#4A1332', '#FBEAD0'), ('Cielo', '#70D0F8', '#111'),
          ('Manteca', '#FED968', '#111'), ('Mandarina', '#FC6A21', '#FBEAD0'), ('Esmeralda', '#0E9F57', '#FBEAD0'), ('Lila', '#C3A6E6', '#111'), ('Rojo', '#E1001A', '#FBEAD0')]
STUDIO = ['17-poodle-sky', '63-sheepdog-stack-pink', '31-dalmatian-jump-cobalt', '69-basset-ears-sky', '65-corgi-behind-pink', '66-saint-bernard-hat-cobalt',
          '38-rescue-shake-butter', '74-dachshund-speed-sky', '82-xolo-red', '15-greyhound-lilac']
SKY = ['01-cielo-borzoi', '02-cielo-salchicha-arriba', '09-cielo-basset-orejas', '10-cielo-bullterrier-muro', '14-cielo-samoyedo-nubes', '15-cielo-weimaraner-pelota',
       '48-cielo-story-salto', '66-cielo-danes-chihuahua', '83-cielo-patas-arriba']
CARDS = [('Correa de soga', 'Soga de escalada trenzada, 1,8 m. No se corta, no lastima la mano y se lava.', '$54.000', 'images/_thumbs/42-product-coil-butter.jpg', '#07399C', '#FBEAD0'),
         ('Collar trenzado', 'Diez colores, hebilla de metal y chapita grabada con su nombre.', '$24.000', 'images/_thumbs/45-product-collar-tower.jpg', '#FF3EA5', '#FBEAD0'),
         ('Manos libres', 'Correa cruzada al pecho: dos manos para el mate y la bolsita.', '$55.000', 'images/_thumbs/46-product-crossbody-hook.jpg', '#D7F264', '#4A1332'),
         ('Kit regalo', 'Correa, collar y bolsita, en su caja con moño y tarjeta.', '$74.900', 'images/_thumbs/50-product-gift-box.jpg', '#FBE3EC', '#B0145E')]


def story(p):
    gal = SKY if p.get('gallery') == 'sky' else STUDIO
    gdir = 'fotos-v3/_thumbs/' if p.get('gallery') == 'sky' else 'images/_thumbs/'
    imgs = ''.join(f'<img src="{gdir}{g}.jpg" alt="" loading="lazy">' for g in gal)
    cards = ''.join(f'<article class="card" style="background:{bg};color:{fg}"><div class="tx"><h3 class="anton">{esc(t)}</h3><p>{esc(d)}</p>'
                    f'<a class="btn" style="background:{fg};color:{bg}" href="{_S().plink(t)}">{pr}</a></div><div class="ph"><img src="{im}" alt="{esc(t)}" loading="lazy"></div></article>'
                    for t, d, pr, im, bg, fg in CARDS)
    stream = ''.join(f'<img src="images/_thumbs/{w}.jpg" alt="" loading="lazy">' if '-' in w and w[0].isdigit() else f'<span>{esc(w)}</span>'
                     for w in ['soga de escalada', '33-pug-pink', 'diez colores', '14-frenchie-red', 'hecho por ikon', '36-shiba-highfive-plum', 'salimos', '86-golden-bandana-cobalt'])
    shop = ''.join(f'<a class="prod" href="{_S().plink(n)}"><div class="im"><img src="{im}" alt="{esc(n)}" loading="lazy">'
                   + (f'<span class="tag">{esc(tag)}</span>' if tag else '') + f'<span class="add">Agregar</span></div>'
                   f'<div class="row"><span>{esc(n)}</span><span>{pr}</span></div><div class="sub">{esc(d)}</div>'
                   f'<div class="dots">{"".join(f"<i style=background:{c}></i>" for c in dots)}</div></a>' for n, d, pr, im, tag, dots in PRODUCTS)
    leash = p['n'] % 2 == 1 or p.get('focus') == 'correas'  # odd versions and the leash version show leashes
    if leash:
        bands = ''.join(f'<div style="background:{c};color:{t}"><img class="leash ph" src="{leash_item(n)[0]}" alt="{esc(leash_item(n)[1])}" loading="lazy">'
                        f'<span>{esc(n)}</span><em><a href="{esc(leash_item(n)[2])}">{esc(leash_item(n)[1])} · {leash_item(n)[3]} →</a></em></div>' for n, c, t in COLORS)
    else:
        bands = ''.join(f'<div style="background:{c};color:{t}"><img class="ph" src="{collar_item(n)[0]}" alt="{esc(collar_item(n)[1])}" loading="lazy">'
                        f'<span>{esc(n)}</span><em><a href="{esc(collar_item(n)[2])}">{esc(collar_item(n)[1])} · {collar_item(n)[3]} →</a></em></div>' for n, c, t in COLORS)
    if p['n'] % 4 == 0:
        stack = f'<section class="stack"><h2 class="anton">Los cuatro que más salen</h2>{cards}</section>'
    elif p['n'] % 4 == 2:
        stack = ('<section class="top4"><h2 class="anton">Los cuatro que más salen</h2><div class="row">' + ''.join(
            f'<a href="{_S().plink(t)}" style="background:{bg};color:{fg}"><img src="{im}" alt="{esc(t)}" loading="lazy"><div><h3 class="anton">{esc(t)}</h3><span>{pr}</span></div></a>'
            for t, d, pr, im, bg, fg in CARDS) + '</div></section>')
    else:
        stack = ''
    e = list(p['end'])
    e[2] = CBG[e[5]]          # rule: a cut-out dog always sits on its own photo colour (no halo)
    e[3] = ink_on(e[2])
    if p.get('endink'):
        e[3] = p['endink']
    if p['stream'][0].lower() == e[2].lower():
        p['stream'] = ('#FBEAD0', '#111111')
    dog = f'<div class="dog"><img src="cutouts/{e[5]}.webp" alt="" loading="lazy"></div>'
    foot = '<footer>INU by ikon · borrador para presentar · precios de ejemplo</footer>'
    if p['n'] % 2:  # text on the left, big dog on the right
        end = (f'<section class="end side {p.get("endcls", "")}" id="fin" style="--bg:{e[2]};--fg:{e[3]}"><div class="txt"><h2 class="{e[4]} split">{lines(e[0])}</h2><p>{sentences(e[1])}</p>'
               f'<a class="btn" href="web-tienda.html">Ir a la tienda</a></div>{dog}{foot}</section>')
    else:
        end = (f'<section class="end {p.get("endcls", "")}" id="fin" style="--bg:{e[2]};--fg:{e[3]}"><h2 class="{e[4]} split">{lines(e[0])}</h2><p>{sentences(e[1])}</p>'
               f'<a class="btn" href="web-tienda.html">Ir a la tienda</a>{dog}{foot}</section>')
    fb = full_blocks(p) if p.get('full') else dict(behind='', best='', revs='', each='', faq='', fam='', ft='')
    if p.get('full'):
        stack = ''
    return f"""
<section class="mani"><p class="serif">{esc(p['mani'])}</p><small>INU by ikon · sogas de escalada para perros · Buenos Aires</small></section>
{fb['best']}
{fb['behind']}
{spots() if p.get('focus') == 'correas' else ''}
<section class="shop" id="linea"><div class="hdr"><h2 class="anton">La línea</h2><p>Todo se arma en caja y sale a todo el país. Precios de ejemplo.</p></div><div class="grid">{shop}</div></section>
<section class="gal" aria-label="Galería de fotos"><div class="lab"><span>Galería</span><span>Arrastrá →</span></div><div class="track">{imgs}</div></section>
{stack}
{fb['revs']}
<section class="cols" id="colores"><h2 class="bagel split" style="color:#FF3EA5">{lines(['diez colores'])}</h2><p>Tocá un color para ver {'la correa' if leash else 'el collar'}.</p><div class="bands">{bands}</div></section>
{fb['each']}
<section class="steps" style="--bg:{p['steps'][0]};--fg:{p['steps'][1]}"><h2 class="anton split">{lines(['Así llega'])}</h2><div class="row">
  <div><span class="n bagel">1</span><h3>Elegís color y talle</h3><p>Del XS al XL, en diez colores. Te ayudamos con el talle por WhatsApp.</p></div>
  <div><span class="n bagel">2</span><h3>Lo armamos en caja</h3><p>Correa, collar y bolsita, con moño y tarjeta si es regalo.</p></div>
  <div><span class="n bagel">3</span><h3>Sale a pasear</h3><p>Envío a todo el país. Si no le queda, lo cambiamos.</p></div></div></section>
{fb['faq']}
{fb['fam']}
<section class="stream" style="--fg:{p['stream'][0]};--bg:{p['stream'][1]}" aria-hidden="true"><div class="row bagel">{stream}</div></section>
{end}
{fb['ft']}"""



# ---------- tienda completa: the blocks a full shop home has (owner's reference: a complete e-commerce home) ----------
BEHIND = [('01', 'Soga de escalada de verdad', 'La misma cuerda que se usa para trepar: no se corta y no lastima la mano.'),
          ('02', 'Herrajes de metal', 'Mosquetones y hebillas de metal macizo, nada de plástico.'),
          ('03', 'Diseñado por ikon', 'El estudio que hace lámparas en Buenos Aires, ahora para el paseo.'),
          ('04', 'Se lava en el lavarropas', 'Barro, plaza, playa: va al lavarropas y queda como nueva.'),
          ('05', 'Diez colores', 'Uno por barrio. Todos combinan entre sí: correa, collar y arnés.'),
          ('06', 'Cambio de talle sin vueltas', 'Si no le queda, lo cambiamos. El envío del cambio va por nuestra cuenta.')]
REVIEWS = [('Lo paseo dos veces por día y la soga está igual que el primer día. Y me la elogian en la plaza.', 'Caro', 'con Milo, galgo', '15-greyhound-lilac'),
           ('Pedí el kit de regalo y llegó en una caja hermosa. Mi hermana lloró. El perro también, pero de ansiedad.', 'Fede', 'con Tita, frenchie', '14-frenchie-red'),
           ('La cruzada me cambió el mate de las seis: camino con las dos manos libres.', 'Juli', 'con Rocco, golden', '86-golden-bandana-cobalt'),
           ('Tira como un tractor y la correa ni se enteró. Encima se lava.', 'Nico', 'con Bruno, dálmata', '31-dalmatian-jump-cobalt'),
           ('Elegí el rosa chicle por la campera. Ahora combinamos los dos.', 'Mica', 'con Uma, pug', '33-pug-pink')]
FAQ = [('¿De qué material es la soga?', 'Soga de escalada trenzada, con herrajes de metal. Es liviana, firme y no lastima la mano.'),
       ('¿Cómo elijo el talle?', 'Medí el cuello y el pecho con un centímetro y mirá la guía de talles. Si dudás, escribinos por WhatsApp con la raza y el peso.'),
       ('¿Se puede lavar?', 'Sí, en el lavarropas con agua fría, dentro de una funda. Se seca al aire en una tarde.'),
       ('¿Hacen envíos a todo el país?', 'Sí. En CABA y GBA llega en 24 a 48 horas; al resto del país, por correo.'),
       ('¿Puedo cambiarlo si no le queda?', 'Sí, tenés 30 días para cambiar talle o color.'),
       ('¿Hay cuotas?', 'Sí, hasta 6 cuotas sin interés con tarjeta.')]


SPOTS = [('Correa de soga 1,8 m', '$54.000', 'images/_thumbs/42-product-coil-butter.jpg', ['Soga de escalada trenzada de 10 mm', 'Mosquetón de metal macizo', 'Manija acolchada: no lastima la mano', 'Se lava en el lavarropas'], '#FED968', '#07399C'),
         ('Correa manos libres', '$55.000', 'images/_thumbs/46-product-crossbody-hook.jpg', ['Va cruzada al pecho o a la cintura', 'Largo regulable de 1,2 a 2 m', 'Dos mosquetones: perro y bolsita', 'Para el mate, el café o correr'], '#70D0F8', '#B0145E'),
         ('Correa corta de ciudad', '$42.000', 'images/_thumbs/47-product-hand-knot.jpg', ['80 cm: para cruzar y para el subte', 'Nudo de agarre firme', 'Liviana, entra en un bolsillo', 'En los diez colores'], '#0E9F57', '#FBEAD0')]


def spots():
    """one landing block per leash: photo, name, price, four facts, colours and the button"""
    out = ''
    for i, (n, pr, im, facts, bg, fg) in enumerate(SPOTS):
        sw = ''.join(f'<i style="background:{c}"></i>' for _, c, _ in COLORS[:8])
        out += (f'<section class="spot{" rv" if i % 2 else ""}" style="--bg:{bg};--fg:{fg}"><div class="ph"><img src="{im}" alt="{esc(n)}" loading="lazy"></div>'
                f'<div class="tx"><h2 class="anton">{esc(n)}</h2><div class="pr">{pr} · 6 cuotas sin interés</div><ul>{"".join(f"<li>{esc(x)}</li>" for x in facts)}</ul>'
                f'<div class="sw">{sw}</div><a class="btn" href="{_S().plink(n)}">Agregar al carrito</a></div></section>')
    return out


def full_blocks(p):
    """extra blocks for a complete shop home: trust points, best sellers, reviews, product by product, FAQ, community"""
    a, b = p['steps']
    behind = ''.join(f'<div><i style="background:{a};color:{b}">{n}</i><b>{esc(t)}</b><p>{esc(d)}</p></div>' for n, t, d in BEHIND)
    best = ''.join(f'<a class="prod" href="{_S().plink(n)}"><div class="im"><img src="{im}" alt="{esc(n)}" loading="lazy">'
                   + (f'<span class="tag">{esc(tag)}</span>' if tag else '') + '</div><div class="row2">'
                   f'<div class="row"><span>{esc(n)}</span><span>{pr}</span></div><div class="stars">★★★★★<small>{rv} reseñas</small></div></div>'
                   f'<span class="buy">Agregar al carrito</span></a>'
                   for (n, d, pr, im, tag, dots), rv in zip(PRODUCTS[:4], (128, 96, 74, 41)))
    revs = ''.join(f'<article class="rev"><div class="stars">★★★★★</div><p>{esc(t)}</p><div class="who"><img src="images/_thumbs/{im}.jpg" alt="" loading="lazy">'
                   f'<span>{esc(w)}<small>{esc(d)}</small></span></div></article>' for t, w, d, im in REVIEWS)
    each = ''.join(f'<a href="{_S().plink(n)}"><img src="{im}" alt="{esc(n)}" loading="lazy"><div><b>{esc(n)}</b><span>{esc(d)}</span></div><em>{pr} →</em></a>'
                   for n, d, pr, im, tag, dots in PRODUCTS)
    faq = ''.join(f'<details><summary>{esc(q)}</summary><p>{esc(r)}</p></details>' for q, r in FAQ)
    ig = ''.join(f'<img src="images/_thumbs/{g}.jpg" alt="" loading="lazy">' for g in STUDIO[:6])
    return dict(
        behind=f'<section class="behind"><h2 class="anton split">{lines(["Lo que hay detrás", "de cada soga"])}</h2><div class="g">{behind}</div></section>',
        best=f'<section class="best" style="--bg:{a};--fg:{b}"><div class="hdr"><h2 class="anton">Los más elegidos</h2><a class="btn" href="web-tienda.html">Ver todo</a></div><div class="row">{best}</div></section>',
        revs=f'<section class="revs"><h2 class="bagel" style="color:#FF3EA5">la #INUfam</h2><p>Lo que cuentan los que ya salen con INU.</p><div class="track">{revs}</div><span class="ex">Reseñas de ejemplo para el diseño · todavía no hay ventas</span></section>',
        each=f'<section class="each" style="--bg:{p["stream"][0]};--fg:{p["stream"][1]}"><h2 class="anton">Producto por producto</h2><div class="l">{each}</div></section>',
        faq=f'<section class="faq"><h2 class="anton">Las preguntas de todos los días</h2><div class="l">{faq}</div></section>',
        fam=f'<section class="fam" id="fam" style="--bg:{a};--fg:{b}"><h2 class="bagel">sumate a la #INUfam</h2><p>Novedades, colores nuevos y un 10% en tu primera compra.</p>'
            f'<form onsubmit="return false"><input type="email" placeholder="tu@email.com" aria-label="Tu email"><button class="btn" style="background:{b};color:{a}">Quiero mi 10%</button></form><div class="ig">{ig}</div></section>',
        ft=_S().FOOT)


PAGES = [
    dict(n=1, name='Salimos ya', note='La v1 rehecha con el sistema nuevo.',
         hero=dict(kind='clip', clip='08-dalmatian-jump', title=['salimos', 'ya'], font='bagel', fg='#FF8FC0', sub='Sogas, collares y correas cruzadas para el paseo de todos los días.', cta='Ver la línea'),
         mani='Cuando ve la soga, ya está en la puerta. Hacemos las cosas que hacen que ese momento pase todos los días.',
         big=None, steps=('#FF3EA5', '#FBEAD0'), stream=('#D7F264', '#4A1332'), end=(['¿Salimos?', 'Salimos.'], 'Elegí tu soga y avisale. Aunque ya lo sabe.', '#07399C', '#FF8FC0', 'bagel', '31-dalmatian-jump-cobalt')),
    dict(n=2, name='Sale volando', note='Historia completa, portada con clip de estudio.',
         hero=dict(kind='bleed', lay='mid big', title=['Sale volando'], fg='#FBEAD0', btn='#FBEAD0', btnfg='#111', dim=.1,
                   seq=[('20-salchicha-corre', '50% 40%'), ('12-basset-ears', '50% 30%'), ('08-dalmatian-jump', '50% 35%'), ('10-corgi-wiggle', '50% 45%'), ('09-shiba-wave', '50% 30%')],
                   sub='Sogas de escalada para perros, diseñadas por ikon.', cta='Armá tu kit'),
         mani='Salir a caminar es lo mejor del día, para los dos. Hacemos sogas de escalada para que ese rato dure más y se vea mejor.',
         big=('13-puppy-rope-nest', ['primera soga'], 'El kit cachorro: correa, collar y caja de regalo.', '#6A3FA0', 'bagel'),
         steps=('#07399C', '#FBEAD0'), stream=('#FF3EA5', '#FBEAD0'), end=(['La soga ya está', 'en la puerta.'], 'Falta que elijas el color. El resto lo hacemos nosotros.', '#D7F264', '#4A1332', 'anton', '36-shiba-highfive-plum')),
    dict(n=3, name='Orejas al viento', note='Portada con cuatro clips que se abren en círculo.',
         hero=dict(kind='slider', fg='#FBEAD0', cta='Ver la línea', slides=[('12-basset-ears', ['orejas', 'al viento'], '#FFD43B', 'anton'), ('10-corgi-wiggle', ['meneo', 'incluido'], '#FBEAD0', 'bagel'),
                                                                          ('13-puppy-rope-nest', ['primera', 'soga'], '#6A3FA0', 'bagel'), ('09-shiba-wave', ['chau,', 'me voy'], '#D7F264', 'anton')]),
         mani='Cada perro sale distinto: uno vuela, otro menea, otro se enreda. La soga es la misma para todos.',
         big=('03-samoyed-tangled', ['me enredé'], 'Se desenreda y va al lavarropas.', '#07399C', 'bagel'),
         steps=('#FF3EA5', '#FBEAD0'), stream=('#07399C', '#FBEAD0'), end=(['¿Quién saca', 'a quién?'], 'Elegí la soga y avisale que hoy la vuelta es larga.', '#FBEAD0', '#FF3EA5', 'bagel', '33-pug-pink')),
    dict(n=4, name='Vuela alto, vuelve con vos', note='Portada con video de cielo a pantalla completa y franja de avisos.', gallery='sky', ann=('#FF3EA5', '#4A1332'),
         hero=dict(kind='bleed', video='videos/cielo-01-borzoi.mp4', poster='fotos-v3/_thumbs/poster-cielo-01-borzoi.jpg', title=['vuela alto,', 'vuelve con vos.'], font='serif', fg='#FBEAD0', lay='mid',
                   sub='Correa trenzada de soga de escalada, en diez colores.', cta='Ver correas'),
         mani='Los perros viven a cuarenta centímetros del piso. Por una vez miramos desde abajo: perro, soga y cielo.',
         big=('20-salchicha-corre', ['sale volando'], 'Liviana, firme y lavable.', '#07399C', 'anton'),
         steps=('#70D0F8', '#07399C'), stream=('#FBEAD0', '#07399C'), end=(['Mirá para arriba.'], 'Y después salí. La soga ya la tenés elegida.', '#07399C', '#FBEAD0', 'serif', '15-greyhound-lilac')),
    dict(n=5, name='Cuatro paseos', note='Portada que va cambiando: foto de estudio, título y botón juntos.',
         hero=dict(kind='pslider', fg='#111', cta='Ver correas', slides=[
             ('74-dachshund-speed-sky', ['Sale', 'volando.'], 'Sogas de escalada livianas. Firmes cuando tira.', 'Ver correas', '#68C9F6', '#07399C', '50% 50%'),
             ('65-corgi-behind-pink', ['Meneo', 'con estilo.'], 'Arnés y correa del mismo color. Diez para elegir.', 'Ver arneses', '#F63681', '#FBEAD0', '50% 50%'),
             ('86-golden-bandana-cobalt', ['La soga', 'es suya.'], 'Juguete de soga incluido. En el kit de regalo.', 'Ver el kit', '#013ABB', '#FBEAD0', '50% 40%'),
             ('67-vizsla-catch-lilac', ['Atrapá', 'la vuelta.'], 'Correas que aguantan el salto. Y la vuelta larga.', 'Ver correas', '#C3A4D9', '#4A1332', '50% 45%')]),
         mani='Hay paseos de cinco cuadras y paseos de ruta. Para los dos, la misma soga: corta cuando hay que cruzar, larga cuando hay plaza.',
         big=('12-basset-ears', ['orejas al viento'], 'Paseos más largos, con una soga que no se corta.', '#FFD43B', 'anton'),
         steps=('#E1001A', '#FBEAD0'), stream=('#4A1332', '#D7F264'), end=(['Subite,', 'que salimos.'], 'Elegí color, nosotros llevamos la soga.', '#FED968', '#E1001A', 'anton', '86-golden-bandana-cobalt')),
    dict(n=6, name='La medialuna espera', note='Portada en dos mitades, foto entera.',
         hero=dict(kind='splitp', img='pinterest/_thumbs/80-collie-medialuna.jpg', pos='50% 100%', bg='#FED968', fg='#C00615', pw='44vw', zoom=1.0, origin='50% 100%', title=['La medialuna', 'espera.', 'Vos también.'], font='anton',
                   sub='Correa cruzada: las dos manos libres para el café y la medialuna.', cta='Ver manos libres'),
         mani='El paseo de la mañana tiene sus rituales: el café, la medialuna, la vuelta a la manzana. La soga cruzada deja las manos para lo importante.',
         big=('09-shiba-wave', ['chau, me voy'], 'Correa cruzada al pecho.', '#D7F264', 'anton'),
         steps=('#C00615', '#FED968'), stream=('#FED968', '#C00615'), end=(['El café', 'se enfría.'], 'Agarrá la soga y andá. La medialuna se come caminando.', '#07399C', '#FED968', 'anton', '14-frenchie-red')),
    dict(n=7, name='Perro boca abajo', note='Portada en dos mitades, foto entera.',
         hero=dict(kind='splitp', img='pinterest/_thumbs/77-yoga-beagle.jpg', bg='#C3A6E6', fg='#4A1332', pw='52vw', mtop=True, title=['perro', 'boca abajo.'], font='bagel',
                   sub='Después de la clase, la vuelta larga. Sogas que acompañan.', cta='Ver sogas'),
         mani='Estirar, respirar, salir. El perro ya sabe la rutina de memoria y espera al lado de la puerta, con la soga en la boca.',
         big=('05-collie-upside-down', ['patas arriba'], 'Diez colores para elegir con calma.', '#FBEAD0', 'bagel'),
         endcls='lift', steps=('#4A1332', '#C3A6E6'), stream=('#FBEAD0', '#4A1332'), end=(['Namasté.', 'Ahora salimos.'], 'Elegí tu color y respirá hondo: toca vuelta larga.', '#D7F264', '#4A1332', 'bagel', '38-rescue-shake-butter')),
    dict(n=8, name='Ellas pasean, ellos posan', note='Portada en dos mitades con video.',
         hero=dict(kind='splitp', video='videos/reel-02-mujeres-y-perros.mp4', poster='images/_thumbs/79-mujer-pomerania-butter.jpg', bg='#FBE3EC', fg='#B0145E', pw='50vw', title=['ellas pasean.', 'ellos posan.'], font='serif',
                   sub='Sogas que combinan con todo, hasta con el perro.', cta='Ver la línea'),
         mani='La vereda es la pasarela más larga del barrio. Ellas eligen el recorrido; ellos, dónde frenar para la foto.',
         big=('10-corgi-wiggle', ['meneo incluido'], 'Diez colores, una soga para cada barrio.', '#FBEAD0', 'futura'),
         steps=('#B0145E', '#FBE3EC'), stream=('#FBEAD0', '#B0145E'), end=(['La vereda', 'es tuya.'], 'Elegí la soga que va con tu campera. O con tu perro.', '#FF3EA5', '#FBEAD0', 'serif', '63-sheepdog-stack-pink')),
    dict(n=9, name='Manos libres', note='Portada en dos mitades, la ronda de mate.',
         hero=dict(kind='splitp', img='pinterest/_thumbs/81-ronda-de-mate.jpg', bg='#0E9F57', fg='#FBEAD0', pw='50vw', title=['manos', 'libres'], font='anton',
                   sub='Correa cruzada al pecho: el mate en una mano, el termo en la otra.', cta='Ver manos libres'),
         mani='El mate no se suelta. El termo tampoco. Por eso la soga va cruzada al pecho y el perro camina al lado, sin tirones.',
         big=('19-chihuahua-trono', ['rey de la vereda'], 'Una soga de cada color, para cada día.', '#FFD43B', 'anton'),
         steps=('#FBEAD0', '#0E9F57'), stream=('#0E9F57', '#FBEAD0'), end=(['Cebá uno', 'y salimos.'], 'Con las manos libres, la ronda sigue caminando.', '#FBEAD0', '#0E9F57', 'anton', '86-golden-bandana-cobalt')),
    dict(n=10, name='Primera soga', note='El cachorro a pantalla completa.',
         hero=dict(kind='clip', clip='13-puppy-rope-nest', title=['primera', 'soga'], font='bagel', fg='#6A3FA0', up=True, sub='Su primer kit: correa, collar y caja de regalo.', cta='Ver el kit'),
         mani='La primera soga no se olvida. La muerde, la arrastra, duerme arriba. Por eso la hacemos para que aguante todo eso y más.',
         big=None, endink='#6A3FA0', endcls='lift', steps=('#6A3FA0', '#FDDA7C'), stream=('#FBEAD0', '#6A3FA0'), end=(['Bienvenido', 'a casa.'], 'El kit cachorro llega en caja, listo para el primer paseo.', '#FDDA7C', '#6A3FA0', 'bagel', '38-rescue-shake-butter')),
    dict(n=11, name='Olfato de barrio', note='Portada en dos mitades, el golden de cerca.',
         hero=dict(kind='splitp', img='pinterest/_thumbs/75-golden-nariz.jpg', pos='50% 92%', bg='#07399C', fg='#FBEAD0', pw='50vw', title=['olfato', 'de barrio.'], font='serif',
                   sub='Collar de soga de escalada con chapita. Desde $24.000.', cta='Comprar collar'),
         mani='Cada barrio huele distinto y ellos lo saben. Diez colores de soga, uno por barrio, para que el paseo también se vea.',
         big=None, steps=('#FED968', '#07399C'), stream=('#07399C', '#FED968'), end=(['Olé, olé,', 'a pasear.'], 'Elegí el color de tu barrio.', '#FED968', '#07399C', 'serif', '86-golden-bandana-cobalt')),
    dict(n=12, name='Chau, me voy', note='Portada con el shiba que saluda.',
         hero=dict(kind='clip', clip='09-shiba-wave', mstack=True, mvars='--mh:40%;--mdog:calc(100px + 39svh)', title=['chau,', 'me voy'], font='anton', fg='#D7F264', sub='Correa cruzada: manos libres para el mate.', cta='Ver manos libres'),
         mani='Hay perros que avisan que se van. Saludan, agarran la soga y esperan en la puerta. A esos hay que seguirlos.',
         big=None, steps=('#4B0233', '#D7F264'), stream=('#FBEAD0', '#4B0233'), end=(['Nos vemos', 'en la plaza.'], 'La soga ya está elegida. Falta el horario.', '#D7F264', '#4B0233', 'anton', '36-shiba-highfive-plum')),
    dict(n=13, name='Rey de la vereda', note='Portada con el chihuahua en su trono.',
         hero=dict(kind='clip', clip='19-chihuahua-trono', mstack=True, mvars='--mh:42%;--mdog:calc(100px + 40svh)', scale=.8, title=['rey de', 'la vereda'], font='anton', fg='#FFD43B', sub='Una soga de cada color, para cada día.', cta='Ver la gama'),
         mani='Mide veinte centímetros y manda en toda la cuadra. Para él, una soga de cada color: una por día y tres de repuesto.',
         big=None, steps=('#FD107A', '#FFD43B'), stream=('#FBEAD0', '#FD107A'), end=(['Larga vida al rey.'], 'Diez colores para elegir. Él ya eligió todos.', '#FFD43B', '#B0145E', 'anton', '33-pug-pink')),
    dict(n=14, name='La vereda es la pasarela', note='Foto a pantalla completa, texto abajo a la izquierda.',
         hero=dict(kind='bleed', lay='left', img='pinterest/_thumbs/61-pasarela-borzoi.jpg', pos='50% 30%', title=['La vereda', 'es la pasarela.'], font='serif', fg='#FBEAD0', dim=.14,
                   sub='Sogas que combinan con todo, hasta con el perro.', cta='Ver la línea'),
         mani='Hay perros que caminan y perros que desfilan. Para los dos, una soga que se vea tan bien como ellos.',
         big=None, steps=('#111111', '#FBEAD0'), stream=('#FF3EA5', '#FBEAD0'), end=(['Próxima salida:', 'tu cuadra.'], 'Elegí la soga y armá el look del paseo.', '#C3A6E6', '#4A1332', 'serif', '15-greyhound-lilac')),
    dict(n=15, name='Home office, correa puesta', note='Portada en dos mitades.',
         hero=dict(kind='splitp', img='pinterest/_thumbs/62-bulldog-oficina.jpg', bg='#D7F264', fg='#4A1332', pw='50vw', title=['home office,', 'correa puesta.'], font='futura',
                   sub='A las seis se cierra la compu. La soga ya está al lado de la puerta.', cta='Ver sogas'),
         mani='Ocho horas de reuniones y una sola que importa: la de las seis, en la plaza, sin cámara y sin micrófono.',
         big=None, steps=('#4A1332', '#D7F264'), stream=('#07399C', '#FBEAD0'), end=(['Fin de la', 'jornada.'], 'Cerrá la compu. Él ya está en la puerta.', '#C00615', '#FBEAD0', 'futura', '14-frenchie-red')),
    dict(n=16, name='Tienda completa · Sale volando', note='Home de tienda completa con secuencia de clips.', full=True,
         hero=dict(kind='bleed', lay='mid big', title=['Sale volando'], fg='#FBEAD0', btn='#FBEAD0', btnfg='#111', dim=.1,
                   seq=[('20-salchicha-corre', '50% 40%'), ('12-basset-ears', '50% 30%'), ('08-dalmatian-jump', '50% 35%'), ('10-corgi-wiggle', '50% 45%')],
                   sub='Sogas de escalada para perros, diseñadas por ikon.', cta='Comprar ahora'),
         mani='Salir a caminar es lo mejor del día, para los dos. Hacemos sogas de escalada para que ese rato dure más y se vea mejor.',
         big=None, steps=('#07399C', '#FBEAD0'), stream=('#FF3EA5', '#FBEAD0'), end=(['La soga ya está', 'en la puerta.'], 'Falta que elijas el color.', '#D7F264', '#4A1332', 'anton', '36-shiba-highfive-plum')),
    dict(n=17, name='Tienda completa · Capota baja', note='Home de tienda completa con foto a pantalla completa.', full=True,
         hero=dict(kind='bleed', img='pinterest/_thumbs/76-descapotable.jpg', pos='50% 62%', title=['Capota baja,', 'correa corta.'], font='anton', fg='#FBEAD0', dim=.18, lay='mid cap',
                   sub='Sogas para salir en serio, aunque sea a la vuelta.', cta='Comprar ahora'),
         mani='Hay paseos de cinco cuadras y paseos de ruta. Para los dos, la misma soga.',
         big=None, steps=('#E1001A', '#FBEAD0'), stream=('#4A1332', '#D7F264'), end=(['Subite,', 'que salimos.'], 'Elegí color, nosotros llevamos la soga.', '#FED968', '#E1001A', 'anton', '86-golden-bandana-cobalt')),
    dict(n=18, name='Tienda completa · La medialuna espera', note='Home de tienda completa con portada en dos mitades.', full=True,
         hero=dict(kind='splitp', img='pinterest/_thumbs/80-collie-medialuna.jpg', pos='50% 100%', bg='#FED968', fg='#C00615', pw='44vw', zoom=1.0, origin='50% 100%', title=['La medialuna', 'espera.', 'Vos también.'], font='anton',
                   sub='Correa cruzada: las dos manos libres para el café y la medialuna.', cta='Comprar ahora'),
         mani='El paseo de la mañana tiene sus rituales: el café, la medialuna, la vuelta a la manzana.',
         big=None, steps=('#C00615', '#FED968'), stream=('#07399C', '#FED968'), end=(['El café', 'se enfría.'], 'Agarrá la soga y andá.', '#07399C', '#FED968', 'anton', '14-frenchie-red')),
    dict(n=19, name='Tienda completa · Correas', note='La versión enfocada en las correas, con una landing por correa.', full=True, focus='correas',
         ann=('#07399C', '#D7F264'), endcls='big',
         hero=dict(kind='clip', box=True, clip='20-salchicha-corre', bg='#FF3EA5', title=['correas', 'de soga'], font='anton', fg='#4A1332', sub='Soga de escalada trenzada, en diez colores. Desde $42.000.', cta='Ver correas'),
         mani='Una buena correa se nota en la mano: no pesa, no raspa, no se corta. Las hacemos con soga de escalada, la misma que aguanta a una persona colgada.',
         big=None, steps=('#FF3EA5', '#FBEAD0'), stream=('#6A3FA0', '#D7F264'), end=(['Agarrá', 'la correa.'], 'Elegí largo y color. Sale a pasear esta semana.', '#D7F264', '#4A1332', 'anton', '86-golden-bandana-cobalt')),
]


def check():
    for q in PAGES:
        assert q['steps'][0].lower() != q['stream'][0].lower(), f"v{q['n']}: neighbouring blocks share a colour"


WHITE = re.compile(r'#fff(?:fff)?\b|\bwhite\b', re.I)


def no_white(doc, name):
    """owner's rule: the brand never uses pure white; text and buttons are the menu's cream (#FBEAD0)"""
    body = doc.split('</head>', 1)[1].split('<script', 1)[0]
    body = re.sub(r'<svg.*?</svg>', '', body, flags=re.S).replace('white-space', '')
    body = re.sub(r'(?:src|href|data-src|data-img)="[^"]*"', '', body)
    m = WHITE.search(body)
    assert not m, f'{name}: pure white found near: ' + body[max(0, m.start() - 60):m.end() + 20]


def vers_colour(p):
    """lilac, unless the block above (black footer or the closing colour) is too close to it"""
    above = '#111111' if p.get('full') else CBG[p['end'][5]]
    d = lambda a, b: sum(abs(int(a[i:i + 2], 16) - int(b[i:i + 2], 16)) for i in (1, 3, 5))
    for bg in ('#C3A6E6', '#FED968', '#D7F264'):
        if d(bg, above) > 150:
            return bg, '#4A1332'
    return '#FBEAD0', '#4A1332'


def build():
    check()
    for p in PAGES:
        msg = '<span>Envío gratis desde $60.000</span><span>6 cuotas sin interés</span><span>Cambio de talle sin vueltas</span><span>10% en tu primera compra</span>'
        ac = p.get('ann', ('#6A3FA0', '#D7F264'))  # violet and lime by default (owner 2026-12-02)
        ann = f'<div class="ann" style="background:{ac[0]};color:{ac[1]}" aria-label="Avisos"><div>{msg * 4}</div></div>' if (p.get('full') or p.get('ann')) else ''
        doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Web animada v{p['n']} · {esc(p['name'])}</title><meta name="robots" content="noindex">{FONTS}
<link rel="stylesheet" href="store/lockup.css"><link rel="stylesheet" href="web/anim.css?v=83"></head>
<body class="{'full' if p.get('full') else ''}{' withann' if p.get('ann') and not p.get('full') else ''}">
{ann}<div class="pre" aria-hidden="true"><svg viewBox="0 0 400 140"><defs><filter id="goo"><feGaussianBlur in="SourceGraphic" stdDeviation="10" result="b"/><feColorMatrix in="b" mode="matrix" values="1 0 0 0 0 0 1 0 0 0 0 0 1 0 0 0 0 0 22 -9"/></filter></defs>
<g filter="url(#goo)"><circle class="g" cx="60" cy="70" r="34" fill="#FF3EA5"/><circle class="g" cx="160" cy="70" r="34" fill="#07399C"/><circle class="g" cx="250" cy="70" r="34" fill="#D7F264"/><circle class="g" cx="340" cy="70" r="34" fill="#70D0F8"/></g></svg><span class="cnt">0%</span></div>
{_S().header(home=True)}
{hero(p['hero'])}
{story(p)}
{_S().vers(p['n'], *vers_colour(p))}
{_S().WA}
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/gsap.min.js"></script>
<script src="https://cdnjs.cloudflare.com/ajax/libs/gsap/3.12.5/ScrollTrigger.min.js"></script>
<script src="store/lockup.js" defer></script><script src="web/anim.js?v=16"></script><script src="web/shop.js?v=4"></script>
<script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script>
</body></html>"""
        f = f'web-animada-v{p["n"]:03d}.html'
        no_white(doc, f)
        open(os.path.join(BRAND, f), 'w').write(doc); print('wrote', f)
    _S().build_shop()
    import build_web_flux
    build_web_flux.build()
    import build_web_card
    build_web_card.build()
    import build_web_line
    build_web_line.build()


if __name__ == '__main__':
    build()
