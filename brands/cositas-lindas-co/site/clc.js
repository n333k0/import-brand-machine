/* Cositas Lindas Co. · shared behaviour (no libraries). Every block runs only if its element is on the page.
   ?at=.selector jumps to a section without the preloader (for checks). Cart lives in localStorage (demo, nothing is charged). */
(function () {
  'use strict';
  var D = window.CLC || {}, $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var Q = new URLSearchParams(location.search), AT = Q.get('at');
  var money = function (n) { return '$' + Math.round(n).toLocaleString('es-AR'); };
  var KEY = 'clc-cart';
  var PR = {}; (D.products || []).forEach(function (p) { PR[p.id] = p; });
  var prod = function (id) { return PR[id || 'brisa'] || PR.brisa || (D.products || [])[0]; };
  var colOf = function (p, id) { return p.colors.find(function (c) { return c.id === id; }) || p.colors[0]; };
  // adds n of a product in a colour; returns the line added
  var addLine = function (pid, cid, n) {
    var c = cart(), f = c.find(function (x) { return (x.p || 'brisa') === pid && x.c === cid; });
    if (f) f.q += n; else c.push({ p: pid, c: cid, q: n });
    save(c);
  };
  var cart = function () { try { return JSON.parse(localStorage.getItem(KEY)) || []; } catch (e) { return []; } };
  var save = function (c) { try { localStorage.setItem(KEY, JSON.stringify(c)); } catch (e) {} count(); };
  function count() { var n = cart().reduce(function (a, b) { return a + b.q; }, 0); $$('[data-n]').forEach(function (b) { b.textContent = n; }); }
  count();

  // preloader: letters drop, the flower spins, seven colour bars cover and then lift
  function ready() { document.body.classList.add('ready'); }
  var pre = $('.pre');
  if (!pre || reduce || AT || sessionStorage.getItem('clc-seen')) { document.documentElement.classList.add('noload'); ready(); }
  else {
    try { sessionStorage.setItem('clc-seen', '1'); } catch (e) {}
    setTimeout(function () { pre.classList.add('f'); }, 700);
    setTimeout(function () { pre.classList.add('go'); }, 1700);
    setTimeout(function () { pre.querySelector('.nm').style.opacity = 0; pre.querySelector('.fl').style.opacity = 0; pre.style.background = 'transparent'; pre.classList.remove('go'); pre.classList.add('out'); ready(); }, 2350);
    setTimeout(function () { pre.remove(); }, 3200);
  }
  if (AT) addEventListener('load', function () { var e = $(AT); if (e) scrollTo(0, e.getBoundingClientRect().top + scrollY + (+Q.get('dy') || 0)); });

  // header: free at the top, a floating pill once you scroll
  var hd = $('.hd');
  if (hd) { var pl = function () { hd.classList.toggle('pill', scrollY > 40); }; pl(); addEventListener('scroll', pl, { passive: true }); }
  var bg = $('.burger'), mn = $('.mnav');
  if (bg && mn) { bg.addEventListener('click', function () { var on = mn.classList.toggle('on'); bg.setAttribute('aria-expanded', on); }); $$('a', mn).forEach(function (a) { a.addEventListener('click', function () { mn.classList.remove('on'); bg.setAttribute('aria-expanded', false); }); }); }

  // floating buy pill: shows once the hero/buy box are out of view; jumps to the buy box on this page
  var fb = $('.fbuy'), bx = $('.buy');
  if (fb) {
    if (bx) fb.setAttribute('href', '#comprar-ya');
    // phones: always there, so 'Comprar' is one tap away (not on the cart page, where you are already buying).
    // desktop: only once the price has left the screen; until then the purchase notes sit at the pill's height
    if (!$('.cartp')) {
      var pr = $('.hero .hp') || $('.buy .price');
      var fbSync = function () {
        var on = innerWidth <= 900 || !pr || pr.getBoundingClientRect().bottom < 90;
        fb.classList.toggle('on', on); document.body.classList.toggle('fb-off', !on);
      };
      fbSync(); addEventListener('scroll', fbSync, { passive: true }); addEventListener('resize', fbSync);
    }
    // it lands where you buy: on phones the price sits just under the header pill, so price, colours and
    // 'Agregar al carrito' are all on screen; on wide screens the whole buy box (photos + info) under the pill
    fb.addEventListener('click', function (e) {
      if (!bx) return; e.preventDefault();
      var el = innerWidth <= 900 ? ($('.price', bx) || bx) : bx;
      var pillBottom = hd && hd.classList.contains('pill') ? hd.getBoundingClientRect().bottom : (innerWidth <= 900 ? 76 : 96);
      // offsetTop ignores the rise-in transform the box may still have, so the landing is exact
      var y = 0; for (var o = el; o; o = o.offsetParent) y += o.offsetTop;
      scrollTo({ top: y - pillBottom - 18, behavior: reduce ? 'auto' : 'smooth' });
    });
  }

  // social proof: a small note about a recent purchase now and then (demo data, like the reviews)
  var T = [['Sofi', 'Rosario', 1], ['Juan', 'Palermo, CABA', 2], ['Meli', 'Córdoba', 3], ['Tomi', 'La Plata', 4],
           ['Caro', 'Mendoza', 5], ['Nico', 'Mar del Plata', 6], ['Agus', 'Tucumán', 7], ['Marta', 'San Isidro', 8]];
  if (D.products && ($('.buy') || $('.shop')) && !reduce) {
    var to = document.createElement('div'); to.className = 'toast'; to.setAttribute('aria-live', 'polite'); document.body.appendChild(to);
    var tk = 0, showT = function () {
      // on a product page the notes talk about that product; on the home they go round the whole batch
      var t = T[tk % T.length], pp = D.pid ? prod(D.pid) : D.products[tk % D.products.length], col = pp.colors[tk % pp.colors.length]; tk++;
      to.innerHTML = '<i style="background-image:url(media/caras/' + t[2] + '.jpg);--c:' + col.sw + ';--k:' + col.sw + '"></i><div><b>' + t[0] + '</b> de ' + t[1] + ' se llevó un ' + pp.name + ' ' + col.name.toLowerCase() + '<small>hace ' + (4 + tk * 7 % 40) + ' minutos</small></div>';
      to.classList.add('on'); setTimeout(function () { to.classList.remove('on'); }, 5200);
    };
    setTimeout(function () { showT(); setInterval(showT, 24000); }, 9000);
  }

  // home slider: swipe, arrows or dots; it moves on its own every 5 s and loops forward from the last slide to the first
  // through a copy of the first slide at the end (owner, 2026-12-02: never run back through every slide)
  (function () {
    var hs = $('.hs'); if (!hs) return;
    var trk = $('.trk', hs), sl = $$('.sl', hs), dt = $$('.dts button', hs), n = sl.length, cur = 0, last = 0;
    var cl = sl[0].cloneNode(true); cl.setAttribute('aria-hidden', 'true'); cl.classList.add('cl');
    $$('a,button', cl).forEach(function (e) { e.setAttribute('tabindex', '-1'); }); trk.appendChild(cl);
    var step = function () { return sl[1] ? sl[1].offsetLeft - sl[0].offsetLeft : trk.clientWidth; };
    var jump = function (k) { trk.scrollTo({ left: k * step(), behavior: 'instant' }); };
    var go = function (k, smooth) {
      if (k < 0) { jump(n); k = n - 1; }                     // back from the first: from the copy to the last, one step
      if (k > n) { jump(0); k = 1; }
      cur = k; trk.scrollTo({ left: k * step(), behavior: smooth === false || reduce ? 'instant' : 'smooth' });
    };
    var idle;
    var mark = function () {
      var k = Math.round(trk.scrollLeft / step()), d = k % n;
      dt.forEach(function (b, i) { b.classList.toggle('on', i === d); }); cur = k;
      clearTimeout(idle); if (k === n) idle = setTimeout(function () { if (Math.round(trk.scrollLeft / step()) === n) { jump(0); cur = 0; } }, 160);
    };
    var touch = function () { last = Date.now(); };
    trk.addEventListener('scroll', function () { requestAnimationFrame(mark); }, { passive: true });
    ['pointerdown', 'wheel', 'touchstart', 'keydown'].forEach(function (e) { trk.addEventListener(e, touch, { passive: true }); });
    $('.pv', hs).addEventListener('click', function () { touch(); go(cur - 1); });
    $('.nx', hs).addEventListener('click', function () { touch(); go(cur + 1); });
    dt.forEach(function (d, i) { d.addEventListener('click', function () { touch(); go(cur === n && i === 0 ? n : i); }); });
    var hov = false; trk.addEventListener('mouseenter', function () { hov = true; }); trk.addEventListener('mouseleave', function () { hov = false; });
        // every 5 s it moves on, always (owner, 2026-12-02: 3 s and 4 s felt too fast): touching or changing the slide only restarts the 5 s
        last = Date.now();
        if (!reduce) setInterval(function () { if (!document.hidden && Date.now() - last >= 5000) { last = Date.now(); go(cur + 1); } }, 200);
  })();

  // hero: real clips of the fan cross-fade
  var seq = $$('.hero .fx video');
  if (seq.length > 1 && !reduce) {
    var si = 0;
    seq.slice(1).forEach(function (v) { setTimeout(function () { v.preload = 'auto'; v.load(); }, 1500); });
    setInterval(function () {
      var n = (si + 1) % seq.length, nv = seq[n], old = seq[si];
      if (nv.readyState < 2) return;
      nv.currentTime = 0; nv.play().catch(function () {});
      nv.classList.add('on'); old.classList.remove('on');
      setTimeout(function () { old.pause(); }, 800); si = n;
    }, 4200);
  }

  // big words slide sideways with the scroll, lazily: they chase the scroll and keep gliding after you stop,
  // slowing down softly (they sit still if motion is reduced)
  var rows = $$('.words .row');
  if (rows.length && !reduce) {
    var wrd = $('.words'), wCur = null, wGoal = 0, wRun = false;
    var wAim = function () { var r = wrd.getBoundingClientRect(); wGoal = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight + r.height))); };
    // the little flowers between the words spin like wheels as the strip rolls, with the same lazy easing (owner, 2026-12-02)
    var wIcs = rows.map(function (row) { return $$('.ic', row); });
    var wPaint = function () { rows.forEach(function (row, k) { var w = Math.max(row.scrollWidth - innerWidth, 0), x = (k % 2 ? -(1 - wCur) : -wCur) * w * .6; row.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
      var a = (x * 0.9).toFixed(1); wIcs[k].forEach(function (ic) { ic.style.transform = 'rotate(' + a + 'deg)'; }); }); };
    var wLoop = function () {
      var d = wGoal - wCur; wCur += d * .045;
      wPaint();
      if (Math.abs(d) > .0004) requestAnimationFrame(wLoop); else { wCur = wGoal; wPaint(); wRun = false; }
    };
    var wGo = function () { wAim(); if (wCur === null) { wCur = wGoal; wPaint(); } if (!wRun) { wRun = true; requestAnimationFrame(wLoop); } };
    wGo(); addEventListener('scroll', wGo, { passive: true }); addEventListener('resize', wGo);
  }

  // manifesto: words light up as you read
  var mani = $$('.mani p');
  if (mani.length && !reduce) {
    mani.forEach(function (p) { p.innerHTML = p.textContent.trim().split(/\s+/).map(function (w) { return '<span class="w">' + w + '</span>'; }).join(' '); });
    var ws = $$('.mani .w');
    var lit = function () { var lim = innerHeight * .72; ws.forEach(function (w) { w.classList.toggle('lit', w.getBoundingClientRect().top < lim); }); };
    lit(); addEventListener('scroll', function () { requestAnimationFrame(lit); }, { passive: true });
  } else document.documentElement.classList.add('noanim');

  // sections rise in (content is visible without JS)
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } }); }, { rootMargin: '0px 0px -8% 0px' });
    $$('[data-rise]').forEach(function (el) { el.classList.add('rise'); io.observe(el); });
  }
  // clips play only on screen
  if ('IntersectionObserver' in window) {
    var vo = new IntersectionObserver(function (es) { es.forEach(function (e) { var v = e.target; if (e.isIntersecting) v.play().catch(function () {}); else v.pause(); }); }, { threshold: .2 });
    $$('video[data-auto]').forEach(function (v) { vo.observe(v); });
  }

  // buy box: colour, gallery, quantity, add to cart
  var buy = $('.buy');
  if (buy && D.colors) {
    var cur = Math.max(0, D.colors.findIndex(function (c) { return c.id === Q.get('c'); }));
    var q = 1, main = $('.gal .main', buy), view = 'color';
    var painted = false, paint = function () {
      var c = D.colors[cur];
      $$('.sw button', buy).forEach(function (b, k) { b.classList.toggle('on', k === cur); });
      $('.cname b', buy).textContent = c.name;
      // the colour photo (thumb marked .ct, a real photo of each colour) switches to the chosen colour and comes to the front
      $$('.th button.ct', buy).forEach(function (b) { $('img', b).src = b.dataset.full.replace('{c}', c.id); });
      if (painted) view = 'color'; painted = true;
      render();
    };
    var render = function () {
      var c = D.colors[cur], b = $('.th button[data-v="' + view + '"]', buy) || $('.th button', buy);
      $$('.th button', buy).forEach(function (x) { x.classList.toggle('on', x === b); });
      var src = b.dataset.full.replace('{c}', c.id);
      main.innerHTML = /\.mp4$/.test(src) ? '<video src="' + src + '" muted loop playsinline autoplay></video>' : '<img src="' + src + '" alt="' + (D.name || 'Brisa') + ' ' + c.name.toLowerCase() + '">';
    };
    $$('.sw button', buy).forEach(function (b, k) { b.addEventListener('click', function () { cur = k; paint(); }); });
    $$('.th button', buy).forEach(function (b) { b.addEventListener('click', function () { view = b.dataset.v; render(); }); });
    var qn = $('.qty span', buy);
    $$('.qty button', buy).forEach(function (b) { b.addEventListener('click', function () { q = Math.max(1, q + (+b.dataset.d)); qn.textContent = q; }); });
    var add = function (n) {
      addLine(D.pid || 'brisa', D.colors[cur].id, n);
      var nm = D.name || 'Brisa', ok = $('.ok', buy); ok.textContent = '¡Listo! Sumaste ' + n + ' ' + nm + (n > 1 ? 's' : '') + ' ' + D.colors[cur].name.toLowerCase() + ' al carrito.';
    };
    $('.add', buy).addEventListener('click', function () { add(q); });
    var two = $('.two', buy); if (two) two.addEventListener('click', function () { add(2); });
    paint();
  }

  // product cards: 'Agregar' adds one in the first colour; the button says so for a moment
  $$('.qa').forEach(function (b) {
    b.addEventListener('click', function () {
      var pp = prod(b.dataset.p); addLine(pp.id, pp.colors[0].id, 1);
      b.textContent = '¡Sumado!'; b.classList.add('done');
      setTimeout(function () { b.textContent = 'Agregar'; b.classList.remove('done'); }, 1600);
    });
  });
  // combos: three different cositas at once (the cart takes 10% off when there are 3 different ones)
  $$('[data-combo]').forEach(function (b) {
    b.addEventListener('click', function () {
      b.dataset.combo.split(',').forEach(function (id) { var pp = prod(id); addLine(pp.id, pp.colors[0].id, 1); });
      b.textContent = '¡Combo en el carrito!'; b.classList.add('done');
      setTimeout(function () { b.textContent = 'Llevar el combo'; b.classList.remove('done'); }, 1800);
    });
  });
  var chips = $$('.chips button');
  if (chips.length) chips.forEach(function (b) {
    b.addEventListener('click', function () {
      chips.forEach(function (x) { x.classList.toggle('on', x === b); });
      var f = b.dataset.f;
      $$('.shop .pcard').forEach(function (c) { c.classList.toggle('off', f !== 'todo' && (' ' + c.dataset.tags + ' ').indexOf(' ' + f + ' ') < 0); });
    });
  });

  // club: the code appears (demo, nothing is sent)
  var cf = $('.club form');
  if (cf) cf.addEventListener('submit', function (e) { e.preventDefault(); $('.club .done').textContent = '¡Bienvenida al Club! Tu código es CLUB10: 10% en tu primera compra.'; cf.reset(); });

  // shipping estimate by postcode (demo ranges)
  var sb = $('.ship');
  if (sb) sb.addEventListener('submit', function (e) {
    e.preventDefault(); var cp = (+($('input', sb).value || '').replace(/\D/g, '')) || 0, out = $('.shipr');
    if (cp < 1000 || cp > 9999) { out.textContent = 'Escribí tu código postal de 4 números.'; return; }
    out.textContent = cp < 1500 ? 'CABA: llega en 24 a 48 h · $4.900 (gratis desde $50.000).' : cp < 2000 ? 'GBA: llega en 2 a 3 días · $5.900 (gratis desde $50.000).' : 'Interior: llega en 3 a 6 días · $7.900 (gratis desde $50.000).';
  });

  // cart page
  var cp = $('.cartp');
  if (cp && D.products) {
    var code = '';
    var draw = function () {
      var c = cart(), list = $('.items', cp), sub = 0, n = 0;
      var per = {};
      if (!c.length) { list.innerHTML = '<div class="empty"><h2>tu carrito<br>está vacío</h2><p style="margin:1em 0 1.4em">Todavía no elegiste ninguna cosita.</p><a class="btn" href="index.html#tienda">Ver las cositas</a></div>'; }
      else list.innerHTML = c.map(function (it, k) {
        var pp = prod(it.p), col = colOf(pp, it.c); sub += pp.price * it.q; n += it.q; per[pp.id] = (per[pp.id] || 0) + it.q;
        return '<div class="it"><div class="im"><img src="' + pp.img.replace('{c}', col.id) + '" alt=""></div><div><b>' + pp.name + ' ' + col.name.toLowerCase() + '</b><small>' + pp.kind + ' · ' + money(pp.price) + '</small><br><button class="rm" data-k="' + k + '">Sacar</button></div>'
          + '<div class="qty"><button data-k="' + k + '" data-d="-1" aria-label="Uno menos">−</button><span>' + it.q + '</span><button data-k="' + k + '" data-d="1" aria-label="Uno más">+</button></div></div>';
      }).join('');
      // two of the same product: 15% off both; three different products or more: 10% off what is left
      var two = Object.keys(per).reduce(function (a, id) { return a + Math.floor(per[id] / 2) * 2 * prod(id).price * .15; }, 0);
      var combo = Object.keys(per).length >= 3 ? (sub - two) * .1 : 0;
      var cd = code ? (sub - two - combo) * .1 : 0, total = sub - two - combo - cd, ship = total >= D.free || !n ? 0 : 4900;
      $('.s-sub', cp).textContent = money(sub);
      $('.s-two', cp).textContent = two ? '−' + money(two) : '—';
      var sc = $('.s-combo', cp); if (sc) sc.textContent = combo ? '−' + money(combo) : '—';
      $('.s-code', cp).textContent = cd ? '−' + money(cd) : '—';
      $('.s-ship', cp).textContent = !n ? '—' : ship ? money(ship) + ' (CABA)' : 'Gratis';
      $('.s-tot', cp).textContent = money(total + ship);
      $('.s-tr', cp).textContent = money((total + ship) * .9);
      var falta = D.free - total, fr = $('.free', cp);
      fr.innerHTML = (n && falta > 0 ? 'Te faltan <b>' + money(falta) + '</b> para el envío gratis' : n ? '¡Tenés envío gratis!' : 'Envío gratis desde ' + money(D.free)) + '<div class="bar"><i style="--w:' + Math.min(100, total / D.free * 100) + '%"></i></div>';
      $$('.rm', cp).forEach(function (b) { b.addEventListener('click', function () { var c2 = cart(); c2.splice(+b.dataset.k, 1); save(c2); draw(); }); });
      $$('.it .qty button', cp).forEach(function (b) { b.addEventListener('click', function () { var c2 = cart(), it = c2[+b.dataset.k]; it.q = Math.max(1, it.q + (+b.dataset.d)); save(c2); draw(); }); });
    };
    $('.code', cp).addEventListener('submit', function (e) {
      e.preventDefault(); var v = $('.code input', cp).value.trim().toUpperCase(), m = $('.codem', cp);
      if (v === 'CLUB10' || v === 'LINDAS10') { code = v; m.textContent = 'Código ' + v + ' aplicado: 10% off.'; } else { code = ''; m.textContent = 'Ese código no existe (probá CLUB10).'; }
      draw();
    });
    $('.pay', cp).addEventListener('click', function () { $('.paym', cp).textContent = 'El pago con Mercado Pago se habilita cuando llega la primera tanda. Te avisamos por mail.'; });
    draw();
  }
})();
