/* Brand Machine · shared navigation for every sub-page.

   ONE LINE PER PAGE, anywhere in <head> or before </body>. Only the "../" depth changes:

     <script src="../hub/nav.js" defer></script>            pages in tools/ and company/
     <script src="../../hub/nav.js" defer></script>         pages in brands/inu-by-ikon/ and brands/asado-kit/
     <script src="../../../hub/nav.js" defer></script>      pages in brands/inu-by-ikon/store/

   Nothing else to add: the script finds the site root from its own src, then loads
   hub/nav.css and hub/site.js (the site map written by hub/build_hub_data.py) by itself.

   What it adds: a small floating glass pill with
     ← Brand Machine      back to the hub (also a fixed button top-left when the page has no top bar)
     [● INU by ikon ▾]    the brand selector (each brand in its colour, from BRANDS in hub/build_sections.py)
     Marca · Campañas · …  the theme menus of the chosen brand only
     ‹ 3/8 ›              previous / next stop on the presentation route
   Pages that do not exist yet are listed as "en construcción" and are not links.

   Placement: top-centre, or bottom-centre when the page already has its own sticky or
   fixed bar at the top, so it never sits on a page's own menu. Force a side with
   data-pos="top" or data-pos="bottom" on the script tag; data-min="1" starts the bar tucked away (shop sites).
   Keyboard: Tab to reach it, Enter/Space opens a group, arrow keys move inside it, Esc closes.
   It is hidden in print, and does not render inside an iframe (the hub's live previews).
   On pages that overlay the INU lockup on photos it also loads hub/logo-toggle.js. */
(function () {
  'use strict';
  if (window.__bmNav) return;
  window.__bmNav = true;
  try { if (window.self !== window.top) return; } catch (e) { return; }
  if (/[?&]shot=1/.test(location.search)) return;   // clean captures for the hub thumbnails

  var me = document.currentScript || (function () {
    var s = document.querySelectorAll('script[src*="hub/nav.js"]');
    return s[s.length - 1];
  })();
  if (!me) return;
  var ROOT = new URL('../', me.src).href;            // site root, wherever the site is served from
  var forced = me.getAttribute('data-pos');

  var el = function (tag, cls, text) {
    var n = document.createElement(tag);
    if (cls) n.className = cls;
    if (text != null) n.textContent = text;
    return n;
  };
  var load = function (tag, attrs, done) {
    var n = document.createElement(tag);
    Object.keys(attrs).forEach(function (k) { n[k] = attrs[k]; });
    if (done) { n.onload = done; n.onerror = done; }
    document.head.appendChild(n);
  };

  load('link', { rel: 'stylesheet', href: ROOT + 'hub/nav.css?v=9' });
  if (window.HUB_SITE) ready(build); else load('script', { src: ROOT + 'hub/site.js' }, function () { ready(build); });

  function ready(fn) {
    if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', fn); else fn();
  }

  // path of this page from the site root, "index.html" added to folders
  function here() {
    var rootPath = new URL(ROOT).pathname;
    var p = decodeURIComponent(location.pathname);
    if (p.indexOf(rootPath) === 0) p = p.slice(rootPath.length);
    if (p === '' || /\/$/.test(p)) p += 'index.html';
    return p;
  }

  // Does the page already keep a bar of its own at the top (sticky or fixed)?
  function hasTopBar() {
    var all = document.body.getElementsByTagName('*');
    var vw = window.innerWidth, n = Math.min(all.length, 6000);
    for (var i = 0; i < n; i++) {
      var e = all[i];
      if (e.closest && e.closest('.bm-nav')) continue;
      var cs = getComputedStyle(e);
      if (cs.position !== 'sticky' && cs.position !== 'fixed') continue;
      if (cs.display === 'none' || cs.visibility === 'hidden') continue;
      var top = parseFloat(cs.top);
      if (isNaN(top) || top > 40) continue;                       // pinned to the bottom, or not at the top edge
      var r = e.getBoundingClientRect();
      if (r.width < vw * 0.5 || r.height < 8 || r.height > window.innerHeight * 0.45) continue;
      if (cs.position === 'fixed' && r.top > 60) continue;
      return true;
    }
    return false;
  }

  function build() {
    var SITE = window.HUB_SITE;
    if (!SITE || !document.body) return;
    var path = here();
    var pages = SITE.pages || [], journey = SITE.journey || [];
    var current = null;
    pages.forEach(function (p) { if (!current && p.href.split('#')[0] === path && path !== 'index.html') current = p; });
    var stop = current ? current.stop : 0;
    journey.forEach(function (s) { if (s.href.split('#')[0] === path && path !== 'index.html') stop = s.n; });

    var nav = el('nav', 'bm-nav');
    nav.setAttribute('aria-label', 'Brand Machine');
    var bar = el('div', 'bm-bar');
    nav.appendChild(bar);

    var home = el('a', 'bm-home');
    home.href = ROOT + 'index.html';
    home.appendChild(el('span', 'bm-arrow', '←'));
    home.appendChild(el('span', 'bm-word', 'Brand Machine'));
    home.setAttribute('aria-label', 'Volver al hub Brand Machine');
    bar.appendChild(home);

    // brand first (owner 2026-12-02): a coloured brand selector, then only that brand's theme menus.
    // The brand is the one of the page you are on; elsewhere the last one picked (remembered in this browser).
    var brands = SITE.brands || [], brandOf = {};
    (SITE.groups || []).forEach(function (g) { brandOf[g.id] = g.brand; });
    var byId = function (id) { for (var k = 0; k < brands.length; k++) if (brands[k].id === id) return brands[k]; return null; };
    var brand = current ? byId(brandOf[current.group]) : null;
    if (!brand && /^brands\/cositas-lindas-co\//.test(path)) brand = byId('cositas');
    if (!brand && /^brands\/inu-by-ikon\//.test(path)) brand = byId('inu');
    if (!brand) { try { brand = byId(localStorage.getItem('bmBrand')); } catch (e) {} }
    if (!brand) brand = brands[0] || null;
    var paint = function (n, b) { if (b) { n.style.setProperty('--bmc', b.color); n.style.setProperty('--bmi', b.ink); } };

    var groups = el('div', 'bm-groups');
    var openBtn = null;
    var close = function (focus) {
      if (!openBtn) return;
      openBtn.setAttribute('aria-expanded', 'false');
      document.getElementById(openBtn.getAttribute('aria-controls')).hidden = true;
      if (focus) openBtn.focus();
      openBtn = null;
      nav.classList.remove('bm-open');
    };
    var open = function (btn) {
      if (openBtn === btn) { close(); return; }
      close();
      openBtn = btn;
      btn.setAttribute('aria-expanded', 'true');
      document.getElementById(btn.getAttribute('aria-controls')).hidden = false;
      nav.classList.add('bm-open');
    };
    var list = function (g, into) {
      pages.filter(function (p) { return p.group === g.id && p.menu !== false; }).forEach(function (p) {
        var a;
        if (p.exists) { a = el('a', 'bm-item', p.label); a.href = ROOT + p.href; }
        else { a = el('span', 'bm-item bm-wait', p.label); a.appendChild(el('em', null, 'en construcción')); }
        if (current && p.id === current.id) { a.classList.add('bm-here'); a.setAttribute('aria-current', 'page'); }
        into.appendChild(a);
      });
    };
    var brandGroups = function () {
      return (SITE.groups || []).filter(function (g) { return !brand || !g.brand || g.brand === brand.id; });
    };

    // the selector: a coloured button with the brand's name; its list has every brand, each in its colour
    var bwrap = el('div', 'bm-g bm-bsel');
    var bb = el('button', 'bm-btn bm-brand');
    bb.type = 'button'; bb.setAttribute('aria-expanded', 'false'); bb.setAttribute('aria-controls', 'bm-pop-brand');
    bb.setAttribute('aria-label', 'Elegir marca');
    var bpop = el('div', 'bm-pop bm-bpop'); bpop.id = 'bm-pop-brand'; bpop.hidden = true;
    bpop.appendChild(el('span', 'bm-head', 'Elegir marca'));
    var brandRow = el('div', 'bm-brands');                // the same choice inside the phone panel
    var pick = function (b) {
      brand = b;
      try { localStorage.setItem('bmBrand', b.id); } catch (e) {}
      close(); render();
    };
    brands.forEach(function (b) {
      var it = el('button', 'bm-item bm-bitem');
      it.type = 'button'; paint(it, b);
      it.appendChild(el('i', 'bm-dot'));
      var t = el('span', null); t.appendChild(el('b', null, b.label)); t.appendChild(el('small', null, b.line)); it.appendChild(t);
      it.addEventListener('click', function () { pick(b); });
      bpop.appendChild(it);
      var chip = el('button', 'bm-chip', b.short);
      chip.type = 'button'; paint(chip, b);
      chip.insertBefore(el('i', 'bm-dot'), chip.firstChild);
      chip.addEventListener('click', function (e) { e.stopPropagation(); pick(b); open(mb); });
      brandRow.appendChild(chip);
    });
    bb.addEventListener('click', function () { open(bb); });
    bwrap.appendChild(bb); bwrap.appendChild(bpop);
    if (brands.length) bar.appendChild(bwrap);
    bar.appendChild(groups);

    // one "Menú" button for narrow screens: the brands on top, then every group of the chosen brand in one panel
    var mwrap = el('div', 'bm-g bm-all');
    var mb = el('button', 'bm-btn', 'Menú');
    mb.type = 'button'; mb.setAttribute('aria-expanded', 'false'); mb.setAttribute('aria-controls', 'bm-pop-all');
    var mpop = el('div', 'bm-pop'); mpop.id = 'bm-pop-all'; mpop.hidden = true;
    mb.addEventListener('click', function () { open(mb); });
    mwrap.appendChild(mb); mwrap.appendChild(mpop);
    bar.appendChild(mwrap);

    function render() {
      bb.textContent = '';
      bb.appendChild(el('i', 'bm-dot'));
      bb.appendChild(el('span', 'bm-bname', brand ? brand.label : 'Marca'));
      bb.appendChild(el('span', 'bm-caret', '▾'));
      paint(bb, brand); paint(mb, brand); mb.classList.add('bm-mbrand');
      Array.prototype.forEach.call(bpop.querySelectorAll('.bm-bitem'), function (it, k) {
        var on = brand && brands[k].id === brand.id; it.classList.toggle('bm-here', !!on);
        if (on) it.setAttribute('aria-current', 'true'); else it.removeAttribute('aria-current');
      });
      Array.prototype.forEach.call(brandRow.children, function (c, k) { c.classList.toggle('bm-on', !!(brand && brands[k].id === brand.id)); });
      groups.textContent = '';
      brandGroups().forEach(function (g, i) {
        var wrap = el('div', 'bm-g');
        var b = el('button', 'bm-btn', g.label);
        b.type = 'button';
        b.setAttribute('aria-expanded', 'false');
        b.setAttribute('aria-controls', 'bm-pop-' + i);
        if (current && current.group === g.id) b.classList.add('bm-here');
        paint(b, brand);
        var pop = el('div', 'bm-pop');
        pop.id = 'bm-pop-' + i; pop.hidden = true;
        list(g, pop);
        b.addEventListener('click', function () { open(b); });
        wrap.appendChild(b); wrap.appendChild(pop);
        groups.appendChild(wrap);
      });
      mpop.textContent = '';
      if (brands.length) { mpop.appendChild(el('span', 'bm-head', 'Marca')); mpop.appendChild(brandRow); }
      brandGroups().forEach(function (g) {
        mpop.appendChild(el('span', 'bm-head', g.label));
        list(g, mpop);
      });
    }
    render();

    // previous / next on the presentation route
    if (journey.length) {
      var step = el('div', 'bm-step');
      var go = function (n, label, sign) {
        var s = null;
        for (var k = n; k >= 1 && k <= journey.length; k += sign) { if (journey[k - 1].exists) { s = journey[k - 1]; break; } }
        var a = el(s ? 'a' : 'span', 'bm-pn' + (s ? '' : ' bm-off'), sign < 0 ? '‹' : '›');
        if (s) { a.href = ROOT + s.href; a.title = label + ': ' + s.n + ' · ' + s.title; a.setAttribute('aria-label', label + ': parada ' + s.n + ', ' + s.title); }
        else a.setAttribute('aria-hidden', 'true');
        return a;
      };
      var at = stop || 1;
      step.appendChild(go(at - 1, 'Anterior', -1));
      var lab = el('span', 'bm-at', (stop ? stop : '·') + '/' + journey.length);
      lab.title = stop ? 'Parada ' + stop + ' del recorrido: ' + journey[stop - 1].title : 'Recorrido para presentar';
      step.appendChild(lab);
      step.appendChild(go(stop ? at + 1 : 1, 'Siguiente', 1));
      bar.appendChild(step);
    }

    var bottom = forced ? forced === 'bottom' : hasTopBar();
    nav.classList.add(bottom ? 'bm-bottom' : 'bm-top');
    document.body.appendChild(nav);

    // the whole pill can be tucked into a small tab on the left edge, to see the page clean; remembered in this browser
    var hideBtn = el('button', 'bm-pn bm-hidebtn', '×');
    hideBtn.type = 'button'; hideBtn.title = 'Esconder'; hideBtn.setAttribute('aria-label', 'Esconder el menú Brand Machine');
    bar.appendChild(hideBtn);
    var tab = el('button', 'bm-tab', 'Brand Machine');
    tab.type = 'button'; tab.setAttribute('aria-label', 'Mostrar el menú Brand Machine');
    document.body.appendChild(tab);
    var isWeb = me.getAttribute('data-min') === '1' || /\/(web-animada-|web-tienda|web-producto-|web-carrito|web-ayuda)|\/store(-v\d)?\//.test(location.pathname);  // the shop sites
    var KEY = isWeb ? 'bmMinWeb' : 'bmMin';
    var setMin = function (m) {
      nav.classList.toggle('bm-min', m); tab.hidden = !m; document.body.classList.toggle('bm-hidden', m);
      try { localStorage.setItem(KEY, m ? '1' : '0'); } catch (e) {}
    };
    hideBtn.addEventListener('click', function () { close(); setMin(true); });
    tab.addEventListener('click', function () { setMin(false); });
    // on the shop sites the bar starts tucked away so the site can be seen whole; elsewhere it starts open
    var wasMin = isWeb; try { var st = localStorage.getItem(KEY); if (st === '1') wasMin = true; else if (st === '0') wasMin = false; } catch (e) {}
    setMin(wasMin);

    // the way back, unmissable: a fixed "← Brand Machine" at the top-left when the page has no
    // bar of its own up there; otherwise the pill's own button gets bigger.
    if (bottom) nav.classList.add('bm-big');
    else if (me.getAttribute('data-min') !== '1') {   // pages that start tucked away keep only the side tab (owner, 2026-12-07)
      var back = el('a', 'bm-back');
      back.href = ROOT + 'index.html';
      back.appendChild(el('span', 'bm-arrow', '←'));
      back.appendChild(el('span', null, 'Brand Machine'));
      back.setAttribute('aria-label', 'Volver al hub Brand Machine');
      document.body.appendChild(back);
      var seen = function () { back.classList.toggle('bm-hide', window.scrollY < 160); };
      window.addEventListener('scroll', seen, { passive: true }); seen();
    }

    // "Logo: sí / no" on pages that put the lockup over photos
    if (document.querySelector('[data-logo-overlay], .tile .lock, figure > .lock, .bs-photo .lock, .tile.ph .lk, .ph .lk')) { load('script', { src: ROOT + 'hub/logo-toggle.js' }); load('script', { src: ROOT + 'hub/logo-contrast.js' }); }
    if (document.querySelector('.lock .ik, .lk .ik, .lock u, [data-ikon]')) load('script', { src: ROOT + 'hub/ikon-inline.js' });

    // keyboard and outside clicks
    nav.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { if (openBtn) { e.preventDefault(); close(true); } return; }
      if (!openBtn || (e.key !== 'ArrowDown' && e.key !== 'ArrowUp')) return;
      var pop = document.getElementById(openBtn.getAttribute('aria-controls'));
      var items = Array.prototype.slice.call(pop.querySelectorAll('a, button'));
      if (!items.length) return;
      e.preventDefault();
      var i = items.indexOf(document.activeElement);
      i = e.key === 'ArrowDown' ? (i + 1) % items.length : (i <= 0 ? items.length - 1 : i - 1);
      items[i].focus();
    });
    document.addEventListener('click', function (e) { if (openBtn && !nav.contains(e.target)) close(); });
    nav.addEventListener('focusout', function (e) { if (openBtn && e.relatedTarget && !nav.contains(e.relatedTarget)) close(); });
  }
})();
