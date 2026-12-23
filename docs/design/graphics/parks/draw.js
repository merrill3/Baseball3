// The flat plans, as one phone-shaped picture. node draw.js out.jpg MTL,ATL,NM
'use strict';
const path = require('path'), { chromium } = require('playwright');
const { PARKS, sample } = require('./parks.js'), { lerp } = require('./measure.js');
const RAD = Math.PI / 180, W = 430;
const pt = (a, r) => [r * Math.sin(a * RAD), -r * Math.cos(a * RAD)];
const P = (v) => v.map((q) => q.map((x) => x.toFixed(1)).join(',')).join(' ');
const outline = (f) => { const v = []; for (let a = -45; a <= 45.01; a += 0.5) v.push(pt(a, lerp(f, a))); return v; };
const color = (h) => h >= 30 ? '#b3261e' : h >= 12 ? '#e07b1a' : '#20404f';
// What stands in the way, drawn beyond the fence.
const AROUND = {
  MTL: () => {
    let s = '';
    const a = pt(-45, 325), b = pt(-24, 331), L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], n = [u[1], -u[0]];
    const at = (d, o) => [a[0] + u[0] * d + n[0] * o, a[1] + u[1] * d + n[1] * o];
    s += `<polygon points="${P([at(-6, 3), at(L, 3), at(L, 52), at(-6, 52)])}" fill="#8d8a84"/>`;
    for (let i = 0; i < 5; i++) for (const o of [16, 39]) { const c = at(L * (i + 0.5) / 5 - 2, o); s += `<circle cx="${c[0]}" cy="${c[1]}" r="10.5" fill="#cfcbc2" stroke="#6d6a64" stroke-width="2"/>`; }
    return s;
  },
  ATL: () => {
    const a = pt(-6, 405), b = pt(31, 371), L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], n = [u[1], -u[0]];
    const at = (d, o) => [a[0] + u[0] * d + n[0] * o, a[1] + u[1] * d + n[1] * o];
    let s = `<polygon points="${P([at(-140, 9), at(L + 70, 9), at(L + 70, 33), at(-140, 33)])}" fill="#d9cfbf"/>`;
    for (let d = -136; d < L + 70; d += 9) s += `<line x1="${at(d, 11)[0]}" y1="${at(d, 11)[1]}" x2="${at(d, 31)[0]}" y2="${at(d, 31)[1]}" stroke="#7a5b3e" stroke-width="3"/>`;
    for (const o of [16, 26]) s += `<line x1="${at(-140, o)[0]}" y1="${at(-140, o)[1]}" x2="${at(L + 70, o)[0]}" y2="${at(L + 70, o)[1]}" stroke="#444" stroke-width="2.5"/>`;
    return s;
  },
  NM: () => {
    const a = pt(-45, 341), b = pt(-13, 398), L = Math.hypot(b[0] - a[0], b[1] - a[1]), u = [(b[0] - a[0]) / L, (b[1] - a[1]) / L], n = [u[1], -u[0]];
    const at = (d, o) => [a[0] + u[0] * d + n[0] * o, a[1] + u[1] * d + n[1] * o];
    return `<polygon points="${P([at(-50, 8), at(L + 70, 8), at(L + 70, 42), at(-50, 42)])}" fill="#cdbfa6"/><polygon points="${P([at(-50, 18), at(L + 70, 18), at(L + 70, 32), at(-50, 32)])}" fill="#7fb2c9"/>`;
  }
};
// The other parks: a band that follows the fence. bands: [what, from, to].
const LOOK = { street: ['#b9b9b9', '#fff'], rail: ['#d9cfbf', '#5b4a3a'], water: ['#7fb2c9', '#a9d0e0'], block: ['#a3633f', '#7c472b'], seats: ['#8c93a8', '#6b7186'], bank: ['#b59a6c', '#977d52'], bridge: ['#9b8f80', '#5e5548'], screen: ['#4b4b4b', '#777'], trees: [null, '#4f8a4a'] };
function bands(p, f) {
  return (p.around || []).map(([k, a1, a2]) => {
    const v = (o) => { const q = []; for (let a = a1; a <= a2 + 0.01; a += 1) q.push(pt(a, lerp(f, a) + o)); return q; }, [bg, fg] = LOOK[k], wide = k === 'screen' ? 16 : 34;
    let s = bg ? `<polygon points="${P(v(8).concat(v(wide).reverse()))}" fill="${bg}"/>` : '';
    if (k === 'street') s += `<polyline points="${P(v(21))}" fill="none" stroke="${fg}" stroke-width="2.5" stroke-dasharray="9 8"/>`;
    else if (k === 'water') s += `<polyline points="${P(v(21))}" fill="none" stroke="${fg}" stroke-width="4" stroke-dasharray="14 10"/>`;
    else if (k === 'trees') for (let a = a1 + 1.5; a < a2; a += 3.6) { const c = pt(a, lerp(f, a) + 22); s += `<circle cx="${c[0]}" cy="${c[1]}" r="9" fill="${fg}"/>`; }
    else for (let a = a1 + 1; a < a2; a += k === 'rail' ? 1.4 : 2.6) { const x = pt(a, lerp(f, a) + 12), y = pt(a, lerp(f, a) + wide - 4); s += `<line x1="${x[0]}" y1="${x[1]}" x2="${y[0]}" y2="${y[1]}" stroke="${fg}" stroke-width="2.5"/>`; }
    return s;
  }).join('');
}
const clip = 'viewBox="-285 -468 570 512"';
function plan(id, after, w, bare) {
  const p = PARKS[id], f = after ? sample(p.fence) : sample(p.draft), o = outline(f), z = 570 / w;
  let s = `<svg width="${w}" height="${w * 512 / 570}" ${clip}>`;
  if (after) s += AROUND[id] ? AROUND[id]() : bands(p, f);
  s += `<path d="M0,34 L-22,26 L${P([pt(-45, lerp(f, -45))[0] - 14 + ',' + (pt(-45, lerp(f, -45))[1] + 14)].map((q) => q.split(',').map(Number)))} L${P(o)} L${pt(45, lerp(f, 45))[0] + 14},${pt(45, lerp(f, 45))[1] + 14} L22,26 Z" fill="#a9c98f"/>`;
  s += `<polygon points="0,0 ${P(o)}" fill="#8fba72"/>`;
  s += '<path d="M0,8 L-92,-84 A95,95 0 1 1 92,-84 Z" fill="#d3a26c"/><rect x="-42" y="-42" width="84" height="84" transform="translate(0,-63.6) rotate(45)" fill="#8fba72"/><circle cx="0" cy="-60.5" r="9" fill="#d3a26c"/>';
  for (const [x, y] of [[0, 0], [63.6, -63.6], [0, -127.3], [-63.6, -63.6]]) s += `<rect x="${x - 4}" y="${y - 4}" width="8" height="8" fill="#fff" transform="rotate(45 ${x} ${y})"/>`;
  for (const a of [-45, 45]) { const q = pt(a, lerp(f, a)); s += `<line x1="0" y1="0" x2="${q[0]}" y2="${q[1]}" stroke="#fff" stroke-width="2.5"/>`; }
  if (after) s += `<polyline points="${P(outline(sample(p.draft)))}" fill="none" stroke="#fff" stroke-width="3.5" stroke-dasharray="9 7"/>`;
  for (let i = 1; i < o.length; i++) { const a = -45 + i * 0.5 - 0.25, h = after ? p.wall.find((q) => a <= q[1])[2] : p.draftWall; s += `<line x1="${o[i - 1][0]}" y1="${o[i - 1][1]}" x2="${o[i][0]}" y2="${o[i][1]}" stroke="${color(h)}" stroke-width="${h >= 30 ? 11 : h >= 12 ? 8 : 5}" stroke-linecap="round"/>`; }
  const fs = 14.5 * z * (after ? 1 : 0.8);
  for (const a of bare ? [] : [-41, -18, 0, 18, 41]) {
    const e = a < -40 ? -45 : a > 40 ? 45 : a, near = Math.min(lerp(f, e), lerp(f, e - 4), lerp(f, e + 4)), q = pt(a, near - (Math.abs(a) > 40 ? 52 : 36) * (after ? 1 : 1.5));
    s += `<text x="${q[0]}" y="${q[1] + fs * 0.35}" font-size="${fs}" font-weight="700" text-anchor="middle" fill="#14261a">${Math.round(lerp(f, e))}</text>`;
  }
  return s + '</svg>';
}
// The wall unrolled, left pole to right pole, heights and lengths to the same scale but heights doubled.
function strip(id, w = W - 44) {
  const p = PARKS[id], f = sample(p.fence), o = outline(f);
  let d = 0; const x = [0]; for (let i = 1; i < o.length; i++) x.push(d += Math.hypot(o[i][0] - o[i - 1][0], o[i][1] - o[i - 1][1]));
  const k = w / d, v = k * 2, top = Math.max(...p.wall.map((q) => q[2])), H = top * v + 20, b = H - 1;
  let s = `<svg width="${w}" height="${H}">`;
  for (const [a1, a2, h] of p.wall) {
    const x1 = x[Math.round((a1 + 45) * 2)] * k, x2 = x[Math.round((a2 + 45) * 2)] * k;
    s += `<rect x="${x1}" y="${b - h * v}" width="${x2 - x1 - 1}" height="${h * v}" fill="${color(h)}"/><text x="${(x1 + x2) / 2}" y="${b - h * v - 4}" font-size="13" font-weight="700" text-anchor="middle" fill="#222">${x2 - x1 < 34 ? h : h + ' ft'}</text>`;
  }
  return s + '</svg>';
}
(async () => {
  const out = process.argv[2], ids = (process.argv[3] === 'all' ? Object.keys(PARKS) : process.argv[3].split(',')), small = process.argv[4] === 'rows';
  const grid = process.argv[4] === 'grid';
  const html = `<style>*{box-sizing:border-box}body{margin:0;width:${W}px;background:#f6f3ec;font:15px/1.35 "Helvetica Neue",Arial,sans-serif;color:#1c1c1c;padding:12px}
  .c{background:#fff;border-radius:12px;padding:10px 4px 12px;margin-bottom:12px}h2{margin:0 8px;font-size:20px}p{margin:2px 8px 6px;color:#444}
  .r{display:flex;align-items:flex-start}.l{font-size:13px;font-weight:700;color:#555;text-align:center}ol{margin:6px 8px 8px;padding-left:20px}li{margin:2px 0}.s{margin:0 8px}.t{font-size:13px;color:#555;margin:4px 0 0}
  .k{font-size:13px;color:#444;margin:0 4px 10px}.k b{display:inline-block;width:18px;height:6px;margin:0 4px 2px 8px;border-radius:3px}</style>
  <div class="k">Distances in feet. Wall:<b style="background:#20404f"></b>low<b style="background:#e07b1a"></b>12 ft or more<b style="background:#b3261e"></b>giant. Dashed white line: the draft.</div>` +
    (grid ? '<div style="display:grid;grid-template-columns:repeat(3,1fr);gap:6px">' : '') + ids.map((id) => { const p = PARKS[id]; if (grid) return `<div style="background:#fff;border-radius:8px;text-align:center;padding:4px 0 2px"><b style="font-size:12px">${p.city.replace('New York', 'NY').replace('Los Angeles', 'LA')}</b>${plan(id, true, 128, true)}</div>`; if (small) return `<div class="c" style="display:flex;margin-bottom:8px;padding:8px 6px"><div>${plan(id, true, 212)}</div><div style="font-size:13px;line-height:1.3;margin-left:6px"><b style="font-size:16px">${p.city}</b><div>${p.reason[0].toUpperCase() + p.reason.slice(1)}.</div><div style="color:#555;margin:4px 0">${p.story.join(' ')}</div>${strip(id, 176)}</div></div>`; return `<div class="c"><h2>${p.city}</h2><p>${p.reason[0].toUpperCase() + p.reason.slice(1)}.</p><div class="r"><div><div class="l">Plain draft</div>${plan(id, false, 142)}</div><div><div class="l">After its fixes</div>${plan(id, true, 254)}</div></div><ol>${p.story.map((t) => '<li>' + t + '</li>').join('')}</ol><div class="s">${strip(id)}<div class="t">The wall laid flat, left pole to right pole (height drawn double)</div></div></div>`; }).join('');
  const br = await chromium.launch(), pg = await br.newPage({ viewport: { width: W, height: 600 }, deviceScaleFactor: 2 });
  await pg.setContent(html); await pg.screenshot({ path: path.resolve(out), fullPage: true, type: 'jpeg', quality: 88 }); await br.close();
})();
