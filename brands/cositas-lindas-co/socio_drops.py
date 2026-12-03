"""Cositas Lindas Co. · the drop machine, for socio-v001.html (2026-12-03). Imported by socio.py; styles in site/drops.css.
Every piece here is drawn in HTML/CSS (not a capture), so it is easy to add more: drops, creative campaigns, lead magnets,
go-to-market plays, a second round of mails and a second round of ads. Product photos of the things we have not brought yet
are supplier/marketplace photos in media/socio/p/ (placeholders until our own shoot)."""
import os
from build_site import flor, esc

HERE = os.path.dirname(os.path.abspath(__file__))
S = 'media/socio/'


# ---------------------------------------------------------------- data
def money(n):
    return '$' + f'{n:,}'.replace(',', '.')


# id: (name, short, price, photos [first is the clean product shot])
PR = {
    'brisa': ('el brisa', 'Brisa', 44900, ['media/fotos/color-beige.jpg', 'media/s/brisa-tenista-abuela-v.jpg']),
    'brisita': ('la brisita', 'Brisita', 19900, ['media/productos/brisita-beige.jpg', 'media/s/brisita-gafas-espejadas-v.jpg']),
    'cuellito': ('el cuellito', 'Cuellito', 29900, ['media/productos/cuellito-trio.jpg', 'media/s/cuellito-cielo-rosa-v.jpg']),
    'pinzita': ('la pinzita', 'Pinzita', 29900, ['media/productos/pinzita-trio.jpg', 'media/s/pinzita-paraguas-adentro-v.jpg']),
    'llaverito': ('el llaverito', 'Llaverito', 9900, ['media/productos/llaverito-cuatro.jpg', 'media/s/llaverito-cielo-dorado-v.jpg']),
    'espejo': ('el espejito ondulado', 'Espejito', 29900, []),
    'flip': ('el reloj flip', 'Reloj flip', 39900, []),
    'teclado': ('el teclado de antes', 'Teclado', 79900, []),
    'camara': ('la camarita', 'Camarita', 59900, []),
    'parlante': ('el parlantito', 'Parlantito', 29900, []),
    'rulos': ('los rulos sin calor', 'Rulos', 19900, []),
    'neceser': ('el neceser nube', 'Neceser', 24900, []),
    'incienso': ('la cascada de humo', 'Cascada', 29900, []),
    'lavamini': ('la lava mini', 'Lava mini', 39900, []),
    'medusa': ('la lámpara medusa', 'Medusa', 49900, []),
    'nube': ('la lámpara nube', 'Nube', 29900, []),
    'hongovidrio': ('el hongo de vidrio', 'Hongo', 59900, []),
    'blind': ('la caja sorpresa', 'Caja sorpresa', 14900, []),
    'cubos': ('los cubos de valija', 'Cubos', 29900, []),
    'alfombra': ('la alfombra ajedrez', 'Alfombra', 59900, []),
}
for k, v in PR.items():          # supplier photos found for the products we have not brought yet: media/socio/p/<id>-<n>.jpg
    if not v[3]:
        v[3].extend(f'{S}p/{f}' for f in sorted(os.listdir(os.path.join(HERE, S, 'p'))) if f.startswith(k + '-')) if os.path.isdir(os.path.join(HERE, S, 'p')) else None


def img(pid, k=0):
    ph = PR[pid][3]
    return ph[min(k, len(ph) - 1)] if ph else 'media/fotos/caja.jpg'


def pimg(pid, k=0, cls='zp', pos='50% 50%'):
    return f'<img class="{cls}" src="{img(pid, k)}" alt="{esc(PR[pid][1])}" loading="lazy" style="object-position:{pos}">'


# ---------------------------------------------------------------- shared bits
def phone(screen, cls='', bar=False):
    from socio import phone as ph
    return ph(screen, cls, bar)


def cap(n, name, line):
    return f'<div class="cp"><span class="mn">{n}</span><b>{name}</b><p>{line}</p></div>'


def st_top(label='2 h', ad=False):
    """Instagram story chrome: the progress bars and the account."""
    who = 'Publicidad' if ad else label
    return (f'<div class="zt"><div class="zt-b"><i class="on"></i><i></i><i></i></div><div class="zt-a">{flor("zt-f", "var(--mostaza)")}'
            f'<b>cositaslindas.co</b><span>{who}</span></div></div>')


def logo(cls='zl'):
    return f'<div class="{cls}">{flor("zl-f", "currentColor")}<span><span class="k">C</span>ositas Lindas <span class="k">C</span>o.</span></div>'


def chip(t, cls=''):
    return f'<span class="zc {cls}">{t}</span>'


def count(a='02', b='14', c='33', lab=('días', 'horas', 'min')):
    return ('<div class="zk">' + ''.join(f'<span><b>{x}</b><small>{l}</small></span>' for x, l in zip((a, b, c), lab)) + '</div>')


def link_st(t):
    return f'<span class="zln"><i>↗</i>{t}</span>'


def fig(screen, n, name, line, cls=''):
    return f'<figure class="{cls}">{phone(screen)}{cap(n, name, line)}</figure>'


# ---------------------------------------------------------------- 1 · drop stories (the NUEVO DROP system)
def flor_ph(pid, k=0, pos='50% 50%', cls='spin'):
    """the product inside the brand's five-petal flower; with 'spin' the flower turns and the photo stays upright"""
    return f'<div class="zflor {cls}"><div>{pimg(pid, k, pos=pos)}</div></div>'


def s_nuevo(pid, drop, day, bg, fg='tinta', k=0, pos='50% 50%', photo='card', sky=None):
    name, short, price, _ = PR[pid]
    ph = flor_ph(pid, k, pos) if photo == 'flor' else f'<div class="zph {photo}">{pimg(pid, k, pos=pos)}</div>'
    sk = f'<img class="zbgp" src="{S}{sky}.jpg" alt="" loading="lazy">' if sky else ''
    return (f'<div class="z{" sky" if sky else ""}" style="--b:var(--{bg});--f:var(--{fg})">{sk}{st_top()}<div class="zc-in">{logo()}'
            f'<p class="zk1">drop {drop}</p><h4 class="zdrop">nuevo<br>drop</h4>{ph}'
            f'<p class="zname">{esc(name)}</p><p class="zpr">{money(price)}</p>{chip(day, "dk")}</div></div>')


def s_cuenta(pid, drop, bg, fg='crema', k=1, pos='50% 50%'):
    """the countdown sits on a big photo, so the cosita is the first thing you see"""
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">drop {drop} · abre en</p>'
            f'<div class="zph tall cnt">{pimg(pid, k, pos=pos)}{count()}</div><p class="zname">{esc(PR[pid][0])}</p>'
            f'{link_st("recordármelo · jueves 10 h")}</div></div>')


def s_quedan(pid, n, bg, fg='tinta'):
    tot = 60
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">de {tot} que trajimos</p>'
            f'<h4 class="zbig">quedan<br><em>{n}</em></h4><div class="zbar"><i style="width:{100 * n / tot:.0f}%"></i></div>'
            f'<div class="zph card wbar">{pimg(pid)}</div>{link_st("llevar el mío")}</div></div>')


def s_agotado(pid, bg, fg='tinta'):
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}'
            f'<div class="zph card tall stamp">{pimg(pid, 1)}<span class="zstamp">agotado</span></div>'
            f'<p class="zname">se fueron en 41 horas</p><p class="zsm">la próxima tanda sale primero para la lista</p>{link_st("anotarme para la vuelta")}</div></div>')


def s_volvio(pid, bg, fg='tinta'):
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}<h4 class="zdrop">volvió</h4>'
            f'<div class="zph card">{pimg(pid)}</div><p class="zname">{esc(PR[pid][0])}</p><p class="zsm">la lista tuvo 24 horas antes; ahora, para todos</p>'
            f'{link_st("comprar")}</div></div>')


def s_club(pid, bg, fg='crema', k=0, pos='50% 50%'):
    """24 h antes: the cosita inside the turning flower"""
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">solo club cosita</p>'
            f'<h4 class="zbig">24 h<br>antes</h4><div class="zph">{pimg(pid, k, pos=pos)}</div>'
            f'<p class="zsm">el club entra mañana; el resto, el jueves</p><div class="zcode">código <b>CLUB24</b></div></div></div>')


def s_club_full(pid, bg, k=1, pos='50% 50%'):
    """24 h antes, photo-led: the photo fills the story, the code sits in a card at the bottom"""
    return (f'<div class="z full dim" style="--b:var(--{bg});--f:var(--crema)">{pimg(pid, k, "zbgp", pos)}{st_top()}<div class="zc-in top">{logo()}'
            f'<p class="zk1">solo club cosita</p><h4 class="zbig">24 h<br>antes</h4></div>'
            f'<div class="zcard"><small>tu código, vale 24 horas</small><b>CLUB24</b><span>el drop abre mañana a las 10 para el club</span></div></div>')


def s_full(pid, drop, bg, fg='crema', k=1, pos='50% 40%'):
    """Photo-led: the campaign photo fills the story, NUEVO DROP sits on the free wall."""
    return (f'<div class="z full" style="--b:var(--{bg});--f:var(--{fg})">{pimg(pid, k, "zbgp", pos)}{st_top()}<div class="zc-in top">{logo()}</div>'
            f'<div class="zfoot"><h4 class="zdrop">nuevo<br>drop</h4><b>{esc(PR[pid][0])}</b><span>{money(PR[pid][2])} · drop {drop}</span></div></div>')


def s_line(pids, drop, title, bg, fg='tinta'):
    """The whole drop in one story: four products with price."""
    cells = ''.join(f'<div><div class="zph card xs">{pimg(p)}</div><b>{esc(PR[p][1])}</b><span>{money(PR[p][2])}</span></div>' for p in pids)
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">drop {drop}</p>'
            f'<h4 class="zdrop sm">{title}</h4><div class="zgrid">{cells}</div>{chip("jueves 10 h", "dk")}</div></div>')


# ---------------------------------------------------------------- 2 · campaigns (creative, very ad-like)
def burst(t, cls=''):
    pts = []
    import math
    for k in range(32):
        r = 50 if k % 2 == 0 else 40
        a = math.radians(k * 360 / 32)
        pts.append(f'{50 + r * math.cos(a):.1f},{50 + r * math.sin(a):.1f}')
    return f'<span class="zburst {cls}"><svg viewBox="0 0 100 100"><polygon points="{" ".join(pts)}"/></svg><b>{t}</b></span>'


def tv_live():
    return '<span class="tv-live"><i></i>en vivo · canal cosita</span>'


def c_tele(pid, k=0, head='¡llame ya!', sub='oferta de televisión', bg='pileta'):
    name, short, price, _ = PR[pid]
    return (f'<div class="z tv" style="--b:var(--{bg})">{st_top(ad=True)}<div class="tv-in"><p class="tv-k">{sub}</p><h4 class="tv-h">{head}</h4>'
            f'<div class="tv-ph">{pimg(pid, k)}{burst("¡nuevo!")}</div><p class="tv-n">{esc(short)}</p>'
            f'<p class="tv-p"><s>{money(int(round(price * 1.4, -2)))}</s><b>{money(price)}</b></p><div class="tv-0800"><small>llame ya</small><b>0800-COSITAS</b>'
            f'<span>o escribinos por WhatsApp</span></div></div>{tv_live()}</div>')


def c_tele2(pid, bg='mostaza'):
    return (f'<div class="z tv" style="--b:var(--{bg})">{st_top(ad=True)}<div class="tv-in"><p class="tv-k">pero espere…</p><h4 class="tv-h">¡hay más!</h4>'
            f'<div class="tv-two"><div>{pimg(pid)}</div><b>+</b><div>{pimg(pid)}</div>{burst("¡solo<br>hoy!")}</div><p class="tv-n">llévese el segundo</p>'
            f'<p class="tv-p"><b>a mitad de precio</b></p><div class="tv-0800"><small>no se vende en bazares</small><b>0800-COSITAS</b></div></div>{tv_live()}</div>')


def c_tele3(pid, bg='uva'):
    return (f'<div class="z tv" style="--b:var(--{bg})">{st_top(ad=True)}<div class="tv-in"><p class="tv-k">¿le pasó esto?</p>'
            f'<div class="tv-bn"><span class="bw">{pimg(pid, 1)}<i>✕</i><small>calor en el colectivo</small></span>'
            f'<span>{pimg(pid, 1)}<i class="ok">✓</i><small>con el {esc(PR[pid][1].lower())}</small></span></div>'
            f'<h4 class="tv-h sm">¡se terminó el sufrimiento!</h4><div class="tv-0800"><small>operadoras esperando</small><b>0800-COSITAS</b></div></div>{tv_live()}</div>')


def c_bazar(pids, price_txt='$9.900', bg='mandarina', title='todo por<br>dos pesos*'):
    """the corner bazaar, back to basics (owner 2026-12-03): flat colour with a dot texture, straight title, the small print right
    under it, four cositas in cream cards, a round 3x badge stepping onto the title"""
    cards = ''.join(f'<div class="b3z-c"><span class="b3z-ph">{pimg(p)}</span><span class="b3z-n">{esc(PR[p][1])}<b>{money(PR[p][2])}</b></span></div>' for p in pids[:4])
    return (f'<div class="z b3z dots" style="--b:var(--{bg})">{st_top(ad=True)}<div class="zc-in">{logo()}'
            f'<div class="b3z-t"><h4>{title}</h4></div><p class="b3z-s">*bueno, desde {price_txt}</p>'
            f'<div class="b3z-g"><span class="b3z-r"><b>3 x</b>$25.000</span>{cards}</div><p class="b3z-f">cositaslindas.co · liquidación de esquina</p></div></div>')


def c_cartel(pid, line1, price, bg='pasto'):
    """one cosita, one price: the offer card, straight and clean"""
    return (f'<div class="z cz dots" style="--b:var(--{bg})">{st_top(ad=True)}<div class="zc-in">{logo()}<p class="zk1">¡oferta de esquina!</p>'
            f'<h4 class="cz-h">{line1}</h4><div class="zph card cz-ph">{pimg(pid)}</div><b class="cz-p">{price}</b>'
            f'<span class="cz-s">cada uno · 3 cuotas sin interés</span></div></div>')


def c_clasif(items):
    rows = ''.join(f'<div class="cl-i{" hit" if k == 0 else ""}"><b>{esc(t)}.</b> {esc(d)} <em>{money(PR[p][2])}</em>{pimg(p, 0, "cl-ph")}'
                   f'{"<span class=cl-x>¡este!</span>" if k == 0 else ""}</div>' for k, (p, t, d) in enumerate(items))
    return (f'<div class="z cl"><img class="zbgp cl-pp" src="{S}papel-diario.jpg" alt="" loading="lazy">{st_top()}<div class="cl-in"><div class="cl-m"><span>el diario de las cositas · jueves 11 de diciembre</span><b>clasificados</b></div>'
            f'<div class="cl-c">{rows}</div><p class="cl-f">Atención por WhatsApp de 10 a 22. Envíos a todo el país. 3 cuotas.</p></div></div>')


def c_pron(pid, sky='cielo-azul', k=0, temp='38°', day='sábado'):
    days = [('jue', '34°'), ('vie', '37°'), ('sáb', '38°'), ('dom', '31°')]
    d = ''.join(f'<span{" class=on" if a[:2] == day[:2] else ""}><small>{a}</small><b>{t}</b></span>' for a, t in days)
    return (f'<div class="z pr sky" style="--f:var(--crema)"><img class="zbgp" src="{S}{sky}.jpg" alt="" loading="lazy">{st_top(ad=True)}'
            f'<div class="pr-al">alerta naranja por calor</div><div class="zc-in">{logo()}<p class="zk1">pronóstico extendido · {day}</p>'
            f'<h4 class="pr-t">{temp}</h4><div class="pr-d">{d}</div><div class="zph card sm">{pimg(pid, k)}</div>'
            f'<p class="zsm">sensación térmica: necesitás {esc(PR[pid][0])}</p>{link_st("ver los ventiladores")}</div></div>')


def c_busca(pid, bg='mostaza', k=0):
    return (f'<div class="z bq" style="--b:var(--{bg})">{st_top()}<div class="bq-in"><i class="bq-tape a"></i><i class="bq-tape b"></i><h4>se busca</h4>'
            f'<p class="bq-s">en caja o con moño</p><div class="bq-ph">{pimg(pid, k)}</div>'
            f'<p class="bq-n">{esc(PR[pid][0])}</p><p class="bq-t">Visto por última vez en Pinterest. En Mercado Libre no lo encontró nadie.</p>'
            f'<div class="bq-r"><small>recompensa</small><b>15% off</b><span>para quien lo reserve primero</span></div></div></div>')


def c_ticket(pid, bg='chicle', k=0, pos='50% 50%'):
    return (f'<div class="z full dim tk" style="--b:var(--{bg});--f:var(--crema)">{pimg(pid, k, "zbgp", pos)}{st_top()}<div class="zc-in">{logo()}'
            f'<p class="zk1">tu lugar en la fila</p><div class="tk-t"><small>drop 02 · {esc(PR[pid][1].lower())}</small><b>#0214</b>'
            f'<span>invitá a 3 amigas y subís 50 lugares</span><i class="tk-bar"></i></div>{link_st("pasarle el link a una amiga")}</div></div>')


def c_ruleta(bg='uva', photo='media/s/brisa-tenista-abuela-v.jpg', pos='50% 50%'):
    sl = ['10%', 'envío', '15%', 'pinzas', '5%', 'caja', '20%', 'otra']
    seg = ''.join(f'<i style="--k:{k}"><b>{t}</b></i>' for k, t in enumerate(sl))
    return (f'<div class="z full rl" style="--b:var(--{bg});--f:var(--crema)"><img class="zbgp" src="{photo}" alt="" loading="lazy" style="object-position:{pos}">'
            f'{st_top()}<div class="zc-in top">{logo()}<p class="zk1">girá y ganá · todos ganan</p>'
            f'<div class="rl-w"><div class="rl-d">{seg}</div><span class="rl-p"></span></div></div>'
            f'<div class="zin rl-in"><span>tu WhatsApp</span><b>girar</b></div></div>')


def c_quiz(bg='menta'):
    opts = [('A', 'me agarra el calor en el subte'), ('B', 'mi escritorio es mi lugar'), ('C', 'mi cartera es un universo'), ('D', 'siempre estoy regalando')]
    o = ''.join(f'<span><b>{a}</b>{t}</span>' for a, t in opts)
    return (f'<div class="z qz" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">el test · 1 de 4</p>'
            f'<h4 class="zbig sm">¿qué cosita<br>sos?</h4><div class="qz-o">{o}</div><p class="zsm">al final: tu cosita y un 10% para llevártela</p></div></div>')


def c_guia(bg='chicle'):
    t = [('menos de $15.000', 'llaverito, pinzas, charm'), ('para el amigo invisible', 'brisita, rulos, reloj de arena'), ('para la que tiene todo', 'espejito, reloj flip'),
         ('para el escritorio', 'brisa, teclado, nube')]
    r = ''.join(f'<span><b>{a}</b>{b}</span>' for a, b in t)
    return (f'<div class="z gd" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">gratis · pdf de 12 páginas</p>'
            f'<h4 class="zbig sm">la guía<br>de regalos</h4><div class="gd-r">{r}</div>{link_st("mandámela por mail")}</div></div>')


def c_sorteo(pids, bg='mostaza'):
    ph = ''.join(f'<div class="zph card xs">{pimg(p)}</div>' for p in pids)
    return (f'<div class="z so" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">sorteo · cierra el domingo</p>'
            f'<h4 class="zdrop">ganate<br>el drop</h4><div class="zrow big">{ph}</div>'
            f'<p class="so-w">¿no ganaste? <b>15% igual</b></p>'
            f'<ol class="zsteps big"><li>seguinos</li><li>guardá este post</li><li>etiquetá a quien se lo regalarías</li></ol></div></div>')


def c_wall(pid, bg='lila'):
    return (f'<div class="z wp" style="--b:var(--{bg})">{pimg(pid, 1, "zbgp", "50% 40%")}<div class="wp-in"><b>9:41</b><small>jueves 11 de diciembre</small></div>'
            f'<div class="wp-f"><span>fondo de pantalla gratis</span><b>bajalo del link</b></div></div>')


def c_caja(bg='durazno'):
    it = [('llaverito', 'base'), ('rulos', '+'), ('espejo', '+')]
    r = ''.join(f'<div><div class="zph card xs">{pimg(p)}</div><b>{esc(PR[p][1])}</b></div>' for p, _ in it)
    return (f'<div class="z" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">armá tu caja</p>'
            f'<h4 class="zbig sm">elegí tres,<br>pagá dos</h4><div class="zrow t">{r}</div><p class="zsm">con moño, tarjeta escrita a mano y envío gratis</p>'
            f'{link_st("armar la mía")}</div></div>')


# ---------------------------------------------------------------- 3 · square posts and feed ads
def q_drop(pid, drop, bg, fg='tinta', k=0):
    return (f'<div class="q qd" style="--b:var(--{bg});--f:var(--{fg})"><span class="q-k">drop {drop}</span><h5>nuevo drop</h5>'
            f'<div class="qd-r"><div class="q-ph">{pimg(pid, k)}</div><span class="qd-b"><i></i><b>{money(PR[pid][2])}</b></span></div>'
            f'<span class="q-n">{esc(PR[pid][1])}</span></div>')


def q_photo(pid, line, bg, k=1, pos='50% 40%', dark=False, low=False):
    return (f'<div class="q ph{" dk" if dark else ""}{" low" if low else ""}" style="--b:var(--{bg})">{pimg(pid, k, "zbgp", pos)}<h5 class="q-on">{line}</h5>'
            f'<span class="q-n on">{esc(PR[pid][1])} · {money(PR[pid][2])}</span></div>')


def q_tele(pid, bg='pileta'):
    return (f'<div class="q tvq" style="--b:var(--{bg})"><p class="tv-k">oferta de televisión</p><h5>¡llame ya!</h5><div class="q-ph">{pimg(pid)}</div>'
            f'{burst(money(PR[pid][2]), "qb")}<b class="q-0800">0800-COSITAS</b></div>')


def q_quiero(pid, bg='menta', k=0):
    """the click-to-WhatsApp creative: the word to write is the headline"""
    return (f'<div class="q qq" style="--b:var(--{bg})"><span class="q-k">y te guardamos uno 24 h</span><h5>escribí<br><em>QUIERO</em></h5>'
            f'<div class="qq-r"><div class="q-ph">{pimg(pid, k)}</div><div class="qq-b">QUIERO<small>10:02 ✓✓</small></div></div>'
            f'<span class="q-n">{esc(PR[pid][0])} · {money(PR[pid][2])}</span></div>')


def q_vs(pid, bg='menta', photo='media/s/cinco-en-la-vidriera-v.jpg', pos='50% 60%'):
    return (f'<div class="q vs ph2" style="--b:var(--{bg})"><img class="zbgp" src="{photo}" alt="" loading="lazy" style="object-position:{pos}"><h5>lo barato<br>sale caro</h5><div class="vs-g"><div><small>la de la app de afuera</small><b>30 a 45 días</b><b>sin garantía</b><b>si falla, chau</b></div>'
            f'<div class="us"><small>la cosita</small><b>llega en 48 h</b><b>6 meses de garantía</b><b>te contestamos por WhatsApp</b></div></div>'
            f'<span class="q-n">{esc(PR[pid][1])} · 3 cuotas sin interés</span></div>')


def q_review(pid, quote, who, bg='lila'):
    return (f'<div class="q rv" style="--b:var(--{bg})"><span class="q-st">★★★★★</span><h5 class="rvq">“{quote}”</h5><span class="q-n">{who}</span>'
            f'<div class="q-ph sm">{pimg(pid)}</div></div>')


def q_count(pid, bg='tinta'):
    return (f'<div class="q qc" style="--b:var(--{bg});--f:var(--crema)"><span class="q-k">drop 02 · faltan</span>{count("00", "18", "04", ("días", "horas", "min"))}'
            f'<div class="q-ph qc-ph">{pimg(pid, 1)}<span class="qc-n">{esc(PR[pid][1])} · {money(PR[pid][2])}</span></div><span class="zln"><i>↗</i>activá el recordatorio</span></div>')


def ad_feed(sq, text, cta='Comprar', head='Cositas Lindas Co.', nxt='cinco-en-la-vidriera-h'):
    return (f'<div class="af"><div class="af-h">{flor("af-f", "var(--mostaza)")}<div><b>cositaslindas.co</b><small>Publicidad</small></div><i>···</i></div>'
            f'<div class="af-sq">{sq}</div><div class="af-c"><span>{esc(head)}</span><b>{cta}</b></div><p class="af-t"><b>cositaslindas.co</b> {text}</p>'
            f'<div class="af-nx"><div class="af-h"><i class="af-av"></i><div><b>flor.en.el.subte</b><small>Palermo</small></div><i>···</i></div>'
            f'<img src="media/s/{nxt}.jpg" alt="" loading="lazy"></div></div>')


# ---------------------------------------------------------------- 4 · mails (HTML, they scroll inside the phone)
def m_shell(subject, pre, blocks):
    from socio import mail_top
    return mail_top(esc(subject), esc(pre)) + f'<div class="roll"><div class="roll-t"><div class="em">{blocks}</div></div></div>'


def em_head(k='club cosita'):
    return f'<div class="em-top"><span>{k}</span><span>ver en el navegador</span></div><div class="em-l">{flor("em-f", "var(--mostaza)")}<b>Cositas Lindas Co.</b></div>'


def em_hero(title, line, bg, fg='tinta', kick=''):
    return (f'<div class="em-b" style="--b:var(--{bg});--f:var(--{fg})">{f"<small>{kick}</small>" if kick else ""}<h6>{title}</h6><p>{line}</p></div>')


def em_ph(pid, k=0, cls=''):
    return f'<div class="em-ph {cls}">{pimg(pid, k)}</div>'


def em_btn(t, bg='tinta'):
    return f'<span class="em-bt" style="--b:var(--{bg})">{t}</span>'


def em_p(t):
    return f'<p class="em-p">{t}</p>'


def em_grid(pids):
    return '<div class="em-g">' + ''.join(f'<div>{em_ph(p)}<b>{esc(PR[p][1])}</b><span>{money(PR[p][2])}</span></div>' for p in pids) + '</div>'


def em_foot():
    return '<div class="em-ft"><b>Cositas Lindas Co.</b><span>3 cuotas sin interés · envío gratis desde $50.000 · cambios 30 días</span><span>darse de baja</span></div>'


def mail(subject, pre, *blocks):
    return m_shell(subject, pre, em_head() + ''.join(blocks) + em_foot())


# the two drop shops, as photographic mockups with their links (owner 2026-12-03: "incluilas en el link de socio, mockupealas")
DROP_SHOPS = [('drop-v001.html', 'tienda de drops 1', 'la tienda de drops', 'Cuenta regresiva, góndola, guía de regalos, ruleta, la fila y el quiz, en una sola página.',
               [('foto-drop1-compu', 'en la compu y en el teléfono'), ('foto-drop1-tel', 'la home, la ruleta y los regalos')])]
if os.path.exists(os.path.join(HERE, S, 'foto-drop2-compu.jpg')):
    DROP_SHOPS.append(('drop-v002.html', 'tienda de drops 2', 'la tienda que es un juego', 'La ruleta salta como ventana al entrar, misiones, monedas, cajitas sorpresa y ofertas relámpago.',
                       [('foto-drop2-compu', 'en la compu y en el teléfono'), ('foto-drop2-tel', 'la palanca, la ruleta y los juegos')]))


def _vid(n, poster):
    return f'<video class="fill" src="{S}{n}" poster="{S}{poster}" muted loop playsinline autoplay preload="metadata" data-auto></video>'


def _title(href):
    import re
    try:
        t = re.search(r'<title>(.*?)</title>', open(os.path.join(HERE, href), encoding='utf-8').read(), re.S).group(1)
        return re.sub(r'^Cositas Lindas Co\.\s*·\s*|\s*[·|—-]\s*Cositas Lindas Co\.?$', '', t.strip()).strip()
    except Exception:
        return href


def shops():
    """Moving mockups (scroll videos in a laptop and a phone) + photo mockups + the link, for every drop shop."""
    from socio import laptop
    out = ''
    for href, k, t, d, fotos in DROP_SHOPS:
        n = href[6:9].lstrip('0')
        mv = ''
        if os.path.exists(os.path.join(HERE, S, f'drop{n}-desk.mp4')):
            mv = (f'<div class="dsh-mv"><div class="dsh-lp">{laptop(_vid(f"drop{n}-desk.mp4", f"drop{n}-desk.jpg"))}</div>'
                  f'<div class="dsh-ph">{phone(_vid(f"drop{n}-tel.mp4", f"drop{n}-tel.jpg"))}</div></div>')
        figs = ''.join(f'<figure class="pf" style="flex:1.5 1 0"><img src="{S}{f}.jpg" width="1536" height="1024" loading="lazy" alt="{c}"><figcaption class="mn">{c}</figcaption></figure>' for f, c in fotos)
        out += (f'<div class="dsh"><div class="dsh-t"><span class="mn">{k}</span><b>{t}</b><p>{d}</p><a class="bt1" href="{href}">Abrir {t} ↗</a></div>'
                f'{mv}<div class="pr">{figs}</div></div>')
    # every other drop shop (v003 onwards): a phone that scrolls the page, its name and the link
    import glob
    more = sorted(f for f in glob.glob(os.path.join(HERE, 'drop-v0[0-9][0-9].html')) if not f.endswith(('v001.html', 'v002.html')))
    if more:
        cards = ''
        for f in more:
            h = os.path.basename(f); n = h[6:9].lstrip('0')
            scr = _vid(f'drop{n}-tel.mp4', f'drop{n}-tel.jpg') if os.path.exists(os.path.join(HERE, S, f'drop{n}-tel.mp4')) else \
                (f'<img class="fill" src="{S}drop{n}-tel.jpg" alt="" loading="lazy">' if os.path.exists(os.path.join(HERE, S, f'drop{n}-tel.jpg')) else '')
            cards += (f'<figure>{phone(scr)}<div class="cp"><span class="mn">tienda {h[5:9]}</span><b>{esc(_title(h))}</b>'
                      f'<p><a class="bt1 sm" href="{h}">Abrir ↗</a></p></div></figure>')
        out += (f'<div class="dsh"><div class="dsh-t"><span class="mn">{len(more)} tiendas más</span><b>las otras tiendas de drops</b>'
                f'<p>Cada una con otro header y otra forma de mostrar las cositas. Todas se abren y se compran.</p></div><div class="g4">{cards}</div></div>')
    return out


# ---------------------------------------------------------------- sections
def sec_drops(sec):
    intro = ('<div class="dk-rules">' + ''.join(f'<div><span class="mn">{a}</span><b>{b}</b><p>{c}</p></div>' for a, b, c in [
        ('la regla', 'pocas unidades, fecha fija', 'Cada drop trae 40 a 80 de cada cosita. Abre un jueves a las 10 y no se repone hasta la próxima tanda: lo que se va, se va.'),
        ('la fila', 'primero la lista', 'Antes de cada drop se abre una lista. La lista entra 24 horas antes, con su código; el que invita amigas sube en la fila.'),
        ('el ritmo', 'uno por mes', 'Un drop chico por mes y uno grande por temporada. Entre drop y drop la tienda sigue vendiendo lo que queda, sin descuentos.'),
        ('el cierre', 'agotado se celebra', 'Cuando algo se agota se cuenta: "se fueron en 41 horas". El agotado vende el próximo drop mejor que cualquier anuncio.')]) + '</div>')
    cal = [('01', 'dic', 'los cinco ventiladores', 'ya está', ['brisa', 'cuellito', 'llaverito', 'pinzita'], 'mostaza'),
           ('02', 'ene', 'reloj flip y espejito', 'reservas abiertas', ['flip', 'espejo'], 'chicle'),
           ('03', 'feb', 'vuelta al escritorio', 'teclado, camarita, parlantito', ['teclado', 'camara', 'parlante'], 'pileta'),
           ('04', 'mar', 'pelo y cartera', 'rulos sin calor, neceser y agregados', ['rulos', 'neceser'], 'lila'),
           ('05', 'abr', 'la casa linda', 'cascada de humo y lámpara nube', ['incienso', 'nube'], 'menta'),
           ('06', 'may', 'las de barco', 'lava mini, medusa, hongo: preventa larga', ['lavamini', 'medusa', 'hongovidrio'], 'uva'),
           ('07', 'jul', 'vacaciones de invierno', 'cubos de valija y la alfombra', ['cubos', 'alfombra'], 'durazno'),
           ('08', 'ago', 'día de las infancias', 'la caja sorpresa: serie propia', ['blind'], 'mandarina'),
           ('09', 'sep', 'primavera en la mesa de luz', 'lámpara nube y hongo de vidrio, en pastel', ['nube', 'hongovidrio'], 'pasto'),
           ('10', 'oct', 'día de la madre', 'espejito, neceser y rulos: el combo de mamá', ['espejo', 'neceser', 'rulos'], 'chicle'),
           ('11', 'nov', 'me fundí en cositas', 'la guía de regalos y la caja sorpresa navideña', ['lavamini', 'blind', 'llaverito'], 'lila'),
           ('12', 'dic', 'vuelve el calor', 'los cinco ventiladores en colores nuevos', ['brisita', 'cuellito', 'pinzita'], 'mostaza')]
    calh = '<div class="dk-cal">' + ''.join(
        f'<article style="--b:var(--{bg})"><div class="dk-ph">' + ''.join(pimg(p) for p in ps) + f'</div><span class="mn">drop {n} · {m}</span><b>{t}</b><p>{d}</p></article>'
        for n, m, t, d, ps, bg in cal) + '</div>'
    st = [
        fig(s_nuevo('espejo', '02', 'jueves 15 · 10 h', 'chicle'), 'historia 1', 'nuevo drop', 'el anuncio: grande, centrado, en mayúscula, y la cosita con su precio'),
        fig(s_club('espejo', 'uva'), 'historia 2', '24 horas antes', 'el club entra primero: el espejito gira dentro de la flor del logo'),
        fig(s_cuenta('flip', '02', 'tinta'), 'historia 3', 'la cuenta regresiva', 'sobre la foto grande, con el recordatorio de Instagram'),
        fig(s_line(['flip', 'espejo', 'rulos', 'neceser'], '02', 'lo que trae', 'crema'), 'historia 4', 'todo el drop', 'las cuatro cositas con precio, para que nadie pregunte'),
        fig(s_quedan('espejo', 14, 'mostaza'), 'historia 5', 'quedan 14', 'el número real, actualizado: el apuro es verdad'),
        fig(s_agotado('cuellito', 'menta'), 'historia 6', 'agotado', 'se festeja y se pasa a la lista de la vuelta'),
        fig(s_volvio('cuellito', 'pileta'), 'historia 7', 'volvió', 'la reposición: primero la lista, después todos'),
        fig(s_full('brisita', '01', 'tinta', k=1, pos='50% 45%'), 'historia 8', 'foto entera', 'la foto de campaña manda y "nuevo drop" va en la pared libre'),
    ]
    st2 = [
        fig(s_nuevo('espejo', '02', 'jueves 15 · 10 h', 'chicle', 'crema', 0, photo='flor', sky='cielo-rosa'), 'drop 02', 'en la flor, con cielo', 'el espejito dentro de la flor del logo, sobre el cielo de las fotos de campaña'),
        fig(s_nuevo('camara', '03', 'jueves 12 de febrero', 'pileta', 'tinta', sky='cielo-azul'), 'drop 03', 'nuevo drop · camarita', 'la vuelta al escritorio, sobre el cielo de campaña'),
        fig(s_nuevo('flip', '02', 'jueves 15 · 10 h', 'menta', 'tinta', 1, photo='flor'), 'drop 02', 'en la flor · reloj flip', 'la flor gira; la foto queda derecha'),
        fig(s_nuevo('teclado', '03', 'jueves 12 de febrero', 'mostaza'), 'drop 03', 'nuevo drop · teclado', 'el Brisa del escritorio'),
        fig(s_nuevo('lavamini', '06', 'preventa hasta el 30/4', 'lila', 'crema', 0, photo='flor', sky='cielo-lila'), 'drop 06', 'en la flor · lava mini', 'va por barco: se reserva con seña'),
        fig(s_club_full('espejo', 'uva', 2), 'drop 02', '24 horas antes, foto grande', 'la foto entera manda; el código, en una tarjeta abajo'),
        fig(s_nuevo('medusa', '06', 'preventa hasta el 30/4', 'pileta', 'crema', 0, photo='flor', sky='cielo-azul'), 'drop 06', 'en la flor · medusa', 'el cielo azul de la campaña del Brisa'),
        fig(s_nuevo('espejo', '02', 'jueves 15 · 10 h', 'lila', 'tinta', 1, photo='tall'), 'drop 02', 'nuevo drop · foto alta', 'la foto de ambiente, en alto, para ver el espejito puesto'),
    ]
    sq = [q_drop('espejo', '02', 'chicle'), q_drop('flip', '02', 'menta'), q_drop('camara', '03', 'pileta'), q_drop('medusa', '06', 'uva', 'crema'),
          q_count('espejo'), q_photo('cuellito', 'se fueron en<br>41 horas', 'tinta'), q_drop('neceser', '04', 'lila'), q_drop('hongovidrio', '06', 'mostaza')]
    sqh = '<div class="qg">' + ''.join(f'<div class="qw">{q}</div>' for q in sq) + '</div>'
    body = (intro + shops() + '<h3 class="sub">el calendario: un drop por mes</h3>' + calh +
            '<h3 class="sub">las ocho historias de cada drop</h3><div class="g4">' + ''.join(st) + '</div>'
            '<h3 class="sub">"nuevo drop", con cada cosita</h3><div class="g4">' + ''.join(st2) + '</div>'
            '<h3 class="sub">y en el feed</h3>' + sqh)
    return sec('drops', 9, 'cómo se dropea', 'nuevo drop, grande y centrado',
               'La tienda vende por tandas: cada mes una fecha, pocas unidades, la lista primero y el agotado a la vista. '
               'Cada drop tiene las mismas ocho historias, sus posts y sus mails; cambian la cosita, el color y la fecha.', body, 'papel')


# ---------------------------------------------------------------- campaign 05 · gift guides ("por esto no llego a fin de mes")
GP = 'media/s/'


def c_gasto(pids, bg='chicle'):
    """the confession: a supermarket ticket of everything you bought as gifts"""
    rows = ''.join(f'<li>{pimg(p, 0, "gx-ti")}<span>{esc(PR[p][1]).upper()}</span><b>{money(PR[p][2])}</b></li>' for p in pids)
    return (f'<div class="z gx" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<h4 class="gx-h">por esto no llego a fin de mes</h4>'
            f'<div class="gx-tk"><p>COSITAS LINDAS CO. · TICKET 0001<br>REGALOS DE DICIEMBRE</p><ul>{rows}</ul>'
            f'<p class="gx-tot"><span>TOTAL</span><b>lo vale</b></p><p>GRACIAS POR SU COMPRA · VUELVA PRONTO</p></div>'
            f'{link_st("la guía de regalos")}</div></div>')


def c_puntaje(pids, who='la suegra', line='regalos que te suben el puntaje', bg='lila'):
    cells = ''.join(f'<span class="gx-c">{pimg(p)}<i>{money(PR[p][2])}</i><em>+{(10, 25, 15, 50)[k % 4]}</em></span>' for k, p in enumerate(pids))
    return (f'<div class="z gx" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">guía de regalos · {who}</p>'
            f'<h4 class="gx-h sm">{line}</h4><div class="gx-g">{cells}</div>{link_st("ver los ocho")}</div></div>')


def c_quien(bg='mostaza'):
    T = [('mamá', 'brisa-pronostico-en-el-living-v.jpg', '50% 30%'), ('tu amiga', 'cuellito-baile-en-la-fila-v.jpg', '50% 25%'),
         ('el de la oficina', 'brisita-siesta-de-escritorio-v.jpg', '50% 45%'), ('el que tiene todo', 'llaverito-joyero-v.jpg', '50% 50%')]
    cells = ''.join(f'<span class="gx-q"><img src="{GP}{f}" alt="" loading="lazy" style="object-position:{pos}"><b>{t}</b></span>' for t, f, pos in T)
    return (f'<div class="z gx" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<h4 class="gx-h">¿para quién es?</h4>'
            f'<div class="gx-g q4">{cells}</div><p class="gx-s">tocá y te armamos la lista</p></div></div>')


def q_lista(pid, n, title, bg, k=0, fg='tinta'):
    return (f'<div class="q gxl" style="--b:var(--{bg});--f:var(--{fg})"><b class="gxl-n">{n}</b><h5>{title}</h5><div class="q-ph">{pimg(pid, k)}</div>'
            f'<span class="q-n">guía de regalos · cositas lindas</span></div>')


def q_saves(pid, n='1.011', bg='crema'):
    return (f'<div class="q gxs" style="--b:var(--{bg})"><div class="q-ph big">{pimg(pid)}<span class="gxs-h">♥</span></div>'
            f'<span class="q-n">♥ {n} lo guardaron esta semana</span><span class="q-k">{esc(PR[pid][1])} · {money(PR[pid][2])}</span></div>')


# campaign 06 · el museo de las cositas: the campaign photo whole, a museum label on the free floor (2026-12-03)
def c_museo(photo, sala, obra, title, mat, price, pos='50% 50%', side='l'):
    return (f'<div class="z mu"><img class="zbgp" src="media/s/{photo}-v.jpg" alt="" loading="lazy" style="object-position:{pos}">{st_top(ad=True)}'
            f'<span class="mu-s">museo de las cositas · sala {sala}</span>'
            f'<div class="mu-c {side}"><small>obra nº {obra}</small><b>{title}</b><p>{mat}</p><i></i><span>colección Cositas Lindas Co.</span><em>{price}</em></div></div>')


def q_museo(photo, obra, title, mat, price, pos='50% 70%', side='l'):
    return (f'<div class="q mu qmu"><img class="zbgp" src="media/s/{photo}-v.jpg" alt="" loading="lazy" style="object-position:{pos}">'
            f'<div class="mu-c {side}"><small>obra nº {obra}</small><b>{title}</b><p>{mat}</p><em>{price}</em></div></div>')


# campaign 07 · me fundí en cositas (2026-12-03): the gift categories put to the test, as a card statement, excuses and a test
def c_resumen(pids, bg='pileta'):
    rows = ''.join(f'<li>{pimg(p, 0, "rs-ti")}<span>{d}<br><em>{esc(PR[p][1]).upper()} · CUOTA 1/3</em></span><b>{money(round(PR[p][2] / 3 / 100) * 100)}</b></li>'
                   for d, p in zip(['02/12', '05/12', '09/12', '14/12'], pids))
    return (f'<div class="z rs dots" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">resumen de tarjeta · diciembre</p>'
            f'<h4 class="rs-h">me fundí<br>en cositas</h4><div class="rs-c"><ul>{rows}</ul><p class="rs-t"><span>pago mínimo</span><b>una sonrisa</b></p></div>'
            f'{link_st("en 3 cuotas sin interés")}</div></div>')


def c_excusas(bg='mostaza'):
    E = [('era para regalar', 'combo-regalo-v.jpg', '50% 55%'), ('eran 3 cuotas', 'llaverito-bolso-de-marea-v.jpg', '50% 60%'),
         ('hacía 38°', 'brisa-cielo-de-mediodia-v.jpg', '50% 45%'), ('quedaban 14', 'cinco-en-la-vidriera-v.jpg', '50% 60%')]
    rows = ''.join(f'<li><img src="{GP}{f}" alt="" loading="lazy" style="object-position:{pos}"><b>{t}</b></li>' for t, f, pos in E)
    return (f'<div class="z ex dots" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">elegí tu excusa</p>'
            f'<h4 class="rs-h sm">excusas para<br>comprarte una cosita</h4><ul class="ex-l">{rows}</ul>{link_st("usar la mía")}</div></div>')


def c_dilapido(bg='chicle'):
    O = [('A', 'me queda para el súper', 'llaverito', 9900), ('B', 'me queda para el bondi', 'brisita', 19900), ('C', 'no me queda nada', 'lavamini', 39900)]
    rows = ''.join(f'<li><i>{a}</i><span>{t}</span>{pimg(p, 0, "dlp-ti")}<b>{money(n)}</b></li>' for a, t, p, n in O)
    return (f'<div class="z dlp dots" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">test · 1 pregunta</p>'
            f'<h4 class="rs-h sm">¿cuánto te queda<br>del sueldo?</h4><ul class="dlp-l">{rows}</ul><p class="zsm">tocá y te decimos qué cosita te toca</p></div></div>')


# campaign 08 · el horóscopo cosita: one sign, one campaign photo, one cosita, every Monday
def c_horo(sign, dates, photo, pos, pid, line, bg):
    return (f'<div class="z ho" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">horóscopo cosita · semana del 8</p>'
            f'<h4 class="ho-h">{sign}</h4><span class="ho-d">{dates}</span><div class="zph card ho-ph"><img src="{GP}{photo}" alt="" loading="lazy" style="object-position:{pos}"></div>'
            f'<p class="ho-l">{line}</p><span class="ho-p">tu cosita: <b>{esc(PR[pid][1])} · {money(PR[pid][2])}</b></span></div></div>')


def em_img(f, pos='50% 50%', ratio='4/3'):
    return f'<div class="em-ph wide" style="aspect-ratio:{ratio}"><img src="{GP}{f}" alt="" loading="lazy" style="object-position:{pos}"></div>'


def em_tiles(T):
    return '<div class="em-g">' + ''.join(f'<div>{em_img(f, pos, "1")}<b>{t}</b></div>' for t, f, pos in T) + '</div>'


def em_stmt(pids):
    rows = ''.join(f'<li><span>{esc(PR[p][1])}</span><b>{money(round(PR[p][2] / 3 / 100) * 100)} x 3</b></li>' for p in pids)
    return f'<div class="em-st2"><small>resumen de diciembre</small><ul>{rows}</ul><p><span>pago mínimo</span><b>una sonrisa</b></p></div>'


def sec_campanas(sec):
    C = [
        ('llame ya', 'el infomercial', 'Como la tele de las tres de la tarde: estrellas, "pero espere, hay más", el 0800. El chiste hace que se comparta, y el precio está siempre a la vista.', 'pileta',
         [c_tele('brisa'), c_tele2('cuellito'), c_tele3('cuellito')]),
        ('todo por dos pesos', 'la liquidación de esquina', 'Carteles fluo de bazar, cinta y precio con fibrón. Lo barato con gracia: ideal para el llaverito, las pinzas y los combos.', 'mandarina',
         [c_bazar(['llaverito', 'brisita', 'pinzita', 'rulos']), c_cartel('llaverito', 'llaverito<br>ventilador', '$9.900', 'pasto'), c_cartel('rulos', 'rulos<br>sin calor', '$19.900', 'chicle')]),
        ('clasificados', 'el diario del jueves', 'Avisos en columna, como el diario de antes: una cosita por aviso, con precio y un chiste. Se lee como un juego.', 'durazno',
         [c_clasif([('espejo', 'VENDO espejito ondulado', 'Sin uso. Ideal tocador. Te devuelve la mejor versión.'), ('flip', 'RELOJ de los 70', 'Funciona. Hace clac. Pastel.'),
                    ('camara', 'CAMARITA', 'Saca fotos con grano. No las podés editar, y está bien.'), ('neceser', 'NECESER nube', 'Entra todo. Se aplasta en la valija.')]),
          c_busca('espejo'), c_busca('lavamini', 'lila')]),
        ('pronóstico extendido', 'el clima vende', 'Los días de calor fuerte (más de 32°) se prenden solos los anuncios de ventiladores, con el pronóstico como pieza.', 'cielo',
         [c_pron('cuellito'), c_pron('brisita', 'cielo-rosa', 0, '37°', 'viernes'), c_pron('pinzita', 'cielo-lila', 0, '34°', 'jueves')]),
        ('por esto no llego a fin de mes', 'la guía de regalos', 'La confesión de todo el que regala: el ticket de lo que compraste para los demás. Abajo, guías por persona, por ocasión, por plata y por onda, '
         'cada una con su título con chiste ("8 regalos para el que tiene todo, menos esto"). Sale en noviembre y vuelve para el Día de la Madre, San Valentín y el amigo invisible.', 'lila',
         [c_gasto(['espejo', 'lavamini', 'camara', 'llaverito']), c_puntaje(['incienso', 'espejo', 'nube', 'brisa']), c_quien()]),
        ('el museo de las cositas', 'arte que sopla', 'La foto de campaña entera, como una obra, y al lado el cartelito de museo: número de obra, título, "materiales" con chiste y el precio. '
         'Deja que la foto haga todo el trabajo y vende sin parecer anuncio.', 'cielo',
         [c_museo('cinco-en-el-cielo', 1, 3, 'Cinco ventiladores en el Olimpo, 2027', 'Plástico, viento y batería USB-C. Los dioses también transpiran.', 'desde $9.900', '50% 50%'),
          c_museo('cuellito-cielo-rosa', 2, 14, 'El cuellito descansa', 'Ventilador de cuello sobre pedestal de terciopelo. Manos libres.', '$29.900', '50% 50%', 'r'),
          c_museo('marca-en-hielo', 3, 22, 'Naturaleza muerta con cereza', 'Hielo, cereza y guante de charol. Lo frío es la idea.', 'desde $9.900', '50% 50%')]),
        ('me fundí en cositas', 'las categorías, a prueba', 'Las guías de regalo convertidas en chiste: el resumen de la tarjeta (pago mínimo: una sonrisa), las excusas para comprarse algo '
         'y un test de una pregunta. Cada pieza lleva a una guía distinta y medimos cuál vende más: así sabemos qué categoría poner arriba en la tienda.', 'pileta',
         [c_resumen(['espejo', 'lavamini', 'camara', 'neceser']), c_excusas(), c_dilapido()]),
        ('el horóscopo cosita', 'todos los lunes', 'Un signo, una foto de campaña y la cosita que le toca. Se comparte solo (todos mandan el suyo) y usa las fotos enteras.', 'uva',
         [c_horo('leo', '23 de julio – 22 de agosto', 'brisita-gafas-espejadas-v.jpg', '50% 35%', 'brisita', 'Esta semana brillás. Que no te agarre el calor sin tu brisita.', 'mostaza'),
          c_horo('géminis', '21 de mayo – 20 de junio', 'cuellito-llamada-absurda-v.jpg', '50% 40%', 'cuellito', 'Hablás por dos teléfonos. Manos libres, cuello fresco.', 'chicle'),
          c_horo('tauro', '20 de abril – 20 de mayo', 'un-postre-con-marca-v.jpg', '50% 45%', 'llaverito', 'Te merecés el postre y el aire. Las dos cosas.', 'menta')]),
    ]
    out = ''
    for k, (t, kick, d, bg, pcs) in enumerate(C, 1):
        out += (f'<article class="cmp" style="--fb:var(--{bg})"><div class="cmp-h"><span class="mn">campaña {k:02d} · {kick}</span><b>{t}</b><p>{d}</p></div>'
                f'<div class="tr">' + ''.join(phone(p) for p in pcs) + '</div></article>')
    sq = [q_tele('brisa'), q_tele('cuellito', 'chicle'), q_vs('brisita'), q_review('espejo', 'me lo regalaron y ahora me miro más', 'Cami, Rosario'),
          q_review('cuellito', 'en el subte sos la persona más fresca', 'Flor, CABA', 'mostaza'), q_photo('teclado', 'teclas<br>de antes', 'tinta', 1, '50% 60%', dark=True), q_tele('llaverito', 'mandarina'), q_photo('llaverito', 'chiquito,<br>pero sopla', 'pileta', 1, '50% 30%'),
          q_lista('medusa', '8', 'regalos para el que tiene todo<br>(menos esto)', 'uva', fg='crema'), q_lista('llaverito', 'hasta 20 lucas', 'quedás bien y llegás a fin de mes', 'mostaza'),
          q_saves('lavamini'), q_lista('flip', '8', 'regalos para el escritorio de al lado', 'menta'),
          q_museo('llaverito-tetris', 7, 'El llaverito encaja', 'Encastre de goma eva y aire portátil.', '$9.900', '50% 78%'),
          q_museo('pinzita-batalla-de-mesa', 9, 'Damas con viento a favor', 'La pinzita, de visitante.', '$29.900', '50% 55%', 'r'),
          q_museo('zapato-en-bandeja', 12, 'Servido en bandeja', 'El brisa y un zapato rojo. Se sirve frío.', '$44.900', '50% 30%', 'l t'),
          q_museo('pinzita-vermut', 15, 'Vermut con viento', 'La pinzita en la hora del aperitivo.', '$29.900', '50% 80%', 'l t')]
    out += '<h3 class="sub">las mismas campañas, en cuadrado</h3><div class="qg">' + ''.join(f'<div class="qw">{q}</div>' for q in sq) + '</div>'
    return sec('campanas', 11, 'campañas creativas', 'llame ya: 0800-cositas',
               'Ocho campañas con chiste, para que la gente las comparta. Toman formas que todo el mundo conoce: el infomercial, el cartel del bazar, '
               'los clasificados, el pronóstico, la guía de regalos, el museo, el resumen de la tarjeta y el horóscopo. Siempre con la cosita en foto y el precio a la vista.', '<div class="cmps">' + out + '</div>', 'crema')


def sec_imanes(sec):
    L = [
        (c_ticket('espejo'), 'la fila con número', 'Al anotarse para el drop, cada una recibe su lugar. Si invita amigas, sube. Hace crecer la lista sola.', 'de 3 a 5 contactos nuevos por cada anotada que comparte'),
        (c_ruleta(), 'la ruleta', 'Un giro a cambio del WhatsApp. Premios chicos (5 a 20%, envío, unas pinzas); todos ganan algo.', 'la que más contactos junta: 8 a 15% de las visitas'),
        (c_quiz(), '¿qué cosita sos?', 'Un test de cuatro preguntas. Al final, la cosita que te toca y un 10% para llevártela.', 'sirve para saber qué le gusta a cada una y mandarle eso'),
        (c_guia(), 'la guía de regalos', 'Un PDF lindo, por precio y por persona. Se pide con el mail; sale en noviembre y en junio.', 'el imán de temporada: Navidad, Reyes, Día de la Madre'),
        (c_sorteo(['flip', 'espejo', 'camara']), 'el sorteo del drop', 'Se sortea el drop entero entre quienes siguen, guardan y etiquetan. Al que no gana le llega un 15% por 48 horas.', 'una vez por trimestre: deja seguidores, contactos y ventas'),
        (c_wall('cuellito'), 'fondos de pantalla', 'Las fotos de campaña como fondo de pantalla, gratis, a cambio del mail.', 'barato de hacer: las fotos ya las tenemos'),
        (c_caja(), 'armá tu caja', 'Elegís tres y pagás dos, con moño y tarjeta. Sube el ticket y se convierte en el regalo fácil.', 'el promedio de compra pasa de una a tres cositas'),
        (s_club_full('espejo', 'pasto', 2), 'el club cosita', 'El club entra antes a cada drop y tiene 10% en la primera compra. Es la base de todo.', 'meta: 1.000 del club antes del drop 03'),
    ]
    g = '<div class="g4">' + ''.join(f'<figure>{phone(p)}<div class="cp"><span class="mn">imán {k:02d}</span><b>{t}</b><p>{d}</p><p class="cp-n">{n}</p></div></figure>'
                                     for k, (p, t, d, n) in enumerate(L, 1)) + '</div>'
    return sec('imanes', 12, 'cómo juntamos contactos', 'ocho formas de llenar la lista',
               'La lista (mail y WhatsApp) es lo único que es nuestro: Instagram cambia, la lista no. Cada drop se vende primero ahí. '
               'Estos son los ganchos para que la gente deje sus datos con ganas.', g, 'menta')


def sec_gtm(sec):
    T = [('día −21', 'elegir y medir', 'puerta falsa de la cosita y anuncio de prueba con USD 50; si pasa el 8% de reservas, se pide'),
         ('día −14', 'abrir la lista', 'la fila con número, la ruleta y el post "se busca"; 15 creadoras reciben la cosita'),
         ('día −7', 'calentar', 'historias de pistas, encuesta del color, mail "algo llega el jueves", cuenta regresiva en el perfil'),
         ('día −1', 'el club entra', 'mail y WhatsApp al club con el código de 24 horas; las creadoras publican'),
         ('día 0 · 10 h', 'nuevo drop', 'mail, WhatsApp, ocho historias, tres posts; anuncios a la lista y a quien nos vio'),
         ('día +2', 'quedan', 'historia y mail con el número real; anuncio "quedan" a quien dejó el carrito'),
         ('día +7', 'agotado o último aviso', 'si se agotó: se festeja y se abre la lista de la vuelta; si no, combo con la cosita del drop anterior'),
         ('día +14', 'aprender', 'qué vendió, a qué hora y con qué pieza; la reseña de las primeras compradoras va al próximo drop')]
    tl = '<ol class="gt-t">' + ''.join(f'<li><span class="mn">{a}</span><b>{b}</b><p>{c}</p></li>' for a, b, c in T) + '</ol>'
    P = [('la lista primero', 'Cada drop se vende primero a la lista (mail + WhatsApp). Los anuncios llegan después, para llenar lo que queda.', 'pasto'),
         ('creadoras con código', '15 a 20 creadoras chicas (5 a 50 mil seguidores) por drop: reciben la cosita y un código con 10%; cobran 10% de lo que venden.', 'chicle'),
         ('amiga trae amiga', 'Cada compradora tiene un link: su amiga recibe 10% y ella, 10% en la próxima. El que más trae, gana el próximo drop.', 'mostaza'),
         ('la caja de regalo', 'Toda cosita se puede pedir en caja con moño y tarjeta. En diciembre, mayo (madre) y agosto (infancias) es lo que más vende.', 'durazno'),
         ('el combo del drop', 'La cosita nueva + una de antes, con 10%: así sale lo que sobró del drop anterior sin rematarlo.', 'pileta'),
         ('regalos de empresa', 'Las cositas para fin de año de oficinas: 20 a 200 unidades con la tarjeta de la empresa. Un mail a 50 empresas chicas en noviembre.', 'lila'),
         ('la feria y la vidriera', 'Un puesto en dos ferias de diseño por temporada y cositas en consignación en tres locales de regalos. Fotos y contactos para la lista.', 'menta'),
         ('preventa por barco', 'Lo que pesa (lavas, alfombra, medusa) se vende antes de traerlo: seña del 30%, llega en 60 a 75 días, con 15% off por esperar.', 'uva'),
         ('reseñas con foto', 'A los 7 días de recibir, un mail pide la reseña con foto y regala 10%. Las fotos de clientas son los mejores anuncios.', 'mandarina'),
         ('WhatsApp de la tienda', 'Un canal de difusión para los avisos del drop (no un grupo): llega más que el mail y se lee en minutos.', 'pasto'),
         ('el archivo de drops', 'En la tienda, una página con todos los drops pasados y "agotado": muestra que las cosas se van y da ganas de entrar a la lista.', 'tinta'),
         ('mercado libre, después', 'Lo que ya se probó en la tienda se sube a Mercado Libre con precio más alto: llega a otra gente sin pelearle a la propia tienda.', 'mostaza')]
    pl = '<div class="gt-p">' + ''.join(f'<div style="--b:var(--{c})"><span class="mn">jugada {k:02d}</span><b>{a}</b><p>{b}</p></div>' for k, (a, b, c) in enumerate(P, 1)) + '</div>'
    B = [('lista y club', 'mail + WhatsApp', '0', 'ventas de la lista: 40% del drop'), ('creadoras', '15 cositas + 10% de comisión', 'USD 250', 'ventas con código'),
         ('anuncios a la lista y retargeting', 'Meta', 'USD 300', 'costo por compra < USD 9'), ('anuncios a público frío', 'Meta, dos campañas', 'USD 450', 'clic > 1% · carrito > 5%'),
         ('cajas y moños', 'regalo', 'USD 120', '30% de las compras en caja'), ('sorteo', 'el drop entero', 'USD 80', '+1.500 seguidores')]
    bt = ('<div class="gt-b"><div class="gt-bh"><span>en qué</span><span>dónde</span><span>por drop</span><span>cuándo anda</span></div>'
          + ''.join(f'<div><b>{a}</b><span>{b}</span><span>{c}</span><span>{d}</span></div>' for a, b, c, d in B) + '<div class="gt-tot"><b>por drop</b><span></span><span>USD 1.200</span><span>para vender 240 cositas, unos USD 4.000</span></div></div>')
    body = ('<h3 class="sub first">cada drop, día por día</h3>' + tl + '<h3 class="sub">doce jugadas para salir a vender</h3>' + pl
            + '<h3 class="sub">la plata de un drop</h3>' + bt)
    return sec('mercado', 13, 'cómo salimos a vender', 'el plan de cada drop',
               'Del día −21 al +14, y las doce jugadas que se repiten. Los números son el punto de partida para el primer drop; '
               'después se ajustan con lo que diga la tabla de KPIs.', body, 'mostaza')


def sec_mails(sec):
    M = [
        ('bienvenida 1 · al toque', 'Bienvenida al club (adentro hay un 10%)', 'Tu código y cómo funcionan los drops',
         [em_hero('ya sos del club', 'Entrás 24 horas antes a cada drop, y tu primer pedido tiene 10% con este código.', 'mostaza', kick='club cosita'),
          '<div class="em-code"><small>tu código</small><b>CLUB10</b></div>',
          em_p('<b>¿Cómo funciona?</b> Cada mes traemos pocas cositas lindas. Cuando abre un drop, te escribimos primero a vos. Lo que se agota, se agota.'),
          em_grid(['brisa', 'cuellito', 'llaverito', 'pinzita']), em_btn('Ver lo que hay hoy')]),
        ('bienvenida 2 · día 2', 'Por qué traemos tan poquito', 'La historia de la tienda en un minuto',
         [em_ph('brisita', 1, 'wide'), em_hero('pocas, lindas y elegidas', 'Probamos cada cosita antes de traerla y pedimos pocas. Si una pica, la volvemos a traer; si no, no.', 'papel'),
          em_p('Por eso a veces algo se agota en dos días: no es marketing, es que trajimos 60.'), em_btn('Anotarme en el próximo drop', 'chicle')]),
        ('drop · día −3', 'Algo llega el jueves', 'Te dejamos una pista',
         [em_hero('algo llega<br>el jueves', 'Es chiquito, es ondulado y te va a devolver la mejor versión de vos.', 'tinta', 'crema', 'drop 02 · pista'),
          em_ph('espejo', 0, 'blur'), em_p('El club entra el <b>miércoles a las 10</b>, con su código. El resto, el jueves.'), em_btn('Poner el recordatorio', 'chicle')]),
        ('drop · día 0', 'NUEVO DROP: el espejito y el reloj flip', 'Ya están, y son 60 de cada uno',
         [em_hero('nuevo<br>drop', 'El espejito ondulado y el reloj flip, en rosa, cielo y manteca. Sesenta de cada uno.', 'chicle', kick='drop 02 · ya está'),
          em_grid(['espejo', 'flip']), em_p('3 cuotas sin interés · envío gratis desde $50.000 · llegan en caja'), em_btn('Ver el drop')]),
        ('drop · día +2', 'Quedan 14 espejitos', 'Y el reloj flip en manteca ya no está',
         [em_hero('quedan<br>14', 'Del espejito rosa quedan 14. El reloj flip manteca se agotó en 41 horas.', 'mostaza', kick='drop 02'),
          em_ph('espejo'), em_btn('Llevarme el mío')]),
        ('drop · agotado', 'Se agotó (y te contamos qué sigue)', 'La lista de la vuelta ya está abierta',
         [em_ph('cuellito', 1, 'wide stamp'), em_hero('agotado', 'Gracias. El cuellito se fue en cinco días. La próxima tanda llega en febrero, y la lista entra primero.', 'menta'),
          em_btn('Anotarme para la vuelta')]),
        ('carrito · 1 hora', 'Te quedó algo en el carrito', 'Y quedan pocas',
         [em_hero('¿te lo<br>guardo?', 'Lo dejaste en el carrito. Te lo guardamos hasta mañana a las 10; después vuelve a la tienda.', 'lila'),
          em_grid(['brisita', 'espejo']), em_p('Si tenés una duda, escribinos por WhatsApp y te contesta una persona.'), em_btn('Terminar la compra')]),
        ('después · día 7', '¿Cómo te llevás con tu cosita?', 'Una foto y te regalamos 10%',
         [em_hero('¿cómo te<br>llevás?', 'Mandanos una foto con tu cosita y una reseña de dos líneas. Te regalamos 10% para la próxima.', 'pileta', 'crema'),
          '<div class="em-st">★★★★★</div>', em_btn('Dejar mi reseña')]),
        ('campaña · llame ya', '¡LLAME YA! (o escriba, que es 2026)', 'Pero espere… hay más',
         [f'<div class="em-tv">{c_tele("brisa")}</div>', em_p('Solo por este jueves: <b>llévese el segundo a mitad de precio</b>. No se vende en bazares. Operadoras esperando (somos nosotras).'),
          em_btn('Llamar ya (al carrito)', 'pileta')]),
        ('drop · día −1', 'Entrás mañana, 24 horas antes', 'Tu código del club para el drop 02',
         [em_hero('mañana<br>entrás vos', 'El drop 02 abre mañana a las 10 solo para el club. El resto entra el jueves. Son 60 de cada uno.', 'uva', 'crema', 'solo club cosita'),
          '<div class="em-code"><small>tu código, vale 24 horas</small><b>CLUB24</b></div>', em_grid(['espejo', 'flip']), em_btn('Poner la alarma', 'chicle')]),
        ('la vuelta · restock', 'Volvió el cuellito (vos primero)', 'Estabas en la lista: tenés 24 horas antes que el resto',
         [em_hero('volvió', 'El cuellito volvió en blanco, beige y verde. Como estabas en la lista, entrás 24 horas antes que el resto.', 'pileta', 'crema', 'la lista de la vuelta'),
          em_ph('cuellito', 1, 'wide'), em_btn('Llevarme el mío')]),
        ('campaña · me fundí', 'Tu resumen de diciembre (no te asustes)', 'Pago mínimo: una sonrisa',
         [em_hero('me fundí<br>en cositas', 'Tranqui: todo en 3 cuotas sin interés. Acá está tu resumen, y la guía para no fundirte más (o sí).', 'pileta', 'crema'),
          em_stmt(['espejo', 'lavamini', 'camara']), em_btn('Ver la guía por precio')]),
        ('campaña · horóscopo', 'Leo, esta semana brillás', 'Y tu cosita es la brisita',
         [em_img('brisita-gafas-espejadas-h.jpg', '50% 40%'), em_hero('cada signo,<br>su cosita', 'Leo: brillás. Géminis: hablás por dos. Tauro: te merecés el postre. Cada signo tiene su cosita.', 'mostaza'),
          em_btn('Ver mi signo')]),
        ('campaña · museo', 'Abrió el museo de las cositas', 'Entrada libre, obras desde $9.900',
         [em_img('cinco-en-el-cielo-h.jpg', '50% 50%'), em_hero('el museo<br>de las cositas', 'Cinco ventiladores en el Olimpo, el cuellito sobre terciopelo y una naturaleza muerta con cereza. Todo a la venta.', 'cielo'),
          em_btn('Entrar al museo', 'uva')]),
        ('regalos · por persona', '¿Para quién es?', 'Mamá, tu amiga, el de la oficina y el que tiene todo',
         [em_hero('¿para<br>quién es?', 'Elegí a la persona y te mandamos la lista: ocho cositas para cada una, con caja y moño.', 'lila'),
          em_tiles([('mamá', 'brisa-pronostico-en-el-living-v.jpg', '50% 30%'), ('tu amiga', 'cuellito-baile-en-la-fila-v.jpg', '50% 25%'),
                    ('el de la oficina', 'brisita-siesta-de-escritorio-v.jpg', '50% 45%'), ('el que tiene todo', 'llaverito-joyero-v.jpg', '50% 50%')]),
          em_btn('Armar mi lista')]),
        ('regalos · noviembre', 'La guía de regalos (por precio y por persona)', 'Para el amigo invisible, la suegra y vos',
         [em_hero('la guía<br>de regalos', 'Por precio y por persona, con caja y moño. Pedí hasta el 20 y llega antes de Navidad.', 'chicle'),
          em_grid(['llaverito', 'rulos', 'espejo', 'flip']), em_btn('Ver la guía')]),
    ]
    g = '<div class="g4">' + ''.join(f'<figure>{phone(mail(s, p, *b), "", True)}{cap(f"mail {k:02d} · {n}", s, p)}</figure>' for k, (n, s, p, b) in enumerate(M, 1)) + '</div>'
    flows = [('bienvenida', '3 mails en 7 días', 'código, historia, el próximo drop'), ('cada drop', '6 mails en 17 días', 'pista, club, nuevo drop, quedan, agotado, la vuelta'),
             ('carrito', '2 mails en 24 horas', '1 hora y 22 horas; sin descuento la primera vez'), ('después de comprar', '3 mails en 30 días', 'cómo cuidarla, la reseña, la próxima')]
    fl = '<div class="ml-fl">' + ''.join(f'<div><span class="mn">{b}</span><b>{a}</b><p>{c}</p></div>' for a, b, c in flows) + '</div>'
    return fl + g   # lives inside section 06 (newsletter) since 2026-12-03: one mails section


def sec_ads(sec):
    A = [
        (q_drop('espejo', '02', 'chicle'), 'NUEVO DROP. El espejito ondulado, 60 unidades, jueves 10 h. El club entra 24 h antes.', 'Recordármelo', 'lista y retargeting'),
        (q_tele('brisa'), '¡LLAME YA! Pero espere… hay más: el segundo a mitad de precio. Solo este jueves.', 'Comprar', 'frío · humor'),
        (q_vs('cuellito'), 'Lo barato sale caro: llega en 48 h, 6 meses de garantía y te contestamos por WhatsApp.', 'Comprar', 'frío · contra las apps de afuera'),
        (q_review('cuellito', 'en el subte sos la persona más fresca', 'Flor, CABA', 'mostaza'), '4,9 de 128 reseñas. El cuellito con placa fría.', 'Comprar', 'frío · confianza'),
        (q_count('flip'), 'Faltan 18 horas para el drop 02. Activá el aviso y entrá primero.', 'Recordármelo', 'seguidores y lista'),
        (q_photo('cuellito', 'se fueron en<br>41 horas', 'tinta'), 'Se agotó el drop 01. Anotate y la vuelta te llega primero.', 'Registrarte', 'frío · lista de espera'),
        (q_photo('brisita', 'se dobla y entra<br>en la cartera', 'tinta', 1, '50% 30%', low=True),
         'La brisita: se dobla, se para en la mesa y entra en la cartera. 3 cuotas sin interés.', 'Comprar', 'frío · producto'),
        (q_drop('lavamini', '06', 'lila'), 'Preventa: la lava mini en pastel. Señá con 30% y llevátela con 15% off.', 'Reservar', 'frío · preventa por barco'),
    ]
    g = '<div class="g4">' + ''.join(f'<figure>{phone(ad_feed(q, t, c), "", True)}<div class="cp"><span class="mn">anuncio {k:02d} · {a}</span><b>{esc(t.split(".")[0])}</b></div></figure>'
                                     for k, (q, t, c, a) in enumerate(A, 1)) + '</div>'
    S2 = [(c_tele('pinzita', 0, '¡llame ya!', 'oferta de televisión', 'chicle'), 'historia · llame ya'), (c_bazar(['llaverito', 'pinzita', 'brisita', 'cuellito'], '$9.900', 'pasto'), 'historia · bazar'),
          (s_nuevo('camara', '03', 'jueves 12 · 10 h', 'pileta', sky='cielo-azul'), 'historia · nuevo drop'), (c_pron('brisa', 'cielo-azul'), 'historia · calor')]
    g2 = '<div class="g4">' + ''.join(f'<figure>{phone(p)}<div class="cp"><span class="mn">anuncio en historias</span><b>{t}</b></div></figure>' for p, t in S2) + '</div>'
    return g + '<h3 class="sub">y en historias</h3>' + g2   # lives inside section 05 (anuncios) since 2026-12-03: one ads section


# ---------------------------------------------------------------- 5 · direct messages (Instagram DMs and WhatsApp: the story asks, the chat answers)
def dm_screen(msgs, app='ig', who='cositaslindas.co'):
    """A chat. msgs: list of (side, html) with side 'me' (the customer) or 'us'; ('btn', text) draws a link card from us."""
    rows = ''
    for side, h in msgs:
        if side == 'btn':
            rows += f'<div class="dm-m us card"><b>{h}</b><span>cositaslindas.co</span></div>'
        elif side == 'img':
            rows += f'<div class="dm-m us pic">{h}</div>'
        else:
            rows += f'<div class="dm-m {side}">{h}</div>'
    head = (f'<div class="dm-h {app}"><i>‹</i>{flor("dm-av", "var(--mostaza)")}<div><b>{who}</b><small>{"en línea" if app == "wa" else "Cositas Lindas Co."}</small></div></div>')
    foot = f'<div class="dm-f {app}"><span>{"Mensaje" if app == "wa" else "Enviar mensaje…"}</span></div>'
    return f'<div class="dm {app}">{head}<div class="dm-b">{rows}</div>{foot}</div>'


def s_trigger(pid, word, line, bg, fg='tinta', k=0):
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--{fg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">{line}</p>'
            f'<h4 class="zbig sm">mandá<br><em>{word}</em></h4><div class="zph card">{pimg(pid, k)}</div>'
            f'<p class="zsm">por mensaje, y te avisamos antes que a nadie</p><div class="zin"><span>Enviar mensaje</span><b>{word}</b></div></div></div>')


def s_guess(pid, bg='tinta'):
    return (f'<div class="z gs" style="--b:var(--{bg});--f:var(--crema)">{st_top()}<div class="zc-in">{logo()}<p class="zk1">drop 03 · adiviná</p>'
            f'<h4 class="zbig gs-h">¿qué es?</h4><div class="zph round sil">{pimg(pid)}</div>'
            f'<p class="zsm gs-s">si adivinás, 10% off;<br>si no, 5% igual</p></div><div class="zin gs-in"><span>tu respuesta…</span><b>enviar</b></div></div>')


def s_poll(pid, a, b, bg='crema'):
    return (f'<div class="z" style="--b:var(--{bg})">{st_top()}<div class="zc-in">{logo()}<p class="zk1">vos elegís qué traemos</p>'
            f'<div class="zph card">{pimg(pid)}</div><h4 class="zbig xs">¿de qué color<br>lo traemos?</h4>'
            f'<div class="zpoll"><span>{a}<b>62%</b></span><span>{b}<b>38%</b></span></div><p class="zsm">las que votan, reservan primero</p></div></div>')


def s_pass(bg='uva'):
    return (f'<div class="z" style="--b:var(--{bg});--f:var(--crema)">{st_top()}<div class="zc-in">{logo()}<p class="zk1">venta privada · solo hoy</p>'
            f'<h4 class="zbig sm">¿tenés<br>la llave?</h4><div class="zkey">🔑</div><p class="zsm">mandá LLAVE por mensaje y te pasamos la contraseña de la tienda privada</p>'
            f'<div class="zin"><span>Enviar mensaje</span><b>LLAVE</b></div></div></div>')


def w_pass(bg='uva'):
    return (f'<div class="z wpw" style="--b:var(--{bg});--f:var(--crema)"><div class="zc-in">{logo()}<p class="zk1">tienda privada</p>'
            f'<h4 class="zbig sm">solo con<br>contraseña</h4><div class="zin web"><span>••••••</span><b>entrar</b></div>'
            f'<p class="zsm">lo que sobró de los drops, 30% off, hasta el domingo</p></div></div>')


def sec_dm(sec):
    flows = [
        ('la palabra mágica', 'Una historia dice "mandá 🌀". Cada mensaje que llega se contesta solo: te anota en la fila, te pide el WhatsApp y te manda el link cuando abre.',
         s_trigger('espejo', '🌀', 'drop 02 · reservá', 'chicle'),
         dm_screen([('me', '🌀'), ('us', '¡Listo! Sos la <b>#214</b> en la fila del espejito 🪞'), ('us', '¿Te avisamos por WhatsApp cuando abra? Pasanos tu número'),
                    ('me', '11 5555 0000'), ('us', 'Anotado. El club entra el miércoles a las 10. Si invitás a 3 amigas, subís 50 lugares'), ('btn', 'Pasarle el link a una amiga')]),
         'de cada 10 que mandan la palabra, 8 terminan anotadas'),
        ('la llave', 'Una venta privada sin link público: mandás LLAVE y te llega la contraseña. Para lo que sobró de cada drop, sin rematarlo a la vista.',
         s_pass(),
         dm_screen([('me', 'LLAVE'), ('us', '🔑 Esta es tu llave: <b>COSITA-0412</b>'), ('us', 'La tienda privada cierra el domingo a las 23. Lo que hay: lo que sobró de los drops, con 30% off'),
                    ('btn', 'Entrar a la tienda privada')]),
         'se vende lo que sobra sin bajarle el precio a la tienda'),
        ('adiviná', 'Una silueta borrosa del próximo drop. El que adivina gana 10%; el que no, 5%. Todos dejan su contacto y todos se enganchan.',
         s_guess('camara'),
         dm_screen([('me', '¿una cámara de fotos?'), ('us', '🎉 ¡Sí! Es la camarita del drop 03. Tu 10%: <b>ADIVINE10</b>'),
                    ('us', 'Abre el jueves 12 de febrero a las 10. ¿Te avisamos?'), ('me', 'sí!!'), ('btn', 'Activar el aviso')]),
         'sirve para medir: cuantos más mensajes, más unidades pedimos'),
        ('vos elegís', 'Una encuesta decide qué color traemos. Las que votan reservan primero, y nosotras pedimos a la fábrica sabiendo qué se va a vender.',
         s_poll('flip', 'manteca', 'cielo'),
         dm_screen([('me', 'voté manteca 💛'), ('us', 'Gracias. Ganó manteca, 62%. Como votaste, tenés reserva 24 h antes'),
                    ('us', 'Te mandamos el link el miércoles. ¿Querés que te guardemos uno?'), ('me', 'sí'), ('btn', 'Guardarme uno sin pagar')]),
         'la fila de reservas es el pedido a la fábrica'),
        ('escribí QUIERO', 'Un anuncio que abre WhatsApp. El que escribe QUIERO recibe la cosita guardada 24 horas, y queda como público para los próximos anuncios.',
         ad_feed(q_quiero('flip', 'menta', 1), 'Escribí QUIERO por WhatsApp y te guardamos un reloj flip 24 horas, sin pagar nada.', 'Enviar mensaje', 'WhatsApp'),
         dm_screen([('me', 'QUIERO'), ('us', 'Hola 🌼 Te guardamos un <b>reloj flip</b> hasta mañana a las 10. ¿De qué color?'),
                    ('me', 'manteca'), ('us', 'Listo. Pagás con 3 cuotas sin interés o 10% off por transferencia. Te paso el link'), ('btn', 'Pagar el reloj flip')], 'wa', 'Cositas Lindas Co.'),
         'el anuncio más barato para vender: la conversación cierra la venta'),
        ('el sorteo donde todos ganan', 'Se sortea el drop entero. Al que no gana le llega igual un código de 48 horas: el sorteo termina en ventas, no solo en seguidores.',
         c_sorteo(['flip', 'espejo', 'camara']),
         dm_screen([('me', '¿gané? 🙏'), ('us', 'Esta vez no 😢 pero tenés <b>15% por 48 horas</b>: SORTEO15'), ('us', 'Y quedás primera en la fila del drop 03'),
                    ('btn', 'Usar mi 15% ahora')]),
         'del sorteo salen seguidores, contactos y ventas'),
    ]
    out = ''
    for k, (t, d, a, b, n) in enumerate(flows, 1):
        out += (f'<article class="dmf"><div class="dmf-h"><span class="mn">mensaje {k:02d}</span><b>{t}</b><p>{d}</p><p class="cp-n">{n}</p></div>'
                f'<div class="dmf-p">{phone(a)}<i class="dmf-a">→</i>{phone(b, "", True)}</div></article>')
    ladder = ('<div class="lad">' + ''.join(f'<div style="--b:var(--{c})"><span class="mn">{a}</span><b>{b}</b><p>{t}</p></div>' for a, b, t, c in [
        ('miércoles 10 h', 'el club', '24 horas antes, con su código', 'uva'), ('jueves 8 h', 'los del mensaje', 'los que mandaron 🌀 o QUIERO, 2 horas antes', 'crema'),
        ('jueves 10 h', 'todos', 'la tienda abre para el resto', 'mostaza'), ('agotado', 'la lista de la vuelta', 'los que no llegaron entran primero al próximo', 'pasto')]) + '</div>')
    return sec('mensajes', 10, 'por mensaje directo', 'la historia pregunta, el chat vende',
               'La mayor parte de la venta pasa por los mensajes: una historia pide una palabra, el chat contesta solo, anota, guarda y manda el link. '
               'Así cada drop tiene fila, contactos y una medida de cuántas unidades pedir antes de pedirlas.',
               '<h3 class="sub first">quién entra primero</h3>' + ladder + '<h3 class="sub">seis conversaciones que venden</h3><div class="dmfs">' + out + '</div>', 'chicle')


def all_sections(sec):
    return sec_drops(sec) + sec_dm(sec) + sec_campanas(sec) + sec_imanes(sec) + sec_gtm(sec)


NAV = [('drops', 'Drops'), ('mensajes', 'Mensajes'), ('campanas', 'Campañas'), ('imanes', 'Contactos'), ('mercado', 'Plan')]


# ---------------------------------------------------------------- 6 · more web headers (section 07), drawn live with the newest shoots (tandas 06 and 07)
def nh_nav():
    return (f'<div class="nh-an">envío gratis desde $50.000 · 3 cuotas sin interés · drop 02 el jueves 15</div>'
            f'<div class="nh-nv"><b class="nh-wm">Cositas Lindas Co.</b><span>Tienda · Drops · Combos · Para regalar · Ayuda</span><b>Carrito <i>0</i></b></div>')


def nh_m_nav():
    return f'<div class="nh-mn"><b class="nh-wm">Cositas Lindas Co.</b><b><i>0</i></b><b class="bg">≡</b></div>'


def nh_text(kick, title, line, price, bg, fg='tinta', btn='Comprar'):
    pr = f'<p class="nh-pr"><b>{money(price)}</b><span>3 cuotas sin interés</span></p>' if price else ''
    return (f'<div class="nh-tx" style="--b:var(--{bg});--f:var(--{fg})"><span class="nh-k">{kick}</span><h3>{title}</h3><p>{line}</p>{pr}'
            f'<span class="nh-bt">{btn}</span></div>')


HEADS2 = [
    # n, kind, photo, desk pos, phone pos, kicker, title, line, price, panel, fg, name, note
    (7, 'card', 'verano', '60% 50%', '50% 45%', 'el brisa', 'verano eléctrico', 'teclas de antes, batería de ahora', 44900, 'crema', 'tinta',
     'foto y tarjeta, de noche', 'el neón de la tanda 07 a todo lo ancho; la tarjeta crema en la pared libre'),
    (8, 'split', 'motel', '50% 50%', '50% 40%', 'el llaverito', 'el aire más chiquito', 'cabe en la llave del hotel y en la tuya', 9900, 'lila', 'tinta',
     'motel lavanda', 'panel lila con el precio, la foto del neón a la derecha'),
    (9, 'split r', 'cabina', '45% 40%', '50% 30%', 'la pinzita', 'abierto todo el verano', 'se engancha en la remera y te sigue a la pileta', 29900, 'pileta', 'crema',
     'la cabina de pileta', 'la foto a la izquierda, el panel celeste a la derecha'),
    (10, 'drop', None, '', '', 'drop 02 · jueves 15', 'nuevo drop', 'cuatro fotos, cinco cositas, desde $9.900', 0, 'papel', 'tinta',
     'nuevo drop, en grande', 'la palabra en Jost, centrada, y las fotos en miniatura abajo'),
    (11, 'card', 'solarium', '78% 60%', '50% 55%', 'vacaciones en miniatura', 'tomá sol en tu escritorio', 'el brisa sopla; la bañista no se queja', 44900, 'chicle', 'tinta',
     'solarium en miniatura', 'la tarjeta rosa a la izquierda; la cosita y la bañista enteras a la derecha'),
    (12, 'card r', 'portera', '35% 50%', '45% 50%', 'el brisa', 'apretá el botón naranja', 'tres velocidades y una portera que te abre', 44900, 'mostaza', 'tinta',
     'tarjeta a la derecha', 'la foto manda y la tarjeta amarilla tapa solo la pared'),
]


def nh_desk(n, kind, ph, dpos, mpos, kick, title, line, price, bg, fg):
    tx = nh_text(kick, title, line, price, bg, fg, 'Ver el drop' if kind == 'drop' else 'Comprar')
    if kind == 'drop':
        row = ''.join(f'<img src="{S}h/{k}-h.jpg" alt="" loading="lazy">' for k in ('equilibrio', 'patinadora', 'pileta', 'cuellito'))
        hero = (f'<div class="nh-hero drop"><span class="nh-k">{kick}</span><h3>{title}</h3><p>{line}</p><div class="nh-row">{row}</div>'
                f'<span class="nh-bt">Ver el drop</span></div>')
    else:
        hero = f'<div class="nh-hero {kind}"><img class="nh-ph" src="{S}h/{ph}-h.jpg" alt="" loading="lazy" style="object-position:{dpos}">{tx}</div>'
    return f'<div class="dw"><div class="dw-b"><i></i><i></i><i></i><span>cositaslindas.co</span></div><div class="nh">{nh_nav()}{hero}</div></div>'


def nh_phone(n, kind, ph, dpos, mpos, kick, title, line, price, bg, fg):
    if kind == 'drop':
        row = ''.join(f'<img src="{S}h/{k}-v.jpg" alt="" loading="lazy">' for k in ('equilibrio', 'patinadora', 'pileta', 'cuellito'))
        body = f'<div class="nhm-drop"><span class="nh-k">{kick}</span><h3>{title}</h3><div class="nh-row">{row}</div><span class="nh-bt">Ver el drop</span></div>'
    else:
        body = f'<img class="nhm-ph" src="{S}h/{ph}-v.jpg" alt="" loading="lazy" style="object-position:{mpos}">{nh_text(kick, title, line, price, bg, fg)}'
    return f'<div class="nhm">{nh_m_nav()}{body}</div>'


def headers2(cap):
    return ''.join(f'<figure class="wv">{nh_desk(*h[:11])}{phone(nh_phone(*h[:11]), "wv-p", True)}{cap(f"header {h[0]:02d}", h[11], h[12])}</figure>' for h in HEADS2)


# ---------------------------------------------------------------- 7 · headers 13–18 (2026-12-03): more photos, crazier layouts, still selling first
def nh3_desk(kind):
    if kind == 'bento':
        cells = ''.join(f'<div class="b3-c">{pimg(p, 0, "b3-i")}<span class="b3-t">{PR[p][1]} · <b>{money(PR[p][2])}</b></span></div>'
                        for p in ('lavamini', 'medusa', 'camara', 'espejo'))
        hero = (f'<div class="nh-hero n3 bento"><div class="b3-l"><span class="nh-k">drop 02 · jueves 15 · 10 h</span><h3>nuevo<br>drop</h3>'
                f'<div class="b3-cd"><span><b>02</b>días</span><span><b>14</b>horas</span><span><b>33</b>min</span></div><span class="nh-bt">Avisame</span></div>'
                f'<div class="b3-g">{cells}</div></div>')
    elif kind == 'polaroid':
        cards = ''.join(f'<div class="pl3-c c{i}"><img src="media/s/{f}-v.jpg" alt="" loading="lazy" style="object-position:{pos}"><span>{t}</span></div>'
                        for i, (f, pos, t) in enumerate([('labios', '50% 60%', 'para tu boca no'), ('marca-en-hielo', '50% 50%', 'fresquito'), ('llaverito-tetris', '50% 60%', 'el llaverito')]))
        hero = (f'<div class="nh-hero n3 polaroid"><div class="pl3-t">{nh_text("cinco cositas · desde $9.900", "aire lindo a precio de bazar", "ventiladores sin cable para la casa, la cartera y el cuello", 9900, "mostaza")}</div>'
                f'<div class="pl3-s">{cards}</div></div>')
    elif kind == 'ruleta':
        hero = (f'<div class="nh-hero n3 rul"><img class="nh-ph" src="media/s/brisita-pinball-h.jpg" alt="" loading="lazy" style="object-position:60% 50%">'
                f'<div class="r3-p"><div class="r3-w"><i></i><b>girá</b></div><span class="nh-k">primera compra</span><h3>girá y ganá<br>hasta 30% off</h3>'
                f'<p>una vuelta por persona, el premio te dura 48 h</p><span class="nh-bt">Girar la ruleta</span></div></div>')
    elif kind == 'cuenta':
        hero = (f'<div class="nh-hero n3 cta"><img class="nh-ph" src="media/s/brisa-tablero-gigante-h.jpg" alt="" loading="lazy" style="object-position:50% 40%">'
                f'<div class="c3-bar"><div><span class="nh-k">drop 02 en</span><b class="c3-d">02:14:33</b></div>'
                f'<div class="c3-q"><span>quedan 14 de 60 · el brisa a {money(44900)}</span><i><em style="width:23%"></em></i></div><span class="nh-bt">Avisame</span></div></div>')
    elif kind == 'gondola':
        cards = ''.join(f'<div class="g3-c">{pimg(p, 0, "g3-i")}<b>{PR[p][1]}</b><em>{money(PR[p][2])}</em></div>' for p in ('nube', 'incienso', 'rulos', 'neceser', 'blind'))
        hero = (f'<div class="nh-hero n3 gond dots"><div class="g3-s"><span class="nh-k">liquidación de esquina</span><h3>todo por dos pesos*</h3><small>*bueno, desde $14.900</small></div>'
                f'<div class="g3-r">{cards}</div></div>')
    else:  # sticker
        hero = (f'<div class="nh-hero n3 stk"><img class="nh-ph" src="media/s/cuellito-cielo-rosa-h.jpg" alt="" loading="lazy" style="object-position:50% 50%">'
                f'<div class="s3-t"><span class="nh-k">el cuellito</span><h3>manos libres,<br>cuello fresco</h3><span class="nh-bt">Comprar</span></div>'
                f'<div class="s3-st"><i></i><b>{money(29900)}</b><span>3 cuotas</span></div></div>')
    return f'<div class="dw"><div class="dw-b"><i></i><i></i><i></i><span>cositaslindas.co</span></div><div class="nh">{nh_nav()}{hero}</div></div>'


def nh3_phone(kind):
    if kind in ('bento', 'gondola'):
        ps = ('lavamini', 'medusa', 'camara', 'espejo') if kind == 'bento' else ('nube', 'incienso', 'rulos', 'neceser')
        row = ''.join(f'<div class="m3-c">{pimg(p, 0, "m3-i")}<span>{PR[p][1]} · {money(PR[p][2])}</span></div>' for p in ps)
        t = '<h3>nuevo<br>drop</h3>' if kind == 'bento' else '<h3 class="sm">todo por<br>dos pesos*</h3><small>*bueno, desde $14.900</small>'
        bg = 'chicle' if kind == 'bento' else 'mandarina'
        body = f'<div class="nhm-drop m3" style="background:var(--{bg})"><span class="nh-k">{"drop 02 · jueves 15" if kind == "bento" else "liquidación de esquina"}</span>{t}<div class="m3-g">{row}</div><span class="nh-bt">{"Avisame" if kind == "bento" else "Ver la góndola"}</span></div>'
    else:
        f, pos, kick, title, line, price, bg, btn = {
            'polaroid': ('labios', '50% 60%', 'cinco cositas', 'aire lindo a precio de bazar', 'ventiladores sin cable', 9900, 'mostaza', 'Comprar'),
            'ruleta': ('brisita-pinball', '60% 50%', 'primera compra', 'girá y ganá hasta 30% off', 'una vuelta por persona', 0, 'uva', 'Girar la ruleta'),
            'cuenta': ('brisa-tablero-gigante', '50% 50%', 'drop 02 en 02:14:33', 'quedan 14 de 60', 'el brisa, teclas de antes', 44900, 'tinta', 'Avisame'),
            'sticker': ('cuellito-cielo-rosa', '50% 50%', 'el cuellito', 'manos libres, cuello fresco', 'se cuelga y sopla', 29900, 'chicle', 'Comprar')}[kind]
        fg = 'crema' if bg in ('uva', 'tinta') else 'tinta'
        body = f'<img class="nhm-ph" src="media/s/{f}-v.jpg" alt="" loading="lazy" style="object-position:{pos}">{nh_text(kick, title, line, price, bg, fg, btn)}'
    return f'<div class="nhm">{nh_m_nav()}{body}</div>'


HEADS3 = [(13, 'bento', 'bento de drop', 'nuevo drop a la izquierda con la cuenta; las cuatro cositas con precio en cuadritos'),
          (14, 'polaroid', 'polaroids', 'tres fotos de campaña tiradas sobre la mesa, la tarjeta amarilla con el precio'),
          (15, 'ruleta', 'la ruleta en el header', 'el pinball a la izquierda, la ruleta girando y el premio a la derecha'),
          (16, 'cuenta', 'cuenta regresiva', 'la foto entera y una barra negra con la cuenta y cuántas quedan'),
          (17, 'gondola', 'góndola de bazar', 'el cartel de "todo por dos pesos" y cinco cositas con precio, como una góndola'),
          (18, 'sticker', 'sticker de precio', 'el cielo rosa libre para el título; el precio en una flor que gira')]


def headers3(cap):
    return ''.join(f'<figure class="wv">{nh3_desk(k)}{phone(nh3_phone(k), "wv-p", True)}{cap(f"header {n:02d}", name, note)}</figure>' for n, k, name, note in HEADS3)
