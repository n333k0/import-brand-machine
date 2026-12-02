"""Builds the Gráfica v4 pages for INU by ikon from g4/g4.py.
Run: python3 brands/inu-by-ikon/g4/build_g4.py   (writes the pages into brands/inu-by-ikon/)
"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import g4
from g4 import *  # noqa

BRAND = g4.BRAND
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Black&family=Bagel+Fat+One&'
         'family=Instrument+Serif:ital@0;1&family=Jost:ital,wght@0,500;0,800;1,500;1,800&family=Poppins:ital,wght@0,300;0,400;0,500;0,600;0,700;1,300;1,400&display=swap" rel="stylesheet">')

PAGE_CSS = """
*{box-sizing:border-box}html{-webkit-text-size-adjust:100%}
body{margin:0;background:#F3F3F5;color:#111;font-family:Poppins,system-ui,sans-serif;line-height:1.5;overflow-x:hidden}
h1,h2,h3,p{margin:0}a{color:inherit}
.wrap{max-width:1360px;margin:0 auto;padding:0 clamp(16px,4vw,56px)}
.pg-top{display:flex;justify-content:space-between;align-items:center;padding:22px 0;font-size:.8rem;gap:16px}
.pg-top .v{opacity:.6}
.intro{padding:clamp(28px,6vw,80px) 0 clamp(24px,4vw,48px);display:grid;gap:18px;max-width:880px}
.intro h1{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:clamp(3rem,9vw,7.5rem);line-height:.86;letter-spacing:-.005em}
.intro p{font-size:1.02rem;max-width:64ch;color:#333}
.chips{display:flex;flex-wrap:wrap;gap:8px}.chips a{font-size:.75rem;text-decoration:none;border:1px solid #111;border-radius:99px;padding:.35em .9em}
.sec{padding:clamp(36px,6vw,80px) 0;border-top:1px solid #ddd}
.sec-h{display:grid;gap:8px;margin-bottom:28px;max-width:760px}
.sec-h .n{font:600 .75rem/1 Poppins;letter-spacing:.08em;text-transform:uppercase;color:#777}
.sec-h h2{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:clamp(2rem,5vw,3.6rem);line-height:.9}
.sec-h p{color:#444;max-width:62ch}
.grid{display:grid;gap:18px;grid-template-columns:repeat(var(--c,3),minmax(0,1fr));align-items:start}
@media (max-width:900px){.grid{--c:2!important}}
@media (max-width:560px){.grid{--c:1!important}}
.cap{font-size:.78rem;color:#555;margin-top:8px}
.cap b{color:#111}
footer{padding:48px 0 120px;font-size:.8rem;color:#666}
"""


def page(fname, title, h1, lead, body, chips=()):
    g4.PRE = ''
    ch = ''.join(f'<a href="{h}">{t}</a>' for t, h in chips)
    doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · {title}</title><meta name="robots" content="noindex">{FONTS}
<link rel="stylesheet" href="store/lockup.css"><link rel="stylesheet" href="g4/g4.css?v=20261201e"><style>{PAGE_CSS}</style></head>
<body>{blob_defs()}<div class="wrap"><div class="pg-top">{lockup('#111', 1.6, 'position:static;font-size:1.8rem;')}<span class="v">{title}</span></div>
<header class="intro"><h1>{h1}</h1><p>{lead}</p><div class="chips">{ch}</div></header>
{body}
<footer>Borradores para presentar · diciembre 2026. Las fotos son generadas con IA; los perros recortados en la compu con el recorte de macOS. Tipografía, colores y logo en código, con el archivo real de ikon.</footer></div>
<script src="g4/fit.js?v=20261201e" defer></script><script src="../../hub/nav.js?v=4" data-pos="bottom" defer></script></body></html>"""
    open(os.path.join(BRAND, fname), 'w').write(doc)
    print('wrote', fname, len(doc) // 1024, 'KB')


def sec(n, h, p, inner, id_=''):
    return (f'<section class="sec" id="{id_}"><div class="sec-h"><span class="n">{n}</span><h2>{h}</h2><p>{p}</p></div>{inner}</section>')


def grid(items, c=3):
    return f'<div class="grid" style="--c:{c}">' + ''.join(f'<figure style="margin:0">{a}{f"<p class=cap>{t}</p>" if t else ""}</figure>' for a, t in items) + '</div>'


def test():
    body = grid([
        (company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], side=['misma', 'onda,', 'paseos', 'más', 'largos'], mid=['13 / 12', 'Palermo'], ch=96), 'company'),(company('60-byn-gran-danes-cobalto', ['Salimos', 'juntos'], pal='cobalt-pink', ch=112), 'company 2'),
        (awaw('z1-doberman-rosa', 'guau'), 'awaw'),
        (card_text('14-frenchie-red', 'si yo fuera vos', 'me llevaba una soga'), 'card text'),
        (card_word('z3-schnauzer-lima', 'guau'), 'card word'),
        (card_badges('71-bull-terriers-mirror-emerald', 'guau'), 'card badges'),
        (st_type(['donde ser', 'el mimado', 'de la clase', 'está bien']), 'story type'),
        (st_photo('62-byn-bulldog-naranja'), 'story photo'),
        (st_stamp(['trucos', 'nuevos', 'para perros', 'viejos', 'y nuevos']), 'story stamp'),
        (petiscos('67-vizsla-catch-lilac', ['sogas que', 'tu perro'], ['va a', 'amar!!']), 'petiscos'),
        (fl_wall('mitos de la soga', 'mitos', 'lo que te dijeron y no es así'), 'wall'),
        (fl_stack('razas', '&', 'paseos'), 'stack'),
        (fl_question(['¿por qué', 'una soga de', 'escalada?'], 'Aguanta 300 kilos, no corta la mano y se lava en el lavarropas.'), 'question'),
        (fl_split(['pa-', 'seo'], ['lar-', 'go'], '¿cuánto camina tu perro por día?', 'la regla: una hora, en dos vueltas'), 'split'),
        (paw_cut('80-mujer-bernes-emerald' if False else '36-color-vizsla-celeste', ['encontrá', 'tu color'], 'Armá tu kit'), 'paw cut'),
        (paw_over('z1-doberman-rosa', ['conocé', 'a tu', 'nueva', 'soga'], 'mejor'), 'paw over'),
    ], 3)
    page('g4-test.html', 'test', 'test', 'test', body)



import mockups as M

CHIPS = [('Campañas surreales', 'campanas-surreales-v001.html'), ('Gráfica v4', 'grafica-v004.html'), ('Stories v3 · animadas', 'stories-v003.html'), ('Heroes v4 · video', 'heroes-v004.html'), ('Stories v2', 'stories-v002.html'), ('Feeds v3', 'feeds-v003.html'),
         ('Brand kit v3', 'brand-kit-v003.html'), ('Brand kit v2', 'brand-kit-v002.html'), ('Contraste del logo', 'grafica-v004.html#reglas')]


def grafica():
    s1 = grid([
        (company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], side=['misma', 'onda,', 'paseos', 'más', 'largos'], mid=['13 / 12', 'Palermo'], ch=104), '<b>Linda juntada.</b> Paseo comunitario, blanco y negro con el collar a color.'),
        (company('60-byn-gran-danes-cobalto', ['Salimos', 'juntos'], pal='cobalt-pink', ch=112, corners=['Sogas de escalada', 'Diez colores', 'Hechas para tironear', 'Aguantan 300 kilos']), '<b>Salimos juntos.</b> Cobalto y rosa: el par disonante.'),
        (company('62-byn-bulldog-naranja', ['Manos', 'libres'], pal='plum-lime', ch=100, corners=['Correa cruzada', 'Manos libres', 'Para el mate', 'Para la bolsa']), '<b>Manos libres.</b> Ciruela con lima.'),
        (company('61-byn-pug-galgo', ['Altos', 'y bajos'], pal='red-cream', ch=104, corners=['Talles S a XL', 'Del pug al galgo', 'Una soga', 'Todos los perros']), '<b>Altos y bajos.</b> Rojo con crema.'),
        (company('37-wolfhound-yorkie-emerald', ['Paseo', 'largo'], pal='company', ch=120, corners=['Domingo', 'Plaza', 'Vuelta larga', 'Vuelta corta']), '<b>Paseo largo.</b> A color también funciona.'),
        (company('66-saint-bernard-hat-cobalt', ['Otra', 'vuelta'], pal='tan-lilac', ch=116, corners=['Una más', 'Dale', 'La última', 'Mentira']), '<b>Otra vuelta.</b> Mandarina con lila.'),
    ], 3)
    s2 = grid([
        (awaw('z1-doberman-rosa', 'guau'), '<b>guau.</b> Crema y rosa, como la referencia.'),
        (awaw('z2-basset-cobalto', 'olééé', pal='awaw-green', bc='#FF3EA5', bt='#FBEAD0'), '<b>olééé.</b> Verde y crema.'),
        (awaw('z3-schnauzer-lima', '¿¿y??', pal='awaw-pink', bc='#0E9F57', bt='#FBEAD0'), '<b>¿¿y??</b> Rosa y verde.'),
        (awaw('72-boxer-closeup-plum', 'uhhh', pal='cobalt-pink', bc='#FF8FC0', bt='#07399C', ch=62), '<b>uhhh.</b> Cobalto y rosa.'),
    ], 2)
    s3 = (board([card_text('14-frenchie-red', 'si yo fuera vos', 'me llevaba una soga'), card_word('z3-schnauzer-lima', 'guau'),
                 card_badges('71-bull-terriers-mirror-emerald', 'guau')], '#FBEAD0') + '<div style="height:18px"></div>' +
          board([card_text('33-pug-pink', 'si salís,', 'salí lindo', pal='awaw-green'), card_word('z1-doberman-rosa', 'ey!', pal='cobalt-pink'),
                 card_badges('32-three-dachshunds-lilac', 'olé', pal='tan-lilac')], '#D7F264'))
    s4 = board([st_type(['donde ser', 'el mimado', 'de la clase', 'está bien']), st_photo('62-byn-bulldog-naranja'),
                st_stamp(['trucos nuevos', 'para perros', 'viejos', 'y nuevos'])], '#E6489A', 'stagger')
    s5 = grid([
        (petiscos('67-vizsla-catch-lilac', ['sogas que', 'tu perro'], ['va a', 'amar!!'], rep='soga de escalada para perros'), '<b>Petiscos.</b> El perro se sale de la forma.'),
        (petiscos('72-boxer-closeup-plum', ['¿quién', 'tironea?'], ['ni', 'idea!!'], pal='pet-cobalt', W=78, L=11, T=18, shape='bean', shift=(2, 14), scale_h=.7, rep='hecha para tironear'), '<b>Cobalto con amarillo.</b>'),
        (petiscos('36-shiba-highfive-plum', ['chocala,', 'salimos'], ['en', '5 min!!'], pal='pet-lime', W=74, L=13, T=20, shape='rock', shift=(0, 14), scale_h=.7, rep='la soga que choca los cinco'), '<b>Lima con rosa.</b>'),
    ], 3)
    s6 = grid([
        (fl_wall('mitos de la soga', 'mitos', 'lo que te dijeron y no es así'), ''),
        (photo_tile('z2-basset-cobalto', pos='50% 30%', zoom=1.25), ''),
        (fl_stack('razas', '&', 'paseos'), ''),
        (fl_question(['¿por qué', 'una soga de', 'escalada?'], 'Es la misma cuerda que se usa para escalar: no se corta, no lastima la mano y se lava.'), ''),
        (photo_tile('59-byn-dalmatas-rojo', pos='50% 20%'), ''),
        (fl_split(['pa-', 'seo'], ['lar-', 'go'], '¿cuánto camina tu perro por día?', 'dos vueltas, una larga'), ''),
    ], 3)
    s7 = board([paw_photo_cta('80-mujer-bernes-emerald' if False else '36-color-vizsla-celeste', 'Dale a tu perro una soga nueva', 'Armá tu kit'),
                paw_over('z1-doberman-rosa', ['conocé', 'a tu', 'nueva', 'soga'], 'mejor'),
                paw_cut('35-samoyed-tangled-sky', ['encontrá', 'tu color'], 'Elegí tu barrio', pos='50% 25%')], '#FDEFC7', 'stagger')
    pal = ''.join(f'<div style="flex:1;min-width:120px;border-radius:12px;overflow:hidden"><div style="height:70px;background:{P[k]["bg"]}"></div>'
                  f'<div style="height:34px;background:{P[k]["ink"]}"></div><p class="cap" style="padding:0 4px">{k}</p></div>'
                  for k in ['company', 'awaw', 'awaw-green', 'bow-lime', 'fl-sky', 'fl-brown', 'pet', 'pet-cobalt', 'paw-pink', 'cobalt-pink', 'plum-lime', 'tan-lilac'])
    rules = ('<div class="grid" style="--c:3">'
             '<div><h3 style="font-family:Anton;font-weight:400;text-transform:uppercase;font-size:1.6rem">Sin cajas negras</h3><p class="cap">Se terminó el texto blanco en caja negra arriba de la foto. El texto va directo: atrás del perro, sobre un color plano o dentro de una forma.</p></div>'
             '<div><h3 style="font-family:Anton;font-weight:400;text-transform:uppercase;font-size:1.6rem">El logo siempre se lee</h3><p class="cap">Sobre fotos, un script mide los píxeles debajo del logo y elige blanco o negro; si el blanco no alcanza, oscurece solo la franja del logo. Corre en todas las páginas del sitio.</p></div>'
             '<div><h3 style="font-family:Anton;font-weight:400;text-transform:uppercase;font-size:1.6rem">Colores en par</h3><p class="cap">Cada pieza usa dos colores que chocan un poco: crema y rosa, cobalto y rosa, ciruela y lima, marrón y amarillo. Nunca el mismo color de fondo y de letra.</p></div>'
             '</div>')
    body = (sec('01 · Atrás del perro', 'Tipografía atrás, perro adelante', 'Letra condensada gigante y el perro recortado tapándola. Etiquetas chicas en las cuatro esquinas. Funciona en blanco y negro con el collar a color, y a color con fondos planos.', s1, 'atras')
            + sec('02 · Zoom con badge', 'El perro que se acerca a la cámara', 'Hocico enorme, fondo crema, una palabra en redondita gigante y un badge que gira con el texto de la marca.', s2, 'zoom')
            + sec('03 · Tríos de tarjetas', 'Tres tarjetas, tres colores', 'Para carruseles y para presentar una idea de a tres. Frase finita con itálica, palabra cortada por los bordes, badges sueltos.', s3, 'trios')
            + sec('04 · Stories en trío', 'Tres stories sobre un color', 'Cuenta de ikon arriba, texto grande, dibujitos de línea (collar, hidrante, lámpara) y una foto en el medio. Hay 12 tríos más en Stories v2.', s4, 'stories')
            + sec('05 · La forma corrida', 'El perro se sale de la máscara', 'La foto va recortada en una forma orgánica corrida y el perro se escapa por arriba. Estrellas, letra pesada y una frase chiquita repetida arriba y abajo.', s5, 'mascara')
            + sec('06 · Muros y nubes', 'Posts que enseñan', 'Muros de tipografía, nubes de color con palabras, preguntas grandes y una línea punteada que pasea. Intercalados con fotos de cerca.', s6, 'muros')
            + sec('07 · El corte en diagonal', 'Stories que venden', 'Foto arriba, un plano de color cortado en diagonal y un botón finito. O letra amarilla gigante sobre el perro.', s7, 'corte')
            + sec('08 · Paleta', 'Doce pares', 'Fondo arriba, letra abajo.', f'<div style="display:flex;flex-wrap:wrap;gap:12px">{pal}</div>', 'paleta')
            + sec('09 · Reglas', 'Tres reglas', 'Lo que cambia para todo el sitio desde esta versión.', rules, 'reglas'))
    page('grafica-v004.html', 'Gráfica v4', 'Gráfica v4', 'El sistema gráfico nuevo de INU, sacado de las referencias: tipografía atrás del perro, perros que se acercan a la cámara, badges que giran, máscaras corridas y colores que chocan. Todo armado con los perros recortados y el logo real. Se aplica a stories, feeds, campañas y brand kit.', body, CHIPS)


def stories():
    B = []
    B.append(('Bow wow · el mimado', board([st_type(['donde ser', 'el mimado', 'de la clase', 'está bien']), st_photo('62-byn-bulldog-naranja'),
                                             st_stamp(['trucos nuevos', 'para perros', 'viejos', 'y nuevos'])], '#E6489A', 'stagger')))
    B.append(('Bow wow · la lámpara', board([st_type(['de ikon', 'para la', 'vereda'], pal='bow-green', dood='lamp'), st_photo('14-frenchie-red', pal='bow-green'),
                                              st_stamp(['la misma', 'gente que', 'te ilumina', 'la casa'], pal='bow-cream', dood='leash')], '#A6C83A', 'stagger')))
    B.append(('Bow wow · la plaza', board([st_type(['una hora', 'de plaza', 'vale', 'por dos'], pal='fl-brown', dood='ball'), st_photo('86-golden-bandana-cobalt', pal='fl-brown'),
                                            st_stamp(['traé', 'la pelota,', 'nosotros', 'la soga'], pal='fl-yellow', dood='ball')], '#F47FB5', 'stagger')))
    B.append(('Linda juntada', board([company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], mid=['13 / 12', 'Palermo'], ch=104),
                                       company('60-byn-gran-danes-cobalto', ['Traé', 'al tuyo'], pal='cobalt-pink', ch=112),
                                       company('61-byn-pug-galgo', ['Todos', 'invitados'], pal='red-cream', ch=104)], '#ECEAE6')))
    B.append(('Zoom · guau', board([st_photo('z1-doberman-rosa', pal='awaw', word='guau'), st_photo('z2-basset-cobalto', pal='awaw-green', word='olé'),
                                     st_photo('z3-schnauzer-lima', pal='awaw-pink', word='¿y?')], '#FBEAD0')))
    B.append(('Pawhome · tu color', board([paw_photo_cta('36-color-vizsla-celeste', 'Dale a tu perro una soga nueva', 'Armá tu kit'),
                                            paw_over('z1-doberman-rosa', ['conocé', 'a tu', 'nueva', 'soga'], 'mejor'),
                                            paw_cut('35-samoyed-tangled-sky', ['encontrá', 'tu color'], 'Elegí tu barrio', pos='50% 25%')], '#FDEFC7', 'stagger')))
    B.append(('Pawhome · regalo', board([paw_cut('86-golden-bandana-cobalt', ['regalá', 'un paseo'], 'Ver kits', pal='paw', pos='50% 20%'),
                                          paw_photo_cta('14-frenchie-red', 'Viene en caja, con moño y tarjeta', 'Regalar', pal='paw-pink'),
                                          paw_over('72-boxer-closeup-plum', ['el mejor', 'regalo', 'es una', 'vuelta'], 'más', color='#FFD43B')], '#F79BC0', 'stagger')))
    B.append(('Muros · mitos', board([st_type(['mito 1:', 'la soga', 'se corta'], pal='fl-sky', dood='leash'), st_type(['es soga', 'de escalada.', 'aguanta', '300 kilos'], pal='fl-yellow', dood='heart'),
                                       st_type(['mito 2:', 'no se', 'puede', 'lavar'], pal='fl-brown', dood='bowl')], '#A9E3F5')))
    B.append(('Petiscos · tironeo', board([art(story_top(color='#111') + popout('67-vizsla-catch-lilac', 6, 40, 88, 'oval', (3, 12), .72) +
                                               big(['sogas que', 'tu perro'], cls='g-heavy', top=18, fit=84, uniform=True) +
                                               big(['va a', 'amar!!'], cls='g-heavy', bottom=14, fit=84, uniform=True, extra='z-index:3') +
                                               f'<div class="star" style="--sc:#FFD43B;width:22cqw;height:22cqw;right:3cqw;top:40cqw">{star()}</div>', 'pet', 'r916 round', label='sogas'),
                                           st_photo('36-shiba-highfive-plum', pal='pet'),
                                           st_stamp(['chocala', 'y salimos'], pal='pet-lime', dood='heart')], '#FF8FC0', 'stagger')))
    B.append(('Tarjetas · si yo fuera vos', board([card_text('14-frenchie-red', 'si yo fuera vos', 'me llevaba una soga'), card_word('z3-schnauzer-lima', 'guau'),
                                                    card_badges('71-bull-terriers-mirror-emerald', 'guau')], '#FBEAD0')))
    B.append(('Blanco y negro · collar a color', board([st_photo('59-byn-dalmatas-rojo', pal='company'), st_photo('60-byn-gran-danes-cobalto', pal='company'),
                                                         st_photo('61-byn-pug-galgo', pal='company')], '#E1001A')))
    B.append(('Manos libres', board([company('62-byn-bulldog-naranja', ['Manos', 'libres'], pal='plum-lime', ch=100),
                                      st_type(['cruzada', 'al pecho', 'y el mate', 'en la mano'], pal='plum-lime', dood='leash'),
                                      st_stamp(['dos manos', 'libres', 'para todo', 'lo demás'], pal='tan-lilac', dood='heart')], '#D7F264', 'stagger')))
    body = ''.join(sec(f'{i + 1:02d} · Trío', t, '', b) for i, (t, b) in enumerate(B))
    page('stories-v002.html', 'Stories v2', 'Stories v2', 'Doce tríos de stories para la cuenta de ikon, mostrados como en las referencias: tres pantallas sobre un color. Sin cajas negras: texto grande directo, perros recortados delante de la letra, dibujitos de línea, badges y cortes en diagonal.', body, CHIPS)


PROFILE_CSS = """
.fd{background:#fff;border-radius:18px;padding:clamp(14px,2.4vw,28px);max-width:980px;margin:0 auto}
.fd-h{display:grid;grid-template-columns:auto 1fr;gap:clamp(14px,3vw,40px);align-items:center;margin-bottom:22px}
.fd-h img{width:clamp(70px,12vw,140px);border-radius:50%}
.fd-h .nm{font-weight:600;font-size:1.1rem}.fd-h .st{display:flex;gap:18px;font-size:.88rem;margin:6px 0}
.fd-h .bio{font-size:.86rem;line-height:1.45}
.fd-g{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px}
.fd-g .art{border-radius:0}
"""


def profile():
    return (f'<div class="fd-h"><img src="logo/ikon-ig-avatar.jpg" alt="ikon"><div><div class="nm">ikonlamps</div>'
            f'<div class="st"><span><b>—</b> publicaciones</span><span><b>48,7 mil</b> seguidores</span></div>'
            f'<div class="bio"><b>IKON LAMPS</b><br>Diseñamos y fabricamos lámparas. Ahora también <b>INU</b>: sogas de escalada para perros.</div></div></div>')


def feed(tiles):
    return f'<div class="fd">{profile()}<div class="fd-g">{"".join(tiles)}</div></div>'


def feeds():
    F = []
    F.append(('Feed 1 · Atrás del perro', 'Blanco y negro con collar a color, alternado con piezas de letra gigante. Rojo, cobalto y ciruela.', [
        company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], ratio='', ch=66, top=8), photo_tile('60-byn-gran-danes-cobalto'),
        company('62-byn-bulldog-naranja', ['Manos', 'libres'], pal='plum-lime', ratio='', ch=66, top=8),
        photo_tile('61-byn-pug-galgo'), company('37-wolfhound-yorkie-emerald', ['Paseo', 'largo'], ratio='', ch=66, top=8), photo_tile('62-byn-bulldog-naranja'),
        company('60-byn-gran-danes-cobalto', ['Salimos'], pal='cobalt-pink', ratio='', ch=66, top=8), photo_tile('59-byn-dalmatas-rojo'),
        company('61-byn-pug-galgo', ['Altos', 'y bajos'], pal='red-cream', ratio='', ch=66, top=8)]))
    F.append(('Feed 2 · Zoom', 'Crema, rosa y verde. Hocicos cerca, palabras redondas, badges que giran.', [
        awaw('z1-doberman-rosa', 'guau', ratio='', ch=70), card_word('z3-schnauzer-lima', 'guau'), awaw('z2-basset-cobalto', 'olééé', pal='awaw-green', ratio='', ch=70, bc='#FF3EA5'),
        card_text('14-frenchie-red', 'si yo fuera vos', 'me llevaba una soga'), awaw('z3-schnauzer-lima', '¿¿y??', pal='awaw-pink', ratio='', ch=70, bc='#0E9F57'), photo_tile('z1-doberman-rosa'),
        card_badges('71-bull-terriers-mirror-emerald', 'guau'), photo_tile('z2-basset-cobalto'), awaw('72-boxer-closeup-plum', 'uhhh', pal='cobalt-pink', ratio='', ch=70, bc='#FF8FC0', bt='#07399C')]))
    F.append(('Feed 3 · Muros y nubes', 'El feed que enseña: mitos, preguntas, cuánto pasear. Celeste, amarillo, marrón y rosa.', [
        photo_tile('z2-basset-cobalto', zoom=1.3), fl_wall('mitos de la soga', 'mitos', 'lo que te dijeron y no es así'), photo_tile('09-cielo-basset-orejas'),
        fl_stack('razas', '&', 'paseos'), fl_question(['¿por qué', 'una soga de', 'escalada?'], 'Es la misma cuerda que se usa para escalar: no se corta, no lastima la mano y se lava.'), fl_split(['pa-', 'seo'], ['lar-', 'go'], '¿cuánto camina tu perro por día?', 'dos vueltas, una larga'),
        photo_tile('59-byn-dalmatas-rojo', pos='50% 15%'), fl_wall('lavala lavala', 'lavarropas', 'agua fría, sin secarropas'), photo_tile('38-rescue-shake-butter')]))
    F.append(('Feed 4 · La forma corrida', 'Petiscos: el perro se sale de la máscara. Rosa, cobalto y lima con estrellas.', [
        petiscos('67-vizsla-catch-lilac', ['sogas que', 'tu perro'], ['va a', 'amar!!'], rep='soga de escalada para perros'), photo_tile('36-shiba-highfive-plum'),
        petiscos('72-boxer-closeup-plum', ['¿quién', 'tironea?'], ['ni', 'idea!!'], pal='pet-cobalt', W=78, L=11, T=18, shape='bean', shift=(2, 14), scale_h=.7, rep='hecha para tironear'),
        photo_tile('67-vizsla-catch-lilac'), petiscos('36-shiba-highfive-plum', ['chocala,', 'salimos'], ['en', '5 min!!'], pal='pet-lime', W=74, L=13, T=20, shape='rock', shift=(0, 14), scale_h=.7, rep='la soga que choca los cinco'), photo_tile('85-tres-patas-salto-pink'),
        petiscos('14-frenchie-red', ['ni un', 'tirón'], ['de', 'más!!'], pal='pet', W=84, L=8, T=10, shape='squircle', shift=(0, 22), scale_h=.6, rep='hecha para tironear'), photo_tile('33-pug-pink'),
        petiscos('85-tres-patas-salto-pink', ['tres', 'patas'], ['cero', 'drama!!'], pal='pet-cobalt', W=80, L=10, T=12, shape='oval', shift=(0, 14), scale_h=.7, rep='todos los perros salen')]))
    F.append(('Feed 5 · Stories fijadas y lámpara', 'Verde, lima y crema: el universo Bow Wow con un guiño a la lámpara de ikon.', [
        art(big(['de ikon', 'para la', 'vereda'], top=20, fit=80, color='#F3EBD3', uniform=True) + doodle('lamp', 20, 'position:absolute;left:40cqw;top:3cqw;', '#2F5E2E') +
            lockup('#2F5E2E', 4, 'left:50%;transform:translateX(-50%);bottom:7cqw;'), 'bow-lime', label='de ikon para la vereda'),
        photo_tile('14-frenchie-red'), art(big(['trucos', 'nuevos'], top=26, fit=80, color='#D2468F', uniform=True) + doodle('hydrant', 18, 'position:absolute;left:8cqw;bottom:6cqw;', '#2F5E2E'), 'bow-cream', label='trucos nuevos'),
        photo_tile('86-golden-bandana-cobalt'), art(big(['una hora', 'de plaza'], top=26, fit=80, color='#FFF04D', uniform=True) + doodle('ball', 18, 'position:absolute;right:8cqw;bottom:6cqw;', '#F47FB5'), 'fl-brown', label='una hora de plaza'),
        photo_tile('17-poodle-sky'), art(big(['el mimado', 'de la clase'], top=30, fit=80, color='#F3EBD3', uniform=True) + doodle('collar', 18, 'position:absolute;left:8cqw;top:6cqw;', '#D2468F'), 'bow-green', label='el mimado'),
        photo_tile('63-sheepdog-stack-pink'), art(big(['salí', 'lindo'], top=26, fit=70, color='#2F5E2E', uniform=True) + doodle('heart', 18, 'position:absolute;right:8cqw;top:8cqw;', '#D2468F'), 'bow-lime', label='salí lindo')]))
    F.append(('Feed 6 · Mezcla de lanzamiento', 'Cómo se vería la grilla de ikon la semana del lanzamiento, mezclando los siete recursos.', [
        company('60-byn-gran-danes-cobalto', ['Salimos'], pal='cobalt-pink', ratio='', ch=66, top=8), awaw('z1-doberman-rosa', 'guau', ratio='', ch=70),
        petiscos('67-vizsla-catch-lilac', ['sogas que', 'tu perro'], ['va a', 'amar!!'], rep='soga de escalada para perros'),
        fl_question(['¿por qué', 'una soga de', 'escalada?'], 'Es la misma cuerda que se usa para escalar.'), photo_tile('35-samoyed-tangled-sky'), card_word('z3-schnauzer-lima', 'ey!', pal='cobalt-pink'),
        photo_tile('65-corgi-behind-pink'), company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], ratio='', ch=66, top=8), fl_stack('razas', '&', 'paseos')]))
    body = ''.join(sec(f'{i + 1:02d}', t, d, feed(x)) for i, (t, d, x) in enumerate(F))
    page('feeds-v003.html', 'Feeds v3', 'Feeds v3', 'Seis grillas de la cuenta de ikon, una por cada referencia: atrás del perro, zoom, muros y nubes, la forma corrida, stories fijadas y una mezcla de lanzamiento.', f'<style>{PROFILE_CSS}</style>' + body, CHIPS)


WE = """<div class="grid" style="--c:3;margin-top:8px">
<div><h3 style="font-family:Anton;font-weight:400;text-transform:uppercase;font-size:1.5rem">Sale a la calle</h3><p class="cap">Cada producto se usa afuera: en la vereda, la plaza, el parque, el asado. Lo que sale a la calle se ve, se pregunta y se fotografía: el producto hace de aviso.</p></div>
<div><h3 style="font-family:Anton;font-weight:400;text-transform:uppercase;font-size:1.5rem">Un ritual de todos los días</h3><p class="cap">El paseo del perro, el mate en la plaza, el asado del domingo. Rituales que se repiten, así que se gasta, se repone y se regala.</p></div>
<div><h3 style="font-family:Anton;font-weight:400;text-transform:uppercase;font-size:1.5rem">Diseño en lo de siempre</h3><p class="cap">Objetos que hoy se venden feos o sin marca. Les ponemos color, nombre de barrio y una marca que se puede contar. La fábrica está en China; la marca, acá.</p></div>
</div>"""


def brandkit():
    M.g4.PRE = ''
    we_art = company('15-greyhound-lilac', ['Walking', 'economy'], pal='company', ratio='r34', ch=84, top=12,
                     corners=['La espina de todo', 'Todas las marcas', 'Lo que sale a la calle', 'Se ve, se vende'], lk=False)
    we = (f'<div class="grid" style="--c:2;align-items:center"><div>{we_art}</div><div>'
          f'<p style="font-size:1.1rem;max-width:52ch">Walking economy es la idea que sostiene a todas las marcas que queremos traer: '
          f'la economía de salir a caminar. INU es el paseo del perro; el bolso matero es la plaza; Aguante es el asado afuera. '
          f'Las que se quedan en casa, como Baldosa o NEKO, cuelgan de una que sí sale.</p>{WE}</div></div>')
    wall = M.wall([(company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], ratio='', ch=86, top=10), -1.2),
                   (petiscos('67-vizsla-catch-lilac', ['sogas que', 'tu perro'], ['va a', 'amar!!']), .8),
                   (company('60-byn-gran-danes-cobalto', ['Salimos'], pal='cobalt-pink', ratio='', ch=92, top=10), -.4),
                   (awaw('z1-doberman-rosa', 'guau', ratio='', ch=70), 1.1),
                   (company('62-byn-bulldog-naranja', ['Manos', 'libres'], pal='plum-lime', ratio='', ch=86, top=10), -.9)])
    b1 = grid([(M.shelter(company('60-byn-gran-danes-cobalto', ['Salimos', 'juntos'], pal='cobalt-pink', ratio='', ch=96, top=9)), '<b>Refugio de colectivo.</b> Afiche iluminado, 1,20 × 1,76 m.'),
               (M.billboard(art(big(['guau'], cls='g-round', top=3, fit=54, color='#FF3EA5', align='left', extra='left:5cqw;right:auto') + cut('z1-doberman-rosa', 62, 0, height=43) + badge(bc='#FF3EA5', bt='#FBEAD0', size=10, pos='left:6cqw;bottom:4cqw;') + lockup('#FF3EA5', 2.6, 'left:20cqw;bottom:6cqw;'), 'awaw', label='guau')), '<b>Cartel en ruta.</b> Sobre el cielo, la palabra redonda.')], 2)
    b2 = grid([(M.laptop(), '<b>Stickers en la compu.</b> Perros recortados con borde blanco, badge, lockup y palabras.'),
               (M.sheet(), '<b>Plancha de stickers.</b> Va en cada caja.')], 2)
    tees = grid([(M.tee('#FBEAD0', f'<div style="color:#FF3EA5">{lockup("#FF3EA5", 13, "position:static")}</div>', 34, 34), '<b>Remera crema.</b> Lockup rosa al pecho.'),
                 (M.tee('#111', art(big(["guau"], cls="g-round", top=0, fit=100, color="#FF3EA5") + cut("z1-doberman-rosa", "c", 0, height=100), "company", "r34", extra="--bg:transparent"), 30, 34), '<b>Remera negra.</b> El doberman delante de la palabra.'),
                 (M.tee('#0E9F57', f'<div style="position:relative;aspect-ratio:1;container-type:inline-size">{badge(bc="#FF3EA5", bt="#FBEAD0", size=100, pos="left:0;top:0;")}</div>', 30, 22), '<b>Remera verde.</b> El badge chico, como bordado.')], 3)
    caps = grid([(M.cap('#FF3EA5', '#E0338F', lockup('#FBEAD0', 4.4, 'position:static')), '<b>Gorra rosa.</b> Lockup bordado crema.'),
                 (M.cap('#111', '#1d1d1d', f'<div style="width:14cqw;color:#D7F264">{PAW}</div>'), '<b>Gorra negra.</b> La patita lima.'),
                 (M.cap('#07399C', '#062f80', f'<div class="g-round" style="font-size:7cqw;color:#FF8FC0">guau</div>'), '<b>Gorra cobalto.</b> Palabra redonda.')], 3)
    more = grid([(M.tote('#F1E9D2', f'<div style="aspect-ratio:4/5;container-type:inline-size">{petiscos("67-vizsla-catch-lilac", ["sogas que", "tu perro"], ["va a", "amar!!"], ratio="")}</div>'), '<b>Tote.</b> La forma corrida.'),
                 (M.bandana('#FF3EA5', '#FBEAD0'), '<b>Bandana.</b> Patitas y lockup.'),
                 (M.box(), '<b>Caja de envío.</b> Cinta rosa que se repite.'),
                 (M.cards(), '<b>Tarjetas.</b> Frente y dorso.'),
                 (M.phone(company('59-byn-dalmatas-rojo', ['Linda', 'juntada'], ratio='', ch=100, top=12, lk=False)), '<b>Funda de celular.</b> Linda juntada.'),
                 (M.phone(awaw('z2-basset-cobalto', 'olééé', pal='awaw-green', ratio='', ch=80, bc='#FF3EA5', top=10)), '<b>Funda verde.</b> El basset.')], 3)
    body = (f'<style>{M.CSS}</style>'
            + sec('00 · La idea madre', 'Walking economy', 'Antes que la marca, la espina: todo lo que hacemos sale a la calle con vos.', we, 'walking-economy')
            + sec('01 · Calle', 'Muro de afiches', 'Pegatina en la calle con cinco piezas de la gráfica nueva.', wall, 'calle')
            + sec('02 · Vía pública', 'Refugio y cartel', '', b1, 'via-publica')
            + sec('03 · Stickers', 'En la compu y en la caja', '', b2, 'stickers')
            + sec('04 · Remeras', 'Tres remeras', '', tees, 'remeras')
            + sec('05 · Gorras', 'Tres gorras', '', caps, 'gorras')
            + sec('06 · Y más', 'Tote, bandana, caja, tarjetas, fundas', '', more, 'mas'))
    page('brand-kit-v002.html', 'Brand kit v2', 'Brand kit v2', 'La marca puesta en el mundo: calle, vía pública, stickers, remeras, gorras, tote, bandana, caja, tarjetas y fundas. Todo dibujado en código con la gráfica v4, los perros recortados y el logo real. Arriba, la idea que sostiene todo: walking economy.', body, CHIPS)



# ---------- v3 / v4 (2026-12-01, second round of feedback) ----------
def mimado():
    return board([st_type(['donde ser', 'el mimado', 'de la clase', 'está bien'], k='76-chihuahua-throne-pink', ch=104, lead=1.04),
                  st_photo('62-byn-bulldog-naranja'),
                  st_stamp(['trucos nuevos', 'para perros', 'viejos', 'y nuevos'], k='38-rescue-shake-butter', ch=76, lead=1.04)], '#D7F264', 'stagger')


def zoom_trio():
    return board([st_photo('z1-doberman-rosa', word='guau', ink='#FF3EA5', acc='#0E9F57', dog_h=112),
                  st_photo('z2-basset-cobalto', word='olé', ink='#0E9F57', acc='#FF3EA5', dog_h=112),
                  st_photo('z3-schnauzer-lima', word='¿y?', ink='#07399C', acc='#FF3EA5', word_top=15, dog_h=108)], '#07399C')


def zoom_trio2():
    return board([st_photo('14-frenchie-red', word='mmm', ink='#FBEAD0', acc='#FFD43B', dog_h=104, maxs=44),
                  st_photo('86-golden-bandana-cobalt', word='ñam', ink='#FF8FC0', acc='#FFD43B', dog_h=108, maxs=44),
                  st_photo('36-shiba-highfive-plum', word='¡hola!', ink='#D7F264', acc='#FF8FC0', dog_h=104, maxs=44)], '#FBEAD0')


def anim():
  return [
    ('Salimos corriendo', '#FF3EA5', [
        m_story('video', '20-salchicha-corre', ['¡frená!'], '#07399C', '#FF3EA5', copy=None),
        m_story('video', '12-basset-ears', ['orejas', 'al viento'], '#FFD43B', '#07399C', cls='g-cond', fit=80),
        m_story('video', '08-dalmatian-jump', ['¡salimos!'], '#FF8FC0', '#FFD43B')]),
    ('La soga en casa', '#FFD43B', [
        m_story('video', '13-puppy-rope-nest', ['mi primera', 'soga'], '#7B2FBE', '#FF3EA5', cls='g-cond', fit=80),
        m_story('video', '19-chihuahua-trono', ['rey de la', 'vereda'], '#FFD43B', '#0E9F57', cls='g-cond', fit=80, width=82),
        m_story('video', '22-cucha', ['casa', 'nueva'], '#07399C', '#FF3EA5', width=86, head=-10)]),
    ('Hecha para tironear', '#07399C', [
        m_story('video', '02-tug-of-war', ['hecha para', 'tironear'], '#FBEAD0', '#07399C', cls='g-heavy', fit=82, lift=20, bx=5, by=11),
        m_story('video', '03-samoyed-tangled', ['me', 'enredé'], '#07399C', '#FF3EA5', width=86, bx=6, by=11),
        m_story('video', '05-collie-upside-down', ['patas', 'arriba'], '#FBEAD0', '#7B2FBE', cls='g-heavy', fit=82)]),
    ('Caras', '#D7F264', [
        m_story('video', '07-pug-tilt', ['¿¿y el', 'paseo??'], '#FBEAD0', '#07399C', width=86, bx=2, by=8),
        m_story('video', '14-boxer-sniff', ['huele a', 'plaza'], '#D7F264', '#FF8FC0', cls='g-cond', fit=76, width=84, bx=13),
        m_story('video', '09-shiba-wave', ['¡chau,', 'me voy!'], '#FFD43B', '#FF8FC0', width=88, bx=3, by=8)]),
]

def futura():
  return [
    m_story('video', '10-corgi-wiggle', ['meneo', 'con estilo'], '#FBEAD0', '#07399C', cls='g-futura', fit=76, width=86, bx=3, by=12),
    m_story('video', '11-saint-bernard-hat', ['dos', 'pisos'], '#FFD43B', '#FF3EA5', cls='g-futura', fit=70, width=78, fade=0, arch='#7B2FBE', lift=-10, bx=6, by=-6),
    m_story('video', '06-sheepdog-stack', ['todos', 'los', 'colores'], '#07399C', '#FF3EA5', cls='g-futura', fit=66, lead=.86, width=86, bx=-1, by=26),
]

def zoomsets():
  return [
    ('Zoom de estudio · cielo y rosa', '#FBEAD0', [
        m_story('photo', '17-poodle-sky', ['¿qué', 'mirás?'], '#FF3EA5', '#07399C', pos='50% 18%', zoom=1.28, copy='Soga naranja, pelo negro, cero dudas.'),
        m_story('photo', '63-sheepdog-stack-pink', ['no veo', 'nada'], '#FBEAD0', '#07399C', pos='50% 22%', zoom=1.3, copy='…pero salgo igual.'),
        m_story('photo', '72-boxer-closeup-plum', ['¿y mi', 'soga?'], '#D7F264', '#FF8FC0', pos='50% 30%', zoom=1.12, copy='La pregunta de todas las mañanas.')]),
    ('Zoom de estudio · cobalto y rojo', '#FF8FC0', [
        m_story('photo', '33-pug-pink', ['sonreí'], '#FBEAD0', '#07399C', pos='50% 30%', zoom=1.25, copy='Collar azul, lengua afuera.'),
        m_story('photo', '14-frenchie-red', ['mmm…'], '#FBEAD0', '#FFD43B', pos='50% 30%', zoom=1.2, copy='Está pensando a dónde ir.'),
        m_story('photo', '31-dalmatian-jump-cobalt', ['¡ya!'], '#FF8FC0', '#FFD43B', pos='50% 40%', zoom=1.1, copy='Cinco segundos después de ver la soga.')]),
]


def stories3():
    body = ''
    for i, (t, col, pcs) in enumerate(anim()):
        body += sec(f'{i + 1:02d} · Animadas', t, 'Clips en loop sobre su mismo color de estudio. Letra grande arriba, perro abajo, el lockup y un badge.' if i == 0 else '', board(pcs, col))
    n = len(anim())
    body += sec(f'{n + 1:02d} · Tipografía futura', 'Letra geométrica', 'Lo mismo con una geométrica pesada tipo Futura (Jost 800): más moda, más limpia.', board(futura(), '#111'))
    for j, (t, col, pcs) in enumerate(zoomsets()):
        body += sec(f'{n + 2 + j:02d} · Zoom', t, 'Las fotos de estudio, bien de cerca: una palabra de cómic arriba y una línea de campaña abajo. Sin recorte, con su propio fondo.' if j == 0 else '', board(pcs, col))
    k = n + 2 + len(zoomsets())
    body += sec(f'{k:02d} · Zoom recortado', 'Guau, olé, ¿y?', 'Los tres zooms sobre su mismo crema, el perro más grande y la palabra más arriba. El bloque va en cobalto para que la primera story se despegue.', zoom_trio())
    body += sec(f'{k:02d}b · Zoom recortado', 'Mmm, ñam, ¡hola!', 'Tres más con perros de estudio de cuerpo entero, cada uno sobre su propio color.', zoom_trio2())
    body += sec(f'{k + 1:02d} · Corregido', 'El mimado de la clase', 'Más aire entre líneas y un perro en cada story.', mimado())
    body += sec(f'{k + 2:02d} · En el teléfono', 'Con la isla del iPhone', 'Las stories dentro del teléfono, para presentar.',
                f'<div class="board" style="--fb:#FBEAD0">{phone(anim()[0][2][0])}{phone(futura()[2])}{phone(zoomsets()[0][2][0])}</div>')
    page('stories-v003.html', 'Stories v3', 'Stories v3', 'Stories animadas con los clips de estudio, tipografía futura y zooms tipo cómic. Fondos de color de estudio, nada de calle. Todo lo anterior sigue en Stories v2.', body, CHIPS)


def heroes_list():
  # (kind, clip, word 1, word 2, line, button, ink, font, layout)
  return [
    ('video', '20-salchicha-corre', 'sale', 'volando', 'Sogas de escalada para perros, diseñadas por ikon.', 'Armá tu kit', '#07399C', None, 'split'),
    ('video', '12-basset-ears', 'orejas', 'al viento', 'Paseos más largos, con una soga que no se corta.', 'Ver sogas', '#FFD43B', None, 'split'),
    ('video', '10-corgi-wiggle', 'meneo', 'incluido', 'Diez colores. Una soga para cada barrio.', 'Elegí tu color', '#FBEAD0', 'g-futura', 'split'),
    ('video', '08-dalmatian-jump', 'salimos', 'ya', 'Sogas, collares y correas cruzadas.', 'Comprar', '#FF8FC0', None, 'split'),
    ('video', '13-puppy-rope-nest', 'primera', 'soga', 'Kit cachorro: correa, collar y caja de regalo.', 'Regalar', '#7B2FBE', 'g-round', 'split'),
    ('video', '09-shiba-wave', 'chau,', 'me voy', 'Correa cruzada: manos libres para el mate.', 'Ver manos libres', '#FFD43B', None, 'split'),
  ]


def heroes_more():
  # all headlines sit on the vertical centre; split = one word each side, side = both words stacked beside an off-centre dog
  return [
    ('video', '03-samoyed-tangled', 'me', 'enredé', 'Por suerte se lava en el lavarropas.', 'Ver sogas', '#07399C', 'g-round', 'split'),
    ('video', '02-tug-of-war', 'hecha para', 'tironear', 'Soga de escalada: aguanta los tirones de verdad.', 'Comprar', '#FBEAD0', 'g-heavy', 'split'),
    ('video', '19-chihuahua-trono', 'rey de', 'la vereda', 'Una soga de cada color, para cada día.', 'Ver la gama', '#FFD43B', None, 'split'),
    ('video', '04-three-dachshunds', 'tres', 'salchichas', 'Talles del XS al XL, misma soga.', 'Ver talles', '#4A1332', None, 'split'),
    ('video', '22-cucha', 'casa', 'nueva', 'Llega en caja, con moño y tarjeta.', 'Regalar', '#07399C', 'g-round', 'split'),
    ('video', '06-sheepdog-stack', 'todos los', 'colores', 'La gama completa, de una.', 'Ver la gama', '#07399C', 'g-futura', 'split'),
    ('video', '11-saint-bernard-hat', 'dos', 'pisos', 'Un collar para el grande, uno para el chico.', 'Ver collares', '#FFD43B', 'g-futura', 'right'),
    ('video', '05-collie-upside-down', 'patas', 'arriba', 'Diez colores para elegir con calma.', 'Elegí tu color', '#FBEAD0', 'g-heavy', 'left'),
    ('video', '07-pug-tilt', '¿y el', 'paseo?', 'Correa, collar y bolsita: todo en un kit.', 'Armá tu kit', '#FBEAD0', 'g-round', 'right'),
    ('video', '14-boxer-sniff', 'huele a', 'plaza', 'Paseos largos, sogas que duran.', 'Comprar', '#D7F264', None, 'left'),
    ('video', '12-basset-ears', 'orejas', 'al viento', 'Paseos más largos, con una soga que no se corta.', 'Ver sogas', '#07399C', 'g-futura', 'right'),
    ('video', '13-puppy-rope-nest', 'primera', 'soga', 'Kit cachorro: correa, collar y caja de regalo.', 'Regalar', '#7B2FBE', 'g-round', 'left'),
  ]


def blocks_list():
    return [  # (clip, word 1, word 2, descriptive line, button, ink, block colour, page colour, font) · pairs picked to sit with each clip's wall
        ('20-salchicha-corre', 'sale', 'volando', 'Soga de escalada liviana: no pesa, no se corta y se lava. Para perros que salen disparados.', 'Armá tu kit', '#FBEAD0', '#07399C', '#F3EDE3', 'g-cond'),
        ('12-basset-ears', 'orejas', 'al viento', 'Paseos más largos con una correa que aguanta tirones y no lastima la mano.', 'Ver sogas', '#07399C', '#FBEAD0', '#F3EDE3', 'g-cond'),
        ('10-corgi-wiggle', 'meneo', 'incluido', 'Diez colores de soga para combinar con tu barrio, tu campera o tu perro.', 'Elegí tu color', '#B0145E', '#FBE3EC', '#F3EDE3', 'g-futura'),
        ('13-puppy-rope-nest', 'primera', 'soga', 'Kit cachorro: correa, collar y bolsita, en una caja lista para regalar.', 'Regalar', '#FBEAD0', '#6A3FA0', '#F3EDE3', 'g-round'),
        ('09-shiba-wave', 'chau,', 'me voy', 'Correa cruzada al pecho: dos manos libres para el mate y la bolsita.', 'Ver manos libres', '#450330', '#E6F2A6', '#F3EDE3', 'g-cond'),
        ('03-samoyed-tangled', 'me', 'enredé', 'Se enreda, se desenreda y va al lavarropas. Queda como nueva.', 'Ver sogas', '#07399C', '#E3F0F8', '#F3EDE3', 'g-round'),
        ('19-chihuahua-trono', 'rey de', 'la vereda', 'Una soga de cada color, una para cada día de la semana.', 'Ver la gama', '#FBEAD0', '#B0145E', '#F3EDE3', 'g-cond'),
        ('08-dalmatian-jump', 'salimos', 'ya', 'Sogas, collares y correas cruzadas, hechas para el paseo de todos los días.', 'Comprar', '#002B98', '#FFE3EE', '#F3EDE3', 'g-round'),
    ]


def heroes4():
    def hero(t):
        kind, n, a, b, sub, cta, ink, cls, lay = t
        return web_hero(kind, n, a, b, sub, cta, ink, cls=cls or 'g-cond', layout=lay)
    def g2(items):  # two columns, so a block of four reads as one screen
        return '<div class="grid" style="--c:2;gap:20px">' + ''.join(f'<div>{x}</div>' for x in items) + '</div>'
    more = heroes_more()
    allsplit = heroes_list() + [t for t in more if t[8] == 'split']
    side = [t for t in more if t[8] in ('left', 'right')]
    rows = sec('01 · Palabra a cada lado', 'Split', 'El clip al medio sobre la pared de estudio que copia su borde; una palabra a cada lado, mismo tamaño, en el centro vertical. Botón abajo al medio con su línea arriba.',
               g2([hero(t) for t in allsplit[:4]]) + '<div style="height:20px"></div>' + g2([hero(t) for t in allsplit[4:8]]) + '<div style="height:20px"></div>' + g2([hero(t) for t in allsplit[8:12]]))
    rows += sec('02 · Título apilado al costado', 'Apilado', 'El perro corrido a un lado y el título apilado del otro, centrado en el eje vertical.', g2([hero(t) for t in side[:4]]) + '<div style="height:20px"></div>' + g2([hero(t) for t in side[4:8]]))
    BL = blocks_list()
    blocks = [web_blocks('video', c, a, b, l, bt, ink, bb, pb, cls=f, flip=(i % 2 == 1)) for i, (c, a, b, l, bt, ink, bb, pb, f) in enumerate(BL)]
    equal = [web_blocks('video', c, a, b, l, bt, ink, bb, pb, cls=f, layout='equal', flip=(i % 2 == 0)) for i, (c, a, b, l, bt, ink, bb, pb, f) in enumerate(BL)]
    rows += sec('03 · En dos bloques', 'Bloques', 'Otra forma: el clip entero en su propio bloque redondeado, con la forma del video para que el perro nunca se recorte, y el título con una línea descriptiva en un bloque de otro color.',
                g2(blocks[:4]) + '<div style="height:20px"></div>' + g2(blocks[4:]))
    rows += sec('03b · Dos bloques iguales', 'Mitad y mitad', 'Los dos bloques del mismo ancho: el clip se funde en la pared de su bloque, con el perro entero.',
                g2(equal[:4]) + '<div style="height:20px"></div>' + g2(equal[4:]))
    mob = board([phone(m_story('video', '20-salchicha-corre', ['sale', 'volando'], '#07399C', '#FF3EA5', badge_on=False)),
                 phone(m_story('video', '12-basset-ears', ['orejas', 'al viento'], '#FFD43B', '#07399C', cls='g-cond', fit=80, badge_on=False)),
                 phone(m_story('video', '10-corgi-wiggle', ['meneo', 'incluido'], '#FBEAD0', '#07399C', cls='g-futura', fit=72, badge_on=False))], '#ECEAE6')
    rows += sec('04 · Mobile', 'El mismo hero en el celular', 'En mobile el título va arriba, centrado, y el clip abajo.', mob)
    page('heroes-v004.html', 'Heroes v4', 'Heroes v4 · video', f'{len(heroes_list()) + len(more) + 8} heroes para la tienda con los clips de estudio en loop, de a cuatro. Tres armados: palabra a cada lado, título apilado y en dos bloques. El título siempre centrado en el eje vertical. Los heroes anteriores siguen en Heroes v3.', rows, CHIPS)

# ---------- Brand kit v3 · Behance-style case with the photographic mockups (2026-12-01) ----------
BK_CSS = """
.bk{--gap:clamp(10px,1.4vw,18px)}
.bk-row{display:grid;gap:var(--gap);margin-bottom:var(--gap)}
.bk-2{grid-template-columns:repeat(2,minmax(0,1fr))}.bk-3{grid-template-columns:repeat(3,minmax(0,1fr))}.bk-4{grid-template-columns:repeat(4,minmax(0,1fr))}
.bk-12{grid-template-columns:1fr 2fr}.bk-21{grid-template-columns:2fr 1fr}
@media (max-width:760px){.bk-2,.bk-3,.bk-4,.bk-12,.bk-21{grid-template-columns:1fr}}
.bk figure{margin:0;position:relative;border-radius:6px;overflow:hidden;background:#e9e7e2}
.bk figure img{display:block;width:100%;height:100%;object-fit:cover}
.bk figcaption{position:absolute;left:12px;bottom:10px;font:500 .68rem/1 Poppins;letter-spacing:.06em;text-transform:uppercase;color:#fff;
  background:rgba(17,17,17,.0);}
.bk .cap2{font:500 .7rem/1.4 Poppins;letter-spacing:.06em;text-transform:uppercase;color:#777;margin:6px 0 0}
.bk-plate{border-radius:6px;display:grid;place-items:center;position:relative;container-type:inline-size;aspect-ratio:4/5}
.bk-plate .k{position:absolute;left:14px;bottom:12px;font:500 .68rem/1 Poppins;letter-spacing:.06em;text-transform:uppercase}
.bk-sw{border-radius:6px;aspect-ratio:3/4;display:flex;flex-direction:column;justify-content:flex-end;padding:14px;font:500 .75rem/1.4 Poppins}
.bk-sw b{display:block;font:600 1rem/1.2 Poppins}
.bk-type{border-top:1px solid #ddd;padding:22px 0;display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:baseline}
.bk-type .n{font:500 .72rem/1.4 Poppins;letter-spacing:.06em;text-transform:uppercase;color:#777}
@media (max-width:760px){.bk-type{grid-template-columns:1fr}}
.bk-cover{display:grid;grid-template-columns:1fr 1fr;gap:var(--gap)}
@media (max-width:760px){.bk-cover{grid-template-columns:1fr}}
.bk-txt{display:grid;grid-template-columns:1fr 1fr;gap:clamp(20px,4vw,64px);font-size:1.02rem;color:#333;max-width:1100px}
@media (max-width:760px){.bk-txt{grid-template-columns:1fr}}
"""


def bk_img(p, cap='', ratio='4/5', pos='50% 50%'):
    return (f'<figure style="aspect-ratio:{ratio}"><img src="{p}" alt="{esc(cap)}" loading="lazy" style="object-position:{pos}">'
            f'</figure><p class="cap2">{esc(cap)}</p>')


def bk_row(items, cls='bk-2'):
    return f'<div class="bk-row {cls}">' + ''.join(f'<div>{x}</div>' for x in items) + '</div>'


def brandkit3():
    F = 'fotos-v3/_thumbs/'
    I = 'images/_thumbs/'
    def plate(bg, fg, label, size=13, stack=False):
        return (f'<div class="bk-plate" style="background:{bg};color:{fg}">{lockup(fg, size, "position:static;", stack=stack)}'
                f'<span class="k">{esc(label)}</span></div>')
    cover = (f'<div class="bk-cover"><div class="bk-plate" style="background:#07399C;color:#FBEAD0;aspect-ratio:4/5">'
             f'{lockup("#FBEAD0", 15, "position:static;")}<span class="k">INU by ikon · identidad · 2026</span></div>'
             f'<div>{bk_img(F + "53-logo-caja-felpudo.jpg", "La caja, en la puerta")}</div></div>')
    over = ('<div class="bk-txt"><p><b>INU by ikon</b> es la línea de accesorios para perros de ikon, el estudio que diseña y fabrica lámparas en Buenos Aires. '
            'Sogas de escalada, collares, correas cruzadas y todo lo que sale a la calle con el perro.</p>'
            '<p>La marca cuelga de una idea: <b>walking economy</b>, la economía de salir a caminar. Lo que se usa afuera se ve, se pregunta y se fotografía, '
            'así que cada pieza está pensada para verse bien en la vereda, en la plaza y en el celular.</p></div>')
    logo = (bk_row([plate('#FBEAD0', '#FF3EA5', 'Crema · rosa'), plate('#07399C', '#FBEAD0', 'Cobalto · crema'), plate('#111', '#D7F264', 'Negro · lima')], 'bk-3')
            + bk_row([plate('#FF3EA5', '#FBEAD0', 'Rosa · crema', 11), plate('#D7F264', '#4A1332', 'Lima · ciruela', 11), plate('#4A1332', '#FF8FC0', 'Ciruela · rosa', 11), plate('#FFD43B', '#07399C', 'Amarillo · cobalto', 11)], 'bk-4'))
    sw = ''.join(f'<div class="bk-sw" style="background:{c};color:{t}"><b>{n}</b>{c}</div>' for n, c, t in [
        ('Crema', '#FBEAD0', '#111'), ('Rosa', '#FF3EA5', '#FBEAD0'), ('Cobalto', '#07399C', '#FBEAD0'), ('Lima', '#D7F264', '#111'),
        ('Ciruela', '#4A1332', '#FBEAD0'), ('Amarillo', '#FFD43B', '#111'), ('Cielo', '#66CCF6', '#111'), ('Negro', '#111111', '#FBEAD0')])
    colors = f'<div class="bk-row bk-4">{sw}</div>'
    type_ = ''.join(f'<div class="bk-type"><span class="n">{n}</span><div style="{st}">{t}</div></div>' for n, st, t in [
        ('Anton · titulares', 'font-family:Anton;font-size:clamp(3rem,8vw,7rem);line-height:.86;text-transform:uppercase', 'Salimos juntos'),
        ('Bagel Fat One · gritos', "font-family:'Bagel Fat One';font-size:clamp(3rem,8vw,7rem);line-height:.86;color:#FF3EA5", 'guau'),
        ('Jost 800 · moda', 'font-family:Jost;font-weight:800;font-size:clamp(2.6rem,7vw,6rem);line-height:.9;text-transform:uppercase;letter-spacing:-.03em', 'Todos los colores'),
        ('Poppins · texto', 'font-family:Poppins;font-size:1.2rem;max-width:52ch', 'Sogas de escalada para perros, diseñadas por ikon en Buenos Aires. Aguantan, no lastiman la mano y se lavan.')])
    # the AI stationery (navy + mustard, loose lockup) and the tissue-paper box are out until they are regenerated in the new palette
    pack = (bk_row([bk_img(I + '50-product-gift-box.jpg', 'Caja de regalo'), bk_img(F + '78-lata-galletitas.jpg', 'Lata de galletitas')])
            + bk_row([bk_img(F + '70-balsamo-pata-logo.jpg', 'Bálsamo para patas'), bk_img(F + '79-bowl-terrazo.jpg', 'Bowl'), bk_img(F + '54-logo-bolsa-picaporte.jpg', 'Tote')], 'bk-3'))
    stat = bk_row([bk_img(F + '72-mockup-credencial.jpg', 'Credencial'), bk_img(F + '77-mockup-pins.jpg', 'Pins'), bk_img(F + '73-mockup-stickers.jpg', 'Stickers')], 'bk-3')
    merch = (bk_row([bk_img(F + '80-buzo-humano.jpg', 'Buzo'), bk_img(F + '81-gorro-tejido.jpg', 'Gorro tejido')])
             + bk_row([bk_img(F + '82-toallon-bano.jpg', 'Toallón'), bk_img(F + '68-cama-naranja-logo.jpg', 'Cama'), bk_img(F + '69-cena-verde-logo.jpg', 'Plato')], 'bk-3'))
    tags = bk_row([bk_img(F + '57-tag-metal-inu.jpg', 'Chapita INU'), bk_img(F + '58-tag-pata-cielo.jpg', 'Chapita pata'), bk_img(F + '56-logo-chapita-cielo.jpg', 'Chapita redonda')], 'bk-3')
    prod = (bk_row([bk_img(I + '92-product-gama-completa.jpg', 'La gama'), bk_img(I + '45-product-collar-tower.jpg', 'Collares')])
            + bk_row([bk_img(I + '42-product-coil-butter.jpg', 'Correa'), bk_img(I + '46-product-crossbody-hook.jpg', 'Correa cruzada'), bk_img(I + '47-product-hand-knot.jpg', 'El nudo')], 'bk-3')
            + bk_row([bk_img(I + '43-product-set-grid.jpg', 'Kit'), bk_img(I + '49-product-collar-grid.jpg', 'Diez colores'), bk_img(I + '40-product-heart-knot.jpg', 'Corazón'), bk_img(F + '71-soga-juguete.jpg', 'Juguete')], 'bk-4'))
    digital = bk_row([phone(m_story('video', '20-salchicha-corre', ['¡frená!'], '#07399C', '#FF3EA5')),
                      phone(m_story('video', '13-puppy-rope-nest', ['mi primera', 'soga'], '#7B2FBE', '#FF3EA5', cls='g-cond', fit=80)),
                      phone(m_story('photo', '17-poodle-sky', ['¿qué', 'mirás?'], '#FF3EA5', '#07399C', pos='50% 18%', zoom=1.28))], 'bk-3')
    web = web_hero('video', '12-basset-ears', 'orejas', 'al viento', 'Paseos más largos, con una soga que no se corta.', 'Ver sogas', '#FFD43B')
    body = (f'<style>{BK_CSS}</style><div class="bk">'
            + sec('00', 'INU by ikon', '', cover, 'cover')
            + sec('01 · La idea', 'Walking economy', '', over, 'idea')
            + sec('02 · Logo', 'El lockup', 'INU en grande, BY chico y el logo real de ikon. Siempre en un par de colores que chocan un poco.', logo, 'logo')
            + sec('03 · Color', 'Ocho colores', '', colors, 'color')
            + sec('04 · Tipografía', 'Cuatro voces', '', type_, 'tipo')
            + sec('05 · Packaging', 'Lo que llega a casa', '', pack, 'packaging')
            + sec('06 · Papelería', 'Lo que se reparte', 'La papelería se rehace en la paleta nueva cuando haya créditos de generación.', stat, 'papeleria')
            + sec('07 · Merch y casa', 'Lo que se queda', '', merch, 'merch')
            + sec('08 · Chapitas', 'Lo que cuelga del collar', '', tags, 'chapitas')
            + sec('09 · Producto', 'La línea', '', prod, 'producto')
            + sec('10 · Digital', 'Stories y web', '', digital + f'<div style="margin-top:18px">{web}</div>', 'digital')
            + '</div>')
    page('brand-kit-v003.html', 'Brand kit v3', 'Brand kit v3', 'La identidad de INU armada como un case de estudio: logo, color, tipografía y la marca puesta en packaging, papelería, merch, chapitas, producto y digital, con las fotos de producto que ya generamos. El brand kit anterior sigue en v2.', body, CHIPS)


# ---------- Campañas surreales v1 (from the second Pinterest board) ----------
import surreal as SU


def web_frame(inner, url='inu.ikon.com.ar'):
    return f'<div class="web"><div class="wb-bar"><i></i><i></i><i></i><span>{url}</span></div>{inner}</div>'


def surreal_lines():
    L = []
    # 1 · llueven sogas
    L.append(('Llueven sogas', 'Como las referencias de cosas que caen del cielo: el perro quieto sobre su color y las sogas lloviendo alrededor, algunas por delante y otras por detrás del título.',
              [SU.rain('33-pug-pink', ['llueven', 'sogas'], '#FBEAD0', 'Pronóstico para el paseo: 100% de sogas.', seed=3),
               SU.rain('86-golden-bandana-cobalt', ['se cayó', 'del cielo'], '#FF8FC0', 'Y es tuya.', seed=7),
               SU.rain('36-shiba-highfive-plum', ['¡atajala!'], '#D7F264', 'Diez colores cayendo.', seed=11, cls='g-round')],
              [SU.rain('33-pug-pink', ['llueven', 'sogas'], '#FBEAD0', 'Pronóstico: 100% de paseo.', ratio='r916 round', seed=3, story=True),
               SU.rain('14-frenchie-red', ['traé', 'paraguas'], '#FBEAD0', '…o mejor una correa.', ratio='r916 round', seed=5, story=True),
               SU.rain('86-golden-bandana-cobalt', ['se cayó', 'del cielo'], '#FF8FC0', 'Y es tuya. Link en bio.', ratio='r916 round', seed=7, story=True)],
              SU.rain('33-pug-pink', ['llueven sogas'], '#FBEAD0', 'Sogas de escalada para perros, diseñadas por ikon.', ratio='r169', seed=9, ch=46), '#FFD43B'))
    # 2 · cabeza en las nubes
    L.append(('Con la cabeza en las nubes', 'Las fotos de cielo con nubes blancas planas, como de dibujo: el perro flota. El título va en el cielo libre, nunca sobre la cara.',
              [SU.sky('48-cielo-story-salto', ['paseo', 'celestial'], 'Sogas que no se cortan, ni acá arriba.', '#FBEAD0', title_top=14, pos='50% 60%'),
               SU.sky('15-cielo-weimaraner-pelota', ['¡arriba!'], 'Salto, pelota y soga que no se corta.', '#FBEAD0', title_top=14),
               SU.sky('47-cielo-story-cabeza', ['la cabeza en', 'las nubes'], 'Y los pies en la vereda.', '#FBEAD0', cls='g-cond')],
              [SU.sky('48-cielo-story-salto', ['paseo', 'celestial'], 'Ni acá arriba se corta.', '#FBEAD0', ratio='r916 round', title_top=30, story=True),
               SU.sky('83-cielo-patas-arriba', ['bajá,', 'que salimos'], 'La soga ya está en la puerta.', '#FBEAD0', ratio='r916 round', title_top=30, story=True, pos='50% 80%', cls='g-cond'),
               SU.sky('47-cielo-story-cabeza', ['en las', 'nubes'], 'Paseo de domingo.', '#FBEAD0', ratio='r916 round', title_top=30, story=True)],
              SU.sky('48-cielo-story-salto', ['paseo', 'celestial'], 'Paseos más largos, con una soga que no se corta.', '#FBEAD0', ratio='r169', pos='50% 55%', cls='g-round', nclouds=9), '#A9E3F5'))
    # 3 · hocicos
    L.append(('Hocicos', 'Un muro de palabra repetida y el perro en una ventana amarilla en el centro, como el afiche de la referencia. Todo centrado.',
              [SU.snoots('z1-doberman-rosa', 'HOCICOS', '#111', '#FBEAD0', '#FFD43B', line='Para los que huelen todo'),
               SU.snoots('z2-basset-cobalto', 'TRUFAS', '#07399C', '#FBEAD0', '#FF8FC0', line='Olfato fino, soga fina'),
               SU.snoots('72-boxer-closeup-plum', 'NARICES', '#4A1332', '#D7F264', '#FF8FC0', photo=True, pos='50% 35%', line='Huele a paseo')],
              [SU.snoots('z3-schnauzer-lima', 'HOCICOS', '#111', '#FBEAD0', '#FFD43B', ratio='r916 round', story=True, line='Para los que huelen todo'),
               SU.snoots('33-pug-pink', 'NARICES', '#FF3EA5', '#FBEAD0', '#07399C', ratio='r916 round', story=True, photo=True, pos='50% 30%', line='Una para cada nariz'),
               SU.snoots('z2-basset-cobalto', 'TRUFAS', '#07399C', '#FBEAD0', '#FF8FC0', ratio='r916 round', story=True, line='Olfato fino, soga fina')],
              SU.snoots('z1-doberman-rosa', 'HOCICOS', '#111', '#FBEAD0', '#FFD43B', ratio='r169', line='Ver sogas'), '#FFD43B'))
    # 4 · la pila
    L.append(('La pila', 'Como la princesa y el guisante: pilas de sogas y collares. El perro arriba de la pila y el título detrás, en el centro.',
              [SU.pila('76-chihuahua-throne-pink', 'la princesa', 'y la soga', '#FBEAD0', 'Una de cada color, para cada día.'),
               SU.pila('63-sheepdog-stack-pink', 'uno', 'más', '#FBEAD0', 'Siempre entra uno más.', cls='g-round', ch=70),
               SU.pila('32-three-dachshunds-lilac', 'torre', 'de paseos', '#4A1332', 'Tres salchichas, tres colores.', ch=62)],
              [SU.pila('76-chihuahua-throne-pink', 'la princesa', 'y la soga', '#FBEAD0', 'Una de cada color.', ratio='r916 round', story=True),
               SU.pila('63-sheepdog-stack-pink', 'apilá', 'colores', '#FBEAD0', 'La gama completa.', ratio='r916 round', story=True, cls='g-round'),
               SU.pila('76-chihuahua-throne-pink', 'uno', 'más', '#FBEAD0', 'Siempre entra uno más.', ratio='r916 round', story=True, cls='g-round')],
              SU.pila('76-chihuahua-throne-pink', 'la princesa', 'y la soga', '#FBEAD0', 'Una soga de cada color, para cada día.', ratio='r169'), '#D7F264'))
    I = 'images/_thumbs/'
    # 5 · detalles chicos
    L.append(('Detalles chicos', 'Del board nuevo: serif elegante, logo chiquito que respira y el color cálido de las fotos de referencia. El titular en dos partes, arriba a la izquierda y abajo a la derecha.',
              [SU.editorial('44-product-collar-macro', 'Detalles chicos,', 'paseos grandes.', 'Collar de soga trenzada. Hebilla de metal.', pos='50% 50%', ink='#4A1332'),
               SU.editorial('57-tag-metal-inu', 'Chapita', 'con nombre.', 'Grabada a mano, en Buenos Aires.', ink='#FBEAD0'),
               SU.editorial('48-product-harness-basenji', 'Calce perfecto.', 'Estilo perfecto.', 'El arnés de soga, del XS al XL.', ink='#FBEAD0')],
              [SU.editorial('58-tag-pata-cielo', 'Detalles', 'que se ven.', 'Chapita pata, celeste cielo.', ratio='r916 round', story=True, ink='#FBEAD0'),
               SU.editorial('44-product-collar-macro', 'Hecho', 'para durar.', 'Soga de escalada trenzada.', ratio='r916 round', story=True, ink='#4A1332'),
               SU.editorial('56-logo-chapita-cielo', 'Una chapita,', 'mil paseos.', 'Link en bio.', ratio='r916 round', story=True, ink='#FBEAD0', pos='50% 70%')],
              SU.editorial('45-product-collar-tower', 'Detalles chicos,', 'paseos grandes.', 'Collares de soga en diez colores. Ver la gama →', ratio='r169', centred=True, ink='#FBEAD0', pos='50% 50%'), '#E9DDCB'))
    # 6 · flash
    L.append(('Flash', 'Fotos y clips con flash, de noche: el perro bien iluminado, colores saturados y el título abajo, debajo de la cara.',
              [SU.flash('video', '23-flash-pasto', ['salida', 'de noche'], '#FBEAD0', 'La soga brilla con el flash.'),
               SU.flash('photo', '37-cel-flash-pug', ['¡flash!'], '#FBEAD0', 'Foto de las 2 a.m.', pos='50% 30%'),
               SU.flash('video', '24-flash-disco', ['noche', 'de gala'], '#FBEAD0', 'Collar rosa, pista llena.', acc='#FFD43B')],
              [SU.flash('video', '23-flash-pasto', ['salida', 'de noche'], '#FBEAD0', 'La soga brilla con el flash.', ratio='r916 round', story=True),
               SU.flash('photo', '41-flash-asado-amigos', ['asado', 'con amigos'], '#FBEAD0', 'Y el perro, invitado.', ratio='r916 round', story=True, cls='g-cond'),
               SU.flash('video', '24-flash-disco', ['noche', 'de gala'], '#FBEAD0', 'Collar rosa, pista llena.', ratio='r916 round', story=True, acc='#FFD43B')],
              SU.flash('video', '23-flash-pasto', ['salida', 'de noche'], '#FBEAD0', 'Sogas reflectivas para el paseo nocturno.', ratio='r169', pos='50% 45%'), '#111'))
    return L


def surreales():
    L = surreal_lines()
    body = ''
    for i, (t, p, keys, sts, hero, col) in enumerate(L):
        body += sec(f'{i + 1:02d} · Campaña', t, p,
                    '<h4 class="cap" style="margin:0 0 8px;text-transform:uppercase;letter-spacing:.08em">La imagen</h4>' + grid([(k, '') for k in keys], 3)
                    + '<h4 class="cap" style="margin:26px 0 8px;text-transform:uppercase;letter-spacing:.08em">Stories</h4>' + board(sts, col)
                    + '<h4 class="cap" style="margin:26px 0 8px;text-transform:uppercase;letter-spacing:.08em">Web y celular</h4>'
                    + f'<div class="grid" style="--c:3;grid-template-columns:2fr 1fr;align-items:center"><div>{web_frame(hero)}</div><div style="max-width:260px;margin:0 auto">{phone(sts[0])}</div></div>',
                    f'c{i + 1}')
    page('campanas-surreales-v001.html', 'Campañas surreales v1', 'Campañas surreales', 'Seis líneas sacadas del board nuevo de Pinterest: cosas que caen del cielo, perros en las nubes, el muro de palabras con el perro en una ventana, las pilas, detalles chicos en serif y flash de noche. Cada una con la imagen, stories, web y celular. Armadas solo con lo que ya teníamos: perros recortados sobre su color, las fotos de cielo y los productos recortados.', body, CHIPS)
    return L


def hub_inject():
    """Writes the Gráfica v4 blocks into the hub (index.html) between <!-- g4:NAME --> markers."""
    import re
    g4.PRE = 'brands/inu-by-ikon/'
    B = 'brands/inu-by-ikon/'
    G = 'display:grid;gap:clamp(12px,1.6vw,22px);grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));align-items:start'
    btn = 'display:inline-block;margin:4px 8px 0 0;padding:.55em 1.1em;border-radius:99px;background:#111;color:#fff;text-decoration:none;font-size:.85rem'
    we_art = company('15-greyhound-lilac', ['Walking', 'economy'], pal='company', ratio='r34', ch=84, top=12,
                     corners=['La espina de todo', 'Todas las marcas'], lk=False)
    brands = ''.join(f'<li style="padding:14px 0;border-top:1px solid #ddd"><b>{a}</b> · {b}</li>' for a, b in [
        ('INU by ikon', 'el paseo del perro, dos veces por día'), ('Bolso matero', 'la plaza y el mate afuera'),
        ('Aguante', 'el asado, el parque, la ruta'), ('Baldosa, NEKO', 'se quedan en casa, cuelgan de INU')])
    we = f"""<section class="sec" id="walking" data-group="marca">
  <div class="plate"><div class="top"><span class="idx">00 · La idea madre</span><span class="label">Borrador para discutir</span></div>
  <h2>Walking economy</h2>
  <p>La economía de salir a caminar. Es la espina de la máquina: todas las marcas que queremos traer son cosas que salen a la calle con vos. Lo que sale a la calle se ve, se pregunta y se fotografía, y así el producto hace de aviso.</p></div>
  <div style="{G};margin-top:var(--gap,24px)"><div>{we_art}</div>
  <div><p style="font-size:1.05rem;max-width:52ch;margin:0 0 10px">Tres reglas para elegir una marca nueva: <b>sale a la calle</b> (se usa afuera y se ve), <b>es un ritual</b> (se usa todos los días o todas las semanas, así que se gasta, se repone y se regala) y <b>hoy se vende sin diseño</b> (un objeto de fábrica al que le falta color, nombre y una marca que se pueda contar).</p>
  <ul style="list-style:none;padding:0;margin:0 0 14px">{brands}</ul>
  <a style="{btn};background:#E1001A" href="company/proximas-marcas-v001.html">Próximas marcas</a></div></div>
</section>"""
    marca = f"""<div class="g4band" style="margin-top:var(--gap,24px)">
  <div class="plate inu-plate on-light" style="--pc:#FBEAD0"><div class="top"><span class="idx">01 · Marca · Gráfica v4</span><span class="label">Nuevo · diciembre</span></div>
  <h2>La gráfica nueva</h2><p>Tipografía atrás del perro, perros que se acercan a la cámara, badges que giran, la forma corrida y colores que chocan. Sin cajas negras, y el logo siempre legible.</p>
  <p><a style="{btn}" href="{B}grafica-v004.html">Gráfica v4</a><a style="{btn}" href="{B}brand-kit-v003.html">Brand kit v3 · case</a><a style="{btn};background:#FF3EA5" href="{B}campanas-surreales-v001.html">Campañas surreales</a><a style="{btn}" href="{B}brand-kit-v002.html">Brand kit v2</a><a style="{btn}" href="{B}stories-v003.html">Stories v3 · animadas</a><a style="{btn}" href="{B}heroes-v004.html">Heroes v4 · video</a><a style="{btn}" href="{B}stories-v002.html">Stories v2</a><a style="{btn}" href="{B}feeds-v003.html">Feeds v3</a></p></div>
  <div class="bk" style="margin-top:14px"><style>{BK_CSS}</style>{bk_row([bk_img(B + 'images/_thumbs/50-product-gift-box.jpg', 'Caja de regalo'), bk_img(B + 'fotos-v3/_thumbs/73-mockup-stickers.jpg', 'Stickers'), bk_img(B + 'fotos-v3/_thumbs/80-buzo-humano.jpg', 'Merch'), bk_img(B + 'images/_thumbs/92-product-gama-completa.jpg', 'La gama')], 'bk-4')}{bk_row([bk_img(B + 'fotos-v3/_thumbs/77-mockup-pins.jpg', 'Pins'), bk_img(B + 'fotos-v3/_thumbs/81-gorro-tejido.jpg', 'Gorro'), bk_img(B + 'fotos-v3/_thumbs/57-tag-metal-inu.jpg', 'Chapita'), bk_img(B + 'fotos-v3/_thumbs/53-logo-caja-felpudo.jpg', 'Caja')], 'bk-4')}</div>
  <div style="{G};margin-top:14px">{awaw('z1-doberman-rosa', 'guau', ratio='r34', ch=100, top=4, cutx='c', badge_pos='left:5cqw;bottom:6cqw;', fit=84)}{company('60-byn-gran-danes-cobalto', ['Salimos', 'juntos'], pal='cobalt-pink', ratio='r34', ch=80, top=15)}{petiscos('67-vizsla-catch-lilac', ['sogas que tu perro', 'va a amar!!'], [], ratio='r34', rep='soga de escalada para perros', T=17, title_y=19)}</div>
</div>"""
    sp = '<div style="height:14px"></div>'
    def sub(t):
        return f'<h4 style="margin:22px 0 10px;font:600 .8rem/1 Poppins;letter-spacing:.08em;text-transform:uppercase;color:#666">{t}</h4>'
    # story trios two per row so the home does not get endless; each keeps its small title
    items = [(t, board(p, c)) for t, c, p in anim()] + [('Tipografía futura', board(futura(), '#111'))]
    items += [(t, board(p, c)) for t, c, p in zoomsets()]
    items += [('Zoom recortado', zoom_trio()), ('Mmm, ñam, ¡hola!', zoom_trio2()), ('El mimado de la clase', mimado()),
              ('En el teléfono', f'<div class="board" style="--fb:#FBEAD0">{phone(anim()[0][2][0])}{phone(futura()[2])}{phone(zoomsets()[0][2][0])}</div>'),
              ('En el teléfono · otras', f'<div class="board" style="--fb:#C3A6E6">{phone(anim()[1][2][2])}{phone(anim()[3][2][1])}{phone(futura()[1])}</div>')]
    st = ''.join('<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-bottom:6px">'
                 + ''.join(f'<div>{sub(t)}{h}</div>' for t, h in items[i:i + 2]) + '</div>' for i in range(0, len(items), 2))
    # heroes four per block, two columns, so the home stays short
    _h = [web_hero(kind, n, a, b, su, cta, ink, cls=cls or "g-cond", layout=lay) for kind, n, a, b, su, cta, ink, cls, lay in heroes_list() + heroes_more()]
    _h += [web_blocks('video', c, a, b, l, bt, ink, bb, pb, cls=f, flip=(i % 2 == 1)) for i, (c, a, b, l, bt, ink, bb, pb, f) in enumerate(blocks_list())]
    hs = ''.join('<div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px;margin-bottom:16px">'
                 + ''.join(f'<div>{x}</div>' for x in _h[i:i + 4]) + '</div>' for i in range(0, len(_h), 4))
    SL = surreal_lines()
    camp = ''.join(f'<div><a href="{B}campanas-surreales-v001.html#c{i + 1}" style="text-decoration:none;color:inherit">{keys[0]}<p class="cap"><b>{t}</b></p></a></div>' for i, (t, p, keys, sts, hero, col) in enumerate(SL))
    camp_st = board(SL[0][3], SL[0][5]) + sp + board(SL[2][3], SL[2][5])
    cont = f"""<div class="g4band" style="margin:var(--gap,24px) 0">
  <div class="ghead" data-group="campanas"><h3>Campañas surreales · seis líneas</h3><a class="lnk more" href="{B}campanas-surreales-v001.html">Página propia: campanas-surreales-v001</a></div>
  <div style="display:grid;gap:14px;grid-template-columns:repeat(auto-fit,minmax(min(100%,200px),1fr))">{camp}</div>

</div>
<div class="g4band" id="redes" data-group="redes" style="margin:var(--gap,24px) 0">
  <div class="ghead"><h3>Stories animadas, zooms y tríos</h3><a class="lnk more" href="{B}stories-v003.html">Página propia: stories-v003</a></div>
  {st}
  <div class="ghead" style="margin-top:34px"><h3>Heroes con video</h3><a class="lnk more" href="{B}heroes-v004.html">Página propia: heroes-v004</a></div>
  {hs}
  <div class="ghead" style="margin-top:34px"><h3>Heroes con foto</h3><a class="lnk more" href="{B}heroes-v002.html">Los 24: heroes-v002</a></div>
  <div style="display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:16px">{''.join(f'<a href="{B}heroes-v002.html"><img src="hub/shots/brands-inu-by-ikon-heroes-v002-{i}.jpg" alt="Hero {i + 1} de Heroes v2" loading="lazy" style="display:block;width:100%;border-radius:12px"></a>' for i in range(8))}</div>
</div>"""
    idx = os.path.join(os.path.dirname(os.path.dirname(BRAND)), 'index.html')
    h = open(idx).read()

    def put(h, name, html_, anchor, before=True):
        blk = f'<!-- g4:{name} -->\n{html_}\n<!-- /g4:{name} -->'
        if f'<!-- g4:{name} -->' in h:
            return re.sub(rf'<!-- g4:{name} -->.*?<!-- /g4:{name} -->', lambda m: blk, h, flags=re.S)
        i = h.index(anchor)
        return h[:i] + blk + '\n' + h[i:] if before else h[:i + len(anchor)] + '\n' + blk + h[i + len(anchor):]

    h = put(h, 'walking', we, '<section class="block" id="recorrido"')
    i = h.index('<ul class="barrios"'); j = h.index('</ul>', i) + len('</ul>')
    h = put(h, 'marca', marca, h[i:j], before=False)
    h = put(h, 'contenido', cont, '<div class="ghead" id="gh-shoots">')
    # the video heroes also live with the other websites, in the shop section
    tienda = f"""<div class="g4band" style="margin:var(--gap,24px) 0 0">
  <div class="ghead"><h3>Heroes con video · v4</h3><a class="lnk more" href="{B}heroes-v004.html">Página propia: heroes-v004</a></div>
  {hs}
</div>"""
    if '<!-- g4:tienda -->' in h:
        h = put(h, 'tienda', tienda, '')
    else:
        i = h.index('id="tienda"'); j = h.index('</section>', i)
        h = h[:j] + f'<!-- g4:tienda -->\n{tienda}\n<!-- /g4:tienda -->\n' + h[j:]
    head = ('<link href="https://fonts.googleapis.com/css2?family=Anton&family=Archivo+Black&family=Bagel+Fat+One&family=Instrument+Serif:ital@0;1&family=Jost:ital,wght@0,800;1,500&family=Poppins:ital,wght@0,300;0,600;1,300;1,400&display=swap" rel="stylesheet">'
            '<link rel="stylesheet" href="brands/inu-by-ikon/store/lockup.css"><link rel="stylesheet" href="brands/inu-by-ikon/g4/g4.css">')
    h = h.replace('family=Bagel+Fat+One&family=Poppins', 'family=Bagel+Fat+One&family=Jost:ital,wght@0,800;1,500&family=Poppins')
    if 'Instrument+Serif' not in h:
        h = h.replace('family=Bagel+Fat+One&family=Jost', 'family=Bagel+Fat+One&family=Instrument+Serif:ital@0;1&family=Jost', 1)
    if 'g4/g4.css' not in h:
        h = h.replace('<link rel="stylesheet" href="hub/hub.css">', '<link rel="stylesheet" href="hub/hub.css">' + head, 1)
    if 'g4/fit.js' not in h:
        h = h.replace('<script src="hub/logo-contrast.js" defer></script>', '<script src="hub/logo-contrast.js" defer></script>\n<script src="brands/inu-by-ikon/g4/fit.js" defer></script>', 1)
    if 'id="g4-oval"' not in h:
        h = h.replace('<body>', '<body>' + blob_defs(), 1)
    open(idx, 'w').write(h)
    print('hub updated')


if __name__ == '__main__':
    if 'test' in sys.argv:
        test()
    else:
        grafica(); stories(); feeds(); brandkit(); brandkit3(); stories3(); heroes4(); surreales(); hub_inject()
