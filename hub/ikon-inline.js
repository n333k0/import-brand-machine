/* Brand Machine · draws the ikon mark inline (fill = currentColor) inside every lockup.
   The lockups paint the mark with a CSS mask; some browsers or slow loads left it blank,
   so this script puts the real SVG paths inside each mark element as a fallback-proof copy.
   Loaded by hub/nav.js and by index.html. Safe to run more than once. */
(function () {
  'use strict';
  var SEL = '.lock .ik, .lk .ik, .lock u, [data-ikon]';
  var me = document.currentScript;
  var root = me ? me.src.replace(/hub\/ikon-inline\.js.*$/, '') : '';
  var svgText = null, pending = null;
  function get() {
    if (svgText) return Promise.resolve(svgText);
    if (pending) return pending;
    pending = fetch(root + 'brands/inu-by-ikon/logo/logo-ikon.svg').then(function (r) { return r.text(); })
      .then(function (t) {
        var d = new DOMParser().parseFromString(t, 'image/svg+xml').documentElement;
        d.removeAttribute('style'); d.removeAttribute('id'); d.removeAttribute('x'); d.removeAttribute('y');
        d.setAttribute('aria-hidden', 'true'); d.setAttribute('focusable', 'false');
        d.setAttribute('preserveAspectRatio', 'xMidYMid meet');
        d.querySelectorAll('[fill],[style]').forEach(function (n) { n.removeAttribute('fill'); n.removeAttribute('style'); });
        d.setAttribute('fill', 'currentColor');
        d.style.cssText = 'display:block;width:100%;height:100%;overflow:visible';
        svgText = new XMLSerializer().serializeToString(d);
        return svgText;
      });
    return pending;
  }
  function paint() {
    var els = document.querySelectorAll(SEL);
    if (!els.length) return;
    get().then(function (svg) {
      document.querySelectorAll(SEL).forEach(function (el) {
        if (el.getAttribute('data-ikon-inline')) return;
        var host = el;
        if (el.tagName === 'IMG') {
          host = document.createElement('span');
          host.className = el.className;
          host.setAttribute('role', 'img');
          host.setAttribute('aria-label', el.getAttribute('alt') || 'ikon');
          if (el.getAttribute('style')) host.setAttribute('style', el.getAttribute('style'));
          host.style.display = 'block';
          el.replaceWith(host);
        }
        host.style.setProperty('-webkit-mask', 'none');
        host.style.setProperty('mask', 'none');
        host.style.setProperty('background', 'none');
        host.innerHTML = svg;
        host.setAttribute('data-ikon-inline', '1');
      });
    }).catch(function () {});
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', paint); else paint();
  window.addEventListener('load', paint);
  // galleries filled later by JS
  if ('MutationObserver' in window) {
    var t = 0;
    new MutationObserver(function () { clearTimeout(t); t = setTimeout(paint, 120); })
      .observe(document.documentElement, { childList: true, subtree: true });
  }
})();
