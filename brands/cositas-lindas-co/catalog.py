"""Cositas Lindas Co. · the products of the first batch (supplier GZ Yunmai, catalog of July 2026 in _src/catalogo-yunmai/,
the PDF stays local). Photos are the supplier's real photos, cut from the catalog: media/fotos (the Brisa) and media/productos.
Every colour listed here has a real photo of that colour (rule: never tint a cut-out to fake a colour).
Prices are proposals until the supplier quotes FOB (see proximos-productos-v002.html)."""

# id, name shown, swatch
BEIGE, VERDE, BLANCO = ('beige', 'Beige', '#D6C2AE'), ('verde', 'Verde', '#A4A88A'), ('blanco', 'Blanco', '#F4F1EC')

PRODUCTS = [
    dict(id='brisa', model='YMF-052', name='el brisa', short='Brisa', kind='Ventilador retro de escritorio', price=44900, was=54900,
         page='web-producto.html', landing='web-v001.html', img='media/fotos/color-{c}.jpg', colors=[BEIGE, VERDE],
         card='media/fotos/color-beige.jpg', card2=None, bg='var(--mostaza)', fg='var(--tinta)',
         tags=['escritorio', 'regalo'], line='Teclas de antes, batería de ahora. El favorito de la casa.',
         thumbs=[('color', 'media/fotos/color-beige.jpg', 'media/fotos/color-{c}.jpg'), ('par', 'media/fotos/par.jpg', 'media/fotos/par.jpg'),
                 ('caja', 'media/fotos/caja.jpg', 'media/fotos/caja.jpg'), ('tilt', 'media/clips/tilt.jpg', 'media/clips/tilt.mp4'),
                 ('macro', 'media/clips/macro.jpg', 'media/clips/macro.mp4')],
         intro='El ventilador retro sin cable. Se carga como el celu y se siente como los 80: oscila solo y tiene teclas de máquina de escribir. Ponelo donde quieras: no busca enchufe.',
         specs=[]),
    dict(id='brisita', model='YMF-053', name='el brisita', short='Brisita', kind='Ventilador plegable de mano y de mesa', price=19900, was=24900,
         page='web-producto-brisita.html', img='media/productos/brisita-{c}.jpg', colors=[BEIGE, BLANCO],
         card='media/productos/brisita-beige.jpg', card2='media/productos/brisita-blanco.jpg', bg='var(--chicle)', fg='var(--tinta)',
         tags=['cartera', 'escritorio', 'regalo'], line='Se dobla, se para en la mesa y entra en la cartera.',
         thumbs=[('color', 'media/productos/brisita-beige.jpg', 'media/productos/brisita-{c}.jpg'), ('mano', 'media/productos/brisita-mano.jpg', 'media/productos/brisita-mano.jpg')],
         intro='El hermano chico del Brisa. Abierto es de mano, doblado se para solo en el escritorio. Pesa 95 gramos: lo llevás a todos lados sin darte cuenta.',
         specs=[('Modelo', 'Brisita (YMF-053)'), ('Uso', 'De mano o parado en la mesa, se dobla'), ('Batería', '1800 mAh, recargable por USB-C'),
                ('Medidas', '7,4 × 2,7 × 15,7 cm'), ('Peso', '95 g'), ('En la caja', 'Ventilador y cable USB-C'), ('Garantía', '6 meses')]),
    dict(id='cuellito', model='YMF-057', name='el cuellito', short='Cuellito', kind='Ventilador de cuello con placa fría', price=29900, was=36900,
         page='web-producto-cuellito.html', img='media/productos/cuellito-{c}.jpg', colors=[BLANCO, BEIGE, VERDE],
         card='media/productos/cuellito-blanco.jpg', card2='media/productos/cuellito-brazo.jpg', bg='var(--pileta)', fg='var(--tinta)',
         tags=['cuello', 'regalo'], line='Te lo colgás y el aire va con vos. Con placa fría para la nuca.',
         thumbs=[('color', 'media/productos/cuellito-blanco.jpg', 'media/productos/cuellito-{c}.jpg'), ('hombro', 'media/productos/cuellito-hombro.jpg', 'media/productos/cuellito-hombro.jpg'),
                 ('brazo', 'media/productos/cuellito-brazo.jpg', 'media/productos/cuellito-brazo.jpg')],
         intro='Para el colectivo, el subte o la fila del banco. Se cuelga del cuello, se dobla para la mesa y tiene una placa fría que apoyás en la nuca o en el brazo.',
         specs=[('Modelo', 'Cuellito (YMF-057)'), ('Velocidades', '4'), ('Placa fría', 'Sí, para apoyar en la piel'), ('Uso', 'Colgado, de mano o parado en la mesa'),
                ('Batería', '1800 mAh, recargable por USB-C'), ('Peso', '120 g'), ('En la caja', 'Ventilador, cordón y cable USB-C'), ('Garantía', '6 meses')]),
    dict(id='pinzita', model='YMF-070', name='la pinzita', short='Pinzita', kind='Ventilador con clip', price=29900, was=34900,
         page='web-producto-pinzita.html', img='media/productos/pinzita-{c}.jpg', colors=[BLANCO, ('verde', 'Verde hielo', '#B9C9BF')],
         card='media/productos/pinzita-trio.jpg', card2='media/productos/pinzita-paraguas.jpg', bg='var(--pasto)', fg='var(--crema)',
         tags=['cartera', 'escritorio', 'regalo'], line='Se engancha al cochecito, al paraguas o al monitor.',
         thumbs=[('color', 'media/productos/pinzita-blanco.jpg', 'media/productos/pinzita-{c}.jpg'), ('trio', 'media/productos/pinzita-trio.jpg', 'media/productos/pinzita-trio.jpg'),
                 ('paraguas', 'media/productos/pinzita-paraguas.jpg', 'media/productos/pinzita-paraguas.jpg'), ('mesa', 'media/productos/pinzita-mesa.jpg', 'media/productos/pinzita-mesa.jpg')],
         intro='Un clip que se engancha donde haga falta aire: el cochecito, la sombrilla, la cama o el costado del monitor. Hasta 7 horas sin enchufe.',
         specs=[('Modelo', 'Pinzita (YMF-070)'), ('Velocidades', '4'), ('Uso', 'Con clip, de mano o en la cintura'), ('Batería', '2000 mAh, hasta 7 h'),
                ('Medidas', '8 × 5,9 × 11,7 cm'), ('Peso', '170 g'), ('En la caja', 'Ventilador, clip y cable USB-C'), ('Garantía', '6 meses')]),
    dict(id='llaverito', model='YMF-F102', name='el llaverito', short='Llaverito', kind='Mini ventilador con mosquetón', price=9900, was=12900,
         page='web-producto-llaverito.html', img='media/productos/llaverito-{c}.jpg',
         colors=[('rosa', 'Rosa', '#F2B8C6'), ('naranja', 'Naranja', '#EE7A4A'), ('verde', 'Verde', '#5E7D6E'), BLANCO],
         card='media/productos/llaverito-rosa.jpg', card2='media/productos/llaverito-naranja.jpg', bg='var(--mandarina)', fg='var(--tinta)',
         tags=['mochila', 'regalo'], line='Colgalo de la mochila. Chiquito, pero sopla.',
         thumbs=[('color', 'media/productos/llaverito-rosa.jpg', 'media/productos/llaverito-{c}.jpg'), ('mochila', 'media/productos/llaverito-mochila.jpg', 'media/productos/llaverito-mochila.jpg')],
         intro='El más chiquito de la tanda. Se engancha a la mochila, a las llaves o a la cartera con su mosquetón, y tiene tres velocidades.',
         specs=[('Modelo', 'Llaverito (YMF-F102)'), ('Velocidades', '3'), ('Uso', 'De mano o colgado con el mosquetón'), ('Batería', '800 mAh, recargable por USB-C'),
                ('Medidas', '15 × 8 × 2,5 cm'), ('En la caja', 'Ventilador y cable USB-C'), ('Garantía', '6 meses')]),
]
BY_ID = {p['id']: p for p in PRODUCTS}


def js_products():
    """what the page script needs: price, name, photo pattern and colours of each product"""
    return [{'id': p['id'], 'name': p['short'], 'kind': p['kind'], 'price': p['price'], 'img': p['img'], 'page': p['page'],
             'colors': [{'id': i, 'name': n, 'sw': s} for i, n, s in p['colors']]} for p in PRODUCTS]
