/* INU web animada · inner pages: cart kept in this browser only (demo, nothing is charged), product options, cart page.
   Also remembers which web version the visitor came from, so "Inicio" goes back to it. */
(function () {
  var K = 'inuCart';
  function get() { try { return JSON.parse(localStorage.getItem(K)) || []; } catch (e) { return []; } }
  function put(c) { try { localStorage.setItem(K, JSON.stringify(c)); } catch (e) {} count(); }
  function money(n) { return '$' + Math.round(n).toLocaleString('es-AR'); }
  function count() {
    var n = get().reduce(function (a, i) { return a + i.q; }, 0);
    document.querySelectorAll('[data-cart-n]').forEach(function (b) { b.textContent = n; b.hidden = !n; });
  }
  function toast(html) {
    var t = document.querySelector('.toast'); if (!t) return;
    t.innerHTML = html; t.classList.add('on');
    clearTimeout(t._h); t._h = setTimeout(function () { t.classList.remove('on'); }, 3200);
  }

  // which version of the web the visitor is browsing
  var file = location.pathname.split('/').pop();
  if (/^web-animada-v\d+\.html$/.test(file)) { try { sessionStorage.setItem('inuHome', file); } catch (e) {} }
  else {
    var home = null; try { home = sessionStorage.getItem('inuHome'); } catch (e) {}
    if (home) document.querySelectorAll('[data-home]').forEach(function (a) { a.setAttribute('href', home); });
  }

  // product page
  var pp = document.querySelector('.pp');
  if (pp) {
    var main = pp.querySelector('.main img');
    pp.querySelectorAll('.th button').forEach(function (b) {
      b.addEventListener('click', function () {
        main.src = b.dataset.src;
        pp.querySelectorAll('.th button').forEach(function (x) { x.classList.toggle('on', x === b); });
      });
    });
    var label = pp.querySelector('[data-color]');
    function pick(b) {
      pp.querySelectorAll('.sw').forEach(function (x) { x.classList.toggle('on', x === b); });
      if (label) label.textContent = b.dataset.name;
    }
    pp.querySelectorAll('.sw').forEach(function (b) { b.addEventListener('click', function () { pick(b); }); });
    var want = new URLSearchParams(location.search).get('c');
    if (want) pp.querySelectorAll('.sw').forEach(function (b) { if (b.dataset.name === want) pick(b); });
    pp.querySelectorAll('.sz').forEach(function (b) {
      b.addEventListener('click', function () { pp.querySelectorAll('.sz').forEach(function (x) { x.classList.toggle('on', x === b); }); });
    });
    var q = 1, qs = pp.querySelector('.qty span');
    pp.querySelectorAll('[data-q]').forEach(function (b) {
      b.addEventListener('click', function () { q = Math.max(1, Math.min(9, q + Number(b.dataset.q))); qs.textContent = q; });
    });
    pp.querySelector('.add').addEventListener('click', function () {
      var sw = pp.querySelector('.sw.on'), sz = pp.querySelector('.sz.on');
      var item = { slug: pp.dataset.slug, name: pp.dataset.name, price: Number(pp.dataset.price), img: pp.dataset.img,
                   color: sw ? sw.dataset.name : '', size: sz ? sz.textContent : '', q: q };
      var c = get(), same = c.filter(function (i) { return i.slug === item.slug && i.color === item.color && i.size === item.size; })[0];
      if (same) same.q += q; else c.push(item);
      put(c);
      toast('Agregado al carrito · <a href="web-carrito.html">Ver carrito →</a>');
    });
  }

  // cart page
  var cp = document.querySelector('section.cartp');  // the cart page (the menu's cart pill shares the class)
  if (cp) {
    var FREE = 60000, SHIP = 5500;
    function draw() {
      var c = get(), box = cp.querySelector('[data-items]');
      cp.querySelector('[data-empty]').hidden = c.length > 0;
      cp.querySelector('[data-sum]').hidden = c.length === 0;
      box.innerHTML = c.map(function (i, k) {
        var opt = [i.color, i.size].filter(Boolean).join(' · ');
        return '<div class="it"><a href="web-producto-' + i.slug + '.html"><img src="' + i.img + '" alt=""></a><div class="d"><a href="web-producto-' + i.slug + '.html"><b>' + i.name + '</b></a>'
          + '<small>' + opt + '</small><div class="qty"><button type="button" data-k="' + k + '" data-d="-1" aria-label="Menos">−</button><span>' + i.q + '</span>'
          + '<button type="button" data-k="' + k + '" data-d="1" aria-label="Más">+</button></div></div><div class="p">' + money(i.price * i.q)
          + '<button type="button" class="rm" data-rm="' + k + '">Quitar</button></div></div>';
      }).join('');
      var sub = c.reduce(function (a, i) { return a + i.price * i.q; }, 0), ship = sub >= FREE || !sub ? 0 : SHIP;
      cp.querySelector('[data-sub]').textContent = money(sub);
      cp.querySelector('[data-ship]').textContent = ship ? money(ship) : 'Gratis';
      cp.querySelector('[data-tot]').textContent = money(sub + ship);
      cp.querySelector('[data-cuotas]').textContent = '6 cuotas sin interés de ' + money((sub + ship) / 6);
      cp.querySelector('[data-free]').textContent = sub >= FREE ? 'Tenés envío gratis.' : 'Te faltan ' + money(FREE - sub) + ' para el envío gratis.';
      cp.querySelector('[data-freebar]').style.width = Math.min(100, sub / FREE * 100) + '%';
    }
    cp.addEventListener('click', function (e) {
      var t = e.target, c = get();
      if (t.dataset.d) { var i = c[t.dataset.k]; i.q = Math.max(0, i.q + Number(t.dataset.d)); if (!i.q) c.splice(t.dataset.k, 1); put(c); draw(); }
      if (t.dataset.rm) { c.splice(t.dataset.rm, 1); put(c); draw(); }
      if (t.hasAttribute('data-go')) cp.querySelector('[data-done]').hidden = false;
    });
    draw();
  }
  // review rows (#INUfam): drag with the mouse to scroll sideways (touch already swipes)
  document.querySelectorAll('.revs .track, .revs2 .track').forEach(function (t) {
    var down = false, x0 = 0, s0 = 0, moved = false;
    t.addEventListener('pointerdown', function (e) { if (e.pointerType !== 'mouse') return; down = true; moved = false; x0 = e.clientX; s0 = t.scrollLeft; t.style.scrollSnapType = 'none'; t.style.cursor = 'grabbing'; e.preventDefault(); });
    addEventListener('pointermove', function (e) { if (!down) return; var dx = e.clientX - x0; if (Math.abs(dx) > 4) moved = true; t.scrollLeft = s0 - dx; });
    addEventListener('pointerup', function () { if (!down) return; down = false; t.style.cursor = ''; t.style.scrollSnapType = ''; });
    t.addEventListener('click', function (e) { if (moved) { e.preventDefault(); e.stopPropagation(); } }, true);
  });
  count();
})();

/* scrolling strips (announcement bar, tickers, word stream): repeat the text until it always covers the screen,
   so no empty space shows on wide screens or before the fonts load; the speed stays the same */
(function () {
  var tracks = [].slice.call(document.querySelectorAll('.ann > div, .band > div, .stream .row'));
  if (!tracks.length) return;
  tracks.forEach(function (el) {
    el.dataset.src = el.innerHTML;
    el.dataset.dur = parseFloat(getComputedStyle(el).animationDuration) || 0;
  });
  function fill() {
    tracks.forEach(function (el) {
      var box = el.parentElement.getBoundingClientRect().width || innerWidth;
      el.innerHTML = el.dataset.src;
      var unit = el.scrollWidth || el.getBoundingClientRect().width;
      if (!unit) return;
      var n = Math.max(1, Math.ceil((2 * box + 40) / unit));
      if (n > 1) el.innerHTML = new Array(n + 1).join(el.dataset.src);
      if (+el.dataset.dur) el.style.animationDuration = (el.dataset.dur * n) + 's';
    });
  }
  fill();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fill);
  addEventListener('load', fill);
  var t; addEventListener('resize', function () { clearTimeout(t); t = setTimeout(fill, 200); });
})();
