// Cositas Lindas page check: clipped words, text overflowing its box, footer overlaps, blocks under the header.
(function () {
  var out = { clipped: [], overflow: [], footer: [], hero: null, scrollW: document.documentElement.scrollWidth, vw: innerWidth };
  var lbl = function (e) { return e.tagName.toLowerCase() + (e.className && typeof e.className === 'string' ? '.' + e.className.split(' ')[0] : '') + ' "' + (e.textContent || '').trim().slice(0, 30) + '"'; };
  document.querySelectorAll('h1,h2,h3,h4,b,.btn,a,p,span,small').forEach(function (e) {
    if (!e.offsetParent || !e.textContent.trim()) return;
    var r = e.getBoundingClientRect(); if (!r.width) return;
    // clipped by an ancestor with overflow hidden
    var p = e.parentElement;
    while (p && p !== document.body) {
      var cs = getComputedStyle(p);
      if (cs.overflow !== 'visible' && cs.overflowX !== 'visible' && !/ann|words|track|mnav/.test(p.className)) {
        var q = p.getBoundingClientRect();
        if (r.left < q.left - 1 || r.right > q.right + 1) { out.clipped.push(lbl(e) + ' in ' + lbl(p)); }
        break;
      }
      p = p.parentElement;
    }
    if (e.scrollWidth > e.clientWidth + 2 && getComputedStyle(e).display === 'block' && !/ann|words/.test(e.closest('[class]').className)) out.overflow.push(lbl(e));
  });
  var ft = document.querySelector('.ft');
  if (ft) {
    var kids = Array.from(ft.children).map(function (k) { return k.getBoundingClientRect(); });
    var lg = ft.querySelector('.lgb'); if (lg) {
      var lr = lg.getBoundingClientRect(), col = ft.children[0].getBoundingClientRect();
      if (lr.right > col.right + 1) out.footer.push('logo wider than its column: ' + Math.round(lr.right - col.right) + 'px');
    }
  }
  var hd = document.querySelector('.hd'), hero = document.querySelector('.hero .pn');
  if (hd && hero && scrollY < 5) { out.hero = { headerBottom: Math.round(hd.getBoundingClientRect().bottom), blockTop: Math.round(hero.getBoundingClientRect().top), blockBottom: Math.round(hero.getBoundingClientRect().bottom), vh: innerHeight }; }
  return out;
})();
