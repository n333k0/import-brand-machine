"""Builds exploracion-v004.html from pinterest/*.png. Run: python3 build_exploracion.py"""
import glob, os
from PIL import Image
GROUPS = [
 ('Perros que hablan: bases para stories', 'Fotos con aire arriba para globos de diálogo y titulares.', ['50','51','52']),
 ('Retratos creativos', 'Perros con aire para citas, humor y personas: lo más cerca del tablero.', ['74','75','76','77','79','80','81','78']),
 ('Ilustración y otras técnicas', 'Collage, mapa ilustrado, risografía, línea continua, plastilina, diorama de papel.', ['53','54','55','58','59','60']),
 ('Producto con el logo', 'El logo de INU en chapitas, cajas, cucha, bálsamo, bandana y línea de cuidado.', ['01','02','06','07','08','15','17','18','19','35','36','45','46','56','57','63','65','82','83','84','85']),
 ('Afiches y tipografía', 'Titulares grandes sobre foto, marcos, estrellitas, reseñas, tapa de revista.', ['09','10','13','20','21','73','33','37','38','32','44','31']),
 ('Vía pública', 'Afiches, subte, kiosco, mural, vidriera, colectivo, tótem, parada y cartel.', ['66','67','68','69','70','71','72','11','34']),
 ('Stories', 'Tríos de stories y piezas verticales.', ['12','41','42','43']),
 ('Fotografía', 'Flash directo, cielo, ángulos y zooms, expresiones, escenas.', ['03','04','05','14','16','22','23','24','47','48','61','62','64']),
]
NOTE = {'01':'Chapita con el logo','02':'Desde adentro de la caja','03':'Flash en el pasto','04':'Flash de noche','05':'Contra el cielo','06':'La cucha INU','07':'Bálsamo de patitas','08':'Packaging','09':'Afiche GUAU','10':'Hora de pasear','11':'Parada de colectivo','12':'Tres stories','13':'Reseña con estrellas','14':'La cena','15':'Cama con logo','16':'Cuatro expresiones','17':'Línea de cuidado','18':'Bandana','19':'Grabado en el herraje','20':'Marco: la vuelta larga','21':'Estrellitas: buen perro','22':'Tres distancias','23':'Flash en la disco','24':'A 40 cm del piso','31':'Del techo a la vereda (descartada: la correa colgando)','32':'¿Y con las manos qué hacés?','33':'Votá tu barrio','34':'Cartel en la avenida','35':'Pop-up en un local','36':'Bolsa de tela','37':'Tapa de revista','38':'Navidad','41':'Story: ya salimos','42':'Story: La Boca','43':'Story: la vuelta larga','44':'Afiche de fichas','45':'Desodorante de patitas','46':'Piloto de lluvia','47':'Flash: cinco perros','48':'Flash: ramo de correas','50':'Beagle escéptico (story)','51':'Corgi que habla (story)','52':'Pug ofendido (story)','53':'Collage con crayón','54':'Mapa ilustrado de barrios','55':'Risografía: el corazón','56':'Cama de bouclé','57':'Kit de viaje','58':'Diorama de papel','59':'Una línea: soga y galgo','60':'Plastilina','61':'Pasarela','62':'Bulldog en la oficina','63':'Cartel esmaltado','64':'Café con lluvia','65':'La tienda en el celular','66':'Afiches pegados','67':'Subte','68':'Kiosco','69':'Mural en Palermo','70':'Vidriera','71':'Colectivo','72':'Tótem en shopping','73':'La luz de la casa (reemplaza la lámpara colgando)','74':'Salchicha burrito','75':'Nariz gigante','76':'Descapotable','77':'Yoga con beagle','78':'Senda peatonal','79':'Chihuahua en la cartera','80':'Medialuna en la nariz','81':'Ronda de mate','82':'Cama de terciopelo','83':'Chapita de bronce','84':'Lata de galletitas','85':'Perchero de la entrada'}
fs = {os.path.basename(f)[:2]: f for f in sorted(glob.glob('pinterest/[0-9]*.png'))}
os.makedirs('pinterest/_thumbs', exist_ok=True)
body = ''; used = set()
for title, sub, keys in GROUPS:
    keys = [k for k in keys if k in fs]
    if not keys: continue
    body += f'<section><h2>{title} <span>{sub} · {len(keys)}</span></h2><div class="grid">'
    for k in keys:
        used.add(k); f = fs[k]; t = f'pinterest/_thumbs/{os.path.basename(f)[:-4]}.jpg'
        if not os.path.exists(t): Image.open(f).convert('RGB').save(t, quality=86)
        body += f'<figure><a href="{f}" target="_blank"><img loading="lazy" src="{t}" alt="{NOTE.get(k,"")}"></a><figcaption><b>{k}</b><span>{NOTE.get(k,"")}</span></figcaption></figure>'
    body += '</div></section>'
rest = [k for k in fs if k not in used]
if rest:
    body += '<section><h2>Más <span>' + str(len(rest)) + '</span></h2><div class="grid">'
    for k in rest:
        f = fs[k]; t = f'pinterest/_thumbs/{os.path.basename(f)[:-4]}.jpg'
        if not os.path.exists(t): Image.open(f).convert('RGB').save(t, quality=86)
        body += f'<figure><a href="{f}" target="_blank"><img loading="lazy" src="{t}" alt=""></a><figcaption><b>{k}</b><span>{os.path.basename(f)[3:-4].replace("-"," ")}</span></figcaption></figure>'
    body += '</div></section>'
html = f'''<!doctype html><html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>INU by ikon · Exploración v004</title>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@400;500;700&family=Poppins:wght@400;500;700&display=swap" rel="stylesheet">
<style>
*{{box-sizing:border-box}}body{{margin:0;background:#f3f3f5;color:#111;font-family:Poppins,sans-serif}}
header{{padding:4vw 3vw 1vw}}h1{{font-family:Futura,Jost,sans-serif;font-size:clamp(30px,4.4vw,72px);margin:.5em 0 0;font-weight:700;letter-spacing:-.02em;line-height:1}}
.lock{{display:inline-flex;align-items:center;gap:.52em;line-height:1;font-size:clamp(18px,1.6vw,28px)}}.lock b{{font-weight:700}}.lock i{{font-style:normal;font-size:.36em;font-weight:500;letter-spacing:.22em;margin-right:-.22em}}
.lock u{{height:.7em;aspect-ratio:97.4/36;background:currentColor;-webkit-mask:url(logo/logo-ikon.svg) center/contain no-repeat;mask:url(logo/logo-ikon.svg) center/contain no-repeat}}
p{{max-width:62ch;margin:.9em 0 0;font-size:15px;line-height:1.5;color:#444}}
section{{padding:2.4vw 3vw .6vw}}h2{{font-family:Futura,Jost,sans-serif;font-size:clamp(20px,1.9vw,30px);margin:0 0 1em;font-weight:700;display:flex;align-items:baseline;gap:1em;flex-wrap:wrap}}h2 span{{font-family:Poppins,sans-serif;font-size:13px;font-weight:400;color:#666}}
.grid{{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:1vw}}
@media(max-width:900px){{.grid{{grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}}section,header{{padding-left:16px;padding-right:16px}}}}
figure{{margin:0;min-width:0}}figure img{{width:100%;display:block;aspect-ratio:4/5;object-fit:contain;border-radius:10px;background:#ddd}}
figcaption{{display:flex;justify-content:space-between;gap:1em;font-size:12px;padding:.7em 0 1.4em}}figcaption span{{color:#666;text-align:right}}
footer{{padding:1vw 3vw 9vw;font-size:13px;color:#666}}
</style></head><body>
<header><span class="lock"><b>INU</b><i>BY</i><u></u></span>
<h1>Exploración a partir del tablero</h1>
<p>Borrador v004. Cada imagen parte de una idea del tablero de Pinterest «INU by Ikon» y la lleva a nuestros productos y nuestro logo: chapitas, cajas, cucha, bálsamo de patitas, afiches con tipografía, stories, vía pública, flash, ángulos y zooms. Tocá una imagen para verla grande.</p></header>
{body}
<footer>{len(fs)} piezas · se suma a las versiones anteriores, no reemplaza nada.</footer>
<script src="../../hub/nav.js?v=2" data-pos="bottom" defer></script></body></html>'''
open('exploracion-v004.html','w').write(html); print('built', len(fs))
