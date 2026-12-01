/* Balance check for INU pieces (.art). Paste/eval in the browser on any page; returns a list of problems.
   Checks, per piece:
   - edge: a big title, lockup, button or line runs outside the piece or closer than 4% of its width to an edge
   - split: the two words of a split title are not the same size, or not on the same line
   - centre: in a web hero (16:9) the big title is not on the vertical centre (45-55% of the height)
   - crowd: two text blocks overlap each other
   Faces can't be measured here: check them by eye on a screenshot. */
(function () {
  var out = [];
  function box(e) {  // the ink of the text, not the width of its block
    if (e.matches('[data-fit]')) { var rg = document.createRange(); rg.selectNodeContents(e); return rg.getBoundingClientRect(); }
    return e.getBoundingClientRect();
  }
  document.querySelectorAll('.art').forEach(function (art, i) {
    var a = art.getBoundingClientRect();
    if (!a.width || !a.height) return;
    var m = a.width * 0.04;
    var name = (art.getAttribute('aria-label') || '').slice(0, 40) || ('#' + i);
    var texts = Array.prototype.slice.call(art.querySelectorAll('[data-fit], .lk, .cta'))
      .filter(function (e) { return !e.closest('.wall') && !e.closest('.rep') && e.getBoundingClientRect().width; });
    texts.forEach(function (e) {
      var r = box(e);
      if (r.left < a.left + m - 1 || r.right > a.right - m + 1)
        out.push([name, 'edge', (e.textContent || 'lockup').trim().slice(0, 24)]);
    });
    var u = art.querySelector('[data-uniform]');
    var fits = u ? Array.prototype.slice.call(u.querySelectorAll('[data-fit]')) : [];
    if (art.classList.contains('r169') && fits.length && !u.hasAttribute('data-stack')) {
      var top = Math.min.apply(null, fits.map(function (e) { return box(e).top; }));
      var bot = Math.max.apply(null, fits.map(function (e) { return box(e).bottom; }));
      var c = ((top + bot) / 2 - a.top) / a.height;
      if (c < 0.45 || c > 0.55) out.push([name, 'centre', (c * 100).toFixed(0) + '% of height']);
      var stacked = !!u.querySelector('[style*="translateY(-50%)"] > div');
      if (fits.length === 2 && !stacked) {
        var r1 = box(fits[0]), r2 = box(fits[1]);
        if (Math.abs(parseFloat(getComputedStyle(fits[0]).fontSize) - parseFloat(getComputedStyle(fits[1]).fontSize)) > 0.5)
          out.push([name, 'split', 'sizes differ']);
        if (Math.abs(r1.top - r2.top) > 2 && Math.abs(r1.left - r2.left) > 20) out.push([name, 'split', 'not on one line']);
      }
    }
    for (var x = 0; x < texts.length; x++) for (var y = x + 1; y < texts.length; y++) {
      var p = box(texts[x]), q = box(texts[y]);
      if (texts[x].contains(texts[y]) || texts[y].contains(texts[x])) continue;
      var ux = texts[x].closest('[data-uniform]');
      if (ux && ux === texts[y].closest('[data-uniform]')) continue;  // lines of one title touch on purpose
      // font boxes are taller than the ink: ignore vertical overlaps smaller than a quarter of the shorter box
      var ov = Math.min(p.bottom, q.bottom) - Math.max(p.top, q.top);
      if (p.left < q.right - 2 && q.left < p.right - 2 && ov > 0.25 * Math.min(p.height, q.height))
        out.push([name, 'crowd', (texts[x].textContent || 'lockup').trim().slice(0, 14) + ' / ' + (texts[y].textContent || 'lockup').trim().slice(0, 14)]);
    }
  });
  return out;
})();
