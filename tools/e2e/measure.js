// The contrast measure the browser checks share (home-check.js since Session 46; moved here in Session 48 for teams-check.js):
// passed to page.evaluate(measure, selector), it returns [{ text, r, need }] for every text element under the selector.
'use strict';
// The contrast of every text element under `sel` against the color drawn behind it (the nearest ancestor with a solid
// background; SVG text against its fill's box is skipped).
module.exports = function measure(sel) {
  const rgb = (s) => { const m = /rgba?\(([^)]+)\)/.exec(s); if (!m) return null; const v = m[1].split(',').map(parseFloat); return { c: v.slice(0, 3), a: v.length > 3 ? v[3] : 1 }; };
  const lum = (c) => { const v = c.map((x) => { x /= 255; return x <= 0.03928 ? x / 12.92 : Math.pow((x + 0.055) / 1.055, 2.4); }); return 0.2126 * v[0] + 0.7152 * v[1] + 0.0722 * v[2]; };
  const ratio = (a, b) => { const A = lum(a), B = lum(b); return (Math.max(A, B) + 0.05) / (Math.min(A, B) + 0.05); };
  const bgOf = (e) => {
    for (let x = e; x; x = x.parentElement) {
      const s = getComputedStyle(x);
      const b = rgb(s.backgroundColor);
      if (b && b.a > 0.99) return b.c;
      if (s.backgroundImage && s.backgroundImage !== 'none') return null; // a gradient: not measured here
    }
    return [255, 255, 255];
  };
  const out = [];
  for (const root of document.querySelectorAll(sel)) {
    for (const e of root.querySelectorAll('*')) {
      if (e.closest('svg') || e.closest('.sr-only')) continue; // SVG text, and text only screen readers get (never drawn)
      const own = Array.prototype.some.call(e.childNodes, (n) => n.nodeType === 3 && n.textContent.trim());
      if (!own || !e.offsetParent) continue;
      const s = getComputedStyle(e);
      if (parseFloat(s.opacity) < 1 || e.closest('[disabled]') || e.closest('[aria-busy="true"]')) continue;
      const fg = rgb(s.color), bg = bgOf(e);
      if (!fg || !bg) continue;
      const big = parseFloat(s.fontSize) >= 24 || (parseFloat(s.fontSize) >= 18.66 && +s.fontWeight >= 700);
      const r = ratio(fg.c, bg);
      out.push({ text: e.textContent.trim().slice(0, 40), r: Math.round(r * 100) / 100, need: big ? 3 : 4.5 });
    }
  }
  return out;
};
