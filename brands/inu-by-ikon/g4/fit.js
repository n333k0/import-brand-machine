/* INU · Gráfica v4 · sizes every big type line ([data-fit]="percent of the piece width") once the
   fonts are in. The size is written in cqw, so it stays right when the piece is resized.
   Pieces that are hidden on load (tabs, collapsed hub groups) are sized when they first get a width:
   a ResizeObserver watches every .art that holds a [data-fit] line. */
(function () {
  'use strict';
  function fitHost(host) {
    var W = host.clientWidth; if (!W) return false;
    var lines = host.querySelectorAll('[data-fit]');
    lines.forEach(function (el) {
      if (el.closest('.art') !== host) return;
      var pct = parseFloat(el.getAttribute('data-fit')) || 90;
      el.style.display = 'inline-block'; el.style.fontSize = '10cqw';
      var w = el.getBoundingClientRect().width;
      el.style.display = '';
      if (!w) return;
      var size = 10 * (pct / 100) * W / w;
      var mx = parseFloat(el.getAttribute('data-max')); if (mx && size > mx) size = mx;
      el.style.fontSize = size.toFixed(2) + 'cqw';
      el.__fs = size;
    });
    // lines inside a [data-uniform] block share the smallest size (same cap height on every line)
    host.querySelectorAll('[data-uniform]').forEach(function (b) {
      var m = Infinity;
      b.querySelectorAll('[data-fit]').forEach(function (el) { if (el.__fs) m = Math.min(m, el.__fs); });
      if (m < Infinity) b.querySelectorAll('[data-fit]').forEach(function (el) { el.style.fontSize = m.toFixed(2) + 'cqw'; });
    });
    host.__fitted = true;
    return true;
  }
  function hosts() {
    var s = new Set();
    document.querySelectorAll('[data-fit]').forEach(function (el) { var h = el.closest('.art'); if (h) s.add(h); });
    return Array.from(s);
  }
  function fit() { hosts().forEach(fitHost); }
  var ro = 'ResizeObserver' in window ? new ResizeObserver(function (es) {
    es.forEach(function (e) { if (!e.target.__fitted && e.contentRect.width) fitHost(e.target); });
  }) : null;
  function go() {
    (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(function () {
      hosts().forEach(function (h) { fitHost(h); if (ro) ro.observe(h); });
    });
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  window.addEventListener('load', fit);
  window.g4fit = fit;
})();
