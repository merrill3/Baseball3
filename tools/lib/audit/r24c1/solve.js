// R2.4c1 step 5 (fork.md section 9): the reach table and the least-squares point. Reads out/sweep.json, bands.json, head.json.
//   node solve.js   -> out/solve.json (the full solve, the reduced lever set, predictions, named levers, the confirm arm string)
'use strict';
const fs = require('fs'), path = require('path');
const { OUT, TARGETS, HELD } = require('./lib');
const SW = JSON.parse(fs.readFileSync(path.join(OUT, 'sweep.json'), 'utf8'));
const BANDS = JSON.parse(fs.readFileSync(path.join(OUT, 'bands.json'), 'utf8'));
const HEAD = JSON.parse(fs.readFileSync(path.join(OUT, 'head.json'), 'utf8'));
const LV = Object.keys(SW.levers);
const LAMBDA = 0.1, MU = 1e4, TOL = 1.05;
const A = (lv, id) => { const p = SW.levers[lv].perUnit[id]; return Number.isFinite(p) ? p : 0; };
const h = (id) => HEAD.fit[id].mean;
const T = TARGETS.filter((id) => BANDS[id] && HEAD.fit[id]);
const r = (lv) => (SW.levers[lv].solveHi - SW.levers[lv].solveLo) / 2 || 1;
// held: an interval for the prediction (fork.md 2: inside stays inside; outside never farther)
const HI = {};
for (const id of HELD) { const b = BANDS[id], x = h(id); HI[id] = x >= b.lo && x <= b.hi ? [b.lo, b.hi] : x > b.hi ? [b.lo - (x - b.hi), x] : [x, b.hi + (b.lo - x)]; }
function pred(id, D, act) { let y = h(id); for (let i = 0; i < LV.length; i++) if (act[i]) y += A(LV[i], id) * D[i]; return y; }
function obj(D, act, withPen) {
  let f = 0;
  for (const id of T) f += ((pred(id, D, act) - BANDS[id].centre) / BANDS[id].half) ** 2;
  for (let i = 0; i < LV.length; i++) if (act[i]) f += LAMBDA * (D[i] / r(LV[i])) ** 2;
  if (withPen) for (const id of HELD) { const y = pred(id, D, act), [lo, hi] = HI[id], s = BANDS[id].half; if (y < lo) f += MU * ((lo - y) / s) ** 2; if (y > hi) f += MU * ((y - hi) / s) ** 2; }
  return f;
}
function grad(D, act) {
  const g = new Array(LV.length).fill(0);
  for (const id of T) { const e = 2 * (pred(id, D, act) - BANDS[id].centre) / BANDS[id].half ** 2; for (let i = 0; i < LV.length; i++) if (act[i]) g[i] += e * A(LV[i], id); }
  for (let i = 0; i < LV.length; i++) if (act[i]) g[i] += 2 * LAMBDA * D[i] / r(LV[i]) ** 2;
  for (const id of HELD) { const y = pred(id, D, act), [lo, hi] = HI[id], s2 = BANDS[id].half ** 2; let e = 0; if (y < lo) e = 2 * MU * (y - lo) / s2; if (y > hi) e = 2 * MU * (y - hi) / s2; if (e) for (let i = 0; i < LV.length; i++) if (act[i]) g[i] += e * A(LV[i], id); }
  return g;
}
function solve(act) {
  // scaled coordinates u = D / r, projected gradient with backtracking
  let D = LV.map(() => 0), f = obj(D, act, true), step = 1e-3;
  const lo = LV.map((lv) => SW.levers[lv].solveLo - SW.levers[lv].head), hi = LV.map((lv) => SW.levers[lv].solveHi - SW.levers[lv].head);
  for (let it = 0; it < 200000; it++) {
    const g = grad(D, act);
    let moved = false;
    for (let tries = 0; tries < 40; tries++) {
      const N = D.map((d, i) => (act[i] ? Math.max(lo[i], Math.min(hi[i], d - step * g[i] * r(LV[i]) ** 2)) : 0));
      const fn = obj(N, act, true);
      if (fn < f - 1e-12) { D = N; f = fn; step *= 1.3; moved = true; break; }
      step *= 0.5;
    }
    if (!moved || step < 1e-14) break;
  }
  return { D, f: obj(D, act, false), fPen: obj(D, act, true) };
}
const all = LV.map(() => true), full = solve(all);
let act = all.slice(), cur = full;
for (;;) {
  const order = LV.map((lv, i) => [i, Math.abs(cur.D[i]) / r(lv)]).filter(([i]) => act[i]).sort((a, b) => a[1] - b[1]);
  let dropped = false;
  for (const [i] of order) {
    const a2 = act.slice(); a2[i] = false; const s = solve(a2);
    if (s.f <= TOL * full.f && s.fPen - s.f <= (full.fPen - full.f) + 1e-6 * Math.max(1, s.f)) { act = a2; cur = s; dropped = true; break; }
    break; // only the smallest move is tried each round (fork.md 9)
  }
  if (!dropped) break;
}
const sig = (x) => +Number(x).toPrecision(4);
const point = {}; LV.forEach((lv, i) => { if (act[i]) point[lv] = sig(SW.levers[lv].head + cur.D[i]); });
const arm = Object.entries(point).map(([lv, v]) => lv + '@' + v).join('+');
const rows = {};
for (const id of T.concat(HELD)) {
  const y = pred(id, cur.D, act), b = BANDS[id];
  let named = null, best = 0;
  LV.forEach((lv, i) => { if (!act[i]) return; const c = A(lv, id) * cur.D[i]; const toward = Math.sign(c) === Math.sign(b.centre - h(id)); if (toward && Math.abs(c) > best) { best = Math.abs(c); named = lv; } });
  rows[id] = { head: h(id), pred: y, band: [b.lo, b.hi], inside: y >= b.lo && y <= b.hi, named, fullPred: pred(id, full.D, all) };
}
const out = { lambda: LAMBDA, full: { D: Object.fromEntries(LV.map((lv, i) => [lv, full.D[i]])), f: full.f }, reduced: { active: LV.filter((_, i) => act[i]), D: Object.fromEntries(LV.map((lv, i) => [lv, act[i] ? cur.D[i] : 0])), f: cur.f }, point, arm, rows, held: HI };
fs.writeFileSync(path.join(OUT, 'solve.json'), JSON.stringify(out, null, 1) + '\n');
console.log('full f', full.f.toFixed(2), 'reduced f', cur.f.toFixed(2), 'levers', out.reduced.active.length);
console.log('arm', arm);
for (const id in rows) console.log(id.padEnd(14), rows[id].head.toFixed(3), '->', rows[id].pred.toFixed(3), '[' + rows[id].band.map((x) => x.toFixed(3)).join(', ') + ']', rows[id].inside ? 'IN' : 'out', rows[id].named || '');
