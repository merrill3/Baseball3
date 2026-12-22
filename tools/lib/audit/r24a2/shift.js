// R2.4a, the re-run: the build's break less the head's for each pitcher, worked out from the formulas (no games), so gate 3's mean line splits into
// Mastery's part (systematic: what the build does to the average) and the own draws' part (which draws these pitchers happen to hold: luck, and who throws a pitch 250 times).
// node shift.js HEAD_ROOT BUILD_ROOT DIR HEADNAME BUILDNAME SEEDS     (the seasons' units on both sides, 250+ pitches and 80+ swings)
'use strict';
const path = require('path'), fs = require('fs');
const load = (r) => require(path.join(path.resolve(r), 'tools/lib/load.js')).loadCore();
const [hr, br, dir, hn, bn, seeds] = process.argv.slice(2), H = load(hr), B = load(br), TY = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], X = {};
const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length, sd = (a) => { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };
let lost = 0;
for (const s of seeds.split(',')) {
  const by = {};
  for (const t of H.league.create(s, { schedule: false }).teams) for (const k in t.org) if (Array.isArray(t.org[k])) for (const p of t.org[k]) if (p && p.pitches) by[p.id] = p;
  const u = [hn, bn].map((x) => new Map(JSON.parse(fs.readFileSync(`${dir}/${x}-${s}.json`)).units.filter((r) => r.n >= 250 && r.sw >= 80).map((r) => [r.id + r.t, r])));
  for (const [k, h] of u[0]) {
    const r = u[1].get(k), id = h.id.split(':')[1], p = by[id];
    if (!r) continue;
    if (!p) { lost++; continue; }
    const a = H.tune.moveType(h.t), b = B.tune.moveType(h.t), o = B.ratings.residOf(p, h.t), dq = (b.mk - 1) * (a.step * H.ratings.steps('mastery', H.ratings.effective(p).mastery[h.t]) - b.mid);
    (X[h.t] || (X[h.t] = [])).push({ id, m: [dq * a.dv, dq * a.dh], d: [(b.ev - a.ev) * o.v + b.smV * o.m, (b.eh - a.eh) * o.h + b.smH * o.m], real: [r.ivb - h.ivb, r.hb - h.hb] });
  }
}
console.log(`seeds ${seeds}, units on both sides (${lost} pitchers not found in their league's start): played | Mastery's part, systematic | the draws' part | its SD from luck alone for this many pitchers (each id counted once) | r, formula to played | distinct ids of units`);
for (const t of TY) for (const i of [0, 1]) {
  const x = X[t], g = {};
  for (const y of x) g[y.id] = (g[y.id] || 0) + 1;
  const pl = mean(x.map((y) => y.real[i])), m = mean(x.map((y) => y.m[i])), d = mean(x.map((y) => y.d[i])), f = x.map((y) => y.m[i] + y.d[i]), mf = mean(f);
  const own = [H, B].map((E) => E.tune.moveType(t)), var1 = i ? (own[1].eh - own[0].eh) ** 2 + own[1].smH ** 2 : (own[1].ev - own[0].ev) ** 2 + own[1].smV ** 2;
  const se = Math.sqrt(var1 * Object.values(g).reduce((s, n) => s + n * n, 0)) / x.length;;
  console.log(`  ${t} ${i ? 'hb ' : 'ivb'}: ${pl.toFixed(3)} | ${m.toFixed(3)} | ${d.toFixed(3)} | ${se.toFixed(3)} | ${(mean(f.map((q, j) => (q - mf) * (x[j].real[i] - pl))) / sd(f) / sd(x.map((y) => y.real[i]))).toFixed(3)} | ${Object.keys(g).length} of ${x.length}`);
}
