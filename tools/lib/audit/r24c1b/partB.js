// R2.4c1b part B's offline fit (fork.md 5.2): on a base arm's recorded contacts (73-75), a grounder's (LA < 10) pull shift s(EV)
// (knots 60 / 85 / 110 mph, linear between, flat outside; each s in [-30, 30] degrees) is applied and the by-speed table re-counted:
// p' = p + s(EV) toward the pull side, fair iff |p'| <= 45 (the foul line; for both hands |sp'| = |p'|), pulled p' > 15, opposite p' < -15,
// shares of the bin's fair grounders. R_B = the sum over the 13 bins of the pull and opposite shares' ((model - centre) / w)^2, with
// head.json's cells and weights. A 2-degree grid on bin histograms (s at the bin's mean EV), then a local refinement on every ball
// with its own s(EV).   node partB.js BASEARM [MODELONLY_ARM_FOR_CHECK]  -> out/partB-fit-<BASEARM>.json
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const X = require('./lib');
const bl = require('./balls');
const KEEP = process.env.C1B_KEEP || '/root/c1b/keep';
const [base] = process.argv.slice(2);
const HD = JSON.parse(fs.readFileSync(path.join(X.OUT, 'head.json'), 'utf8'));
const cells = HD.cells.B;
const gbBin = (e) => { let i = 0; while (i < bl.GBB.length && e >= bl.GBB[i]) i++; return i; };
const balls = []; // [ev, p]
for (const s of [73, 74, 75]) {
  const lines = zlib.gunzipSync(fs.readFileSync(path.join(KEEP, X.safe(base), 's' + s + '.contacts.tsv.gz'))).toString().split('\n');
  for (let i = 1; i < lines.length; i++) {
    if (!lines[i]) continue; const v = lines[i].split('\t');
    if (v[2] === '' || +v[2] >= 10 || v[3] === '') continue; // grounders with a contact (fair or foul by the line)
    const sp = +v[3], p = v[5] === 'L' ? sp : -sp;
    balls.push([+v[1], p]);
  }
}
const sfun = (s, e) => (e <= 60 ? s[0] : e <= 85 ? s[0] + (s[1] - s[0]) * (e - 60) / 25 : e <= 110 ? s[1] + (s[2] - s[1]) * (e - 85) / 25 : s[2]);
function table(s, exact) {
  const n = Array(13).fill(0), P = Array(13).fill(0), O = Array(13).fill(0);
  for (const [e, p] of balls) { const q = p + sfun(s, e); if (Math.abs(q) > 45) continue; const b = gbBin(e); n[b]++; if (q > 15) P[b]++; else if (q < -15) O[b]++; }
  return { n, P: P.map((x, i) => 100 * x / n[i]), O: O.map((x, i) => 100 * x / n[i]) };
}
const RB = (t) => cells.reduce((acc, c) => { const [kind, i] = c.id.split('_'); const v = kind === 'gbP' ? t.P[+i] : t.O[+i]; return acc + ((v - c.centre) / c.w) ** 2; }, 0);
// fast path: per bin a 0.25-degree histogram of p and the bin's mean EV
const H = Array.from({ length: 13 }, () => new Float64Array(4 * 180 + 1)), EVm = Array(13).fill(0), EVn = Array(13).fill(0);
for (const [e, p] of balls) { const b = gbBin(e); const k = Math.round((Math.max(-90, Math.min(90, p)) + 90) * 4); H[b][k]++; EVm[b] += e; EVn[b]++; }
const C = H.map((h) => { const c = new Float64Array(h.length + 1); for (let i = 0; i < h.length; i++) c[i + 1] = c[i] + h[i]; return c; });
const cnt = (b, lo, hi) => { const i0 = Math.max(0, Math.ceil((lo + 90) * 4)), i1 = Math.min(720, Math.floor((hi + 90) * 4)); return i1 < i0 ? 0 : C[b][i1 + 1] - C[b][i0]; };
function fastRB(s) {
  let r = 0;
  for (const c of cells) {
    const [kind, i] = c.id.split('_'), b = +i, d = sfun(s, EVm[b] / EVn[b]);
    const n = cnt(b, -45 - d, 45 - d), v = kind === 'gbP' ? cnt(b, 15.0001 - d, 45 - d) : cnt(b, -45 - d, -15.0001 - d);
    r += ((100 * v / n - c.centre) / c.w) ** 2;
  }
  return r;
}
let best = null;
for (let a = -30; a <= 30; a += 2) for (let b = -30; b <= 30; b += 2) for (let c = -30; c <= 30; c += 2) { const r = fastRB([a, b, c]); if (!best || r < best.r) best = { s: [a, b, c], r }; }
// local refinement on every ball (coordinate steps 1, 0.5, 0.25 degrees), clipped to the box
let s = best.s.slice(), r = RB(table(s));
for (const step of [1, 0.5, 0.25]) {
  let moved = true;
  while (moved) { moved = false; for (let j = 0; j < 3; j++) for (const dir of [-1, 1]) { const t = s.slice(); t[j] = Math.max(-30, Math.min(30, t[j] + dir * step)); const rr = RB(table(t)); if (rr < r - 1e-9) { s = t; r = rr; moved = true; } } }
}
const t0 = table([0, 0, 0]), t1 = table(s);
const out = { base, n: balls.length, grid: best, fit: { s, RB: r }, model0: { RB: RB(t0), P: t0.P, O: t0.O, n: t0.n }, model: { P: t1.P, O: t1.O, n: t1.n } };
fs.writeFileSync(path.join(X.OUT, 'partB-fit-' + X.safe(base) + '.json'), JSON.stringify(out, null, 1) + '\n');
console.log('base', base, 'grounders', balls.length, 'model R_B at s=0', RB(t0).toFixed(1), 'grid best', JSON.stringify(best.s), best.r.toFixed(1), 'refined', JSON.stringify(s), r.toFixed(1));
console.log('pull by bin model:', t1.P.map((x) => x.toFixed(1)).join(' '));
console.log('opp  by bin model:', t1.O.map((x) => x.toFixed(1)).join(' '));
