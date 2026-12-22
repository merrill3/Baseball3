// R2.4a, try 2: Mastery's part of the break, build less head, inches [ivb, hb] for every pitcher and type of a season, from the formulas (own.js's sum, unweighted).
// LEVERS=... node formula.js HEAD_ROOT BUILD_ROOT SEEDS OUT.json   -> { "SEED:ID|TYPE": [ivb, hb] }
'use strict';
const path = require('path'), fs = require('fs'), [hr, br, seeds, out] = process.argv.slice(2), F = {};
const load = (r) => require(path.join(path.resolve(r), 'tools/lib/load.js')).loadCore(), H = load(hr);
process.env.B3_TWEAK = path.join(__dirname, 'tweak.js');
const B = load(br);
for (const s of seeds.split(',')) for (const t of H.league.create(s, { schedule: false }).teams) for (const k in t.org) if (Array.isArray(t.org[k])) for (const p of t.org[k]) if (p && p.pitches) {
  const m = H.ratings.effective(p).mastery;
  for (const y of p.pitches) { const a = H.tune.moveType(y), c = B.tune.moveType(y), dq = (c.mk - 1) * (a.step * H.ratings.steps('mastery', m[y]) - c.mid); F[s + ':' + p.id + '|' + y] = [dq * a.dv, dq * a.dh]; }
}
fs.writeFileSync(out, JSON.stringify(F)); console.log(Object.keys(F).length);
