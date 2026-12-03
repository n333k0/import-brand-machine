// Brand Machine · gap check (owner, 2026-12-03: "there should be a bit of space between the elements, like always").
// Lists stacked sibling blocks that touch: both have a visible background or a rounded box, sit one under the other and overlap
// horizontally with less than 2 px between them. Deliberate joins (the shared edge has square corners on both sides) are skipped.
// Run in the page: eval(await (await fetch('/tools/gap-check.js?'+Date.now())).text())
(() => {
  const vis = e => { const s = getComputedStyle(e); const bg = s.backgroundColor; return (bg && bg !== 'rgba(0, 0, 0, 0)' && bg !== 'transparent') || s.backgroundImage !== 'none' };
  const rad = (e, c) => parseFloat(getComputedStyle(e)[c]) || 0;
  const bad = [];
  document.querySelectorAll('body *').forEach(p => {
    const k = [...p.children].filter(e => { const r = e.getBoundingClientRect(); return r.height > 8 && r.width > 40 && getComputedStyle(e).position !== 'absolute' && getComputedStyle(e).position !== 'fixed' });
    for (let i = 1; i < k.length; i++) {
      const a = k[i - 1], b = k[i], ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
      if (!(vis(a) && vis(b))) continue;
      const gap = rb.top - ra.bottom, ov = Math.min(ra.right, rb.right) - Math.max(ra.left, rb.left);
      if (gap < 2 && gap > -2 && ov > 20) {
        const joined = rad(a, 'borderBottomLeftRadius') < 1 && rad(b, 'borderTopLeftRadius') < 1;
        if (!joined && (rad(a, 'borderBottomLeftRadius') > 0 || rad(b, 'borderTopLeftRadius') > 0)) bad.push(`${a.className || a.tagName} | ${b.className || b.tagName}`);
      }
    }
  });
  const u = [...new Set(bad)];
  console.log('gap-check:', u.length ? u.length + ' touching pairs' : '0 issues', u);
  return u;
})();
