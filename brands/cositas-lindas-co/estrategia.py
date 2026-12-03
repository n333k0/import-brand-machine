"""Cositas Lindas Co. · plan de apertura, testeo, KPIs y recompra (2026-12-03), for the partner. Writes estrategia-v001.html.
Numbers come from the v003 research notes (Meta AR costs, validation thresholds, courier rules); the ones marked 'referencia' are rules of
thumb to replace with our own data after the first two weeks. Run:  python3 estrategia.py"""
from social import intro, path, page, P, m

def table(head, rows, cls='nl-t'):
    h = ''.join(f'<th>{x}</th>' for x in head)
    r = ''.join('<tr>' + ''.join(f'<td>{c}</td>' for c in row) + '</tr>' for row in rows)
    return f'<div class="tw-x"><table class="{cls}"><thead><tr>{h}</tr></thead><tbody>{r}</tbody></table></div>'

def cards(items, cls='st-c'):
    return f'<div class="{cls}">' + ''.join(f'<div><span class="mn">{a}</span><b>{b}</b><p>{c}</p></div>' for a, b, c in items) + '</div>'

R, A, V = '<i class="sem r">rojo</i>', '<i class="sem a">ámbar</i>', '<i class="sem v">verde</i>'

def build():
    body = ''
    # 1 · la apertura
    body += path(1, 'la apertura', 'Cuatro semanas, de calentar a escalar. El día 0 es cuando la tienda abre con stock; el kit de redes ya está armado para cada paso.', cards([
        ('semana −1 · calentar', 'que nos estén esperando', 'Feed "lanzamiento en doce" con pistas. Club Cosita con 10% (HOLACOSITA) para juntar lista. 15 a 20 creadoras chicas '
         '(2 a 15 mil seguidores) con una cosita de regalo y su propio código. Catálogo de WhatsApp Business cargado.'),
        ('día 0 · abrir', 'abrir con ruido y poca plata', 'Mail "llegaron las cositas", historias de lanzamiento y los 12 posts. Anuncios solo a gente que ya nos conoce '
         '(seguidores, visitas, lista): unos USD 10 por día. Stock real a la vista, sin inventar escasez.'),
        ('semanas 1–2 · aprender', 'probar los seis anuncios', 'Cada camino de anuncios (precio, reseña, sin luz, combo, foto real) con USD 100 a 250 durante 5 a 7 días, '
         'al público frío. Se mide todo con la tabla de KPIs. Mail de campaña y de regalos.'),
        ('semanas 3–4 · escalar o cortar', 'plata a lo que funciona', 'Lo que pasa los umbrales sube 20% de presupuesto cada 3 días; lo que no, se apaga. '
         'Puerta falsa del reloj flip y el espejito para el drop de enero. Mail de última llamada al cerrar la tanda.')]), 'mostaza')
    # 2 · el testeo
    ladder = table(['paso', 'qué mide', 'cuánto cuesta', 'pasa si…', 'no pasa si…'], [
        ['1 · encuesta en historias', 'si les gusta (orientativo)', 'gratis', 'gana claro una opción', 'empate o pocas respuestas'],
        ['2 · puerta falsa (reservar sin pagar)', 'intención de compra', 'gratis + tráfico', f'{V} 8% o más de las visitas reserva', f'{R} menos de 3%'],
        ['3 · anuncio de prueba', 'si el público frío hace clic', 'USD 100–250, 5–7 días', f'{V} clic en el link 1% o más · agrega al carrito más de 5%', f'{R} clic menos de 0,5% o carrito menos de 2%'],
        ['4 · lista → compra', 'si los que reservaron pagan', 'el mail', f'{V} 8 a 15% compra', f'{R} menos de 5%'],
        ['5 · preventa pagada (72 h)', 'la única prueba de verdad', 'nada: paga el cliente', 'cubre el pedido mínimo a la fábrica', 'no cubre: se devuelve el 100% en 72 h']])
    body += path(2, 'el testeo', 'Una escalera: cada paso cuesta un poco más y prueba algo más cierto. Un producto nuevo sube un escalón solo si pasó el anterior. '
                 'Sirve igual para las cinco cositas de hoy (pasos 3 y 4) y para las de enero (todos).', ladder +
                 '<p class="note">Referencias de Argentina, noviembre de 2026: el clic en Meta sale cerca de USD 0,90 y mil impresiones cerca de USD 8. Con 200 a 300 clics por prueba alcanza para decidir.</p>', 'papel')
    # 3 · KPIs
    k = table(['qué', 'cómo se calcula', R, A, V, 'dónde se mira'], [
        ['<b>clic en el anuncio</b>', 'clics en el link ÷ impresiones', 'menos de 0,8%', '0,8 a 1,2%', '1,5% o más', 'Meta Ads'],
        ['<b>costo por clic</b>', 'gasto ÷ clics', 'más de USD 1,5', 'USD 0,9 a 1,5', 'menos de USD 0,9', 'Meta Ads'],
        ['<b>agregan al carrito</b>', 'carritos ÷ visitas', 'menos de 2%', '2 a 5%', 'más de 5%', 'tienda + píxel'],
        ['<b>compran</b>', 'pedidos ÷ visitas', 'menos de 0,8%', '0,8 a 2%', 'más de 2% (referencia)', 'tienda'],
        ['<b>ticket promedio</b>', 'facturación ÷ pedidos', 'menos de $30.000', '$30.000 a $50.000', 'más de $50.000 (envío gratis)', 'tienda'],
        ['<b>pedidos con combo o 2 iguales</b>', 'pedidos con descuento por cantidad ÷ pedidos', 'menos de 10%', '10 a 25%', 'más de 25%', 'tienda'],
        ['<b>ROAS</b>', 'ventas de anuncios ÷ gasto', 'debajo del mínimo', 'entre el mínimo y 1,3 × mínimo', 'más de 1,3 × mínimo', 'Meta + calculadora'],
        ['<b>costo por venta (CAC)</b>', 'gasto ÷ ventas por anuncios', 'mayor al margen', 'entre 60 y 100% del margen', 'menos de 60% del margen', 'calculadora'],
        ['<b>reservas</b>', 'reservas ÷ visitas a la puerta falsa', 'menos de 3%', '3 a 8%', '8% o más', 'formulario'],
        ['<b>se vende la tanda</b>', 'vendidos ÷ stock inicial, en 14 días', 'menos de 15%', '15 a 30%', '30% o más: pica', 'planilla de stock'],
        ['<b>reseñas</b>', 'promedio de estrellas', 'menos de 4', '4 a 4,5', '4,5 o más', 'tienda'],
        ['<b>cambios y devoluciones</b>', 'devueltos ÷ vendidos', 'más de 8%', '5 a 8%', 'menos de 5%', 'WhatsApp + planilla']])
    body += path(3, 'qué medimos', 'Doce números, en el orden del recorrido: del anuncio a la reseña. Se miran todos los lunes en una planilla; '
                 'en dos semanas cambiamos las referencias por las nuestras.', k, 'pileta')
    # 4 · calculadora de margen
    calc1 = ('<div class="calc" id="calc-a"><div class="calc-in">'
             '<label>precio de venta<input type="number" data-k="p" value="44900"></label>'
             '<label>costo puesto en Argentina (por unidad)<input type="number" data-k="c" value="18000"></label>'
             '<label>envío que pagamos nosotros<input type="number" data-k="e" value="0"></label>'
             '<label>comisión de cobro y cuotas (%)<input type="number" data-k="f" value="10"></label>'
             '<label>caja, moño y tarjeta<input type="number" data-k="k" value="1200"></label></div>'
             '<div class="calc-out"><div><span class="mn">margen por venta</span><b data-o="mg">–</b></div><div><span class="mn">lo máximo que puede costar conseguir una venta</span><b data-o="cac">–</b></div>'
             '<div><span class="mn">ROAS mínimo para no perder</span><b data-o="roas">–</b></div><div><span class="mn">ROAS para escalar (1,3 ×)</span><b data-o="roas2">–</b></div></div></div>'
             '<p class="note">El costo puesto incluye fábrica, flete, impuestos y courier: en el estudio da cerca de 1,6 a 1,8 veces el precio de fábrica en dólares. '
             'Los valores que vienen cargados son de ejemplo: poné los de la proforma de GZ Yunmai.</p>')
    body += path(4, 'cuánto podemos gastar', 'La cuenta que decide si un anuncio gana plata. Si el ROAS de Meta queda debajo del mínimo, cada venta nos cuesta.', calc1, 'crema')
    # 5 · si pica, traer rápido
    rules = cards([
        ('cuándo decimos que pica', 'regla de los 14 días', 'Vende 30% o más de su stock en 14 días con ROAS arriba del mínimo, o la puerta falsa pasa el 8% de reservas. Con una de las dos, se recompra.'),
        ('antes de abrir', 'la segunda tanda ya negociada', 'Con GZ Yunmai: precio por cantidad, pedido mínimo, tiempo de fábrica y proforma lista para firmar. La muestra aprobada queda como modelo para controlar.'),
        ('la plata', 'caja para una recompra', 'Separar desde el día 0 lo que cuesta una tanda igual a la primera. Si pica, se paga ese día, sin esperar a vender todo.'),
        ('el viaje', 'avión ahora, barco después', 'Courier o consolidado aéreo: hasta USD 3.000 de fábrica por envío, 7 a 15 días de viaje, baterías de litio declaradas. '
         'Después de dos recompras seguidas del mismo producto, probar barco para el volumen y dejar el avión para reponer.'),
        ('la preventa', 'que el cliente financie la tanda 2', 'Mientras viaja, el producto se vende en preventa con fecha: el que paga hoy recibe primero. Si el lote no sale, se devuelve el 100% en 72 h.'),
        ('el aviso', 'nunca quedarse sin', 'Se pide cuando los días de stock que quedan son menos que el tiempo de reposición más dos semanas de colchón. La calculadora lo dice.')])
    calc2 = ('<div class="calc" id="calc-b"><div class="calc-in">'
             '<label>stock que queda<input type="number" data-k="s" value="60"></label>'
             '<label>unidades vendidas<input type="number" data-k="v" value="42"></label>'
             '<label>en cuántos días<input type="number" data-k="d" value="14"></label>'
             '<label>stock inicial de la tanda<input type="number" data-k="i" value="100"></label>'
             '<label>días de reposición (pago + fábrica + viaje + aduana)<input type="number" data-k="l" value="30"></label>'
             '<label>colchón (días)<input type="number" data-k="b" value="14"></label></div>'
             '<div class="calc-out"><div><span class="mn">vende por día</span><b data-o="vd">–</b></div><div><span class="mn">días de stock que quedan</span><b data-o="dc">–</b></div>'
             '<div><span class="mn">¿pica?</span><b data-o="pica">–</b></div><div><span class="mn">pedir</span><b data-o="cuando">–</b></div>'
             '<div><span class="mn">cuánto pedir (para 45 días de venta al llegar)</span><b data-o="q">–</b></div></div></div>')
    body += path(5, 'si pica, traer cantidad rápido', 'Lo que hay que dejar listo antes de abrir para que la recompra salga en un día, y la calculadora que avisa cuándo pedir.',
                 rules + calc2, 'pasto')
    # 6 · el ritual
    body += path(6, 'el lunes', 'Una reunión de media hora por semana con la planilla abierta. Tres preguntas y una decisión por producto.', cards([
        ('1', '¿qué número está en rojo?', 'Se mira la tabla de KPIs de arriba para abajo: el primer rojo es el problema (si el clic está en rojo, no sirve mirar la conversión).'),
        ('2', '¿qué anuncio sube y cuál se apaga?', 'Arriba de 1,3 × el ROAS mínimo, +20% de presupuesto. Debajo del mínimo después de 1.000 impresiones y 3 días, se apaga.'),
        ('3', '¿hay que recomprar?', 'La calculadora de stock con las ventas de la semana. Si dice "pedir ya", se firma la proforma ese día.'),
        ('decisión', 'una por producto', 'Seguir, escalar, cortar o recomprar. Se anota en la planilla con la fecha, para aprender de las decisiones y no solo de los números.')], 'st-c st-4'), 'lila')
    js = r'''<script>(function(){function num(v){return Math.round(v).toLocaleString("es-AR")}
function c1(){var r=document.getElementById("calc-a"),g={};r.querySelectorAll("[data-k]").forEach(function(i){g[i.dataset.k]=+i.value||0});
var mg=g.p-g.c-g.e-g.k-g.p*g.f/100,o=function(k,t){r.querySelector('[data-o="'+k+'"]').textContent=t};
o("mg",mg>0?"$"+num(mg):"pierde $"+num(-mg));o("cac",mg>0?"$"+num(mg):"–");o("roas",mg>0?(g.p/mg).toFixed(2).replace(".",","):"–");o("roas2",mg>0?(1.3*g.p/mg).toFixed(2).replace(".",","):"–")}
function c2(){var r=document.getElementById("calc-b"),g={};r.querySelectorAll("[data-k]").forEach(function(i){g[i.dataset.k]=+i.value||0});
var o=function(k,t){r.querySelector('[data-o="'+k+'"]').textContent=t},vd=g.d?g.v/g.d:0,dc=vd?g.s/vd:Infinity,lim=g.l+g.b,st=g.i?g.v/g.i:0;
o("vd",vd.toFixed(1).replace(".",","));o("dc",isFinite(dc)?num(dc)+" días":"sin ventas");
o("pica",g.d<=14&&st>=.3?"sí: "+num(st*100)+"% en "+g.d+" días":(num(st*100)+"% en "+g.d+" días"));
o("cuando",!isFinite(dc)?"todavía no":dc<=lim?"ya":"en "+num(dc-lim)+" días");
var q=Math.max(0,vd*(g.l+45)-g.s);o("q",num(q)+" unidades")}
document.querySelectorAll("#calc-a input").forEach(function(i){i.addEventListener("input",c1)});document.querySelectorAll("#calc-b input").forEach(function(i){i.addEventListener("input",c2)});c1();c2()})();</script>'''
    page('estrategia-v001.html', 'Cositas Lindas Co. · apertura, testeo y KPIs', 'El plan de apertura, la escalera de testeo, doce KPIs con umbrales y cómo recomprar rápido cuando un producto pica.',
         intro('para el socio · estrategia', 'abrir, probar, medir y traer más', 'Cómo abrimos, cómo probamos cada producto antes de gastar, qué números miramos y qué dejamos listo para recomprar '
               'en un día si algo pica. Con dos calculadoras para usar con los números reales.', ['apertura', 'testeo', 'KPIs', 'margen', 'recompra', 'el lunes']) + body, extra_js=js)

if __name__ == '__main__':
    build()
