// Brand Machine · case check (owner, 2026-12-07). Three things the owner keeps catching on presentation pages:
//  pad    – content in a rounded tile (motion squares, cards) closer than 3% of the tile to its edge ("cuadraditos pegados")
//  circle – text inside a circle that crowds the circle's edge (a text corner outside 88% of the radius)
//  melt   – a framed box (browser frame, card) whose colour is within 30 of the block behind it, so its edge disappears
// Run in the page: eval(await (await fetch('/tools/case-check.js?'+Date.now())).text())
(() => {
  const out = [], seen = new Set();
  const rgb = c => (c.match(/[\d.]+/g) || []).map(Number);
  const painted = e => { const c = rgb(getComputedStyle(e).backgroundColor); return c.length >= 3 && (c[3] === undefined || c[3] > .5) ? c : null };
  const dist = (a, b) => Math.hypot(a[0] - b[0], a[1] - b[1], a[2] - b[2]);
  const name = e => (e.className && e.className.baseVal === undefined ? e.className : e.tagName).toString().slice(0, 40);
  const add = (k, e, msg) => { const key = k + name(e) + msg; if (!seen.has(key)) { seen.add(key); out.push([k, name(e), msg]) } };
  const shown = e => { const r = e.getBoundingClientRect(), s = getComputedStyle(e); return r.width > 4 && r.height > 4 && s.visibility !== 'hidden' && +s.opacity > .05 };
  document.querySelectorAll('body *').forEach(t => {
    const s = getComputedStyle(t), r = t.getBoundingClientRect();
    if (!shown(t) || r.width < 80) return;
    const rad = parseFloat(s.borderTopLeftRadius) || 0, bg = painted(t);
    // circle
    if (bg && !t.getAnimations().length && rad >= Math.min(r.width, r.height) * .45 && Math.abs(r.width - r.height) < 4) {   // growing rings are passing shapes
      const cx = r.left + r.width / 2, cy = r.top + r.height / 2, R = r.width / 2;
      t.parentElement.querySelectorAll('*').forEach(x => {
        if (x === t || !x.childNodes.length || ![...x.childNodes].some(n => n.nodeType === 3 && n.textContent.trim())) return;
        const q = x.getBoundingClientRect(); if (!q.width || q.right < r.left || q.left > r.right || q.bottom < r.top || q.top > r.bottom) return;
        const far = Math.hypot(Math.max(Math.abs(q.left - cx), Math.abs(q.right - cx)), Math.max(Math.abs(q.top - cy), Math.abs(q.bottom - cy)) * .5);  // line boxes are taller than the ink
        if (far > R * .88) add('circle', t, (x.textContent || '').trim().slice(0, 24));
      });
    }
    // pad: square-ish rounded tiles with their own colour
    if (bg && rad > 4 && r.width / r.height > .6 && r.width / r.height < 1.7 && rad < r.width * .4) {
      const m = Math.min(r.width, r.height) * .03;
      t.querySelectorAll('*').forEach(x => {
        if (!shown(x) || ['IMG', 'VIDEO', 'svg', 'SVG', 'I', 'path', 'circle', 'g', 'use'].includes(x.tagName)) return;
        const xs = getComputedStyle(x); if (xs.position === 'absolute' && !painted(x)) return;
        for (let y = x; y && y !== t; y = y.parentElement) if (y.getAnimations().some(n => n.playState === 'running' && /transform|translate/.test(JSON.stringify(n.effect.getKeyframes())))) return;   // pieces sliding through
        const q = x.getBoundingClientRect(); if (q.width > r.width * .94 || q.height > r.height * .94) return;
        const hasText = [...x.childNodes].some(n => n.nodeType === 3 && n.textContent.trim());
        if (!hasText && !painted(x)) return;
        const d = Math.min(q.left - r.left, r.right - q.right, q.top - r.top, r.bottom - q.bottom);
        if (d > -2 && d < m && q.right > r.left && q.left < r.right) add('pad', t, `${name(x)} ${Math.round(d)}px < ${Math.round(m)}px`);
      });
    }
    // melt: a rounded/framed box that holds media, same colour as what is behind it
    const cover = [...t.querySelectorAll('img,video,canvas')].some(m => { const q = m.getBoundingClientRect(); return q.width * q.height > r.width * r.height * .9 });
    if (bg && rad > 4 && r.width > 300 && ([...t.children].some(c => /(^| )(bar|brw-b)( |$)/.test(c.className)) || (!cover && t.querySelector('img,video,canvas')))) {   // browser frames always count
      let p = t.parentElement, pb = null; while (p && !(pb = painted(p))) p = p.parentElement;
      if (pb && dist(bg, pb) < 30 && s.boxShadow === 'none') add(   // a ring (box-shadow) keeps the edge
        'melt', t, `box ${s.backgroundColor} on ${name(p)} ${getComputedStyle(p).backgroundColor}`);
    }
  });
  console.log('case-check:', out.length ? out.length + ' issues' : '0 issues', out);
  return out;
})();
