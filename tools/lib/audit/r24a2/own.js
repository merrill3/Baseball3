// R2.4a, fork2.md 3a: Mastery's part of each type's break, build less head, from the formulas, weighted by the pitches the head throws
// (r24arch/spinworth/sys.js's sum). node own.js HEAD_ROOT BUILD_ROOT DIR HEADNAME SEEDS OUT.json
'use strict';
const path = require('path'), fs = require('fs'), [hr, br, dir, hn, seeds, out] = process.argv.slice(2);
const load = (r) => require(path.join(path.resolve(r), 'tools/lib/load.js')).loadCore(), H = load(hr), B = load(br), A = {};
let lost = 0, all = 0;
for (const s of seeds.split(',')) {
  const by = {};
  for (const t of H.league.create(s, { schedule: false }).teams) for (const k in t.org) if (Array.isArray(t.org[k])) for (const p of t.org[k]) if (p && p.pitches) by[p.id] = p;
  for (const r of JSON.parse(fs.readFileSync(`${dir}/${hn}-${s}.json`)).units) {
    const p = by[r.id.split(':')[1]]; all += r.n;
    if (!p) { lost += r.n; continue; }
    const a = H.tune.moveType(r.t), b = B.tune.moveType(r.t), dq = (b.mk - 1) * (a.step * H.ratings.steps('mastery', H.ratings.effective(p).mastery[r.t]) - b.mid), q = A[r.t] || (A[r.t] = [0, 0, 0]);
    q[0] += r.n; q[1] += r.n * dq * a.dv; q[2] += r.n * dq * a.dh;
  }
}
const o = Object.fromEntries(Object.entries(A).map(([t, q]) => [t, [q[1] / q[0], q[2] / q[0]]]));
fs.writeFileSync(out, JSON.stringify(o)); console.log(`pitches from players not found at the start: ${(100 * lost / all).toFixed(2)} %`, JSON.stringify(o, (k, v) => (typeof v === 'number' ? +v.toFixed(3) : v)));
