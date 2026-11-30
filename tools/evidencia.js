/* Evidencia compartida: registro de fuentes, chips de estado, panel "Ver fuente",
   tabla "Supuestos y validación" y bloque "Preguntas que te pueden hacer".
   Los .md de research/ no se ven en GitHub Pages: por eso cada fuente trae su extracto acá. */
(function (root) {
  'use strict';
  var GTM = '../brands/inu-by-ikon/gtm-v001.html';
  var EST = { v: 'Verificado', e: 'Estimado', d: 'A confirmar con despachante', c: 'A confirmar con contador', s: 'Sin verificar', p: 'Valor propio', n: 'Propuesta, no construida', b: 'Construida' };

  /* c: nombre corto · t: título · h: link dentro del proyecto · u: URL original · f: fecha · x: extracto */
  var SRC = {
    'gtm-sup': { c: 'Plan INU', t: 'Plan INU v001 · Unit economics, "Fórmulas y supuestos"', h: GTM + '#numeros', f: '30-11-2026',
      x: 'FOB correa US$ 6,99 / 4,40 / 2,20 (conservador / base / optimista); portabolsitas 1,49 / 1,30 / 1,09; porta rastreador 0,66 / 0,50 / 0,35. Peso: correa 250 g, portabolsitas 50 g, porta rastreador 20 g (est.). Flete courier US$ 14 / 10 / 8 por kg (est., sin cotización). Derechos 20% (NCM 4201, sin verificar) y tasa de estadística 3%. IVA de importación: costo en conservador y base, crédito en optimista. Packaging kit US$ 2,00 / 1,50 / 1,00; correa 0,80 / 0,60 / 0,40. Tiendanube 2% / 2% / 0%. Cobro con cuotas 8% / 6,5% / 4,5% (est.). Subsidio de envío por kit ARS 6.000 / 4.500 / 3.000; por correa 2.500 / 1.500 / 0. IIBB + débitos y créditos 5% / 4,5% / 3,5%. Devoluciones 4% / 3% / 2%. CAC US$ 5 / 9 / 14. Formal marítimo: US$ 1,10 por kit entre flete LCL, despachante (~US$ 500) y puerto (~US$ 300) repartidos en 1.000 kits; IVA y percepciones como crédito. ARS = USD × 1.630.' },
    'gtm-kit': { c: 'Plan INU', t: 'Plan INU v001 · tabla "El Kit", escenario base', h: GTM + '#ue-kit', f: '30-11-2026',
      x: 'Precio ARS 68.000 · ingreso neto 56.198 · FOB US$ 6,20 · flete 3,20 · derechos 1,88 · tasa 0,28 · IVA no recuperado 2,43 · costo puesto US$ 13,99 (ARS 22.804) · contribución antes de pauta ARS 16.455 (29% del ingreso neto) · con CAC medio ARS 1.785 · múltiplo 3,0×. Formal marítimo: US$ 8,98, ARS 24.623, 4,6×, US$ 4,44 por kit inmovilizados en percepciones.' },
    'gtm-leash': { c: 'Plan INU', t: 'Plan INU v001 · tabla "Correa manos libres suelta"', h: GTM + '#ue-leash', f: '30-11-2026',
      x: 'Precio ARS 45.000 · ingreso neto 37.190 · FOB US$ 4,40 · flete 2,50 · costo puesto US$ 10,27 (ARS 16.739) · packaging 0,60 · subsidio de envío ARS 1.500 · contribución antes de pauta ARS 11.359 (31%) · con CAC medio −3.311.' },
    'gtm-oferta': { c: 'Plan INU', t: 'Plan INU v001 · Oferta y precios', h: GTM + '#oferta', f: '30-11-2026',
      x: 'El Kit (correa + portabolsitas + porta rastreador, en caja de regalo) ARS 68.000; por separado 79.000. Correa manos libres ARS 45.000. Packaging: caja impresa en Buenos Aires, US$ 1,50 por kit (est.). 3 cuotas sin interés en el kit; 5% menos por transferencia. Envío gratis en CABA desde ARS 60.000. "Todos son provisorios hasta tener el costo puesto real."' },
    'gtm-ops': { c: 'Plan INU', t: 'Plan INU v001 · Operaciones: tamaño del primer pedido e importación', h: GTM + '#operaciones', f: '30-11-2026',
      x: 'Lote 1: 280 correas, 240 portabolsitas, 240 porta rastreadores; alcanza para 240 kits y 40 correas sueltas. FOB US$ 1.664; costo puesto US$ 3.768. Un envío de courier admite 50 kg y US$ 3.000 FOB; el lote pesa 86,8 kg: dos envíos. Courier: 4–6 semanas desde la orden; formal: unos 3 meses, despachante ~US$ 500 y puerto ~US$ 300 por operación.' },
    'gtm-pres': { c: 'Plan INU', t: 'Plan INU v001 · Presupuesto a 6 meses', h: GTM + '#presupuesto', f: '30-11-2026',
      x: 'Tier base: total US$ 15.356. Costos que no vuelven con la venta: US$ 7.671 (todo menos stock vendible y su packaging; incluye pauta y kits regalados). Punto de equilibrio con margen de courier: 852 órdenes (÷ US$ 9,00 de contribución por orden, 65% kits y 35% correas); con importación formal, 565 (÷ US$ 13,59).' },
    'gtm-pauta': { c: 'Plan INU', t: 'Plan INU v001 · Pauta y reglas para cortar y escalar', h: GTM + '#gtm', f: '30-11-2026',
      x: 'Niveles: US$ 300 / 900 / 2.000 por mes. Pasa a escala con 3 compras o más en 7 días a un CAC de ARS 10.000 o menos. Nunca se sostiene una pieza con CAC arriba de ARS 16.000: es más que lo que deja el kit.' },
    'gtm-mercado': { c: 'Plan INU', t: 'Plan INU v001 · Mercado y mapa de precios', h: GTM + '#mercado', f: '30-11-2026',
      x: 'Correa genérica ARS 12–14 mil; soga 37–46 mil; Zee.Dog 82–89 mil (listados indexados de Mercado Libre, verificar a mano). El hueco es "con diseño, regalable, ARS 35–60 mil". El precio de las marcas artesanales locales no está verificado.' },
    'r02-courier': { c: 'research/02', t: 'research/02 · Reglas de importación: courier', h: '../index.html#import', f: '30-11-2026', u: 'https://www.afip.gob.ar/envios-internacionales/ingreso-envios-postales/monto-a-abonar.asp',
      x: 'RG 5608/2024 y Decreto 1065/2024: hasta US$ 3.000 FOB y 50 kg por envío. Courier comercial: sin límite de cantidad de envíos; pide datos biométricos y clave fiscal nivel 3; sin la franquicia de US$ 400: pagan los derechos generales. Para un responsable inscripto, el IVA pagado por courier suele ser difícil de tomar como crédito y termina siendo costo. Pregunta abierta para el despachante: si aplican percepciones en courier comercial.' },
    'r02-formal': { c: 'research/02', t: 'research/02 · Reglas de importación: impuestos en aduana', h: '../index.html#import', f: '30-11-2026',
      x: 'Impuestos en aduana: derecho de importación según el código NCM; tasa de estadística ~3%; IVA 21% (10,5% algunos bienes); percepción de IVA +20%; percepción de Ganancias 6%; percepción de IIBB. Las percepciones son pagos a cuenta que se acreditan después, pero inmovilizan caja. Derechos (no verificados): correas y collares (HS 4201) ~20%; silicona y plástico de cocina y hogar (3924) ~18–20%; fitness ~20%; lámparas LED ~18%. Bajas recientes: indumentaria 35→20%, juguetes 35→20%. El archivo abre con: "Confirmá cada tasa con un despachante antes del primer pedido".' },
    'r02-landed': { c: 'research/02', t: 'research/02 · Costo puesto: fletes y gastos fijos', h: '../index.html#import', f: '30-11-2026',
      x: 'Regla general: 2–3× FOB en productos baratos. Marítimo en contenedor compartido (LCL): ~US$ 80–200 por m³. Despachante: ~US$ 500 por embarque. Puerto y terminal: ~US$ 300 o más. Los costos fijos pesan más en los embarques chicos. Los consolidadores cobran por kg.' },
    'r02-ml': { c: 'research/02', t: 'research/02 · Mercado Libre: comisiones', h: '../index.html#import', f: '30-11-2026',
      x: 'Publicación Clásica ~11,8–15%, Premium hasta ~17%, más un cargo fijo en ítems baratos; las comisiones varían por provincia (no verificado en la página de Mercado Libre).' },
    'ml-blog': { c: 'Blog de terceros', t: 'Comisiones de Mercado Libre 2026 (blog de terceros, no oficial)', u: 'https://app.spomsolutions.com/blog/comisiones-mercadolibre-guia-2026', f: 'visto el 30-11-2026',
      x: 'Rango general 11,62–17,75% según categoría y provincia; categorías comparables 13,5–14% Clásica y 17,14% Premium. Cargo fijo por unidad: hasta ARS 14.999, 1.330; de 15.000 a 23.999, 2.740; de 24.000 a 32.999, 3.320; desde 33.000, ninguno (antes de IVA). No hay fila para accesorios de mascotas y la página oficial de ayuda no se pudo leer. Otro blog da cargos fijos distintos (~1.115 / 2.300 / 2.810).' },
    'r03': { c: 'research/03', t: 'research/03 · Oportunidades de producto', h: '../index.html#products', f: '30-11-2026',
      x: 'Correa de soga de diseño, convertible a manos libres: costo China US$ 0,70–2,20 (paracord 7–8,70); en Argentina, genérica ARS 12–14 mil, soga 37–46 mil, Zee.Dog 82–89 mil; sin trabas regulatorias. Portabolsitas US$ 1,09–1,49. Porta AirTag US$ 0,35–0,66. Bolso matero de diseño: US$ 2,83–3,39; ARS 11–40 mil, premium 96–132 mil; el bolso no tiene trabas, el termo pide ANMAT; la categoría mate tuvo 107 millones de búsquedas en Mercado Libre en 2025. Mercado Libre bloqueó el acceso automático: los precios salen de listados indexados y falta contar vendedores a mano.' },
    'r04': { c: 'research/04', t: 'research/04 · Biblioteca de anuncios y 12 candidatos', h: '../index.html#products', f: '30-11-2026',
      x: 'Cortina mosquitera magnética: costo China US$ 2,10–3,80; se vende a ARS 35–55 mil; cuatro o más anunciantes argentinos activos (Dreams Lift, fullshop.arg y otros); sin regulación; competencia de Temu alta. Guantes de asado resistentes al calor: US$ 2–4 (est.); Humocriollo sostiene 17 avisos a ARS 69.990; sin regulación; competencia media. Manta refrescante: US$ 2,80–3,99; ARS 62.897 (Tricas). Se leyó el texto de los avisos, no los videos. Las notas regulatorias no están verificadas.' },
    'r01': { c: 'research/01', t: 'research/01 · Valka Kukur y equivalentes en China', h: '../index.html#inu', u: 'https://www.valkakukur.com/', f: '30-11-2026',
      x: 'Valka Kukur (España): BODY crossbody €45; sets VIVID €110; portabolsitas €45. Equivalentes en Alibaba (FOB, indicativo): crossbody manos libres OEM con logo US$ 4,25–4,55 con mínimo de 1.000; manos libres ajustable 1,92–2,18 (mínimo 100); soga a medida 6,99–8,68; portabolsitas de silicona +US$ 1–3. Wild One (EE. UU.): correa hands-free US$ 48 (único precio chequeado de ese grupo).' },
    'bna': { c: 'Banco Nación', t: 'Banco Nación · cotizaciones', u: 'https://www.bna.com.ar/Personas', f: 'leído el 30-11-2026',
      x: 'Dólar billete: compra 1.580, venta 1.630. Dólar divisa: 1.601 / 1.610. Euro billete: 1.715 / 1.825. Euro divisa: 1.740,61 / 1.754,42.' },
    'mp': { c: 'Mercado Pago', t: 'Mercado Pago · costos de link de pago y cuotas', u: 'https://www.mercadopago.com.ar/herramientas-para-vender/link-de-pago', f: 'leído el 30-11-2026',
      x: 'Comisión por cobro: 6,29% con acreditación al instante; 4,39% a 10 días; 3,39% a 18 días; 1,49% a 35 días. Ofrecer cuotas sin interés suma, encima de esa comisión: 10,49% por 3 cuotas, 18,69% por 6, 26,49% por 9 y 32,29% por 12. La página no muestra fecha de vigencia y los impuestos van aparte.' },
    'tn': { c: 'Tiendanube', t: 'Tiendanube · planes y precios', u: 'https://www.tiendanube.com/planes-y-precios', f: 'leído el 30-11-2026',
      x: 'Costo por transacción con otros medios de pago: Esencial 2%, Impulso 1%, Escala 0,7%; 0% usando Pago Nube. Pago Nube con tarjeta en plan Esencial: 6,09% a 1 día, 4,39% a 7, 3,49% a 14, 2,97% a 30 (ayuda de Tiendanube). El costo de las cuotas sin interés con Pago Nube no es público: se ve en el administrador de la tienda.' },
    'indec-cbt': { c: 'INDEC', t: 'INDEC · Canasta básica total, octubre 2026', u: 'https://www.indec.gob.ar/uploads/informesdeprensa/canasta_11_26E40C7C2106.pdf', f: 'leído el 30-11-2026',
      x: 'Canasta básica total del hogar 2 (cuatro integrantes), Gran Buenos Aires, octubre 2026: ARS 1.690.000,41 por mes.' },
    'ripte': { c: 'RIPTE', t: 'Secretaría de Trabajo · RIPTE', u: 'https://www.argentina.gob.ar/trabajo/seguridadsocial/ripte', f: 'leído el 30-11-2026',
      x: 'Remuneración imponible promedio de los trabajadores estables, septiembre 2026: ARS 2.022.244,09.' },
    'eph': { c: 'INDEC · EPH', t: 'INDEC · Evolución de la distribución del ingreso (EPH), 2.º trimestre 2026', u: 'https://www.indec.gob.ar/uploads/informesdeprensa/ingresos2trim26B36ABAB2C6.pdf', f: 'leído el 30-11-2026',
      x: 'Ingreso individual promedio: ARS 1.094.136. Promedio por decil de ingreso individual: decil 8, 1.370.135 (desde 1,2 millones); decil 9, 1.768.248 (desde 1,5 millones); decil 10, 3.512.458 (desde 2,0 millones). Asalariados registrados, promedio: 1.433.794. Ingreso per cápita familiar: promedio 688.496, mediana 500.000. Cubre 31 aglomerados urbanos.' },
    'propio': { c: 'Supuesto propio', t: 'Supuesto de esta herramienta', f: '30-11-2026',
      x: 'Este valor no viene de la investigación ni del plan: es un punto de partida puesto al armar la herramienta para que el cálculo corra. Reemplazalo por una cotización o una medición en cuanto la tengas.' },
    'metodo': { c: 'Método', t: 'Método estadístico estándar', f: '',
      x: 'Tamaño de muestra para comparar dos proporciones con 95% de confianza y 80% de potencia: n por grupo ≈ (1,96 + 0,84)² × [p₁(1−p₁) + p₂(1−p₂)] ÷ (p₁−p₂)². Van Westendorp, "Price Sensitivity Meter" (1976): cuatro preguntas de precio y lectura por cruce de curvas acumuladas. Gabor y Granger (1966): intención de compra a precios sucesivos.' }
  };

  var X = {};      // cuentas que se muestran al abrir un chip: X[clave] = función → texto
  function esc(t) { return String(t).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/"/g, '&quot;'); }
  function chip(est, src, xk, extraLabel) {
    var s = SRC[src];
    return '<button type="button" class="chip e-' + est + '" data-src="' + (src || '') + '" data-est="' + est + '"' + (xk ? ' data-x="' + esc(xk) + '"' : '') + ' title="Ver fuente">' + EST[est] + (s ? ' · ' + s.c : '') + (extraLabel ? ' · ' + extraLabel : '') + '</button>';
  }
  /* fuente ad hoc (precio de una tienda, por ejemplo): se registra y devuelve su id */
  var adhoc = 0;
  function add(o) { var id = 'a' + (++adhoc); SRC[id] = o; return id; }

  var panel;
  function open(src, est, xk) {
    var s = SRC[src] || {}, h = '<button type="button" class="x" aria-label="Cerrar">Cerrar</button><span class="st">' + EST[est] + '</span><h4>' + (s.t || 'Sin fuente registrada') + '</h4>';
    if (est === 'p') h += '<p><b>Este valor lo cambiaste vos.</b> El valor con fuente está abajo; el botón "Volver a valores con fuente" lo restaura.</p>';
    if (xk && X[xk]) h += '<div class="k">La cuenta</div><p class="ar">' + X[xk]() + '</p>';
    if (s.x) h += '<div class="k">Qué dice la fuente</div><p>' + s.x + '</p>';
    if (s.h || s.u) { h += '<div class="k">Abrir</div>'; if (s.h) h += '<p><a href="' + s.h + '">' + (s.h.indexOf('gtm') > -1 ? 'Plan INU, en la sección exacta' : 'Sección del hub que resume este archivo') + '</a></p>'; if (s.u) h += '<p><a href="' + s.u + '" rel="noopener" target="_blank">' + s.u + '</a></p>'; }
    if (s.f) h += '<div class="k">Fecha</div><p>' + s.f + '</p>';
    if (!panel) { panel = document.createElement('aside'); panel.className = 'evp'; panel.setAttribute('aria-label', 'Ver fuente'); panel.setAttribute('aria-live', 'polite'); document.body.appendChild(panel); }
    panel.innerHTML = h; panel.hidden = false;
  }
  if (typeof document !== 'undefined') {
    document.addEventListener('click', function (e) {
      var c = e.target.closest ? e.target.closest('.chip[data-est]') : null;
      if (c) { e.preventDefault(); e.stopPropagation(); open(c.dataset.src, c.dataset.est, c.dataset.x); return; }
      if (panel && !panel.hidden && (e.target.closest('.evp .x') || !e.target.closest('.evp'))) panel.hidden = true;
    });
    document.addEventListener('keydown', function (e) { if (e.key === 'Escape' && panel) panel.hidden = true; });
  }

  /* filas: [supuesto, valor, estado, quién valida, cómo se valida, fuente, clave de cuenta] */
  function tabla(el, rows) {
    var ok = rows.filter(function (r) { return r[2] === 'v'; }).length, n = rows.length;
    var h = '<div class="cnt"><span class="n">' + ok + ' de ' + n + ' validados</span><span class="pb"><i style="width:' + (n ? ok / n * 100 : 0) + '%"></i></span><span class="src">"Validado" quiere decir leído en una fuente oficial o medido. Lo demás es estimación o espera una respuesta.</span></div>';
    h += '<div class="tw"><table class="t wrap"><thead><tr><th>Supuesto</th><th class="r">Valor</th><th>Estado y fuente</th><th>Quién lo valida</th><th>Cómo se valida</th></tr></thead><tbody>';
    rows.forEach(function (r) { h += '<tr><td style="color:var(--graphite);min-width:10rem">' + r[0] + '</td><td class="r">' + r[1] + '</td><td>' + chip(r[2], r[5], r[6]) + '</td><td>' + r[3] + '</td><td style="min-width:14rem">' + r[4] + '</td></tr>'; });
    el.innerHTML = h + '</tbody></table></div>';
    return { ok: ok, n: n };
  }
  /* ítems: [pregunta, respuesta, fuente, estado] */
  function faq(el, items) {
    el.innerHTML = items.map(function (q) { return '<details><summary>' + q[0] + '</summary><p>' + q[1] + (q[2] ? ' ' + chip(q[3] || 'e', q[2]) : '') + '</p></details>'; }).join('');
  }
  function why(el, items) { /* [título, valor, [pasos]] */
    var op = {}; [].forEach.call(el.querySelectorAll('details[open]'), function (d) { op[d.id] = 1; });
    el.innerHTML = items.map(function (w) { return '<details class="why" id="why-' + w[3] + '"' + (op['why-' + w[3]] ? ' open' : '') + '><summary><span>' + w[0] + '</span><b>' + w[1] + '</b></summary><ol>' + w[2].map(function (p) { return '<li>' + p + '</li>'; }).join('') + '</ol></details>'; }).join('');
  }

  /* inputs con data-def (valor con fuente): si cambian, quedan marcados como "valor propio" */
  function watch() {
    var n = 0;
    [].forEach.call(document.querySelectorAll('input[data-def]'), function (i) {
      var o = String(parseFloat(i.value)) !== String(parseFloat(i.dataset.def)); if (o) n++;
      i.classList.toggle('own', o);
      var c = document.querySelector('[data-own-for="' + i.id + '"]');
      if (c) { if (!c.dataset.html) c.dataset.html = c.innerHTML; c.innerHTML = o ? c.dataset.html.replace(/chip e-\w/, 'chip e-p').replace(/data-est="\w"/, 'data-est="p"').replace(/>[^<·]+( ·|<)/, '>Valor propio$1') : c.dataset.html; }
    });
    [].forEach.call(document.querySelectorAll('.own-bar'), function (b) { b.classList.toggle('on', n > 0); var x = b.querySelector('[data-own-n]'); if (x) x.textContent = n + (n === 1 ? ' valor propio' : ' valores propios'); });
    return n;
  }
  function restore() { [].forEach.call(document.querySelectorAll('input[data-def]'), function (i) { if (i.value !== i.dataset.def) { i.value = i.dataset.def; i.dispatchEvent(new Event('input', { bubbles: true })); } }); watch(); }
  if (typeof document !== 'undefined') {
    document.addEventListener('input', function (e) { if (e.target.matches && e.target.matches('input[data-def]')) watch(); });
    document.addEventListener('click', function (e) { if (e.target.closest && e.target.closest('[data-restore]')) restore(); });
  }

  var E = { watch: watch, restore: restore, SRC: SRC, EST: EST, X: X, chip: chip, add: add, open: open, tabla: tabla, faq: faq, why: why, esc: esc, GTM: GTM };
  if (typeof module !== 'undefined' && module.exports) module.exports = E; else root.E = E;
})(typeof window !== 'undefined' ? window : this);
