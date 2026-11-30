/* Modelo de costos compartido por calculadora.html, validacion-precio.html y puntaje-producto.html.
   Sin dependencias. Funciona en el navegador (window.M) y en Node (module.exports) para los tests.
   Las fórmulas siguen las del plan brands/inu-by-ikon/gtm-v001.md, sección "Fórmulas y supuestos". */
(function (root) {
  'use strict';

  /* Valores por defecto = INU · El Kit, escenario base, lote por courier (GTM v001). */
  var DEF = {
    nombre: 'INU · El Kit (base, courier)',
    fob: 6.20,            // USD por unidad: correa 4,40 + portabolsitas 1,30 + porta rastreador 0,50
    unidades: 240,
    peso: 0.32,           // kg por unidad
    vol: 0.002,           // m3 por unidad (est.)
    modo: 'courier',      // courier | aereo | mar
    tKgCourier: 10,       // USD/kg (GTM base, est.)
    tKgAereo: 7,          // USD/kg (est., sin cotización)
    tM3: 150,             // USD/m3 (research/02: 80–200)
    volumetrico: 0,       // 1 = cobra el mayor entre kg reales y m3 × 167
    despachante: 0,       // USD por operación
    terminal: 0,          // USD por operación
    fijosEnBase: 1,       // 1 = los fijos entran en la base de derechos (así lo hace el GTM)
    seguro: 0,            // % sobre FOB + flete (el GTM no lo modela)
    derecho: 20,          // % sobre CIF
    rubro: 'hs4201',
    tasa: 3,              // % sobre CIF
    ivaImp: 21,           // % sobre CIF + derechos + tasa
    pIva: 20, pGan: 6, pIibb: 2.5,   // percepciones, % sobre la misma base
    ivaTrat: 'costo',     // costo | credito
    percTrat: 'no',       // no | credito | costo
    fx: 1630,
    pack: 1.5,            // USD por unidad
    fulfil: 0,            // ARS por unidad
    envio: 4500,          // ARS por orden
    precio: 68000,        // ARS, IVA incluido
    desc: 0,              // % de descuento promedio sobre el precio
    ivaVenta: 21,
    canal: 'tn',
    feeCanal: 2,          // % sobre precio con IVA
    feeCobro: 6.5,        // % sobre precio con IVA
    feeCuotas: 0,         // % sobre precio con IVA
    feeFijo: 0,           // ARS por unidad
    iibb: 4.5,            // % sobre ingreso neto
    devol: 3,             // % sobre ingreso neto
    cac: 9,
    cacMon: 'USD',
    upo: 1,               // unidades por orden
    fijosNeg: 7671        // USD, costos que no vuelven con la venta (tier base del GTM)
  };

  var RUBROS = {
    hs4201: { n: 'Correas y collares · NCM 4201', d: 20 },
    textil: { n: 'Textil / confección', d: 20 },
    plastico: { n: 'Plástico o silicona hogar · NCM 3924', d: 18 },
    guantes: { n: 'Guantes (textil 6116/6216 o cuero 4203)', d: 20 },
    bolsos: { n: 'Bolsos y estuches · NCM 4202', d: 20 },
    fitness: { n: 'Artículos de fitness', d: 20 },
    led: { n: 'Lámparas LED', d: 18 },
    juguetes: { n: 'Juguetes', d: 20 },
    otro: { n: 'Otro (cargá el %)', d: 20 }
  };

  var CANALES = {
    tn: { n: 'Tiendanube + Mercado Pago', feeCanal: 2, feeCobro: 6.5, feeCuotas: 0, feeFijo: 0, desc: 0 },
    mlc: { n: 'Mercado Libre Clásica', feeCanal: 14, feeCobro: 0, feeCuotas: 0, feeFijo: 0, desc: 0 },
    mlp: { n: 'Mercado Libre Premium', feeCanal: 17, feeCobro: 0, feeCuotas: 0, feeFijo: 0, desc: 0 },
    may: { n: 'Mayorista', feeCanal: 0, feeCobro: 1, feeCuotas: 0, feeFijo: 0, desc: 45, envio: 0, cac: 0, devol: 1 }
  };

  var MODOS = {
    courier: { n: 'Courier comercial', despachante: 0, terminal: 0, ivaTrat: 'costo', percTrat: 'no' },
    aereo: { n: 'Aéreo consolidado', despachante: 500, terminal: 300, ivaTrat: 'credito', percTrat: 'credito' },
    mar: { n: 'Marítimo LCL', despachante: 500, terminal: 300, ivaTrat: 'credito', percTrat: 'credito' }
  };

  function mk(o) { var s = {}, k; for (k in DEF) s[k] = DEF[k]; for (k in o) s[k] = o[k]; return s; }

  var PRESETS = {
    kit: mk({}),
    kitmar: mk({ nombre: 'INU · El Kit (formal marítimo, ~1.000)', unidades: 1000, modo: 'mar', despachante: 500, terminal: 300, ivaTrat: 'credito', percTrat: 'credito' }),
    correa: mk({ nombre: 'INU · correa sola (base, courier)', fob: 4.40, unidades: 280, peso: 0.25, vol: 0.0015, pack: 0.6, envio: 1500, precio: 45000 }),
    guantes: mk({ nombre: 'Guantes de asado (est.)', fob: 3.0, unidades: 300, peso: 0.35, vol: 0.003, rubro: 'guantes', derecho: 20, pack: 1.0, envio: 4500, precio: 54900 }),
    matero: mk({ nombre: 'Bolso matero (est.)', fob: 3.39, unidades: 200, peso: 0.5, vol: 0.008, rubro: 'bolsos', derecho: 20, pack: 1.0, envio: 4500, precio: 42000 }),
    cortina: mk({ nombre: 'Cortina mosquitera magnética (est.)', fob: 3.0, unidades: 300, peso: 0.6, vol: 0.004, rubro: 'textil', derecho: 20, pack: 0.8, envio: 4500, precio: 39900 })
  };
  var PRESET_NOTAS = {
    kit: 'GTM v001, escenario base. FOB 4,40 + 1,30 + 0,50; 320 g; courier US$ 10/kg; IVA de importación como costo.',
    kitmar: 'GTM v001, fase 3. Flete LCL + despachante US$ 500 + terminal US$ 300 repartidos en 1.000 kits = US$ 1,10 por kit; IVA y percepciones como crédito.',
    correa: 'GTM v001, escenario base. FOB 4,40; 250 g; packaging US$ 0,60; subsidio de envío ARS 1.500.',
    guantes: 'research/04: costo China US$ 2–4 est.; Humocriollo los pauta a ARS 69.990. Precio propio ARS 54.900, peso y volumen son supuestos.',
    matero: 'research/03: costo China US$ 2,83–3,39; ML ARS 11–40 mil, premium 96–132 mil. Precio propio ARS 42.000, peso y volumen son supuestos.',
    cortina: 'research/04: costo China US$ 2,10–3,80; se vende a ARS 35–55 mil. Precio propio ARS 39.900, peso y volumen son supuestos.'
  };

  function calc(s) {
    var p = function (x) { return (+x || 0) / 100; };
    var u = Math.max(1, +s.unidades || 1);
    var kg = s.volumetrico ? Math.max(+s.peso, (+s.vol) * 167) : +s.peso;
    var flete = s.modo === 'mar' ? (+s.vol) * (+s.tM3) : kg * (s.modo === 'courier' ? +s.tKgCourier : +s.tKgAereo);
    var fijoU = ((+s.despachante || 0) + (+s.terminal || 0)) / u;
    var seguro = p(s.seguro) * (+s.fob + flete);
    var cif = +s.fob + flete + seguro + (s.fijosEnBase ? fijoU : 0);
    var fijoFuera = s.fijosEnBase ? 0 : fijoU;
    var der = p(s.derecho) * cif;
    var tasa = p(s.tasa) * cif;
    var base = cif + der + tasa;
    var iva = p(s.ivaImp) * base;
    var perc = s.percTrat === 'no' ? 0 : (p(s.pIva) + p(s.pGan) + p(s.pIibb)) * base;
    var ivaCosto = s.ivaTrat === 'costo' ? iva : 0;
    var percCosto = s.percTrat === 'costo' ? perc : 0;
    var landed = cif + fijoFuera + der + tasa + ivaCosto + percCosto;
    var cajaU = cif + fijoFuera + der + tasa + iva + perc;
    var fx = +s.fx;

    var pEf = +s.precio * (1 - p(s.desc));
    var neto = pEf / (1 + p(s.ivaVenta));
    var ivaDeb = pEf - neto;
    var cCanal = p(s.feeCanal) * pEf, cCobro = p(s.feeCobro) * pEf, cCuotas = p(s.feeCuotas) * pEf, cFijo = +s.feeFijo || 0;
    var cIibb = p(s.iibb) * neto, cDev = p(s.devol) * neto;
    var packA = (+s.pack || 0) * fx, landedA = landed * fx, fulfil = +s.fulfil || 0;
    var upo = Math.max(1, +s.upo || 1);
    var envioU = (+s.envio || 0) / upo;
    var contribU = neto - landedA - packA - fulfil - cCanal - cCobro - cCuotas - cFijo - cIibb - cDev - envioU;
    var contribO = contribU * upo;
    var cacA = s.cacMon === 'USD' ? (+s.cac || 0) * fx : (+s.cac || 0);
    var netaO = contribO - cacA;
    var fijosA = (+s.fijosNeg || 0) * fx;

    return {
      kg: kg, flete: flete, fijoU: fijoU, seguro: seguro, cif: cif, der: der, tasa: tasa, base: base,
      iva: iva, perc: perc, ivaCosto: ivaCosto, percCosto: percCosto, fijoFuera: fijoFuera,
      landed: landed, landedA: landedA, cajaU: cajaU,
      partes: [
        ['FOB proveedor', +s.fob], ['Flete', flete], ['Seguro', seguro], ['Despachante y terminal', fijoU],
        ['Derechos de importación', der], ['Tasa de estadística', tasa], ['IVA de importación no recuperado', ivaCosto], ['Percepciones tomadas como costo', percCosto]
      ],
      caja: {
        fob: +s.fob * u, logistica: (flete + seguro + fijoU) * u, tributos: (der + tasa) * u,
        iva: iva * u, perc: perc * u, pack: (+s.pack || 0) * u,
        credito: ((s.ivaTrat === 'credito' ? iva : 0) + (s.percTrat === 'credito' ? perc : 0)) * u,
        importacion: cajaU * u, total: (cajaU + (+s.pack || 0)) * u
      },
      pEf: pEf, neto: neto, ivaDeb: ivaDeb, cCanal: cCanal, cCobro: cCobro, cCuotas: cCuotas, cFijo: cFijo,
      cIibb: cIibb, cDev: cDev, packA: packA, fulfil: fulfil, envioU: envioU,
      contribU: contribU, contribO: contribO, cacA: cacA, netaO: netaO, netaU: netaO / upo,
      margen: neto ? contribU / neto : 0, margenNeto: neto ? (netaO / upo) / neto : 0,
      multFob: pEf / (+s.fob * fx), multLanded: pEf / landedA,
      beCac: contribO,
      roasBe: contribO > 0 ? pEf * upo / contribO : Infinity,
      roasHoy: cacA > 0 ? pEf * upo / cacA : Infinity,
      beOrdenes: contribO > 0 ? fijosA / contribO : Infinity,
      beOrdenesNeta: netaO > 0 ? fijosA / netaO : Infinity,
      /* contribución antes de pauta = k × precio − c  (lineal en el precio) */
      k: (1 - p(s.desc)) * ((1 - p(s.iibb) - p(s.devol)) / (1 + p(s.ivaVenta)) - p(s.feeCanal) - p(s.feeCobro) - p(s.feeCuotas)),
      cFijoU: landedA + packA + fulfil + cFijo + envioU
    };
  }

  /* estado <-> hash (solo lo que difiere del default) */
  function encode(s) {
    var d = {}, k;
    for (k in DEF) if (s[k] !== DEF[k]) d[k] = s[k];
    var j = JSON.stringify(d);
    var b = typeof btoa === 'function' ? btoa(unescape(encodeURIComponent(j))) : Buffer.from(j, 'utf8').toString('base64');
    return b.replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, '');
  }
  function decode(h) {
    try {
      var b = h.replace(/-/g, '+').replace(/_/g, '/');
      while (b.length % 4) b += '=';
      var j = typeof atob === 'function' ? decodeURIComponent(escape(atob(b))) : Buffer.from(b, 'base64').toString('utf8');
      var d = JSON.parse(j), s = mk({}), k;
      for (k in d) if (k in DEF && typeof d[k] === typeof DEF[k]) s[k] = d[k];
      return s;
    } catch (e) { return null; }
  }

  var nf0 = new Intl.NumberFormat('es-AR', { maximumFractionDigits: 0 });
  var nf1 = new Intl.NumberFormat('es-AR', { minimumFractionDigits: 1, maximumFractionDigits: 1 });
  var nf2 = new Intl.NumberFormat('es-AR', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  function sg(x, t) { return (x < 0 ? '−' : '') + t; }
  var fmt = {
    n0: function (x) { return isFinite(x) ? sg(x, nf0.format(Math.abs(Math.round(x)))) : '—'; },
    ars: function (x) { return isFinite(x) ? sg(x, 'ARS ' + nf0.format(Math.abs(Math.round(x)))) : '—'; },
    usd: function (x) { return isFinite(x) ? sg(x, 'US$ ' + nf2.format(Math.abs(x))) : '—'; },
    usd0: function (x) { return isFinite(x) ? sg(x, 'US$ ' + nf0.format(Math.abs(Math.round(x)))) : '—'; },
    n2: function (x) { return isFinite(x) ? sg(x, nf2.format(Math.abs(x))) : '—'; },
    pct: function (x) { return isFinite(x) ? sg(x, nf0.format(Math.abs(Math.round(x * 100))) + '%') : '—'; },
    pct1: function (x) { return isFinite(x) ? sg(x, nf1.format(Math.abs(x * 100)) + '%') : '—'; },
    x: function (x) { return isFinite(x) ? nf1.format(x) + '×' : '—'; }
  };

  var ls = {
    get: function (k) { try { var v = localStorage.getItem(k); return v ? JSON.parse(v) : null; } catch (e) { return null; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); return true; } catch (e) { return false; } }
  };

  var M = { DEF: DEF, RUBROS: RUBROS, CANALES: CANALES, MODOS: MODOS, PRESETS: PRESETS, PRESET_NOTAS: PRESET_NOTAS, mk: mk, calc: calc, encode: encode, decode: decode, fmt: fmt, ls: ls, KEY: 'ibm.calc.v1', KEY_ESC: 'ibm.calc.esc.v1' };
  if (typeof module !== 'undefined' && module.exports) module.exports = M; else root.M = M;
})(typeof window !== 'undefined' ? window : this);
