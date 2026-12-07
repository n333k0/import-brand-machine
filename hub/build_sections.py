"""Brand Machine · the eight theme pages (secciones/*.html) and the one site map both menus use.

The owner asked (2026-12-01) to stop having ~64 links: everything is grouped into eight themes. Each theme page has
its categories; in each category the newest version is shown first with a live preview, older versions follow as an
archive. No page is deleted: every earlier page is still reached from its theme page.
THEMES below is the single source: hub/build_hub_data.py reads it for the sub-page pill (hub/nav.js) and the
link checker; index.html's top menu is written from it by write_home_menu().
Run: python3 hub/build_sections.py   (then python3 hub/build_hub_data.py)
"""
import html, os, re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / 'secciones'
B = 'brands/inu-by-ikon/'

# (theme id, menu label, page title, one line, home anchor, [ (category id, category title, [ (title, href, line) newest first ]) ])
THEMES = [
    ('marca', 'Marca', 'Marca', 'La idea, el logo, las narrativas, la gráfica y el brand kit de INU by ikon.', 'marca', [
        ('idea', 'La idea', [
            ('Walking economy, la idea madre', 'index.html#walking', 'La economía de salir a caminar: la espina de todas las marcas.'),
            ('INU by ikon en una pantalla', 'index.html#inu', 'La marca, el producto y el precio de un vistazo.')]),
        ('logo', 'Logo y manual', [
            ('Logos · 114 opciones', B + 'logos-v002.html', 'Todas las variantes para aprobar o descartar.'),
            ('Logos v001 · seis opciones', B + 'launch-kit-v001.html#logo', 'La primera ronda.'),
            ('Manual de marca', B + 'launch-kit-v001.html#manual', 'Usos, colores y tipografías.')]),
        ('narrativas', 'Narrativas', [
            ('Narrativas en modo campaña', B + 'narrativas-campana-v001.html', 'Manifiestos y guiones.'),
            ('Más narrativas', B + 'narrativas-v002.html', 'Segunda ronda de historias.'),
            ('Narrativas', B + 'narrativas-v001.html', 'De qué habla INU.')]),
        ('grafica', 'Gráfica', [
            ('Gráfica v4', B + 'grafica-v004.html', 'Tipografía atrás del perro, zoom con badge, forma corrida, muros.')]),
        ('brand-kit', 'Brand kit', [
            ('Brand kit v3 · case', B + 'brand-kit-v003.html', 'Identidad como case: logo, color, tipografía y mockups fotográficos.'),
            ('Brand kit v2', B + 'brand-kit-v002.html', 'Calle, refugio, stickers y walking economy.'),
            ('Brand kit v1', B + 'brand-kit-v001.html', 'Logos, chapitas, papelería, packaging.')]),
    ]),
    ('campanas', 'Campañas', 'Campañas', 'Todas las líneas de campaña, de la más nueva a la primera.', 'campanas', [
        ('surreales', 'Surreales', [
            ('Campañas surreales · seis líneas', B + 'campanas-surreales-v001.html', 'Llueven sogas, nubes, hocicos, la pila, detalles chicos y flash.')]),
        ('lineas', 'Líneas de campaña', [
            ('Campañas v3', B + 'campanas-v003.html', 'Mirá para arriba, blanco y negro, desde la correa, gente que hace.'),
            ('Campañas gráficas', B + 'campanas-graficas-v001.html', 'Stories, perros que hablan, afiches.'),
            ('Diseño gráfico v2', B + 'diseno-grafico-v002.html', 'Perros que hablan, cintas, reseñas.'),
            ('Campañas v1', B + 'campanas-v001.html', 'Las primeras campañas.')]),
        ('manos-libres', 'Manos libres', [
            ('Campaña Manos libres', B + 'store/campania.html', 'La campaña de la correa cruzada.'),
            ('Manos libres · versión Futura', B + 'store/campania-futura.html', 'La misma campaña con tipografía geométrica.')]),
        ('referencias', 'Referencias', [
            ('Referencias de campañas', B + 'referencias-campanas-v001.html', 'Lo que inspiró cada línea.')]),
    ]),
    ('redes', 'Redes', 'Redes', 'Stories, feeds e Instagram de ikon.', 'redes', [
        ('stories', 'Stories', [
            ('Stories v3 · animadas y zooms', B + 'stories-v003.html', 'Clips en loop, tipografía futura, zooms y el iPhone.'),
            ('Stories v2', B + 'stories-v002.html', 'Doce tríos sobre color.'),
            ('Stories y reels v1', B + 'stories-v001.html', 'Stories y reels de a tres.')]),
        ('feeds', 'Feeds', [
            ('Feeds v3', B + 'feeds-v003.html', 'Seis grillas con la gráfica nueva.'),
            ('Feeds v2', B + 'feeds-v002.html', 'Feeds grandes de Instagram.'),
            ('Feeds v1 · doce perfiles', B + 'feeds-v001.html', 'Doce perfiles posibles.')]),
        ('instagram', 'Instagram', [
            ('Instagram del día uno', B + 'instagram-v002.html', 'El perfil cuando arranca INU.'),
            ('Instagram · versión A', B + 'instagram-v002-a.html', 'Variante A.'),
            ('Instagram · versión B Futura', B + 'instagram-v002-b-futura.html', 'Variante B con tipografía geométrica.')]),
    ]),
    ('fotos', 'Fotos y videos', 'Fotos y videos', 'Las fotos de estudio, los cielos, los clips animados y la exploración del tablero.', 'contenido', [
        ('fotos', 'Fotos', [
            ('Fotos v3 · 84 fotos', B + 'fotos-v3.html', 'Cielo, gente que hace, color, producto.'),
            ('Galería completa v3', B + 'directions-v003.html', 'Todas las direcciones de foto.'),
            ('Galería v2', B + 'directions-v002.html', 'Segunda ronda.'),
            ('Galería v1', B + 'directions-v001.html', 'Primera ronda.'),
            ('Imágenes en la home', 'index.html#images', 'Sesiones, producto y situaciones.')]),
        ('videos', 'Videos', [
            ('Videos en la home', 'index.html#videos', 'Reels, influencers y clips animados.')]),
        ('exploracion', 'Exploración', [
            ('Exploración del tablero', B + 'exploracion-v004.html', 'Afiches, mockups y producto a partir del Pinterest.')]),
    ]),
    ('web', 'Web y tienda', 'Web y tienda', 'La web es la tienda: todas las versiones juntas, los heroes y las piezas sueltas.', 'tienda', [
        ('webs', 'Webs', [
            ('Ellas pasean · Tienda editorial', B + 'web-animada-v024.html', 'Tienda completa: video de gente con perro, lookbook para arrastrar y el look para comprar.'),
            ('Perro boca abajo · Tienda de colores', B + 'web-animada-v023.html', 'Tienda completa con portadas partidas de color, League Spartan e Instrument Serif.'),
            ('Tienda editorial · Manos libres', B + 'web-animada-v022.html', 'Tienda completa con la portada partida de la campaña Manos libres, sobre crema.'),
            ('Tienda calma · Videos', B + 'web-animada-v021.html', 'La v20 con tres columnas de videos de estudio en la portada, en lugar del slider de fotos.'),
            ('Tienda calma · Correas', B + 'web-animada-v020.html', 'Home de tienda calma y editorial con slider de fotos de estudio, todo lo de la v19 y botón de WhatsApp.'),
            ('Tienda completa · Correas', B + 'web-animada-v019.html', 'La versión enfocada en las correas, con una landing por correa.'),
            ('Tienda completa · Sale volando', B + 'web-animada-v016.html', 'Home de tienda completa: avisos, más elegidos, reseñas, producto por producto, preguntas y comunidad.'),
            ('Tienda completa · Capota baja', B + 'web-animada-v017.html', 'La misma tienda completa con foto a pantalla completa.'),
            ('Tienda completa · La medialuna espera', B + 'web-animada-v018.html', 'La misma tienda completa con portada en dos mitades.'),
            ('Web animada v2 · Sale volando', B + 'web-animada-v002.html', 'La historia completa: portada, manifiesto, video grande, galería, línea, colores, cómo llega y cierre.'),
            ('v3 · Orejas al viento', B + 'web-animada-v003.html', 'Portada con cuatro clips que se abren en círculo.'),
            ('v4 · Vuela alto, vuelve con vos', B + 'web-animada-v004.html', 'Portada con video de cielo a pantalla completa y franja de avisos.'),
            ('v5 · Cuatro paseos', B + 'web-animada-v005.html', 'Portada que va cambiando: foto de estudio, título y botón juntos.'),
            ('v6 · La medialuna espera', B + 'web-animada-v006.html', 'Portada en dos mitades.'),
            ('v7 · Perro boca abajo', B + 'web-animada-v007.html', 'Portada en dos mitades.'),
            ('v8 · Ellas pasean, ellos posan', B + 'web-animada-v008.html', 'Portada en dos mitades con video.'),
            ('v9 · Manos libres', B + 'web-animada-v009.html', 'Portada en dos mitades, la ronda de mate.'),
            ('v10 · Primera soga', B + 'web-animada-v010.html', 'El cachorro a pantalla completa.'),
            ('v11 · Olfato de barrio', B + 'web-animada-v011.html', 'Portada en dos mitades, el golden de cerca.'),
            ('v12 · Chau, me voy', B + 'web-animada-v012.html', 'El shiba que saluda.'),
            ('v13 · Rey de la vereda', B + 'web-animada-v013.html', 'El chihuahua en su trono.'),
            ('v1 · Salimos ya', B + 'web-animada-v001.html', 'La v1 rehecha con el sistema nuevo.'),
            ('Tienda · inicio', B + 'store/index.html', 'Prototipo navegable.'),
            ('Tienda · producto', B + 'store/producto.html', 'Ficha de producto.'),
            ('Tienda · armá tu kit', B + 'store/kit.html', 'El armador de kit.'),
            ('Tiendas v3 · siete formatos', B + 'store-v3/index.html', 'Siete formatos nuevos con video.'),
            ('Tiendas v2', B + 'store-v2/index.html', 'Más tiendas con video.'),
            ('v14 · La vereda es la pasarela', B + 'web-animada-v014.html', 'Foto a pantalla completa, texto abajo a la izquierda.'),
            ('v15 · Home office, correa puesta', B + 'web-animada-v015.html', 'Portada en dos mitades.')]),
        ('heroes', 'Heroes', [
            ('Heroes v4 · video', B + 'heroes-v004.html', 'Clips en loop: palabra a cada lado, apilado, dos bloques.'),
            ('Heroes v3', B + 'heroes-v003.html', 'Cielo animado, blanco y negro, desde la correa.'),
            ('Heroes v2', B + 'heroes-v002.html', 'Splits de dos colores, video, stickers.'),
            ('Heroes v1', B + 'heroes-v001.html', 'Dieciocho heroes, escritorio y celular.')]),
        ('piezas', 'Piezas sueltas', [
            ('Landing pages de campaña', B + 'landing-pages-v001.html', 'Una landing por campaña.'),
            ('Conceptos web v001', B + 'launch-kit-v001.html#web', 'Los primeros conceptos.'),
            ('Capturas', B + 'captures.html', 'Capturas de la tienda.')]),
    ]),
    ('negocio', 'Negocio', 'Negocio', 'El plan, el mercado, la competencia y cómo se importa.', 'negocio', [
        ('plan', 'Plan', [
            ('Plan del dueño', 'company/plan-ceo-v001.html', 'El plan para el dueño.'),
            ('Roadmap y go-to-market', B + 'gtm-v001.html', 'Salida al mercado, precio y margen.'),
            ('Checklist de lanzamiento', B + 'launch-kit-v001.html#checklist', 'Lo que falta para salir.'),
            ('Preguntas del socio', 'company/preguntas-socio-v001.html', 'Las preguntas y sus respuestas.')]),
        ('mercado', 'Mercado', [
            ('Competencia', B + 'competencia-v001.html', '35 marcas comparadas.')]),
        ('importacion', 'Importación', [
            ('Reglas de importación', 'index.html#import', 'Cómo se importa, paso a paso.')]),
    ]),
    ('herramientas', 'Herramientas', 'Herramientas', 'Las calculadoras y simuladores para decidir con números.', 'negocio', [
        ('todas', 'Herramientas', [
            ('Todas las herramientas', 'tools/index.html', 'El tablero de herramientas.'),
            ('Validación de precio', 'tools/validacion-precio.html', 'Cuánto cobrar.'),
            ('Calculadora de margen', 'tools/calculadora.html', 'Margen por producto.'),
            ('Puntaje de producto', 'tools/puntaje-producto.html', 'Qué producto traer.'),
            ('Stock y reposición', 'tools/stock-reposicion.html', 'Cuándo reponer.'),
            ('Plan de contenido', 'tools/plan-contenido.html', 'Qué publicar y cuándo.'),
            ('Simulador de campaña', 'tools/simulador-campana.html', 'Cuánto rinde una campaña.'),
            ('Costo por creatividad', 'tools/costo-creativo.html', 'Cuánto cuesta cada pieza.')]),
    ]),
    # ---- Cositas Lindas Co. (brand #2)
    ('cositas-mercado', 'Estudio de mercado', 'Estudio de mercado', 'Cositas Lindas Co.: qué traer y por qué. Los números de Mercado Libre y de afuera, el mark-up, el costo ciego, cómo ganarle a Temu y la cuenta del avión.', 'otras', [
        ('estudio', 'Qué traer después', [
            ('Qué más traer · el estudio grande (v003)', 'brands/cositas-lindas-co/proximos-productos-v003.html', '27 cositas medidas contra Mercado Libre, el avión y la aduana: puntaje, catálogo ideal, la caja de cositas, preventa y drops, y un drop para cada fecha de 2027.'),
            ('Por qué estas cinco · estudio de mercado (v002)', 'brands/cositas-lindas-co/proximos-productos-v002.html', 'Para el socio: por qué traemos cada producto, mark-up y costo ciego, cómo ganarle a Temu, las pruebas por avión y la cuenta del avión.'),
            ('Qué traer después (v001)', 'brands/cositas-lindas-co/proximos-productos-v001.html', 'Catálogo de GZ Yunmai contra el mercado argentino: la familia beige y verde del Brisa y los cuatro modelos a sumar.')]),
    ]),
    ('cositas-tienda', 'Tienda', 'Tienda', 'Cositas Lindas Co.: la tienda, la landing del Brisa, cada producto y el carrito.', 'otras', [
        ('tienda', 'La tienda', [
            ('Home de la tienda', 'brands/cositas-lindas-co/index.html', 'Slider de tres (cinco cositas, combo de 3 con 10% off, regalitos), las cinco en una fila, combos, el Brisa y carrito para todo.'),
            ('Tienda bazar, primer borrador (v002)', 'brands/cositas-lindas-co/web-v002.html', 'Primer borrador de la home con las cinco cositas (archivo).')]),
        ('landing', 'Landing del Brisa', [
            ('Landing del Brisa (v001)', 'brands/cositas-lindas-co/web-v001.html', 'El Brisa, ventilador retro sin cable en beige y verde: su propia página de venta.')]),
        ('productos', 'Productos', [
            ('El Brisa', 'brands/cositas-lindas-co/web-producto.html', 'La ficha del producto con fotos y videos reales.'),
            ('El Brisita', 'brands/cositas-lindas-co/web-producto-brisita.html', 'Ventilador plegable de mano y de mesa.'),
            ('El Cuellito', 'brands/cositas-lindas-co/web-producto-cuellito.html', 'Ventilador de cuello con placa fría.'),
            ('La Pinzita', 'brands/cositas-lindas-co/web-producto-pinzita.html', 'Ventilador con clip.'),
            ('El Llaverito', 'brands/cositas-lindas-co/web-producto-llaverito.html', 'Mini ventilador con mosquetón.')]),
        ('reservas', 'Reservas de enero (puerta falsa)', [
            ('Reservá el reloj flip', 'brands/cositas-lindas-co/reservar-reloj-flip.html', 'Drop 02: reserva gratis, sin pagar. Si llegan 60 reservas, se trae en enero.'),
            ('Reservá el espejito', 'brands/cositas-lindas-co/reservar-espejito.html', 'Drop 02: el espejito ondulado de mesa, reserva gratis para enero.')]),
        ('carrito', 'Carrito', [
            ('Carrito', 'brands/cositas-lindas-co/web-carrito.html', 'Carrito para todas las cositas: 2 iguales con 15% off, combo de 3 con 10% off, códigos y envío gratis.')]),
    ]),
    ('cositas-redes', 'Redes y newsletter', 'Redes y newsletter', 'Cositas Lindas Co.: el kit de lanzamiento con las fotos nuevas. Newsletter, feeds de Instagram, historias y destacadas, anuncios y headers para la web.', 'otras', [
        ('socio', 'Para el socio', [
            ('cuatro vidrieras (drop v022, clásica)', 'brands/cositas-lindas-co/drop-v022.html', 'Un slider que vende: el llaverito, la pinzita, el cuellito y el combo, cada cinco segundos. Más vendidos, combos y la guía de regalos completa.'),
            ('¿cuál me llevo? (drop v021, clásica)', 'brands/cositas-lindas-co/drop-v021.html', 'El cuellito en el cielo rosa con el precio en una flor quieta, el comparador de cositas y las guías por onda.'),
            ('precios de bazar (drop v020, clásica)', 'brands/cositas-lindas-co/drop-v020.html', 'La góndola en el header: diez cositas en dos estantes con su precio colgado, combos de a tres y el simulador para dilapidar el sueldo.'),
            ('el verano se agota (drop v019, clásica)', 'brands/cositas-lindas-co/drop-v019.html', 'La valija en el pasto y una barra negra con la cuenta regresiva y cuántas quedan. Lo que se agota primero, la góndola y los drops.'),
            ('el verano en tres fotos (drop v018, clásica)', 'brands/cositas-lindas-co/drop-v018.html', 'Tres polaroids derechitas sobre la mesa lila, las fechas para regalar y veinte cositas con precio.'),
            ('dilapido mi sueldo (drop v017, clásica)', 'brands/cositas-lindas-co/drop-v017.html', 'El drop 02 en un bento: cuenta regresiva, cuatro cositas con precio, filtros por plata y el simulador para dilapidar el sueldo sin culpa.'),
            ('la tienda entera en una pantalla (drop v016, clásica)', 'brands/cositas-lindas-co/drop-v016.html', 'Cositas lindas, en grande. Las cinco más buscadas con precio en la primera pantalla y un buscador de regalos de dos preguntas.'),
            ('regalos para toda tu gente (drop v015, clásica)', 'brands/cositas-lindas-co/drop-v015.html', 'Tres fotos, tres cositas, y las guías de regalo como menú: para mamá, la abuela, tu amiga, tu pareja, la oficina y vos.'),
            ('el ticket de la vergüenza (drop v014, clásica)', 'brands/cositas-lindas-co/drop-v014.html', 'El cuellito en lila y lima, la góndola con veinte cositas y el ticket de todo lo que no deberías comprarte (y vas a comprar).'),
            ('el brisa en el cielo (drop v013, clásica)', 'brands/cositas-lindas-co/drop-v013.html', 'El Brisa sobre una columna en el cielo: teclas de antes, aire de ahora. Veinte cositas con precio, guías de regalo y el club.'),
            ('la botellita (drop v012, juego)', 'brands/cositas-lindas-co/drop-v012.html', 'Girá la botella: donde apunta, 20% menos. La góndola, ofertas relámpago, juegos, la ruleta y cositas puntos.'),
            ('compra en grupo (drop v011, juego)', 'brands/cositas-lindas-co/drop-v011.html', 'Sumá amigas y baja el precio: la brisita con hasta 25% menos para todas. La góndola, juegos, la ruleta y cositas puntos.'),
            ('plinko cosita (drop v010, juego)', 'brands/cositas-lindas-co/drop-v010.html', 'Soltá la bolita, rebota y donde para ganás: puntos, envío gratis o hasta 25% OFF. La góndola, la ruleta y cositas puntos.'),
            ('el precio justo (drop v009, juego)', 'brands/cositas-lindas-co/drop-v009.html', 'Adiviná el precio de una cosita por día y llevátela con hasta 25% menos. La góndola, la ruleta, juegos y cositas puntos.'),
            ('relámpago hasta las 00 h (drop v008, juego)', 'brands/cositas-lindas-co/drop-v008.html', 'Tres precios relámpago que se terminan a la medianoche, la góndola con veinte cositas, juegos, la ruleta y cositas puntos.'),
            ('abrí la cajita (drop v007, juego)', 'brands/cositas-lindas-co/drop-v007.html', 'Tres cajitas con una cosita con descuento adentro: elegís una. La góndola, ofertas relámpago, la ruleta y cositas puntos.'),
            ('memoria de cositas (drop v006, juego)', 'brands/cositas-lindas-co/drop-v006.html', 'Un juego de memoria con cositas: seis pares, diez movimientos, 300 puntos. Y la góndola, ofertas relámpago y la ruleta.'),
            ('bingo de cositas (drop v005, juego)', 'brands/cositas-lindas-co/drop-v005.html', 'Un bingo con fotos de cositas: doce bolillas por día, línea completa con 20% OFF. La góndola, la ruleta y cositas puntos.'),
            ('la grúa de cositas (drop v004, juego)', 'brands/cositas-lindas-co/drop-v004.html', 'La grúa de peluches pero con cositas: mové, bajá y lo que agarrás te lo llevás con 25% menos. Y la góndola, la ruleta y los puntos.'),
            ('raspá y ganá (drop v003, juego)', 'brands/cositas-lindas-co/drop-v003.html', 'Una raspadita gigante con un descuento de verdad por día, la góndola con veinte cositas, la ruleta y cositas puntos.'),
            ('La tienda que es un juego (drop v002)', 'brands/cositas-lindas-co/drop-v002.html', 'La segunda tienda de drops, como un juego: la ruleta salta como ventana al entrar, misiones, monedas, cajitas sorpresa y ofertas relámpago.'),
            ('La tienda de drops (v001)', 'brands/cositas-lindas-co/drop-v001.html', 'La tienda como máquina de drops: palabra que cambia de color, ocho drops que se apilan, la góndola con veinte cositas, ruleta, pop-up de descuento, la fila, el test y el infomercial, todo en teléfono.'),
            ('El lanzamiento, todo junto (v001)', 'brands/cositas-lindas-co/socio-v001.html', 'Presentación para el socio: la tienda en video, la estrategia, los drops con sus historias y campañas, siete feeds, dieciocho anuncios, dieciocho mails, dieciocho headers, el museo de las cositas, las dos tiendas de drops en fotos y la puerta falsa, en teléfonos y compu.')]),
        ('kit', 'Kit de lanzamiento', [
            ('Newsletter · seis mails (v001)', 'brands/cositas-lindas-co/newsletter-v001.html', 'Lanzamiento, campaña, reservas de enero, regalos, bienvenida al club y última llamada, en la compu y en el teléfono.'),
            ('Instagram · siete feeds (v001)', 'brands/cositas-lindas-co/instagram-v001.html', 'Siete grids de doce posts en el perfil, con el orden de publicación, cuatro carruseles y posts sueltos.'),
            ('Historias y destacadas (v001)', 'brands/cositas-lindas-co/historias-v001.html', 'Seis caminos de tres historias con stickers, y cinco juegos de tapas de destacadas hechas con la flor.'),
            ('Anuncios · seis caminos (v001)', 'brands/cositas-lindas-co/ads-v001.html', 'Feed, historia y cuadrado de cada anuncio, con texto, título, botón y público.'),
            ('Headers para la web (v001)', 'brands/cositas-lindas-co/headers-v001.html', 'Seis direcciones para el principio de la tienda, en compu y teléfono. Solo diseño.')]),
        ('estrategia', 'Estrategia de apertura', [
            ('Plan para vender ya (v001)', 'brands/cositas-lindas-co/plan-v001.html', 'La mirada de socia: qué cambiaría de la estrategia, diez días para la primera venta antes de Navidad y las tres decisiones que faltan.'),
            ('Apertura, testeo y KPIs (v001)', 'brands/cositas-lindas-co/estrategia-v001.html', 'Para el socio: las cuatro semanas de apertura, la escalera de testeo, doce KPIs con umbrales, la cuenta de cuánto gastar y cómo recomprar rápido si un producto pica.')]),
    ]),
    ('cositas-marca', 'Marca', 'Marca', 'Cositas Lindas Co.: el caso de marca y el manual.', 'otras', [
        ('caso', 'Presentación de marca', [
            ('Presentación de marca', 'brands/cositas-lindas-co/presentacion-de-marca.html', 'El caso completo de la marca, plato por plato: las tiendas, los seis caminos de portada, la intro, las animaciones, el logo, la tipografía, el color, redes, mails y mockups de calle, packaging y bandera. Este es el link para mostrar.'),
            ('Caso de marca v002', 'brands/cositas-lindas-co/caso-v002.html', '(archivo) Segunda versión: 15 portadas limpias, los seis caminos de portada con foto grande, la intro de barras, un tablero de animaciones, anillos que se expanden, seis mails y más mockups (tablet, teléfonos, marquesina, subte, medianera).'),
            ('Caso de marca v001', 'brands/cositas-lindas-co/caso-v001.html', '(archivo) La presentación completa, plato por plato: logo, tipografía, color, afiches, las dos tiendas, redes, componentes y mockups de calle, packaging y bandera.')]),
        ('manual', 'Manual de marca', [
            ('Manual de marca', 'brands/cositas-lindas-co/manual-v001.html', 'Idea, nombre, logo, color, tipografía, gráfica, tono de voz y el primer producto.')]),
    ]),
    ('otras', 'Próximas marcas', 'Próximas marcas', 'Asado, las marcas que vienen y el research de productos.', 'otras', [
        ('asado', 'Asado · marca #2', [
            ('Asado · caso completo', 'brands/asado-kit/caso-asado-v001.html', 'Marca #2 desde cero.')]),
        ('proximas', 'Próximas marcas', [
            ('Próximas marcas', 'company/proximas-marcas-v001.html', 'Las que vienen.'),
            ('Primer vistazo', 'company/primer-vistazo-v001.html', 'El primer vistazo a cada una.'),
            ('Research de productos', 'index.html#products', 'El research en la home.')]),
    ]),
]


# Only two brands (owner 2026-12-02: "Marcas solo tendría INU y Cositas"; each brand keeps its own studies).
# Brand first (owner 2026-12-02: "en el brand machine puedas elegir la marca también... con color"). Every theme
# belongs to one brand; the menus show the brand selector first and then only that brand's themes.
# (brand id, name, short name, colour, ink on the colour, one line, [theme ids], flat: list every page in the pill)
BRANDS = [
    ('inu', 'INU by ikon', 'INU', '#7B93FF', '#0B0B2A', 'Correas y paseo: marca, campañas, redes, fotos, web, negocio y sus estudios.',
     ['marca', 'campanas', 'redes', 'fotos', 'web', 'negocio', 'herramientas', 'otras'], False),
    ('cositas', 'Cositas Lindas Co.', 'Cositas', '#EA7FA8', '#2A0716', 'Objetos lindos: estudio de mercado, tienda, redes y marca.',
     ['cositas-mercado', 'cositas-tienda', 'cositas-redes', 'cositas-marca'], True),
]
THEME_BY_ID = {t[0]: t for t in THEMES}
BRAND_OF = {tid: b for b in BRANDS for tid in b[6]}
assert sorted(THEME_BY_ID) == sorted(BRAND_OF), 'every theme needs exactly one brand'


def brand_themes(b):
    return [THEME_BY_ID[tid] for tid in b[6]]

CSS = """
*{box-sizing:border-box}body{margin:0;background:#F3F3F5;color:#111;font-family:Poppins,system-ui,sans-serif;line-height:1.5}
a{color:inherit}.wrap{max-width:1360px;margin:0 auto;padding:0 clamp(16px,4vw,56px)}
.top{display:flex;justify-content:space-between;align-items:center;padding:22px 0;font-size:.8rem}@media (max-width:760px){.top{font-size:1rem}}
.top a{text-decoration:none}.top .v{opacity:.6}
.brands{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}
.brands a{display:inline-flex;align-items:center;gap:.55em;font-size:.9rem;font-weight:500;text-decoration:none;background:#fff;border-radius:99px;padding:.45em 1.1em .45em .8em;box-shadow:0 1px 2px rgba(0,0,0,.06)}
.brands a i{width:.8em;height:.8em;border-radius:50%;background:var(--c)}
.brands a.on{background:var(--c);color:var(--i);box-shadow:0 4px 14px rgba(0,0,0,.12)}.brands a.on i{background:var(--i)}
.themes{display:flex;flex-wrap:wrap;gap:6px;margin:4px 0 0}
.themes a{font-size:.78rem;text-decoration:none;border:1px solid #111;border-radius:99px;padding:.3em .9em}
.themes a.on{background:var(--c,#111);color:var(--i,#fff);border-color:var(--c,#111)}
header.intro .bn{justify-self:start;font-size:.75rem;font-weight:600;letter-spacing:.06em;text-transform:uppercase;background:var(--c);color:var(--i);border-radius:99px;padding:.3em .9em}
header.intro{padding:clamp(24px,5vw,64px) 0 18px;display:grid;gap:14px;max-width:900px}
header.intro h1{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:clamp(3rem,9vw,7rem);line-height:.86;margin:0}
header.intro p{margin:0;max-width:62ch;color:#333}
.cats{position:sticky;top:0;z-index:5;background:#F3F3F5;display:flex;flex-wrap:wrap;gap:8px;padding:12px 0;border-bottom:1px solid #ddd}
.cats a{font-size:.8rem;text-decoration:none;background:#fff;border-radius:99px;padding:.4em 1em}
.cat{padding:clamp(28px,5vw,64px) 0;border-bottom:1px solid #ddd}
.cat h2{font-family:Anton,Impact,sans-serif;text-transform:uppercase;font-weight:400;font-size:clamp(2rem,5vw,3.4rem);line-height:.9;margin:0 0 18px}
.lead{display:grid;grid-template-columns:minmax(0,2fr) minmax(0,1fr);gap:22px;align-items:start}
@media (max-width:900px){.lead{grid-template-columns:1fr}}
.prev{border-radius:12px;overflow:hidden;background:#fff;box-shadow:0 14px 40px rgba(0,0,0,.08)}
.prev .bar{display:flex;align-items:center;gap:6px;padding:8px 12px;background:#ececec;font-size:.72rem;color:#666}
.prev .bar i{width:9px;height:9px;border-radius:50%;background:#d0d0d0}
.prev .vp{position:relative;aspect-ratio:16/10;overflow:hidden;background:#f6f6f6}
.prev iframe{position:absolute;left:0;top:0;width:1440px;height:900px;border:0;transform-origin:0 0;pointer-events:none}
.prev .wait{position:absolute;inset:0;display:grid;place-items:center;font-size:.8rem;color:#888}
.info h3{margin:0 0 6px;font-size:1.25rem}.info p{margin:0 0 14px;color:#444}
.btn{display:inline-block;padding:.6em 1.2em;border-radius:99px;background:#111;color:#fff;text-decoration:none;font-size:.85rem}
.arch{margin-top:22px;display:grid;gap:12px;grid-template-columns:repeat(auto-fill,minmax(240px,1fr))}
.arch a{display:block;background:#fff;border-radius:10px;padding:14px 16px;text-decoration:none}
.arch img{display:block;width:calc(100% + 32px);margin:-14px -16px 12px;aspect-ratio:16/10;object-fit:cover;border-radius:10px 10px 0 0}
.arch b{display:block;font-size:.95rem}.arch span{font-size:.8rem;color:#666}
.arch .n{font:600 .66rem/1 Poppins;letter-spacing:.08em;text-transform:uppercase;color:#999;display:block;margin-bottom:6px}
footer{padding:40px 0 120px;font-size:.8rem;color:#666}
"""

JS = """
(function(){
  function fit(){document.querySelectorAll('.prev .vp').forEach(function(v){var f=v.querySelector('iframe');if(f)f.style.transform='scale('+(v.clientWidth/1440)+')';});}
  var io='IntersectionObserver' in window?new IntersectionObserver(function(es){es.forEach(function(e){if(!e.isIntersecting)return;var v=e.target;
    if(v.querySelector('iframe'))return;var f=document.createElement('iframe');f.loading='lazy';f.src=v.getAttribute('data-src');f.title=v.getAttribute('data-title')||'';
    f.setAttribute('tabindex','-1');v.appendChild(f);fit();io.unobserve(v);});},{rootMargin:'300px'}):null;
  document.querySelectorAll('.prev .vp').forEach(function(v){if(io)io.observe(v);});
  window.addEventListener('resize',fit);
})();
"""


def esc(s):
    return html.escape(s, quote=True)


def theme_page(t):
    tid, label, title, line, anchor, cats = t
    up = '../'
    br = BRAND_OF[tid]
    brands = ''.join(f'<a href="{x[6][0]}.html" style="--c:{x[3]};--i:{x[4]}"{" class=on aria-current=true" if x[0] == br[0] else ""}><i></i>{esc(x[1])}</a>' for x in BRANDS)
    themes = ''.join(f'<a href="{x[0]}.html"{" class=on" if x[0] == tid else ""}>{esc(x[1])}</a>' for x in brand_themes(br))
    chips = ''.join(f'<a href="#{c[0]}">{esc(c[1])}</a>' for c in cats)
    body = ''
    for cid, ctitle, items in cats:
        h0, href0, l0 = items[0]
        prev = (f'<div class="prev"><div class="bar"><i></i><i></i><i></i><span>{esc(href0)}</span></div>'
                f'<div class="vp" data-src="{up}{href0}" data-title="Vista previa: {esc(h0)}"><div class="wait">Cargando vista previa…</div></div></div>')
        info = (f'<div class="info"><span class="n">Lo más nuevo</span><h3>{esc(h0)}</h3><p>{esc(l0)}</p>'
                f'<a class="btn" href="{up}{href0}">Abrir</a></div>')
        arch = ''
        if len(items) > 1:
            idx = shots_index()
            def thumb(h):
                f = idx.get(h.split('#')[0]) or []
                return f'<img src="{up}{f[0]["src"]}" alt="" loading="lazy">' if f else ''
            arch = '<div class="arch">' + ''.join(
                f'<a href="{up}{h}">{thumb(h)}<span class="n">{"También" if i < 2 and "archivo" not in (n + l).lower() else "Archivo"}</span><b>{esc(n)}</b><span>{esc(l)}</span></a>'
                for i, (n, h, l) in enumerate(items[1:])) + '</div>'
        body += f'<section class="cat" id="{cid}"><h2>{esc(ctitle)}</h2><div class="lead">{prev}{info}</div>{arch}</section>'
    doc = f"""<!doctype html>
<html lang="es-AR"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Brand Machine · {esc(br[1])} · {esc(title)}</title><meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Anton&family=Poppins:wght@400;500;600&display=swap" rel="stylesheet">
<style>{CSS}</style></head>
<body><div class="wrap">
<div class="top"><a href="{up}index.html">← Brand Machine</a><span class="v">{esc(br[1])} · {esc(title)}</span></div>
<nav class="brands" aria-label="Marca">{brands}</nav>
<nav class="themes" aria-label="Temas de {esc(br[1])}" style="--c:{br[3]};--i:{br[4]}">{themes}</nav>
<header class="intro"><span class="bn" style="--c:{br[3]};--i:{br[4]}">{esc(br[1])}</span><h1>{esc(title)}</h1><p>{esc(line)} Lo más nuevo arriba con vista previa; las versiones anteriores, debajo, como archivo.</p></header>
<nav class="cats" aria-label="Categorías">{chips}</nav>
{body}
<footer>Cada tema junta sus páginas: nada se borró, solo se ordenó. Las páginas viejas siguen abiertas desde acá.</footer>
</div>
<script>{JS}</script><script src="{up}hub/nav.js?v=5" data-pos="bottom" defer></script></body></html>"""
    (OUT / f'{tid}.html').write_text(doc, encoding='utf-8')
    return f'secciones/{tid}.html'


def write_home_menu():
    """index.html top menu, brand first: one coloured entry per brand; its dropdown holds only that brand's themes
    (and, for a flat brand like Cositas, the newest page of each category so the market study is one click away)."""
    idx = ROOT / 'index.html'
    h = idx.read_text(encoding='utf-8')
    groups = ''
    for bid, name, short, col, ink, line, tids, flat in BRANDS:
        sub = ''
        for t in (THEME_BY_ID[x] for x in tids):
            sub += f'<a href="secciones/{t[0]}.html"><b>{esc(t[1])}</b></a>'
            if flat:
                sub += ''.join(f'<a class="pg" href="{c[2][0][1]}">{esc(c[2][0][0])}</a>' for c in t[5])
        groups += (f'<div class="mg mg-b" style="--bc:{col};--bi:{ink}"><a href="secciones/{tids[0]}.html" data-brand="{bid}">'
                   f'<i></i>{esc(name)}</a><div class="sub"><div>{sub}</div></div></div>')
    new = f'<nav id="nav" aria-label="Marcas">{groups}</nav>'
    h, n = re.subn(r'<nav id="nav" aria-label="(?:Secciones|Marcas)">.*?</nav>', lambda m: new, h, count=1, flags=re.S)
    assert n == 1, 'home menu not found'
    toc = '<nav class="toc block" aria-label="Grupos">\n' + ''.join(
        f'  <a href="secciones/{t[0]}.html" style="--bc:{BRAND_OF[t[0]][3]}"><span class="label">{esc(BRAND_OF[t[0]][2])}</span><b>{esc(t[1])}</b></a>\n'
        for b in BRANDS for t in brand_themes(b)) + '</nav>'
    h = re.sub(r'<nav class="toc block" aria-label="Grupos">.*?</nav>', lambda m: toc, h, count=1, flags=re.S)
    idx.write_text(h, encoding='utf-8')


def shots_index():
    f = ROOT / 'hub' / 'shots' / 'index.json'
    import json
    return json.loads(f.read_text()) if f.exists() else {}


def pick_shots(theme, n=4, idx=None):
    """one crop per page (newest first, across the categories), then second crops, until n"""
    idx = idx if idx is not None else shots_index()
    pages = []
    for cid, ctitle, items in theme[5]:
        for (t, h, l) in items:
            f = h.split('#')[0]
            if f in idx and idx[f] and not idx[f][0].get('fallback') and (f, t) not in pages:  # only real pieces, no text headers
                pages.append((f, t))
    out = []
    for k in range(8):
        for f, t in pages:
            if len(out) >= n:
                return out
            if len(idx[f]) > k and not any(o[1] == idx[f][k]['src'] for o in out):
                out.append((t, idx[f][k]['src'], f))
    return out


# hand-picked, good-quality thumbnails per theme (photos and clean crops only; themes without visuals show none)
B_ = 'brands/inu-by-ikon/'
C_ = 'brands/cositas-lindas-co/'
ROW_THUMBS = {
    'marca': [B_ + 'fotos-v3/_thumbs/53-logo-caja-felpudo.jpg', B_ + 'fotos-v3/_thumbs/57-tag-metal-inu.jpg', B_ + 'fotos-v3/_thumbs/77-mockup-pins.jpg', B_ + 'fotos-v3/_thumbs/80-buzo-humano.jpg'],
    'campanas': ['hub/shots/brands-inu-by-ikon-campanas-surreales-v001-0.jpg', 'hub/shots/brands-inu-by-ikon-campanas-surreales-v001-1.jpg', 'hub/shots/brands-inu-by-ikon-campanas-surreales-v001-2.jpg', B_ + 'pinterest/_thumbs/81-ronda-de-mate.jpg'],
    'redes': ['hub/shots/brands-inu-by-ikon-stories-v003-0.jpg', 'hub/shots/brands-inu-by-ikon-stories-v003-1.jpg', 'hub/shots/brands-inu-by-ikon-stories-v003-3.jpg', 'hub/shots/brands-inu-by-ikon-stories-v002-0.jpg'],
    'fotos': [B_ + 'images/_thumbs/17-poodle-sky.jpg', B_ + 'images/_thumbs/63-sheepdog-stack-pink.jpg', B_ + 'images/_thumbs/31-dalmatian-jump-cobalt.jpg', B_ + 'images/_thumbs/69-basset-ears-sky.jpg'],
    'cositas-mercado': [C_ + 'media/fotos/color-beige.jpg', C_ + 'media/fotos/color-verde.jpg', C_ + 'media/productos/cuellito-trio.jpg', C_ + 'media/fotos/par.jpg'],
    'cositas-tienda': [C_ + 'media/fotos/te.jpg', C_ + 'media/productos/brisita-mano.jpg', C_ + 'media/productos/cuellito-hombro.jpg', C_ + 'media/fotos/peluqueria.jpg'],
    'cositas-redes': [C_ + 'media/s/brisa-tenista-abuela-v.jpg', C_ + 'media/s/pinzita-barman-de-dia-v.jpg', C_ + 'media/s/llaverito-peluca-roja-v.jpg', C_ + 'media/s/cuellito-aerobics-lunar-v.jpg'],
    'cositas-marca': [C_ + 'media/mockups/box.jpg', C_ + 'media/mockups/bag.jpg', C_ + 'media/mockups/card.jpg', C_ + 'media/mockups/tote.jpg'],
    'web': ['hub/shots/brands-inu-by-ikon-heroes-v004-0.jpg', 'hub/shots/brands-inu-by-ikon-heroes-v004-1.jpg', 'hub/shots/brands-inu-by-ikon-heroes-v002-1.jpg', 'hub/shots/brands-inu-by-ikon-heroes-v002-0.jpg'],
}
GALLERY_CSS = (".xg{margin:var(--gap,24px) 0}.xr{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,2.2fr) auto;gap:20px;align-items:center;padding:16px 0;border-top:1px solid #ddd;text-decoration:none;color:inherit}"
               ".xr h3{font-family:Anton,Impact,sans-serif;font-weight:400;text-transform:uppercase;font-size:clamp(1.5rem,2.6vw,2.2rem);margin:0 0 4px;line-height:.95}"
               ".xr p{margin:0;font-size:.85rem;color:#555;max-width:34ch}"
               ".xr .th{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:8px}.xr .th img{display:block;width:100%;aspect-ratio:4/3;object-fit:cover;object-position:50% 22%;border-radius:8px;background:#e9e7e2}"
               ".xr .go{font-size:.85rem;white-space:nowrap}"
               ".xb{display:flex;flex-wrap:wrap;align-items:center;gap:.4rem 1rem;padding:28px 0 12px}.xb span{background:var(--bc);color:var(--bi);border-radius:99px;padding:.35em 1em;font-weight:600;font-size:.9rem}.xb p{margin:0;font-size:.85rem;color:#555}"
               "@media (max-width:760px){.xr{grid-template-columns:1fr}.xr .go{justify-self:start}}")


def write_home_gallery():
    """the home lists the eight themes as long rows: title, one line, four small good thumbnails, and a link to the theme page"""
    rows = ''
    for b in BRANDS:
        rows += f'<div class="xb" style="--bc:{b[3]};--bi:{b[4]}"><span>{esc(b[1])}</span><p>{esc(b[5])}</p></div>'
        for t in brand_themes(b):
            th = ''.join(f'<img src="{src}" alt="" loading="lazy">' for src in ROW_THUMBS.get(t[0], []) if (ROOT / src).is_file())
            rows += (f'<a class="xr" href="secciones/{t[0]}.html"><div><h3>{esc(t[1])}</h3><p>{esc(t[3])}</p></div>'
                     f'<div class="th">{th}</div><span class="go">Ver todo →</span></a>')
    block = (f'<!-- sec:gallery -->\n<section class="sec xg" id="explora"><style>{GALLERY_CSS}</style>'
             f'<div class="plate"><div class="top"><span class="idx">Todo lo que exploramos</span><span class="label">Por marca</span></div>'
             f'<h2>Todo lo que exploramos</h2><p>Primero la marca; cada fila abre su página con todas las versiones.</p></div>{rows}</section>\n<!-- /sec:gallery -->')
    idxf = ROOT / 'index.html'
    h = idxf.read_text(encoding='utf-8')
    if '<!-- sec:gallery -->' in h:
        h = re.sub(r'<!-- sec:gallery -->.*?<!-- /sec:gallery -->', lambda m: block, h, flags=re.S)
    else:
        a = h.index('<nav class="toc block" aria-label="Grupos">')
        b = h.index('</nav>', a) + len('</nav>')
        h = h[:b] + '\n' + block + h[b:]
    idxf.write_text(h, encoding='utf-8')


if __name__ == '__main__':
    OUT.mkdir(exist_ok=True)
    for t in THEMES:
        print('wrote', theme_page(t))
    write_home_menu()
    write_home_gallery()
    print('home menu and gallery updated')
