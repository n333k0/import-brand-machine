"""Cositas Lindas Co. · social kit (2026-12-03): newsletters, Instagram feeds, stories and highlights, ads, web headers, and the
fake-door reservation pages, all from the new photo batches (media/Cositas-Lindas-Fotos-Tanda-02…05, web copies in media/s/).
Design boards only (the owner reviews them, then maybe Figma): every piece is HTML + CSS that scales with container units, so
it can be screenshotted or sent to Figma as is. Uses the shop's colours, League Spartan + DM Mono and the five-petal flower.
New file; it reads build_site/catalog and changes neither. This module holds the pieces; social_pages.py writes the pages.
Run:  python3 social_pages.py"""
import json, math, os
from build_site import flor, money, esc, FONTS, write
from catalog import BY_ID

HERE = os.path.dirname(os.path.abspath(__file__))
SV = '10'  # bump when site/social.css changes
LOGO = '<span class="lw"><span class="k">C</span>ositas Lindas <span class="k">C</span>o.</span>'
C = dict(mostaza='#F2BD1D', chicle='#EA7FA8', pileta='#4C9DCC', pasto='#22A84E', mandarina='#EB7A2F', uva='#7B4ECB', durazno='#D9A08F',
         tinta='#141114', crema='#FFF3E0', papel='#FFFAF1', lila='#C9B3E2', cielo='#BFE0F2', menta='#BFE3CF')
INK = dict(mostaza='tinta', chicle='tinta', pileta='tinta', pasto='crema', mandarina='tinta', uva='crema', durazno='tinta', tinta='crema',
           crema='tinta', papel='tinta', lila='tinta', cielo='tinta', menta='tinta')
KIT = [('newsletter-v001.html', 'Newsletter'), ('instagram-v001.html', 'Instagram'), ('historias-v001.html', 'Historias'),
       ('ads-v001.html', 'Ads'), ('headers-v001.html', 'Web'), ('reservar-reloj-flip.html', 'Reservas'), ('estrategia-v001.html', 'Estrategia')]
P = {k: BY_ID[k] for k in ('brisa', 'brisita', 'cuellito', 'pinzita', 'llaverito')}
# the best photos of each product in the new batches (subject first: never two of the same scene in one piece)
SHOTS = {'brisa': ['brisa-peluqueria-de-cinta-s', 'brisa-merienda-en-la-cancha-h', 'brisa-bajo-la-mesa-v', 'brisa-pronostico-en-el-living-v'],
         'brisita': ['brisita-la-cartera-tiene-viento-s', 'brisita-oficina-al-reves-h', 'brisita-siesta-de-escritorio-v', 'brisita-fuera-de-menu-v'],
         'cuellito': ['cuellito-retrato-con-ruleros-s', 'cuellito-parada-del-60-h', 'cuellito-baile-en-la-fila-v', 'cuellito-aerobics-lunar-v'],
         'pinzita': ['pinzita-la-esquina-del-monitor-s', 'pinzita-sombra-portatil-h', 'pinzita-paraguas-adentro-v', 'pinzita-desayuno-en-la-pileta-v'],
         'llaverito': ['llaverito-bolsito-con-aire-s', 'llaverito-club-de-los-pines-h', 'llaverito-lo-que-sale-del-bolsillo-v', 'llaverito-bolso-de-marea-v']}
LINE = {'brisa': 'teclas de antes, batería de ahora', 'brisita': 'entra en la cartera', 'cuellito': 'manos libres',
        'pinzita': 'se engancha donde haga falta', 'llaverito': 'el aire más chiquito'}


def img(slug):
    return f'media/s/{slug}.jpg'


def ph(slug, pos='50% 50%', cls='ph', alt=''):
    return f'<img class="{cls}" src="{img(slug)}" alt="{esc(alt)}" loading="lazy" style="object-position:{pos}">'


def m(n):
    return money(n)


# ---------- tiles: one post / panel each, sized by its container (cqw), any aspect ----------
def t_photo(slug, pos='50% 50%', tag='', ratio='4/5', tag_bg='crema'):
    t = f'<span class="tg" style="--b:var(--{tag_bg});--f:var(--{INK[tag_bg]})">{tag}</span>' if tag else ''
    return f'<div class="tl" style="aspect-ratio:{ratio}">{ph(slug, pos)}{t}</div>'


def t_word(word, bg='mostaza', ratio='4/5', small='', fl='chicle', size=None):
    sz = f';--ws:{size}' if size else ''
    return (f'<div class="tl tw" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]}){sz}">'
            f'<b>{word}</b>' + (f'<small>{small}</small>' if small else '') + f'{flor("tf", f"var(--{fl})")}</div>')


def t_price(pid, bg='papel', ratio='4/5', slug=None, pos='50% 50%'):
    p = P[pid]
    pic = ph(slug or SHOTS[pid][0], pos)
    return (f'<div class="tl tp" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]})"><div class="tp-ph">{pic}</div>'
            f'<div class="tp-tx"><span class="mn">{p["kind"]}</span><b>{p["name"]}</b><span class="pr"><em>{m(p["price"])}</em><s>{m(p["was"])}</s></span>'
            f'<span class="q">3 cuotas sin interés</span></div></div>')


def t_logo(bg='tinta', ratio='4/5', line='cositas lindas para la casa y la cartera'):
    return (f'<div class="tl tlg" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]})">{flor("tlf", "var(--chicle)" if bg == "mostaza" else "var(--mostaza)")}'
            f'<b>{LOGO}</b><small>{line}</small></div>')


def t_quote(q, who, bg='lila', ratio='4/5'):
    return (f'<div class="tl tq" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]})"><span class="st">★★★★★</span>'
            f'<b>“{q}”</b><small>{who}</small></div>')


def t_drop(n, date, title, slug, bg='uva', ratio='4/5', pos='50% 50%'):
    return (f'<div class="tl td" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]})">{ph(slug, pos)}'
            f'<div class="td-c"><span class="mn">drop {n:02d} · {date}</span><b>{title}</b></div></div>')


def t_split(slug, text, bg='chicle', ratio='4/5', pos='50% 50%', small=''):
    return (f'<div class="tl tsp" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]})"><div class="tsp-ph">{ph(slug, pos)}</div>'
            f'<div class="tsp-tx"><b>{text}</b>' + (f'<small>{small}</small>' if small else '') + '</div></div>')


def t_frame(slug, cap, bg='crema', ratio='4/5', pos='50% 50%'):
    return (f'<div class="tl tfr" style="aspect-ratio:{ratio};--b:var(--{bg});--f:var(--{INK[bg]})"><div class="tfr-ph">{ph(slug, pos)}</div>'
            f'<small>{cap}</small></div>')


def t_pano(slug, i, n=3, ratio='3/4'):
    """one slice of a wide photo spread across n tiles of a row (the photo is n tiles wide)"""
    return (f'<div class="tl tpa" style="aspect-ratio:{ratio};--n:{n};--i:{i}"><img src="{img(slug)}" alt="" loading="lazy"></div>')


def t_sticker(slug, txt, bg='mostaza', ratio='4/5', pos='50% 50%', at='br'):
    return (f'<div class="tl tsk" style="aspect-ratio:{ratio}">{ph(slug, pos)}<span class="stk stk-{at}" style="--b:var(--{bg});--f:var(--{INK[bg]})">'
            f'{flor("stkf", f"var(--{bg})")}<b>{txt}</b></span></div>')


# ---------- frames ----------
def phone(screen, cls='', w=None):
    st = f' style="--pw:{w}px"' if w else ''
    return f'<div class="phone {cls}"{st}><div class="scr">{screen}</div><i class="isl"></i></div>'


def story(inner, bars=3, on=1, handle='cositaslindas.co', time='2 h', cls=''):
    b = ''.join(f'<i class="{"on" if k < on else ""}"></i>' for k in range(bars))
    return (f'<div class="story {cls}"><div class="sbar">{b}</div><div class="shd">{flor("av", "var(--mostaza)")}<b>{handle}</b><small>{time}</small></div>'
            f'{inner}</div>')


def ig_profile(posts, hl, bio='Objetos lindos traídos de a tandas 🌼 Ventiladores sin cable desde $9.900 · Envíos a todo el país', name='Cositas Lindas Co.'):
    h = ''.join(f'<div class="hl">{c}<small>{t}</small></div>' for t, c in hl)
    g = ''.join(f'<div class="gc">{p}</div>' for p in posts)
    return (f'<div class="igp"><div class="igp-top"><b>cositaslindas.co</b><span>≡</span></div>'
            f'<div class="igp-hd"><div class="igp-av">{flor("av", "var(--mostaza)")}</div><div class="igp-n"><span><b>{len(posts) + 36}</b>posts</span><span><b>12,4 mil</b>seguidores</span><span><b>180</b>seguidos</span></div></div>'
            f'<div class="igp-bio"><b>{name}</b><p>{bio}</p><a>cositaslindas.co/drops</a></div>'
            f'<div class="igp-bt"><span>Siguiendo</span><span>Mensaje</span></div><div class="igp-hl">{h}</div>'
            f'<div class="igp-tabs"><i class="on"></i><i></i><i></i></div><div class="igp-g">{g}</div></div>')


def ig_post(media, cap, ad=False, cta='Comprar', likes='1.284', handle='cositaslindas.co'):
    top = f'<div class="ipo-hd">{flor("av", "var(--mostaza)")}<span><b>{handle}</b>' + ('<small>Publicidad</small>' if ad else '<small>Buenos Aires</small>') + '</span><i>···</i></div>'
    bar = f'<div class="ipo-cta"><span>{cta}</span><i>›</i></div>' if ad else ''
    return (f'<div class="ipo">{top}<div class="ipo-m">{media}</div>{bar}<div class="ipo-ac"><i>♡</i><i>◯</i><i>➤</i><i class="sv">⌑</i></div>'
            f'<div class="ipo-tx"><b>{likes} Me gusta</b><p><b>{handle}</b> {cap}</p></div></div>')


def browser(inner, url='cositaslindas.co', cls=''):
    return (f'<div class="brw {cls}"><div class="brw-b"><i></i><i></i><i></i><span>{url}</span></div><div class="brw-s">{inner}</div></div>')


def board_nav(cur):
    a = ''.join(f'<a href="{h}"{" class=on" if h == cur else ""}>{t}</a>' for h, t in KIT)
    return (f'<header class="bh"><a class="bh-l" href="index.html">{flor("bf", "var(--mostaza)")}{LOGO}</a><nav>{a}</nav></header>\n')


def intro(kicker, title, lead, chips=()):
    ch = ''.join(f'<span>{c}</span>' for c in chips)
    return (f'<section class="bi"><span class="mn">{kicker}</span><h1>{title}</h1><p>{lead}</p>' + (f'<div class="bi-c">{ch}</div>' if ch else '') + '</section>\n')


def path(n, name, why, body, bg='papel', id_=None):
    return (f'<section class="pa" id="{id_ or f"c{n}"}" style="--pb:var(--{bg});--pf:var(--{INK[bg]})"><div class="pa-h"><span class="pa-n">camino {n:02d}</span>'
            f'<h2>{name}</h2><p>{why}</p></div>{body}</section>\n')


def page(fname, title, desc, body, og='og/estudio-v3.jpg?v=1', extra_js=''):
    img_ = f'https://n333k0.github.io/import-brand-machine/brands/cositas-lindas-co/media/{og}'
    head = (f'<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
            f'<title>{esc(title)}</title><meta name="description" content="{esc(desc)}"><meta name="robots" content="noindex">'
            f'<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}"><meta property="og:image" content="{img_}">'
            f'<meta name="twitter:card" content="summary_large_image">{FONTS}<link rel="stylesheet" href="site/social.css?v={SV}"></head>\n<body class="sk">\n')
    js = ('<script>(function(){document.querySelectorAll("[data-tabs]").forEach(function(g){var bs=g.querySelectorAll("[data-t]");bs.forEach(function(b){b.addEventListener("click",function(){'
          'bs.forEach(function(o){o.classList.toggle("on",o===b);});g.querySelectorAll("[data-p]").forEach(function(p){p.hidden=p.dataset.p!==b.dataset.t;});});});});'
          'document.querySelectorAll(".car").forEach(function(c){var tr=c.querySelector(".car-t"),n=tr.children.length,i=0,dots=c.querySelector(".car-d");'
          'for(var k=0;k<n;k++){var d=document.createElement("i");dots.appendChild(d);}function go(j){i=(j+n)%n;tr.style.transform="translateX("+(-100*i)+"%)";'
          '[].forEach.call(dots.children,function(d,k){d.classList.toggle("on",k===i);});}c.querySelector(".car-p").onclick=function(){go(i-1)};c.querySelector(".car-n").onclick=function(){go(i+1)};go(0);});'
          '})();</script>')
    write(fname, head + board_nav(fname) + '<main>\n' + body + '</main>\n'
          f'<footer class="bfo">{flor("bf", "var(--mostaza)")}<span>Cositas Lindas Co. · kit de lanzamiento · diseño para revisar, 3 de diciembre de 2026</span></footer>\n'
          + js + extra_js + '\n<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')


def carousel(slides, ratio='4/5'):
    s = ''.join(f'<div class="car-s">{x}</div>' for x in slides)
    return (f'<div class="car" style="--r:{ratio}"><div class="car-w"><div class="car-t">{s}</div></div>'
            f'<button type="button" class="car-p" aria-label="Anterior">‹</button><button type="button" class="car-n" aria-label="Siguiente">›</button><div class="car-d"></div></div>')
