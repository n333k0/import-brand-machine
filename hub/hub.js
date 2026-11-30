/* Hub behaviour. The page reads fine without this file: it only fills the galleries
   and videos from hub/data.js and refines the header. No scroll-triggered animation. */
(function () {
  'use strict';
  var D = window.HUB || { images: {}, videos: {}, other: { groups: [] }, pages: {} };
  var COLS = 4;
  var IKON = 'brands/inu-by-ikon/logo/logo-ikon.svg';
  var $ = function (id) { return document.getElementById(id); };
  var el = function (tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  var lockup = function () {
    var l = el('div', 'lock');
    l.appendChild(el('span', 'inu', 'INU'));
    l.appendChild(el('span', 'by', 'BY'));
    var i = el('img', 'ik'); i.src = IKON; i.alt = 'ikon';
    l.appendChild(i);
    return l;
  };
  // Every row is full: trim to a multiple of the column count.
  var fullRows = function (list) { return list.slice(0, Math.floor(list.length / COLS) * COLS); };

  /* ---------- images already placed in the page markup are never repeated in a gallery */
  var used = {};
  Array.prototype.forEach.call(document.querySelectorAll('img[data-once]'), function (i) { used[i.getAttribute('data-once')] = 1; });

  /* ---------- INU image galleries */
  function gallery(key) {
    var box = $('g-' + key), head = $('gh-' + key);
    if (!box) return;
    var all = (D.images[key] || []).filter(function (it) { return !used[it.src]; });
    var list = fullRows(all);
    if (!list.length) { box.hidden = true; if (head) head.hidden = true; return; }
    list.forEach(function (it) {
      var f = el('figure', 'tile ' + (it.tone === 'light' ? 'light' : 'dark'));
      var a = el('a'); a.href = it.src; a.target = '_blank'; a.rel = 'noopener';
      var im = el('img', 'ph'); im.loading = 'lazy'; im.decoding = 'async'; im.src = it.thumb; im.alt = it.label + ' (AI-generated image)';
      if (it.w) { im.width = it.w; im.height = it.h; }
      a.appendChild(im); f.appendChild(a); f.appendChild(lockup());
      var c = el('figcaption'); c.appendChild(el('b', null, it.n)); c.appendChild(el('span', null, it.label));
      f.appendChild(c); box.appendChild(f);
    });
    var cnt = $('gc-' + key);
    if (cnt) {
      var total = (D.images[key] || []).length;
      cnt.textContent = list.length === total ? total + ' images' : list.length + ' of ' + total + ' shown';
    }
  }
  ['shoots', 'product', 'situations'].forEach(gallery);

  /* ---------- videos: two groups, each hidden when empty. Spare cells in the last row
     become flat INU colour plates, so no video is dropped and no row has a hole. */
  var FILL = [['#07399C', 1], ['#FB2980', 0], ['#FED869', 0], ['#015F3D', 1], ['#CBABDC', 0], ['#FC6A21', 0]];
  var fillAt = 0;
  function videos(key, fillText) {
    var wrap = $('v-' + key), box = $('vg-' + key);
    if (!wrap || !box) return 0;
    var list = D.videos[key] || [];
    if (!list.length) { wrap.hidden = true; return 0; }
    wrap.hidden = false;
    list.forEach(function (it) {
      var f = el('figure', 'tile vid');
      var v = el('video');
      v.controls = true; v.playsInline = true; v.preload = 'metadata';
      v.setAttribute('playsinline', '');
      if (it.poster) v.poster = it.poster;
      var s = el('source'); s.src = it.src; s.type = 'video/mp4';
      v.appendChild(s); f.appendChild(v);
      var c = el('figcaption');
      c.appendChild(el('b', null, (it.n ? it.n + ' · ' : '') + it.label));
      var t = el('div', 'tags');
      t.appendChild(el('span', 'tag-ai', 'AI-generated'));
      t.appendChild(el('span', 'tag-ai soft', it.kind));
      c.appendChild(t); f.appendChild(c); box.appendChild(f);
    });
    var spare = (COLS - (list.length % COLS)) % COLS;
    for (var i = 0; i < spare; i++) {
      var col = FILL[fillAt++ % FILL.length];
      var p = el('div', 'filler ' + (col[1] ? 'on-dark' : 'on-light'));
      p.style.background = col[0]; p.style.color = col[1] ? '#fff' : '#111';
      var lk = lockup(); lk.style.fontSize = 'clamp(1.1rem, 1.9vw, 2.2rem)'; lk.style.color = 'inherit';
      p.appendChild(lk);
      p.appendChild(el('p', null, i === 0 ? fillText : 'AI-generated. Labelled as such wherever it runs.'));
      box.appendChild(p);
    }
    var cnt = $('vc-' + key);
    if (cnt) cnt.textContent = list.length + (list.length === 1 ? ' clip' : ' clips');
    return list.length;
  }
  var nInf = videos('influencer', 'Next up: the other five personas from the brief.');
  var nAni = videos('animated', 'More stills get animated as the shoot grows.');
  if (!nInf && !nAni && $('v-none')) $('v-none').hidden = false;

  /* ---------- other products gallery: one grid ordered by filename prefix, the product named
     under each image; hidden when empty. Column count is picked so the rows come out full. */
  (function () {
    var wrap = $('other-gallery'), box = $('og');
    if (!wrap || !box) return;
    var groups = (D.other && D.other.groups) || [];
    var items = [];
    groups.forEach(function (g) { g.items.forEach(function (it) { items.push({ g: g, it: it }); }); });
    wrap.hidden = items.length === 0;
    if (!items.length) return;
    var n = items.length, cols = 4;
    [4, 5, 3, 6].some(function (c) { if (n % c === 0) { cols = c; return true; } return false; });
    var grid = el('div', 'grid4 og-grid');
    grid.style.setProperty('--cols', cols);
    items.forEach(function (x) {
      var f = el('figure', 'tile');
      var a = el('a'); a.href = x.it.src; a.target = '_blank'; a.rel = 'noopener';
      var im = el('img', 'ph'); im.loading = 'lazy'; im.decoding = 'async'; im.src = x.it.thumb; im.alt = x.it.label + ' (AI-generated concept image)';
      a.appendChild(im); f.appendChild(a);
      var c = el('figcaption');
      c.appendChild(el('b', null, x.g.label.charAt(0).toUpperCase() + x.g.label.slice(1)));
      c.appendChild(el('span', null, 'AI concept ' + (x.it.label.match(/\d+$/) || [''])[0]));
      f.appendChild(c); grid.appendChild(f);
    });
    var filler = function (cls) {
      var p = el('div', 'filler ' + cls); p.style.background = 'var(--card-2)';
      p.appendChild(el('span', 'label', 'Next concept'));
      p.appendChild(el('p', null, 'Drop a PNG in brands/_other-products/images/ and re-run the data script.'));
      grid.appendChild(p);
    };
    for (var i = (cols - (n % cols)) % cols; i > 0; i--) filler('d-only');
    if ((n % 2) === 1) filler('m-only');   // phones show two columns
    box.appendChild(grid);
  })();

  /* ---------- launch-kit previews. Loading an iframe at "#anchor" makes the browser scroll this
     page too, so the frame is loaded without the hash and scrolled from here instead. */
  Array.prototype.forEach.call(document.querySelectorAll('.view[data-src]'), function (view) {
    var parts = view.getAttribute('data-src').split('#'), id = parts[1];
    var f = el('iframe');
    f.loading = 'lazy'; f.title = view.getAttribute('data-title') || 'Live preview';
    f.setAttribute('scrolling', 'no'); f.tabIndex = -1;
    var place = function () {
      try {
        var w = f.contentWindow, d = f.contentDocument, t = id && d.getElementById(id);
        if (!t) return;
        var menu = d.querySelector('.menu');
        var off = menu ? menu.getBoundingClientRect().height : 0;
        w.scrollTo(0, Math.max(0, t.getBoundingClientRect().top + w.scrollY - off));
      } catch (e) { /* file:// or cross-origin: the preview stays at the top of the page */ }
    };
    f.addEventListener('load', function () {
      place(); setTimeout(place, 600); setTimeout(place, 2500);
      try {
        f.contentDocument.fonts.ready.then(place);
        // lazy images inside the kit change its height after load: keep the chapter in place
        if ('ResizeObserver' in window) new f.contentWindow.ResizeObserver(place).observe(f.contentDocument.body);
      } catch (e) {}
    });
    if ('ResizeObserver' in window) new ResizeObserver(place).observe(view);
    view.appendChild(f);
    f.src = parts[0];
  });

  /* ---------- logos-v002: live preview once the file exists */
  (function () {
    var v = $('v002-view');
    if (!v || !(D.pages && D.pages['logos-v002.html'])) return;
    v.textContent = '';
    var f = el('iframe');
    f.loading = 'lazy'; f.title = 'Live preview of logos-v002.html'; f.setAttribute('scrolling', 'no'); f.tabIndex = -1;
    v.appendChild(f);
    f.src = 'brands/inu-by-ikon/logos-v002.html';
    var s = $('v002-state'); if (s) s.textContent = 'Live preview';
  })();

  /* ---------- live counts in the cover */
  (function () {
    var im = D.images, n = 0;
    ['shoots', 'product', 'situations'].forEach(function (k) { n += (im[k] || []).length; });
    var a = $('n-images'); if (a && n) a.textContent = n;
    var b = $('n-videos'); if (b) b.textContent = nInf + nAni;
  })();

  /* ---------- header: bare at the top, floating glass pill after a little scroll */
  var hd = $('hd'), btn = $('mbtn');
  var onScroll = function () { hd.classList.toggle('is-pill', window.scrollY > 24); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (btn) {
    btn.addEventListener('click', function () {
      var open = hd.classList.toggle('open-menu');
      btn.setAttribute('aria-expanded', open);
      btn.textContent = open ? 'Close' : 'Menu';
    });
    hd.querySelector('nav').addEventListener('click', function (e) {
      if (e.target.closest('a')) { hd.classList.remove('open-menu'); btn.setAttribute('aria-expanded', 'false'); btn.textContent = 'Menu'; }
    });
  }
  // mark the section in view in the menu
  if ('IntersectionObserver' in window) {
    var links = {};
    Array.prototype.forEach.call(hd.querySelectorAll('nav a'), function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); });
        if (links[e.target.id]) links[e.target.id].setAttribute('aria-current', 'true');
      });
    }, { rootMargin: '-35% 0px -60% 0px' });
    Object.keys(links).forEach(function (k) { var s = $(k); if (s) io.observe(s); });
    if ($('cover')) io.observe($('cover'));   // back at the top: no section is current
  }
})();
