/* Cositas Lindas Co. · la tienda de drops. Demo: nothing is charged and nothing leaves the page. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var DATA = JSON.parse($('#dp-data').textContent);
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var money = function (n) { return '$' + String(n).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };

  /* header: pill shadow once the strip leaves; phone menu */
  var hd = $('.hd');
  var onScrollHd = function () { hd.classList.toggle('up', window.scrollY > 30); };
  window.addEventListener('scroll', onScrollHd, { passive: true }); onScrollHd();
  var burger = $('.burger');
  var setMenu = function (open) {
    document.body.classList.toggle('mm-open', open);
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? 'Cerrar el menú' : 'Abrir el menú');
    $('.mm').setAttribute('aria-hidden', open ? 'false' : 'true');
  };
  burger.addEventListener('click', function () { setMenu(!document.body.classList.contains('mm-open')); });
  $$('.mm a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });

  /* hero: word and colour change, both cards change with it */
  var words = $$('.rot .w'), lifes = $$('.hc-a'), prods = $$('.hc-b'), wi = 0;
  setInterval(function () {
    if (document.hidden) return;
    var prev = wi; wi = (wi + 1) % words.length;
    words[prev].classList.remove('on'); words[prev].classList.add('out');
    setTimeout(function () { words[prev].classList.remove('out'); }, 750);
    words[wi].classList.add('on');
    lifes[prev].classList.remove('on'); lifes[wi].classList.add('on');
    prods[prev].classList.remove('on'); prods[wi].classList.add('on');
  }, RM ? 4200 : 2400);

  /* countdown to the next Thursday 20 h */
  var target = (function () {
    var d = new Date(); var t = new Date(d); t.setHours(20, 0, 0, 0);
    var add = (4 - d.getDay() + 7) % 7; t.setDate(d.getDate() + add);
    if (t <= d) t.setDate(t.getDate() + 7);
    return t;
  })();
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var cdEls = {}; $$('[data-cd]').forEach(function (e) { cdEls[e.getAttribute('data-cd')] = e; });
  var pillCd = $('.pill-cd');
  var tick = function () {
    var s = Math.max(0, Math.floor((target - new Date()) / 1000));
    var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
    cdEls.d.textContent = pad(d); cdEls.h.textContent = pad(h); cdEls.m.textContent = pad(m); cdEls.s.textContent = pad(x);
    pillCd.textContent = (d ? d + 'd ' : '') + pad(h) + ':' + pad(m) + ':' + pad(x);
  };
  tick(); setInterval(tick, 1000);

  /* phone pill shows after the hero */
  var pill = $('.pill');
  var heroEl = $('.hero');
  var onPill = function () { var past = heroEl.getBoundingClientRect().bottom < 0; pill.classList.toggle('on', past); document.body.classList.toggle('past-hero', past); };
  window.addEventListener('scroll', onPill, { passive: true }); onPill();

  /* big words slide with the scroll, rows in opposite directions */
  var rows = $$('.big-r'), big = $('.big');
  var onBig = function () {
    if (RM) return;
    var r = big.getBoundingClientRect(), vh = window.innerHeight;
    if (r.bottom < 0 || r.top > vh) return;
    var p = (vh - r.top) / (vh + r.height);
    rows.forEach(function (row) {
      var dir = +row.getAttribute('data-dir'), w = row.scrollWidth / 2;
      var x = dir < 0 ? -p * w * 0.6 : -w * 0.6 + p * w * 0.6;
      row.style.transform = 'translate3d(' + x.toFixed(1) + 'px,0,0)';
    });
  };

  /* drop cards: the one underneath shrinks a little as the next one lands on it */
  var cards = $$('.dk');
  var onCards = function () {
    if (RM) return;
    for (var i = 0; i < cards.length - 1; i++) {
      var a = cards[i].getBoundingClientRect(), b = cards[i + 1].getBoundingClientRect();
      var p = Math.min(1, Math.max(0, 1 - (b.top - a.top) / a.height));
      var inner = cards[i].firstElementChild;
      inner.style.transform = 'scale(' + (1 - p * 0.06).toFixed(4) + ')';
      inner.style.filter = p > 0.01 ? 'brightness(' + (1 - p * 0.18).toFixed(3) + ')' : '';
    }
  };
  var raf = 0;
  window.addEventListener('scroll', function () {
    if (raf) return;
    raf = requestAnimationFrame(function () { raf = 0; onBig(); onCards(); });
  }, { passive: true });
  window.addEventListener('resize', function () { onBig(); onCards(); });
  onBig(); onCards();

  /* gondola filter */
  var tabs = $$('.tab'), gps = $$('.g-grid .gp');
  var filter = function (f) {
    tabs.forEach(function (t) { t.classList.toggle('on', t.getAttribute('data-f') === f); });
    gps.forEach(function (g) { g.classList.toggle('hide', f !== 'all' && g.getAttribute('data-cat') !== f); });
  };
  tabs.forEach(function (t) { t.addEventListener('click', function () { filter(t.getAttribute('data-f')); }); });

  /* categories: rows filter the gondola; the photo follows the cursor */
  var cmPh = $('.cm-ph'), cmImg = cmPh.querySelector('img'), mx = 0, my = 0, cx = 0, cy = 0, follow = 0;
  $$('.cm-r').forEach(function (r) {
    r.addEventListener('click', function () { filter(r.getAttribute('data-f')); });
    r.addEventListener('mouseenter', function (e) {
      cmImg.src = r.getAttribute('data-src'); cmPh.classList.add('on');
      if (!follow) { cx = mx = e.clientX; cy = my = e.clientY; }
      cmPh.style.transform = 'translate(' + (cx - 140) + 'px,' + (cy - 170) + 'px) rotate(-4deg) scale(1)';
    });
  });
  var cm = $('.cm');
  cm.addEventListener('mouseleave', function () { cmPh.classList.remove('on'); cmPh.style.transform += ' scale(.6)'; });
  cm.addEventListener('mousemove', function (e) {
    mx = e.clientX; my = e.clientY;
    if (follow) return;
    var loop = function () {
      cx += (mx - cx) * 0.16; cy += (my - cy) * 0.16;
      var rot = Math.max(-12, Math.min(12, (mx - cx) * 0.12));
      cmPh.style.transform = 'translate(' + (cx - 140).toFixed(1) + 'px,' + (cy - 170).toFixed(1) + 'px) rotate(' + rot.toFixed(2) + 'deg)';
      if (Math.abs(mx - cx) > 0.3 || Math.abs(my - cy) > 0.3) follow = requestAnimationFrame(loop); else follow = 0;
    };
    follow = requestAnimationFrame(loop);
  });

  /* bag */
  var bagBtn = $('.bag'), bagN = $('.bag-n'), drawer = $('.drawer');
  var cart = store.get('cl-drop-bag', []);
  var renderBag = function () {
    var n = cart.length, tot = 0;
    bagN.textContent = n;
    var html = cart.map(function (id, k) {
      var p = DATA.p[id]; tot += p.price;
      return '<li><img src="' + p.img + '" alt=""><span><b>' + p.n + '</b><br><small>' + p.line + '</small></span><b>' + money(p.price) + '</b></li>';
    }).join('');
    $('.dr-l').innerHTML = html;
    $('.dr-e').hidden = n > 0; $('.dr-f').hidden = n === 0;
    $('.dr-t b').textContent = money(tot);
    $('.dr-free').textContent = tot >= 50000 ? 'Tenés envío gratis. Festejá.' : 'Te faltan ' + money(50000 - tot) + ' para el envío gratis';
  };
  var add = function (id, btn) {
    cart.push(id); store.set('cl-drop-bag', cart); renderBag();
    bagBtn.classList.remove('pop-n'); void bagBtn.offsetWidth; bagBtn.classList.add('pop-n');
    if (btn) { var t = btn.textContent; btn.textContent = '¡Adentro!'; setTimeout(function () { btn.textContent = t; }, 1300); }
    showToast({ face: 'media/caras/8.jpg', b: 'Vos', s: 'te llevaste ' + DATA.p[id].name + '. Buena decisión.' });
  };
  /* para regalar: axis tabs, tiles, guides, hearts, surprise */
  var gAx = $$('.ga'), gTiles = $$('.gt'), gRes = $$('.gr');
  var showGuide = function (key) {
    var t = $('.gt[data-g="' + key + '"]'); if (!t) return;
    var a = t.getAttribute('data-a');
    gAx.forEach(function (b) { b.classList.toggle('on', b.getAttribute('data-a') === a); });
    gTiles.forEach(function (b) { b.hidden = b.getAttribute('data-a') !== a; b.classList.toggle('on', b === t); });
    gRes.forEach(function (r) { var on = r.getAttribute('data-g') === key; r.hidden = !on; r.classList.toggle('on', on); });
  };
  gAx.forEach(function (b) { b.addEventListener('click', function () { showGuide($('.gt[data-a="' + b.getAttribute('data-a') + '"]').getAttribute('data-g')); }); });
  gTiles.forEach(function (b) { b.addEventListener('click', function () { showGuide(b.getAttribute('data-g')); }); });
  var saved = store.get('cl-drop-saved', {});
  $$('.gc-h').forEach(function (h) {
    var id = h.closest('.gc').getAttribute('data-id'), n = h.closest('.gc').querySelector('.gc-s i');
    if (saved[id]) { h.setAttribute('aria-pressed', 'true'); n.textContent = +n.textContent + 1; }
    h.addEventListener('click', function () {
      var on = h.getAttribute('aria-pressed') !== 'true';
      h.setAttribute('aria-pressed', on ? 'true' : 'false'); n.textContent = +n.textContent + (on ? 1 : -1);
      if (on) saved[id] = 1; else delete saved[id]; store.set('cl-drop-saved', saved);
    });
  });
  var surprise = function () {
    var keys = gTiles.map(function (t) { return t.getAttribute('data-g'); });
    var key = keys[Math.floor(Math.random() * keys.length)]; showGuide(key);
    var cards = $$('.gr[data-g="' + key + '"] .gc');
    $$('.gc.hit').forEach(function (c) { c.classList.remove('hit'); });
    var c = cards[Math.floor(Math.random() * cards.length)]; if (c) c.classList.add('hit');
    $('#regalos').scrollIntoView({ behavior: 'smooth' });
  };
  $('.gift-rnd').addEventListener('click', surprise);
  $$('.mega a[data-g]').forEach(function (l) {
    l.addEventListener('click', function () { var g = l.getAttribute('data-g'); if (g === 'rnd') { surprise(); } else { showGuide(g); } l.blur(); });
  });

  $$('.gp .add').forEach(function (b) { b.addEventListener('click', function () { add(b.closest('.gp').getAttribute('data-id'), b); }); });
  var openDrawer = function (o) { drawer.hidden = !o; };
  bagBtn.addEventListener('click', function () { openDrawer(true); });
  $('.dr-x').addEventListener('click', function () { openDrawer(false); });
  drawer.addEventListener('click', function (e) { if (e.target === drawer) openDrawer(false); });
  $('.dr-clear').addEventListener('click', function () { cart = []; store.set('cl-drop-bag', cart); renderBag(); });
  renderBag();

  /* purchase toasts with faces */
  var toast = $('.toast'), tImg = toast.querySelector('img'), tB = toast.querySelector('b'), tS = toast.querySelector('span'), tT = 0;
  function showToast(o) {
    tImg.src = o.face; tB.textContent = o.b; tS.textContent = o.s;
    toast.classList.add('on'); clearTimeout(tT);
    tT = setTimeout(function () { toast.classList.remove('on'); }, 4200);
  }
  var ti = 0;
  setTimeout(function loop() {
    if (!document.hidden && !$('.pop.on') && drawer.hidden) {
      var t = DATA.toasts[ti % DATA.toasts.length]; ti++;
      showToast({ face: 'media/caras/' + ((ti % 7) + 1) + '.jpg', b: t[0] + ' de ' + t[1], s: 'se llevó ' + DATA.p[t[2]].name + ' · hace ' + (1 + ti % 6) + ' min' });
    }
    setTimeout(loop, 15000);
  }, 7000);

  /* wheel */
  var g = $('.wh-g'), spinB = $('.spin'), out = $('.rul-out'), N = DATA.w.length, rot = 0, spinning = false;
  var showPrize = function (k) {
    out.hidden = false; $('.rul-p').textContent = DATA.w[k];
    spinB.textContent = DATA.w[k] === 'Otra vuelta' ? 'Otra' : 'Listo';
  };
  var prev = store.get('cl-drop-wheel', null);
  if (prev !== null) { rot = 360 * 2 - (prev * 360 / N + 180 / N); g.style.transform = 'rotate(' + rot + 'deg)'; showPrize(prev); spinB.disabled = DATA.w[prev] !== 'Otra vuelta'; }
  spinB.addEventListener('click', function () {
    if (spinning || spinB.disabled) return;
    spinning = true; spinB.disabled = true; out.hidden = true;
    var k = Math.floor(Math.random() * N);
    var target = rot - (rot % 360) + 360 * (RM ? 1 : 6) + (360 - (k * 360 / N + 180 / N)) + (Math.random() * 18 - 9);
    rot = target;
    g.style.transition = 'transform ' + (RM ? 0.2 : 4.6) + 's cubic-bezier(.12,.62,.08,1)';
    g.style.transform = 'rotate(' + rot + 'deg)';
    setTimeout(function () {
      spinning = false; store.set('cl-drop-wheel', k); showPrize(k);
      spinB.disabled = DATA.w[k] !== 'Otra vuelta';
      if (DATA.w[k] === 'Otra vuelta') store.set('cl-drop-wheel', null);
    }, RM ? 300 : 4750);
  });
  $('.rul-f').addEventListener('submit', function (e) {
    e.preventDefault();
    var v = $('#rul-w').value.replace(/\D/g, '');
    var ok = $('.rul-ok'); ok.hidden = false;
    ok.textContent = v.length >= 8 ? 'Guardado 48 h. Tu código: RULETA-' + (1000 + Math.floor(Math.random() * 8999)) + '. (Demo: no se mandó nada.)' : 'Ese número tiene pocos números. Probá de nuevo.';
  });
  $('.rul-reset').addEventListener('click', function () {
    store.set('cl-drop-wheel', null); spinB.disabled = false; spinB.textContent = 'Girar'; out.hidden = true; $('.rul-ok').hidden = true;
  });

  /* the queue */
  var fl = store.get('cl-drop-fila', 214), flN = $('.fl-n'), flL = $('.fl-left'), flBar = $('.fl-bar'), flMsg = $('.tk-msg');
  var drawFila = function () {
    flN.textContent = ('000' + fl).slice(-4); flL.textContent = Math.max(0, fl - 1);
    flBar.style.width = Math.max(4, 100 - fl / 3) + '%';
  };
  drawFila();
  $('.fl-inv').addEventListener('click', function () {
    if (fl <= 1) { flMsg.textContent = 'Sos la número 1. No hay más adelante. Respirá.'; return; }
    var from = fl, to = Math.max(1, fl - 10), t0 = performance.now();
    var step = function (t) {
      var p = Math.min(1, (t - t0) / 700); fl = Math.round(from + (to - from) * p); drawFila();
      if (p < 1) requestAnimationFrame(step); else { store.set('cl-drop-fila', fl); flMsg.textContent = fl <= 50 ? '¡Top 50! Ya tenés 15% en el drop.' : 'Diez lugares adelante. Seguí, que se puede.'; }
    };
    requestAnimationFrame(step);
  });
  $('.fl-copy').addEventListener('click', function () {
    var link = location.origin + location.pathname + '?fila=' + ('000' + fl).slice(-4) + '#fila';
    var done = function () { flMsg.textContent = 'Link copiado. Mandáselo a la que siempre llega tarde.'; };
    if (navigator.clipboard) navigator.clipboard.writeText(link).then(done, done); else done();
  });

  /* quiz */
  var qs = $$('.qz-q'), votes = {}, last = '';
  qs.forEach(function (q, k) {
    $$('button', q).forEach(function (b) {
      b.addEventListener('click', function () {
        var v = b.getAttribute('data-v'); votes[v] = (votes[v] || 0) + 1; last = v;
        q.classList.remove('on');
        if (qs[k + 1]) qs[k + 1].classList.add('on'); else result();
      });
    });
  });
  function result() {
    var best = last, bn = 0;
    Object.keys(votes).forEach(function (v) { if (votes[v] > bn || (votes[v] === bn && v === last)) { best = v; bn = votes[v]; } });
    var r = DATA.q[best], p = DATA.p[r[0]], box = $('.qz-r');
    box.querySelector('img').src = p.img; box.querySelector('img').alt = p.name;
    box.querySelector('h3').textContent = r[1]; box.querySelector('.qz-l').textContent = r[2];
    box.querySelector('.pr b').textContent = p.n + ' · ' + money(p.price);
    box.querySelector('.add').onclick = function () { add(r[0], this); };
    box.hidden = false;
  }
  $('.qz-again').addEventListener('click', function () { votes = {}; $('.qz-r').hidden = true; qs[0].classList.add('on'); });

  /* club */
  $('.club-f').addEventListener('submit', function (e) { e.preventDefault(); $('.club-ok').hidden = false; });

  /* discount pop-up: after a while, on exit intent, or deep in the page on phones; once */
  var pop = $('.pop'), popSeen = store.get('cl-drop-pop', 0);
  var openPop = function () {
    if (popSeen || !pop.hidden || document.body.classList.contains('mm-open') || !drawer.hidden) return;
    popSeen = 1; pop.hidden = false; requestAnimationFrame(function () { pop.classList.add('on'); });
    $('.pop-x').focus();
  };
  var closePop = function () { pop.classList.remove('on'); store.set('cl-drop-pop', 1); setTimeout(function () { pop.hidden = true; }, 350); };
  window.__dropPop = function () { popSeen = 0; openPop(); };
  setTimeout(openPop, 16000);
  document.addEventListener('mouseout', function (e) { if (!e.relatedTarget && e.clientY < 8) openPop(); });
  window.addEventListener('scroll', function () {
    if (window.innerWidth < 900 && window.scrollY > document.body.scrollHeight * 0.55) openPop();
  }, { passive: true });
  $('.pop-x').addEventListener('click', closePop);
  $('.pop-no').addEventListener('click', closePop);
  pop.addEventListener('click', function (e) { if (e.target === pop) closePop(); });
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (!pop.hidden) closePop(); if (!drawer.hidden) openDrawer(false); if (document.body.classList.contains('mm-open')) setMenu(false);
  });
  $('.pop-copy').addEventListener('click', function () {
    var b = this; var done = function () { b.textContent = 'copiado'; };
    if (navigator.clipboard) navigator.clipboard.writeText('COSITA10').then(done, done); else done();
  });
  $('.pop-f').addEventListener('submit', function (e) { e.preventDefault(); $('.pop-ok').hidden = false; this.hidden = true; });

  /* rise in on scroll */
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    $$('.sec-h, .g-grid .gp, .rv, .cm-r, .rul-t, .tele-t, .tk, .fl-t, .club-t').forEach(function (el) { el.classList.add('rv-in'); io.observe(el); });
  }
})();
