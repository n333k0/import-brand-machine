/* INU · Gráfica v4 · sizes every big type line ([data-fit]="percent of the piece width") once the
   fonts are in. The size is written in cqw, so it stays right when the piece is resized. */
(function () {
  'use strict';
  function fit() {
    document.querySelectorAll('[data-fit]').forEach(function (el) {
      var host = el.closest('.art'); if (!host) return;
      var W = host.clientWidth; if (!W) return;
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
    document.querySelectorAll('[data-uniform]').forEach(function (b) {
      var m = Infinity;
      b.querySelectorAll('[data-fit]').forEach(function (el) { if (el.__fs) m = Math.min(m, el.__fs); });
      if (m < Infinity) b.querySelectorAll('[data-fit]').forEach(function (el) { el.style.fontSize = m.toFixed(2) + 'cqw'; });
    });
  }
  function go() { (document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve()).then(fit); }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', go); else go();
  window.addEventListener('load', fit);
  window.g4fit = fit;
})();
