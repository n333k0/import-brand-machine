/* Brand Machine · keeps the INU by ikon lockup readable on every photo.
   For each lockup overlaid on a photo or video it reads the pixels right under the logo,
   then picks white or near-black and, when white alone is not enough, darkens only the
   band behind the logo with a soft gradient. White is preferred; black is used only on
   light photos where white would need heavy darkening.
   Loaded by hub/nav.js on pages with overlaid lockups and by index.html. Safe to run twice. */
(function () {
  'use strict';
  if (window.__bmContrast) return;
  window.__bmContrast = true;
  var SEL = window.BM_LOGO_OVERLAY ||
    '[data-logo-overlay], .tile .lock, figure > .lock, .bs-photo .lock, .tile.ph .lk, .ph .lk';
  var HOST = '.tile, figure, .bs-photo, .ph, [data-logo-host]';
  var WHITE_MAX = 0.30;   // luminance under white text for contrast >= 3:1
  var MAX_DIM = 0.62;     // strongest local darkening allowed

  var css = document.createElement('style');
  css.textContent =
    '.bm-tone-w,.bm-tone-w *{color:#fff!important}' +
    '.bm-tone-w{filter:drop-shadow(0 1px 10px rgba(0,0,0,.22))}' +
    '.bm-tone-k,.bm-tone-k *{color:#111!important}' +
    '.bm-scrim{position:absolute;inset:0;pointer-events:none;z-index:0}' +
    'html.bm-nologo .bm-scrim{display:none}';
  (document.head || document.documentElement).appendChild(css);

  function lum(r, g, b) {
    function c(v) { v /= 255; return v <= 0.04045 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); }
    return 0.2126 * c(r) + 0.7152 * c(g) + 0.0722 * c(b);
  }
  function pct(a, p) { return a[Math.min(a.length - 1, Math.floor(p * a.length))]; }

  function mediaOf(host, el) {
    var best = null, area = 0;
    host.querySelectorAll('img, video').forEach(function (m) {
      if (el.contains(m)) return;
      var r = m.getBoundingClientRect(), s = r.width * r.height;
      if (s > area) { area = s; best = m; }
    });
    return best;
  }

  function sample(media, host, el) {
    var hr = host.getBoundingClientRect(), mr = media.getBoundingClientRect(), lr = el.getBoundingClientRect();
    if (!mr.width || !lr.width) return null;
    var nw = media.videoWidth || media.naturalWidth, nh = media.videoHeight || media.naturalHeight;
    if (!nw || !nh) return null;
    var fit = getComputedStyle(media).objectFit;
    var sc = fit === 'contain' ? Math.min(mr.width / nw, mr.height / nh) : Math.max(mr.width / nw, mr.height / nh);
    if (fit === 'fill') sc = mr.width / nw;
    var dw = nw * sc, dh = nh * sc, ox = mr.left + (mr.width - dw) / 2, oy = mr.top + (mr.height - dh) / 2;
    // logo box, padded a little
    var px = lr.width * 0.04, py = lr.height * 0.15;
    var x0 = (lr.left - px - ox) / sc, y0 = (lr.top - py - oy) / sc;
    var w = (lr.width + 2 * px) / sc, h = (lr.height + 2 * py) / sc;
    var W = 160, H = Math.max(8, Math.round(W * h / w));
    var cv = document.createElement('canvas'); cv.width = W; cv.height = H;
    var cx = cv.getContext('2d', { willReadFrequently: true });
    try { cx.drawImage(media, x0, y0, w, h, 0, 0, W, H); var d = cx.getImageData(0, 0, W, H).data; }
    catch (e) { return null; }
    var L = [];
    for (var i = 0; i < d.length; i += 4) if (d[i + 3] > 10) L.push(lum(d[i], d[i + 1], d[i + 2]));
    if (L.length < 50) return null;
    L.sort(function (a, b) { return a - b; });
    return { lo: pct(L, 0.12), hi: pct(L, 0.88), cx: (lr.left + lr.width / 2 - hr.left) / hr.width, cy: (lr.top + lr.height / 2 - hr.top) / hr.height, rw: lr.width / hr.width, rh: lr.height / hr.height };
  }

  function apply(el) {
    if (el.getAttribute('data-bm-tone')) return;
    if (el.closest('[data-tone-fixed]')) return;
    var host = el.closest(HOST) || el.parentElement;
    if (!host) return;
    var media = mediaOf(host, el);
    if (!media) return;
    var ready = media.tagName === 'VIDEO' ? media.readyState >= 2 : (media.complete && media.naturalWidth);
    if (!ready) {
      if (!media.__bmWait) {
        media.__bmWait = 1;
        media.addEventListener(media.tagName === 'VIDEO' ? 'loadeddata' : 'load', function () { media.__bmWait = 0; apply(el); }, { once: true });
      }
      return;
    }
    var s = sample(media, host, el);
    if (!s) return;
    var dim = Math.max(0, 1 - WHITE_MAX / Math.max(s.hi, 1e-3));
    var blackOk = (s.lo + 0.05) / 0.0556 >= 4.5;
    var tone = (dim > 0.45 && blackOk) ? 'k' : 'w';
    el.setAttribute('data-bm-tone', tone);
    el.classList.remove('bm-tone-w', 'bm-tone-k');
    el.classList.add('bm-tone-' + tone);
    if (tone === 'w' && dim > 0.04) {
      dim = Math.min(MAX_DIM, dim + 0.06);
      if (getComputedStyle(host).position === 'static') host.style.position = 'relative';
      var sc = document.createElement('div');
      sc.className = 'bm-scrim';
      var ex = Math.min(95, s.rw * 75 + 18), ey = Math.min(60, s.rh * 130 + 10);
      sc.style.background = 'radial-gradient(ellipse ' + ex + '% ' + ey + '% at ' + (s.cx * 100).toFixed(1) + '% ' + (s.cy * 100).toFixed(1) +
        '%, rgba(0,0,0,' + dim.toFixed(2) + ') 0%, rgba(0,0,0,' + (dim * 0.55).toFixed(2) + ') 55%, rgba(0,0,0,0) 100%)';
      host.insertBefore(sc, el);
      var z = parseInt(getComputedStyle(el).zIndex, 10);
      if (isNaN(z) || z < 1) { el.style.zIndex = '1'; if (getComputedStyle(el).position === 'static') el.style.position = 'relative'; }
    }
  }

  // measure each lockup when it scrolls into view (lazy images and hidden tabs have no pixels before that)
  var io = 'IntersectionObserver' in window ? new IntersectionObserver(function (es) {
    es.forEach(function (e) { if (e.isIntersecting) { apply(e.target); if (e.target.getAttribute('data-bm-tone')) io.unobserve(e.target); } });
  }, { rootMargin: '200px' }) : null;
  var seen = typeof WeakSet === 'function' ? new WeakSet() : null;
  function run() {
    document.querySelectorAll(SEL).forEach(function (el) {
      if (!io) return apply(el);
      if (seen && seen.has(el)) return;
      if (seen) seen.add(el);
      io.observe(el);
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
  window.addEventListener('load', run);
  if ('MutationObserver' in window) {
    var t = 0;
    new MutationObserver(function () { clearTimeout(t); t = setTimeout(run, 200); })
      .observe(document.documentElement, { childList: true, subtree: true });
  }
})();
