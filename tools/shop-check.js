// Brand Machine shop check: the owner's shop rules as measurements. Works on any brand's shop page.
// Run in the page (browser pane), at 1500 px wide and again at 390 and 375:
//   eval(await (await fetch('/tools/shop-check.js?'+Date.now())).text())
// Returns { issues: [...], info: {...} }. Every issue is a rule the owner has had to repeat; fix them all before delivering.
// It expects the shared shop markup: .ann (announcement strip), .hd (header) with .cart and .burger, main > section,
// .fbuy (floating buy pill), .wa (WhatsApp), .mnav (phone menu), .ft (footer). Missing parts are skipped, not failed.
(function () {
  var I = [], info = { vw: innerWidth, vh: innerHeight };
  var $ = function (s, r) { return (r || document).querySelector(s); }, $$ = function (s, r) { return Array.from((r || document).querySelectorAll(s)); };
  var R = function (e) { return e.getBoundingClientRect(); };
  var lbl = function (e) { return e.tagName.toLowerCase() + (typeof e.className === 'string' && e.className ? '.' + e.className.split(' ')[0] : '') + ' "' + (e.textContent || '').trim().replace(/\s+/g, ' ').slice(0, 28) + '"'; };
  var phone = innerWidth <= 900;
  var bg = function (e) { var c = getComputedStyle(e).backgroundColor; return /rgba\(0, 0, 0, 0\)|transparent/.test(c) ? null : c; };

  // 1. no sideways scroll, no clipped words, no text spilling out of its box
  if (document.documentElement.scrollWidth > innerWidth + 1) I.push('page scrolls sideways: ' + document.documentElement.scrollWidth + ' > ' + innerWidth);
  $$('h1,h2,h3,h4,b,.btn,a,p,span,small,li').forEach(function (e) {
    if (!e.offsetParent || !e.textContent.trim()) return;
    var r = R(e); if (!r.width) return;
    for (var p = e.parentElement; p && p !== document.body; p = p.parentElement) {
      var cs = getComputedStyle(p);
      if (cs.overflowX !== 'visible') {
        if (/ann|words|track|mnav|marq|strip|gal|th\b/.test(p.className)) break;
        if (cs.overflowX === 'auto' || cs.overflowX === 'scroll') break; // a row you swipe (products, slider): its cards are meant to run off the side
        var q = R(p); if (r.left < q.left - 1 || r.right > q.right + 1) I.push('word cut by its box: ' + lbl(e) + ' in ' + lbl(p));
        break;
      }
    }
  });

  // 2. sections: same air above and below the content (coloured sections), neighbours never the same colour
  var secs = $$('main > section');
  var hold = document.createElement('style'); hold.textContent = 'main *{transform:none!important;transition:none!important}'; document.head.appendChild(hold);
  secs.forEach(function (s, k) {
    var c = bg(s), r = R(s); if (!c || r.height < 120) return;
    var mn = 1e9, mx = -1e9, last = null;
    $$('*', s).forEach(function (e) { var cs = getComputedStyle(e); if (cs.position === 'absolute' || cs.position === 'fixed') return; var q = R(e); if (q.height < 1 || q.width < 1) return; mn = Math.min(mn, q.top); if (q.bottom >= mx) { mx = q.bottom; last = e; } });
    var top = mn - r.top, bot = r.bottom - mx;
    // a photo or video that closes a section sits as far from the bottom as from the sides
    var media = last && (last.closest('video,img,picture,figure,[class*=endv]') || (/^(VIDEO|IMG)$/.test(last.tagName) && last));
    if (media && R(media).width < r.width * .7) media = null; // only a full-width closing photo/video follows the side margin
    if (media) { var side = R(media).left - r.left; if (side > 0 && side < r.width / 3 && Math.abs(bot - side) > 4) I.push('section ' + (s.id || s.className.split(' ')[0] || k) + ': closing photo/video has ' + Math.round(bot) + 'px under it but ' + Math.round(side) + 'px on the sides (should match)'); }
    else if (Math.abs(top - bot) > 16) I.push('section ' + (s.id || s.className.split(' ')[0] || k) + ': air above ' + Math.round(top) + 'px vs below ' + Math.round(bot) + 'px (should match)');
    var n = secs[k + 1]; if (n && bg(n) === c) I.push('neighbouring sections share a background: ' + (s.id || s.className) + ' / ' + (n.id || n.className));
  });
  hold.remove();

  // 3. header: buttons the same height; on phones the same gap above, between and below the buttons; cart count centred
  var hd = $('.hd'), cart = $('.cart'), bur = $('.burger'), ann = $('.ann');
  if (cart && bur && getComputedStyle(bur).display !== 'none') {
    var c = R(cart), b = R(bur);
    if (Math.abs(c.height - b.height) > 1) I.push('cart (' + c.height + 'px) and burger (' + b.height + 'px) are not the same height');
    if (phone && scrollY < 5 && ann && !hd.classList.contains('pill') && $('main > section.hero')) {
      var first = $('main > section'), tops = first ? $$('.fx,.pn,img,video,.main,.card', first).map(function (e) { return R(e).top; }).filter(function (v) { return v > c.bottom - 2; }) : [];
      var above = c.top - R(ann).bottom, between = b.left - c.right, below = tops.length ? Math.min.apply(null, tops) - c.bottom : null;
      info.header = { above: Math.round(above), between: Math.round(between), below: below === null ? null : Math.round(below) };
      if (Math.abs(above - between) > 3 || (below !== null && Math.abs(below - between) > 3)) I.push('header air on phones is uneven: above ' + Math.round(above) + ', between ' + Math.round(between) + ', below ' + Math.round(below));
    }
  }
  var n0 = cart && cart.querySelector('b');
  if (n0) { var rg = document.createRange(); rg.selectNodeContents(n0); var g = rg.getBoundingClientRect(), o = R(n0); if (Math.abs((g.top + g.bottom) / 2 - (o.top + o.bottom) / 2) > 1.5) I.push('cart count is not centred in its circle'); }
  if (hd) { var lg = $('.lg, .logo', hd); if (lg && cart && R(lg).right > R(cart).left - 6) I.push('logo runs into the cart button'); }

  // 4. floating buy pill: inside the screen, not on top of WhatsApp, nothing spilling out.
  //    Phones: always there (not on the cart page). Desktop (>900): hidden while the price is on screen, shown once
  //    you scroll past it (owner, 2026-12-02). The light 1px stroke is wanted (owner, 2026-12-02).
  var fbuy = $('.fbuy'), wa = $('.wa');
  // the floating buy pill belongs to product pages only: the home shows every product (owner, 2026-12-02)
  if (fbuy && $('.shop') && !$('.buy')) I.push('the home has a floating buy pill (only product pages carry one)');
  if (fbuy) {
    var onCart = !!$('.cartp');
    var pr = $('.hero .hp') || $('.buy .price');
    var prShown = pr && R(pr).bottom > 90 && R(pr).top < innerHeight;
    if (!onCart && phone && !fbuy.classList.contains('on')) I.push('buy pill is not showing on the phone (it should always be visible)');
    if (!onCart && !phone && pr) {
      if (prShown && fbuy.classList.contains('on')) I.push('desktop buy pill shows while the price is still on screen');
      if (R(pr).bottom < 90 && !fbuy.classList.contains('on')) I.push('desktop buy pill is hidden although you scrolled past the price');
    }
    var forced = !onCart && !fbuy.classList.contains('on');
    if (forced) { fbuy.style.transition = 'none'; fbuy.classList.add('on'); }
    var f = R(fbuy);
    if (fbuy.classList.contains('on')) {
      if (f.left < 0 || f.right > innerWidth || f.bottom > innerHeight) I.push('buy pill leaves the screen');
      if (wa) { var w = R(wa); if (f.right > w.left - 4 && f.bottom > w.top) I.push('buy pill touches the WhatsApp button'); }
      if (fbuy.scrollWidth > fbuy.clientWidth + 1) I.push('buy pill content does not fit (hide the extra chip at this width)');
      // desktop: centred at the bottom, with the instalments and the transfer price inside
      if (innerWidth >= 1100) {
        if (Math.abs((f.left + f.right) / 2 - innerWidth / 2) > 4) I.push('buy pill is not centred at the bottom on desktop');
        if (!/cuotas/i.test(fbuy.textContent) || !/transferencia/i.test(fbuy.textContent)) I.push('buy pill on desktop should also show the instalments and the transfer price');
      }
    }
    if (forced) { fbuy.classList.remove('on'); fbuy.style.transition = ''; }
  }

  // 5. Brand Machine tab: dark, on the vertical middle of the left edge, normal size
  var tab = $('.bm-tab');
  if (tab && !tab.hidden) {
    var t = R(tab), mid = (t.top + t.bottom) / 2;
    if (Math.abs(mid - innerHeight / 2) > innerHeight * .08) I.push('Brand Machine tab is not on the vertical middle');
    if (t.width < 18) I.push('Brand Machine tab was shrunk (' + Math.round(t.width) + 'px wide); keep its normal size');
  }

  // 6. stylesheet rules: buttons never lift on hover; the phone menu animates (burger -> X, links one after the other)
  var lift = [], xRule = false;
  Array.from(document.styleSheets).forEach(function (sh) {
    var rules; try { rules = sh.cssRules; } catch (e) { return; }
    var walk = function (rs) { Array.from(rs || []).forEach(function (r) {
      if (r.cssRules) walk(r.cssRules);
      if (!r.selectorText) return;
      if (/:hover/.test(r.selectorText) && /btn|button|cart|fc|buy|cta/.test(r.selectorText) && /translate(Y|3d)?\(\s*-|translateY\(-/.test(r.style.transform || '')) lift.push(r.selectorText);
      if (/burger\[aria-expanded/.test(r.selectorText)) xRule = true;
    }); };
    walk(rules);
  });
  if (lift.length) I.push('buttons move up on hover (change colour instead): ' + lift.join(', '));
  var mnav = $('.mnav');
  if (mnav && bur) {
    if (!xRule) I.push('burger does not turn into an X when the menu opens');
    var items = $$(':scope > a', mnav);
    if (items.length && !items.every(function (a) { return a.style.getPropertyValue('--i'); })) I.push('menu links do not come in one after the other (missing --i stagger)');
    if (!/instagram/i.test(mnav.innerHTML)) I.push('phone menu has no Instagram link');
    if (!/contacto/i.test(mnav.textContent)) I.push('phone menu has no Contacto link');
  }

  // 7. strips never show a gap; no pure white text on dark buttons; footer logo inside its column
  $$('.ann > div, .marq > div, .strip > div').forEach(function (d) { if (d.scrollWidth < innerWidth * 2) I.push('scrolling strip is shorter than two screens: it will show a gap'); });
  $$('.btn').forEach(function (b) { if (b.offsetParent && getComputedStyle(b).color === 'rgb(255, 255, 255)') I.push('pure white text on ' + lbl(b) + ' (use the cream)'); });
  var ft = $('.ft'), lgb = ft && $('.lgb', ft);
  if (lgb) { var col = ft.children[0]; if (R(lgb).right > R(col).right + 1) I.push('footer logo is wider than its column'); }

  // 8. social proof toasts carry a face
  var to = $('.toast i'); if (to && !/url\(/.test(to.getAttribute('style') || '')) I.push('purchase toast has no face photo');

  return { issues: I, info: info };
})();
