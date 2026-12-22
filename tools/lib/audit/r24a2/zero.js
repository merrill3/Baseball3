// R2.4a, fork2.md 3b taken apart: the zeroed-draws difference (build less head, same pitcher and type) = the formula's Mastery part under those weights +
// the rest (scatter noise, speed and fatigue; a bug would show here). node zero.js HEAD_ROOT BUILD_ROOT DIR HEADZ BUILDZ REALHEAD SEEDS
'use strict';
const path = require('path'), fs = require('fs'), [hr, br, dir, hz, bz, rh, seeds] = process.argv.slice(2);
const load = (r) => require(path.join(path.resolve(r), 'tools/lib/load.js')).loadCore(), H = load(hr), B = load(br), X = {};
for (const s of seeds.split(',')) {
  const by = {}, U = [hz, bz, rh].map((n) => new Map(JSON.parse(fs.readFileSync(`${dir}/${n}-${s}.json`)).units.map((r) => [r.id + '|' + r.t, r])));
  for (const t of H.league.create(s, { schedule: false }).teams) for (const k in t.org) if (Array.isArray(t.org[k])) for (const p of t.org[k]) if (p && p.pitches) by[p.id] = p;
  for (const [k, h] of U[0]) {
    const b = U[1].get(k), p = by[h.id.split(':')[1]], w = U[2].get(k);
    if (!b || !p) continue;
    const a = H.tune.moveType(h.t), c = B.tune.moveType(h.t), dq = (c.mk - 1) * (a.step * H.ratings.steps('mastery', H.ratings.effective(p).mastery[h.t]) - c.mid);
    (X[h.t] || (X[h.t] = [])).push({ w: [h.n, w ? w.n : 0], f: [dq * a.dv, dq * a.dh], d: [b.ivb - h.ivb, b.hb - h.hb], v: h.n > 0 && b.n > 0 ? 1 / h.n + 1 / b.n : 0 });
  }
}
console.log('played = formula + rest (rest\'s noise from the throws\' scatter alone) | the zeroed head\'s pitches as weights | the real head\'s pitches as weights');
for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) for (const i of [0, 1]) console.log(`  ${t} ${i ? 'hb ' : 'ivb'}: ` + [0, 1].map((j) => {
  const x = X[t], W = x.reduce((s, y) => s + y.w[j], 0), m = (f) => x.reduce((s, y) => s + y.w[j] * f(y), 0) / W, sc = B.tune.MOVE.scatter[t][i ? 'h' : 'v'];
  const d = m((y) => y.d[i]), f = m((y) => y.f[i]), n = Math.sqrt(x.reduce((s, y) => s + (y.w[j] / W) ** 2 * y.v, 0)) * sc;
  return `${d.toFixed(3)} = ${f.toFixed(3)} + ${(d - f).toFixed(3)} (${n.toFixed(3)})`;
}).join(' | '));
