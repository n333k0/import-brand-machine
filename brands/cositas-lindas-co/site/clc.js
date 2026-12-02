/* Cositas Lindas Co. · shared behaviour (no libraries). Every block runs only if its element is on the page.
   ?at=.selector jumps to a section without the preloader (for checks). Cart lives in localStorage (demo, nothing is charged). */
(function () {
  'use strict';
  var D = window.CLC || {}, $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || document).querySelectorAll(s)); };
  var reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;
  var Q = new URLSearchParams(location.search), AT = Q.get('at');
  var money = function (n) { return '$' + Math.round(n).toLocaleString('es-AR'); };
  var KEY = 'clc-cart';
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
  if (bg && mn) { bg.addEventListener('click', function () { var on = mn.classList.toggle('on'); bg.setAttribute('aria-expanded', on); }); $$('a', mn).forEach(function (a) { a.addEventListener('click', function () { mn.classList.remove('on'); }); }); }

  // hero: the fan changes colour, the block behind it too
  var fx = $('.hero .fx');
  if (fx) {
    var ims = $$('img', fx), chip = $('.chip', fx), i = 0;
    var show = function (k) {
      ims[i].classList.remove('on'); i = k; ims[i].classList.add('on');
      fx.style.setProperty('--bgc', ims[i].dataset.bg);
      if (chip) { chip.innerHTML = '<i style="--dot:' + ims[i].dataset.c + '"></i>' + ims[i].dataset.n; }
    };
    show(0);
    if (!reduce) setInterval(function () { show((i + 1) % ims.length); }, 2300);
    fx.addEventListener('click', function () { show((i + 1) % ims.length); });
  }

  // big words slide sideways with the scroll (they sit still if motion is reduced)
  var rows = $$('.words .row');
  if (rows.length && !reduce) {
    var tick = function () {
      var s = $('.words'), r = s.getBoundingClientRect(), p = Math.min(1, Math.max(0, (innerHeight - r.top) / (innerHeight + r.height)));
      rows.forEach(function (row, k) { var w = row.scrollWidth - innerWidth; row.style.transform = 'translateX(' + (k % 2 ? -(1 - p) : -p) * Math.max(w, 0) * .6 + 'px)'; });
    };
    tick(); addEventListener('scroll', function () { requestAnimationFrame(tick); }, { passive: true }); addEventListener('resize', tick);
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
    var q = 1, main = $('.gal .main', buy), view = 'cut';
    var paint = function () {
      var c = D.colors[cur];
      main.style.setProperty('--bgc', c.bg);
      $$('.sw button', buy).forEach(function (b, k) { b.classList.toggle('on', k === cur); });
      $('.cname b', buy).textContent = c.name;
      $$('.th .cut', buy).forEach(function (im) { im.src = im.dataset.src.replace('{c}', c.id); });
      $$('.th button', buy).forEach(function (b) { b.style.background = b.dataset.v.indexOf('cut') === 0 ? c.bg : ''; });
      render();
    };
    var render = function () {
      var c = D.colors[cur], b = $('.th button[data-v="' + view + '"]', buy) || $('.th button', buy);
      $$('.th button', buy).forEach(function (x) { x.classList.toggle('on', x === b); });
      var v = b.dataset.v, src = b.dataset.full.replace('{c}', c.id);
      main.innerHTML = /\.mp4$/.test(src) ? '<video src="' + src + '" muted loop playsinline autoplay></video>' : '<img src="' + src + '" alt="Ventilador Brisa color ' + c.name.toLowerCase() + '"' + (v.indexOf('cut') === 0 ? '' : ' class="ph"') + '>';
    };
    $$('.sw button', buy).forEach(function (b, k) { b.addEventListener('click', function () { cur = k; paint(); }); });
    $$('.th button', buy).forEach(function (b) { b.addEventListener('click', function () { view = b.dataset.v; render(); }); });
    var qn = $('.qty span', buy);
    $$('.qty button', buy).forEach(function (b) { b.addEventListener('click', function () { q = Math.max(1, q + (+b.dataset.d)); qn.textContent = q; }); });
    var add = function (n) {
      var c = cart(), id = D.colors[cur].id, f = c.find(function (x) { return x.c === id; });
      if (f) f.q += n; else c.push({ c: id, q: n });
      save(c);
      var ok = $('.ok', buy); ok.textContent = '¡Listo! Sumaste ' + n + ' ' + (n > 1 ? 'Brisas' : 'Brisa') + ' ' + D.colors[cur].name.toLowerCase() + ' al carrito.';
    };
    $('.add', buy).addEventListener('click', function () { add(q); });
    var two = $('.two', buy); if (two) two.addEventListener('click', function () { add(2); });
    paint();
  }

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
  if (cp && D.colors) {
    var code = '';
    var draw = function () {
      var c = cart(), list = $('.items', cp), sub = 0, n = 0;
      if (!c.length) { list.innerHTML = '<div class="empty"><h2 style="font-size:2.6rem">tu carrito está vacío</h2><p style="margin:1em 0 1.4em">Todavía no elegiste tu color.</p><a class="btn" href="web-producto.html">Elegí tu Brisa</a></div>'; }
      else list.innerHTML = c.map(function (it, k) {
        var col = D.colors.find(function (x) { return x.id === it.c; }) || D.colors[0]; sub += D.price * it.q; n += it.q;
        return '<div class="it"><div class="im" style="background:' + col.bg + '"><img src="media/fan/fan-34-' + col.id + '.webp" alt=""></div><div><b>Brisa ' + col.name.toLowerCase() + '</b><small>Ventilador retro sin cable · ' + money(D.price) + '</small><br><button class="rm" data-k="' + k + '">Sacar</button></div>'
          + '<div class="qty"><button data-k="' + k + '" data-d="-1" aria-label="Uno menos">−</button><span>' + it.q + '</span><button data-k="' + k + '" data-d="1" aria-label="Uno más">+</button></div></div>';
      }).join('');
      var two = Math.floor(n / 2) * 2 * D.price * .15, cd = code ? (sub - two) * .1 : 0, total = sub - two - cd, ship = total >= D.free || !n ? 0 : 4900;
      $('.s-sub', cp).textContent = money(sub);
      $('.s-two', cp).textContent = two ? '−' + money(two) : '—';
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
    $('.pay', cp).addEventListener('click', function () { $('.paym', cp).textContent = 'Esto es una tienda de ejemplo: no se cobra nada. En la real, acá sigue Mercado Pago.'; });
    draw();
  }
})();
