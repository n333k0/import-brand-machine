/* Clip check: finds text that a clipping box cuts.
   Paste into the console (or run through a browser tool) once the reveals have settled,
   at desktop and at 375 px wide. Returns a list of problems; an empty list means no cut text.

   For every visible text node it measures each line box (Range.getClientRects) and compares it
   with every ancestor that clips: overflow other than visible, or a clip-path inset.
   It also flags text wider than its plate and digit rolls that have not landed. */
(() => {
  const TOL = 0.75; // px
  const out = [];
  const clipBoxes = el => {
    const boxes = [];
    for (let a = el.parentElement; a && a !== document.body; a = a.parentElement) {
      const cs = getComputedStyle(a);
      const ox = cs.overflowX !== 'visible', oy = cs.overflowY !== 'visible';
      if (ox || oy) boxes.push({ a, r: a.getBoundingClientRect(), ox, oy, why: `overflow ${cs.overflowX}/${cs.overflowY}` });
      // an inset with negative values reaches outside the box; only a plain inset() can cut text
      if (cs.clipPath && cs.clipPath.startsWith('inset') && !cs.clipPath.includes('-')) boxes.push({ a, r: a.getBoundingClientRect(), ox: true, oy: true, why: `clip-path ${cs.clipPath}` });
      if (a.classList.contains('plate')) break;
    }
    return boxes;
  };
  const name = el => el.id ? '#' + el.id : el.tagName.toLowerCase() + (el.className && typeof el.className === 'string' ? '.' + el.className.trim().split(/\s+/).join('.') : '');
  const walker = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
    acceptNode: n => n.textContent.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT });
  for (let n; (n = walker.nextNode());) {
    const el = n.parentElement;
    if (!el || el.closest('script,style,[aria-hidden="true"] .strip,.pre,.index:not(.open)')) continue;
    const cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const range = document.createRange(); range.selectNodeContents(n);
    const rects = [...range.getClientRects()].filter(r => r.width > 0 && r.height > 0);
    if (!rects.length) continue;
    for (const { a, r: c, ox, oy, why } of clipBoxes(el)) {
      // only care about boxes that are on screen
      if (c.bottom < 0 || c.top > innerHeight) continue;
      for (const r of rects) {
        const cutX = ox && (r.left < c.left - TOL || r.right > c.right + TOL);
        const cutY = oy && (r.top < c.top - TOL || r.bottom > c.bottom + TOL);
        if ((cutX || cutY) && !(r.right < c.left || r.left > c.right || r.bottom < c.top || r.top > c.bottom)) {
          out.push({ text: n.textContent.trim().slice(0, 40), in: name(el), clippedBy: name(a), why,
            side: [cutX && 'x', cutY && 'y'].filter(Boolean).join(''),
            over: Math.round(Math.max(c.left - r.left, r.right - c.right, c.top - r.top, r.bottom - c.bottom) * 10) / 10 });
          break;
        }
      }
    }
  }
  // text that spills out of its own box sideways (it may collide with the next column)
  document.querySelectorAll('.plate p, .plate h2, .plate h3, .plate h4, .plate li').forEach(el => {
    if (el.scrollWidth > el.clientWidth + 2 && getComputedStyle(el).overflowX === 'visible' && el.clientWidth > 0)
      out.push({ text: el.textContent.trim().slice(0, 40), in: name(el), why: `wider than its box by ${el.scrollWidth - el.clientWidth}px` });
  });
  // digit rolls must land on the digit they spell
  document.querySelectorAll('.roll').forEach(el => {
    const shown = [...el.children].map(ch => {
      if (!ch.classList.contains('dg')) return ch.textContent.replace(/ /g, ' ');
      const d = ch.getBoundingClientRect(); const mid = d.top + d.height / 2;
      const hit = [...ch.querySelectorAll('.strip>span')].find(s => { const b = s.getBoundingClientRect(); return b.top <= mid && b.bottom >= mid; });
      return hit ? hit.textContent : '?';
    }).join('');
    const want = (el.getAttribute('aria-label') || '').replace(/ /g, ' ');
    const d0 = el.querySelector('.strip>span');
    if (d0 && getComputedStyle(d0).fontSize !== getComputedStyle(el).fontSize) out.push({ text: want, in: name(el), why: `roll digits are ${getComputedStyle(d0).fontSize}, number is ${getComputedStyle(el).fontSize}: a span rule leaks into the roll` });
    const r = el.getBoundingClientRect();
    if (r.top < innerHeight && r.bottom > 0 && shown !== want) out.push({ text: want, in: name(el), why: `roll shows "${shown}"` });
  });
  return out;
})();
