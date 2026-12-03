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
  if (words.length > 1) setInterval(function () {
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
  var cdAll = $$('[data-cd]'), pillCd = $$('.pill-cd');
  var tick = function () {
    var s = Math.max(0, Math.floor((target - new Date()) / 1000));
    var d = Math.floor(s / 86400), h = Math.floor(s % 86400 / 3600), m = Math.floor(s % 3600 / 60), x = s % 60;
    var u = { d: pad(d), h: pad(h), m: pad(m), s: pad(x) };
    cdAll.forEach(function (e) { e.textContent = u[e.getAttribute('data-cd')]; });
    pillCd.forEach(function (e) { e.textContent = (d ? d + 'd ' : '') + pad(h) + ':' + pad(m) + ':' + pad(x); });
  };
  tick(); setInterval(tick, 1000);

  /* phone pill shows after the hero */
  var pill = $('.pill');
  var heroEl = $('.hero, .xh');
  var onPill = function () { if (!pill || !heroEl) return; var past = heroEl.getBoundingClientRect().bottom < 0; pill.classList.toggle('on', past); document.body.classList.toggle('past-hero', past); };
  window.addEventListener('scroll', onPill, { passive: true }); onPill();

  /* big words slide with the scroll, rows in opposite directions */
  var rows = $$('.big-r'), big = $('.big');
  var onBig = function () {
    if (RM || !big) return;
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
  var cmPh = $('.cm-ph'), cmImg = cmPh ? cmPh.querySelector('img') : null, mx = 0, my = 0, cx = 0, cy = 0, follow = 0;
  if (cmPh) $$('.cm-r').forEach(function (r) {
    r.addEventListener('click', function () { filter(r.getAttribute('data-f')); });
    r.addEventListener('mouseenter', function (e) {
      cmImg.src = r.getAttribute('data-src'); cmPh.classList.add('on');
      if (!follow) { cx = mx = e.clientX; cy = my = e.clientY; }
      cmPh.style.transform = 'translate(' + (cx - 140) + 'px,' + (cy - 170) + 'px)';
    });
  });
  var cm = $('.cm');
  if (cm && cmPh) cm.addEventListener('mouseleave', function () { cmPh.classList.remove('on'); });
  if (cm && cmPh) cm.addEventListener('mousemove', function (e) {
    mx = e.clientX; my = e.clientY;
    if (follow) return;
    var loop = function () {
      cx += (mx - cx) * 0.16; cy += (my - cy) * 0.16;
      cmPh.style.transform = 'translate(' + (cx - 140).toFixed(1) + 'px,' + (cy - 170).toFixed(1) + 'px)';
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
  var add = function (id, btn, quiet) {
    cart.push(id); store.set('cl-drop-bag', cart); renderBag();
    if (quiet) return;
    bagBtn.classList.remove('pop-n'); void bagBtn.offsetWidth; bagBtn.classList.add('pop-n');
    if (btn) { var t = btn.textContent; btn.textContent = '¡Adentro!'; setTimeout(function () { btn.textContent = t; }, 1300); }
    showToast({ face: DATA.p[id].img, b: 'Vos', s: 'te llevaste ' + DATA.p[id].name + '. Buena decisión.' });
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
  gAx.forEach(function (b) { b.addEventListener('click', function () { var t = $('.gt[data-a="' + b.getAttribute('data-a') + '"]'); if (t) showGuide(t.getAttribute('data-g')); }); });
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
    if (!gTiles.length) return;
    var keys = gTiles.map(function (t) { return t.getAttribute('data-g'); });
    var key = keys[Math.floor(Math.random() * keys.length)]; showGuide(key);
    var cards = $$('.gr[data-g="' + key + '"] .gc');
    $$('.gc.hit').forEach(function (c) { c.classList.remove('hit'); });
    var c = cards[Math.floor(Math.random() * cards.length)]; if (c) c.classList.add('hit');
    $('#regalos').scrollIntoView({ behavior: 'smooth' });
  };
  $$('.gift-rnd').forEach(function (b) { b.addEventListener('click', surprise); });
  $$('a[data-g]').forEach(function (l) {
    l.addEventListener('click', function () { var g = l.getAttribute('data-g'); if (g === 'rnd') { surprise(); } else { showGuide(g); } l.blur(); });
  });

  $$('.gp .add').forEach(function (b) { b.addEventListener('click', function () { add(b.closest('.gp').getAttribute('data-id'), b); }); });
  /* any button that names its cositas: data-add="id id id" */
  $$('[data-add]').forEach(function (b) {
    b.addEventListener('click', function () {
      var ids = b.getAttribute('data-add').split(' ');
      ids.forEach(function (id, k) { add(id, k === ids.length - 1 ? b : null, k < ids.length - 1); });
    });
  });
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
      showToast({ face: 'media/caras/' + (t[3] || 7) + '.jpg', b: t[0] + ' de ' + t[1], s: 'se llevó ' + DATA.p[t[2]].name + ' · hace ' + (1 + ti % 6) + ' min' });
    }
    setTimeout(loop, 15000);
  }, 7000);

  /* wheel */
  if ($('.wh-g')) (function () {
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
    ok.textContent = v.length >= 8 ? 'Guardado 48 h. Tu código: RULETA-' + (1000 + Math.floor(Math.random() * 8999)) + '. Te lo mandamos por WhatsApp.' : 'Ese número tiene pocos números. Probá de nuevo.';
  });
  $('.rul-reset').addEventListener('click', function () {
    store.set('cl-drop-wheel', null); spinB.disabled = false; spinB.textContent = 'Girar'; out.hidden = true; $('.rul-ok').hidden = true;
  });
  })();

  /* the queue */
  if ($('.fl-n')) (function () {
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
  })();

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
  if ($('.qz-again')) $('.qz-again').addEventListener('click', function () { votes = {}; $('.qz-r').hidden = true; qs[0].classList.add('on'); });

  /* club */
  if ($('.club-f')) $('.club-f').addEventListener('submit', function (e) { e.preventDefault(); $('.club-ok').hidden = false; });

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

  /* footer wordmark: one line, the full width of the page */
  var fits = $$('.ft-w .logo-w, .fitw');
  var fitFt = function () {
    fits.forEach(function (el) {
      var box = el.parentElement, cs = getComputedStyle(box), cw = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      el.style.fontSize = '100px';
      var w = el.getBoundingClientRect().width;
      if (w) el.style.fontSize = Math.min(+(el.getAttribute('data-max') || 9999), 100 * cw / w * 0.995).toFixed(2) + 'px';
    });
  };
  $$('a[data-f]').forEach(function (a) { a.addEventListener('click', function () { filter(a.getAttribute('data-f')); }); });
  fitFt(); window.addEventListener('resize', fitFt);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitFt);
  window.addEventListener('load', fitFt);

  /* variants: price chips on the gondola (hasta 10 lucas…) */
  var pcs = $$('.pchip'), gpsAll = $$('.g-grid .gp');
  pcs.forEach(function (b) {
    b.addEventListener('click', function () {
      var lo = +b.getAttribute('data-lo'), hi = +b.getAttribute('data-hi');
      pcs.forEach(function (x) { x.classList.toggle('on', x === b); });
      tabs.forEach(function (t) { t.classList.toggle('on', t.getAttribute('data-f') === 'all'); });
      gpsAll.forEach(function (g) { var p = +g.getAttribute('data-pr'); g.classList.toggle('hide', p < lo || p > hi); });
    });
  });
  tabs.forEach(function (t) { t.addEventListener('click', function () { pcs.forEach(function (x) { x.classList.toggle('on', x.getAttribute('data-lo') === '0' && x.getAttribute('data-hi') === '999999999'); }); }); });

  /* variants: selling slider, 5 s a slide, loops forward, arrows only restart the clock */
  $$('.xsl').forEach(function (sl) {
    var track = sl.querySelector('.xsl-t'), slides = $$('.xsl-s', track), n = slides.length, i = 0, tm = 0;
    if (n < 2) return;
    track.appendChild(slides[0].cloneNode(true)).setAttribute('aria-hidden', 'true');
    var dots = $$('.xsl-d button', sl);
    var go = function (k, instant) {
      i = k;
      track.style.transition = instant ? 'none' : 'transform .8s cubic-bezier(.22,1,.36,1)';
      track.style.transform = 'translate3d(' + (-100 * i) + '%,0,0)';
      dots.forEach(function (d, j) { d.classList.toggle('on', j === i % n); });
      if (i === n) setTimeout(function () { go(0, true); }, 820);
    };
    var next = function () { if (i >= n) return; go(i + 1); };
    var prev = function () { if (i === 0) { go(n, true); requestAnimationFrame(function () { requestAnimationFrame(function () { go(n - 1); }); }); } else go(i - 1); };
    var clock = function () { clearInterval(tm); tm = setInterval(function () { if (!document.hidden) next(); }, 5000); };
    sl.querySelector('.xsl-n').addEventListener('click', function () { next(); clock(); });
    sl.querySelector('.xsl-p').addEventListener('click', function () { prev(); clock(); });
    dots.forEach(function (d, j) { d.addEventListener('click', function () { go(j); clock(); }); });
    var x0 = null;
    track.addEventListener('touchstart', function (e) { x0 = e.touches[0].clientX; }, { passive: true });
    track.addEventListener('touchend', function (e) { if (x0 === null) return; var dx = e.changedTouches[0].clientX - x0; if (Math.abs(dx) > 40) { if (dx < 0) next(); else prev(); clock(); } x0 = null; });
    clock();
  });

  /* variants: compare two cositas */
  $$('.cmp').forEach(function (box) {
    var sels = $$('select', box);
    var draw = function () {
      sels.forEach(function (s, k) {
        var p = DATA.p[s.value], col = box.querySelectorAll('.cmp-c')[k];
        col.querySelector('img').src = p.img; col.querySelector('img').alt = p.name;
        col.querySelector('.cmp-n').textContent = p.n;
        col.querySelector('.cmp-p').textContent = money(p.price);
        col.querySelector('.cmp-l').textContent = p.line;
        col.querySelector('.cmp-q').textContent = p.stock === 0 ? 'agotado' : (p.stock < 12 ? 'quedan ' + p.stock : 'hay stock');
        col.querySelector('.cmp-k').textContent = p.cat;
        col.querySelector('.cmp-c3').textContent = money(Math.ceil(p.price / 30) * 10);
        var b = col.querySelector('.cmp-add'); b.setAttribute('data-id', s.value); b.disabled = p.stock === 0;
      });
      var a = DATA.p[sels[0].value], b = DATA.p[sels[1].value], v = box.querySelector('.cmp-v');
      v.textContent = a.price === b.price ? 'Mismo precio. Llevate las dos y listo.' :
        'La diferencia son ' + money(Math.abs(a.price - b.price)) + '. ' + (Math.abs(a.price - b.price) < 15000 ? 'Una pizza. Llevate las dos.' : 'Un finde largo. Pensalo con la almohada (y con la Brisa).');
    };
    sels.forEach(function (s) { s.addEventListener('change', draw); });
    $$('.cmp-add', box).forEach(function (b) { b.addEventListener('click', function () { add(b.getAttribute('data-id'), b); }); });
    draw();
  });

  /* variants: dilapido mi sueldo — how much of the salary the bag eats */
  $$('.sld').forEach(function (box) {
    var range = box.querySelector('input[type=range]'), out = box.querySelector('.sld-v'), bar = box.querySelector('.sld-bar i'),
      pct = box.querySelector('.sld-pct'), msg = box.querySelector('.sld-m'), tot = box.querySelector('.sld-t'), picks = $$('.sld-c', box);
    var draw = function () {
      var s = +range.value, t = 0;
      picks.forEach(function (c) { if (c.getAttribute('aria-pressed') === 'true') t += +c.getAttribute('data-pr'); });
      out.textContent = money(s); tot.textContent = money(t);
      var p = Math.min(100, Math.round(t / s * 100));
      bar.style.width = p + '%'; pct.textContent = p + '%';
      msg.textContent = t === 0 ? 'Tocá las cositas que te llevarías. Sin culpa, es un simulacro.' :
        p < 5 ? 'Esto no es dilapidar, es invertir en felicidad.' :
        p < 15 ? 'Todavía llegás a fin de mes. Justo, pero llegás.' :
        p < 35 ? 'Por esto no llego a fin de mes. Y no me arrepiento.' : 'Dilapidaste tu sueldo con estilo. Tu contador llora, tu casa brilla.';
      box.querySelector('.sld-add').setAttribute('data-ids', picks.filter(function (c) { return c.getAttribute('aria-pressed') === 'true'; }).map(function (c) { return c.getAttribute('data-id'); }).join(' '));
    };
    picks.forEach(function (c) { c.addEventListener('click', function () { c.setAttribute('aria-pressed', c.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); draw(); }); });
    range.addEventListener('input', draw);
    box.querySelector('.sld-add').addEventListener('click', function () {
      var ids = (this.getAttribute('data-ids') || '').split(' ').filter(Boolean), b = this;
      ids.forEach(function (id, k) { add(id, k === ids.length - 1 ? b : null, k < ids.length - 1); });
    });
    draw();
  });

  /* variants: gift finder — who, how much, done */
  $$('.gfd').forEach(function (box) {
    var who = null, steps = $$('.gfd-s', box), res = box.querySelector('.gfd-r');
    var show = function (k) { steps.forEach(function (s, j) { s.hidden = j !== k; }); res.hidden = k !== steps.length; };
    $$('[data-who]', box).forEach(function (b) { b.addEventListener('click', function () { who = b.getAttribute('data-who'); show(1); }); });
    $$('[data-max]', box).forEach(function (b) {
      b.addEventListener('click', function () {
        var max = +b.getAttribute('data-max'), g = DATA.g[who] || [], ids = g.filter(function (id) { return DATA.p[id].price <= max && DATA.p[id].stock > 0; });
        Object.keys(DATA.p).forEach(function (id) { if (ids.length < 4 && ids.indexOf(id) < 0 && DATA.p[id].price <= max && DATA.p[id].stock > 0 && DATA.order.indexOf(id) >= 0) ids.push(id); });
        ids = ids.length > 4 && ids.length < 8 ? ids.slice(0, 4) : ids.slice(0, 8);
        res.querySelector('.gfd-h').textContent = ids.length + ' regalos para ' + b.closest('.gfd').querySelector('[data-who="' + who + '"] b').textContent.toLowerCase() + ', ' + b.textContent.toLowerCase();
        res.querySelector('.gfd-g').innerHTML = ids.map(function (id) {
          var p = DATA.p[id];
          return '<article class="gfd-c"><img src="' + p.img + '" alt="' + p.name + '"><b>' + p.n + '</b><span>' + money(p.price) + '</span><button class="btn sm" type="button" data-id="' + id + '">Lo quiero</button></article>';
        }).join('');
        $$('.gfd-g button', res).forEach(function (x) { x.addEventListener('click', function () { add(x.getAttribute('data-id'), x); }); });
        show(steps.length);
      });
    });
    $$('.gfd-back', box).forEach(function (b) { b.addEventListener('click', function () { show(0); }); });
  });

  /* variants: the 'por esto no llego a fin de mes' receipts */
  $$('.tkt').forEach(function (box) {
    var tb = $$('.tkt-tab', box), rs = $$('.tkt-r', box);
    tb.forEach(function (b, k) { b.addEventListener('click', function () { tb.forEach(function (x) { x.classList.toggle('on', x === b); }); rs.forEach(function (r, j) { r.hidden = j !== k; }); }); });
  });

  /* rise in on scroll */
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px' });
    $$('.sec-h, .g-grid .gp, .rv, .cm-r, .rul-t, .tele-t, .tk, .fl-t, .club-t, .xs-h').forEach(function (el) { el.classList.add('rv-in'); io.observe(el); });
  }
})();
