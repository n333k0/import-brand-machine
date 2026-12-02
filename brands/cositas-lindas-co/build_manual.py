"""Cositas Lindas Co. · brand manual v001 (2026-12-02). Built from build_site.py (shares its palette, logo and flower).
Owner's references: the "be whatever" identity (flat saturated colour blocks, lowercase heavy grotesk,
flower-shaped pins and stickers, arrows) and three tone samples (pink mono manifesto, black improvisation text,
yellow "Cálido es una mirada..." in Futura)."""
from build_site import COLORS, PAL, LOGO, flor, head, money, PRICE, V, esc

CSS = """<style>
.mn section{padding:clamp(60px,11vh,130px) var(--g)}
.mn .cover{min-height:100svh;background:var(--mostaza);display:flex;flex-direction:column;justify-content:flex-end;gap:clamp(20px,4vh,44px);position:relative;padding-top:clamp(28px,5vh,48px);padding-bottom:clamp(90px,12vh,130px)}
.mn .cover > .row:first-child{position:absolute;top:clamp(28px,5vh,48px);left:var(--g);right:var(--g)}
.mn .cover .big{font-size:min(calc((100vw - 2 * var(--g)) / 7.4),15rem);line-height:.9;white-space:nowrap}
.mn .cover .row{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;flex-wrap:wrap}
.mn h2{font-size:clamp(2.8rem,7vw,6.6rem);margin-bottom:.35em}
.mn h3{font-size:clamp(1.6rem,2.4vw,2.3rem);margin-bottom:.4em}
.mn .lead{font:600 clamp(1.3rem,2.2vw,2rem)/1.2 var(--f);letter-spacing:-.025em;max-width:30ch;margin:0 0 1.2em}
.mn .duo{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px}
.mn .four{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.mn .card{border-radius:var(--r);background:var(--bg,var(--papel));color:var(--fg,var(--tinta));padding:clamp(22px,2.6vw,40px)}
.mn .card p:last-child{margin:0}
.mn .chap{display:flex;gap:16px;align-items:baseline;margin-bottom:2vh}
.mn .chap .mono{color:#7c7075}
.mn .lg{border-radius:var(--r);background:var(--bg);color:var(--fg);aspect-ratio:16/10;display:grid;place-items:center;position:relative;overflow:hidden}
.mn .lg .logo-w{font-size:clamp(2rem,4.6vw,4.6rem);position:relative}
.mn .lg img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.mn .lg .mono{position:absolute;left:18px;bottom:14px;opacity:.7}
.mn .mono-mark{width:min(60%,260px);aspect-ratio:1;position:relative;display:grid;place-items:center}
.mn .mono-mark svg{position:absolute;inset:0;width:100%;height:100%}
.mn .mono-mark b{position:relative;font:800 clamp(3rem,6vw,5.4rem)/1 var(--f);letter-spacing:-.01em;color:var(--fg2);padding-top:.08em}
.mn .sws{display:grid;grid-template-columns:repeat(9,minmax(0,1fr));gap:10px}
.mn .sws div{border-radius:20px;background:var(--c);color:var(--i);aspect-ratio:1/1.5;padding:14px;display:flex;flex-direction:column;justify-content:flex-end}
.mn .sws b{font:800 1.3rem/1 var(--f);letter-spacing:-.04em;text-transform:lowercase}.mn .sws span{font:500 .66rem/1.35 var(--m);letter-spacing:.05em;text-transform:uppercase}
.mn .pairs{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px;margin-top:12px}
.mn .pairs div{border-radius:20px;background:var(--a);color:var(--b);aspect-ratio:4/3;display:grid;place-items:center;font:800 clamp(1.6rem,2.6vw,2.6rem)/1 var(--f);letter-spacing:-.05em}
.mn .fans{display:grid;grid-template-columns:repeat(7,minmax(0,1fr));gap:10px}
.mn .fans div{border-radius:20px;background:var(--bg);aspect-ratio:3/4;display:flex;flex-direction:column;align-items:center;justify-content:space-between;padding:14px 8px 12px;color:var(--fg)}
.mn .fans .fl{width:62%;aspect-ratio:1;margin-top:10%}.mn .fans .fl svg{width:100%;height:100%;display:block}
.mn .real{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;margin-bottom:12px}.mn .real img,.mn .real video{width:100%;aspect-ratio:4/3;object-fit:cover;border-radius:var(--r);display:block}
.mn .rules.r4{grid-template-columns:repeat(4,minmax(0,1fr))}.mn .fans b{font:800 1.15rem/1 var(--f);letter-spacing:-.04em;text-transform:lowercase}
.mn .type .spec{border-radius:var(--r);background:var(--papel);padding:clamp(22px,3vw,44px);margin-bottom:12px}
.mn .type .aa{font:800 clamp(5rem,14vw,13rem)/.8 var(--f);letter-spacing:-.06em}
.mn .type .mm{font:500 clamp(1.4rem,3vw,2.6rem)/1.2 var(--m);letter-spacing:.04em;text-transform:uppercase}
.mn .tone .t1{background:var(--mostaza);color:var(--tinta)}
.mn .tone .t1 p{font:800 clamp(1.6rem,3.2vw,3rem)/1.04 var(--f);letter-spacing:-.035em}
.mn .tone .t2{background:var(--tinta);color:var(--crema)}
.mn .tone .t2 p{font:600 clamp(1.4rem,2.4vw,2.2rem)/1.15 var(--f);letter-spacing:-.025em}
.mn .tone .t3{background:#FF0F6C;color:var(--tinta);text-align:right}
.mn .tone .t3 p{font:500 clamp(1.05rem,1.7vw,1.6rem)/1.55 var(--m);letter-spacing:.06em;text-transform:uppercase}
.mn .rules{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px}
.mn .rules div{border-radius:20px;box-shadow:inset 0 0 0 2px var(--tinta);padding:22px}
.mn .rules b{display:block;font:800 1.4rem/1 var(--f);letter-spacing:-.03em;margin-bottom:.4em;text-transform:lowercase}
.mn .say{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin-top:12px}
.mn .say div{border-radius:20px;padding:22px;background:var(--papel)}.mn .say li{margin:.45em 0}
.mn .stick{background:var(--tinta);border-radius:var(--r);padding:clamp(28px,5vw,70px);display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:clamp(18px,3vw,44px);align-items:center;justify-items:center}
.mn .pin{position:relative;width:100%;max-width:220px;aspect-ratio:1;display:grid;place-items:center}
.mn .pin svg{position:absolute;inset:0;width:100%;height:100%;filter:drop-shadow(0 0 0 transparent)}
.mn .pin b{position:relative;font:800 clamp(1.5rem,3vw,2.6rem)/.86 var(--f);letter-spacing:-.05em;text-align:center;color:var(--t)}
.mn .pin.c{border-radius:50%;background:var(--bgp);box-shadow:inset 0 0 0 6px #cfcfcf}
.mn .pin.tag{aspect-ratio:3/1;max-width:none;grid-column:span 2;border-radius:24px;background:var(--mostaza);box-shadow:0 0 0 7px var(--crema)}
.mn .pin.tag .logo-w{font-size:clamp(1.8rem,4vw,3.6rem);color:var(--tinta)}
.mn .arrow{width:70%;max-width:150px;color:var(--chicle)}
.mn .posters{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.mn .poster{border-radius:14px;background:var(--bg);color:var(--fg);aspect-ratio:3/4;position:relative;overflow:hidden;padding:clamp(16px,1.8vw,26px);display:flex;flex-direction:column;justify-content:space-between}
.mn .poster .top{display:flex;justify-content:space-between;align-items:flex-start}.mn .poster .top .logo-w{font-size:clamp(.8rem,1vw,1rem)}
.mn .poster h4{margin:0;font:800 clamp(1.8rem,3vw,3rem)/.86 var(--f);letter-spacing:-.05em;text-transform:lowercase}
.mn .poster img{position:absolute;right:-6%;bottom:-4%;height:62%;width:auto}
.mn .poster .band{position:absolute;left:0;right:0;top:0;height:16%;background:var(--band)}
.mn .poster .top{position:relative}
.mn .photo{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:12px}
.mn .photo figure{margin:0;border-radius:var(--r);overflow:hidden;background:var(--bg)}.mn .photo img,.mn .photo video{width:100%;aspect-ratio:1;object-fit:cover}
.mn .photo figcaption{padding:12px 16px 16px;font-size:.95rem;color:var(--fg)}
.mn .toc{display:flex;flex-wrap:wrap;gap:8px;margin-top:2vh}.mn .toc a{text-decoration:none;border-radius:99px;box-shadow:inset 0 0 0 2px var(--tinta);padding:.45em 1em;font-weight:600}
.mn .note{font:500 .72rem/1.5 var(--m);letter-spacing:.05em;text-transform:uppercase;color:#7c7075;margin-top:14px}
@media (max-width:900px){
  .mn .duo,.mn .rules,.mn .say{grid-template-columns:1fr}
  .mn .rules.r4,.mn .real{grid-template-columns:1fr}
  .mn .four,.mn .posters,.mn .photo,.mn .pairs{grid-template-columns:1fr 1fr}
  .mn .sws{grid-template-columns:repeat(3,minmax(0,1fr))}
  .mn .fans{grid-template-columns:repeat(4,minmax(0,1fr))}
  .mn .stick{grid-template-columns:1fr 1fr}
}
</style>"""


def arrow(rot=0):
    return (f'<svg class="arrow" viewBox="0 0 100 100" style="transform:rotate({rot}deg)" aria-hidden="true"><path d="M50 8 L50 70 M22 46 L50 80 L78 46" fill="none" stroke="currentColor" '
            'stroke-width="17" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def pin(text, bg, ink):
    return f'<div class="pin" style="--t:{ink}">{flor("", bg)}<b>{text}</b></div>'


def page():
    toc = ''.join(f'<a href="#{a}">{t}</a>' for a, t in [('idea', 'La idea'), ('nombre', 'El nombre'), ('logo', 'Logo'), ('color', 'Color'), ('tipo', 'Tipografía'),
                                                          ('grafica', 'Gráfica'), ('tono', 'Tono de voz'), ('foto', 'Foto y video'), ('brisa', 'Cosita Nº 1'), ('web', 'La tienda')])
    cover = (f'<section class="cover"><div class="row"><span class="mono">Brand Machine · marca #3</span><span class="mono">Manual de marca v001 · diciembre 2026</span></div>'
             f'<div class="big">{LOGO}</div><div class="row"><p class="lead" style="margin:0">Objetos lindos para la casa y el escritorio, traídos de a tandas y con nombre propio.</p>'
             f'<div class="toc">{toc}</div></div></section>')
    idea = (f'<section id="idea"><div class="chap"><span class="mono">01</span><h2>la idea</h2></div><p class="lead">Objetos nuevos con alma vieja: forma de antes, tecnología de ahora, '
            f'colores que dan ganas.</p><div class="four">'
            + ''.join(f'<div class="card" style="--bg:{bg};--fg:{fg}"><h3>{t}</h3><p>{d}</p></div>' for t, d, bg, fg in [
                ('qué es', 'Un bazar de cositas de diseño que alegran el escritorio, la mesa de luz y la casa. Arranca con un ventilador y va sumando objetos.', 'var(--chicle)', 'var(--tinta)'),
                ('para quién', 'Gente de 20 a 40 que arma su espacio con cariño, regala cosas lindas y sube la foto de su escritorio.', 'var(--pileta)', 'var(--tinta)'),
                ('cuánto', 'Un pequeño lujo: lo que pagás por darte un gusto o por un regalo que no hay que pensar mucho. El Brisa sale ' + money(PRICE) + '.', 'var(--pasto)', 'var(--crema)'),
                ('cómo', 'De a tandas: cada objeto en varios colores, en cantidades chicas, por avión. Cuando una tanda se termina, llega la próxima cosita.', 'var(--uva)', 'var(--crema)')])
            + '</div><div class="duo" style="margin-top:12px"><div class="card"><h3>al lado de INU</h3><p>INU by ikon habla de perros, paseos y barrio, con emoción. '
              'Cositas Lindas habla de la casa y de los gustos chiquitos, con humor tierno. Comparten la forma de trabajar de Brand Machine (producto importado, marca propia, tienda cuidada) y nada más: '
              'otros colores, otra voz, otro público.</p></div><div class="card"><h3>la promesa</h3><p>Cada cosita es linda de mirar, útil de verdad y fácil de regalar. Si no cumple las tres, no entra.</p></div></div></section>')
    nombre = ('<section id="nombre" style="background:var(--papel)"><div class="chap"><span class="mono">02</span><h2>el nombre</h2></div><div class="duo"><div>'
              '<p class="lead">Cositas Lindas Co. dice exactamente lo que vende, en el idioma de todos los días.</p></div><div><p>"Cositas" es cariñoso y chiquito, como los objetos. "Lindas" es la vara: si no es linda, no la traemos. '
              '"Co." le da aire de marca, de compañía, de cosa con oficio, y deja que el nombre crezca más allá del ventilador.</p>'
              '<p>Se escribe siempre así, con mayúsculas y punto: <b>Cositas Lindas Co.</b> En el logo, en los textos y en las redes. De forma corta, entre nosotros: "Cositas".</p>'
              '<p class="note">Falta confirmar disponibilidad de marca en el INPI, dominio e usuario de Instagram.</p></div></div></section>')
    lgs = ''.join(f'<div class="lg" style="--bg:{bg};--fg:{fg}">{LOGO}<span class="mono">{t}</span></div>' for bg, fg, t in
                  [('var(--crema)', 'var(--tinta)', 'Sobre crema'), ('var(--tinta)', 'var(--crema)', 'Sobre tinta'), ('var(--mostaza)', 'var(--tinta)', 'Sobre mostaza'), ('var(--chicle)', 'var(--tinta)', 'Sobre chicle')])
    logo = (f'<section id="logo"><div class="chap"><span class="mono">03</span><h2>logo</h2></div><p class="lead">Cositas Lindas Co., con mayúsculas, en una sola línea y sin adornos: ni subrayado, ni sombra, ni contorno. '
            f'La gracia la ponen el color de fondo y la flor que la acompaña.</p><div class="duo">{lgs}'
            f'<div class="lg" style="--bg:#333;--fg:var(--crema)"><img src="media/clips/keys.jpg" alt="" style="filter:brightness(.72)">{LOGO}<span class="mono" style="color:var(--crema)">Sobre foto, oscurecida pareja</span></div>'
            f'<div class="lg" style="--bg:var(--uva);--fg:var(--crema)"><div class="mono-mark" style="--fg2:var(--tinta)">{flor("", "var(--mostaza)")}<b>CL</b></div><span class="mono">El monograma: CL en la flor</span></div></div>'
            '<div class="rules" style="margin-top:12px"><div><b>aire</b>Alrededor del logo, como mínimo el alto de la "c". En la web, nunca más chico que 18 px de alto de letra.</div>'
            '<div><b>colores</b>Tinta sobre colores claros, crema sobre tinta, uva y pasto. Nunca blanco puro, nunca con sombra ni brillo.</div>'
            '<div><b>no tocar</b>No se estira, no se inclina, no se cambia de tipografía, no se subraya ninguna palabra ni se parte en dos líneas.</div></div></section>')
    sws = ''.join(f'<div style="--c:{h};--i:{"var(--crema)" if n in ("Tinta", "Uva", "Pasto") else "var(--tinta)"}"><b>{n}</b><span>{h}<br>{d}</span></div>' for n, h, d in PAL)
    pairs = ''.join(f'<div style="--a:{a};--b:{b}">{t}</div>' for a, b, t in [('var(--uva)', 'var(--mostaza)', 'uva + mostaza'), ('var(--pasto)', 'var(--chicle)', 'pasto + chicle'),
                                                                                ('var(--pileta)', 'var(--chicle)', 'pileta + chicle'), ('var(--mandarina)', 'var(--tinta)', 'mandarina + tinta')])
    color = (f'<section id="color" style="background:var(--papel)"><div class="chap"><span class="mono">04</span><h2>color</h2></div><p class="lead">Colorinche, plano y parejo. '
             f'Bloques de color lleno con esquinas redondeadas, sin degradés ni sombras.</p><div class="sws">{sws}</div>'
             f'<h3 style="margin-top:6vh">pares que funcionan</h3><p style="max-width:60ch">Dos colores fuertes que se pelean un poco y quedan bien juntos. Un bloque nunca va al lado de otro del mismo color.</p><div class="pairs">{pairs}</div></section>')
    typ = ('<section id="tipo" class="type"><div class="chap"><span class="mono">05</span><h2>tipografía</h2></div>'
           '<div class="duo"><div class="spec"><div class="aa">Aa</div><h3 style="margin-top:.6em">league spartan</h3><p>Nuestra Futura: geométrica, redonda y con peso. Títulos en 800, en minúscula y apretados '
           '(interletrado −4,5%, interlineado 0,9). Textos en 400 y 500.</p><p class="note">Google Fonts, libre. Si se compra Futura PT, la reemplaza sin cambiar nada más.</p></div>'
           '<div class="spec"><div class="mm">dm mono<br>para las<br>etiquetas</div><p style="margin-top:1.4em">Solo para cosas chiquitas: precios de ejemplo, números de tanda, notas al pie, la barra de avisos. Siempre en mayúscula y con aire entre letras.</p></div></div>'
           '<div class="spec"><p style="font:800 clamp(2.4rem,6vw,5.6rem)/.9 var(--f);letter-spacing:-.05em;margin:0">viento a favor</p>'
           '<p style="font:500 1.3rem/1.4 var(--f);max-width:40ch;margin:.8em 0">El ventilador retro sin cable: se carga como el celu y viene en siete colores.</p><span class="mono">Primera tanda · siete colores</span></div></section>')
    stick = (f'<div class="stick">{pin("tranqui", "var(--pileta)", "var(--uva)")}<div class="pin c" style="--bgp:var(--durazno)"><b style="color:var(--pasto)">cl</b></div>'
             f'{pin("qué<br>lindo", "var(--mostaza)", "var(--chicle)")}<div style="display:grid;place-items:center;width:100%">{arrow(0)}</div>'
             f'<div class="pin tag">{LOGO}</div>{pin("aire<br>lindo", "var(--pasto)", "var(--crema)")}<div class="pin c" style="--bgp:var(--chicle)"><b style="color:var(--mostaza)">co.</b></div></div>')
    posters = ''.join(f'<div class="poster" style="--bg:{bg};--fg:{fg};--band:{band}"><div class="band"></div><div class="top">{LOGO}<span class="mono">{n}</span></div><h4>{t}</h4>'
                      f'<img src="media/fan/fan-34-{c}.webp" alt=""></div>' for bg, fg, band, n, t, c in
                      [('var(--pileta)', 'var(--tinta)', 'var(--chicle)', 'Nº 1', 'viento<br>a favor', 'manteca'), ('var(--mostaza)', 'var(--tinta)', 'var(--uva)', 'Siesta', 'dormite,<br>yo te<br>aviso', 'chicle'),
                       ('var(--pasto)', 'var(--crema)', 'var(--mostaza)', 'Regalo', 'un regalo<br>que da<br>aire', 'lavanda'), ('var(--uva)', 'var(--crema)', 'var(--pileta)', 'Club', 'sin cable,<br>con onda', 'mandarina')])
    graf = (f'<section id="grafica"><div class="chap"><span class="mono">06</span><h2>gráfica</h2></div><p class="lead">La flor de cinco pétalos, las flechas gordas y las chapitas. '
            f'Todo lleno de color, como stickers pegados en la tapa de una compu.</p>{stick}'
            f'<h3 style="margin-top:7vh">afiches y posteos</h3><p style="max-width:62ch">Una franja de color arriba con el logo chico, el título grande en minúscula y el producto entrando por la esquina, '
            f'sobre un color que le pelea un poco. Acá sí vale el recorte coloreado: es gráfica, no la foto con la que se vende.</p><div class="posters">{posters}</div></section>')
    tone = ('<section id="tono" class="tone" style="background:var(--papel)"><div class="chap"><span class="mono">07</span><h2>tono de voz</h2></div>'
            '<p class="lead">Tierna, un poco poética y bien de acá. Habla como una amiga que tiene buen ojo: te muestra una cosita y te dice por qué te va a cambiar la tarde.</p>'
            '<div class="card t1" style="margin-bottom:12px"><p>Lindo es una manera de mirar la casa. Una tarde de calor con el escritorio ordenado, el ventilador girando despacito y la ventana abierta. '
            'Que cada cosa que tocás todos los días te haga un poquito más feliz. Llenemos la casa de cositas que valgan la pena.</p></div>'
            '<div class="duo"><div class="card t2"><p>Regalar es el arte de mirar al otro y adivinar qué lo haría sonreír un martes cualquiera. Por eso traemos cositas que se regalan solas.</p></div>'
            '<div class="card t3"><p>Somos las que buscan cositas.<br><br>Recorremos fábricas y catálogos del mundo para traer de a poco lo más lindo.<br><br>Tandas chiquitas, colores grandes, '
            'cariño en cada caja.</p></div></div>'
            '<div class="rules" style="margin-top:12px"><div><b>tierna</b>Diminutivos con medida: cosita, tarjetita, nuevito. Uno por frase, como mucho.</div>'
            '<div><b>concreta</b>Cada frase linda paga con algo real: el timer, la batería, el color, el envío.</div><div><b>de acá</b>Voseo, palabras de todos los días, humor suave. Nada de "elevá tu espacio".</div></div>'
            '<div class="say"><div><b>Así sí</b><ul><li>Viento a favor.</li><li>Dormite, yo te aviso.</li><li>Un regalo que da aire.</li><li>Se carga como el celu.</li></ul></div>'
            '<div><b>Así no</b><ul><li>El ventilador definitivo para tu lifestyle.</li><li>Tecnología de última generación.</li><li>Elevá tu espacio de trabajo.</li><li>¡¡Ofertón imperdible!!</li></ul></div></div></section>')
    foto = ('<section id="foto"><div class="chap"><span class="mono">08</span><h2>foto y video</h2></div><p class="lead">Donde se vende, el producto se muestra con foto y video reales: lo que ves es lo que llega. '
            'Fotos limpias del objeto y clips cortos de manos usándolo: apretar las teclas, inclinarlo, sacar la rejilla.</p><div class="photo">'
            '<figure style="--bg:var(--uva);--fg:var(--crema)"><img src="media/fotos/blanco.jpg" alt="Ventilador Brisa, foto del producto"><figcaption>La foto de producto: el objeto real, entero y nítido.</figcaption></figure>'
            '<figure style="--bg:var(--mandarina)"><video src="media/clips/press.mp4" poster="media/clips/press.jpg" muted loop playsinline autoplay></video><figcaption>Manos y detalles, en loop.</figcaption></figure>'
            '<figure style="--bg:var(--pileta)"><video src="media/clips/sleep.mp4" poster="media/clips/sleep.jpg" muted loop playsinline autoplay></video><figcaption>El objeto en su lugar de la casa.</figcaption></figure>'
            '<figure style="--bg:var(--chicle)"><img src="media/fotos/caja.jpg" alt="Ventilador Brisa con su caja"><figcaption>Con su caja, para regalo y para el carrito.</figcaption></figure></div>'
            '<div class="rules r4" style="margin-top:12px"><div><b>de dónde salen</b>Hoy: las fotos y el video del proveedor, recortados para que no quede ningún texto en chino ni en inglés.</div>'
            '<div><b>lo que falta</b>Una sesión propia con los siete colores reales sobre fondos de la paleta, o un PNG limpio del proveedor. Hasta entonces la tienda muestra el modelo nube.</div><div><b>recortes teñidos</b>Solo en gráfica (afiches, stickers, posteos). Nunca como foto de producto en la tienda ni en un aviso de venta.</div>'
            '<div><b>nunca</b>Fondos con degradé, sombras falsas, textos de la fábrica, fotos de stock genéricas.</div></div></section>')
    fans = ''.join(f'<div style="--bg:{s};--fg:var(--tinta)"><span class="fl">{flor("", b)}</span><b>{n.lower()}</b></div>' for i, n, s, b, fg in COLORS)
    brisa = (f'<section id="brisa" style="background:var(--papel)"><div class="chap"><span class="mono">09</span><h2>cosita nº 1:<br>el brisa</h2></div>'
             f'<p class="lead">El ventilador retro sin cable, modelo F17 del proveedor, rebautizado. Siete colores con nombre de verano, cada uno con su color de fondo.</p>'
             f'<div class="real"><img src="media/fotos/blanco.jpg" alt="Ventilador Brisa, foto del producto"><video src="media/clips/tilt.mp4" poster="media/clips/tilt.jpg" muted loop playsinline autoplay></video></div>'
             f'<div class="fans">{fans}</div>'
             f'<div class="four" style="margin-top:12px">'
             + ''.join(f'<div class="card"><h3>{a}</h3><p>{b}</p></div>' for a, b in [('precio', f'{money(PRICE)} · 10% off por transferencia · 3 cuotas sin interés · 2 unidades con 15% off.'),
                                                                                      ('proveedor', 'Shenzhen Smarti-Tech (Alibaba), 7 años, 4,5/5. Precio de fábrica cerca de ARS 13.400 la unidad.'),
                                                                                      ('colores', 'El proveedor lo publica en blanco. Antes de pedir hay que confirmar los otros seis colores y el mínimo por color.'),
                                                                                      ('traerlo', 'Por avión, de a tandas chicas: liviano, chico y se ve caro. Falta la cuenta del costo puesto en Argentina.')])
             + '</div></section>')
    web = ('<section id="web" style="background:var(--tinta);color:var(--crema);text-align:center"><span class="mono" style="color:var(--mostaza)">10 · La tienda</span>'
           '<h2 style="margin:.3em 0 .3em">la tienda<br>de lanzamiento</h2><p style="max-width:46ch;margin:0 auto 1.6em;font-size:1.15rem">Una tienda de un solo producto, armada para vender: el Brisa en el tercer bloque, '
           'colores, detalles en video, regalo, reseñas, preguntas, Club Cosita y carrito con descuentos.</p>'
           '<a class="btn light" href="web-v001.html">Abrir la tienda</a></section>')
    return (head('Cositas Lindas Co. · Manual de marca v001', 'Manual de marca de Cositas Lindas Co.: idea, nombre, logo, color, tipografía, gráfica, tono de voz y el primer producto.').replace('</head>', CSS + '</head>')
            + '<main class="mn">' + cover + idea + nombre + logo + color + typ + graf + tone + foto + brisa + web + '</main>\n'
            + '<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')
