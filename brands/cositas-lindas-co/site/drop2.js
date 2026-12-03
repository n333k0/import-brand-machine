/* Cositas Lindas Co. · la feria de drops, option 2. Everything stays in this browser (localStorage): nothing is charged or sent. */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var DATA = JSON.parse($('#d2-data').textContent);
  var RM = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var money = function (n) { return '$' + String(Math.round(n)).replace(/\B(?=(\d{3})+(?!\d))/g, '.'); };
  var store = {
    get: function (k, d) { try { var v = localStorage.getItem(k); return v === null ? d : JSON.parse(v); } catch (e) { return d; } },
    set: function (k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} }
  };
  var ymd = function (d) { d = d || new Date(); return d.getFullYear() + '-' + (d.getMonth() + 1) + '-' + d.getDate(); };
  var TODAY = ymd(), YEST = ymd(new Date(Date.now() - 864e5));
  var pad = function (n) { return (n < 10 ? '0' : '') + n; };
  var COLORS = ['#F2BD1D', '#EA7FA8', '#4C9DCC', '#22A84E', '#EB7A2F', '#7B4ECB', '#C9B3E2', '#FFF3E0'];

  /* ---------- fx: confetti, floating points, things that fly into the bag ---------- */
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
        { transform: 'translate(0,0) rotate(0deg)', opacity: 1 },
        { transform: 'translate(' + dx * 0.7 + 'px,' + dy * 0.7 + 'px) rotate(' + (Math.random() * 360) + 'deg)', opacity: 1, offset: 0.45 },
        { transform: 'translate(' + dx + 'px,' + (dy + 520) + 'px) rotate(' + (Math.random() * 900) + 'deg)', opacity: 0 }
      ], { duration: 1500 + Math.random() * 900, easing: 'cubic-bezier(.2,.6,.4,1)' });
      an.onfinish = (function (el) { return function () { el.remove(); }; })(c);
    }
  }
  function confettiAt(el, n) { var r = el.getBoundingClientRect(); confetti(r.left + r.width / 2, r.top + r.height / 2, n); }
  function plus(el, txt) {
    var r = el.getBoundingClientRect(), p = document.createElement('span');
    p.className = 'plus'; p.textContent = txt; p.style.left = (r.left + r.width / 2) + 'px'; p.style.top = (r.top) + 'px';
    fx.appendChild(p);
    var an = p.animate([{ transform: 'translate(-50%,0) scale(.6)', opacity: 0 }, { transform: 'translate(-50%,-30px) scale(1.05)', opacity: 1, offset: 0.25 },
      { transform: 'translate(-50%,-80px) scale(1)', opacity: 0 }], { duration: RM ? 600 : 1300, easing: 'ease-out' });
    an.onfinish = function () { p.remove(); };
  }
  function fly(fromEl, toEl, done) {
    var a = fromEl.getBoundingClientRect(), b = toEl.getBoundingClientRect();
    if (RM || !a.width) { done && done(); return; }
    var c = fromEl.cloneNode(true); c.classList.add('flying');
    c.style.left = a.left + 'px'; c.style.top = a.top + 'px'; c.style.width = a.width + 'px'; c.style.height = a.height + 'px';
    document.body.appendChild(c);
    var dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = b.top + b.height / 2 - (a.top + a.height / 2);
    var an = c.animate([{ transform: 'translate(0,0) scale(1) rotate(0)', opacity: 1 },
      { transform: 'translate(' + dx * 0.5 + 'px,' + (dy * 0.5 - 80) + 'px) scale(.55) rotate(-12deg)', opacity: 1, offset: 0.5 },
      { transform: 'translate(' + dx + 'px,' + dy + 'px) scale(.08) rotate(8deg)', opacity: 0.6 }], { duration: 850, easing: 'cubic-bezier(.5,0,.3,1)' });
    an.onfinish = function () { c.remove(); done && done(); };
  }
  function bump(el) { el.classList.remove('pop-n'); void el.offsetWidth; el.classList.add('pop-n'); }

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
  var coins = store.get('cl-d2-coins', 0);
  var coinsBtn = $('.coins');
  function drawCoins() {
    $$('.coins-n').forEach(function (e) { e.textContent = coins.toLocaleString('es-AR'); });
    $$('.coins-pesos').forEach(function (e) { e.textContent = money(coins); });
  }
  function addCoins(n, el) {
    coins += n; store.set('cl-d2-coins', coins); drawCoins(); bump(coinsBtn);
    if (el) plus(el, '+' + n + ' puntos');
    renderBag();
  }
  coinsBtn.addEventListener('click', function () { $('#juegos').scrollIntoView({ behavior: RM ? 'auto' : 'smooth' }); });

  /* ---------- the bag, the coupon and the prize bar ---------- */
  var bagBtn = $('.bag'), drawer = $('.drawer');
  var bag = store.get('cl-d2-bag', []);
  var coupon = store.get('cl-d2-coupon', null);
  var earned = store.get('cl-d2-earned', {});
  var useP = store.get('cl-d2-use', false);
  var useBox = $('.dr-use'); useBox.checked = !!useP;
  useBox.addEventListener('change', function () { useP = useBox.checked; store.set('cl-d2-use', useP); renderBag(); });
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
    // prize bars
    var pct = Math.min(100, t.sub / GOAL * 100);
    $$('.track .fill').forEach(function (f) { f.style.width = pct + '%'; });
    $('.hd-bar i').style.width = pct + '%'; $('.hd-bar').classList.toggle('on', t.sub > 0);
    $$('.pin-m').forEach(function (p) { p.classList.toggle('hit', t.sub >= +p.getAttribute('data-m')); });
    var nm = nextMile(t.sub), msg;
    if (!t.sub) msg = 'Sumá tu primera cosita y empezamos a regalar.';
    else if (nm) msg = 'Te faltan <b>' + money(nm[0] - t.sub) + '</b> para ' + nm[1].toLowerCase() + '.';
    else msg = '<b>Ganaste todo:</b> caja con moño, envío gratis y un llaverito de regalo.';
    $('.prz-msg').innerHTML = msg;
    $('.dr-pm').innerHTML = msg.replace(/<\/?b>/g, '');
  }
  function saveBag() { store.set('cl-d2-bag', bag); }
  function add(id, pr, btn, tag) {
    var p = DATA.p[id]; pr = pr || p.price;
    var it = bag.filter(function (x) { return x.id === id && x.pr === pr; })[0];
    if (it) it.q++; else bag.push({ id: id, pr: pr, q: 1, tag: tag || '' });
    saveBag();
    var before = totals().sub - pr, after = totals().sub;
    renderBag(); bump(bagBtn);
    if (btn) {
      var t0 = btn.textContent; btn.textContent = '¡Adentro!'; btn.classList.add('done');
      setTimeout(function () { btn.textContent = t0; btn.classList.remove('done'); }, 1300);
      var card = btn.closest('.gp,.fc');
      var ph = card && card.querySelector('figure img');
      if (ph) fly(ph, bagBtn);
    }
    if (!earned[id]) { earned[id] = 1; store.set('cl-d2-earned', earned); setTimeout(function () { addCoins(50, btn || bagBtn); }, 300); }
    MILES.forEach(function (m) { if (before < m[0] && after >= m[0]) { showToast('media/caras/1.jpg', '¡Desbloqueaste ' + m[1].toLowerCase() + '!', 'Ya está en tu bolsa. De nada.'); confettiAt(bagBtn, 40); } });
    if (!MILES.some(function (m) { return before < m[0] && after >= m[0]; })) showToast('media/caras/8.jpg', 'Vos', 'te llevaste ' + p.name + '. Buena decisión.');
  }
  $('.dr-l').addEventListener('click', function (e) {
    var b = e.target.closest('button[data-k]'); if (!b) return;
    var k = +b.getAttribute('data-k'); bag[k].q += +b.getAttribute('data-d');
    if (bag[k].q <= 0) bag.splice(k, 1);
    saveBag(); renderBag();
  });
  $$('.gp .add, .fc .add').forEach(function (b) {
    b.addEventListener('click', function () { var c = b.closest('[data-id]'); add(c.getAttribute('data-id'), +c.getAttribute('data-pr'), b, c.classList.contains('fc') ? 'relámpago' : ''); });
  });
  var openDrawer = function (o) { drawer.hidden = !o; if (o) $('.dr-x').focus(); };
  bagBtn.addEventListener('click', function () { openDrawer(true); });
  $('.dr-x').addEventListener('click', function () { openDrawer(false); });
  drawer.addEventListener('click', function (e) { if (e.target === drawer) openDrawer(false); });
  $('.dr-clear').addEventListener('click', function () { bag = []; saveBag(); renderBag(); });
  $('.dr-cpx').addEventListener('click', function () { coupon = null; store.set('cl-d2-coupon', null); renderBag(); });
  function setCoupon(c) { coupon = c; store.set('cl-d2-coupon', c); renderBag(); var cp = $('.dr-cp'); cp.classList.remove('land'); void cp.offsetWidth; cp.classList.add('land'); }

  /* ---------- flash countdown (to midnight) and people watching ---------- */
  var flEls = {}; $$('[data-fl]').forEach(function (e) { flEls[e.getAttribute('data-fl')] = e; });
  var flTick = function () {
    var now = new Date(), end = new Date(now); end.setHours(24, 0, 0, 0);
    var s = Math.max(0, Math.floor((end - now) / 1000));
    flEls.h.textContent = pad(Math.floor(s / 3600)); flEls.m.textContent = pad(Math.floor(s % 3600 / 60)); flEls.s.textContent = pad(s % 60);
  };
  flTick(); setInterval(flTick, 1000);
  var eyes = $$('[data-w]');
  setInterval(function () {
    if (document.hidden) return;
    for (var i = 0; i < 4; i++) {
      var e = eyes[Math.floor(Math.random() * eyes.length)], b = +e.getAttribute('data-w');
      var v = Math.max(2, b + Math.round((Math.random() - 0.45) * 6)); e.textContent = v;
    }
  }, 2200);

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

  /* ---------- the slot machine ---------- */
  var slot = $('.slot'), reels = $$('.reel'), pullB = $('.pull'), pullN = $('.pull-n'), slotMsg = $('.slot-msg'), slotAdd = $('.slot-add');
  var N = DATA.reel.length, rState = reels.map(function () { return 0; }), spinningSlot = false, last = [];
  var orders = reels.map(function (r) { return r.querySelector('.strip').getAttribute('data-order').split(','); });
  var cellH = function (r) { return r.clientHeight; };
  function place(k, idx, dur) {
    var s = reels[k].querySelector('.strip');
    s.style.transition = dur ? 'transform ' + dur + 's cubic-bezier(.16,.84,.24,1.04)' : 'none';
    s.style.transform = 'translate3d(0,' + (-idx * cellH(reels[k])) + 'px,0)';
  }
  function spinTo(ids, cb) {
    spinningSlot = true; slot.classList.add('spinning', 'pulled');
    setTimeout(function () { slot.classList.remove('pulled'); }, 450);
    reels.forEach(function (r) { r.classList.remove('win'); });
    var longest = 0;
    ids.forEach(function (id, k) {
      var target = (RM ? 1 : 3) * N + orders[k].indexOf(id), dur = RM ? 0.25 : 1.5 + k * 0.45;
      longest = Math.max(longest, dur);
      place(k, target, dur); rState[k] = target;
    });
    setTimeout(function () {
      ids.forEach(function (id, k) { rState[k] = orders[k].indexOf(id); place(k, rState[k], 0); });
      spinningSlot = false; slot.classList.remove('spinning'); cb && cb();
    }, longest * 1000 + 80);
  }
  window.addEventListener('resize', function () { if (!spinningSlot) reels.forEach(function (r, k) { place(k, rState[k], 0); }); });
  var pick = function () { return DATA.reel[Math.floor(Math.random() * N)]; };
  var sl = store.get('cl-d2-slot', { d: '', n: 0, ever: 0 });
  if (sl.d !== TODAY) { sl.d = TODAY; sl.n = 0; }
  function drawPulls() {
    var left = Math.max(0, 3 - sl.n);
    pullN.textContent = left ? '· te quedan ' + left : '';
    pullB.firstChild.textContent = left ? 'Tirar' : 'Volvé mañana';
    pullB.disabled = !left;
  }
  drawPulls();
  pullB.addEventListener('click', function () {
    if (spinningSlot || sl.n >= 3) return;
    sl.n++; sl.ever = (sl.ever || 0) + 1; store.set('cl-d2-slot', sl); drawPulls();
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
        var sum = ids.reduce(function (s, x) { return s + DATA.p[x].price; }, 0), deal = Math.round(sum * 0.85 / 100) * 100;
        slotMsg.innerHTML = 'Salieron tres distintas. Te las dejamos juntas con 15%: <b>' + money(deal) + '</b>';
        slotAdd.hidden = false;
      }
    });
  });
  slotAdd.addEventListener('click', function () {
    last.forEach(function (id) { add(id, Math.round(DATA.p[id].price * 0.85 / 100) * 100, null, 'combo tragacositas'); });
    slotAdd.hidden = true; slotMsg.innerHTML = '<b>Adentro las tres.</b> Mirá la bolsa.';
  });
  // first view: the reels roll once on their own (no prize, no pull used)
  reels.forEach(function (r, k) { rState[k] = k * 2; place(k, rState[k], 0); });
  setTimeout(function () { if (!spinningSlot) spinTo([DATA.reel[0], DATA.reel[3], DATA.reel[1]]); }, RM ? 0 : 700);

  /* ---------- the wheel: a pop-up on arrival (once) and from the gift button ---------- */
  var wm = $('.wm'), wg = $('.wh-g'), spinB = $('.spin'), cpn = $('.cpn'), W = DATA.w, WN = W.length, wRot = 0, wSpinning = false;
  var spun = store.get('cl-d2-spin', null);   // {k, code, exp, used}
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
    store.set('cl-d2-wm-seen', 1);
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
      spun = { k: k, code: 'RULETA-' + (1000 + Math.floor(Math.random() * 8999)), exp: Date.now() + 864e5, used: 0 };
      store.set('cl-d2-spin', spun);
      confettiAt($('.wheel'), 120);
      setTimeout(showCoupon, RM ? 0 : 650);
    }, RM ? 350 : 5100);
  });
  $('.stick').addEventListener('click', function () {
    var p = W[spun.k], st = this;
    if (spun.used) { if (p.k !== 'coins') { closeWheel(); setTimeout(function () { openDrawer(true); }, 320); } return; }
    spun.used = 1; store.set('cl-d2-spin', spun);
    if (p.k === 'coins') {
      fly($('.cpn-in'), coinsBtn, function () { addCoins(p.v, coinsBtn); });
      st.textContent = 'Ya están en tus puntos'; st.disabled = true;
      setTimeout(closeWheel, 900);
      return;
    }
    var target = window.innerWidth > 0 ? bagBtn : giftB;
    fly($('.cpn-in'), target, function () {
      setCoupon({ t: p.t, k: p.k, v: p.v, code: spun.code, exp: spun.exp });
      bump(bagBtn);
      showToast('media/caras/3.jpg', 'Cupón pegado en la bolsa', p.t + ' · se aplica solo cuando pagás');
    });
    setTimeout(closeWheel, 700);
  });
  if (!store.get('cl-d2-wm-seen', 0)) setTimeout(function () { if (drawer.hidden && !document.body.classList.contains('mm-open')) openWheel(); }, 2500);
  else setTimeout(function () { giftB.classList.add('nudge'); }, 4000);

  /* ---------- daily check-in ---------- */
  var ck = store.get('cl-d2-ck', { last: '', streak: 0 }), CK = DATA.ck, ckDays = $$('.ck-d'), ckMsg = $('.ck-msg');
  function ckState() {
    var claimed = ck.last === TODAY, cont = ck.last === YEST;
    if (claimed) return { claimed: true, got: (ck.streak - 1) % 7 + 1, idx: -1 };
    var s = cont ? ck.streak % 7 : 0;
    return { claimed: false, got: s, idx: s };
  }
  function drawCk() {
    var st = ckState();
    ckDays.forEach(function (d, i) {
      d.classList.toggle('got', i < st.got);
      d.classList.toggle('today', i === st.idx);
      d.disabled = i !== st.idx;
    });
    ckMsg.textContent = st.claimed ? 'Cobrado. Volvé mañana por +' + CK[st.got % 7] + ' puntos.' : 'Tocá el día ' + (st.idx + 1) + ' y cobrá +' + CK[st.idx] + '.';
  }
  ckDays.forEach(function (d, i) {
    d.addEventListener('click', function () {
      if (d.disabled) return;
      ck.streak = ckState().idx + 1; ck.last = TODAY; store.set('cl-d2-ck', ck);
      addCoins(CK[i], d); confettiAt(d, 30); drawCk();
    });
  });
  drawCk();

  /* ---------- scratch card ---------- */
  var SC_P = [{ t: '200 puntos', k: 'coins', v: 200 }, { t: 'Envío gratis', k: 'ship', v: 0 }, { t: '12% OFF', k: 'pct', v: 12 }, { t: '80 puntos', k: 'coins', v: 80 }];
  var sc = store.get('cl-d2-sc', null);
  if (!sc || sc.d !== TODAY) { sc = { d: TODAY, p: Math.floor(Math.random() * SC_P.length), done: 0 }; store.set('cl-d2-sc', sc); }
  var scBox = $('.sc'), cv = $('.sc-c'), ctx = cv.getContext('2d'), scMsg = $('.sc-msg'), moves = 0, scDown = false, lp = null;
  $('.sc-p').textContent = SC_P[sc.p].t;
  function paintCover() {
    var r = scBox.getBoundingClientRect(), dpr = Math.min(2, window.devicePixelRatio || 1);
    cv.width = Math.round(r.width * dpr); cv.height = Math.round(r.height * dpr);
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    ctx.globalCompositeOperation = 'source-over';
    ctx.fillStyle = '#141114'; ctx.fillRect(0, 0, r.width, r.height);
    ctx.fillStyle = '#F2BD1D';
    for (var x = 14; x < r.width; x += 28) for (var y = 14; y < r.height; y += 28) { ctx.beginPath(); ctx.arc(x + ((y / 28) % 2 ? 14 : 0), y, 3, 0, 7); ctx.fill(); }
    ctx.fillStyle = '#FFF3E0'; ctx.textAlign = 'center'; ctx.textBaseline = 'middle';
    ctx.font = '900 ' + Math.round(Math.min(44, r.width / 8)) + 'px Jost, sans-serif';
    ctx.fillText('RASPÁ ACÁ', r.width / 2, r.height / 2 - 6);
    ctx.font = '500 12px "DM Mono", monospace'; ctx.fillText('abajo siempre hay algo', r.width / 2, r.height / 2 + 28);
  }
  function scDone() {
    if (sc.done) return;
    sc.done = 1; store.set('cl-d2-sc', sc); scBox.classList.add('done');
    var p = SC_P[sc.p];
    if (p.k === 'coins') addCoins(p.v, scBox);
    else { setCoupon({ t: p.t, k: p.k, v: p.v, code: 'RASPA-' + (100 + Math.floor(Math.random() * 899)) }); showToast('media/caras/5.jpg', 'Cupón pegado en la bolsa', p.t + ' de la raspadita'); }
    confettiAt(scBox, 50);
    scMsg.textContent = (p.k === 'coins' ? 'Listo: +' + p.t + ' sumados.' : 'Listo: ' + p.t + ' pegado en la bolsa.') + ' Mañana hay otra.';
  }
  function ratio() {
    var d = ctx.getImageData(0, 0, cv.width, cv.height).data, clear = 0, tot = 0;
    for (var i = 3; i < d.length; i += 64) { tot++; if (d[i] < 40) clear++; }
    return clear / tot;
  }
  function scratch(e) {
    var r = cv.getBoundingClientRect(), x = e.clientX - r.left, y = e.clientY - r.top;
    ctx.globalCompositeOperation = 'destination-out'; ctx.lineWidth = 46; ctx.lineCap = 'round';
    ctx.beginPath(); ctx.moveTo(lp ? lp.x : x, lp ? lp.y : y); ctx.lineTo(x, y); ctx.stroke();
    lp = { x: x, y: y };
    if (++moves % 6 === 0 && ratio() > 0.45) scDone();
  }
  if (sc.done) { scBox.classList.add('done'); scMsg.textContent = 'Hoy te tocó ' + SC_P[sc.p].t + '. Mañana hay otra.'; }
  else {
    paintCover();
    scMsg.textContent = 'Pasá el dedo por encima.';
    window.addEventListener('resize', function () { if (!sc.done && !moves) paintCover(); });
    cv.addEventListener('pointerdown', function (e) { scDown = true; lp = null; cv.setPointerCapture(e.pointerId); scratch(e); });
    cv.addEventListener('pointermove', function (e) { if (scDown) scratch(e); });
    cv.addEventListener('pointerup', function () { scDown = false; lp = null; if (ratio() > 0.45) scDone(); });
    cv.addEventListener('pointercancel', function () { scDown = false; lp = null; });
  }

  /* ---------- surprise box ---------- */
  var bx = store.get('cl-d2-box', null), bxs = $$('.bx'), bxMsg = $('.bx-msg'), bxAdd = $('.bx-add');
  function bxPrice(id) { return Math.round(DATA.p[id].price * 0.7 / 100) * 100; }
  function drawBox(anim) {
    if (!bx || bx.d !== TODAY) { bxMsg.textContent = 'Elegí una. Sin espiar.'; return; }
    var id = DATA.box[bx.k];
    bxs.forEach(function (b, i) { b.disabled = true; if (i === bx.k) b.classList.add('open'); });
    setTimeout(function () { bxs.forEach(function (b, i) { if (i !== bx.k) b.classList.add('open', 'dim'); }); }, anim ? 900 : 0);
    bxMsg.textContent = 'Te tocó ' + DATA.p[id].name + ' a ' + money(bxPrice(id)) + '.';
    bxAdd.hidden = !!bx.added;
  }
  bxs.forEach(function (b, i) {
    b.addEventListener('click', function () {
      if (bx && bx.d === TODAY) return;
      bx = { d: TODAY, k: i, added: 0 }; store.set('cl-d2-box', bx); drawBox(true);
      setTimeout(function () { confettiAt(b, 40); }, 450);
    });
  });
  bxAdd.addEventListener('click', function () {
    var id = DATA.box[bx.k]; add(id, bxPrice(id), null, 'caja sorpresa -30%');
    bx.added = 1; store.set('cl-d2-box', bx); bxAdd.hidden = true; bxMsg.textContent = 'Adentro de la bolsa, con su 30%.';
  });
  drawBox(false);
  var whMsg = $('.wh-msg');
  if (whMsg) whMsg.textContent = spun ? 'Ya giraste hoy: ' + W[spun.k].t : 'Tenés una vuelta';

  /* ---------- club ---------- */
  $('.club-f').addEventListener('submit', function (e) {
    e.preventDefault();
    var v = $('#cl-w').value.trim(), ok = $('.club-ok'); ok.hidden = false;
    if (v.length < 6) { ok.textContent = 'Ponenos un WhatsApp o un mail y listo.'; return; }
    if (!store.get('cl-d2-club', 0)) { store.set('cl-d2-club', 1); addCoins(300, this.querySelector('.btn')); confettiAt(this, 50); ok.textContent = 'Adentro. 300 puntos en tu cuenta.'; }
    else ok.textContent = 'Ya estabas adentro. Te escribimos antes del jueves.';
  });

  /* ---------- purchase toasts with faces ---------- */
  var ti = 0;
  setTimeout(function loop() {
    if (!document.hidden && wm.hidden && drawer.hidden) {
      var t = DATA.toasts[ti % DATA.toasts.length]; ti++;
      showToast('media/caras/' + ((ti % 7) + 1) + '.jpg', t[0] + ' de ' + t[1], 'se llevó ' + DATA.p[t[2]].name + ' · hace ' + (1 + ti % 6) + ' min');
    }
    setTimeout(loop, 14000);
  }, 9000);

  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    if (!wm.hidden) closeWheel(); if (!drawer.hidden) openDrawer(false); if (document.body.classList.contains('mm-open')) setMenu(false);
  });

  drawCoins(); renderBag();

  /* ---------- rise in on scroll ---------- */
  if (!RM && 'IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('seen'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -6% 0px' });
    $$('.sec-h, .g-grid .gp, .rv, .ld, .gm, .bill-t, .club-t').forEach(function (el) { el.classList.add('rv-in'); io.observe(el); });
  }
})();
