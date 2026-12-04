/* Cositas Lindas Co. · la feria de drops (drop-v002 … v012). Everything stays in this browser (localStorage, one prefix per
   page): nothing is charged or sent. Nothing moves on its own: every motion here answers a tap (owner, 2026-12-03). */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var DATA = JSON.parse($('#d2-data').textContent);
  var KP = 'cl-' + (DATA.k || 'd2') + '-';
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var money = function (n) { return '$' + String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(KP + k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(KP + k, JSON.stringify(v)); } catch (e) {} }
  };
  var ymd = function (d) { d = d || new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); };
  var TODAY = ymd(), YEST = ymd(new Date(Date.now() - 864e5));
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var rnd = function (n) { return Math.floor(Math.random() * n); };
  var r100 = function (n) { return Math.round(n / 100) * 100; };
  var COLORS = ['#F2BD1D', '#EA7FA8', '#4C9DCC', '#22A84E', '#EB7A2F', '#7B4ECB', '#C9B3E2', '#FFF3E0'];
  var daySeed = (function () { var s = 0; TODAY.split('').forEach(function (c) { s = (s * 31 + c.charCodeAt(0)) % 9973; }); return s; })();

  /* ---------- fx: confetti, floating points, things that fly into the bag (only after a tap) ---------- */
  var fx = $('.fx');
  function confetti(x, y, n) {
    if (RM) return;
    for (var i = 0; i < (n || 70); i++) {
      var c = document.createElement('i'); c.className = 'cf';
      c.style.left = x + 'px'; c.style.top = y + 'px'; c.style.background = COLORS[i % COLORS.length];
      if (i % 3 === 0) c.style.borderRadius = '50%';
      fx.appendChild(c);
      var a = Math.random() * Math.PI * 2, v = 120 + Math.random() * 320;
      var dx = Math.cos(a) * v, dy = Math.sin(a) * v - 180;
      var an = c.animate([
        { transform: 'translate(0,0)', opacity: 1 },
        { transform: 'translate(' + dx * 0.7 + 'px,' + dy * 0.7 + 'px)', opacity: 1, offset: 0.45 },
        { transform: 'translate(' + dx + 'px,' + (dy + 520) + 'px)', opacity: 0 }
      ], { duration: 1500 + Math.random() * 900, easing: 'cubic-bezier(.2,.6,.4,1)' });
      an.onfinish = (function (el) { return function () { el.remove(); }; })(c);
    }
  }
  function confettiAt(el, n) { var r = el.getBoundingClientRect(); confetti(r.left + r.width / 2, r.top + r.height / 2, n); }
  function plus(el, txt) {
    var r = el.getBoundingClientRect(), p = document.createElement('span');
    p.className = 'plus'; p.textContent = txt; p.style.left = (r.left + r.width / 2) + 'px'; p.style.top = (r.top) + 'px';
    fx.appendChild(p);
    var an = p.animate([{ transform: 'translate(-50%,0)', opacity: 0 }, { transform: 'translate(-50%,-30px)', opacity: 1, offset: 0.25 },
      { transform: 'translate(-50%,-80px)', opacity: 0 }], { duration: RM ? 600 : 1300, easing: 'ease-out' });
    an.onfinish = function () { p.remove(); };
  }
  function fly(fromEl, toEl, done) {
    var a = fromEl.getBoundingClientRect(), b = toEl.getBoundingClientRect();
    if (RM || !a.width) { done && done(); return; }
    var c = fromEl.cloneNode(true); c.classList.add('flying');
    c.style.left = a.left + 'px'; c.style.top = a.top + 'px'; c.style.width = a.width + 'px'; c.style.height = a.height + 'px';
    document.body.appendChild(c);
    var dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
    var an = c.animate([{ transform: 'translate(0,0) scale(1)', opacity: 1 },
      { transform: 'translate(' + dx * 0.5 + 'px,' + (dy * 0.5 - 80) + 'px) scale(.55)', opacity: 1, offset: 0.5 },
      { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(.08)', opacity: 0.6 }], { duration: 850, easing: 'cubic-bezier(.5,0,.3,1)' });
    an.onfinish = function () { c.remove(); done && done(); };
  }
  function bump(el) { if (!el) return; el.classList.remove('pop-n'); void el.offsetWidth; el.classList.add('pop-n'); }

  /* ---------- header: a row that becomes a floating pill; phone menu ---------- */
  var hd = $('.hd');
  var onHd = function () { hd.classList.toggle('up', window.scrollY > 40); };
  window.addEventListener('scroll', onHd, { passive: true }); onHd();
  var burger = $('.burger');
  var setMenu = function (open) {
    document.body.classList.toggle('mm-open', open);
    burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    burger.setAttribute('aria-label', open ? 'Cerrar el menú' : 'Abrir el menú');
    $('.mm').setAttribute('aria-hidden', open ? 'false' : 'true');
  };
  burger.addEventListener('click', function () { setMenu(!document.body.classList.contains('mm-open')); });
  $$('.mm a').forEach(function (a) { a.addEventListener('click', function () { setMenu(false); }); });

  /* ---------- toasts ---------- */
  var toast = $('.toast'), tImg = toast.querySelector('img'), tB = toast.querySelector('b'), tS = toast.querySelector('span'), tT = 0;
  function showToast(face, b, s) {
    tImg.src = face; tB.textContent = b; tS.textContent = s;
    toast.classList.add('on'); clearTimeout(tT);
    tT = setTimeout(function () { toast.classList.remove('on'); }, 4200);
  }

  /* ---------- cositas puntos ---------- */
  var coins = store.get('coins', 0);
  var coinsBtn = $('.coins');
  function drawCoins() {
    $$('.coins-n').forEach(function (e) { e.textContent = coins.toLocaleString('es-AR'); });
    $$('.coins-pesos').forEach(function (e) { e.textContent = money(coins); });
  }
  function addCoins(n, el) {
    coins += n; store.set('coins', coins); drawCoins(); bump(coinsBtn);
    if (el) plus(el, '+' + n + ' puntos');
    renderBag();
  }
  coinsBtn.addEventListener('click', function () { var j = $('#juegos'); if (j) j.scrollIntoView({ behavior: RM ? 'auto' : 'smooth' }); });

  /* ---------- the bag, the coupon and the prize bar ---------- */
  var bagBtn = $('.bag'), drawer = $('.drawer');
  var bag = store.get('bag', []);
  var coupon = store.get('coupon', null);
  var earned = store.get('earned', {});
  var useP = store.get('use', false);
  var useBox = $('.dr-use'); useBox.checked = !!useP;
  useBox.addEventListener('change', function () { useP = useBox.checked; store.set('use', useP); renderBag(); });
  var MILES = DATA.miles, GOAL = DATA.goal;
  function totals() {
    var sub = 0, n = 0;
    bag.forEach(function (it) { sub += it.pr * it.q; n += it.q; });
    var disc = coupon && coupon.k === 'pct' ? Math.round(sub * coupon.v / 100) : 0;
    var pts = useP ? Math.min(coins, Math.max(0, sub - disc)) : 0;
    var freeShip = sub >= 50000 || (coupon && coupon.k === 'ship');
    var ship = sub === 0 || freeShip ? 0 : 4900;
    return { sub: sub, n: n, disc: disc, pts: pts, ship: ship, freeShip: freeShip, tot: Math.max(0, sub - disc - pts + ship) };
  }
  function nextMile(sub) { for (var i = 0; i < MILES.length; i++) if (sub < MILES[i][0]) return MILES[i]; return null; }
  function setHTML(sel, h) { var e = $(sel); if (e) e.innerHTML = h; }
  function renderBag() {
    var t = totals();
    $('.bag-n').textContent = t.n;
    $('.bag-c').hidden = !coupon;
    $('.dr-l').innerHTML = bag.map(function (it, k) {
      var p = DATA.p[it.id];
      return '<li><img src="' + p.img + '" alt=""><span><b>' + p.n + '</b>' + (it.tag ? ' <small>· ' + it.tag + '</small>' : '') +
        '<br><span class="q"><button type="button" data-k="' + k + '" data-d="-1" aria-label="Uno menos">−</button><b>' + it.q + '</b><button type="button" data-k="' + k + '" data-d="1" aria-label="Uno más">+</button></span></span>' +
        '<span class="lp">' + money(it.pr * it.q) + '</span></li>';
    }).join('');
    $('.dr-e').hidden = t.n > 0; $('.dr-f').hidden = t.n === 0;
    var cp = $('.dr-cp');
    cp.hidden = !coupon;
    if (coupon) $('.dr-cpt').textContent = 'Cupón ' + coupon.t + (coupon.code ? ' · ' + coupon.code : '');
    var rows = [['Subtotal', money(t.sub)]];
    if (t.disc) rows.push(['Cupón ' + coupon.t, '−' + money(t.disc), 'neg']);
    if (t.pts) rows.push(['Cositas puntos', '−' + money(t.pts), 'neg']);
    rows.push(['Envío', t.ship ? money(t.ship) : 'Gratis', t.ship ? '' : 'neg']);
    if (t.sub >= 25000 || (coupon && coupon.k === 'box')) rows.push(['Caja con moño', 'Gratis', 'neg']);
    if (t.sub >= 80000 || (coupon && coupon.k === 'gift')) rows.push(['Llaverito de regalo', 'Gratis', 'neg']);
    var html = rows.map(function (r) { return '<dt>' + r[0] + '</dt><dd class="' + (r[2] || '') + '">' + r[1] + '</dd>'; }).join('');
    $('.dr-sum').innerHTML = html + '<dt class="tot">Total</dt><dd class="tot">' + money(t.tot) + '</dd>';
    var pct = Math.min(100, t.sub / GOAL * 100);
    $$('.track .fill').forEach(function (f) { f.style.width = pct + '%'; });
    $('.hd-bar i').style.width = pct + '%'; $('.hd-bar').classList.toggle('on', t.sub > 0);
    $$('.pin-m').forEach(function (p) { p.classList.toggle('hit', t.sub >= +p.getAttribute('data-m')); });
    var nm = nextMile(t.sub), msg;
    if (!t.sub) msg = 'Sumá tu primera cosita y empezamos a regalar.';
    else if (nm) msg = 'Te faltan <b>' + money(nm[0] - t.sub) + '</b> para ' + nm[1].toLowerCase() + '.';
    else msg = '<b>Ganaste todo:</b> caja con moño, envío gratis y un llaverito de regalo.';
    setHTML('.prz-msg', msg);
    $('.dr-pm').innerHTML = msg.replace(/<\/?b>/g, '');
  }
  function saveBag() { store.set('bag', bag); }
  function add(id, pr, btn, tag, photo) {
    var p = DATA.p[id]; pr = pr || p.price;
    var it = bag.filter(function (x) { return x.id === id && x.pr === pr; })[0];
    if (it) it.q++; else bag.push({ id: id, pr: pr, q: 1, tag: tag || '' });
    saveBag();
    var before = totals().sub - pr, after = totals().sub;
    renderBag(); bump(bagBtn);
    if (btn) {
      var t0 = btn.textContent; btn.textContent = '¡Adentro!'; btn.classList.add('done');
      setTimeout(function () { btn.textContent = t0; btn.classList.remove('done'); }, 1300);
      var card = btn.closest('.gp,.fc,.cb-d');
      var ph = photo || (card && card.querySelector('img'));
      if (ph) fly(ph, bagBtn);
    } else if (photo) fly(photo, bagBtn);
    if (!earned[id]) { earned[id] = 1; store.set('earned', earned); setTimeout(function () { addCoins(50, btn || bagBtn); }, 300); }
    var hit = MILES.filter(function (m) { return before < m[0] && after >= m[0]; });
    if (hit.length) { showToast('media/caras/1.jpg', '¡Desbloqueaste ' + hit[0][1].toLowerCase() + '!', 'Ya está en tu bolsa. De nada.'); confettiAt(bagBtn, 40); }
    else showToast('media/caras/8.jpg', 'Vos', 'te llevaste ' + p.name + '. Buena decisión.');
  }
  $('.dr-l').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-k]'); if (!b) return;
    var k = +b.getAttribute('data-k'); bag[k].q += +b.getAttribute('data-d');
    if (bag[k].q <= 0) bag.splice(k, 1);
    saveBag(); renderBag();
  });
  $$('.gp .add, .fc .add, .cb-d .add').forEach(function (b) {
    b.addEventListener('click', function () { var c = b.closest('[data-id]'); add(c.getAttribute('data-id'), +c.getAttribute('data-pr'), b, c.classList.contains('gp') ? '' : 'relámpago'); });
  });
  var openDrawer = function (o) { drawer.hidden = !o; if (o) $('.dr-x').focus(); };
  bagBtn.addEventListener('click', function () { openDrawer(true); });
  $('.dr-x').addEventListener('click', function () { openDrawer(false); });
  drawer.addEventListener('click', function (e) { if (e.target === drawer) openDrawer(false); });
  $('.dr-clear').addEventListener('click', function () { bag = []; saveBag(); renderBag(); });
  $('.dr-cpx').addEventListener('click', function () { coupon = null; store.set('coupon', null); renderBag(); });
  function setCoupon(c) { coupon = c; store.set('coupon', c); renderBag(); var cp = $('.dr-cp'); cp.classList.remove('land'); void cp.offsetWidth; cp.classList.add('land'); }
  // one place to hand out a prize: {t, k: coins|pct|ship|gift|box, v}
  function grant(p, el, src, face) {
    if (p.k === 'coins') { addCoins(p.v, el); return; }
    setCoupon({ t: p.t, k: p.k, v: p.v, code: src.toUpperCase() + '-' + (100 + rnd(899)) });
    showToast('media/caras/' + (face || 5) + '.jpg', 'Cupón pegado en la bolsa', p.t + ' · se aplica solo cuando pagás');
  }

  /* ---------- countdowns (to midnight) and people watching ---------- */
  var flEls = {}; $$('[data-fl]').forEach(function (e) { var u = e.getAttribute('data-fl'); (flEls[u] = flEls[u] || []).push(e); });
  var flTick = function () {
    if (!flEls.h) return;
    var now = new Date(), end = new Date(now); end.setHours(24, 0, 0, 0);
    var s = Math.max(0, Math.floor((end - now) / 1000)), v = { h: pad(Math.floor(s / 3600)), m: pad(Math.floor(s % 3600 / 60)), s: pad(s % 60) };
    Object.keys(flEls).forEach(function (u) { flEls[u].forEach(function (e) { e.textContent = v[u]; }); });
  };
  flTick(); setInterval(flTick, 1000);
  var eyes = $$('[data-w]');
  if (eyes.length) setInterval(function () {
    if (document.hidden) return;
    for (var i = 0; i < 3; i++) {
      var e = eyes[rnd(eyes.length)], b = +e.getAttribute('data-w');
      e.textContent = Math.max(2, b + Math.round((Math.random() - 0.45) * 6));
    }
  }, 4000);

  /* ---------- gondola filter (category or price cap) ---------- */
  var tabs = $$('.tab'), gps = $$('.g-grid .gp'), gNote = $('.g-note');
  function filter(f, max) {
    tabs.forEach(function (t) { t.classList.toggle('on', !max && t.getAttribute('data-f') === f); });
    gps.forEach(function (g) {
      var hide = max ? (+g.getAttribute('data-pr') > max || g.classList.contains('out')) : (f !== 'all' && g.getAttribute('data-cat') !== f);
      g.classList.toggle('hide', hide);
    });
    gNote.hidden = !max;
    if (max) gNote.textContent = max > 1e8 ? 'Sin techo: todo lo que hay' : 'Hasta ' + money(max) + ' · tocá "Todo" para ver el resto';
  }
  tabs.forEach(function (t) { t.addEventListener('click', function () { filter(t.getAttribute('data-f')); }); });
  $$('.ld').forEach(function (l) { l.addEventListener('click', function () { filter('all', +l.getAttribute('data-max')); }); });

  /* ---------- hero · the slot machine (v002) ---------- */
  (function () {
    var slot = $('.slot'); if (!slot) return;
    var reels = $$('.reel'), pullB = $('.pull'), pullN = $('.pull-n'), slotMsg = $('.slot-msg'), slotAdd = $('.slot-add');
    var N = DATA.reel.length, rState = reels.map(function (r, k) { return k * 2; }), spinning = false, last = [];
    var orders = reels.map(function (r) { return r.querySelector('.strip').getAttribute('data-order').split(','); });
    function place(k, idx, dur) {
      var s = reels[k].querySelector('.strip');
      s.style.transition = dur ? 'transform ' + dur + 's cubic-bezier(.16,.84,.24,1.04)' : 'none';
      s.style.transform = 'translate3d(0,' + (-idx * reels[k].clientHeight) + 'px,0)';
    }
    function spinTo(ids, cb) {
      spinning = true; slot.classList.add('spinning', 'pulled');
      setTimeout(function () { slot.classList.remove('pulled'); }, 450);
      reels.forEach(function (r) { r.classList.remove('win'); });
      var longest = 0;
      ids.forEach(function (id, k) {
        var target = (RM ? 1 : 3) * N + orders[k].indexOf(id), dur = RM ? 0.25 : 1.5 + k * 0.45;
        longest = Math.max(longest, dur); place(k, target, dur); rState[k] = target;
      });
      setTimeout(function () {
        ids.forEach(function (id, k) { rState[k] = orders[k].indexOf(id); place(k, rState[k], 0); });
        spinning = false; slot.classList.remove('spinning'); cb && cb();
      }, longest * 1000 + 80);
    }
    window.addEventListener('resize', function () { if (!spinning) reels.forEach(function (r, k) { place(k, rState[k], 0); }); });
    var pick = function () { return DATA.reel[rnd(N)]; };
    var sl = store.get('slot', { d: '', n: 0, ever: 0 });
    if (sl.d !== TODAY) { sl.d = TODAY; sl.n = 0; }
    function drawPulls() {
      var left = Math.max(0, 3 - sl.n);
      pullN.textContent = left ? '· te quedan ' + left : '';
      pullB.firstChild.textContent = left ? 'Tirar' : 'Volvé mañana';
      pullB.disabled = !left;
    }
    drawPulls();
    pullB.addEventListener('click', function () {
      if (spinning || sl.n >= 3) return;
      sl.n++; sl.ever = (sl.ever || 0) + 1; store.set('slot', sl); drawPulls();
      slotAdd.hidden = true; slotMsg.textContent = 'Girando…';
      var r = Math.random(), a = pick(), ids;
      if (sl.ever === 1 || (r < 0.35 && r >= 0.15)) { var b = pick(); while (b === a) b = pick(); ids = [a, a, b]; ids.sort(function () { return Math.random() - 0.5; }); }
      else if (r < 0.15) ids = [a, a, a];
      else { ids = [a]; while (ids.length < 3) { var c = pick(); if (ids.indexOf(c) < 0) ids.push(c); } }
      spinTo(ids, function () {
        last = ids;
        var cnt = {}; ids.forEach(function (x) { cnt[x] = (cnt[x] || 0) + 1; });
        var max = Math.max.apply(null, Object.keys(cnt).map(function (k) { return cnt[k]; }));
        if (max === 3) {
          reels.forEach(function (r) { r.classList.add('win'); });
          slotMsg.innerHTML = '<b>¡Tres ' + DATA.p[a].n.toLowerCase() + '!</b> Te ganaste 500 puntos. Festejamos todos.';
          addCoins(500, pullB); confettiAt(slot, 110);
        } else if (max === 2) {
          ids.forEach(function (x, k) { if (cnt[x] === 2) reels[k].classList.add('win'); });
          slotMsg.innerHTML = '<b>¡Dos iguales!</b> Cien puntos para vos. Casi, casi.';
          addCoins(100, pullB); confettiAt(slot, 40);
        } else {
          var sum = ids.reduce(function (s, x) { return s + DATA.p[x].price; }, 0);
          slotMsg.innerHTML = 'Salieron tres distintas. Te las dejamos juntas con 15%: <b>' + money(r100(sum * 0.85)) + '</b>';
          slotAdd.hidden = false;
        }
      });
    });
    slotAdd.addEventListener('click', function () {
      last.forEach(function (id) { add(id, r100(DATA.p[id].price * 0.85), null, 'combo tragacositas'); });
      slotAdd.hidden = true; slotMsg.innerHTML = '<b>Adentro las tres.</b> Mirá la bolsa.';
    });
    reels.forEach(function (r, k) { place(k, rState[k], 0); });   // still on arrival: the reels only roll when you pull
  })();

  /* ---------- the wheel: a pop-up on arrival (once) and from the floating flower ---------- */
  var wm = $('.wm'), wg = $('.wh-g'), spinB = $('.spin'), cpn = $('.cpn'), W = DATA.w, WN = W.length, wRot = 0, wSpinning = false;
  var spun = store.get('spin', null);
  var lastFocus = null;
  function cpnTimer() {
    if (!spun) return;
    var s = Math.max(0, Math.floor((spun.exp - Date.now()) / 1000));
    $('.cpn-t').textContent = pad(Math.floor(s / 3600)) + ':' + pad(Math.floor(s % 3600 / 60)) + ':' + pad(s % 60);
  }
  setInterval(cpnTimer, 1000);
  function showCoupon() {
    var p = W[spun.k];
    $('.cpn-p').textContent = p.k === 'coins' ? '+' + p.t : p.t;
    $('.cpn-c').textContent = p.k === 'coins' ? 'cositas puntos · 1 punto = $1' : 'código ' + spun.code;
    var st = $('.stick');
    st.textContent = spun.used ? (p.k === 'coins' ? 'Ya están en tus puntos' : 'Ya está en tu bolsa · ver la bolsa') : (p.k === 'coins' ? 'Sumarlos a mis puntos' : 'Pegarlo en la bolsa');
    st.disabled = !!spun.used && p.k === 'coins';
    cpn.hidden = false; wm.classList.add('won'); cpnTimer();
    $('.wm-t h2').innerHTML = spun.used ? 'Ya<br>giraste' : '¡Ganaste!';
    $('.wm-t .mono').textContent = spun.used ? 'una vuelta por persona' : 'la ruleta dijo';
  }
  function openWheel() {
    if (!wm.hidden) return;
    store.set('wm-seen', 1);
    lastFocus = document.activeElement;
    wm.hidden = false; requestAnimationFrame(function () { wm.classList.add('on'); });
    if (spun) showCoupon();
    (spun ? $('.stick') : spinB).focus({ preventScroll: true });
  }
  function closeWheel() {
    wm.classList.remove('on');
    setTimeout(function () { wm.hidden = true; if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true }); }, 300);
  }
  window.__d2Wheel = openWheel;
  $$('.open-wheel').forEach(function (b) { b.addEventListener('click', function (e) { e.preventDefault(); openWheel(); }); });
  var giftB = $('.gift');
  giftB.addEventListener('click', openWheel);
  // the floating flower never covers a button (owner, 2026-12-03): when one passes under it, it steps aside until the way is clear
  (function () {
    var tick = 0, ctl = 'button, a, input, .btn, .tab, .bx, .mc, .bg-c, .lt-n, .ck-d, canvas';
    function check() {
      tick = 0;
      // measure the bubble where it sits, without the step-aside shift, so it does not flip back and forth
      var ow = giftB.offsetWidth, oh = giftB.offsetHeight, m = 4, hit = false;
      if (!ow) return;
      var g = { left: giftB.offsetLeft, top: giftB.offsetTop, right: giftB.offsetLeft + ow, bottom: giftB.offsetTop + oh + 30 }; // +30: cards rise 26px as they appear
      var els = document.querySelectorAll(ctl);
      giftB.style.visibility = 'hidden';
      for (var i = 0; i < els.length && !hit; i++) {
        var e = els[i], r = e.getBoundingClientRect();
        if (!r.width || r.bottom < g.top || r.top > g.bottom || r.right < g.left || r.left > g.right) continue;
        if (e.closest('.wa, .toast, .gift, .hd, .ann, .mm, .drawer, .wm')) continue;
        if (!(r.left < g.right - m && r.right > g.left + m && r.top < g.bottom - m && r.bottom > g.top + m)) continue;
        // only if that control is really showing there (not scrolled away inside a strip)
        // probe a few points of the overlap: one of them may sit on the WhatsApp button or another layer
        var x0 = Math.max(r.left, g.left) + 3, x1 = Math.min(r.right, g.right, innerWidth) - 3,
          y0 = Math.max(r.top, g.top) + 3, y1 = Math.min(r.bottom, g.bottom, innerHeight) - 3;
        for (var a = 0; a < 3 && !hit; a++) for (var c = 0; c < 3 && !hit; c++) {
          var top = document.elementFromPoint(x0 + (x1 - x0) * a / 2, y0 + (y1 - y0) * c / 2);
          if (top && (top === e || e.contains(top))) hit = true;
        }
      }
      giftB.style.visibility = '';
      giftB.classList.toggle('away', hit);
    }
    var ask = function () { if (!tick) tick = requestAnimationFrame(check); };
    window.addEventListener('scroll', ask, { passive: true }); window.addEventListener('resize', ask);
    setTimeout(check, 300);
    setInterval(function () { if (!document.hidden) ask(); }, 350);   // cards that rise in move after the scroll stops
  })();
  $('.wm-x').addEventListener('click', closeWheel);
  $('.wm-no').addEventListener('click', closeWheel);
  wm.addEventListener('click', function (e) { if (e.target === wm) closeWheel(); });
  if (spun) { wRot = 360 * 2 - (spun.k * 360 / WN + 180 / WN); wg.style.transform = 'rotate(' + wRot + 'deg)'; }
  spinB.addEventListener('click', function () {
    if (wSpinning || spun) return;
    wSpinning = true; spinB.disabled = true;
    var tot = W.reduce(function (s, x) { return s + x.wt; }, 0), r = Math.random() * tot, k = 0;
    for (; k < WN; k++) { r -= W[k].wt; if (r < 0) break; }
    k = Math.min(k, WN - 1);
    wRot = wRot - (wRot % 360) + 360 * (RM ? 1 : 7) + (360 - (k * 360 / WN + 180 / WN)) + (Math.random() * 16 - 8);
    wg.style.transition = 'transform ' + (RM ? 0.3 : 5) + 's cubic-bezier(.1,.6,.08,1)';
    wg.style.transform = 'rotate(' + wRot + 'deg)';
    setTimeout(function () {
      wSpinning = false;
      spun = { k: k, code: 'RULETA-' + (1000 + rnd(8999)), exp: Date.now() + 864e5, used: 0 };
      store.set('spin', spun);
      confettiAt($('.wheel'), 120);
      setTimeout(showCoupon, RM ? 0 : 650);
      var whMsg = $('.wh-msg'); if (whMsg) whMsg.textContent = 'Ya giraste: ' + W[k].t;
    }, RM ? 350 : 5100);
  });
  $('.stick').addEventListener('click', function () {
    var p = W[spun.k], st = this;
    if (spun.used) { if (p.k !== 'coins') { closeWheel(); setTimeout(function () { openDrawer(true); }, 320); } return; }
    spun.used = 1; store.set('spin', spun);
    if (p.k === 'coins') {
      fly($('.cpn-in'), coinsBtn, function () { addCoins(p.v, coinsBtn); });
      st.textContent = 'Ya están en tus puntos'; st.disabled = true;
      setTimeout(closeWheel, 900);
      return;
    }
    fly($('.cpn-in'), bagBtn, function () {
      setCoupon({ t: p.t, k: p.k, v: p.v, code: spun.code, exp: spun.exp });
      bump(bagBtn);
      showToast('media/caras/3.jpg', 'Cupón pegado en la bolsa', p.t + ' · se aplica solo cuando pagás');
    });
    setTimeout(closeWheel, 700);
  });
  if (!store.get('wm-seen', 0)) setTimeout(function () { if (drawer.hidden && !document.body.classList.contains('mm-open')) openWheel(); }, 2500);
  var whMsg0 = $('.wh-msg');
  if (whMsg0) whMsg0.textContent = spun ? 'Ya giraste: ' + W[spun.k].t : 'Tenés una vuelta';

  /* ---------- daily check-in ---------- */
  (function () {
    var ckDays = $$('.ck-d'); if (!ckDays.length) return;
    var ck = store.get('ck', { last: '', streak: 0 }), CK = DATA.ck, ckMsg = $('.ck-msg');
    function ckState() {
      var claimed = ck.last === TODAY, cont = ck.last === YEST;
      if (claimed) return { claimed: true, got: (ck.streak - 1) % 7 + 1, idx: -1 };
      var s = cont ? ck.streak % 7 : 0;
      return { claimed: false, got: s, idx: s };
    }
    function drawCk() {
      var st = ckState();
      ckDays.forEach(function (d, i) { d.classList.toggle('got', i < st.got); d.classList.toggle('today', i === st.idx); d.disabled = i !== st.idx; });
      ckMsg.textContent = st.claimed ? 'Cobrado. Volvé mañana por +' + CK[st.got % 7] + ' puntos.' : 'Tocá el día ' + (st.idx + 1) + ' y cobrá +' + CK[st.idx] + '.';
    }
    ckDays.forEach(function (d, i) {
      d.addEventListener('click', function () {
        if (d.disabled) return;
        ck.streak = ckState().idx + 1; ck.last = TODAY; store.set('ck', ck);
        addCoins(CK[i], d); confettiAt(d, 30); drawCk();
      });
    });
    drawCk();
  })();

  /* ---------- scratch cards (the small one in the game zone, the giant one in the v003 hero) ---------- */
  var SC_SETS = {
    sc: [{ t: '200 puntos', k: 'coins', v: 200 }, { t: 'Envío gratis', k: 'ship', v: 0 }, { t: '12% OFF', k: 'pct', v: 12 }, { t: '80 puntos', k: 'coins', v: 80 }],
    hsc: [{ t: '15% OFF', k: 'pct', v: 15, l: 'en toda la bolsa, hoy' }, { t: '20% OFF', k: 'pct', v: 20, l: 'en toda la bolsa, hoy' },
      { t: 'Envío gratis', k: 'ship', v: 0, l: 'a todo el país, hoy' }, { t: '400 puntos', k: 'coins', v: 400, l: '400 pesos menos en la bolsa' }]
  };
  $$('.sc-x').forEach(function (box) {
    var g = box.getAttribute('data-g'), P = SC_SETS[g], big = g === 'hsc';
    var cv = $('.sc-c', box), ctx = cv.getContext('2d'), msg = $('.sc-msg', box.parentNode) || $('.sc-msg', box), moves = 0, down = false, lp = null;
    var sc = store.get(g, null);
    if (!sc || sc.d !== TODAY) { sc = { d: TODAY, p: rnd(P.length), done: 0 }; store.set(g, sc); }
    $('.sc-p', box).textContent = P[sc.p].t;
    var sl = $('.sc-l', box); if (sl) sl.textContent = P[sc.p].l || '';
    function paint() {
      var r = box.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
      cv.width = Math.round(r.width * dpr); cv.height = Math.round(r.height * dpr);
      ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
      ctx.globalCompositeOperation = 'source-over';
      ctx.fillStyle = '#141114'; ctx.fillRect(0, 0, r.width, r.height);
      ctx.fillStyle = big ? '#EA7FA8' : '#F2BD1D';
      var st = big ? 40 : 28;
      for (var x = st / 2; x < r.width; x += st) for (var y = st / 2; y < r.height; y += st) { ctx.beginPath(); ctx.arc(x + ((y / st) % 2 ? st / 2 : 0), y, big ? 4 : 3, 0, 7); ctx.fill(); }
      ctx.fillStyle = '#FFF3E0'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
      ctx.font = '900 ' + Math.round(Math.min(big ? 96 : 44, r.width / (big ? 6.5 : 8))) + 'px Jost, sans-serif';
      ctx.fillText('RASPÁ ACÁ', r.width / 2, r.height / 2 - (big ? 14 : 6));
      ctx.font = '500 ' + (big ? 15 : 12) + 'px "DM Mono", monospace'; ctx.fillText('abajo hay un premio para hoy', r.width / 2, r.height / 2 + (big ? 44 : 28));
    }
    function done() {
      if (sc.done) return;
      sc.done = 1; store.set(g, sc); box.classList.add('done');
      var p = P[sc.p]; grant(p, box, big ? 'RASPA' : 'RASPI');
      confettiAt(box, big ? 90 : 50);
      msg.textContent = (p.k === 'coins' ? 'Listo: +' + p.t + ' sumados.' : 'Listo: ' + p.t + ' pegado en la bolsa.') + ' Mañana hay otra.';
    }
    function ratio() {
      var d = ctx.getImageData(0, 0, cv.width, cv.height).data, clear = 0, tot = 0;
      for (var i = 3; i < d.length; i += 64) { tot++; if (d[i] < 40) clear++; }
      return clear / tot;
    }
    function scratch(e) {
      var r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
      ctx.globalCompositeOperation = 'destination-out'; ctx.lineWidth = big ? 70 : 46; ctx.lineCap = 'round';
      ctx.beginPath(); ctx.moveTo(lp ? lp.x : x, lp ? lp.y : y); ctx.lineTo(x, y); ctx.stroke();
      lp = { x: x, y: y };
      if (++moves % 6 === 0 && ratio() > 0.45) done();
    }
    if (sc.done) { box.classList.add('done'); msg.textContent = 'Hoy te tocó ' + P[sc.p].t + '. Mañana hay otra.'; return; }
    paint();
    msg.textContent = 'Pasá el dedo por encima.';
    window.addEventListener('resize', function () { if (!sc.done && !moves) paint(); });
    if (document.fonts && document.fonts.ready) document.fonts.ready.then(function () { if (!moves) paint(); });
    cv.addEventListener('pointerdown', function (e) { down = true; lp = null; cv.setPointerCapture(e.pointerId); scratch(e); });
    cv.addEventListener('pointermove', function (e) { if (down) scratch(e); });
    cv.addEventListener('pointerup', function () { down = false; lp = null; if (ratio() > 0.45) done(); });
    cv.addEventListener('pointercancel', function () { down = false; lp = null; });
  });

  /* ---------- surprise boxes (game zone and the v007 hero) ---------- */
  $$('.bxs').forEach(function (root) {
    var g = root.getAttribute('data-g'), wrap = root.parentNode, bxs = $$('.bx', root), msg = $('.bx-msg', wrap), addB = $('.bx-add', wrap);
    var bx = store.get(g, null);
    function price(b) { return r100(DATA.p[b.getAttribute('data-id')].price * (100 - +b.getAttribute('data-off')) / 100); }
    function draw(anim) {
      if (!bx || bx.d !== TODAY) { msg.textContent = 'Elegí una. Sin espiar.'; return; }
      var b = bxs[bx.k], id = b.getAttribute('data-id');
      bxs.forEach(function (x, i) { x.disabled = true; if (i === bx.k) x.classList.add('open'); });
      setTimeout(function () { bxs.forEach(function (x, i) { if (i !== bx.k) x.classList.add('open', 'dim'); }); }, anim ? 900 : 0);
      msg.textContent = 'Te tocó ' + DATA.p[id].name + ' a ' + money(price(b)) + '.';
      addB.hidden = !!bx.added;
      addB.textContent = 'Sumarla con ' + b.getAttribute('data-off') + '%';
    }
    bxs.forEach(function (b, i) {
      b.addEventListener('click', function () {
        if (bx && bx.d === TODAY) return;
        bx = { d: TODAY, k: i, added: 0 }; store.set(g, bx); draw(true);
        setTimeout(function () { confettiAt(b, 40); }, 450);
      });
    });
    addB.addEventListener('click', function () {
      var b = bxs[bx.k], id = b.getAttribute('data-id');
      add(id, price(b), null, 'caja sorpresa -' + b.getAttribute('data-off') + '%', $('img', b));
      bx.added = 1; store.set(g, bx); addB.hidden = true; msg.textContent = 'Adentro de la bolsa, con su descuento.';
    });
    draw(false);
  });

  /* ---------- the quiniela (lottery ticket) ---------- */
  (function () {
    var root = $('.lt'); if (!root) return;
    var nums = $$('.lt-n', root), go = $('.lt-go'), msg = $('.lt-msg'), st = store.get('lot', null), sel = [];
    function show() {
      nums.forEach(function (n) {
        var id = n.getAttribute('data-id');
        n.classList.toggle('on', (st ? st.pick : sel).indexOf(id) >= 0);
        n.classList.toggle('hit', !!st && st.draw.indexOf(id) >= 0);
        n.setAttribute('aria-pressed', (st ? st.pick : sel).indexOf(id) >= 0 ? 'true' : 'false');
        n.disabled = !!st;
      });
      if (st) {
        var m = st.pick.filter(function (x) { return st.draw.indexOf(x) >= 0; }).length;
        msg.textContent = 'Salieron ' + st.draw.map(function (x) { return DATA.p[x].n; }).join(', ') + '. Acertaste ' + m + '. Mañana hay otro billete.';
        go.disabled = true; go.textContent = 'Mañana otro';
      } else { msg.textContent = sel.length < 3 ? 'Marcá ' + (3 - sel.length) + ' más.' : 'Listo, sorteá.'; go.disabled = sel.length < 3; }
    }
    if (st && st.d !== TODAY) st = null;
    nums.forEach(function (n) {
      n.addEventListener('click', function () {
        var id = n.getAttribute('data-id'), i = sel.indexOf(id);
        if (i >= 0) sel.splice(i, 1); else if (sel.length < 3) sel.push(id);
        show();
      });
    });
    go.addEventListener('click', function () {
      if (st || sel.length < 3) return;
      var pool = nums.map(function (n) { return n.getAttribute('data-id'); }), draw = [];
      while (draw.length < 3) { var x = pool[rnd(pool.length)]; if (draw.indexOf(x) < 0) draw.push(x); }
      st = { d: TODAY, pick: sel.slice(), draw: draw }; store.set('lot', st); show();
      var m = st.pick.filter(function (x) { return draw.indexOf(x) >= 0; }).length;
      if (m === 3) { grant({ t: '25% OFF', k: 'pct', v: 25 }, go, 'QUINI'); confettiAt(root, 110); }
      else if (m === 2) { addCoins(200, go); confettiAt(root, 50); }
      else if (m === 1) addCoins(50, go);
    });
    show();
  })();

  /* ---------- hero · the claw machine (v004) ---------- */
  (function () {
    var root = $('.claw'); if (!root) return;
    var arm = $('.cl-arm', root), box = $('.cl-box', root), toys = $$('.toy', root), go = $('.cl-go', root), msg = $('.cl-msg', root), addB = $('.cl-add', root), nEl = $('.cl-n', root);
    var x = 50, busy = false, st = store.get('claw', null), won = null;
    if (!st || st.d !== TODAY) st = { d: TODAY, n: 0, won: [] };
    st.won.forEach(function (id) { var t = $('.toy[data-id="' + id + '"]', root); if (t) t.classList.add('gone'); });
    function draw() { var left = 3 - st.n; nEl.textContent = left ? 'te quedan ' + left : 'volvé mañana'; go.disabled = !left || busy; }
    function move(d) { if (busy) return; x = Math.max(8, Math.min(92, x + d)); arm.style.setProperty('--x', x + '%'); }
    $('.cl-l', root).addEventListener('click', function () { move(-8); });
    $('.cl-r', root).addEventListener('click', function () { move(8); });
    root.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') move(-8); if (e.key === 'ArrowRight') move(8); });
    go.addEventListener('click', function () {
      if (busy || st.n >= 3) return;
      busy = true; st.n++; store.set('claw', st); draw(); addB.hidden = true;
      var best = null, bd = 99;
      toys.forEach(function (t) { if (t.classList.contains('gone')) return; var d = Math.abs(parseFloat(t.style.getPropertyValue('--x')) - x); if (d < bd) { bd = d; best = t; } });
      var grab = best && bd < 9 && Math.random() < 0.72;
      var br = box.getBoundingClientRect(), drop = best && bd < 14 ? best.getBoundingClientRect().top - br.top - 46 : box.clientHeight - 110;
      root.classList.add('down'); arm.style.setProperty('--d', Math.max(60, drop) + 'px');
      setTimeout(function () {
        if (grab) { best.classList.add('held'); arm.appendChild(best); }
        arm.style.setProperty('--d', '0px');
        setTimeout(function () {
          root.classList.remove('down');
          if (grab) {
            arm.style.setProperty('--x', '8%');
            setTimeout(function () {
              var id = best.getAttribute('data-id'); won = id;
              best.classList.remove('held'); best.classList.add('gone'); st.won.push(id); store.set('claw', st);
              msg.innerHTML = '<b>¡Agarraste ' + DATA.p[id].name + '!</b> Te la dejamos a ' + money(r100(DATA.p[id].price * 0.75)) + '.';
              addB.hidden = false; confettiAt(root, 80); x = 8; busy = false; draw();
            }, RM ? 50 : 700);
          } else {
            msg.innerHTML = best && bd < 9 ? 'Se le resbaló. <b>+40 puntos</b> por el intento.' : 'Bajó al aire. <b>+40 puntos</b> igual, por valiente.';
            addCoins(40, go); busy = false; draw();
          }
        }, RM ? 50 : 900);
      }, RM ? 50 : 1000);
    });
    addB.addEventListener('click', function () {
      if (!won) return;
      add(won, r100(DATA.p[won].price * 0.75), null, 'la grúa -25%'); addB.hidden = true; msg.innerHTML = '<b>Adentro.</b> Si te queda un intento, probá otra.'; won = null;
    });
    draw();
  })();

  /* ---------- hero · bingo (v005) ---------- */
  (function () {
    var root = $('.bg-card'); if (!root) return;
    var cells = $$('.bg-c', root), go = $('.bg-go'), ball = $('.ball'), bn = $('.ball-n'), bl = $('.ball-l'), msg = $('.bg-msg'), left = $('.bg-left');
    var ids = Object.keys(DATA.p), MAX = 12;
    var st = store.get('bingo', null);
    if (!st || st.d !== TODAY) st = { d: TODAY, drawn: [], won: 0 };
    var LINES = [];
    for (var i = 0; i < 4; i++) { LINES.push([i * 4, i * 4 + 1, i * 4 + 2, i * 4 + 3]); LINES.push([i, i + 4, i + 8, i + 12]); }
    LINES.push([0, 5, 10, 15]); LINES.push([3, 6, 9, 12]);
    function marked(k) { return st.drawn.indexOf(cells[k].getAttribute('data-id')) >= 0; }
    function draw() {
      cells.forEach(function (c, k) { c.classList.toggle('on', marked(k)); c.classList.remove('line'); });
      var line = LINES.filter(function (l) { return l.every(marked); })[0];
      if (line) line.forEach(function (k) { cells[k].classList.add('line'); });
      var n = MAX - st.drawn.length;
      left.textContent = st.won ? 'bingo cobrado · volvé mañana' : n ? 'quedan ' + n + ' bolillas hoy' : 'sin bolillas · volvé mañana';
      go.disabled = !n || !!st.won;
      if (st.drawn.length) { var last = st.drawn[st.drawn.length - 1]; bn.textContent = st.drawn.length; bl.textContent = DATA.p[last].n; ball.style.setProperty('--b', 'url("' + new URL(DATA.p[last].img, location.href).href + '")'); ball.classList.add('has'); }
      return line;
    }
    go.addEventListener('click', function () {
      if (st.drawn.length >= MAX || st.won) return;
      var pool = ids.filter(function (x) { return st.drawn.indexOf(x) < 0; }), id = pool[rnd(pool.length)];
      st.drawn.push(id); store.set('bingo', st);
      ball.classList.remove('pop-n'); void ball.offsetWidth; ball.classList.add('pop-n');
      var onCard = DATA.bingo.indexOf(id) >= 0, line = draw();
      if (line) {
        st.won = 1; store.set('bingo', st); draw();
        msg.innerHTML = '<b>¡Bingo!</b> 20% OFF pegado en la bolsa y 300 puntos.';
        grant({ t: '20% OFF', k: 'pct', v: 20 }, go, 'BINGO'); addCoins(300, ball); confettiAt(root, 120);
      } else msg.innerHTML = onCard ? '<b>¡' + DATA.p[id].n + '!</b> Está en tu cartón.' : DATA.p[id].n + '. No está en tu cartón, seguí.';
    });
    draw();
    if (st.won) msg.innerHTML = '<b>Hoy ya cantaste bingo.</b> Mañana, cartón nuevo.';
  })();

  /* ---------- hero · memory (v006) ---------- */
  (function () {
    var root = $('.memo'); if (!root) return;
    var cards = $$('.mc', root), mv = $('.mm-mv'), pr = $('.mm-pr'), msg = $('.mm-msg'), open = [], moves = 0, pairs = 0, lock = false;
    var st = store.get('memo', null);
    // shuffle with the day's seed, so the board is the same all day
    var order = cards.map(function (c, i) { return i; }), s = daySeed;
    for (var i = order.length - 1; i > 0; i--) { s = (s * 9301 + 49297) % 233280; var j = Math.floor(s / 233280 * (i + 1)); var t = order[i]; order[i] = order[j]; order[j] = t; }
    order.forEach(function (k) { root.appendChild(cards[k]); });
    function stat() { mv.textContent = moves; pr.textContent = pairs + '/6'; }
    if (st && st.d === TODAY) {
      cards.forEach(function (c) { c.classList.add('up', 'ok'); c.disabled = true; });
      msg.textContent = 'Hoy lo terminaste en ' + st.m + ' movimientos. Mañana, tablero nuevo.'; moves = st.m; pairs = 6; stat(); return;
    }
    cards.forEach(function (c) {
      c.addEventListener('click', function () {
        if (lock || c.classList.contains('up')) return;
        c.classList.add('up'); open.push(c);
        if (open.length < 2) return;
        moves++; stat(); lock = true;
        var a = open[0], b = open[1]; open = [];
        if (a.getAttribute('data-id') === b.getAttribute('data-id')) {
          a.classList.add('ok'); b.classList.add('ok'); a.disabled = b.disabled = true; pairs++; stat(); lock = false;
          msg.textContent = '¡Par de ' + DATA.p[a.getAttribute('data-id')].n.toLowerCase() + '!';
          if (pairs === 6) {
            var pts = moves <= 10 ? 300 : 120; store.set('memo', { d: TODAY, m: moves });
            msg.textContent = 'Terminaste en ' + moves + ' movimientos: +' + pts + ' puntos.'; addCoins(pts, root); confettiAt(root, 110);
          }
        } else setTimeout(function () { a.classList.remove('up'); b.classList.remove('up'); lock = false; msg.textContent = 'No eran. Otra.'; }, 900);
      });
    });
    stat();
  })();

  /* ---------- hero · the price is right (v009) ---------- */
  (function () {
    var root = $('.gs'); if (!root) return;
    var id = DATA.guess[daySeed % DATA.guess.length], p = DATA.p[id];
    var img = $('img', root), r = $('.gs-r', root), out = $('.gs-v', root), go = $('.gs-go', root), msg = $('.gs-msg', root), addB = $('.gs-add', root);
    img.src = p.img; img.alt = p.name; $('.gs-n', root).textContent = p.n;
    var st = store.get('guess', null), deal = 0;
    var show = function () { out.textContent = money(+r.value); };
    r.addEventListener('input', show); show();
    function result(g) {
      var d = Math.abs(g - p.price) / p.price;
      deal = d <= 0.1 ? 25 : d <= 0.25 ? 15 : 0;
      msg.innerHTML = 'Dijiste ' + money(g) + '. Sale <b>' + money(p.price) + '</b>. ' +
        (deal ? (deal === 25 ? '¡Clavado! ' : 'Cerca. ') + 'Te la dejamos con ' + deal + '%: <b>' + money(r100(p.price * (100 - deal) / 100)) + '</b>.' : 'Lejos, pero ganaste 100 puntos. Mañana otra.');
      r.disabled = true; go.disabled = true; go.textContent = 'Mañana otra'; addB.hidden = !deal || st.added;
    }
    if (st && st.d === TODAY) { r.value = st.g; show(); result(st.g); }
    go.addEventListener('click', function () {
      if (st && st.d === TODAY) return;
      st = { d: TODAY, g: +r.value, added: 0 }; store.set('guess', st); result(st.g);
      if (deal) confettiAt(root, deal === 25 ? 110 : 50); else addCoins(100, go);
    });
    addB.addEventListener('click', function () {
      add(id, r100(p.price * (100 - deal) / 100), null, 'precio justo -' + deal + '%', img); st.added = 1; store.set('guess', st); addB.hidden = true;
    });
  })();

  /* ---------- hero · plinko (v010) ---------- */
  (function () {
    var root = $('.plinko'); if (!root) return;
    var board = $('.pk-b', root), ball = $('.pk-ball', root), slots = $$('.pk-s', root), go = $('.pk-go', root), msg = $('.pk-msg', root), nEl = $('.pk-n', root);
    var st = store.get('plinko', null), busy = false, PZ = DATA.plinko;
    if (!st || st.d !== TODAY) st = { d: TODAY, n: 0 };
    function draw() { var l = 3 - st.n; nEl.textContent = l ? 'te quedan ' + l : 'volvé mañana'; go.disabled = !l || busy; }
    go.addEventListener('click', function () {
      if (busy || st.n >= 3) return;
      busy = true; st.n++; store.set('plinko', st); draw(); slots.forEach(function (s) { s.classList.remove('win'); });
      var W = board.clientWidth, Hh = board.clientHeight, slotsH = $('.pk-slots', root).offsetHeight, rows = 6;
      var pos = 3, frames = [{ transform: 'translate(' + (W / 2) + 'px,-10px)' }];
      for (var r = 0; r < rows; r++) {
        pos += Math.random() < 0.5 ? -0.5 : 0.5;
        frames.push({ transform: 'translate(' + ((pos + 0.5) / 7 * W) + 'px,' + ((r + 0.7) / 7.2 * (Hh - slotsH) - 13) + 'px)' });
      }
      var k = Math.max(0, Math.min(6, Math.round(pos)));
      frames.push({ transform: 'translate(' + ((k + 0.5) / 7 * W) + 'px,' + (Hh - slotsH / 2) + 'px)' });
      ball.classList.add('on');
      var an = ball.animate(frames, { duration: RM ? 300 : 2200, easing: 'ease-in', fill: 'forwards' });
      an.onfinish = function () {
        var p = PZ[k]; slots[k].classList.add('win'); busy = false; draw();
        msg.innerHTML = 'Cayó en <b>' + p.t + '</b>.' + (p.k === 'coins' ? ' Sumados a tus puntos.' : ' Pegado en la bolsa.');
        grant(p, slots[k], 'PLINKO'); confettiAt(slots[k], p.k === 'coins' ? 30 : 80);
      };
    });
    draw();
  })();

  /* ---------- hero · compra en grupo (v011) ---------- */
  (function () {
    var root = $('.gr-card'); if (!root) return;
    var f = $('.gr-f', root), inp = $('#gr-n'), fr = $('.gr-fr', root), buy = $('.gr-buy', root), steps = $$('.gr-st li', root), copyB = $('.gr-copy', root);
    var id = buy.getAttribute('data-id'), base = DATA.p[id].price, ST = DATA.gstep;
    var friends = store.get('group', []);
    function price() { return r100(base * (100 - ST[Math.min(3, friends.length)]) / 100); }
    function draw() {
      fr.innerHTML = friends.map(function (n, k) { return '<span class="gr-a" style="--c:var(--' + ['chicle', 'pileta', 'mandarina'][k] + ')"><b>' + n.charAt(0).toUpperCase() + '</b>' + n + '<button type="button" data-k="' + k + '" aria-label="Sacar a ' + n + '">×</button></span>'; }).join('');
      steps.forEach(function (s) { s.classList.toggle('on', +s.getAttribute('data-n') === Math.min(3, friends.length)); });
      buy.textContent = 'Comprar a ' + money(price());
      f.hidden = friends.length >= 3;
    }
    f.addEventListener('submit', function (e) {
      e.preventDefault(); var n = inp.value.trim().slice(0, 18); if (!n || friends.length >= 3) return;
      friends.push(n); store.set('group', friends); inp.value = ''; draw(); plus(buy, '-' + ST[friends.length] + '%');
      if (friends.length === 3) confettiAt(root, 80);
    });
    fr.addEventListener('click', function (e) { var b = e.target.closest('button[data-k]'); if (!b) return; friends.splice(+b.getAttribute('data-k'), 1); store.set('group', friends); draw(); });
    buy.addEventListener('click', function () { add(id, price(), buy, friends.length ? 'en grupo con ' + friends.join(', ') : '', $('.pol img')); });
    copyB.addEventListener('click', function () {
      var done = function () { copyB.textContent = 'Link copiado'; setTimeout(function () { copyB.textContent = 'Copiar el link'; }, 1600); };
      if (navigator.clipboard) navigator.clipboard.writeText(location.href.split('#')[0]).then(done, done); else done();
    });
    draw();
  })();

  /* ---------- hero · the bottle (v012) ---------- */
  (function () {
    var root = $('.bt'); if (!root) return;
    var b = $('.bt-spin', root), items = $$('.bt-i', root), msg = $('.bt-msg'), addB = $('.bt-add'), rot = 0, busy = false, won = null;
    var st = store.get('bottle', null);
    if (!st || st.d !== TODAY) st = { d: TODAY, n: 0 };
    function draw() { if (st.n >= 2 && !busy) { b.disabled = true; if (!won) msg.textContent = 'Ya giraste dos veces hoy. Mañana más.'; } }
    b.addEventListener('click', function () {
      if (busy || st.n >= 2) return;
      busy = true; st.n++; store.set('bottle', st); addB.hidden = true; items.forEach(function (i) { i.classList.remove('win'); });
      var k = rnd(items.length);
      rot = rot - (rot % 360) + 360 * (RM ? 1 : 5) + k * 45;
      b.style.transition = 'transform ' + (RM ? 0.3 : 3.4) + 's cubic-bezier(.12,.6,.1,1)';
      b.style.transform = 'rotate(' + rot + 'deg)';
      msg.textContent = 'Girando…';
      setTimeout(function () {
        busy = false; won = items[k].getAttribute('data-id'); items[k].classList.add('win');
        msg.innerHTML = 'Apuntó a <b>' + DATA.p[won].name + '</b>: ' + money(r100(DATA.p[won].price * 0.8)) + ' con 20%.';
        addB.hidden = false; confettiAt(items[k], 60); draw();
      }, RM ? 350 : 3500);
    });
    addB.addEventListener('click', function () { if (!won) return; add(won, r100(DATA.p[won].price * 0.8), null, 'la botellita -20%', $('img', $('.bt-i.win'))); addB.hidden = true; won = null; draw(); });
    draw();
  })();

  /* ---------- club ---------- */
  $('.club-f').addEventListener('submit', function (e) {
    e.preventDefault();
    var v = $('#cl-w').value.trim(), ok = $('.club-ok'); ok.hidden = false;
    if (v.length < 6) { ok.textContent = 'Ponenos un WhatsApp o un mail y listo.'; return; }
    if (!store.get('club', 0)) { store.set('club', 1); addCoins(300, this.querySelector('.btn')); confettiAt(this, 50); ok.textContent = 'Adentro. 300 puntos en tu cuenta.'; }
    else ok.textContent = 'Ya estabas adentro. Te escribimos antes del jueves.';
  });

  /* ---------- purchase toasts with faces ---------- */
  var ti = 0;
  setTimeout(function loop() {
    if (!document.hidden && wm.hidden && drawer.hidden) {
      var t = DATA.toasts[ti % DATA.toasts.length]; ti++;
      showToast('media/caras/' + t[3] + '.jpg', t[0] + ' de ' + t[1], 'se llevó ' + DATA.p[t[2]].name + ' · hace ' + (1 + ti % 6) + ' min');
    }
    setTimeout(loop, 16000);
  }, 11000);

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (!wm.hidden) closeWheel(); if (!drawer.hidden) openDrawer(false); if (document.body.classList.contains('mm-open')) setMenu(false);
  });

  /* ---------- words that fit the width: the footer wordmark (one line, edge to edge) and giant hero words ---------- */
  function fitAll() {
    $$('.ft-w, [data-fit]').forEach(function (box) {
      var t = box.classList.contains('ft-w') ? $('.ft-wi', box) : box;
      if (!t) return;
      t.style.fontSize = '100px';
      var cs = getComputedStyle(box), w = box.clientWidth - parseFloat(cs.paddingLeft) - parseFloat(cs.paddingRight);
      var rg = document.createRange(); rg.selectNodeContents(t);
      var tw = rg.getBoundingClientRect().width;
      if (tw) t.style.fontSize = Math.min(box.hasAttribute('data-fit') ? (innerWidth > 900 ? 230 : 160) : 9999, 100 * w / tw * 0.99) + 'px';
    });
  }
  fitAll();
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitAll);
  window.addEventListener('resize', fitAll);

  drawCoins(); renderBag();

  /* ---------- rise in on scroll (once, when it enters) ---------- */
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -6% 0px' });
    $$('.sec-h, .g-grid .gp, .rv, .ld, .gm, .bill-t, .club-t').forEach(function (el) { el.classList.add('rv-in'); io.observe(el); });
  }
})();
