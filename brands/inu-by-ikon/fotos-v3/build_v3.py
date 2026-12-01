#!/usr/bin/env python3
"""INU by ikon · fotos v3 build.

Globs whatever is in fotos-v3/*.png and videos/cielo-*.mp4 right now, makes JPG thumbs
(fotos-v3/_thumbs/, max 1400 px, quality 84) and poster frames, measures brightness under the
logo areas with Pillow, and regenerates four pages next to this folder:

  fotos-v3.html        gallery of the new photos, logo overlay (Logo sí/no toggle works)
  stories-v001.html    story / reel trios in phone mockups
  campanas-v003.html   four campaigns built from the new photos
  brand-kit-v001.html  logo variants, applications, palette, type, photo rules, do/don't

Run again whenever new photos or videos land:  python3 fotos-v3/build_v3.py
Missing files are skipped (each slot has fallbacks), so the pages never show a broken image.
"""
import glob, html, json, os, re, subprocess

from PIL import Image, ImageStat

HERE = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(HERE)                      # brands/inu-by-ikon
os.chdir(BASE)
TH = 'fotos-v3/_thumbs'
os.makedirs(TH, exist_ok=True)
E = html.escape

# ───────────────────────────── photos ─────────────────────────────
NAMES = json.load(open('fotos-v3/names.json'))
P = {}          # name -> info
NUM = {}        # '01' -> name
for n in NAMES:
    NUM[n[:2]] = n
    png = f'fotos-v3/{n}.png'            # local source; the published copy is fotos-v3/<name>.jpg
    if not os.path.exists(png):
        png = f'fotos-v3/{n}.jpg'
    if not os.path.exists(png):
        continue
    th = f'{TH}/{n}.jpg'
    try:
        if not os.path.exists(th) or os.path.getmtime(th) < os.path.getmtime(png):
            im = Image.open(png).convert('RGB')
            im.thumbnail((1400, 1400), Image.LANCZOS)
            im.save(th, quality=84, optimize=True, progressive=True)
        im = Image.open(th)
        small = im.convert('L').resize((80, max(1, round(80 * im.height / im.width))))
        full = f'fotos-v3/{n}.jpg'
        P[n] = {'src': th, 'full': full if os.path.exists(full) else th, 'w': im.width, 'h': im.height, 'g': small}
    except Exception as ex:          # half-written file while downloads are still landing
        print('skip', n, ex)


def nm(k):
    """'47' or '47-cielo-story-cabeza' -> full name if the photo exists, else None."""
    n = NUM.get(k[:2]) if len(k) <= 2 else k
    return n if n in P else None


def first(*ks, avoid=()):
    for k in ks:
        n = nm(k)
        if n and n not in avoid:
            return n
    for k in ks:                      # allow a repeat rather than nothing
        n = nm(k)
        if n:
            return n
    return None


def lum(n, box=(.3, .42, .7, .58)):
    g = P[n]['g']
    W, H = g.size
    c = g.crop((int(box[0] * W), int(box[1] * H), max(int(box[2] * W), int(box[0] * W) + 1), max(int(box[3] * H), int(box[1] * H) + 1)))
    return ImageStat.Stat(c).mean[0] / 255


def ink(n, box=(.3, .42, .7, .58)):
    """black or white logo, whichever reads better on the area under it"""
    return '#111' if lum(n, box) > .6 else '#fff'


def img(n, cls='', alt=None, lazy=True):
    i = P[n]
    a = E(alt if alt is not None else CAP.get(n[:2], ('', ''))[0])
    return (f'<img class="{cls}" src="{i["src"]}" width="{i["w"]}" height="{i["h"]}" alt="{a}"'
            + (' loading="lazy" decoding="async"' if lazy else '') + '>')


def ar(n):
    return f'{P[n]["w"]}/{P[n]["h"]}'


# ───────────────────────────── videos ─────────────────────────────
V = {}
for f in sorted(glob.glob('videos/cielo-*.mp4') + glob.glob('videos/anim-*.mp4') + glob.glob('videos/reel-05-*.mp4')):
    stem = os.path.basename(f)[:-4]
    poster = f'{TH}/poster-{stem}.jpg'
    if not os.path.exists(poster) or os.path.getmtime(poster) < os.path.getmtime(f):
        try:
            subprocess.run(['ffmpeg', '-y', '-loglevel', 'error', '-ss', '0.6', '-i', f, '-frames:v', '1',
                            '-vf', 'scale=900:-2', '-q:v', '4', poster], check=True, timeout=60)
        except Exception as ex:
            print('poster failed', f, ex)
            continue
    if os.path.exists(poster):
        w, h = Image.open(poster).size
        V[stem] = {'src': f, 'poster': poster, 'w': w, 'h': h}


def vid(*stems):
    for s in stems:
        if s in V:
            return s
    return None


# ───────────────────────────── logos ─────────────────────────────
VN = {'futura': 'INU · BY · ikon (Futura)', 'soga': 'Soga', 'lisa': 'Soga lisa', 'collar': 'El collar'}
VS = {'futura': 'Futura', 'soga': 'Soga', 'lisa': 'Soga lisa', 'collar': 'El collar'}
VARS = ['soga', 'lisa', 'collar', 'futura']
SYM = {}


def _sym(key, fname):
    t = open(f'logo/options-v002/{fname}').read()
    t = re.sub(r'<\?xml.*?\?>', '', t)
    t = re.sub(r'<!--.*?-->', '', t, flags=re.S)
    t = re.sub(r'<style>.*?</style>', '', t, flags=re.S)
    W, H = map(float, re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"', t).groups())
    m = float(re.search(r'<svg x="([\d.]+)"', t).group(1))
    body = t[t.index('>', t.index('<svg')) + 1:t.rindex('</svg>')]
    body = body.replace('#000', 'currentColor')
    vb = (m - 3, m - 3, W - 2 * m + 6, H - 2 * m + 6)
    SYM[key] = {'vb': '%.2f %.2f %.2f %.2f' % vb, 'w': vb[2], 'h': vb[3],
                'sym': f'<symbol id="lg-{key}" viewBox="{"%.2f %.2f %.2f %.2f" % vb}">{body}</symbol>'}


for k, f in [('lisa', 'inu-by-ikon-v002-02-soga-lisa-line.svg'), ('lisa-stack', 'inu-by-ikon-v002-02-soga-lisa-stack.svg'),
             ('collar', 'inu-by-ikon-v002-03-el-collar-line.svg'), ('collar-stack', 'inu-by-ikon-v002-03-el-collar-stack.svg')]:
    _sym(k, f)
SPRITE = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><defs>' + ''.join(s['sym'] for s in SYM.values()) + '</defs></svg>'
LK = ('<span class="lk{st}" aria-label="INU by ikon"><span class="inu">INU</span><span class="lk-by"><span class="by">BY</span>'
      '<span class="ik" role="img" aria-label="ikon"></span></span></span>')


def logo(v, col='#111', fs='1em', cls='', ov=False, stack=False, style=''):
    """One lockup. fs = font-size; all four variants come out about the same optical size."""
    a = ' data-logo-overlay' if ov else ''
    if v in ('futura', 'soga'):
        inner = LK.format(st=' stack' if stack else '')
        cls = (cls + ' t-futura') if v == 'futura' else cls
    else:
        key = v + ('-stack' if stack else '')
        s = SYM[key]
        h = s['h'] / 144 * .74
        inner = (f'<svg viewBox="{s["vb"]}" style="height:{h:.3f}em;aspect-ratio:{s["w"]:.1f}/{s["h"]:.1f}" role="img" '
                 f'aria-label="INU by ikon"><use href="#lg-{key}"/></svg>')
    return f'<span class="lg lg-{v} {cls}"{a} style="color:{col};font-size:{fs};{style}">{inner}</span>'


# ───────────────────────────── captions ─────────────────────────────
CAP = {
 '01': ('Borzoi al viento', 'Pelo largo, cielo largo, soga cobalto.'),
 '02': ('Salchicha en órbita', 'Lo más alto que estuvo un salchicha.'),
 '03': ('Dálmata al atardecer', 'Salto en la playa, soga roja atrás.'),
 '04': ('Terraza con caniche', 'Tanques de agua, nubes y lila.'),
 '05': ('Golden por la ventanilla', 'Orejas en modo avión, collar esmeralda.'),
 '06': ('Galgo en el médano', 'Arnés manteca y nada más.'),
 '07': ('Tres asoman', 'Pug, corgi y jack russell revisan la cámara.'),
 '08': ('Shiba y avión', 'Despega uno, despega el otro.'),
 '09': ('Basset con orejas al viento', 'Collar rosa, cara de capitán.'),
 '10': ('Bull terrier en el muro', 'Celeste, rojo y cielo.'),
 '11': ('Frenchie a upa', 'El nene lo sube, el arnés celeste lo sostiene.'),
 '12': ('Afgano y tormenta', 'Viene lluvia; él igual posa.'),
 '13': ('Beagle y barrilete', 'Mira el barrilete, no a vos.'),
 '14': ('Samoyedo nube', '¿Dónde termina el perro y empieza la nube?'),
 '15': ('Weimaraner al vuelo', 'La pelota roja, un segundo antes.'),
 '16': ('Cocker y burbujas', 'Correa manteca, persecución seria.'),
 '17': ('La ceramista', 'Manos en el barro, whippet en la banqueta.'),
 '18': ('La ilustradora', 'Corgi en la falda, lápiz en la mano.'),
 '19': ('El tatuador', 'El pitbull de collar rosa cuida el turno.'),
 '20': ('La florista', 'Jack russell sobre el mostrador, collar mandarina.'),
 '21': ('La DJ', 'Ella elige el disco, el galgo elige el sillón.'),
 '22': ('La arquitecta', 'Dálmata inspeccionando maquetas.'),
 '23': ('El cocinero', 'Cierre del turno, sobremesa con el perro.'),
 '24': ('La fotógrafa', 'Caniche en la vereda, rollo de 36.'),
 '25': ('El carpintero', 'Labrador viejo entre el aserrín.'),
 '26': ('El bandoneonista', 'San Telmo, balcón y oyente fiel.'),
 '27': ('La diseñadora', 'Borzoi tirado sobre los rollos de tela.'),
 '28': ('El serigrafista', 'Afiches colgados, beagle en el rincón.'),
 '29': ('Pared roja', 'Labrador negro y sombra larga.'),
 '30': ('Portón verde', 'Caniche blanco, correa mandarina.'),
 '31': ('Azulejos', 'Salchicha y fachada cobalto.'),
 '32': ('Bici en La Boca', 'Perro en la canasta, soga lima.'),
 '33': ('Banco amarillo', 'Dos amigas, dos perros, todo combina.'),
 '34': ('Kiosco lila', 'El diariero y su terrier.'),
 '35': ('Senda peatonal', 'Visto desde el balcón: soga larga, sombra larga.'),
 '36': ('Vizsla y celeste', 'Naranja sobre celeste, a propósito.'),
 '37': ('Flash de noche', 'El pug ya eligió la correa.'),
 '38': ('Selfie en el ascensor', 'Ascensor viejo, jack russell nuevo.'),
 '39': ('Vereda de otoño', 'Zapatillas, patas y hojas.'),
 '40': ('Cachorro dormido', 'La correa espera enrollada.'),
 '41': ('Asado con flash', 'Tres perros, tres colores, cero vergüenza.'),
 '42': ('Día de lluvia', 'Nariz contra el vidrio: hoy no se sale.'),
 '43': ('Backstage', 'Casting de salchichas, fondo lila.'),
 '44': ('Perchero', 'Seis colores colgados, listos para salir.'),
 '45': ('El nudo', 'Hecho a mano, sobre granito.'),
 '46': ('La silla', 'Collares apilados en seis colores.'),
 '47': ('Asoma', 'Una cabeza y todo el cielo para escribir.'),
 '48': ('Salto', 'Jack russell y collar rosa en el aire.'),
 '49': ('Cachorro al atardecer', 'Lo levanta hacia el cielo rosa.'),
 '50': ('Costanera', 'Un perro grande y un cielo más grande.'),
 '51': ('Pastizal', 'Solo asoman dos cabezas.'),
 '52': ('El paseador', 'Ocho perros, ocho colores, un puente.'),
 '53': ('La caja', 'Apenas abierta, en el felpudo.'),
 '54': ('La bolsa', 'Colgada del picaporte, se escapa la soga.'),
 '55': ('El estante', 'Correas, collares y cajitas en el local.'),
 '56': ('Chapita al cielo', 'Bronce grabado bajo el mentón.'),
 '57': ('Chapita INU', 'Las tres letras en metal, colgando del collar mandarina.'),
 '58': ('Chapita pata', 'Esmaltada celeste, sobre soga celeste.'),
 '59': ('Dálmatas, rojo', 'Todo en blanco y negro menos el collar.'),
 '60': ('Gran danés, cobalto', 'El único color es la soga.'),
 '61': ('Pug y galgo', 'Dos tamaños, dos colores: rosa y lima.'),
 '62': ('Bulldog, mandarina', 'Blanco y negro con collar a color.'),
 '63': ('Desde la correa: vereda', 'Lo que ves vos cuando salen.'),
 '64': ('Desde la correa: cielo', 'Te mira desde abajo, vos desde arriba.'),
 '65': ('Desde la correa: playa', 'Arena, soga y mar.'),
 '66': ('Grande y chiquito', 'Gran danés y chihuahua contra el cielo.'),
 '67': ('Correo', 'Un golden trae el sobre rosa.'),
 '68': ('Cama mandarina', 'Un afgano y el logo chiquito en el costado.'),
 '69': ('Cena en verde', 'Mesa puesta para uno de cuatro patas.'),
 '70': ('Bálsamo de patitas', 'Cuidado para las almohadillas.'),
 '71': ('Juguete de soga', 'El nudo para tironear: gana el que suelta último.'),
 '72': ('Credencial', 'Cinta lima y tarjeta del equipo.'),
 '73': ('Stickers', 'Para la caja, la compu y el termo.'),
 '74': ('Bolsa en la calle', 'La bolsa sale a pasear, el perro también.'),
 '75': ('Papelería', 'Tarjetas, sobres y etiquetas.'),
 '76': ('Papel de seda', 'Rosa, cerrado con un sticker redondo.'),
 '77': ('Pins', 'Esmaltados, para la campera de jean.'),
 '78': ('Lata de galletitas', 'Premios en lata, con logo.'),
 '79': ('Bowl de granito', 'El plato de todos los días, y alguien con sed.'),
 '80': ('Buzo', 'Para el humano de la correa. El galgo no lo comparte.'),
 '81': ('Gorro tejido', 'El shiba lo luce mejor que nadie.'),
 '82': ('Toallón', 'Después del baño, envuelto como un burrito.'),
 '83': ('Patas arriba', 'Panza al sol y cielo de fondo.'),
 '84': ('La correa desde arriba', 'Piso rosa, soga cobalto: una línea que dibuja.'),
}
BRANDED = {f'{i:02d}' for i in list(range(53, 59)) + list(range(67, 83))}   # logo already in the photo

# ───────────────────────────── shared page parts ─────────────────────────────
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
         '<link href="https://fonts.googleapis.com/css2?family=Anton&family=Bagel+Fat+One&family=Instrument+Serif:ital@0;1'
         '&family=Jost:wght@400;500;600;700&family=Poppins:wght@400;500;600;700&display=swap" rel="stylesheet">'
         '<link rel="stylesheet" href="store/lockup.css">')
CSS = """
:root{--cob:#07399C;--but:#FED869;--tan:#FC6A21;--pink:#FB2980;--lil:#C3A6E6;--eme:#015F3D;--red:#C10715;--sage:#91977B;--plum:#4A1332;--sky:#7BB5DA;--lime:#D7F264;--cream:#F4ECDD}
@font-face{font-family:'INU Cond';font-weight:800;src:local('Futura Condensed ExtraBold'),local('Futura-CondensedExtraBold')}
*{box-sizing:border-box}
html{font-size:clamp(15px,calc(.45vw + 9px),20px);-webkit-text-size-adjust:100%}
body{margin:0;background:#F3F3F5;color:#111;font-family:Poppins,system-ui,sans-serif;line-height:1.5;overflow-x:hidden;
 --g:clamp(16px,4vw,96px);--fut:Futura,'Jost',sans-serif;--cond:'INU Cond','Anton',Impact,sans-serif;--serif:'Instrument Serif',Georgia,serif;--bagel:'Bagel Fat One',Poppins,sans-serif}
img,video,svg{display:block;max-width:100%}
h1,h2,h3,h4,p,figure,ul,ol{margin:0}ul,ol{padding:0;list-style:none}a{color:inherit}
h1,h2,h3{font-family:var(--fut);font-weight:500;text-transform:lowercase;letter-spacing:-.01em;line-height:1.02}
.top{padding:1.2rem var(--g) .6rem;display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap}
.top .lg{font-size:1.6rem}.top .v{font-size:.72rem;font-weight:500;color:#55555C;text-transform:uppercase;letter-spacing:.14em}
.menu{display:flex;gap:1.3rem;overflow-x:auto;padding:.8rem var(--g);border-bottom:1px solid #DCDCE2;scrollbar-width:none;font-family:var(--fut);font-size:.85rem;white-space:nowrap;max-width:100vw}
.menu::-webkit-scrollbar{display:none}.menu a{text-decoration:none;color:#77777F;text-transform:lowercase}.menu a:hover{color:#111}
.intro{padding:clamp(2rem,5vw,5rem) var(--g) 0}
.intro h1{font-size:clamp(2.4rem,7vw,7rem);max-width:12em}
.intro p{margin-top:1.2rem;max-width:64ch;color:#333}
.sec{padding:clamp(3rem,6vw,6.5rem) var(--g) 0;scroll-margin-top:1rem}
.sh{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:1.2rem;margin-bottom:clamp(1.2rem,2.4vw,2.4rem)}
.sh .no{font-family:var(--fut);font-size:clamp(1.1rem,2vw,2rem);color:#9A9AA2;line-height:1.3}
.sh h2{font-size:clamp(1.9rem,4.2vw,4.4rem)}
.sh p{grid-column:2;max-width:66ch;color:#333;margin-top:.6rem;font-size:.95rem}
.sh .meta{font-size:.68rem;color:#77777F;text-transform:uppercase;letter-spacing:.12em}
@media(max-width:700px){.sh{grid-template-columns:minmax(0,1fr)}.sh p{grid-column:1}}
.pill{display:inline-flex;align-items:center;gap:.4em;font:500 .64rem/1 Poppins,sans-serif;letter-spacing:.12em;text-transform:uppercase;border:1px solid currentColor;border-radius:99px;padding:.5em .95em;white-space:nowrap}
.lg{display:inline-flex;align-items:center;justify-content:center;line-height:1;white-space:nowrap;flex:none}
.lg .lk{color:inherit}.lg svg{width:auto;max-width:none;overflow:visible}
footer{padding:4rem var(--g) 9rem;font-size:.8rem;color:#55555C;max-width:70ch}
"""


def page(fname, title, css, body, label):
    top = (f'<div class="top">{logo("futura", "#111", "1.6rem")}<span class="v">{E(label)}</span></div>')
    doc = (f'<!doctype html>\n<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">'
           f'<title>INU by ikon · {E(title)}</title><meta name="robots" content="noindex">{FONTS}<style>{CSS}{css}</style></head>'
           f'<body>{SPRITE}{top}{body}<script src="../../hub/nav.js" data-pos="bottom" defer></script></body></html>\n')
    open(fname, 'w').write(doc)
    print('built', fname, f'{len(doc) // 1024} KB')


# ═════════════════════════════ 1 · fotos-v3.html ═════════════════════════════
GROUPS = [
 ('cielo', 'Mirá para arriba', 'Perros contra el cielo, desde abajo. Aire de sobra para escribir encima.',
  [f'{i:02d}' for i in list(range(1, 17)) + list(range(47, 53)) + [66, 83]]),
 ('correa', 'Desde la correa', 'El perro visto por los ojos del dueño: la mano, la soga y él.', ['63', '64', '65']),
 ('byn', 'Blanco y negro, collar a color', 'Todo gris menos la soga. Se lee de lejos.', ['59', '60', '61', '62']),
 ('taller', 'Gente que hace', 'Gente creativa de Buenos Aires en su taller, con su perro al lado.', [f'{i:02d}' for i in range(17, 29)]),
 ('color', 'Paredes de Buenos Aires', 'Muros pintados, portones y kioscos que combinan con la soga.', [f'{i:02d}' for i in range(29, 37)]),
 ('celu', 'Desde el celu', 'Flash, espejo, vereda y backstage: lo que se sube en el momento.', [f'{i:02d}' for i in range(37, 44)]),
 ('detalle', 'Detalles de soga', 'Nudos, colores y la correa como dibujo.', ['44', '45', '46', '71', '84']),
 ('logo', 'Producto con logo y chapitas', 'La caja, la bolsa, el local y las chapitas de metal.', [f'{i:02d}' for i in range(53, 59)]),
 ('marca', 'Producto y piezas de marca', 'Cama, bálsamo, credencial, stickers, papelería, lata, bowl, ropa.',
  [f'{i:02d}' for i in range(67, 83) if i != 71]),
]


def build_fotos():
    css = """
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.4rem}
.chips a{text-decoration:none}
.cols{columns:3;column-gap:clamp(.8rem,1.4vw,1.6rem)}
@media(max-width:1000px){.cols{columns:2}}
.ft{break-inside:avoid;margin:0 0 clamp(1rem,1.8vw,2rem)}
.ft .fr{position:relative;display:block;overflow:hidden;border-radius:.5rem;background:#E3E3E7;container-type:inline-size}
.ft .fr img{width:100%;height:auto}
.ov{position:absolute;left:50%;top:50%;transform:translate(-50%,-50%);pointer-events:none}
.ft figcaption{display:grid;grid-template-columns:auto minmax(0,1fr);column-gap:.7rem;font-size:.78rem;padding:.6rem 0 0;line-height:1.35}
.ft figcaption b{font-family:var(--fut);font-weight:500;color:#9A9AA2}
.ft figcaption strong{font-weight:600}.ft figcaption span{color:#444}
.ft figcaption em{grid-column:2;font-style:normal;font-size:.62rem;letter-spacing:.1em;text-transform:uppercase;color:#8A8A93;margin-top:.25rem}
.vids{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,18rem),1fr));gap:1rem}
.vids figure{background:#111;border-radius:.5rem;overflow:hidden}.vids video{width:100%;height:auto}
.vids figcaption{color:#ddd;font-size:.75rem;padding:.5rem .7rem}
.miss{font-size:.75rem;color:#8A8A93;margin-top:-.6rem;margin-bottom:1rem}
"""
    body = ''
    chips = ''
    total = 0
    k = 0
    for gid, title, sub, keys in GROUPS:
        have = [nm(x) for x in keys if nm(x)]
        miss = [x for x in keys if not nm(x)]
        if not have:
            continue
        total += len(have)
        chips += f'<a class="pill" href="#{gid}">{E(title)} · {len(have)}</a>'
        tiles = ''
        for n in have:
            num = n[:2]
            t, c = CAP.get(num, (n[3:].replace('-', ' '), ''))
            if num in BRANDED:
                ov, lab = '', 'Logo ya impreso en la foto'
            else:
                v = VARS[k % 4]
                k += 1
                col = ink(n)
                land = P[n]['w'] > P[n]['h'] * 1.2
                ov = logo(v, col, '4.2cqw' if land else '6cqw', 'ov', ov=True)
                lab = f'Logo: {VS[v]} · {"negro" if col == "#111" else "blanco"}'
            tiles += (f'<figure class="ft"><a class="fr" href="{P[n]["full"]}" target="_blank" rel="noopener" style="aspect-ratio:{ar(n)}">'
                      f'{img(n)}{ov}</a><figcaption><b>{num}</b><span><strong>{E(t)}.</strong> {E(c)}</span><em>{lab}</em></figcaption></figure>')
        note = f'<p class="miss">Todavía en camino: {", ".join(miss)}.</p>' if miss else ''
        body += (f'<section class="sec" id="{gid}"><div class="sh"><span class="no">{len(have):02d}</span><h2>{E(title)}</h2>'
                 f'<p>{E(sub)}</p></div>{note}<div class="cols">{tiles}</div></section>')
    vids = [s for s in sorted(V) if s.startswith('cielo-') or s.startswith('reel-')]
    if vids:
        vs = ''.join(f'<figure><video autoplay muted loop playsinline{" controls" if s.startswith("reel-") else ""} preload="metadata" poster="{V[s]["poster"]}" '
                     f'width="{V[s]["w"]}" height="{V[s]["h"]}"><source src="{V[s]["src"]}" type="video/mp4"></video>'
                     f'<figcaption>{E(s)}</figcaption></figure>' for s in vids)
        chips += f'<a class="pill" href="#mov">En movimiento · {len(vids)}</a>'
        body += (f'<section class="sec" id="mov"><div class="sh"><span class="no">{len(vids):02d}</span><h2>En movimiento</h2>'
                 f'<p>Las fotos de cielo, animadas, y el reel «Mirá para arriba» (con música: activá el sonido en el reproductor).</p></div><div class="vids">{vs}</div></section>')
    intro = (f'<header class="intro"><h1>fotos v3: cielo, talleres y la soga a color</h1>'
             f'<p>{total} fotos nuevas con look de película, agrupadas por idea. El logo va centrado y chiquito, '
             f'rotando entre las cuatro versiones más elegidas (Soga, Soga lisa, El collar y Futura), en blanco o negro '
             f'según la luz de cada foto. Con el botón «Logo» de abajo lo sacás para ver la foto limpia. Tocá una foto para verla grande.</p>'
             f'<div class="chips">{chips}</div></header>')
    page('fotos-v3.html', 'Fotos v3', css,
         intro + body + '<footer>Se suma a las fotos anteriores, no reemplaza nada. Fotos en fotos-v3/, miniaturas en fotos-v3/_thumbs/.</footer>',
         f'Fotos v3 · {total} fotos')


# ═════════════════════════════ phone / story parts ═════════════════════════════
ICON = {
 'heart': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M12 20s-7-4.4-7-10a4 4 0 0 1 7-2.6A4 4 0 0 1 19 10c0 5.6-7 10-7 10z"/></svg>',
 'send': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round"><path d="M21 3 3 10l7 3 3 7 8-17zM10 13l11-10"/></svg>',
 'com': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><path d="M20 12a8 8 0 1 1-3.2-6.4A8 8 0 0 1 20 12zM20 12l1 7-5-2"/></svg>',
 'link': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1M14 10a4 4 0 0 0-5.7 0l-3 3a4 4 0 0 0 5.7 5.7l1-1"/></svg>',
 'pin': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M12 2a7 7 0 0 0-7 7c0 5 7 13 7 13s7-8 7-13a7 7 0 0 0-7-7zm0 9.5A2.5 2.5 0 1 1 12 6.5a2.5 2.5 0 0 1 0 5z"/></svg>',
 'cam': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2"><rect x="3" y="7" width="18" height="13" rx="3"/><circle cx="12" cy="13.5" r="3.5"/><path d="M8 7l1.5-3h5L16 7"/></svg>',
 'paw': '<svg viewBox="0 0 24 24" fill="currentColor"><ellipse cx="6" cy="10" rx="2.2" ry="2.8"/><ellipse cx="10" cy="6" rx="2.2" ry="2.8"/><ellipse cx="14.5" cy="6" rx="2.2" ry="2.8"/><ellipse cx="18.5" cy="10" rx="2.2" ry="2.8"/><path d="M12.2 11c-3.6 0-6.4 4.6-5.2 7 .9 1.8 3 1 5.2 1s4.3.8 5.2-1c1.2-2.4-1.6-7-5.2-7z"/></svg>',
 'more': '<svg viewBox="0 0 24 24" fill="currentColor"><circle cx="5" cy="12" r="1.8"/><circle cx="12" cy="12" r="1.8"/><circle cx="19" cy="12" r="1.8"/></svg>',
 'x': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"><path d="M6 6l12 12M18 6 6 18"/></svg>',
 'music': '<svg viewBox="0 0 24 24" fill="currentColor"><path d="M9 17.5A2.5 2.5 0 1 1 7 15V5l11-2v11.5A2.5 2.5 0 1 1 16 12V7l-7 1.3z"/></svg>',
}
STATUS = ('<div class="sb"><b>9:41</b><i class="isl"></i><span><svg viewBox="0 0 18 12" fill="currentColor"><rect x="0" y="8" width="3" height="4" rx="1"/>'
          '<rect x="5" y="5.5" width="3" height="6.5" rx="1"/><rect x="10" y="3" width="3" height="9" rx="1"/><rect x="15" y="0" width="3" height="12" rx="1"/></svg>'
          '<svg viewBox="0 0 26 12"><rect x=".5" y=".5" width="22" height="11" rx="3" fill="none" stroke="currentColor" opacity=".5"/>'
          '<rect x="2.5" y="2.5" width="16" height="7" rx="1.5" fill="currentColor"/><rect x="24" y="4" width="1.6" height="4" rx=".8" fill="currentColor" opacity=".5"/></svg></span></div>')

PHONE_CSS = """
.phn{background:#121212;border-radius:2.6rem;padding:.45rem;width:100%;max-width:21rem;margin:0 auto;box-shadow:0 1.2rem 2.4rem -1.4rem rgba(0,0,0,.45)}
.scr{position:relative;aspect-ratio:9/16;border-radius:2.18rem;overflow:hidden;container-type:inline-size;background:#2a2a2e;color:#fff;
 font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;isolation:isolate}
.scr .bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.scr .bgblur{position:absolute;inset:-10%;width:120%;height:120%;object-fit:cover;filter:blur(22px) brightness(.8);z-index:-3}
.scr video.mid{position:absolute;left:0;right:0;top:50%;transform:translateY(-50%);width:100%;height:auto;z-index:-2}
.scr .scrim{position:absolute;inset:0;z-index:-1;background:linear-gradient(rgba(0,0,0,.42),rgba(0,0,0,0) 34%,rgba(0,0,0,0) 66%,rgba(0,0,0,.42))}
.scr .scrim.hard{background:linear-gradient(rgba(0,0,0,.55),rgba(0,0,0,.08) 46%,rgba(0,0,0,0) 62%,rgba(0,0,0,.5))}
.sb{position:absolute;top:0;left:0;right:0;height:11.6cqw;display:flex;align-items:center;justify-content:space-between;padding:1.4cqw 7.5cqw 0 9cqw;font-size:3.8cqw;z-index:3}
.sb b{font-weight:600}.sb span{display:flex;gap:1.4cqw;align-items:center}.sb svg{height:3cqw;width:auto}
.isl{position:absolute;left:50%;top:2.6cqw;transform:translateX(-50%);width:27cqw;height:7.6cqw;background:#000;border-radius:99px}
.pg{position:absolute;top:13cqw;left:2.6cqw;right:2.6cqw;display:flex;gap:1cqw;z-index:3}
.pg i{flex:1;height:.55cqw;border-radius:9px;background:rgba(255,255,255,.4)}.pg i.on{background:#fff}
.uh{position:absolute;top:15.6cqw;left:3.4cqw;right:3.4cqw;display:flex;align-items:center;gap:2.2cqw;font-size:3.5cqw;z-index:3}
.uh .t{opacity:.75;margin-right:auto}.uh svg{width:5.6cqw;height:5.6cqw}
.av{display:grid;place-items:center;flex:none;width:8.6cqw;height:8.6cqw;border-radius:50%;background:#E6E6EA;color:#333;font:600 2.5cqw/1 Poppins,sans-serif;letter-spacing:.02em;box-shadow:0 0 0 .5cqw rgba(255,255,255,.9)}
.uh b{font-weight:600}
.rp{position:absolute;left:3.4cqw;right:3.4cqw;bottom:4.2cqw;display:flex;align-items:center;gap:3.4cqw;z-index:3}
.rp span{flex:1;border:.3cqw solid rgba(255,255,255,.75);border-radius:99px;padding:2.4cqw 4cqw;font-size:3.5cqw}
.rp svg{width:6.6cqw;height:6.6cqw}
.rl-top{position:absolute;top:13.2cqw;left:4.4cqw;right:4.4cqw;display:flex;justify-content:space-between;align-items:center;font-weight:700;font-size:5.4cqw;z-index:3}
.rl-top svg{width:6.6cqw;height:6.6cqw}
.rail{position:absolute;right:3cqw;bottom:20cqw;display:flex;flex-direction:column;gap:4.6cqw;align-items:center;font-size:3cqw;z-index:3}
.rail div{display:flex;flex-direction:column;align-items:center;gap:.8cqw}.rail svg{width:7cqw;height:7cqw}
.rl-b{position:absolute;left:4cqw;right:16cqw;bottom:5cqw;font-size:3.5cqw;line-height:1.3;z-index:3}
.rl-b .u{display:flex;align-items:center;gap:2.2cqw;margin-bottom:2cqw}.rl-b .u b{font-weight:600}
.rl-b .u em{font-style:normal;border:.3cqw solid #fff;border-radius:2cqw;padding:.6cqw 2.2cqw;font-size:3.2cqw;font-weight:600}
.rl-b .au{display:flex;align-items:center;gap:1.4cqw;margin-top:2cqw;font-size:3.2cqw}.rl-b .au svg{width:3.6cqw;height:3.6cqw}
/* content on the photo: white text, no boxes */
.tx{position:absolute;left:7cqw;right:7cqw;top:27cqw;z-index:2;text-shadow:0 .3cqw 2.4cqw rgba(0,0,0,.35)}
.tx.low{top:auto;bottom:24cqw}.tx.mid{top:44%}
.h{font-family:var(--fut);font-weight:700;font-size:11cqw;line-height:.95;text-transform:lowercase;letter-spacing:-.015em}
.h.xl{font-size:15cqw}.h.s{font-size:8.4cqw}
.h.cond{font-family:var(--cond);font-weight:800;text-transform:uppercase;font-size:19cqw;line-height:.86;letter-spacing:-.005em}
.h.bagel{font-family:var(--bagel);font-weight:400;text-transform:none;font-size:22cqw;letter-spacing:.01em;line-height:.9}
.h.serif{font-family:var(--serif);font-weight:400;font-style:italic;text-transform:none;font-size:10.5cqw;line-height:1.02;letter-spacing:0}
.sm{font-size:4.1cqw;line-height:1.3;margin-top:3cqw;font-weight:500}
.kick{font:600 3.1cqw/1 Poppins,sans-serif;letter-spacing:.16em;text-transform:uppercase;margin-bottom:3cqw}
.stars{color:var(--but);font-size:7cqw;letter-spacing:.06em;margin-bottom:2cqw}
.lgp{position:absolute;left:0;right:0;bottom:21cqw;display:flex;justify-content:center;z-index:2}
.lgp.up{bottom:auto;top:27cqw}
/* stickers */
.stk{position:absolute;left:12cqw;right:12cqw;z-index:4;color:#111;background:#fff;border-radius:4cqw;box-shadow:0 1cqw 4cqw rgba(0,0,0,.25);font-family:-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif;text-align:center}
.poll{padding:0;overflow:hidden}.poll b{display:block;background:linear-gradient(90deg,#FB2980,#FC6A21);color:#fff;font-size:4.2cqw;padding:3.6cqw 4cqw;font-weight:700}
.poll div{display:grid;grid-template-columns:1fr 1fr}.poll span{padding:3.6cqw 0;font-weight:700;font-size:4.4cqw;color:#07399C}.poll span+span{border-left:.3cqw solid #e6e6ea;color:#FC6A21}
.poll i{display:block;font-style:normal;font-size:3cqw;color:#888;font-weight:500;margin-top:.6cqw}
.sld{padding:4cqw 5cqw 5cqw}.sld b{display:block;font-size:4.2cqw;margin-bottom:3.6cqw;font-weight:700}
.sld div{position:relative;height:1.6cqw;border-radius:9px;background:#e6e6ea}.sld div i{position:absolute;left:0;top:0;bottom:0;width:var(--v,72%);border-radius:9px;background:linear-gradient(90deg,#FED869,#FC6A21,#FB2980)}
.sld div svg{position:absolute;left:var(--v,72%);top:50%;width:9cqw;height:9cqw;transform:translate(-50%,-50%);color:#FC6A21}
.lnk{left:auto;right:auto;display:inline-flex;align-items:center;gap:1.6cqw;padding:2.4cqw 4cqw;border-radius:2.4cqw;font-weight:700;font-size:3.6cqw;color:#07399C;letter-spacing:.02em;text-transform:uppercase}
.lnk svg{width:4.4cqw;height:4.4cqw}
.lnk.c{left:50%;transform:translateX(-50%) rotate(-2deg);white-space:nowrap}
.qst{padding:0;overflow:hidden}.qst b{display:block;font-size:4.2cqw;padding:4cqw 4cqw 3cqw;font-weight:700}.qst span{display:block;margin:0 4cqw 4cqw;border-radius:2cqw;background:#f0f0f2;color:#999;font-size:3.6cqw;padding:2.6cqw}
.qst.lav b{background:#C3A6E6}
.loc{left:auto;right:auto;display:inline-flex;align-items:center;gap:1cqw;padding:2cqw 3.4cqw;border-radius:2cqw;font-weight:800;font-size:3.6cqw;text-transform:uppercase;color:#B5179E}
.loc svg{width:4cqw;height:4cqw}
.cd{padding:4cqw 4cqw 4.4cqw;background:linear-gradient(135deg,#07399C,#3d5fd8);color:#fff}.cd b{display:block;font-size:4cqw;font-weight:700;text-transform:uppercase;letter-spacing:.06em}
.cd div{display:flex;justify-content:center;gap:2cqw;margin-top:2.6cqw}.cd span{background:rgba(255,255,255,.2);border-radius:1.6cqw;padding:1.6cqw 2.4cqw;font-size:6.4cqw;font-weight:700;font-variant-numeric:tabular-nums}
.cd span small{display:block;font-size:2.4cqw;font-weight:500;opacity:.8}
.quiz{padding:3.4cqw;text-align:left}.quiz b{display:block;text-align:center;font-size:4.2cqw;margin-bottom:2.6cqw}
.quiz span{display:flex;align-items:center;gap:2.4cqw;border-radius:99px;background:#f0f0f2;padding:2cqw 3cqw;margin-top:1.6cqw;font-size:3.8cqw;font-weight:600}
.quiz span i{width:4.6cqw;height:4.6cqw;border-radius:50%;flex:none}
.emo{left:auto;right:auto;padding:2cqw 4cqw;border-radius:99px;font-weight:800;font-size:4cqw;text-transform:uppercase;letter-spacing:.04em}
.tape{position:absolute;left:-20%;right:-20%;z-index:3;padding:2cqw 0;white-space:nowrap;overflow:hidden;font-family:var(--cond);font-weight:800;font-size:5.4cqw;letter-spacing:.04em;text-transform:uppercase;color:#111;box-shadow:0 .6cqw 2cqw rgba(0,0,0,.2)}
.scr .fill{position:absolute;inset:0;z-index:-2}
"""


def bars(n, on):
    return '<div class="pg">' + ''.join('<i class="on"></i>' if i <= on else '<i></i>' for i in range(n)) + '</div>'


def story(media, content='', n=3, on=0, t='2 h', hard=False, sponsored=False):
    uh = (f'<div class="uh"><span class="av">ikon</span><b>ikon</b><span class="t">{"Publicidad" if sponsored else t}</span>'
          f'{ICON["more"]}{ICON["x"]}</div>')
    rp = f'<div class="rp"><span>Enviar mensaje</span>{ICON["heart"]}{ICON["send"]}</div>'
    return (f'<div class="phn"><div class="scr">{media}<div class="scrim{" hard" if hard else ""}"></div>{STATUS}{bars(n, on)}{uh}'
            f'{content}{rp}</div></div>')


def reel(media, cap, likes='4.812', coms='212', content=''):
    return (f'<div class="phn"><div class="scr">{media}<div class="scrim"></div>{STATUS}'
            f'<div class="rl-top"><span>Reels</span>{ICON["cam"]}</div>{content}'
            f'<div class="rail"><div>{ICON["heart"]}{likes}</div><div>{ICON["com"]}{coms}</div><div>{ICON["send"]}</div><div>{ICON["more"]}</div></div>'
            f'<div class="rl-b"><div class="u"><span class="av">ikon</span><b>ikon</b><em>Seguir</em></div>{cap}'
            f'<div class="au">{ICON["music"]}ikon · Audio original</div></div></div></div>')


def m_img(n, fill='#07399C'):
    if n:
        return img(n, 'bg')
    return f'<div class="fill" style="background:{fill}"></div>'


def m_vid(stem, fallback_img=None):
    if stem and stem in V:
        v = V[stem]
        wide = v['w'] > v['h'] * 1.2
        tag = (f'<video class="{"mid" if wide else "bg"}" autoplay muted loop playsinline preload="metadata" poster="{v["poster"]}" '
               f'aria-label="{E(stem)}"><source src="{v["src"]}" type="video/mp4"></video>')
        if wide:
            return f'<img class="bgblur" src="{v["poster"]}" alt="">' + tag
        return tag
    return m_img(fallback_img)


def lgp(v, col='#fff', up=False, fs='5cqw'):
    return f'<div class="lgp{" up" if up else ""}">{logo(v, col, fs)}</div>'


def tape(text, bg='#FED869', top='60%', rot=-8, col='#111'):
    t = (' · '.join([text] * 6))
    return f'<div class="tape" style="top:{top};background:{bg};color:{col};transform:rotate({rot}deg)">{E(t)}</div>'


def tx(h, sm='', cls='', pos='', kick='', extra=''):
    k = f'<p class="kick">{kick}</p>' if kick else ''
    s = f'<p class="sm">{sm}</p>' if sm else ''
    return f'<div class="tx {pos}">{k}<p class="h {cls}">{h}</p>{s}{extra}</div>'


def poll(q, a, b, pa=62, top='60%'):
    return f'<div class="stk poll" style="top:{top}"><b>{q}</b><div><span>{a}<i>{pa}%</i></span><span>{b}<i>{100 - pa}%</i></span></div></div>'


def slider(q, v=78, top='62%'):
    return f'<div class="stk sld" style="top:{top}"><b>{q}</b><div style="--v:{v}%"><i></i>{ICON["paw"]}</div></div>'


def link(t, top='72%'):
    return f'<div class="stk lnk c" style="top:{top}">{ICON["link"]}{E(t)}</div>'


def ask(q, top='60%', cls=''):
    return f'<div class="stk qst {cls}" style="top:{top}"><b>{q}</b><span>Escribí algo…</span></div>'


def loc(t, top='64%', left='7cqw'):
    return f'<div class="stk loc" style="top:{top};left:{left}">{ICON["pin"]}{E(t)}</div>'


def countdown(t, top='62%'):
    return (f'<div class="stk cd" style="top:{top}"><b>{t}</b><div><span>04<small>días</small></span><span>11<small>horas</small></span>'
            f'<span>27<small>min</small></span></div></div>')


def quiz(q, opts, top='54%'):
    s = ''.join(f'<span><i style="background:{c}"></i>{E(o)}</span>' for o, c in opts)
    return f'<div class="stk quiz" style="top:{top}"><b>{q}</b>{s}</div>'


# ═════════════════════════════ 2 · stories-v001.html ═════════════════════════════
def build_stories():
    TRIOS = []

    def add(tid, title, idea, screens, v, tags):
        TRIOS.append((tid, title, idea, screens, v, tags))

    # each builder picks photos with fallbacks so the trio always renders
    def trio_cielo(v):
        u = []
        a = first('47', '14', '09', '01'); u.append(a)
        b = first('48', '15', '10', avoid=u); u.append(b)
        return [
            story(m_img(a), tx('mirá para arriba.', 'hoy el plan es el cielo.') + lgp(v), on=0),
            reel(m_vid(vid('cielo-02-salchicha', 'anim-21-cielo-nudo'), first('02', '11')),
                 '<p>el salchicha más alto de Palermo. soga mandarina, cero vértigo.</p>',
                 content=tx('a 40 cm del piso,<br>pero hoy no.', cls='s')),
            story(m_img(b), tx('¿cuánto cielo le debés?', cls='s') + slider('¿cuánto le debés a tu perro?', 88, '50%')
                  + link('Ver correas de soga', '70%') + lgp(v, up=False), n=3, on=2),
        ]

    def trio_correa(v):
        u = []
        a = first('63', '39', '35'); u.append(a)
        b = first('64', '39', '35', avoid=u); u.append(b)
        c = first('65', '35', '39', avoid=u)
        return [
            story(m_img(a), tx('esto ves todos los días.', 'y nunca te cansás.', kick='desde la correa') + lgp(v), on=0, hard=True),
            (reel(m_vid('cielo-06-pov-loma'), '<p>loma arriba, soga en mano. la mejor vista del domingo.</p>', '8.230', '264',
                  content=tx('del otro lado de la soga, siempre él.', cls='s'))
             if 'cielo-06-pov-loma' in V else
             story(m_img(b), tx('del otro lado de la soga, siempre él.', cls='s') + lgp(v), on=1, hard=True)),
            story(m_img(c), tx('mandanos tu vista.', cls='s') + ask('¿cómo se ve tu perro desde tu mano?', '46%', 'lav')
                  + link('Correas de soga', '72%'), on=2),
        ]

    def trio_hacen(v):
        a, b, c = first('17'), first('18', '24'), first('21', '19')
        return [
            story(m_img(a), tx('la ceramista y su whippet.', 'ella amasa. él supervisa.', kick='gente que hace', cls='s') + loc('Villa Crespo', '58%') + lgp(v), on=0, hard=True),
            story(m_img(b), tx('la ilustradora y su corgi.', 'modelo, crítico y almohadón.', cls='s') + loc('Almagro', '58%') + lgp(v), on=1, hard=True),
            story(m_img(c), tx('la DJ y su galgo.', 'el disco lo elige ella. el sillón, él.', cls='s') + loc('Colegiales', '58%') + link('Conocé a los talleres', '72%'), on=2, hard=True),
        ]

    def trio_byn(v):
        a, b = first('59'), first('60')
        c = first('62', '61')
        cols = {'59': '#E41614', '60': '#3F6BFF', '61': '#FB2980', '62': '#FC6A21'}
        def ttl(n, t):
            fs = '16cqw' if 'compañía' in t else '19cqw'
            return f'<div class="tx" style="top:25cqw"><p class="h cond" style="color:{cols.get((n or "59")[:2], "#E41614")};text-shadow:none;font-size:{fs}">{t}</p></div>'
        return [
            story(m_img(a, '#333'), ttl(a, 'buena<br>compañía') + lgp(v), on=0),
            story(m_img(b, '#444'), ttl(b, 'un solo<br>color') + lgp(v), on=1),
            story(m_img(c, '#555'), ttl(c, 'el que<br>importa') + poll('¿Qué color le va al tuyo?', 'Rojo', 'Mandarina', 54, '62%'), on=2),
        ]

    def trio_boop(v):
        a = first('42', '09', '14')
        c = first('14', '09', '83', avoid=[a])
        return [
            story(m_img(a), f'<div class="tx mid" style="top:36%"><p class="h bagel" style="color:#FED869">boop.</p></div>' + lgp(v), on=0),
            reel(m_vid(vid('anim-07-pug-tilt', 'anim-14-boxer-sniff'), first('37')), '<p>boop de domingo. no se puede no tocar esa nariz.</p>',
                 content=f'<div class="tx" style="top:24cqw"><p class="h bagel" style="font-size:16cqw;color:#FB2980">boop?</p></div>'),
            story(m_img(c), f'<div class="tx" style="top:24cqw"><p class="h bagel" style="font-size:16cqw">boop<br>boop.</p></div>'
                  + slider('nivel de boop permitido', 96, '62%'), on=2),
        ]

    def trio_resenas(v):
        a, b, c = first('10', '29'), first('20', '30'), first('33', '36')
        def q(t, who):
            return (f'<div class="tx" style="top:26cqw"><p class="stars">★★★★★</p><p class="h serif">«{t}»</p>'
                    f'<p class="sm">{who}</p></div>')
        return [
            story(m_img(a), q('No se la presto a nadie.', 'Toto, bull terrier, Boedo') + lgp(v), on=0, hard=True),
            story(m_img(b), q('Combina con todo lo que muerdo.', 'Pimienta, jack russell, Palermo') + lgp(v), on=1, hard=True),
            story(m_img(c), q('Cinco estrellas, cuatro patas.', 'Lola y Rulo, Parque Centenario') + link('Dejá tu reseña', '74%'), on=2, hard=True),
        ]

    def trio_chapita(v):
        a, b, c = first('57', '56'), first('56', '58', avoid=['57']), first('58', '56')
        return [
            story(m_img(a), tape('chapita nueva', '#FED869', '18%', -7) + tx('tiene nombre.<br>ahora, chapita.', pos='low', cls='s'), on=0),
            story(m_img(b), tx('de metal,', 'grabada en Buenos Aires con su nombre atrás.', cls='s'), on=1),
            story(m_img(c), tx('brilla al sol.', cls='s') + link('Grabá la suya', '79%'), on=2),
        ]

    def trio_talleres(v):
        a, b, c = first('22'), first('25', '28'), first('28', '24')
        return [
            story(m_img(a), tx('talleres abiertos.', 'un sábado por mes abrimos un taller. vení con tu perro.', kick='sábado 12/12') + lgp(v), on=0, hard=True),
            story(m_img(b), tape('vení con tu perro', '#07399C', '22%', 6, '#fff') + tx('carpintería, cerámica, serigrafía.', pos='low', cls='s'), on=1),
            story(m_img(c), tx('anotate.', cls='s') + countdown('Taller abierto · serigrafía', '42%') + link('Reservá tu lugar', '72%'), on=2, hard=True),
        ]

    def trio_presento(v):
        a, b, c = first('23'), first('26'), first('27', '19')
        return [
            story(m_img(a), tx('te presento a Chimichurri.', 'ayudante de cocina. catador oficial.', kick='te presento a…', cls='s') + lgp(v), on=0, hard=True),
            story(m_img(b), tx('te presento a Tango.', 'escucha bandoneón desde cachorro.', cls='s') + lgp(v), on=1, hard=True),
            story(m_img(c), tx('te presento a Zarina.', 'duerme sobre telas carísimas.', cls='s') + ask('¿cómo se llama el tuyo?', '58%'), on=2, hard=True),
        ]

    def trio_dia(v):
        a, b, c = first('40', '37'), first('39', '38'), first('41', '37')
        return [
            story(m_img(a), tx('8:12', 'un día con Lola. arrancamos tarde.', cls='xl', kick='un día con…') + lgp(v), n=4, on=0, t='8 h'),
            story(m_img(b), tx('9:30', 'vuelta a la manzana, hojas incluidas.', cls='xl'), n=4, on=1, t='6 h'),
            story(m_img(c), tx('21:40', 'asado. tres perros, tres colores.', cls='xl') + lgp(v), n=4, on=3, t='1 h'),
        ]

    def trio_encuesta(v):
        a, b, c = first('44', '46'), first('46', '44', avoid=['44']), first('84', '45')
        return [
            story(m_img(a), tx('¿qué color?', cls='', kick='encuesta') + poll('¿Cuál te llevás?', 'Cobalto', 'Mandarina', 58, '58%'), on=0, hard=True),
            story(m_img(b), quiz('¿Qué color es tu perro?', [('Rosa: cariñoso', '#FB2980'), ('Manteca: dormilón', '#FED869'),
                                                                ('Lila: dramático', '#C3A6E6'), ('Esmeralda: explorador', '#015F3D')], '34%'), on=1),
            story(m_img(c), tx('ganó cobalto.', 'por poquito. mandarina pide revancha.', cls='s') + link('Ver los seis colores', '72%') + lgp(v), on=2, hard=True),
        ]

    def trio_caja(v):
        a, b, c = first('53', '55'), first('76', '78', '54'), first('54', '74')
        return [
            story(m_img(a), tape('llegó · llegó · llegó', '#FB2980', '20%', -6, '#fff') + tx('llegó.', pos='low', cls='xl'), on=0),
            story(m_img(b), tx('papel de seda, soga y chapita.', cls='s'), on=1, hard=True),
            story(m_img(c), tx('el perro, obvio, se quedó con la caja.', cls='s') + link('Pedí la tuya', '70%'), on=2, hard=True),
        ]

    def trio_aire(v):
        return [
            reel(m_vid(vid('cielo-01-borzoi', 'anim-21-cielo-nudo'), first('01')), '<p>viento sur y soga cobalto.</p>', '6.104', '188',
                 content=tx('mirá para arriba.', cls='s')),
            reel(m_vid(vid('cielo-04-shiba-avion', 'anim-08-dalmatian-jump'), first('08')), '<p>despega uno, despega el otro.</p>', '9.377', '402'),
            reel(m_vid(vid('cielo-05-samoyedo', 'cielo-03-tres-asoman', 'anim-09-shiba-wave'), first('14')),
                 '<p>¿dónde termina el perro y empieza la nube?</p>', '12.9 mil', '655'),
        ]

    def trio_anim(v):
        return [
            reel(m_vid(vid('anim-13-puppy-rope-nest', 'anim-03-samoyed-tangled'), first('40')), '<p>nido de soga. no lo despierten.</p>', '3.221', '97'),
            reel(m_vid(vid('anim-02-tug-of-war', 'anim-20-salchicha-corre'), first('71')), '<p>tironeo oficial. gana el que suelta último.</p>', '7.540', '310',
                 content=tx('¿quién gana?', cls='s')),
            reel(m_vid(vid('cielo-03-tres-asoman', 'anim-10-corgi-wiggle'), first('07')), '<p>tres que asoman. vos mirá para arriba.</p>', '5.008', '141'),
        ]

    plan = [
        ('cielo', 'Mirá para arriba', 'Perros contra el cielo, texto blanco encima, mucho aire. Una story, un reel, un slider.', trio_cielo, ['story', 'reel', 'slider', 'link']),
        ('correa', 'Desde la correa', 'La vista del dueño: el perro desde arriba, con la soga en la mano. En el medio, el reel subiendo la loma. Cierra pidiendo la vista de cada uno.', trio_correa, ['story', 'reel', 'pregunta', 'link']),
        ('hacen', 'Gente que hace', 'Una persona, su oficio, su perro. Ubicación del taller en cada pantalla.', trio_hacen, ['story', 'ubicación', 'link']),
        ('byn', 'Blanco y negro, collar a color', 'Todo gris menos el collar. La tipografía grande y apretada toma el color de la soga.', trio_byn, ['story', 'encuesta']),
        ('boop', 'Boop', 'Narices de cerca y la palabra gorda. Un reel en el medio.', trio_boop, ['story', 'reel', 'slider']),
        ('resenas', 'Reseñas con estrellas', 'Reseñas firmadas por los perros. Serif itálica y cinco estrellas manteca.', trio_resenas, ['story', 'link']),
        ('chapita', 'Chapita', 'El colgante de metal con el logo: de cerca, en el cuello y contra el cielo.', trio_chapita, ['story', 'cinta', 'link']),
        ('talleres', 'Talleres abiertos', 'Invitación a un taller abierto por mes, con cuenta regresiva.', trio_talleres, ['story', 'cinta', 'cuenta regresiva', 'link']),
        ('presento', 'Te presento a…', 'Cada perro con nombre y oficio. Cierra preguntando el nombre del tuyo.', trio_presento, ['story', 'pregunta']),
        ('dia', 'Un día con…', 'Un día contado en horas, con fotos de celu y flash.', trio_dia, ['story']),
        ('encuesta', 'Encuesta: ¿qué color?', 'La comunidad elige el color. Encuesta, quiz y resultado.', trio_encuesta, ['encuesta', 'quiz', 'link']),
        ('caja', 'Llegó la caja', 'Unboxing en tres pasos: caja, papel de seda, perro dentro de la caja.', trio_caja, ['story', 'cinta', 'link']),
        ('aire', 'En el aire (reels)', 'Las fotos de cielo, animadas. Reels de 6 segundos en loop.', trio_aire, ['reel', 'video']),
        ('animados', 'Animados (reels)', 'Reels animados para los días sin sesión de fotos.', trio_anim, ['reel', 'video']),
    ]
    for i, (tid, title, idea, fn, tags) in enumerate(plan):
        v = VARS[i % 4]
        add(tid, title, idea, fn(v), v, tags)

    css = PHONE_CSS + """
.trio{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(.8rem,2vw,2.2rem);max-width:70rem}
@media(max-width:760px){.trio{grid-template-columns:none;grid-auto-flow:column;grid-auto-columns:minmax(15rem,78%);overflow-x:auto;scroll-snap-type:x mandatory;padding:0 0 1rem;margin:0 calc(var(--g)*-1);padding-left:var(--g);padding-right:var(--g);scroll-padding:0 var(--g)}
 .trio>*{scroll-snap-align:start}}
.tags{display:flex;flex-wrap:wrap;gap:.4rem;margin-top:.8rem;grid-column:2}
@media(max-width:700px){.tags{grid-column:1}}
.chips{display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.4rem}.chips a{text-decoration:none}
"""
    chips = ''.join(f'<a class="pill" href="#t-{t[0]}">{E(t[1])}</a>' for t in TRIOS)
    nv = sum(1 for t in TRIOS for s in t[3] if '<video' in s)
    body = (f'<header class="intro"><h1>stories en tríos</h1><p>{len(TRIOS)} mini campañas para las stories y los reels de ikon, '
            f'cada una en tres pantallas como se ven seguidas. Texto blanco directo sobre la foto, stickers de Instagram '
            f'(encuesta, slider, link, pregunta, ubicación, cuenta regresiva), algunas cintas en diagonal y {nv} reels que se mueven solos. '
            f'El avatar de ikon es provisorio. El logo rota entre las cuatro versiones y siempre queda lejos del borde de arriba.</p>'
            f'<div class="chips">{chips}</div></header>')
    for i, (tid, title, idea, screens, v, tags) in enumerate(TRIOS, 1):
        tg = ''.join(f'<span class="pill">{E(x)}</span>' for x in tags) + f'<span class="pill">Logo: {VS[v]}</span>'
        body += (f'<section class="sec" id="t-{tid}"><div class="sh"><span class="no">{i:02d}</span><h2>{E(title)}</h2><p>{E(idea)}</p>'
                 f'<div class="tags">{tg}</div></div><div class="trio">{"".join(screens)}</div></section>')
    body += '<footer>Mockups para presentar: la interfaz de Instagram está dibujada en HTML. Videos sin sonido, en loop.</footer>'
    page('stories-v001.html', 'Stories v001', css, body, f'Stories · {len(TRIOS)} tríos')
    return [t[0] for t in TRIOS]


# ═════════════════════════════ 3 · campanas-v003.html ═════════════════════════════
POSTER_CSS = """
.pst{position:relative;aspect-ratio:4/5;overflow:hidden;container-type:inline-size;background:#222;color:#fff;isolation:isolate}
.pst.tall{aspect-ratio:2/3}
.pst>img.bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:-2}
.pst .sc{position:absolute;inset:0;z-index:-1;background:linear-gradient(rgba(0,0,0,.34),rgba(0,0,0,0) 40%,rgba(0,0,0,0) 70%,rgba(0,0,0,.3))}
.pst .cn{position:absolute;font:600 2.3cqw/1.25 Poppins,sans-serif;letter-spacing:.12em;text-transform:uppercase}
.pst .cn.tl{top:5cqw;left:5cqw}.pst .cn.tr{top:5cqw;right:5cqw;text-align:right}.pst .cn.bl{bottom:5cqw;left:5cqw}.pst .cn.br{bottom:5cqw;right:5cqw;text-align:right}
.pst .big{position:absolute;left:4cqw;right:4cqw;font-family:var(--cond);font-weight:800;text-transform:uppercase;line-height:.84;font-size:24cqw;letter-spacing:-.005em}
.pst .fut{position:absolute;left:7cqw;right:7cqw;font-family:var(--fut);font-weight:700;text-transform:lowercase;line-height:.95;font-size:11cqw;letter-spacing:-.015em;text-shadow:0 .3cqw 2cqw rgba(0,0,0,.3)}
.pst .ser{position:absolute;left:7cqw;right:7cqw;font-family:var(--serif);font-style:italic;line-height:1;font-size:12cqw;text-shadow:0 .3cqw 2cqw rgba(0,0,0,.3)}
.pst .bag{position:absolute;left:0;right:0;text-align:center;font-family:var(--bagel);line-height:.9;font-size:21cqw}
.pst .side{position:absolute;right:5cqw;font:700 3cqw/1.05 var(--fut);text-transform:uppercase;text-align:right}
.pst .lgx{position:absolute;left:0;right:0;bottom:6cqw;display:flex;justify-content:center}
.pst .stars{position:absolute;left:7cqw;font-size:6cqw;color:var(--but);letter-spacing:.06em}
.pst .sm{position:absolute;left:7cqw;right:7cqw;font:500 3.2cqw/1.35 Poppins,sans-serif}
.pst.split{display:grid;grid-template-rows:42% 58%;background:var(--blk)}
.pst.split .blk{padding:6cqw;display:flex;flex-direction:column;justify-content:space-between;color:var(--ink2)}
.pst.split .blk p{font-family:var(--fut);font-weight:700;text-transform:lowercase;font-size:10cqw;line-height:.95;letter-spacing:-.015em}
.pst.split .ph2{position:relative;overflow:hidden}.pst.split .ph2 img{width:100%;height:100%;object-fit:cover}
.pst.frame{background:var(--blk);padding:7% 7% 20%;color:var(--ink2)}
.pst.frame .in{position:relative;width:100%;height:100%;overflow:hidden}.pst.frame .in img{width:100%;height:100%;object-fit:cover}
.pst.frame .fcap{position:absolute;left:7cqw;right:7cqw;bottom:5cqw;display:flex;justify-content:space-between;align-items:flex-end;gap:4cqw}
.pst.frame .fcap p{font-family:var(--serif);font-style:italic;font-size:8cqw;line-height:1}
"""


def poster(kind, n, d, v, tall=False):
    """kind: cond | fut | ser | stars | split | frame | bag ; d = dict of texts/colours"""
    t = ' tall' if tall else ''
    if not n:
        n = None
    bgi = img(n, 'bg') if n else ''
    lc = d.get('lc') or (ink(n, (.3, .86, .7, .96)) if n else '#fff')
    lg_ = f'<div class="lgx">{logo(v, lc, "4.4cqw")}</div>'
    if kind == 'cond':
        col = d.get('col', '#E41614')
        return (f'<div class="pst{t}">{bgi}<span class="cn tl" style="color:{col}">INU by ikon<br>correas de soga</span>'
                f'<span class="cn tr" style="color:{col}">Buenos Aires<br>2026</span>'
                f'<p class="big" style="top:11cqw;color:{col};font-size:{d.get("fs", "24cqw")}">{d["h"]}</p>'
                f'<p class="side" style="top:{d.get("st", "62cqw")};color:{col}">{d.get("side", "")}</p>{lg_}</div>')
    if kind == 'fut':
        pos = d.get('pos', 'top:9cqw')
        sm = f'<p class="sm" style="{d.get("smpos", "top:44cqw")}">{d["sm"]}</p>' if d.get('sm') else ''
        return f'<div class="pst{t}">{bgi}<div class="sc"></div><p class="fut" style="{pos}">{d["h"]}</p>{sm}{lg_}</div>'
    if kind == 'ser':
        return (f'<div class="pst{t}">{bgi}<div class="sc"></div><p class="ser" style="{d.get("pos", "bottom:18cqw")}">{d["h"]}</p>{lg_}</div>')
    if kind == 'stars':
        return (f'<div class="pst{t}">{bgi}<div class="sc"></div><p class="stars" style="top:9cqw">★★★★★</p>'
                f'<p class="ser" style="top:18cqw">«{d["h"]}»</p><p class="sm" style="top:{d.get("wt", "58cqw")}">{d["who"]}</p>{lg_}</div>')
    if kind == 'bag':
        return (f'<div class="pst{t}">{bgi}<p class="bag" style="top:{d.get("top", "8cqw")};color:{d.get("col", "#FED869")}">{d["h"]}</p>{lg_}</div>')
    if kind == 'split':
        ph = img(n) if n else ''
        return (f'<div class="pst split{t}" style="--blk:{d["blk"]};--ink2:{d["ink"]}"><div class="blk"><p>{d["h"]}</p>'
                f'{logo(v, d["ink"], "4.4cqw", style="align-self:flex-start")}</div><div class="ph2">{ph}</div></div>')
    if kind == 'frame':
        ph = img(n) if n else ''
        return (f'<div class="pst frame{t}" style="--blk:{d["blk"]};--ink2:{d["ink"]}"><div class="in">{ph}</div>'
                f'<div class="fcap"><p>{d["h"]}</p>{logo(v, d["ink"], "4.4cqw")}</div></div>')
    return ''


CAMP_CSS = PHONE_CSS + POSTER_CSS + """
.camp{border-top:1px solid #DCDCE2;margin-top:clamp(3rem,6vw,6rem)}
.camp:first-of-type{border-top:0}
.idea{display:grid;grid-template-columns:minmax(0,1.2fr) minmax(0,1fr);gap:clamp(1.4rem,4vw,5rem);align-items:start}
.idea p.big2{font-size:clamp(1.05rem,1.6vw,1.45rem);line-height:1.45;max-width:40ch}
.hl{counter-reset:h}.hl li{counter-increment:h;font-family:var(--fut);font-size:clamp(1.05rem,1.5vw,1.4rem);line-height:1.2;padding:.55rem 0;border-bottom:1px solid #DCDCE2;display:grid;grid-template-columns:2rem 1fr}
.hl li::before{content:counter(h,decimal-leading-zero);color:#9A9AA2;font-size:.8rem;padding-top:.25rem}
@media(max-width:820px){.idea{grid-template-columns:minmax(0,1fr)}}
.lab{font:600 .66rem/1 Poppins,sans-serif;letter-spacing:.14em;text-transform:uppercase;color:#77777F;margin:clamp(2.4rem,4vw,4rem) 0 1rem;display:flex;gap:1rem;justify-content:space-between;flex-wrap:wrap}
.posters{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,15rem),1fr));gap:clamp(.8rem,1.4vw,1.4rem)}
.posters figcaption{font-size:.72rem;color:#55555C;margin-top:.45rem}
/* out of home */
.ooh{display:grid;grid-template-columns:minmax(0,1.5fr) minmax(0,1fr);gap:clamp(.8rem,1.4vw,1.4rem)}
@media(max-width:820px){.ooh{grid-template-columns:minmax(0,1fr)}}
.street{position:relative;aspect-ratio:16/10;overflow:hidden;container-type:inline-size;background:linear-gradient(180deg,#a9c6dd 0%,#d5e3ec 50%,#c9c3b6 50.2%,#bdb6a8 62%,#7d7b78 62.2%,#6c6a67 100%)}
.street .bld{position:absolute;bottom:50%;height:30%;background:#d8cbb8}
.street .bld::after{content:"";position:absolute;inset:10% 8%;background:repeating-linear-gradient(90deg,transparent 0 9%,rgba(60,60,70,.35) 9% 15%),repeating-linear-gradient(0deg,transparent 0 30%,#d8cbb8 30% 44%)}
.street .tree{position:absolute;bottom:38%;width:16cqw;height:30cqw;border-radius:50% 50% 45% 45%;background:radial-gradient(circle at 40% 35%,#6f8f52,#3f5a2e)}
.street .tree::after{content:"";position:absolute;left:46%;top:88%;width:1.6cqw;height:12cqw;background:#5a4636}
.shel{position:absolute;left:26cqw;bottom:11cqw;width:46cqw;height:52cqw}
.shel .roof{position:absolute;left:-3cqw;right:-3cqw;top:0;height:3cqw;background:#2c2f33;border-radius:.6cqw}
.shel .post{position:absolute;top:2cqw;bottom:0;width:1.2cqw;background:#3a3d42}
.shel .glass{position:absolute;top:5cqw;bottom:4cqw;left:2cqw;width:16cqw;background:linear-gradient(120deg,rgba(255,255,255,.35),rgba(200,220,235,.15) 40%,rgba(255,255,255,.3));border:.4cqw solid #3a3d42}
.shel .box{position:absolute;top:5cqw;bottom:4cqw;right:2cqw;width:24cqw;background:#2c2f33;padding:1cqw;box-shadow:0 0 3cqw rgba(255,250,220,.35)}
.shel .box .pst{height:100%;aspect-ratio:auto;width:100%}
.shel .bench{position:absolute;left:3cqw;width:14cqw;bottom:8cqw;height:1.4cqw;background:#55585e}
.shel .curb{position:absolute;left:-12cqw;right:-12cqw;bottom:-2cqw;height:2cqw;background:#9a958b}
.wall{position:relative;overflow:hidden;background:#8b8079 repeating-linear-gradient(0deg,rgba(0,0,0,.06) 0 2px,transparent 2px 22px);container-type:inline-size;padding:7% 6%;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:2%;align-content:center}
.wall .pst{aspect-ratio:2/3;box-shadow:0 1cqw 2cqw rgba(0,0,0,.25)}
.wall .pst:nth-child(2n){transform:rotate(.8deg)}.wall .pst:nth-child(3n){transform:rotate(-.6deg)}
.wall::after{content:"";position:absolute;inset:0;background:linear-gradient(100deg,rgba(255,255,255,.08),rgba(0,0,0,.12));pointer-events:none}
/* feed */
.feed{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:3px;max-width:44rem}
.feed>*{aspect-ratio:4/5;position:relative;overflow:hidden;container-type:inline-size}
.feed img{width:100%;height:100%;object-fit:cover}
.feed .ty{display:flex;flex-direction:column;justify-content:space-between;padding:9%}
.feed .ty p{font-family:var(--fut);font-weight:700;text-transform:lowercase;font-size:13cqw;line-height:.95;letter-spacing:-.015em}
.feed .tl{position:absolute;left:0;right:0;bottom:8cqw;display:flex;justify-content:center}
.feed .hx{position:absolute;top:9cqw;left:9cqw;right:9cqw;color:#fff;font-family:var(--fut);font-weight:700;font-size:11cqw;line-height:.95;text-transform:lowercase;text-shadow:0 .3cqw 2cqw rgba(0,0,0,.35)}
.row2{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:clamp(1.4rem,3vw,3rem);align-items:start}
@media(max-width:900px){.row2{grid-template-columns:minmax(0,1fr)}}
.stl{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:.6rem;text-decoration:none;background:#fff;border-radius:1rem;padding:1rem}
.stl .phn{max-width:none;border-radius:1.4rem;padding:.25rem}.stl .scr{border-radius:1.2rem}
.stl p{grid-column:1/-1;font-family:var(--fut);font-size:1.1rem}.stl p span{color:#77777F;font-size:.8rem;display:block;font-family:Poppins}
/* landing banner */
.ban{display:grid;grid-template-columns:minmax(0,1.25fr) minmax(0,1fr);min-height:clamp(18rem,34vw,30rem);overflow:hidden;border-radius:.6rem}
.ban .bp{position:relative;min-height:16rem}.ban .bp img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.ban .bt{padding:clamp(1.4rem,3.4vw,3.4rem);display:flex;flex-direction:column;justify-content:space-between;gap:1.6rem}
.ban .bt .k{font:600 .66rem/1 Poppins,sans-serif;letter-spacing:.14em;text-transform:uppercase}
.ban .bt h4{font-family:var(--fut);font-weight:700;text-transform:lowercase;font-size:clamp(2rem,4.6vw,4.4rem);line-height:.95;letter-spacing:-.015em}
.ban .bt p{max-width:34ch;font-size:.9rem}
.ban .btn{align-self:flex-start;border-radius:99px;padding:.85em 1.6em;font:600 .8rem/1 Poppins,sans-serif;text-decoration:none}
.ban .nav{display:flex;justify-content:space-between;align-items:center;gap:1rem}
.ban .nav span{font-size:.72rem;letter-spacing:.08em;text-transform:uppercase}
@media(max-width:760px){.ban{grid-template-columns:minmax(0,1fr)}}
"""


def build_campaigns(trio_ids):
    C = []
    # ── 1 · cielo
    c1 = dict(id='cielo', name='Mirá para arriba', v='soga', story='cielo', reel=('reel-05-mira-para-arriba', 'el reel de lanzamiento, 15 s con música.'),
              idea=('Los perros viven a 40 cm del piso y nosotros a 1,70. Por una vez damos vuelta la cámara: fotos desde abajo, '
                    'perros contra el cielo y la soga de color como la única línea que los ata a la tierra. Es la campaña de lanzamiento '
                    'en la cuenta de ikon: mucho aire, poco texto, el logo chiquito y siempre abajo, donde no tapa el cielo.'),
              heads=['Mirá para arriba.', 'Hoy el plan es el cielo.', 'Con los pies en la tierra y la soga en la mano.',
                     'Más alto que nunca, igual de atado.', 'El cielo es de todos. La correa, de él.', 'Paseos con techo infinito.'],
              posters=[('fut', ['47', '14'], dict(h='mirá para arriba.', sm='correas de soga de algodón, hechas en Buenos Aires.', smpos='top:34cqw')),
                       ('cond', ['09', '10'], dict(h='más<br>alto', col='#FED869', side='que nunca,<br>igual de<br>atado', st='60cqw')),
                       ('ser', ['14', '12'], dict(h='¿dónde termina el perro y empieza la nube?', pos='top:10cqw')),
                       ('split', ['10', '15'], dict(h='hoy el plan es el cielo.', blk='#FED869', ink='#07399C')),
                       ('bag', ['11', '16'], dict(h='upa!', col='#FB2980', top='7cqw')),
                       ('frame', ['15', '13'], dict(h='paseos con techo infinito.', blk='#FC6A21', ink='#fff'))],
              ooh=(['48', '14', '09'], 'fut', dict(h='mirá para arriba.', pos='top:10cqw')),
              feed=[('img', ['01', '47']), ('ty', 'mirá para arriba.', '#07399C', '#FED869'), ('img', ['02', '08']),
                    ('img', ['14', '09']), ('img', ['06', '50']), ('ty', 'hoy el plan es el cielo.', '#FED869', '#07399C')],
              ban=(['50', '01', '14'], '#FED869', '#07399C', 'Colección cielo', 'mirá para arriba.', 'Correas, collares y arneses de soga en seis colores que se ven desde lejos.', '#07399C', '#FED869'))
    # ── 2 · byn
    c2 = dict(id='byn', name='Blanco y negro, collar a color', v='futura', story='byn',
              idea=('Sacamos todo el color de la foto menos uno: el del collar. El perro, la calle y la gente en blanco y negro; '
                    'la soga en rojo, cobalto o mandarina, y una tipografía grande y apretada del mismo color, como un afiche de recital. '
                    'Se entiende de lejos, en la calle y en el feed, y cada pieza enseña un color de la colección.'),
              heads=['Buena compañía.', 'El único color que hacía falta.', 'En blanco y negro, menos lo importante.',
                     'Se ve de lejos.', 'Un color por perro.', 'Todo gris. Él no.'],
              posters=[('cond', ['59'], dict(h='buena<br>compañía', fs='18.5cqw', col='#E41614', side='misma onda<br>paseos<br>más largos', st='46cqw')),
                       ('cond', ['60'], dict(h='un solo<br>color', col='#3F6BFF', side='el que<br>importa', st='58cqw')),
                       ('cond', ['62', '61'], dict(h='todo gris.<br>él no.', col='#FC6A21', side='collares<br>de soga', st='58cqw')),
                       ('cond', ['61', '59'], dict(h='se ve<br>de lejos', col='#FB2980', side='seis<br>colores', st='58cqw')),
                       ('split', ['60', '59'], dict(h='un color por perro.', blk='#E41614', ink='#fff'))],
              ooh=(['59', '60'], 'cond', dict(h='buena<br>compañía', fs='18.5cqw', col='#E41614', side='misma onda', st='46cqw')),
              feed=[('img', ['59']), ('ty', 'buena compañía.', '#111', '#E41614'), ('img', ['60']),
                    ('ty', 'un color por perro.', '#E41614', '#fff'), ('img', ['62', '61']), ('img', ['61', '59'])],
              ban=(['60', '59'], '#111', '#fff', 'Colección soga', 'el único color que hacía falta.', 'Rojo, cobalto, mandarina, rosa, lila y esmeralda. Elegí el suyo.', '#E41614', '#fff'))
    # ── 3 · correa
    c3 = dict(id='correa', name='Desde la correa', v='collar', story='correa', reel=('cielo-06-pov-loma', 'loma arriba, desde la mano que lleva la soga.'),
              idea=('La vista que cada dueño tiene todos los días y nadie fotografía: el perro visto desde arriba, desde la mano que '
                    'sostiene la soga. Primera persona, sin poses. La correa entra en cuadro como la línea que une a los dos, y la '
                    'campaña invita a mandar la propia vista: es la más fácil de sumar a la comunidad.'),
              heads=['Desde acá se ve así.', 'Del otro lado de la soga, siempre él.', 'Tu vista favorita mide 1,20 m.',
                     'Mirá quién te lleva a pasear.', 'La mejor vista de la ciudad está a tus pies.', 'Lo que ves vos, todos los días.'],
              posters=[('fut', ['63', '39'], dict(h='desde acá se ve así.')),
                       ('ser', ['64', '35'], dict(h='del otro lado de la soga, siempre él.', pos='top:9cqw')),
                       ('fut', ['65', '39'], dict(h='tu vista favorita mide 1,20 m.', pos='top:9cqw')),
                       ('split', ['63', '35'], dict(h='mirá quién te lleva a pasear.', blk='#C3A6E6', ink='#4A1332')),
                       ('frame', ['39', '64'], dict(h='lo que ves vos, todos los días.', blk='#015F3D', ink='#FED869'))],
              ooh=(['64', '63', '39'], 'fut', dict(h='la mejor vista de la ciudad está a tus pies.', pos='top:8cqw')),
              feed=[('img', ['63', '39']), ('img', ['64', '35']), ('ty', 'desde acá se ve así.', '#C3A6E6', '#4A1332'),
                    ('ty', 'mandanos tu vista.', '#4A1332', '#C3A6E6'), ('img', ['65', '39']), ('img', ['84', '45'])],
              ban=(['63', '39', '64'], '#015F3D', '#FED869', 'Correas de soga', 'desde acá se ve así.', 'La correa es lo que tenés en la mano todos los días. Que sea linda.', '#FED869', '#015F3D'))
    # ── 4 · gente que hace
    c4 = dict(id='hacen', name='Gente que hace', v='lisa', story='hacen',
              idea=('Ceramistas, tatuadores, floristas, DJs, cocineros: gente que hace cosas con las manos y pasa el día con su perro al lado. '
                    'Los retratamos en sus talleres de Buenos Aires con su perro y su soga, y presentamos a los dos por su nombre. '
                    'ikon hace lámparas a mano; INU se suma a esa comunidad que hace. Cierra con talleres abiertos, un sábado por mes.'),
              heads=['Gente que hace. Perros que acompañan.', 'Hecho a mano, como ellos.', 'En el taller manda él.',
                     'Supervisor de turno.', 'El mejor compañero de taller no cobra.', 'Talleres abiertos: vení con tu perro.'],
              posters=[('fut', ['17'], dict(h='gente que hace.', sm='la ceramista y su whippet, Villa Crespo.', smpos='top:24cqw')),
                       ('ser', ['21', '19'], dict(h='en el taller manda él.', pos='top:9cqw')),
                       ('stars', ['20', '23'], dict(h='El mejor compañero de taller no cobra.', who='Pimienta, jack russell, florería en Palermo', wt='55cqw')),
                       ('split', ['22', '25'], dict(h='supervisor de turno.', blk='#FB2980', ink='#fff')),
                       ('frame', ['18', '24'], dict(h='hecho a mano, como ellos.', blk='#FED869', ink='#111')),
                       ('fut', ['28', '26'], dict(h='talleres abiertos.', sm='un sábado por mes. vení con tu perro.', smpos='top:24cqw'))],
              ooh=(['25', '17', '23'], 'fut', dict(h='gente que hace. perros que acompañan.', pos='top:8cqw')),
              feed=[('img', ['17']), ('img', ['19', '20']), ('ty', 'gente que hace.', '#FB2980', '#fff'),
                    ('img', ['22', '21']), ('ty', 'talleres abiertos: vení con tu perro.', '#FED869', '#111'), ('img', ['26', '24'])],
              ban=(['18', '17', '22'], '#FB2980', '#fff', 'Comunidad', 'gente que hace.', 'Talleres abiertos un sábado por mes. Anotate y vení con tu perro.', '#fff', '#FB2980'))
    C = [c1, c2, c3, c4]

    def P_(ks, avoid=()):
        return first(*ks, avoid=avoid)

    body = (f'<header class="intro"><h1>cuatro campañas con las fotos nuevas</h1><p>Cada campaña trae la idea, los titulares, '
            f'afiches con tipografía sobre la foto, una parada de colectivo y una pared de afiches, posteos para el feed, su trío de stories '
            f'y el banner para la tienda. Cada una usa una versión distinta del logo, siempre chiquita.</p><div class="chips" style="display:flex;flex-wrap:wrap;gap:.5rem;margin-top:1.4rem">'
            + ''.join(f'<a class="pill" style="text-decoration:none" href="#c-{c["id"]}">{E(c["name"])}</a>' for c in C) + '</div></header>')
    for i, c in enumerate(C, 1):
        v = c['v']
        used = []
        ps = ''
        for kind, ks, d in c['posters']:
            n = P_(ks, used)
            if n:
                used.append(n)
            if not n and kind not in ('split', 'frame'):
                continue
            ps += f'<figure>{poster(kind, n, d, v)}<figcaption>{E(re.sub("<[^>]+>", " ", d["h"]))} · Logo: {VS[v]}</figcaption></figure>'
        # out of home
        oks, okind, od = c['ooh']
        on = P_(oks)
        shelter_poster = poster(okind, on, dict(od, lc='#fff'), v, tall=True) if on else ''
        wall = ''
        wk = [x for x in c['posters'] if x[0] not in ('split', 'frame')][:3]
        for kind, ks, d in (wk * 3)[:9]:
            n = P_(ks)
            if n:
                wall += poster(kind, n, d, v, tall=True)
        ooh = (f'<div class="ooh"><figure><div class="street"><div class="bld" style="left:-4%;width:40%"></div><div class="bld" style="left:58%;width:50%;height:36%"></div>'
               f'<div class="tree" style="left:6cqw"></div><div class="tree" style="left:80cqw;height:26cqw"></div>'
               f'<div class="shel"><div class="curb"></div><div class="roof"></div><div class="post" style="left:0"></div><div class="post" style="right:0"></div>'
               f'<div class="glass"></div><div class="bench"></div><div class="box">{shelter_poster}</div></div></div>'
               f'<figcaption style="font-size:.72rem;color:#55555C;margin-top:.45rem">Parada de colectivo, afiche iluminado 1,20 × 1,76 m.</figcaption></figure>'
               f'<figure><div class="wall">{wall}</div><figcaption style="font-size:.72rem;color:#55555C;margin-top:.45rem">Pared de afiches pegados, 3 × 3.</figcaption></figure></div>')
        # feed
        fd = ''
        fu = []
        for it in c['feed']:
            if it[0] == 'img':
                n = P_(it[1], fu)
                if not n:
                    continue
                fu.append(n)
                fd += f'<div>{img(n)}<div class="tl">{logo(VARS[(len(fu) + i) % 4], ink(n, (.3, .86, .7, .96)), "7cqw")}</div></div>'
            else:
                _, h, bg, fg = it
                fd += f'<div class="ty" style="background:{bg};color:{fg}"><p>{E(h)}</p>{logo(v, fg, "7cqw", style="align-self:flex-start")}</div>'
        # story trio link (three small poster-thumbs of that trio)
        sid = c['story']
        sn = [P_(k) for k in ({'cielo': [['47', '14'], ['02', '48'], ['48', '15']], 'byn': [['59'], ['60'], ['62', '61']],
                                'correa': [['63', '39'], ['64', '35'], ['65', '39']], 'hacen': [['17'], ['18'], ['21']]}[sid])]
        mini = ''.join(f'<div class="phn"><div class="scr">{m_img(n)}</div></div>' for n in sn)
        stl = (f'<a class="stl" href="stories-v001.html#t-{sid}">{mini}<p>Ver el trío de stories →<span>stories-v001.html · {E(c["name"])}</span></p></a>')
        rl = c.get('reel')
        if rl and rl[0] in V:
            stl += (f'<div style="max-width:17rem;margin-top:1.2rem">{reel(m_vid(rl[0]), "<p>" + E(rl[1]) + "</p>", "11,4 mil", "386")}</div>'
                    f'<p style="font-size:.72rem;color:#55555C;margin-top:.45rem">Reel · videos/{rl[0]}.mp4</p>')
        # banner
        bks, bbg, bfg, kick, h, p, btnbg, btnfg = c['ban']
        bn = P_(bks)
        ban = (f'<div class="ban" style="background:{bbg};color:{bfg}"><div class="bp">{img(bn) if bn else ""}</div>'
               f'<div class="bt"><div class="nav">{logo(v, bfg, "1.3rem")}<span>Tienda · Colecciones</span></div>'
               f'<div><p class="k">{E(kick)}</p><h4>{E(h)}</h4><p style="margin-top:.8rem">{E(p)}</p></div>'
               f'<a class="btn" href="#c-{c["id"]}" style="background:{btnbg};color:{btnfg}">Ver la colección</a></div></div>')
        heads = ''.join(f'<li>{E(x)}</li>' for x in c['heads'])
        body += (f'<section class="sec camp" id="c-{c["id"]}"><div class="sh"><span class="no">{i:02d}</span><h2>{E(c["name"])}</h2>'
                 f'<p class="meta">Logo: {VN[v]}</p></div>'
                 f'<div class="idea"><p class="big2">{E(c["idea"])}</p><ol class="hl">{heads}</ol></div>'
                 f'<p class="lab"><span>Afiches</span><span>Tipografía sobre la foto</span></p><div class="posters">{ps}</div>'
                 f'<p class="lab"><span>Vía pública</span></p>{ooh}'
                 f'<div class="row2"><div><p class="lab"><span>Feed</span></p><div class="feed">{fd}</div></div>'
                 f'<div><p class="lab"><span>Stories</span></p>{stl}</div></div>'
                 f'<p class="lab"><span>Tienda / landing</span><span>banner de colección</span></p>{ban}</section>')
    body += '<footer>Se suma a campanas-v001 y campanas-graficas-v001. Parada y pared dibujadas en HTML para mostrar escala.</footer>'
    page('campanas-v003.html', 'Campañas v003', CAMP_CSS, body, 'Campañas v003 · 4 campañas')


# ═════════════════════════════ 4 · brand-kit-v001.html ═════════════════════════════
PAL = [('Cobalto', '#07399C', '#fff', 'El azul de la casa. Fondos, botones, texto.'),
       ('Manteca', '#FED869', '#111', 'El otro color de la casa. Con cobalto, siempre.'),
       ('Mandarina', '#FC6A21', '#111', 'Ofertas, cintas, avisos.'),
       ('Rosa', '#FB2980', '#fff', 'Comunidad, stickers, cariño.'),
       ('Lila', '#C3A6E6', '#4A1332', 'Suave: cuidado, cama, papel de seda.'),
       ('Esmeralda', '#015F3D', '#FED869', 'Bowl, cena, verde de plaza.'),
       ('Rojo', '#C10715', '#fff', 'Afiches en blanco y negro.'),
       ('Salvia', '#91977B', '#111', 'Neutro de taller.'),
       ('Ciruela', '#4A1332', '#C3A6E6', 'Texto sobre lila y rosa.'),
       ('Cielo', '#7BB5DA', '#07399C', 'Acompaña las fotos de cielo.'),
       ('Lima', '#D7F264', '#111', 'Un toque, nunca de fondo grande.'),
       ('Crema', '#F4ECDD', '#111', 'Papel, cajas, tarjetas.')]
PLATES = [('futura', ('#07399C', '#FED869'), ('#FED869', '#07399C')),
          ('soga', ('#FB2980', '#fff'), ('#FED869', '#FB2980')),
          ('lisa', ('#015F3D', '#D7F264'), ('#C3A6E6', '#4A1332')),
          ('collar', ('#FC6A21', '#111'), ('#F4ECDD', '#C10715'))]
APPS = [('72', 'Credencial', 'El collar', 'Tarjeta blanca, cinta lima. Logo a 30 mm de ancho, arriba.'),
        ('73', 'Stickers', 'Soga', 'Troquelados, colores plenos. La versión más amable para regalar.'),
        ('74', 'Bolsa', 'Futura', 'Tela cruda, logo negro de 60 mm centrado abajo.'),
        ('75', 'Papelería', 'Soga lisa', 'Tarjeta, sobre, etiqueta colgante. Crema + cobalto.'),
        ('76', 'Papel de seda', 'Soga', 'Papel rosa, cerrado con un sticker redondo con el logo.'),
        ('77', 'Pins', 'El collar', 'Esmalte duro, metal dorado. Hasta dos colores.'),
        ('78', 'Lata de galletitas', 'Futura', 'Lata manteca, logo chiquito en un solo color.'),
        ('79', 'Bowl', 'Soga lisa', 'Cerámica con granito, logo de 25 mm en el costado.'),
        ('80', 'Buzo', 'Soga', 'Bordado chiquito en el pecho, un solo color.'),
        ('81', 'Gorro', 'El collar', 'Etiqueta tejida, chiquita, al frente del doblez.'),
        ('82', 'Toallón', 'Soga lisa', 'Etiqueta en una esquina, 50 mm.'),
        ('68', 'Cama', 'Futura', 'Etiqueta en el costado, nunca en el centro.'),
        ('70', 'Bálsamo de patitas', 'Soga', 'Tubo rosa, logo negro a lo largo.'),
        ('53', 'Caja', 'Futura', 'Cartón kraft, logo negro en la tapa, cinta de soga.'),
        ('54', 'Bolsa de tela', 'Futura', 'La misma regla que la bolsa de papel.'),
        ('55', 'Estante en un local', 'Soga lisa', 'Cajitas iguales, colores ordenados como el arcoíris.')]

KIT_CSS = """
.lgrid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(.6rem,1.2vw,1.2rem)}
@media(max-width:1100px){.lgrid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:560px){.lgrid{grid-template-columns:minmax(0,1fr)}}
.lc{background:#fff;border-radius:.8rem;padding:1.2rem;display:flex;flex-direction:column;gap:1rem;min-width:0}
.lc .art{display:grid;place-items:center;aspect-ratio:16/9;background:#F7F7F9;border-radius:.5rem;overflow:hidden}
.lc .art.st{aspect-ratio:1}
.lc h3{font-size:1.4rem}.lc p{font-size:.8rem;color:#444}
.lc .fr{display:inline-block;background:#FED869;border-radius:99px;font:600 .6rem/1 Poppins;letter-spacing:.1em;text-transform:uppercase;padding:.45em .8em;margin-left:.4rem;vertical-align:middle}
.plates{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(.6rem,1.2vw,1.2rem)}
@media(max-width:700px){.plates{grid-template-columns:minmax(0,1fr)}}
.plate{display:grid;grid-template-columns:1fr 1fr;border-radius:.6rem;overflow:hidden;aspect-ratio:2/1}
.plate>div{display:grid;place-items:center;padding:6%;container-type:inline-size;position:relative}
.plate>div small{position:absolute;left:6%;bottom:6%;font:500 .62rem/1 Poppins;letter-spacing:.08em;text-transform:uppercase;opacity:.8}
.tags3{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(.8rem,1.4vw,1.4rem);align-items:start}
@media(max-width:900px){.tags3{grid-template-columns:repeat(2,minmax(0,1fr))}}
.tagc{background:#fff;border-radius:.8rem;padding:1rem;min-width:0}
.tagc .art{aspect-ratio:1;display:grid;place-items:center;background:linear-gradient(160deg,#7BB5DA,#cfe3f1);border-radius:.5rem;overflow:hidden;container-type:inline-size;position:relative}
.tagc img{width:100%;aspect-ratio:1;object-fit:cover;border-radius:.5rem}
.tagc p{font-size:.78rem;color:#444;margin-top:.6rem}.tagc b{display:block;font-family:var(--fut);font-weight:500;font-size:1.05rem;color:#111;text-transform:lowercase}
.metal{position:relative;width:46cqw;aspect-ratio:1;border-radius:50%;display:grid;place-items:center;
 background:radial-gradient(circle at 32% 28%,#fff6d6 0,#f0cf7a 18%,#c8962f 52%,#8a6114 80%,#c9a04a 100%);
 box-shadow:inset 0 0 0 1.4cqw rgba(255,240,200,.45),inset 0 -2cqw 4cqw rgba(80,50,0,.45),0 3cqw 5cqw rgba(0,0,0,.25);margin-top:10cqw}
.metal.silver{background:radial-gradient(circle at 32% 28%,#fff 0,#e3e6ea 20%,#a9afb8 55%,#6c727c 82%,#b8bec7 100%);box-shadow:inset 0 0 0 1.4cqw rgba(255,255,255,.5),inset 0 -2cqw 4cqw rgba(30,30,40,.4),0 3cqw 5cqw rgba(0,0,0,.25)}
.metal.bone{border-radius:12cqw;width:56cqw;aspect-ratio:2/1}
.metal::before{content:"";position:absolute;top:-11cqw;left:50%;width:9cqw;height:13cqw;transform:translateX(-50%);border:1.6cqw solid #b98a2c;border-radius:50%}
.metal.silver::before{border-color:#9aa0a9}
.metal .lg{filter:drop-shadow(0 .25cqw 0 rgba(255,240,200,.55))}
.soga{position:absolute;top:0;left:-10%;right:-10%;height:12cqw;background:repeating-linear-gradient(60deg,#07399C 0 3cqw,#0a4cc8 3cqw 5cqw);border-radius:0 0 40% 40%;transform:rotate(-4deg);box-shadow:0 1cqw 2cqw rgba(0,0,0,.2)}
.apps{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,16rem),1fr));gap:clamp(.8rem,1.4vw,1.4rem)}
.app{background:#fff;border-radius:.8rem;overflow:hidden;min-width:0}
.app .im{aspect-ratio:4/5;background:#E3E3E7;overflow:hidden}.app .im img{width:100%;height:100%;object-fit:cover}
.app .tx2{padding:.9rem 1rem 1.1rem}.app h3{font-size:1.2rem}.app p{font-size:.78rem;color:#444;margin-top:.3rem}
.app .lv{font:600 .6rem/1 Poppins;letter-spacing:.12em;text-transform:uppercase;color:#07399C;margin-top:.6rem;display:block}
.made{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:clamp(.8rem,1.4vw,1.4rem);margin-bottom:clamp(1rem,2vw,2rem)}
@media(max-width:800px){.made{grid-template-columns:minmax(0,1fr)}}
.sheet{background:#F4ECDD;border-radius:.8rem;padding:clamp(1rem,3vw,2rem);display:flex;flex-wrap:wrap;gap:clamp(.6rem,1.2vw,1rem);align-items:center;justify-content:center;container-type:inline-size;min-width:0}
.stkr{display:grid;place-items:center;border-radius:50%;aspect-ratio:1;width:clamp(5.5rem,22cqw,9rem);box-shadow:0 0 0 .35rem #fff,0 .5rem 1rem rgba(0,0,0,.12);text-align:center;font-family:var(--bagel);line-height:.95}
.stkr.pill2{border-radius:99px;aspect-ratio:auto;width:auto;padding:.9rem 1.4rem}
.stkr.sq{border-radius:1rem;transform:rotate(-6deg)}
.stat{background:#07399C;border-radius:.8rem;padding:clamp(1rem,3vw,2rem);display:grid;grid-template-columns:1fr 1fr;gap:1rem;align-items:center;min-width:0}
.card{aspect-ratio:85/55;border-radius:.4rem;padding:7%;display:flex;flex-direction:column;justify-content:space-between;box-shadow:0 .6rem 1.2rem rgba(0,0,0,.25);container-type:inline-size;min-width:0}
.card p{font-size:4.6cqw;line-height:1.35}.card b{font-family:var(--fut);font-weight:600;font-size:6cqw}
.card.r{transform:rotate(-4deg)}
.rules{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,20rem),1fr));gap:clamp(.8rem,1.4vw,1.4rem);counter-reset:r}
.rules li{background:#fff;border-radius:.8rem;padding:1.2rem;counter-increment:r;font-size:.9rem;min-width:0}
.rules li::before{content:counter(r,decimal-leading-zero);display:block;font-family:var(--fut);color:#9A9AA2;font-size:.9rem;margin-bottom:.4rem}
.rules li b{display:block;font-family:var(--fut);font-weight:600;font-size:1.15rem;text-transform:lowercase;margin-bottom:.3rem}
.pal{display:grid;grid-template-columns:repeat(6,minmax(0,1fr));gap:.6rem}
@media(max-width:1000px){.pal{grid-template-columns:repeat(3,minmax(0,1fr))}}
@media(max-width:480px){.pal{grid-template-columns:repeat(2,minmax(0,1fr))}}
.sw{border-radius:.6rem;padding:.9rem;aspect-ratio:3/4;display:flex;flex-direction:column;justify-content:space-between;min-width:0}
.sw b{font-family:var(--fut);font-weight:600;font-size:1.15rem;text-transform:lowercase}.sw code{font:500 .78rem/1.2 ui-monospace,Menlo,monospace}
.sw p{font-size:.68rem;line-height:1.3}
.pairs{display:flex;flex-wrap:wrap;gap:.6rem;margin-top:1rem}
.pairs span{display:inline-flex;border-radius:99px;overflow:hidden;font:600 .66rem/1 Poppins;letter-spacing:.08em;text-transform:uppercase}
.pairs span i{font-style:normal;padding:.7em 1em}
.type{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(.8rem,1.4vw,1.4rem)}
@media(max-width:800px){.type{grid-template-columns:minmax(0,1fr)}}
.tp{border-radius:.8rem;padding:clamp(1.2rem,2.6vw,2.4rem);min-height:15rem;display:flex;flex-direction:column;justify-content:space-between;gap:1.2rem;min-width:0;overflow:hidden}
.tp .sp{font-size:clamp(2.4rem,5vw,4.6rem);line-height:.95}
.tp .bd{font-size:.88rem;max-width:44ch}
.tp .nm{font:600 .62rem/1.4 Poppins;letter-spacing:.12em;text-transform:uppercase;opacity:.8}
.prules{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:clamp(.8rem,1.4vw,1.4rem)}
@media(max-width:800px){.prules{grid-template-columns:minmax(0,1fr)}}
.pr{background:#fff;border-radius:.8rem;overflow:hidden;min-width:0}
.pr .two{display:grid;grid-template-columns:1fr 1fr;gap:2px}.pr .two img{width:100%;aspect-ratio:4/5;object-fit:cover}
.pr .tx2{padding:1rem 1.2rem 1.3rem}.pr h3{font-size:1.4rem}.pr p{font-size:.85rem;color:#444;margin-top:.3rem}
.dd{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:clamp(.8rem,1.4vw,1.4rem)}
@media(max-width:1000px){.dd{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){.dd{grid-template-columns:minmax(0,1fr)}}
.ddc{background:#fff;border-radius:.8rem;padding:.8rem;min-width:0}
.ddc .pair{display:grid;grid-template-columns:1fr 1fr;gap:.5rem}
.ddc .ex{position:relative;aspect-ratio:4/5;border-radius:.4rem;overflow:hidden;container-type:inline-size;background:#ddd}
.ddc .ex img{width:100%;height:100%;object-fit:cover}
.ddc .ex .mk{position:absolute;right:3cqw;top:3cqw;width:13cqw;height:13cqw;border-radius:50%;display:grid;place-items:center;font:700 8cqw/1 Poppins;color:#fff}
.ddc .ok{background:#015F3D}.ddc .no{background:#C10715}
.ddc p{font-size:.8rem;margin:.7rem .2rem .2rem;color:#333}.ddc p b{font-family:var(--fut);font-weight:600;text-transform:lowercase;font-size:1rem;display:block;color:#111}
.mini{position:absolute;inset:0;container-type:inline-size}
.mini .phn2{position:absolute;inset:6cqw 14cqw;background:#121212;border-radius:9cqw;padding:2cqw;overflow:hidden}
.mini .phn2 .s2{position:relative;width:100%;height:100%;border-radius:7cqw;overflow:hidden}
.mini .phn2 img{width:100%;height:100%;object-fit:cover}
"""


def build_kit():
    sec = []

    def S(id_, title, sub, inner):
        sec.append((id_, title))
        return (f'<section class="sec" id="{id_}"><div class="sh"><span class="no">{len(sec):02d}</span><h2>{E(title)}</h2>'
                f'<p>{E(sub)}</p></div>{inner}</section>')

    body = ''
    # 1 logos
    notes = {'futura': 'La versión de base: geométrica y prolija. Para la tienda, la bolsa, las cajas y los textos chicos.',
             'soga': 'La más amable: letras gordas y redondas, como un nudo de soga. Para stickers, ropa y redes.',
             'lisa': 'INU dibujado con una sola línea redonda, como la soga estirada. Calma, para cuidado y casa.',
             'collar': 'La U lleva la chapita colgando. Cuenta el producto en un vistazo: para chapitas, pins y credenciales.'}
    cards = ''
    for v in VARS:
        fr = '<span class="fr">la más amable</span>' if v == 'soga' else ''
        cards += (f'<div class="lc"><div class="art">{logo(v, "#111", "clamp(1.6rem,2.6vw,2.4rem)")}</div>'
                  f'<div class="art st">{logo(v, "#07399C", "clamp(1.8rem,3vw,2.8rem)", stack=True)}</div>'
                  f'<h3>{VS[v]}{fr}</h3><p>{notes[v]}</p></div>')
    plates = ''
    for v, (a_bg, a_fg), (b_bg, b_fg) in PLATES:
        plates += (f'<div class="plate"><div style="background:{a_bg};color:{a_fg}">{logo(v, a_fg, "8cqw")}<small>{VS[v]} · {a_bg}</small></div>'
                   f'<div style="background:{b_bg};color:{b_fg}">{logo(v, b_fg, "8cqw")}<small>{b_bg}</small></div></div>')
    body += S('logo', 'Logo: las cuatro más elegidas', 'Línea y apilado de cada versión. El ikon de abajo es siempre el original, nunca redibujado. '
              'Espacio libre alrededor: la altura de INU de cada lado.',
              f'<div class="lgrid">{cards}</div><p class="lab" style="font:600 .66rem/1 Poppins;letter-spacing:.14em;text-transform:uppercase;color:#77777F;margin:2.4rem 0 1rem">Sobre color · cada placa en dos colores distintos</p><div class="plates">{plates}</div>')
    # 2 metal tag
    tg = (f'<div class="tagc"><div class="art"><div class="soga"></div><div class="metal">{logo("collar", "#6b4a0e", "7.4cqw", stack=True)}</div></div>'
          f'<p><b>chapita redonda, bronce</b>Ø 30 mm, logo grabado El collar apilado. Nombre y teléfono atrás.</p></div>'
          f'<div class="tagc"><div class="art" style="background:linear-gradient(160deg,#FED869,#fff1bd)"><div class="soga" style="background:repeating-linear-gradient(60deg,#FB2980 0 3cqw,#ff5aa0 3cqw 5cqw)"></div>'
          f'<div class="metal silver bone">{logo("soga", "#4b525c", "7cqw")}</div></div>'
          f'<p><b>chapita hueso, acero</b>45 × 22 mm, logo Soga grabado. Para perros grandes.</p></div>')
    for n, (t, c) in [(first('57'), ('chapita INU', 'Foto de producto: el colgante de metal.')), (first('56', '58'), ('chapita al cielo', 'En uso, bajo el mentón.'))]:
        if n:
            tg += f'<div class="tagc">{img(n)}<p><b>{t}</b>{c}</p></div>'
    body += S('chapita', 'Chapita de metal', 'El colgante que identifica a INU en el cuello del perro. Siempre de metal, siempre grabado, nunca impreso.',
              f'<div class="tags3">{tg}</div>')
    # 3 applications
    made = (f'<div class="made"><div class="sheet">'
            f'<span class="stkr" style="background:#FB2980;color:#fff">{logo("soga", "#fff", "1.3rem", stack=True)}</span>'
            f'<span class="stkr" style="background:#FED869;color:#07399C;font-size:1.6rem">boop</span>'
            f'<span class="stkr pill2" style="background:#07399C;color:#FED869">{logo("futura", "#FED869", "1.1rem")}</span>'
            f'<span class="stkr sq" style="background:#015F3D;color:#D7F264;font-size:1.25rem;padding:.6rem">mirá<br>para<br>arriba</span>'
            f'<span class="stkr" style="background:#C3A6E6;color:#4A1332">{logo("collar", "#4A1332", "1.2rem", stack=True)}</span>'
            f'<span class="stkr pill2" style="background:#FC6A21;color:#111;font-size:1.15rem">gente que hace</span></div>'
            f'<div class="stat"><div class="card r" style="background:#F4ECDD;color:#07399C">{logo("lisa", "#07399C", "6cqw", style="align-self:flex-start")}'
            f'<p><b>Lola Fernández</b><br>Taller y tienda · Buenos Aires</p></div>'
            f'<div class="card" style="background:#FED869;color:#07399C;display:grid;place-items:center">{logo("lisa", "#07399C", "10cqw", stack=True, style="margin:auto")}</div></div></div>')
    apps = ''
    for k, t, lv, d in APPS:
        n = first(k)
        if not n:
            continue
        apps += (f'<figure class="app"><div class="im">{img(n)}</div><div class="tx2"><h3>{E(t)}</h3><p>{E(d)}</p>'
                 f'<span class="lv">Logo: {E(lv)}</span></div></figure>')
    body += S('aplicaciones', 'Aplicaciones', 'Stickers y papelería dibujados acá; el resto, fotos de producto con el logo puesto. '
              'En todos los objetos el logo va chiquito y en un solo color.', made + f'<div class="apps">{apps}</div>')
    # 4 packaging rules
    rules = [('una caja, un color', 'Caja kraft o crema, logo negro o cobalto en la tapa. Nada de cajas a todo color.'),
             ('la soga es la cinta', 'La caja se cierra con un pedazo de soga del color del producto que va adentro.'),
             ('papel de seda', 'Rosa o lila, cerrado con un sticker redondo del logo. Envuelve todo antes de la caja.'),
             ('logo chiquito', 'En producto y packaging el logo nunca pasa del 20 % del ancho de la cara donde va.'),
             ('chapita adentro', 'Cada correa y collar trae su chapita de metal grabada, en una bolsita de tela.'),
             ('una tarjeta escrita a mano', 'Tarjeta crema con el nombre del perro. Es lo primero que se ve al abrir.')]
    body += S('packaging', 'Reglas de packaging', 'Lo que se repite en cada envío, para que la caja se reconozca antes de abrirla.',
              '<ol class="rules">' + ''.join(f'<li><b>{E(a)}</b>{E(b)}</li>' for a, b in rules) + '</ol>')
    # 5 palette
    sw = ''.join(f'<div class="sw" style="background:{h};color:{f}"><b>{E(n)}</b><div><code>{h}</code><p>{E(d)}</p></div></div>' for n, h, f, d in PAL)
    pairs = [('#07399C', '#FED869'), ('#FB2980', '#FED869'), ('#015F3D', '#D7F264'), ('#C3A6E6', '#4A1332'), ('#FC6A21', '#07399C'), ('#C10715', '#F4ECDD'), ('#7BB5DA', '#07399C')]
    pr = ''.join(f'<span><i style="background:{a};color:{b}">{a}</i><i style="background:{b};color:{a}">{b}</i></span>' for a, b in pairs)
    body += S('color', 'Colores', 'Cobalto y manteca son la casa. Los otros diez son los colores de la soga y aparecen de a uno o de a dos. '
              'Cuando un diseño se parte en dos bloques, van siempre dos colores distintos (pares aprobados abajo).',
              f'<div class="pal">{sw}</div><div class="pairs">{pr}</div>')
    # 6 type
    tps = [('#07399C', '#FED869', 'font-family:var(--fut);font-weight:700;text-transform:lowercase;letter-spacing:-.02em', 'mirá para arriba.',
            'Futura (Jost en la web) + Poppins', 'Titulares en minúscula, textos corridos en Poppins. Es la pareja de todos los días.'),
           ('#FB2980', '#fff', 'font-family:var(--bagel)', 'boop.', 'Bagel Fat One + Poppins', 'Palabras gordas y cortas: boop, upa, guau. Nunca más de dos palabras.'),
           ('#111', '#E41614', 'font-family:var(--cond);font-weight:800;text-transform:uppercase;line-height:.85', 'buena<br>compañía',
            'Futura Condensed (Anton en la web) + Futura', 'Para afiches de blanco y negro: grande, apretada y del color del collar.'),
           ('#F4ECDD', '#4A1332', 'font-family:var(--serif);font-style:italic', '«No se la presto a nadie.»', 'Instrument Serif + Poppins',
            'Citas, reseñas y marcos. Itálica, siempre entre comillas.')]
    body += S('tipografia', 'Tipografía', 'Cuatro parejas, cada una con su trabajo. Nunca más de dos familias en una pieza.',
              '<div class="type">' + ''.join(f'<div class="tp" style="background:{bg};color:{fg}"><p class="nm">{E(nm_)}</p>'
                                             f'<p class="sp" style="{st}">{sp}</p><p class="bd" style="font-family:Poppins">{E(bd)}</p></div>'
                                             for bg, fg, st, sp, nm_, bd in tps) + '</div>')
    # 7 photo rules
    prs = [('película', 'Grano, luz de día, colores de Portra. Nada brillante ni retocado: tiene que parecer una foto que sacó alguien.', ['21', '29', '04', '33']),
           ('cielo', 'Desde abajo, el perro contra el cielo y mucho aire arriba para el texto. La soga cruza el cuadro.', ['14', '09', '47', '10']),
           ('blanco y negro + collar a color', 'Toda la foto en blanco y negro menos la soga. Un color por foto.', ['59', '60', '62', '61']),
           ('desde la correa', 'La vista del dueño: mano, soga y perro desde arriba. Sin poses, como se ve de verdad.', ['63', '64', '65', '39'])]
    pp = ''
    for t, d, ks in prs:
        ns = []
        for k in ks:
            n = nm(k)
            if n and len(ns) < 2:
                ns.append(n)
        pp += (f'<div class="pr"><div class="two">{"".join(img(n) for n in ns)}</div>'
               f'<div class="tx2"><h3>{E(t)}</h3><p>{E(d)}</p></div></div>')
    body += S('fotos', 'Reglas de foto', 'Cuatro maneras de mirar a un perro. Todas en película y con la soga siempre a la vista.', f'<div class="prules">{pp}</div>')
    # 8 do / don't
    def ex(n, inner, okv):
        mk = '<span class="mk ok">✓</span>' if okv else '<span class="mk no">✕</span>'
        return f'<div class="ex">{img(n) if n else ""}{inner}{mk}</div>'
    a = first('10', '14', '01')
    b = first('14', '09', '47')
    c = first('59', '60')
    d = first('44', '46')
    dd = []
    if a:
        dd.append(('logo chiquito sobre la foto', 'El logo acompaña, no tapa al perro.',
                   ex(a, f'<div style="position:absolute;left:0;right:0;bottom:8cqw;display:flex;justify-content:center">{logo("soga", ink(a, (.3, .86, .7, .96)), "6cqw")}</div>', True),
                   ex(a, f'<div style="position:absolute;inset:0;display:grid;place-items:center">{logo("soga", "#FED869", "22cqw")}</div>', False)))
    if b:
        top_ok = ('<div class="mini"><div class="phn2"><div class="s2">' + img(b) +
                  f'<div style="position:absolute;left:0;right:0;top:22%;display:flex;justify-content:center">{logo("lisa", "#fff", "7cqw")}</div></div></div></div>')
        top_no = ('<div class="mini"><div class="phn2"><div class="s2">' + img(b) +
                  f'<div style="position:absolute;left:0;right:0;top:1%;display:flex;justify-content:center">{logo("lisa", "#fff", "7cqw")}</div></div></div></div>')
        dd.append(('en el celu, lejos del borde', 'Dejá el aire de la barra de estado: el logo arranca bien abajo del borde de arriba.',
                   ex(None, top_ok, True), ex(None, top_no, False)))
    if b:
        dd.append(('texto blanco sobre la foto', 'En stories el texto va directo sobre la imagen, sin barras de color arriba.',
                   ex(b, '<p style="position:absolute;left:8cqw;right:8cqw;top:12cqw;color:#fff;font:700 11cqw/.95 var(--fut);text-transform:lowercase;text-shadow:0 .3cqw 2cqw rgba(0,0,0,.35)">mirá para arriba.</p>', True),
                   ex(b, '<p style="position:absolute;left:0;right:0;top:0;padding:8cqw;background:#07399C;color:#FED869;font:700 11cqw/.95 var(--fut);text-transform:lowercase">mirá para arriba.</p>', False)))
    dd.append(('dos bloques, dos colores', 'Si la pieza se parte en dos, cada mitad lleva un color distinto. Nunca el mismo color al lado.',
               ex(None, '<div style="position:absolute;inset:0;display:grid;grid-template-rows:1fr 1fr"><div style="background:#FED869"></div><div style="background:#07399C"></div></div>', True),
               ex(None, '<div style="position:absolute;inset:0;display:grid;grid-template-rows:1fr 1fr;gap:1px"><div style="background:#7BB5DA"></div><div style="background:#7BB5DA"></div></div>', False)))
    if c:
        dd.append(('el color lo pone el collar', 'En blanco y negro, la letra toma el color de la soga de esa foto.',
                   ex(c, f'<p style="position:absolute;left:6cqw;right:6cqw;top:8cqw;color:#E41614;font:800 16cqw/.85 var(--cond);text-transform:uppercase">buena compañía</p>', True),
                   ex(c, f'<p style="position:absolute;left:6cqw;right:6cqw;top:8cqw;color:#D7F264;font:800 16cqw/.85 var(--cond);text-transform:uppercase">buena compañía</p>', False)))
    if d:
        dd.append(('una sola tinta en el objeto', 'Sobre producto, el logo va en un color y sin efectos.',
                   ex(d, f'<div style="position:absolute;left:0;right:0;bottom:8cqw;display:flex;justify-content:center">{logo("futura", "#111", "6cqw")}</div>', True),
                   ex(d, f'<div style="position:absolute;left:0;right:0;bottom:8cqw;display:flex;justify-content:center;transform:skewX(-14deg) scaleX(1.5)">{logo("futura", "#FB2980", "6cqw", style="text-shadow:0 0 6px #FED869")}</div>', False)))
    ddh = ''.join(f'<div class="ddc"><div class="pair">{o}{x}</div><p><b>{E(t)}</b>{E(s)}</p></div>' for t, s, o, x in dd)
    body += S('reglas', 'Sí / no', 'A la izquierda, cómo va. A la derecha, lo que evitamos.', f'<div class="dd">{ddh}</div>')

    menu = '<nav class="menu">' + ''.join(f'<a href="#{i}">{E(t)}</a>' for i, t in sec) + '</nav>'
    intro = ('<header class="intro"><h1>brand kit</h1><p>Todo lo que hace falta para que INU se vea igual en una chapita, una bolsa, '
             'una story o un afiche: las cuatro versiones del logo, la chapita de metal, las piezas de marca, el packaging, los colores, '
             'la tipografía y cómo sacamos las fotos. Versión v001, para discutir.</p></header>')
    page('brand-kit-v001.html', 'Brand kit v001', KIT_CSS, menu + intro + body +
         '<footer>Las piezas de producto son fotos de maqueta. El ikon siempre sale de logo/logo-ikon.svg.</footer>', 'Brand kit · v001')


if __name__ == '__main__':
    build_fotos()
    ids = build_stories()
    build_campaigns(ids)
    build_kit()
    print(f'{len(P)} fotos, {len(V)} videos')
