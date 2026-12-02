/* Hub behaviour. The page reads fine without this file: it fills the galleries and videos
   from hub/data.js, switches page cards between live and "en construcción" from hub/site.js,
   and refines the header. No scroll-triggered animation. */
(function () {
  'use strict';
  var D = window.HUB || { images: {}, videos: {}, other: { groups: [] } };
  var SITE = window.HUB_SITE || { pages: [], journey: [] };
  var COLS = 4;
  var $ = function (id) { return document.getElementById(id); };
  var el = function (tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  // INU + BY + ikon. The mark is the real SVG used as a mask, painted in the text colour.
  var lockup = function () {
    var l = el('div', 'lock');
    l.appendChild(el('span', 'inu', 'INU'));
    l.appendChild(el('span', 'by', 'BY'));
    var i = el('span', 'ik'); i.setAttribute('role', 'img'); i.setAttribute('aria-label', 'ikon');
    l.appendChild(i);
    return l;
  };
  // Every row is full: trim to a multiple of the column count.
  var fullRows = function (list) { return list.slice(0, Math.floor(list.length / COLS) * COLS); };

  /* ---------- pages: live or "en construcción", from hub/site.js */
  var page = {};
  (SITE.pages || []).forEach(function (p) { page[p.id] = p; });
  var isLive = function (id) { return !page[id] || page[id].exists; };
  Array.prototype.forEach.call(document.querySelectorAll('a[data-page]'), function (a) {
    if (isLive(a.getAttribute('data-page'))) return;
    a.classList.add('is-wait');
    a.setAttribute('aria-disabled', 'true');
    a.removeAttribute('href');           // nothing to open yet
    var s = a.querySelector('.k i');
    if (s) s.textContent = 'En construcción';
    if (a.classList.contains('open')) a.textContent = 'En construcción';
  });
  Array.prototype.forEach.call(document.querySelectorAll('[data-stop]'), function (a) {
    var st = (SITE.journey || [])[+a.getAttribute('data-stop') - 1];
    if (st && !st.exists) { a.classList.add('is-wait'); a.removeAttribute('href'); }
  });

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
      var im = el('img', 'ph'); im.loading = 'lazy'; im.decoding = 'async'; im.src = it.thumb; im.alt = it.label;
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

  /* ---------- videos. Each clip sits in a box with its own picture aspect (measured with
     ffprobe by build_hub_data.py). Where black bars are baked into the file, the box takes
     the aspect of the picture inside them and the bars fall outside it: no letterbox, and
     nothing of the picture is cut. */
  function videoTile(it) {
    var f = el('figure', 'tile vid');
    var box = el('div', 'vbox');
    if (it.aspect) box.style.setProperty('--ar', String(it.aspect));
    if (it.crop && it.h > it.crop.h) box.style.setProperty('--oy', (100 * it.crop.y / (it.h - it.crop.h)).toFixed(2) + '%');
    var v = el('video');
    v.controls = true; v.playsInline = true; v.preload = 'metadata';
    v.setAttribute('playsinline', '');
    if (it.poster) v.poster = it.poster;
    // a few clips open on a letterboxed frame: rest on (and start from) the first clean one
    var s = el('source'); s.src = it.src + (it.start ? '#t=' + it.start : ''); s.type = 'video/mp4';
    if (it.start) {   // servers without range requests ignore #t=, so set it by hand as well
      var skip = function () { if (v.currentTime < it.start) { try { v.currentTime = it.start; } catch (e) {} } };
      v.addEventListener('loadedmetadata', skip);
      v.addEventListener('play', skip);
    }
    v.appendChild(s); box.appendChild(v); f.appendChild(box);
    var c = el('figcaption');
    c.appendChild(el('b', null, (it.n ? it.n + ' · ' : '') + it.label));
    var t = el('div', 'tags');
    t.appendChild(el('span', 'tag-ai soft', it.kind));
    c.appendChild(t); f.appendChild(c);
    return f;
  }
  // Spare cells in the last row become flat INU colour plates: no clip is dropped, no row has a hole.
  // Each plate takes a barrio colour that is not the background of a clip in its row (read from the
  // clip names) and not the colour of the plate beside it: no same-on-same.
  var FILL = [['#07399C', 1, /cobalt|blue|azul/], ['#FB2980', 0, /pink|rosa/], ['#FED869', 0, /butter|yellow|amarill/], ['#015F3D', 1, /emerald|green|verde/],
              ['#CBABDC', 0, /lilac|lila/], ['#FC6A21', 0, /tangerine|orange|naranja/], ['#C10715', 1, /red|rojo/], ['#7BB5DA', 0, /sky|celeste/], ['#4A1332', 1, /plum|ciruela/], ['#91977B', 0, /sage|salvia/]];
  var fillAt = 0, lastFill = null;
  function filler(text, aspect, near) {
    near = (near || '').toLowerCase();
    var col = FILL[fillAt % FILL.length];
    for (var t = 0; t < FILL.length; t++) {
      var c = FILL[(fillAt + t) % FILL.length];
      if (c !== lastFill && !c[2].test(near)) { col = c; fillAt += t; break; }
    }
    fillAt++; lastFill = col;
    var p = el('div', 'filler ' + (col[1] ? 'on-dark' : 'on-light'));
    p.style.background = col[0]; p.style.color = col[1] ? '#fff' : '#111';
    if (aspect) p.style.aspectRatio = String(aspect);
    var lk = lockup(); lk.style.fontSize = 'clamp(1.1rem, 1.9vw, 2.2rem)'; lk.style.color = 'inherit';
    p.appendChild(lk);
    p.appendChild(el('p', null, text));
    return p;
  }
  function videos(key, fillText) {
    var wrap = $('v-' + key), box = $('vg-' + key);
    if (!wrap || !box) return 0;
    var list = (D.videos && D.videos[key]) || [];
    if (!list.length) { wrap.hidden = true; return 0; }
    wrap.hidden = false;
    list.forEach(function (it) { box.appendChild(videoTile(it)); });
    var spare = (COLS - (list.length % COLS)) % COLS;
    var ar = list[list.length - 1].aspect;
    var near = list.slice(-COLS).map(function (it) { return it.label + ' ' + it.src + ' ' + (it.poster || ''); }).join(' ');
    for (var i = 0; i < spare; i++) box.appendChild(filler(i === 0 ? fillText : '', ar, near));
    var cnt = $('vc-' + key);
    if (cnt) cnt.textContent = list.length + (list.length === 1 ? ' clip' : ' clips');
    return list.length;
  }
  // featured row: the music reels beside their introduction
  var nReel = (function () {
    var wrap = $('v-reels'), box = $('vg-reels');
    if (!wrap || !box) return 0;
    var list = (D.videos && D.videos.reels) || [];
    if (!list.length) { wrap.hidden = true; return 0; }
    wrap.hidden = false;
    var cols = Math.min(list.length + 1, 4);
    box.style.setProperty('--cols', cols);
    list.forEach(function (it) { box.appendChild(videoTile(it)); });
    var spare = (cols - ((list.length + 1) % cols)) % cols;
    var nearR = list.map(function (it) { return it.label + ' ' + it.src + ' ' + (it.poster || ''); }).join(' ');
    for (var i = 0; i < spare; i++) box.appendChild(filler('The next reel lands here.', list[0].aspect, nearR));
    var cnt = $('vc-reels');
    if (cnt) cnt.textContent = list.length + (list.length === 1 ? ' reel' : ' reels');
    return list.length;
  })();
  var nInf = videos('influencer', 'Next up: the other five personas from the brief.');
  var nAni = videos('animated', 'More stills get animated as the shoot grows.');
  if (!nInf && !nAni && !nReel && $('v-none')) $('v-none').hidden = false;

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
      var im = el('img', 'ph'); im.loading = 'lazy'; im.decoding = 'async'; im.src = x.it.thumb; im.alt = x.it.label;
      a.appendChild(im); f.appendChild(a);
      var c = el('figcaption');
      c.appendChild(el('b', null, x.g.label.charAt(0).toUpperCase() + x.g.label.slice(1)));
      c.appendChild(el('span', null, 'AI concept ' + (x.it.label.match(/\d+$/) || [''])[0]));
      f.appendChild(c); grid.appendChild(f);
    });
    var pad = function (cls) {
      var p = el('div', 'filler ' + cls); p.style.background = 'var(--card-2)';
      p.appendChild(el('span', 'label', 'Next concept'));
      p.appendChild(el('p', null, 'Drop a PNG in brands/_other-products/images/ and re-run the data script.'));
      grid.appendChild(p);
    };
    for (var i = (cols - (n % cols)) % cols; i > 0; i--) pad('d-only');
    if ((n % 2) === 1) pad('m-only');   // phones show two columns
    box.appendChild(grid);
  })();

  /* ---------- live previews in browser frames. Loading an iframe at "#anchor" makes the browser
     scroll this page too, so the frame is loaded without the hash and scrolled from here.
     A preview only loads when its page exists; until then the frame says "en construcción". */
  Array.prototype.forEach.call(document.querySelectorAll('.view[data-src]'), function (view) {
    var holder = view.closest('[data-page]');
    var live = !holder || isLive(holder.getAttribute('data-page'));
    var note = view.querySelector('.wait p');
    if (!live) { if (note) note.textContent = 'En construcción. Aparece sola cuando el archivo exista.'; return; }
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
      var w = view.querySelector('.wait'); if (w) w.remove();
      place(); setTimeout(place, 600); setTimeout(place, 2500);
      try {
        f.contentDocument.fonts.ready.then(place);
        // lazy images inside the page change its height after load: keep the chapter in place
        if ('ResizeObserver' in window) new f.contentWindow.ResizeObserver(place).observe(f.contentDocument.body);
      } catch (e) {}
    });
    if ('ResizeObserver' in window) new ResizeObserver(place).observe(view);
    view.appendChild(f);
    f.src = parts[0];
  });

  /* ---------- live counts in the cover */
  (function () {
    var im = D.images || {}, n = 0;
    ['shoots', 'product', 'situations'].forEach(function (k) { n += (im[k] || []).length; });
    var a = $('n-images'); if (a && n) a.textContent = n;
    var b = $('n-videos'); if (b) b.textContent = nInf + nAni + nReel;
  })();

  /* ---------- header: bare at the top, floating glass pill after a little scroll */
  var hd = $('hd'), btn = $('mbtn');
  var onScroll = function () { hd.classList.toggle('is-pill', window.scrollY > 24); };
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  var closeMenu = function () {
    hd.classList.remove('open-menu');
    if (btn) { btn.setAttribute('aria-expanded', 'false'); btn.textContent = 'Menú'; }
  };
  if (btn) {
    btn.addEventListener('click', function () {
      var open = hd.classList.toggle('open-menu');
      btn.setAttribute('aria-expanded', open);
      btn.textContent = open ? 'Cerrar' : 'Menú';
    });
    hd.querySelector('nav').addEventListener('click', function (e) {
      // phone menu, brand first: tapping a brand opens only that brand's pages
      var b = e.target.closest('.mg-b > a');
      if (b && window.matchMedia('(max-width: 1080px)').matches) {
        e.preventDefault();
        var g = b.parentNode, was = g.classList.contains('is-open');
        Array.prototype.forEach.call(hd.querySelectorAll('.mg-b.is-open'), function (x) { x.classList.remove('is-open'); });
        if (!was) g.classList.add('is-open');
        return;
      }
      if (e.target.closest('a')) closeMenu();
    });
  }
  document.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    closeMenu();
    if (document.activeElement && hd.contains(document.activeElement)) document.activeElement.blur();
  });
  // mark the group in view in the menu
  if ('IntersectionObserver' in window) {
    var links = {};
    Array.prototype.forEach.call(hd.querySelectorAll('nav .mg > a'), function (a) { links[a.getAttribute('href').slice(1)] = a; });
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) {
        if (!e.isIntersecting) return;
        Object.keys(links).forEach(function (k) { links[k].removeAttribute('aria-current'); });
        var g = e.target.getAttribute('data-group');
        if (links[g]) links[g].setAttribute('aria-current', 'true');
      });
    }, { rootMargin: '-35% 0px -60% 0px' });
    Array.prototype.forEach.call(document.querySelectorAll('[data-group]'), function (s) { io.observe(s); });
    if ($('cover')) io.observe($('cover'));   // back at the top: no group is current
  }
})();
