"""Cositas Lindas Co. · proximos-productos-v002.html: why we bring these five products, written for the partner.
Plain reasons on the page; the numbers and sources open in a pop-up per product. Inside the shop (same header and footer).
Research of 2026-12-02 (agents + supplier catalog). Mercado Libre needs a signed-in account to show 'vendidos', so ML
figures come from search-engine snippets and price trackers; FOB and margins are estimates until Yunmai quotes."""
from build_site import head, ann, header, foot, money, esc, V
from catalog import BY_ID

# id, photo, the reason in plain words, three verdict chips, numbers (label, value), sources (text, url)
WHY = [
    ('brisita', 'media/productos/brisita-beige.jpg',
     'Es el tipo de ventilador que más se vende en el mundo. En Mercado Libre hay muchos, pero genéricos y feos. El nuestro es lindo, barato y entra en la cartera: es la puerta de entrada a la marca.',
     [('Afuera', 'vende muchísimo', 'g'), ('En ML', 'mucho, todo genérico', 'y'), ('Riesgo', 'bajo', 'g')],
     [('Francfranc Frè (Japón)', 'más de 8 millones vendidos desde 2018'), ('JISULIFE en Amazon', '+20.000 comprados en un mes, nº 1 de su categoría'),
      ('Precio en ML Argentina', '$12.000 a $25.000'), ('Nuestro precio', '$19.900'), ('Costo puesto (estimado)', '$6.000 a $12.000 (FOB USD 2–4 × 2)'),
      ('Proveedor', 'ya hablamos con Yunmai: lo puede mandar')],
     [('PR Times, 16/07/2026: Francfranc Frè', 'https://prtimes.jp/main/html/rd/p/000000501.000021410.html'),
      ('Baker City Herald, 27/04/2024: JISULIFE en Amazon', 'https://bakercityherald.com/2024/04/27/amazons-bestselling-portable-fan-with-40000-perfect-ratings-is-on-sale-for-only-14-just-in-time-for-summer'),
      ('ML: ventilador de mano recargable', 'https://listado.mercadolibre.com.ar/ventilador-de-mano-recargable')]),
    ('cuellito', 'media/productos/cuellito-blanco.jpg',
     'Manos libres para el colectivo, el subte o la fila del banco. Afuera es un boom en cada ola de calor. En Mercado Libre hay, pero ninguno con diseño: el nuestro viene en beige y verde, como el Brisa.',
     [('Afuera', 'vende mucho', 'g'), ('En ML', 'hay, sin diseño', 'y'), ('Riesgo', 'que enfríe poco', 'y')],
     [('Thanko (Japón)', '1,4 millones de ventiladores de cuello vendidos'), ('John Lewis (Reino Unido)', 'triplicó las ventas en la ola de calor de 2026'),
      ('JISULIFE de cuello', 'nº 1 de ventiladores personales en Amazon, +10.000 reseñas de 5★'), ('Precio en ML Argentina', '$19.000 a $35.000'),
      ('Nuestro precio', '$29.900'), ('Costo puesto (estimado)', '$12.000 a $23.000 (FOB USD 4–8 × 2)'), ('Ojo', 'pedir muestra y medir el frío antes de prometerlo')],
     [('Oricon 2026: Thanko Neck Cooler', 'https://www.oricon.co.jp/pressrelease/3037203/'),
      ('BritBrief, 08/07/2026: mini fans en Reino Unido', 'https://britbrief.co.uk/environment/pollution/britons-to-buy-8m-mini-fans-this-year-half-to-landfill.html'),
      ('ML: ventiladores de cuello', 'https://listado.mercadolibre.com.ar/ventiladores-de-cuello')]),
    ('brisa', 'media/fotos/color-beige.jpg',
     'Ya es el producto estrella. En Mercado Libre no encontramos ningún ventilador retro y pastel recargable: no competimos por precio, competimos por lindo. Afuera es un nicho de diseño con marcas que lo venden caro.',
     [('Afuera', 'nicho de diseño', 'y'), ('En ML', 'no hay nada igual', 'g'), ('Margen', 'el más alto', 'g')],
     [('Vornado VFAN Mini', 'se vende en Target, Best Buy y Walmart; elegido "mejor retro" por Popular Science'),
      ('Japón', 'la categoría "retro de mesa" tiene rankings propios en 2025 y 2026'), ('En ML Argentina', 'no apareció ningún retro recargable de diseño'),
      ('Nuestro precio', '$44.900'), ('Costo puesto (estimado)', '~$16.000'), ('Ojo', 'confirmar el modelo final (YMF-052) y su ficha técnica')],
     [('Popular Science: ventiladores chicos', 'https://www.popsci.com/story/shop/small-cool-fans/'),
      ('Ranking japonés de ventiladores retro de mesa', 'https://kurashi.biglobe.ne.jp/item_fan/keyword_retro/keyword_tabletop/')]),
    ('pinzita', 'media/productos/pinzita-trio.jpg',
     'Se engancha al cochecito, al paraguas o al monitor. Le habla a las mamás (Día de la Madre cae justo cuando arranca el calor). En Mercado Libre casi no aparecen de este tipo con buena pinta.',
     [('Afuera', 'vende bien', 'g'), ('En ML', 'casi no hay', 'g'), ('Riesgo', 'fotos flojas', 'y')],
     [('Gaiatop (Amazon)', 'unas 17.000 reseñas con 4,5★'), ('Walmart', 'varias marcas con la etiqueta "Best seller", de USD 12 a 35'),
      ('Precio en ML Argentina', 'estimado $20.000 a $45.000 (pocos de gama media)'), ('Nuestro precio', '$29.900'),
      ('Costo puesto (estimado)', '$9.000 a $15.000 (FOB USD 3–5 × 2)'), ('Ojo', 'pedir solo blanco y verde hielo, y fotos en alta al proveedor')],
     [('Walmart: ventilador clip para cochecito', 'https://www.walmart.com/ip/16756818036'),
      ('Desertcart (copia de Amazon): Gaiatop', 'https://www.desertcart.lk/products/512676605')]),
    ('llaverito', 'media/productos/llaverito-rosa.jpg',
     'No lo traemos para ganar con él: es el "sumalo al carrito" de $9.900. Sube el ticket, sirve de regalo con la compra y llena el combo de 3. En Mercado Libre los de llavero venden de a cientos.',
     [('Afuera', 'va con la moda de llaveros', 'y'), ('En ML', 'vende de a cientos', 'g'), ('Riesgo', 'Temu y Shein', 'y')],
     [('Mercado Libre Argentina', 'llaveros ventilador a ~$14.000 con +500 vendidos'), ('Precio en ML Argentina', '$4.600 a $14.000'),
      ('Nuestro precio', '$9.900, o de regalo llevando 2 Brisas'), ('Costo puesto (estimado)', '$3.000 a $6.000 (FOB USD 1–2 × 2)'),
      ('Ojo', 'no se vende solo: va de agregado al carrito')],
     [('ML: mini ventilador portátil recargable', 'https://listado.mercadolibre.com.ar/mini-ventilador-portatil-recargable'),
      ('mejorescompras: precio de un mini ventilador en ML (nov. 2026)', 'https://mejorescompras.com.ar/precio/MLA42234896--mini-ventilador-usb-a-mano-recargable-portatil-soporte-color-rosa-dehuka')]),
]
WHY_AR = [('se corta la luz', 'Cada ola de calor corta la luz en el AMBA (más de 17 mil usuarios el 4/2/2026). Todo lo nuestro anda sin enchufe.', 'var(--mostaza)', 'var(--tinta)'),
          ('se vende de golpe', 'Cuando arranca una ola de calor, ML vende 70% más ventiladores que la semana anterior. Diciembre es el pico del año.', 'var(--chicle)', 'var(--tinta)'),
          ('no competimos con temu', 'Lo genérico llega barato por courier. Nosotros vendemos lo lindo: color, caja, marca y combos.', 'var(--pileta)', 'var(--tinta)'),
          ('todo por avión', 'El proveedor ya nos manda pruebas por avión. Probamos, sacamos fotos propias y pedimos solo lo que funciona: poca inversión y nada de esperar un barco.', 'var(--uva)', 'var(--crema)')]


# air freight: what each one weighs and how much space it takes (supplier catalog, July 2026). The airline charges the bigger of
# real weight and volume weight (cm x cm x cm / 5000). Box: +10 mm per side and +60 g (our estimate until Yunmai says).
# id, product mm (l, w, h), grams (None = not in the catalog), note
AIR = [('brisa', (73, 30, 146), 120, 'el catálogo repite el dato del Cuellito: confirmar'),
       ('cuellito', (73, 30, 146), 120, ''), ('pinzita', (80, 59, 117), 170, ''),
       ('brisita', (74, 27, 157), 95, ''), ('llaverito', (150, 80, 25), None, 'el catálogo no dice el peso: estimamos 70 g')]
PACK_G, PACK_MM, RATE, FX = 60, 10, 12, 1450
SAMPLES = {'brisa': 2, 'cuellito': 3, 'pinzita': 2, 'brisita': 2, 'llaverito': 4}  # one of each colour


def air_rows():
    out = []
    for pid, (l, w, h), g, note in AIR:
        real = (g or 70) + PACK_G
        vol = round((l + PACK_MM) * (w + PACK_MM) * (h + PACK_MM) / 1000 / 5000 * 1000)
        out.append(dict(id=pid, real=real, vol=vol, bill=max(real, vol), price=BY_ID[pid]['price'], note=note))
    return out


def air():
    rows = air_rows()
    def verdict(pc):
        return ('ideal', 'g') if pc <= 8 else ('bien', 'g') if pc <= 15 else ('solo de a poco', 'y')
    body = ''
    for r in rows:
        p = BY_ID[r['id']]; usd = r['bill'] / 1000 * RATE; pc = usd * FX / r['price'] * 100; v, c = verdict(pc)
        body += (f'<div class="ar-r" data-bill="{r["bill"]}" data-price="{r["price"]}"><div class="ar-p"><img src="{p["card"]}" alt="" loading="lazy"><b>{p["name"]}</b>'
                 f'<small>{money(r["price"])}</small></div>'
                 f'<div><small>pesa con caja</small>{r["real"]} g</div><div><small>ocupa (÷5000)</small>{r["vol"]} g</div><div><small>cobran</small><b>{r["bill"]} g</b></div>'
                 f'<div><small>envío x unidad</small><b class="a-usd">USD {usd:.2f}</b></div><div><small>del precio</small><b class="a-pc">{pc:.0f}%</b></div>'
                 f'<div><span class="vc {c} a-v">{v}</span></div>'
                 + (f'<p class="ar-n">{r["note"]}</p>' if r['note'] else '') + '</div>')
    kg = sum(r['bill'] * SAMPLES[r['id']] for r in rows) / 1000; n = sum(SAMPLES.values())
    return (f'<section class="avion" id="avion"><div class="sh"><h2>la cuenta<br>del avión</h2><p>Es el primer paso: las pruebas y el primer pedido vienen por avión, y el avión cobra por kilo. '
            f'Conviene lo que pesa poco y se vende caro.</p></div>'
            f'<div class="eq"><div class="eq-l"><span class="mono">La cuenta</span>'
            f'<p class="f"><b>envío por unidad</b> = kilos que cobran × tarifa por kilo</p>'
            f'<p class="f"><b>kilos que cobran</b> = lo que más pese entre <i>lo que pesa con caja</i> y <i>lo que ocupa</i> (largo × ancho × alto en cm ÷ 5000)</p>'
            f'<p class="f"><b>costo puesto acá</b> = precio del proveedor + envío + impuestos de entrada</p>'
            f'<p class="eq-s">Por eso medimos <b>qué parte del precio de venta se come el envío</b>: cuanto más chica, mejor para traer por avión.</p></div>'
            f'<div class="eq-in"><label>Tarifa por kilo<span><b>USD</b><input type="number" id="a-rate" value="{RATE}" min="1" max="99" step="1" inputmode="numeric"></span></label>'
            f'<label>Dólar<span><b>$</b><input type="number" id="a-fx" value="{FX}" min="100" max="9999" step="10" inputmode="numeric"></span></label>'
            f'<small>Son ejemplos: cambialos cuando Yunmai pase la tarifa real.</small></div></div>'
            f'<div class="ar-t">{body}</div>'
            f'<div class="ar-s" data-kg="{kg:.3f}"><b>Las pruebas</b> (una de cada color, {n} unidades) pesan unos <b>{kg:.1f} kg</b>: '
            f'<b class="a-sm">USD {kg * RATE:.0f}</b> de envío. Poca plata: el número que importa es el del primer pedido.</div>'
            f'<p class="note">Pesos y medidas: catálogo de Yunmai (julio 2026). Caja: +1 cm por lado y +60 g, estimado. El llaverito no figura con peso. '
            f'Los impuestos de entrada y el precio del proveedor todavía no los tenemos.</p></section>\n')


# the partner's questions (2026-12-02): which ones hold a high mark-up ("costo ciego": the buyer can't find the same thing cheaper
# to compare), what's the most we could ask for the Brisa, and how we beat Temu. Cost = middle of the landed-cost estimate above.
# id, landed cost (ARS, estimate), blind cost? (label, colour), why
MARK = [('brisa', 16000, ('sí', 'g'), 'En ML no hay ninguno igual: nadie sabe cuánto cuesta.'),
        ('pinzita', 12000, ('a medias', 'y'), 'En ML casi no hay de este tipo con buena pinta.'),
        ('brisita', 9000, ('no', 'y'), 'Hay cientos parecidos en ML y en Temu: se compara fácil.'),
        ('llaverito', 4500, ('no', 'y'), 'Se compara fácil, pero no lo traemos para ganar: sube el ticket.'),
        ('cuellito', 17500, ('no', 'y'), 'En ML hay muchos de cuello de $19.000 a $35.000.')]
BRISA_TOP = 59900
LADDER = [('Ventilador de escritorio recargable genérico', '$12.000 a $27.000', 'ML Argentina y tiendas online'),
          ('"Ventilador retro de mesa" en ML', '~$39.000', 'una publicación en ML Argentina'),
          ('El Brisa hoy', '$44.900', 'nuestro precio'),
          ('Techo que proponemos', '$59.900', '3 cuotas de $19.967'),
          ('Vornado VFAN Mini (retro de marca, importado)', '$171.000 a $197.000', 'Frávega y Megatone, compra internacional')]
LADDER_SRC = [('ML: ventilador retro de mesa', 'https://listado.mercadolibre.com.ar/ventilador-retro-de-mesa'),
              ('ML: ventilador portátil recargable', 'https://listado.mercadolibre.com.ar/ventilador-portatil-recargable'),
              ('Frávega: Vornado VFAN Mini', 'https://www.fravega.com/p/ventilador-circulador-de-aire-vornado-vfan-mini-22929619/'),
              ('Megatone: Vornado', 'https://www.megatone.net/marca/vornado/')]
TEMU = [('garantía', '6 meses por falla y cambio gratis por 30 días si no te gusta el color.'),
        ('atención', 'Te contesta una persona por WhatsApp, antes y después de comprar.'),
        ('3 cuotas', 'Sin interés, y 10% off por transferencia. En pesos, sin sorpresas.'),
        ('llega ya', 'CABA en 24–48 h, el resto del país en 3 a 6 días. No en semanas.'),
        ('caja linda', 'Para regalar, con tarjetita escrita a mano. Temu llega en una bolsita.'),
        ('marca', 'Instagram, reseñas reales y una tienda que se ve linda: se confía más.')]


def markup():
    rows = ''
    for pid, cost, (cb, cc), why in MARK:
        p = BY_ID[pid]
        x = p['price'] / cost
        xs = str(round(x, 1)).replace('.', ',')
        hold = ('alto', 'g') if x >= 2.6 else ('medio', 'y') if x >= 2 else ('bajo', 'y')
        img = next(w[1] for w in WHY if w[0] == pid)
        rows += (f'<div class="mk-r"><div class="ar-p"><img src="{img}" alt="" loading="lazy"><b>{p["short"]}</b><small>{why}</small></div>'
                 f'<div><small>costo puesto</small>~{money(cost)}</div><div><small>precio</small>{money(p["price"])}</div>'
                 f'<div><small>mark-up</small><b class="mk-x">×{xs}</b></div><div class="mk-c">{chips([("costo ciego", cb, cc), ("aguanta", hold[0], hold[1])])}</div></div>')
    br = BY_ID['brisa']
    lad = ''.join(f'<li{" class=on" if "Techo" in a else " class=now" if "hoy" in a else ""}><b>{b}</b><span>{a}<small>{c}</small></span></li>' for a, b, c in LADDER)
    src = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in LADDER_SRC)
    temu = ''.join(f'<div><b>{a}</b>{b}</div>' for a, b in TEMU)
    return (f'<section class="mk" id="markup"><div class="sh"><h2>cuánto<br>le ganamos</h2><p>La idea del socio: elegir productos que aguanten un mark-up alto. '
            f'Funciona cuando el costo es "ciego": el cliente no encuentra lo mismo más barato para comparar. Mark-up = precio ÷ lo que nos cuesta puesto acá.</p></div>'
            f'<div class="mk-t">{rows}</div>'
            f'<p class="note">Costo puesto: el medio del estimado de cada producto (FOB × 2), hasta que Yunmai cotice. ×2,6 o más es alto; menos de ×2 es bajo.</p>'
            f'<div class="mk-top"><div><span class="mono">El Brisa · precio máximo</span><h3>hasta {money(BRISA_TOP)}</h3>'
            f'<p>Es el único con costo ciego: no hay uno igual en ML, y el retro de marca (Vornado) se vende a más de $170.000. Creemos que aguanta hasta {money(BRISA_TOP)} '
            f'(×{str(round(BRISA_TOP / 16000, 1)).replace(chr(46), chr(44))} sobre el costo), siempre que la tienda se vea de marca y tenga garantía y cuotas. Arriba de $60.000 se va del "regalo lindo" y cuesta más venderlo.</p>'
            f'<p>Cómo probarlo: salimos a $44.900 con la primera tanda; si se agota rápido, la segunda sale a $52.900 y después a $59.900.</p>'
            f'<button type="button" class="btn ghost" data-open="d-techo">Ver las fuentes</button></div><ol class="lad">{lad}</ol></div>'
            f'<dialog id="d-techo" aria-label="Fuentes del precio del Brisa"><div class="dh"><h3>el precio del Brisa: fuentes</h3><button type="button" class="x" aria-label="Cerrar">×</button></div>'
            f'<ul>{src}</ul><p class="note">Precios vistos el 2 de diciembre de 2026 en los listados que muestran los buscadores. Pueden cambiar.</p></dialog>'
            f'<div class="sh mk-sh"><h2>contra temu</h2><p>Temu siempre va a ser más barato. Le ganamos con lo que Temu no da:</p></div><div class="g mk-g">{temu}</div></section>\n')


def chips(cs):
    return ''.join(f'<span class="vc {c}"><small>{a}</small>{b}</span>' for a, b, c in cs)


def page():
    cards, dialogs = '', ''
    for k, (pid, img, why, cs, nums, srcs) in enumerate(WHY):
        p = BY_ID[pid]
        cards += (f'<article class="why" style="--bg:{p["bg"]};--fg:{p["fg"]}"><div class="ph"><img src="{img}" alt="{esc(p["name"].capitalize())}" loading="lazy"><span class="n">{k + 1}</span></div>'
                  f'<div class="tx"><span class="mono">{p["kind"]} · {money(p["price"])}</span><h3>{p["name"]}</h3><p>{why}</p><div class="vcs">{chips(cs)}</div>'
                  f'<div class="bt"><button type="button" class="btn" data-open="d-{pid}">Ver los números</button><a class="btn ghost" href="{p["page"]}">Ver en la tienda</a></div></div></article>')
        rows = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in nums)
        src = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in srcs)
        dialogs += (f'<dialog id="d-{pid}" aria-label="Números de {esc(p["name"])}"><div class="dh"><h3>{p["name"]}: los números</h3><button type="button" class="x" aria-label="Cerrar">×</button></div>'
                    f'<table class="tabl">{rows}</table><span class="mono">Fuentes</span><ul>{src}</ul>'
                    f'<p class="note">Precios de ML: listados que muestran los buscadores (ML pide cuenta para ver "vendidos"). FOB y costo: estimados hasta que el proveedor cotice.</p></dialog>')
    ar = ''.join(f'<div style="--bg:{bg};--fg:{fg}"><b>{t}</b>{d}</div>' for t, d, bg, fg in WHY_AR)
    main = (f'<section class="rtop"><span class="mono">Para el socio · 2 de diciembre de 2026</span><h1>por qué<br>estas cinco</h1>'
            f'<p class="lead">Elegimos cinco ventiladores sin cable del mismo proveedor (GZ Yunmai). Tres razones: afuera se venden por millones, en Mercado Libre Argentina '
            f'casi todo lo que hay es genérico, y con uno de $9.900 a uno de $44.900 armamos una tienda tipo bazar con combos.</p>'
            f'<div class="sum"><div><b>5</b>productos, todos del mismo proveedor</div><div><b>$9.900–44.900</b>precios de bazar lindo</div><div><b>por avión</b>el proveedor ya nos manda las primeras pruebas</div></div></section>\n'
            f'<section class="whys"><div class="sh"><h2>uno por uno</h2><p>Ordenados por cuánto creemos que van a vender. En cada uno, "Ver los números" abre los datos y las fuentes.</p></div>{cards}</section>\n'
            f'<section class="ar"><div class="sh"><h2>por qué<br>en argentina</h2><p>Lo que pasa acá con el calor y con Mercado Libre.</p></div><div class="g">{ar}</div></section>\n'
            + air() + markup() +
            f'<section class="mues"><div class="sh"><h2>cómo lo<br>probamos</h2><p>Sin gastar de más: ya estamos hablando con el proveedor y nos manda pruebas por avión.</p></div><ol>'
            f'<li><b>Pruebas por avión</b>En marcha: Yunmai nos manda pruebas por avión y estamos eligiendo cuáles. Lo ideal: una de cada una de las cinco. Las probamos y sacamos fotos y videos propios.</li>'
            f'<li><b>Publicamos</b>La tienda ya está armada con las cinco cositas. Medimos qué se vende en Instagram y ML antes de traer más.</li>'
            f'<li><b>Primer pedido</b>Por avión también, solo de lo que funcionó, en los colores que más se vendieron.</li>'
            f'<li><b>Lo que falta</b>Precio por unidad y mínimo de compra de Yunmai, la tarifa por kilo del avión (con eso se completa la cuenta de arriba), y mirar "Más vendidos" en ML con una cuenta.</li></ol>'
            f'<p class="note">El análisis completo, con lo que dejamos afuera, está en <a href="proximos-productos-v001.html">la primera versión de este informe</a>. La tienda con las cinco: <a href="index.html">la home de Cositas Lindas</a>.</p></section>\n')
    js = ('<script>(function(){document.querySelectorAll("[data-open]").forEach(function(b){b.addEventListener("click",function(){var d=document.getElementById(b.dataset.open);if(d.showModal)d.showModal();else d.setAttribute("open","");});});'
          'document.querySelectorAll("dialog").forEach(function(d){d.querySelector(".x").addEventListener("click",function(){d.close();});d.addEventListener("click",function(e){if(e.target===d)d.close();});});'
          'var R=document.getElementById("a-rate"),F=document.getElementById("a-fx");function calc(){var r=+R.value||0,f=+F.value||0;'
          'document.querySelectorAll(".ar-r").forEach(function(e){var u=e.dataset.bill/1000*r,pc=u*f/e.dataset.price*100,v=e.querySelector(".a-v");'
          'e.querySelector(".a-usd").textContent="USD "+u.toFixed(2);e.querySelector(".a-pc").textContent=Math.round(pc)+"%";'
          'v.textContent=pc<=8?"ideal":pc<=15?"bien":"solo de a poco";v.className="vc a-v "+(pc<=15?"g":"y");});'
          'var s=document.querySelector(".ar-s");s.querySelector(".a-sm").textContent="USD "+Math.round(s.dataset.kg*r);}'
          'if(R){R.addEventListener("input",calc);F.addEventListener("input",calc);}})();</script>')
    import json
    from catalog import js_products
    data = {'free': 50000, 'products': js_products()}
    return (head('Por qué estas cinco · Cositas Lindas Co.', 'Por qué Cositas Lindas Co. trae estos cinco productos: ventas afuera, Mercado Libre Argentina y números.', 'og/estudio.jpg?v=1', 'Por qué estas cinco: el estudio de mercado de Cositas Lindas Co.')
            + ann() + header() + '<main class="rp">\n' + main + dialogs + '</main>\n' + foot() +
            f'<script>window.CLC={json.dumps(data, ensure_ascii=False)}</script><script src="site/clc.js?v={V}"></script>{js}\n'
            '<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')
