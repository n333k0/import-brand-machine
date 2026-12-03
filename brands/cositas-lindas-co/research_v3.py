"""Cositas Lindas Co. · proximos-productos-v003.html: the big list. Which cute things to bring next (by air, from China), which
Mercado Libre Argentina lacks, how we score them, the ideal catalogue, customs, drops and pre-sales, and the 2027 calendar.
Research of 2026-12-03 (four research agents + search-engine snapshots of ML; ML asks for an account to show its search pages,
so 'vendidos' are not counted). FOB, weights and sizes are estimates until the supplier quotes. New file: it imports the shop
pieces from build_site and does not change them.  Run:  python3 research_v3.py"""
import json
from build_site import head, ann, header, foot, money, esc, V, write

RATE, FX, TAX = 12, 1450, 1.30   # USD per billable kg (consolidator, same as v002) · ARS per USD · duties + statistics fee + courier fee
TODAY = '3 de diciembre de 2026'
ML = 'https://listado.mercadolibre.com.ar/'
FAM = {'luz': ('luz', 'var(--mostaza)'), 'esc': ('escritorio', 'var(--pileta)'), 'pelo': ('pelo y cartera', 'var(--chicle)'),
       'casa': ('casa', 'var(--durazno)'), 'pel': ('peluches', 'var(--uva)'), 'viaje': ('viaje', 'var(--pasto)'),
       'tech': ('tech retro', 'var(--mandarina)'), 'coc': ('cocina', 'var(--papel)')}
MLV = {'hueco': ('hueco', 5, 'g'), 'espacio': ('espacio', 3.5, 'g'), 'saturado': ('saturado', 1, 'y')}
ST = {'ya': ('ya, por avión', 'var(--pasto)', 'var(--crema)'), 'agregado': ('agregado al carrito', 'var(--pileta)', 'var(--tinta)'),
      'drop': ('drop con preventa', 'var(--chicle)', 'var(--tinta)'), 'barco': ('preventa larga, por barco', 'var(--mostaza)', 'var(--tinta)'),
      'no': ('no lo traemos', 'var(--tinta)', 'var(--crema)')}

# id, name, family, FOB USD (lo, hi), grams, packed size cm (l, w, h), our price ARS, ML verdict, what ML has,
# abroad score 1-5, abroad evidence, risk score (5 = nothing to worry about), risk text, cute 1-5, status, why (plain words),
# sources [(text, url)]
P = [
    ('lava', 'lámpara de lava clásica', 'luz', (6, 12), 1800, (16, 16, 45), 89900, 'espacio',
     'Sí hay: de 41 cm a $66.000–135.000 y las originales importadas a más de $120.000.', 4, 'Clásico de regalo que vuelve cada tanto.',
     1, 'Casi 2 kg de vidrio con líquido: el avión la rechaza o la cobra aparte. Lleva un foco incandescente, prohibido en Argentina desde 2010.', 4, 'no',
     'Sí hay en Mercado Libre, aunque cuesta encontrarla. No la traemos: casi 2 kg de vidrio con líquido, el avión la rechaza y el foco que usa no se vende acá. Por eso casi nadie la trae.',
     [('ML: lámpara de lava', ML + 'lampara-de-lava'), ('Ley 26.473: prohíbe las lámparas incandescentes', 'https://www.argentina.gob.ar/normativa/nacional/ley-26473-149591/normas-modifican'),
      ('UPS: líquidos en vidrio, prohibidos por avión', 'https://www.ups.com/gb/en/support/shipping-support/shipping-special-care-regulated-items/prohibited-items')]),
    ('lavamini', 'lava mini pastel', 'luz', (4, 9), 500, (12, 12, 28), 39900, 'hueco',
     'Solo minis genéricas "volcánicas" o importadas, de $15.000 a $84.000. Ninguna pastel ni de marca.', 4, 'La mini de escritorio es la versión que más se regala.',
     2, 'Sigue siendo vidrio con líquido: solo por barco o por una línea especial.', 5, 'barco',
     'Este sí es el hueco: una lava chiquita en colores pastel no existe. Por avión sale cara y la pueden rechazar, así que va en preventa larga y viaja en barco.',
     [('ML: lámpara de lava', ML + 'lampara-de-lava'), ('mejorescompras: lámpara de lava de 34 cm en ML', 'https://mejorescompras.com.ar/precio/MLA3706397598--b-lampara-de-lava-de-34-cm-lampara-de-mesa-colores-b')]),
    ('hongovidrio', 'hongo de vidrio a rayas', 'luz', (8, 16), 800, (18, 18, 28), 59900, 'hueco',
     'Solo vidrio opal vintage u hongos de plástico, de $35.000 a $110.000. De vidrio de color o a rayas no apareció ninguno.', 4,
     'Lámparas hongo: insignia "best seller" en Walmart y se venden en H&M Home.', 2, 'Vidrio grande: frágil y ocupa mucho en el avión.', 5, 'barco',
     'Nadie lo tiene en Mercado Libre y es muy de Pinterest. Es grande y de vidrio: el avión cobra el lugar que ocupa, así que va por barco con preventa.',
     [('ML: lámpara hongo de vidrio', ML + 'lampara-hongo-vidrio'), ('Walmart: lámpara hongo recargable', 'https://www.walmart.com/ip/Arturesthome-Desk-Lamp-for-Cordless-Touch-Dimming-USB-Rechargeable-Led-Night-Light-Modern-Mushroom-Table-Lamp/2460125805')]),
    ('hongo', 'hongo recargable de plástico', 'luz', (4, 10), 350, (15, 15, 25), 34900, 'saturado',
     'Muchos y lindos: Qoop, Gorsh y genéricos de $12.000 a $40.000.', 4, 'Igual que el de vidrio: se vende muchísimo afuera.',
     3, 'Batería de litio adentro: viaja en la línea de baterías.', 4, 'no', 'Ya hay muchos y bien hechos en Mercado Libre, y ocupa mucho lugar en el avión.',
     [('ML: lámpara hongo LED', ML + 'lampara-hongo-led')]),
    ('medusa', 'lámpara de medusas', 'luz', (6, 12), 900, (15, 15, 33), 49900, 'hueco',
     'Solo importadas de Estados Unidos (Playlearn, Discovery), de $60.000 a $350.000.', 3, 'Juguete de luz para chicos y grandes.',
     3, 'Grande y liviana: el avión cobra el lugar, no el peso.', 4, 'barco',
     'Lo único que hay es importado y caro. Vale la pena, pero por barco: en avión el envío se come casi la mitad del precio.',
     [('ML: lámpara de medusas Playlearn', 'https://articulo.mercadolibre.com.ar/MLA-2149326694-lampara-de-medusas-iluminada-playlearn-acuario-cambiante-_JM')]),
    ('nube', 'lámpara nube de escritorio', 'luz', (4, 9), 300, (20, 10, 14), 29900, 'espacio',
     'Solo veladores infantiles a pila de ~$5.500 o colgantes carísimos. No hay "objeto nube" para el escritorio.', 3, 'Objeto de deco muy de Instagram.',
     3, 'Ocupa más de lo que pesa.', 5, 'barco', 'Hay espacio para una nube linda de escritorio. Por avión no conviene: es aire con forma.',
     [('ML: lámpara nube LED', ML + 'lampara-nube-led')]),
    ('sunset', 'lámpara atardecer', 'luz', (2.5, 6), 300, (10, 10, 28), 24900, 'saturado', 'Muchísimas, todas trípodes negros genéricos, de $9.500 a $45.000.',
     4, '296 millones de vistas en TikTok.', 4, '', 3, 'no', 'Ya la vende todo el mundo, barata y fea: no hay forma de cobrarla más cara.',
     [('ML: proyector atardecer', ML + 'lampara-proyector-atardecer'), ('Today: la lámpara atardecer de TikTok', 'https://www.today.com/shop/sunset-projection-lamps-t211085')]),
    ('flip', 'reloj flip pastel', 'esc', (5, 10), 300, (12, 9, 9), 39900, 'hueco',
     'O un flip mecánico de $189.000, o un despertador de $800. Ninguno pastel en el medio.', 3, 'Va con la moda de lo analógico y "sin pantalla".',
     4, 'A pila o USB, sin enchufe.', 5, 'ya', 'Chico, liviano y en el medio no hay nada: un reloj de los 70 en colores pastel a $39.900 es puro "lo quiero".',
     [('ML: reloj flip clock', ML + 'reloj-flip-clock'), ('Fortune: la Gen Z regala cosas analógicas', 'https://fortune.com/2026/09/16/gen-z-analog-gifts-christmas-holidays/')]),
    ('teclado', 'teclado máquina de escribir pastel', 'esc', (12, 20), 750, (36, 16, 5), 79900, 'espacio',
     'Pocos, casi todos negros (Redragon) o rosas importados. Crema y verde casi no hay.', 3, 'Teclas redondas: objeto de escritorio de Pinterest.',
     3, 'Batería de litio adentro.', 5, 'drop', 'Es el "Brisa" del escritorio: teclas de antes, colores nuestros. El margen es finito (cuesta caro afuera): solo como drop numerado, a $79.900.',
     [('ML: teclado tipo máquina de escribir rosa', 'https://articulo.mercadolibre.com.ar/MLA-1977998036-teclado-mecanico-camiysn-estilo-maquina-de-escribir-rosa-_JM')]),
    ('camara', 'mini cámara digital retro', 'tech', (10, 25), 150, (11, 8, 5), 59900, 'espacio',
     'Hay cámaras llavero y la Kodak Charmera, de $28.000 a $54.000, y chinas importadas desde $79.000.', 5,
     'Las cámaras viejas vuelven: Canon vendió unas 7 veces más PowerShot entre 2022 y 2025.', 3, 'Batería de litio adentro.', 4, 'drop',
     'Afuera es la moda más fuerte del año y pesa casi nada: el envío es mínimo. Ya hay algunas: la nuestra tiene que ser la más linda, con su caja.',
     [('ML: mini cámara digital', ML + 'mini-camara-digital'), ('NPR, 15/07/2026: vuelven las cámaras digitales viejas', 'https://www.npr.org/2026/07/15/nx-s1-5879158/old-school-digicams-are-everywhere-why')]),
    ('parlante', 'parlante retro pastel', 'tech', (3, 8), 220, (10, 10, 7), 29900, 'espacio',
     'Muchos "vintage" marrones (Noga, Nisuta) de $20.000 a $35.000. En pastel, casi nada.', 3, 'Clásico de regalo tech.',
     3, 'Batería de litio adentro.', 4, 'drop', 'El vintage marrón está lleno; el pastel no. Funciona como el hermano del Brisa para regalar.',
     [('ML: parlante retro bluetooth', ML + 'parlante-retro-bluetooth')]),
    ('impresora', 'mini impresora de stickers', 'esc', (6, 12), 250, (12, 10, 7), 29900, 'saturado', 'Muchas, hasta con forma de gatito, de $17.000 a $60.000.',
     5, 'Phomemo: "súper popular en TikTok".', 3, '', 5, 'no', 'Linda, pero ya está en todos lados con buenas fotos y precio bajo.',
     [('ML: mini impresora térmica gatito', 'https://articulo.mercadolibre.com.ar/MLA-1433742573-mini-impresora-termica-gatito-inalambrica-fotos-stickers-_JM')]),
    ('rulos', 'kit rulos sin calor en caja', 'pelo', (1, 2.5), 120, (18, 9, 4), 19900, 'espacio',
     'Genéricos de satén de $7.700 a $10.000, sin caja ni marca.', 5, 'La tendencia tiene más de 375 millones de vistas en TikTok.',
     5, 'Tela: nada que certificar.', 4, 'ya', 'Lo genérico ya está, pero nadie lo vende lindo y en caja de regalo. Liviano, sin certificados y de costo ciego si viene en kit.',
     [('ML: rulos sin calor satén', ML + 'rulos-sin-calor-saten'), ('WWD: rulos sin calor', 'https://tollbit.wwd.com/shop/shop-beauty/kitsch-heatless-curler-review-1236268300/')]),
    ('neceser', 'neceser acolchado', 'pelo', (1.5, 4), 130, (22, 14, 4), 24900, 'espacio', 'Pocos y sin "puffy" de verdad, de $7.500 a $100.000.',
     3, 'Acolchados: de las carteras más vistas de 2025 y 2026.', 5, 'Tela: nada que certificar.', 5, 'ya',
     'Casi no hay y es tela: se aplasta para viajar y no necesita papeles. En nuestros colores, es un regalo fácil.',
     [('ML: neceser vintage', ML + 'neceser-vintage')]),
    ('clips', 'pinzas de flor', 'pelo', (0.3, 1), 30, (9, 5, 5), 9900, 'saturado', 'Muchísimas, también lindas.', 5,
     'Unas 220.900 por mes en el top 50 de Amazon Estados Unidos.', 5, '', 5, 'agregado', 'No es un hueco, pero pesa 30 g: suma $9.900 al carrito y completa las cajas de regalo.',
     [('ML: claw clips', ML + 'claw-clips'), ('ASINsight: pinzas en Amazon, julio 2026', 'https://www.asinsight.com/market-analysis/US/claw-clips')]),
    ('charm', 'colgante de cartera con inicial', 'pelo', (0.8, 3), 30, (12, 6, 2), 12900, 'saturado', 'Muchos (Elisabeth & Co., chinos) de $6.400 a $22.000.', 5,
     'Las ventas de colgantes para cartera se multiplicaron por 12 en 2025.', 5, '', 5, 'agregado',
     'Lleno en ML, pero con inicial y nuestras cuentas ya no se compara. El agregado perfecto del Día del Amigo.',
     [('ML: charms para carteras', ML + 'charms-para-carteras'), ('JOOR: la moda de los colgantes de cartera', 'https://www.joor.com/insights/how-to-capitalize-on-fashions-bag-charm-trend')]),
    ('reloja', 'reloj de arena líquido', 'esc', (1, 3), 150, (10, 6, 6), 12900, 'espacio', 'Algunos con brillitos y corazones, sin marca.', 2,
     'Juguete de escritorio "para calmarse".', 4, 'Líquido sellado en plástico: preguntar al courier.', 4, 'agregado', 'Barato y mirable: un "sumalo al carrito" de escritorio.',
     [('ML: reloj de lava', ML + 'reloj-de-lava')]),
    ('incienso', 'cascada de humo de diseño', 'casa', (1.5, 4), 300, (11, 11, 12), 29900, 'espacio',
     'Muchas, pero todas con Buda, loto o Ganesha. Ninguna minimalista ni pastel.', 3, 'Deco de ritual en casa.',
     4, 'Cerámica: frágil, con buen embalaje viaja bien.', 5, 'drop', 'Un hueco de diseño clarísimo: todo lo que hay es místico. Una cascada pastel, simple, no existe.',
     [('ML: cascadas de humo de cerámica', ML + 'cascadas-de-humo-ceramica')]),
    ('espejo', 'espejito ondulado de mesa', 'casa', (2, 5), 350, (22, 16, 4), 29900, 'hueco',
     'En ML solo hay espejos ondulados de cuerpo entero (120 × 60 a 180 × 80 cm). De mesa, ninguno.', 4, 'Los espejos ondulados son de lo más buscado en deco.',
     4, 'De acrílico no se rompe y pesa menos.', 5, 'ya', 'El hueco más claro de todos: no hay ni uno chico. De acrílico es liviano, no se rompe y no necesita papeles.',
     [('ML: espejo ondulado', ML + 'espejo-ondulado'), ('Elite Daily: espejos ondulados en Etsy', 'https://www.elitedaily.com/lifestyle/home-decor-trends-2021-gen-z')]),
    ('alfombra', 'alfombra ajedrez pastel', 'casa', (5, 12), 1200, (40, 16, 16), 59900, 'hueco',
     'Solo de yute, de baño o con personajes con licencia. Tufting a cuadros pastel, ninguna.', 4, 'El "pastel danés" tiene 451 millones de vistas en TikTok.',
     4, 'Tela: nada que certificar, pero pesa y abulta.', 5, 'barco', 'Hueco total y muy de la estética que buscamos. Pesa 1,2 kg: va por barco con preventa larga.',
     [('ML: alfombra a cuadros', ML + 'alfombra-a-cuadros'), ('Stylist: el estilo pastel danés', 'https://stylist.co.uk/home/danish-pastel-interiors-trend/795686')]),
    ('peluche', 'peluchito de la casa (diseño propio)', 'pel', (2, 6), 150, (18, 12, 8), 34900, 'hueco',
     'Jellycat original a $100.000–144.000 y genéricos flojos ("costuras visibles"). En el medio, nada.', 5,
     'Jellycat vendió 43% más en 2025, y más del 20% de los peluches los compran adultos.', 3, 'Juguete: certificado EN 71 del proveedor + declaración jurada. Arancel 20%.', 5, 'drop',
     'El hueco con más plata: el peluche de diseño cuesta tres veces más y lo genérico es feo. Con un personaje nuestro, nadie puede comparar el precio.',
     [('ML: peluche Jellycat', 'https://www.mercadolibre.com.ar/peluche-jellycat-bashful-beige-bunny-tamano-mediano-12-pul/p/MLA2022014620'),
      ('NationalWorld: las ventas de Jellycat', 'https://www.nationalworld.com/business/consumer/jellycat-craze-adult-collectors-profits-240m-9253988'),
      ('Gobierno: juguetes, certificados extranjeros (Res. 313/2025)', 'https://www.eleco.com.ar/nacionales/el-gobierno-simplifico-tramites-para-importar-juguetes-anteojos-y-bicicletas')]),
    ('blind', 'caja sorpresa: serie propia de 6 + 1 secreta', 'pel', (1.5, 4), 90, (7, 7, 10), 14900, 'espacio',
     'Hay de carpinchos y de licencias, de $7.000 a $67.000. Ninguna de marca local.', 5, 'Los adultos que coleccionan empujan las cajas sorpresa (Pop Mart, Labubu).',
     3, 'Juguete: certificado EN 71. Mínimo de fábrica de ~1.000 por diseño.', 5, 'drop',
     'La que más engancha: hay que juntarlas todas. Necesita personajes propios y un pedido grande, así que va en un segundo paso, con preventa.',
     [('ML: blind box', ML + 'blind-box'), ('Euromonitor: adultos y cajas sorpresa', 'https://www.euromonitor.com/article/chart-of-the-month-kidults-going-gaga-over-blind-box-collectibles')]),
    ('squishy', 'squishy de masa', 'pel', (0.3, 1.5), 60, (8, 8, 5), 9900, 'espacio', 'Hay muchos genéricos.', 5, 'Furor en Estados Unidos en 2026.',
     1, 'ANMAT prohibió algunos squishies sin certificar (Disp. 690/2026).', 5, 'no', 'Moda fuerte, pero ANMAT los está prohibiendo: no vale el riesgo.',
     [('NPR: el furor de los squishies', 'https://www.npr.org/2026/07/31/nx-s1-5913719/squishy-dumpling-toy-slime-viral')]),
    ('cubos', 'cubos de valija pastel x3', 'viaje', (3, 6), 350, (25, 18, 4), 29900, 'espacio', 'Los hay lisos (B&L) a $17.000–20.000. Pastel o estampados, casi nada.',
     4, 'Un set de Amazon lo compraron más de 11.500 personas.', 5, 'Tela: nada que certificar.', 4, 'drop',
     'Poca competencia y fácil de regalar antes de las vacaciones. El envío pesa: conviene un drop de temporada (enero y julio).',
     [('ML: cubos organizadores de valija', ML + 'cubos-organizadores-de-valija'), ('Yahoo: los cubos más vendidos en Amazon', 'https://www.yahoo.com/lifestyle/amazon-best-selling-compression-packing-144508675.html')]),
    ('matcha', 'set de matcha', 'coc', (4, 12), 600, (15, 15, 12), 39900, 'hueco', 'Kits importados de $40.000 a $135.000. Uno lindo y local por menos de $40.000, no.',
     4, 'Las ventas de matcha en Estados Unidos crecieron 86% en tres años.', 1, 'Toca comida: desde China puede necesitar autorización previa (SIFEGA), y el bambú, SENASA.', 4, 'barco',
     'Hay hueco, pero el bowl toca comida y desde China los papeles son lentos. Primero averiguar con un despachante.',
     [('ML: set de matcha', 'https://www.mercadolibre.com.ar/teanagoo-juego-de-matcha-japones-7-piezas-kit-de-batidor/p/MLA2014790420'),
      ('NBC: el boom del matcha', 'https://www.nbcnews.com/business/consumer/matcha-shortage-higher-prices-tariffs-rcna223111'),
      ('ANMAT: aviso para importar envases', 'https://www.argentina.gob.ar/servicio/realizar-aviso-para-importar-alimentos-y-envases')]),
    ('taza', 'taza con forma (diseño propio)', 'coc', (1.5, 4), 350, (12, 10, 11), 24900, 'espacio', 'Muchas con personajes con licencia (Sanrio). Diseño propio, poco.',
     4, 'Regalo de "casa linda" de siempre.', 1, 'Toca comida: mismos papeles que el matcha. Cerámica frágil.', 5, 'no',
     'Hay espacio, pero toca comida: hasta tener los papeles, no.', [('ML: tazas kawaii', ML + 'tazas-kawaii')]),
    ('vasos', 'vasos burbuja u ondulados', 'coc', (0.8, 3), 250, (9, 9, 12), 14900, 'saturado', 'Muchísimos, de $7.000 a $35.000 (Rigolleau Noa, osos, con tapa).',
     4, 'La moda del vaso de colores sigue.', 1, 'Toca comida y es vidrio.', 5, 'no', 'Lleno, barato y con papeles: no.', [('ML: vasos de vidrio con tapa y sorbete', ML + 'vasos-de-vidrio-con-tapa-y-sorbete')]),
]

W = [('hueco', 'Hueco en ML', 25), ('margen', 'Mark-up', 20), ('avion', 'Envío por avión', 20), ('afuera', 'Vende afuera', 15), ('riesgo', 'Sin papeles ni riesgo', 10), ('lindo', 'Lindo para la marca', 10)]


def calc(p, rate=RATE, fx=FX):
    pid, name, fam, (lo, hi), g, (l, w, h), price = p[:7]
    real = g / 1000
    vol = l * w * h / 5000
    bill = max(real, vol)
    ship = bill * rate
    landed = ((lo + hi) / 2 + ship) * TAX * fx
    return dict(real=real, vol=vol, bill=bill, ship=ship, pc=ship * fx / price * 100, landed=landed, x=price / landed)


def fmtx(x):
    return '×' + str(round(x, 1)).replace('.', ',')


def ranking():
    rows, dialogs, data = '', '', []
    for p in P:
        pid, name, fam, (lo, hi), g, dims, price, mlv, mltxt, af, aftxt, rk, rtxt, cute, st, why, srcs = p
        c = calc(p)
        fl, fc = FAM[fam]; sl, sb, sf = ST[st]; ml = MLV[mlv]
        data.append(dict(id=pid, bill=round(c['bill'], 3), fob=(lo + hi) / 2, price=price, ml=ml[1], af=af, rk=rk, cute=cute))
        rows += (f'<div class="rk-r" data-id="{pid}" data-st="{st}"><span class="rk-n">0</span>'
                 f'<div class="rk-p"><i style="background:{fc}"></i><b>{name}</b><small>{fl} · {money(price)}</small></div>'
                 f'<div class="rk-c"><small>en ML</small><span class="vc {ml[2]}">{ml[0]}</span></div>'
                 f'<div class="rk-c"><small>avión</small><b class="k-pc">{c["pc"]:.0f}%</b></div>'
                 f'<div class="rk-c"><small>mark-up</small><b class="k-x">{fmtx(c["x"])}</b></div>'
                 f'<div class="rk-s"><small>puntaje</small><b class="k-s">0</b><span class="bar"><i></i></span></div>'
                 f'<div class="rk-c rk-st"><span class="st" style="--sb:{sb};--sf:{sf}">{sl}</span></div>'
                 f'<button type="button" class="btn ghost sm" data-open="d-{pid}">Ver</button></div>')
        num = [('Qué hay en ML', mltxt), ('Afuera', aftxt), ('Precio que proponemos', money(price)), ('Precio del proveedor (FOB, estimado)', f'USD {lo:g}–{hi:g}'),
               ('Pesa con caja / ocupa', f'{g} g / {c["vol"] * 1000:.0f} g (÷5000)'), ('Envío por avión por unidad', f'USD {c["ship"]:.2f} · {c["pc"]:.0f}% del precio'),
               ('Costo puesto acá (estimado)', f'~{money(round(c["landed"], -2))}'), ('Mark-up', fmtx(c['x']))] + ([('Ojo', rtxt)] if rtxt else [])
        trs = ''.join(f'<tr><td>{a}</td><td>{b}</td></tr>' for a, b in num)
        src = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in srcs)
        dialogs += (f'<dialog id="d-{pid}" aria-label="Números de {esc(name)}"><div class="dh"><h3>{name}</h3><button type="button" class="x" aria-label="Cerrar">×</button></div>'
                    f'<p class="dwhy"><span class="st" style="--sb:{sb};--sf:{sf}">{sl}</span> {why}</p><table class="tabl">{trs}</table><span class="mono">Fuentes</span><ul>{src}</ul>'
                    f'<p class="note">ML: listados que muestran los buscadores el {TODAY} (ML pide cuenta para ver sus búsquedas y los "vendidos"). FOB, pesos y medidas: estimados hasta que el proveedor cotice.</p></dialog>')
    sliders = ''.join(f'<label><span>{t}</span><input type="range" min="0" max="40" step="5" value="{v}" data-w="{k}"><b>{v}</b></label>' for k, t, v in W)
    filt = '<button type="button" class="on" data-f="all">Todas</button>' + ''.join(f'<button type="button" data-f="{k}">{v[0]}</button>' for k, v in ST.items())
    sec = (f'<section class="rk" id="ranking"><div class="sh"><h2>las {len(P)},<br>con puntaje</h2><p>Cada cosita suma puntos por seis cosas. Mové las barras si para vos pesa más una que otra: '
           f'la lista se reordena sola. "Ver" abre los números y las fuentes.</p></div>'
           f'<div class="rk-ctl"><div class="rk-w">{sliders}</div>'
           f'<div class="rk-in"><label>Avión, USD por kilo<input type="number" id="k-rate" value="{RATE}" min="1" max="60" step="1" inputmode="numeric"></label>'
           f'<label>Dólar<input type="number" id="k-fx" value="{FX}" min="100" max="9999" step="10" inputmode="numeric"></label>'
           f'<small>Costo puesto = (FOB + envío) × {str(TAX).replace(".", ",")} (aranceles, tasa y courier) × dólar. IVA aparte: si sos responsable inscripto, se recupera.</small></div></div>'
           f'<div class="rk-f" role="group" aria-label="Filtrar">{filt}</div><div class="rk-t" id="rk-t">{rows}</div>'
           f'<p class="note">Hueco en ML: hueco 5, espacio 3,5, saturado 1. Envío por avión: cuanto menos del precio se come, más puntos. Mark-up: ×4 o más es lo mejor. '
           f'Los otros tres los pusimos a ojo con la evidencia de cada una. Si los papeles frenan la importación (riesgo 1), pierde 30% del puntaje.</p></section>\n')
    return sec, dialogs, data


SHORT = [('las lámparas de lava', 'Sí hay en Mercado Libre, pero pocas y caras ($66.000 a $135.000). Casi nadie las trae porque son 2 kg de vidrio con líquido que el avión rechaza, y el foco que usan está prohibido acá desde 2010. Una mini pastel sí es un hueco, pero por barco.', 'var(--chicle)', 'var(--tinta)'),
         ('el avión elige por nosotros', 'Cobra el lugar que ocupa, no solo el peso. Lo chico y caro (relojes, cámaras, espejitos, pelo, peluches) viaja barato. Lo grande y de vidrio (lámparas, alfombras) va por barco, con preventa.', 'var(--pileta)', 'var(--tinta)'),
         ('los huecos de verdad', 'Muy poco falta del todo en ML: falta lo lindo. Los cinco huecos más claros: espejito ondulado de mesa, reloj flip pastel, peluche de diseño de precio medio, hongo de vidrio a rayas y alfombra ajedrez pastel.', 'var(--mostaza)', 'var(--tinta)'),
         ('el costo ciego se fabrica', 'Si el producto es igual al de ML, se compara. Si es diseño nuestro (personaje, inicial, color, caja, kit), no hay con qué compararlo: ahí está el mark-up alto.', 'var(--uva)', 'var(--crema)')]

COLL = [('ya', 'ya, por avión', 'Lo primero que pedimos: chico, liviano, sin papeles y con hueco.'),
        ('agregado', 'agregados al carrito', 'De $9.900 a $12.900: suben el ticket y llenan las cajas de regalo.'),
        ('drop', 'drops con preventa', 'Primero la puerta falsa, después la preventa paga y recién ahí el pedido.'),
        ('barco', 'preventa larga, por barco', 'Grandes o de vidrio: se venden antes y llegan en 45 a 60 días.'),
        ('no', 'lo que dejamos afuera', 'Por saturado, por papeles o por riesgo.')]


def catalog():
    out = ''
    for k, t, d in COLL:
        sl, sb, sf = ST[k]
        items = ''
        for p in P:
            if p[14] != k:
                continue
            c = calc(p)
            items += (f'<li><b>{p[1]}</b><span>{money(p[6]) if k != "no" else FAM[p[2]][0]}</span><small>{p[15]}</small></li>')
        out += f'<div class="cl" style="--sb:{sb};--sf:{sf}"><div class="cl-h"><h3>{t}</h3><p>{d}</p></div><ul>{items}</ul></div>'
    return (f'<section class="cat" id="catalogo"><div class="sh"><h2>el catálogo<br>ideal</h2><p>Cinco cajones. Las cinco cositas de verano siguen; esto es lo que sumamos y en qué orden.</p></div>'
            f'<div class="cls">{out}</div>'
            f'<div class="box"><span class="mono">El producto que más gana no es un producto</span><h3>la caja de cositas</h3>'
            f'<p>Tres cajas de regalo a precio fijo: <b>$29.900</b>, <b>$49.900</b> y <b>$79.900</b>, armadas con un "cosita estrella" (reloj, espejo o peluche) más agregados '
            f'(pinzas, colgante con inicial, rulos) y una tarjetita escrita a mano. Nadie puede comparar el precio de una caja armada: es el costo ciego perfecto, sube el ticket y '
            f'usa justo lo que viaja barato. Es lo primero para el Día de la Madre, Navidad y el Día del Amigo.</p></div></section>\n')


def customs():
    steps = [('el camino', 'Courier en la categoría <b>"paquetes con mercadería"</b>: hasta USD 3.000 FOB por envío y 50 kg por bulto. Se puede vender, no tiene tope de unidades y no hace falta despachante. Se pagan todos los impuestos.'),
             ('lo que no', 'La franquicia personal de USD 400 ("pequeños envíos") es solo para uso propio: 3 unidades iguales y 5 envíos por año. Nunca para stock. Tampoco repartir un pedido entre CUITs de la familia.'),
             ('qué hace falta', 'CUIT (mejor responsable inscripto: el IVA se recupera), alta de importador y domicilio fiscal electrónico, obligatorio desde agosto de 2026. Un consolidador China–Argentina que despache a nuestro nombre.'),
             ('cuándo despachante', 'Cuando un envío pasa los USD 3.000 FOB o los 100 kg. Cuesta unos USD 500 a 900 fijos por envío: con poco volumen se come el margen.')]
    tax = [('FOB (lo que cobra el proveedor)', 1000), ('Envío por avión + seguro', 310), ('= CIF', 1310), ('Arancel (≈20%, depende del producto)', 262),
           ('Tasa estadística 3%', 39), ('Costo puesto (sin IVA)', 1611)]
    adv = [('IVA 21% + IVA adicional 20%', 'Se adelantan y, si sos responsable inscripto, se recuperan. Monotributo: es costo (suma ~25%).'),
           ('Ganancias 6% + Ingresos Brutos ~2,5%', 'Anticipos: atan plata, no son costo.')]
    certs = [('Ventiladores, lámparas, parlantes a USB', 'Lo más fácil: menos de 50 V y sin cargador de pared en la caja quedan fuera del certificado eléctrico (Res. 16/2025). Pedir al proveedor los ensayos CE/IEC igual.', 'ok'),
             ('Baterías de litio', 'Adentro del producto (PI 967), con el informe UN38.3 del proveedor. Viajan en la línea de baterías, un poco más cara. Nada de power banks sueltos.', 'warn'),
             ('Peluches y cajas sorpresa', 'Juguete: alcanza con el certificado EN 71 o ASTM del proveedor y una declaración jurada, con advertencias en castellano. Arancel 20%.', 'warn'),
             ('Tazas, vasos, matcha', 'Tocan comida: desde China probablemente necesiten autorización previa y no entran por courier. Esperar.', 'stop'),
             ('Pelo, tela, espejos de acrílico, papelería', 'Sin certificados. Lo más simple para empezar.', 'ok'),
             ('Líquidos en vidrio, aerosoles, cosméticos', 'No: el avión los rechaza o necesitan ANMAT.', 'stop')]
    st = ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in steps)
    tx = ''.join(f'<tr{" class=t" if a.startswith(("=", "Costo")) else ""}><td>{a}</td><td>USD {b:,}</td></tr>'.replace(f'{b:,}', f'{b:,}'.replace(',', '.')) for a, b in tax)
    ad = ''.join(f'<tr class="ad"><td>{a}</td><td>{b}</td></tr>' for a, b in adv)
    ce = ''.join(f'<div class="ce {c}"><b>{a}</b><p>{b}</p></div>' for a, b, c in certs)
    src = [('ARCA, RG 5608/2024 (régimen de courier, texto actualizado)', 'https://www.argentina.gob.ar/normativa/nacional/resoluci%C3%B3n-5608-2024-406708/actualizacion'),
           ('Infobae: el courier sube a USD 3.000 (2/12/2024)', 'https://www.infobae.com/economia/2024/12/02/compras-online-en-el-exterior-ampliaron-el-monto-permitido-para-importar-mercaderia-via-courier/'),
           ('Arancely: courier en 2026 (Decreto 604/2026)', 'https://www.arancely.com/blog/regimen-courier-argentina-2026'),
           ('Gobierno: Res. 16/2025, seguridad eléctrica', 'https://www.argentina.gob.ar/noticias/menos-burocracia-y-costos-para-la-importacion-y-produccion-de-elementos-electricos'),
           ('TÜV: se deroga la Res. 169/2018', 'https://www.tuv.com/regulations-and-standards/en/argentina-update-on-product-safety-certification-of-electrical-and-electronic-equipment-resolution-no-169-2018-repealed.html'),
           ('Gobierno: juguetes al 20% (Decreto 781/2025)', 'https://www.argentina.gob.ar/noticias/el-gobierno-nacional-reduce-los-impuestos-de-importacion-de-juguetes'),
           ('IATA: baterías de litio', 'https://www.iata.org/en/iata-repository/pressroom/fact-sheets/fact-sheet-lithium-batteries'),
           ('Importar de China: costos de despachante', 'https://importardechina.com.ar/guia-costos')]
    sl = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in src)
    return (f'<section class="adu" id="aduana"><div class="sh"><h2>aduana<br>sin vueltas</h2><p>Cómo traer 200 a 500 cositas por mes por avión, legal y sin despachante.</p></div>'
            f'<div class="g adu-g">{st}</div>'
            f'<div class="adu-2"><div class="adu-t"><span class="mono">Ejemplo: USD 1.000 de mercadería</span><table class="tabl">{tx}{ad}</table>'
            f'<p class="eq-s">El costo puesto queda en <b>1,6 veces el FOB</b> (1,7 a 1,8 con la comisión del courier). Por eso, para un mark-up de ×3 sobre el costo puesto, '
            f'el precio de venta tiene que ser unas <b>5 veces el FOB</b> en pesos.</p></div>'
            f'<div class="ces">{ce}</div></div>'
            f'<p class="note">No verificado todavía: el arancel exacto de cada producto, si China está en la lista de países del Decreto 35/2025 (tazas y vasos), '
            f'si un monotributista puede importar para revender por courier. Una hora con un despachante (USD 50 a 100) lo resuelve antes del primer pedido.</p>'
            f'<button type="button" class="btn ghost" data-open="d-adu">Ver las fuentes</button>'
            f'<dialog id="d-adu" aria-label="Fuentes de aduana"><div class="dh"><h3>aduana: fuentes</h3><button type="button" class="x" aria-label="Cerrar">×</button></div><ul>{sl}</ul>'
            f'<p class="note">Normas vigentes al {TODAY}, según las fuentes. No es asesoramiento legal.</p></dialog></section>\n')


def drops():
    ladder = [('1', 'encuesta en historias', 'Foto con precio y "¿lo querés?". Elegimos las 2 o 3 que pasan a la puerta falsa.', 'Gratis', 'Solo orienta: votar no cuesta nada.'),
              ('2', 'puerta falsa', 'Página real con precio, fecha y un botón "Reservar". Sin pagar: deja nombre, WhatsApp y color.', 'Gratis', 'Pasa con 8% de las visitas que reservan. Menos de 3%, no va.'),
              ('3', 'anuncio de prueba', 'USD 100 a 250 en Meta por producto, 5 a 7 días, 200 a 300 clics a la puerta falsa.', 'USD 100–250', 'Clics: 1,5% o más es bueno, menos de 0,5% es malo (y suele ser la foto, no el producto).'),
              ('4', 'lista de espera', 'Invitamos de a grupos, dentro de los 30 días: amigas cercanas primero.', 'Gratis', 'Del 8% al 15% compra. Menos de 5%, alarma.'),
              ('5', 'preventa paga', '72 horas, edición numerada, fecha de entrega escrita y devolución del 100% si no se llega al mínimo.', 'El pedido lo paga la preventa', 'Lo vendido cubre el mínimo del proveedor. Es la única prueba de verdad.')]
    ld = ''.join(f'<li><span class="n">{n}</span><div><b>{t}</b><p>{d}</p><div class="vcs"><span class="vc"><small>cuesta</small>{c}</span><span class="vc g"><small>pasa si</small>{m}</span></div></div></li>' for n, t, d, c, m in ladder)
    words = [('Puerta falsa', '"Reservá tu lugar, sin pagar nada. Estamos midiendo interés: si llegamos a 100 reservas, abrimos la preventa y te avisamos primero, con precio final y fecha de entrega. Si no, te contamos igual."'),
             ('Preventa', '"Preventa: pagás hoy, despachamos desde el 15 de febrero. Si el lote no sale, te devolvemos el 100% en 72 horas."')]
    wd = ''.join(f'<div><span class="mono">{a}</span><p>{b}</p></div>' for a, b in words)
    law = [('Arrepentimiento', '10 días corridos desde que recibe (Ley 24.240, art. 34) y el botón de arrepentimiento visible en la tienda (Res. 424/2020).'),
           ('Lo prometido obliga', 'La fecha y el precio publicados son una oferta (art. 7). Si no entregamos, devolvemos todo.'),
           ('Precio total en pesos', 'Siempre el final (Res. 4/2025). Con cuotas: precio de contado, cuotas, monto y costo financiero.'),
           ('Lo que no se hace', 'Cobrar sin plan de entregar, inventar "últimas unidades", quedarse con señas de un drop que no sale. Y nunca vender en ML sin stock: penaliza.')]
    lw = ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in law)
    tools = [('Tienda', 'Nuestra tienda con un botón "Reservar" (ya la tenemos armada). En Tiendanube: la app "Preventa – vende sin stock".'),
             ('Formulario', 'Tally o Google Forms a una planilla: nombre, WhatsApp, color.'),
             ('Cobro', 'Link de pago de Mercado Pago. Seña: dos links, seña y saldo.'),
             ('Avisos', 'Canal de difusión de Instagram, Mejores Amigos para el acceso temprano, canal y catálogo de WhatsApp Business, Brevo para mails (gratis hasta 300 por día).'),
             ('Demanda', 'ML Tendencias, Google Trends en Argentina, y las preguntas de las publicaciones de la competencia.'),
             ('Creadoras', 'Nano creadoras de 2.000 a 15.000 seguidores: canje + código de descuento. Más barato y más creíble que una famosa.')]
    tl = ''.join(f'<div><b>{a}</b><p>{b}</p></div>' for a, b in tools)
    src = [('Unbounce: conversión mediana de una landing 4,3%', 'https://unbounce.com/?p=132714'), ('LaunchList: de lista de espera a clientes', 'https://getlaunchlist.com/blog/convert-waitlist-to-paying-customers'),
           ('SuperAds: costo por clic de Meta en Argentina', 'https://www.superads.ai/facebook-ads-costs/cpc-cost-per-click/argentina'), ('Tiendanube: app Preventa', 'https://www.tiendanube.com/tienda-aplicaciones-nube/preventaapp'),
           ('Mercado Pago: link de pago', 'https://www.mercadopago.com.ar/herramientas-para-vender/link-de-pago'), ('Res. 424/2020: botón de arrepentimiento', 'https://www.argentina.gob.ar/normativa/nacional/norma-342869/texto'),
           ('Res. 4/2025: exhibición de precios', 'https://argentina.gob.ar/sites/default/files/exhibicion_de_precios_resolucion_4_2025_0.pdf'),
           ('Forbes Argentina: Benve y los drops mensuales', 'https://www.forbesargentina.com/negocios/el-nuevo-mapa-diseno-independiente-marcas-argentinas-escalan-perder-identidad-n83116'),
           ('ML Tendencias', 'https://tendencias.mercadolibre.com.ar')]
    sl = ''.join(f'<li><a href="{u}" target="_blank" rel="noopener">{t}</a></li>' for t, u in src)
    return (f'<section class="dr" id="drops"><div class="sh"><h2>vender antes<br>de comprar</h2><p>Cinco pasos, de lo más barato a lo más seguro. Cada uno tiene su número para seguir o frenar.</p></div>'
            f'<ol class="lad5">{ld}</ol>'
            f'<div class="wd">{wd}</div>'
            f'<div class="sh mk-sh"><h2>las reglas</h2><p>Para que la preventa sea legal y nadie se sienta engañado.</p></div><div class="g law">{lw}</div>'
            f'<div class="sh mk-sh"><h2>las herramientas</h2><p>Todo gratis o casi, y todo funciona en Argentina.</p></div><div class="g law tl">{tl}</div>'
            f'<button type="button" class="btn ghost" data-open="d-dr">Ver las fuentes</button>'
            f'<dialog id="d-dr" aria-label="Fuentes de preventa"><div class="dh"><h3>preventa: fuentes</h3><button type="button" class="x" aria-label="Cerrar">×</button></div><ul>{sl}</ul>'
            f'<p class="note">Los umbrales vienen de blogs de marcas y herramientas, no de estudios independientes: sirven de guía. No es asesoramiento legal.</p></dialog></section>\n')


CAL = [('6 ene', 'Reyes', 'cajas sorpresa y peluchitos'), ('14 feb', 'San Valentín', 'caja de a dos: dos colgantes con inicial'),
       ('feb–mar', 'Vuelta al cole', 'reloj flip, teclado pastel, reloj de arena'), ('8 mar', 'Día de la Mujer', 'espejito ondulado + rulos en caja'),
       ('~11 may', 'Hot Sale (estimado)', 'combos y lo que sobró del drop anterior'), ('20 jun', 'Día del Padre', 'cámara retro y parlante pastel'),
       ('20 jul', 'Día del Amigo', '"una para vos, una para tu amiga": colgantes y peluchitos de a dos'), ('15 ago', 'Día de las Infancias', 'peluchito de la casa y la serie sorpresa'),
       ('21 sep', 'Primavera', 'drop de color nuevo en todo'), ('17 oct', 'Día de la Madre', 'la caja de cositas grande: la fecha más fuerte del año'),
       ('~1 nov', 'CyberMonday (estimado)', 'abre la preventa de Navidad y el calendario de adviento'), ('dic', 'Navidad', 'cajas de regalo y vuelven los ventiladores')]


def calendar():
    li = ''.join(f'<li><span class="d">{d}</span><b>{t}</b><small>{c}</small></li>' for d, t, c in CAL)
    weeks = [('1', 'Elegir', 'Encuestas, cotización del proveedor (mínimo, precio, plazo) y la hora con el despachante.'),
             ('2', 'Puerta falsa', 'Página con "Reservar" y USD 100–200 de anuncios. Sigue si los clics son 1% o más y reserva el 8%.'),
             ('3', 'Preventa', '72 h, numerada, fecha escrita. Solo si lo vendido cubre el mínimo.'),
             ('4', 'Pedido', 'Pagamos al proveedor y pedimos un video del control de calidad antes de que salga.'),
             ('5', 'Avión', 'Vuelo y aduana: de 7 a 15 días con un consolidador. Avisamos con el seguimiento.'),
             ('6', 'Entrega', 'Armamos, facturamos y despachamos. Fotos y reseñas de las primeras clientas; lo que sobra sale como "segunda tanda".')]
    wk = ''.join(f'<li><span class="n">{n}</span><b>{t}</b><p>{d}</p></li>' for n, t, d in weeks)
    return (f'<section class="cal" id="calendario"><div class="sh"><h2>un drop<br>por fecha</h2><p>El calendario de regalos de 2027, con la cosita que va en cada una.</p></div>'
            f'<ol class="cal-l">{li}</ol>'
            f'<div class="sh mk-sh"><h2>seis semanas</h2><p>De la idea a la entrega. Prometemos "despacho en 5 a 6 semanas" desde que cierra la preventa.</p></div><ol class="wk">{wk}</ol></section>\n')


IDEAS = [('el calendario de adviento', '24 cositas chicas (pinzas, colgantes, stickers, rulos) en una caja. En preventa desde noviembre. Afuera la demanda subió 63%.', 'https://retail-insider.com/retail-insider/2026/11/advent-calendar-demand-surges-63-as-independent-retailers-expand-holiday-offerings-faire/'),
         ('la cosita del mes', 'Suscripción con Mercado Pago: una sorpresa chica por mes. Sabemos cuánto pedir y el envío se reparte.', ''),
         ('personajes propios', 'Un elenco de la casa (el peluchito, la serie sorpresa, los colgantes). Es lo único que nadie puede copiar ni comparar.', ''),
         ('con tu inicial', 'Colgantes, tarjetas y cajas con el nombre: la personalización hace que el precio no se compare. En Etsy, los regalos para amigas crecieron 1.400%.', 'https://community.etsy.com/forum/etsy-success-300/topic/etsy-insights-etsy-trend-edit-fallwinter-26-190171/?focus_post=2611043'),
         ('avión para probar, barco para repetir', 'Por avión vienen 20 a 50 de cada una para medir. Lo que se agota se repite por barco, mucho más barato: el margen crece con cada tanda.', ''),
         ('los huecos también en ML', 'Con stock, publicamos los huecos en Mercado Libre con tienda oficial: ahí está la gente que ya los busca y no los encuentra.', ''),
         ('a negocios', 'Mayorista para regalerías y concept stores del interior: venden nuestra marca y nosotros pedimos más volumen.', ''),
         ('de a dos', 'Todo en dúo para el Día del Amigo y San Valentín: "una para vos, una para tu amiga". El ticket se duplica sin esfuerzo.', '')]


def ideas():
    out = ''.join(f'<div><b>{t}</b><p>{d}</p>' + (f'<a href="{u}" target="_blank" rel="noopener">fuente</a>' if u else '') + '</div>' for t, d, u in IDEAS)
    return (f'<section class="ar ideas" id="ideas"><div class="sh"><h2>fuera de<br>la caja</h2><p>Ideas para ganar más que con un producto suelto.</p></div><div class="g">{out}</div></section>\n')


def next_steps():
    li = [('Cuenta de ML', 'Entrar con una cuenta y contar publicaciones y "vendidos" de los cinco huecos (espejito, reloj flip, peluche, hongo de vidrio, alfombra).'),
          ('Cotizar', 'Pedirle a Yunmai, o a 1688, precio, mínimo, peso y medida con caja de las seis de "ya" y "drop". Con eso la lista se reordena sola.'),
          ('Despachante', 'Una hora para cerrar los aranceles de cada producto, el alta de importador y si las tazas entran.'),
          ('Muestras', 'Una de cada una por avión con las pruebas de los ventiladores: fotos propias y "abrí la caja" para la puerta falsa.'),
          ('Primer drop', 'Puerta falsa del reloj flip y del espejito ondulado en enero, para la vuelta al cole y el Día de la Mujer.')]
    out = ''.join(f'<li><b>{a}</b>{b}</li>' for a, b in li)
    return (f'<section class="mues"><div class="sh"><h2>lo que<br>sigue</h2><p>Cinco cosas para pasar de la lista a la primera preventa.</p></div><ol class="five">{out}</ol>'
            f'<p class="note">Las versiones anteriores de este estudio: <a href="proximos-productos-v002.html">por qué estas cinco</a> y '
            f'<a href="proximos-productos-v001.html">qué traer después</a>. La tienda: <a href="index.html">Cositas Lindas</a>.</p></section>\n')


CSS = '''<style>
.rp .short .g{grid-template-columns:repeat(2,minmax(0,1fr))}
.rk-ctl{display:grid;grid-template-columns:minmax(0,1.6fr) minmax(0,1fr);gap:12px;margin-bottom:12px}
.rk-w,.rk-in{background:var(--papel);border-radius:var(--r);padding:clamp(18px,2vw,28px)}
.rk-w{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:14px 28px}
.rk-w label{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:4px 10px;font-weight:600;font-size:.95rem}
.rk-w input{grid-column:1/-1;width:100%;accent-color:var(--tinta)}
.rk-w b{font:500 .8rem/1.4 var(--m)}
.rk-in{display:flex;flex-direction:column;gap:12px}
.rk-in label{display:flex;justify-content:space-between;align-items:center;gap:10px;font-weight:600}
.rk-in input{width:110px;font:700 1.05rem var(--f);padding:8px 12px;border-radius:12px;border:1.5px solid var(--tinta);background:var(--crema)}
.rk-in small{font-size:.85rem;opacity:.75}
.rk-f{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0}
.rk-f button{border:1.5px solid var(--tinta);background:none;border-radius:99px;padding:8px 16px;font:600 .95rem var(--f);cursor:pointer;color:var(--tinta)}
.rk-f button.on,.rk-f button:hover{background:var(--tinta);color:var(--crema)}
.rk-t{display:flex;flex-direction:column;gap:8px}
.rk-r{display:grid;grid-template-columns:44px minmax(0,2.3fr) repeat(3,minmax(0,.8fr)) minmax(0,1.2fr) minmax(0,1.3fr) auto;gap:14px;align-items:center;background:var(--papel);border-radius:20px;padding:14px 18px}
.rk-r.off{display:none}
.rk-n{font:800 1.6rem/1 var(--f);letter-spacing:-.04em;text-align:center}
.rk-p{display:grid;grid-template-columns:14px minmax(0,1fr);gap:2px 10px;align-items:center}
.rk-p i{width:14px;height:14px;border-radius:50%;grid-row:span 2;box-shadow:inset 0 0 0 1px rgba(20,17,20,.15)}
.rk-p b{font:700 1.1rem/1.15 var(--f)}
.rk-p small,.rk-c small,.rk-s small{font:500 .64rem/1 var(--m);letter-spacing:.07em;text-transform:uppercase;opacity:.7}
.rk-c,.rk-s{display:flex;flex-direction:column;gap:5px;align-items:flex-start}
.rk-c b,.rk-s b{font:800 1.25rem/1 var(--f);white-space:nowrap}
.rk-c .vc{padding:6px 10px;font-size:.9rem}
.rk-s .bar{display:block;width:100%;height:6px;border-radius:9px;background:rgba(20,17,20,.1)}
.rk-s .bar i{display:block;height:100%;border-radius:9px;background:var(--tinta);width:0;transition:width .3s}
.st{display:inline-block;background:var(--sb);color:var(--sf);border-radius:99px;padding:6px 12px;font:700 .82rem/1.1 var(--f);text-wrap:balance}
.btn.sm{padding:10px 16px;font-size:.92rem}
.rp dialog .dwhy{margin:0 0 16px;font-size:1.02rem}
.cls{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px}
.cl:last-child{grid-column:1/-1}.cl:last-child ul{columns:2;column-gap:40px}.cl:last-child li{break-inside:avoid}
.cl{background:var(--papel);border-radius:var(--r);overflow:hidden}
.cl-h{background:var(--sb);color:var(--sf);padding:clamp(20px,2.4vw,30px)}
.cl-h h3{font-size:clamp(1.9rem,3vw,2.6rem)}
.cl-h p{margin:.5em 0 0}
.cl ul{list-style:none;margin:0;padding:8px clamp(20px,2.4vw,30px) 18px}
.cl li{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:2px 12px;padding:12px 0;border-bottom:1px solid rgba(20,17,20,.1)}
.cl li:last-child{border:0}
.cl li b{font:700 1.08rem/1.2 var(--f)}
.cl li span{font:800 1.05rem var(--f);white-space:nowrap}
.cl li small{grid-column:1/-1;font-size:.9rem;opacity:.8}
.box{margin-top:12px;background:var(--uva);color:var(--crema);border-radius:var(--r);padding:clamp(24px,4vw,56px)}
.box h3{font-size:clamp(2.4rem,5vw,4.4rem);margin:.2em 0 .3em}
.box p{max-width:70ch;margin:0;font-size:1.08rem}
.adu-g{grid-template-columns:repeat(2,minmax(0,1fr))}
.adu-2{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;margin-top:12px}
.adu-t{background:var(--papel);border-radius:var(--r);padding:clamp(20px,2.6vw,34px)}
.adu-t .tabl{width:100%;border-collapse:collapse;margin:12px 0}
.adu-t td{padding:9px 0;border-bottom:1px solid rgba(20,17,20,.12);vertical-align:top}
.adu-t td:last-child{text-align:right;white-space:nowrap;padding-left:14px}
.adu-t tr.t td{font-weight:800}
.adu-t tr.ad td{font-size:.9rem;opacity:.8}
.adu-t tr.ad td:last-child{white-space:normal;text-align:left;max-width:26ch}
.ces{display:flex;flex-direction:column;gap:8px}
.ce{background:var(--papel);border-radius:18px;padding:14px 18px;box-shadow:inset 5px 0 0 var(--pasto)}
.ce.warn{box-shadow:inset 5px 0 0 var(--mandarina)}.ce.stop{box-shadow:inset 5px 0 0 var(--tinta)}
.ce b{font-weight:700}.ce p{margin:.25em 0 0;font-size:.95rem}
.adu .btn,.dr>.btn{margin-top:16px}
.lad5{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:10px}
.lad5 li{display:grid;grid-template-columns:64px minmax(0,1fr);gap:18px;background:var(--papel);border-radius:var(--r);padding:clamp(18px,2.2vw,28px)}
.lad5 .n,.wk .n{width:52px;height:52px;border-radius:50%;background:var(--tinta);color:var(--crema);display:grid;place-items:center;font:800 1.5rem/1 var(--f)}
.lad5 b{font:800 clamp(1.5rem,2.4vw,2rem)/1 var(--f);letter-spacing:-.04em;text-transform:lowercase}
.lad5 p{margin:.4em 0 .8em}
.wd{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:12px;margin-top:12px}
.wd div{background:var(--chicle);border-radius:var(--r);padding:clamp(20px,2.6vw,34px)}
.wd p{font:600 clamp(1.1rem,1.6vw,1.35rem)/1.35 var(--f);margin:.6em 0 0}
.law{grid-template-columns:repeat(2,minmax(0,1fr))}
.law div p{margin:.4em 0 0}
.tl{grid-template-columns:repeat(3,minmax(0,1fr))}
.cal-l{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:10px}
.cal-l li{background:var(--papel);border-radius:20px;padding:18px 20px;display:flex;flex-direction:column;gap:6px}
.cal-l .d{font:500 .78rem/1 var(--m);letter-spacing:.07em;text-transform:uppercase;background:var(--mostaza);border-radius:99px;padding:6px 10px;align-self:flex-start}
.cal-l li:nth-child(10) .d{background:var(--chicle)}
.cal-l b{font:800 1.3rem/1.05 var(--f);letter-spacing:-.03em}
.cal-l small{font-size:.92rem}
.wk{list-style:none;margin:0;padding:0;display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:10px}
.wk li{background:var(--pileta);border-radius:var(--r);padding:clamp(18px,2.2vw,28px)}
.wk b{display:block;font:800 1.6rem/1 var(--f);letter-spacing:-.04em;margin:14px 0 6px;text-transform:lowercase}
.wk p{margin:0}
.adu .g,.dr .law{display:grid;gap:12px}
.adu .g div,.dr .law div{background:var(--papel);border-radius:var(--r);padding:clamp(20px,2.4vw,30px)}
.adu .g>div>b,.dr .law>div>b{display:block;font:800 clamp(1.4rem,2vw,1.8rem)/1 var(--f);letter-spacing:-.04em;text-transform:lowercase}
.adu .g p,.dr .law p{margin:.5em 0 0}
@media (min-width:1101px){.rp .mues ol.five{grid-template-columns:repeat(5,minmax(0,1fr))}}
.ideas .g{grid-template-columns:repeat(4,minmax(0,1fr))}
.ideas .g div{background:var(--papel)}
.ideas .g a{display:inline-block;margin-top:.6em;font-size:.85rem}
@media (max-width:1100px){.rk-r{grid-template-columns:36px minmax(0,1fr) repeat(3,auto);grid-template-areas:none}.rk-r .rk-s,.rk-r .rk-st{grid-column:2/-1}.rk-r>.btn{grid-column:2/-1;justify-self:start}
  .ideas .g,.cal-l{grid-template-columns:repeat(2,minmax(0,1fr))}.tl{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media (max-width:760px){.rk-ctl,.adu-2,.cls,.wd,.law,.tl,.adu-g,.rp .short .g,.wk{grid-template-columns:1fr}.rk-w{grid-template-columns:1fr}
  .rk-r{grid-template-columns:30px minmax(0,1fr) minmax(0,1fr) minmax(0,1fr);gap:10px 12px;padding:14px}.rk-r .rk-p{grid-column:2/-1}.rk-r .rk-c,.rk-r .rk-s{grid-column:auto}
  .rk-r .rk-s{grid-column:2/-1}.rk-r .rk-st{grid-column:2/4;align-self:center}.rk-r>.btn{grid-column:4/5;justify-self:end}.rk-n{grid-row:span 4;align-self:start;font-size:1.3rem}
  .ideas .g,.cal-l{grid-template-columns:1fr}.lad5 li{grid-template-columns:1fr;gap:10px}}
</style>'''

JS = r'''<script>(function(){
document.querySelectorAll("[data-open]").forEach(function(b){b.addEventListener("click",function(){var d=document.getElementById(b.dataset.open);if(d.showModal)d.showModal();else d.setAttribute("open","");});});
document.querySelectorAll("dialog").forEach(function(d){d.querySelector(".x").addEventListener("click",function(){d.close();});d.addEventListener("click",function(e){if(e.target===d)d.close();});});
var D=window.CLV3,T=document.getElementById("rk-t"),R=document.getElementById("k-rate"),F=document.getElementById("k-fx"),TAX=%TAX%;
function cl(v){return Math.max(1,Math.min(5,v));}
function run(){var rate=+R.value||0,fx=+F.value||0,w={};document.querySelectorAll("[data-w]").forEach(function(s){w[s.dataset.w]=+s.value;s.nextElementSibling.textContent=s.value;});
 var tw=0;for(var k in w)tw+=w[k];
 D.forEach(function(p){var ship=p.bill*rate,pc=ship*fx/p.price*100,landed=(p.fob+ship)*TAX*fx,x=p.price/landed;
  var s={hueco:p.ml,margen:cl((x-1.5)*2),avion:cl(5-pc/10),afuera:p.af,riesgo:p.rk,lindo:p.cute},sc=0;for(var k in w)sc+=w[k]*s[k];
  p.score=tw?Math.round(sc/tw*20*(p.rk<=1?.7:1)):0;var e=T.querySelector('[data-id="'+p.id+'"]');
  e.querySelector(".k-pc").textContent=Math.round(pc)+"%";e.querySelector(".k-x").textContent="×"+x.toFixed(1).replace(".",",");
  e.querySelector(".k-s").textContent=p.score;e.querySelector(".bar i").style.width=p.score+"%";});
 D.slice().sort(function(a,b){return b.score-a.score;}).forEach(function(p,i){var e=T.querySelector('[data-id="'+p.id+'"]');e.querySelector(".rk-n").textContent=i+1;T.appendChild(e);});}
document.querySelectorAll("[data-w]").forEach(function(s){s.addEventListener("input",run);});R.addEventListener("input",run);F.addEventListener("input",run);
document.querySelectorAll(".rk-f button").forEach(function(b){b.addEventListener("click",function(){document.querySelectorAll(".rk-f button").forEach(function(o){o.classList.toggle("on",o===b);});
 T.querySelectorAll(".rk-r").forEach(function(r){r.classList.toggle("off",b.dataset.f!=="all"&&r.dataset.st!==b.dataset.f);});});});
run();})();</script>'''


def page():
    sec, dialogs, data = ranking()
    n = {k: sum(1 for p in P if p[14] == k) for k in ST}
    short = ''.join(f'<div style="--bg:{bg};--fg:{fg}"><b>{t}</b>{d}</div>' for t, d, bg, fg in SHORT)
    main = (f'<section class="rtop"><span class="mono">Para el socio · {TODAY}</span><h1>qué más<br>traer</h1>'
            f'<p class="lead">Medimos {len(P)} cositas que se venden afuera contra lo que hay en Mercado Libre Argentina, lo que cuesta traerlas por avión y los papeles de aduana. '
            f'Abajo: el puntaje, el catálogo ideal, cómo vender antes de comprar y un drop para cada fecha de 2027.</p>'
            f'<div class="sum"><div><b>{n["ya"] + n["agregado"]}</b>para pedir ya por avión, con las pruebas</div><div><b>{n["drop"]}</b>drops con preventa: primero se venden, después se piden</div>'
            f'<div><b>{n["barco"]}</b>grandes o de vidrio: preventa larga y barco</div></div></section>\n'
            f'<section class="ar short"><div class="sh"><h2>la respuesta<br>corta</h2><p>Lo que aprendimos, en cuatro.</p></div><div class="g">{short}</div></section>\n'
            + sec + catalog() + customs() + drops() + calendar() + ideas() + next_steps())
    from catalog import js_products
    clc = {'free': 50000, 'products': js_products()}
    return (head('Qué más traer · Cositas Lindas Co.', f'Estudio de mercado de Cositas Lindas Co.: {len(P)} cositas medidas contra Mercado Libre, el avión y la aduana; el catálogo ideal, drops y preventa.',
                 'og/estudio-v3.jpg?v=1', 'Qué más traer: el estudio grande de Cositas Lindas Co.').replace('</head>', CSS + '</head>')
            + ann() + header() + '<main class="rp">\n' + main + dialogs + '</main>\n' + foot() +
            f'<script>window.CLC={json.dumps(clc, ensure_ascii=False)};window.CLV3={json.dumps(data, ensure_ascii=False)}</script>'
            f'<script src="site/clc.js?v={V}"></script>{JS.replace("%TAX%", str(TAX))}\n'
            '<script src="../../hub/nav.js?v=5" data-pos="bottom" data-min="1" defer></script>\n</body></html>\n')


if __name__ == '__main__':
    write('proximos-productos-v003.html', page())
