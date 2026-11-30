/* Brand Machine · "Logo: sí / no" switch for pages that overlay the INU lockup on photos.
   Loaded by hub/nav.js when the page has an overlaid lockup (selector OVERLAY below),
   and directly by index.html. A flat pill at the bottom-right hides or shows every
   overlaid lockup so the clean image can be seen. The choice is remembered per browser. */
(function () {
  'use strict';
  if (window.__bmLogo) return;
  window.__bmLogo = true;
  try { if (window.self !== window.top) return; } catch (e) { return; }
  var OVERLAY = '[data-logo-overlay], .tile .lock, figure > .lock, .bs-photo .lock, .tile.ph .lk, .ph .lk';
  var KEY = 'bm-logo-overlay';
  window.BM_LOGO_OVERLAY = OVERLAY;

  function run() {
    if (!document.querySelector(OVERLAY)) return;
    var css = document.createElement('style');
    css.textContent =
      'html.bm-nologo :is(' + OVERLAY + '){visibility:hidden!important}' +
      '.bm-logo{position:fixed;right:max(16px,env(safe-area-inset-right));bottom:max(16px,env(safe-area-inset-bottom));z-index:2147483001;' +
      'display:inline-flex;align-items:center;gap:8px;height:36px;padding:0 14px;border:0;border-radius:999px;background:#141414;color:#F3F3F3;' +
      'font:400 12px/1 "BM Mono",ui-monospace,Menlo,monospace;letter-spacing:.04em;text-transform:uppercase;cursor:pointer}' +
      '.bm-logo b{font-weight:400;background:#FED869;color:#111;border-radius:99px;padding:4px 8px}' +
      '.bm-logo[aria-pressed="false"] b{background:#E3E3E7}' +
      '.bm-logo:focus-visible{outline:2px solid #3F57D8;outline-offset:2px}' +
      '@media (max-width:1100px){.bm-logo{bottom:calc(max(12px,env(safe-area-inset-bottom)) + 52px)}}' +
      '@media print{.bm-logo{display:none!important}}';
    document.head.appendChild(css);
    var on = true;
    try { on = localStorage.getItem(KEY) !== 'off'; } catch (e) {}
    var b = document.createElement('button');
    b.type = 'button';
    b.className = 'bm-logo';
    b.setAttribute('aria-label', 'Mostrar el logo sobre las fotos');
    var set = function (v) {
      on = v;
      document.documentElement.classList.toggle('bm-nologo', !on);
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.innerHTML = '';
      b.appendChild(document.createTextNode('Logo'));
      var s = document.createElement('b'); s.textContent = on ? 'sí' : 'no'; b.appendChild(s);
    };
    b.addEventListener('click', function () {
      set(!on);
      try { localStorage.setItem(KEY, on ? 'on' : 'off'); } catch (e) {}
    });
    set(on);
    document.body.appendChild(b);
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', run); else run();
  // the hub fills its galleries from JS: check once more after that
  window.addEventListener('load', function () { if (!document.querySelector('.bm-logo')) run(); });
})();
