// R2.4a, try 2 (fork3.md): on the head's seasons, season by season: the mean Mastery z of the pitches thrown (mMid), and 3a's inches at the new mMid with
// their seed SD and the band. node mmid.js HEAD_ROOT BUILD_ROOT DIR HEADNAME SEEDS   (needs the season files of season.js; reads formulas only)
'use strict';
const path = require('path'), fs = require('fs'), [hr, br, dir, hn, seeds] = process.argv.slice(2);
const load = (r) => require(path.join(path.resolve(r), 'tools/lib/load.js')).loadCore(), H = load(hr), B = load(br), X = {};
for (const s of seeds.split(',')) {
  const by = {};
  for (const t of H.league.create(s, { schedule: false }).teams) for (const k in t.org) if (Array.isArray(t.org[k])) for (const p of t.org[k]) if (p && p.pitches) by[p.id] = p;
  for (const r of JSON.parse(fs.readFileSync(`${dir}/${hn}-${s}.json`)).units) {
    const p = by[r.id.split(':')[1]]; if (!p) continue;
    const x = (X[r.t] || (X[r.t] = {}))[s] || (X[r.t][s] = [0, 0]);
    x[0] += r.n; x[1] += r.n * H.ratings.steps('mastery', H.ratings.effective(p).mastery[r.t]) / H.tune.MOVE.stepsSd[r.t];
  }
}
const mid = {};
for (const t of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) {
  const v = Object.values(X[t]), n = v.reduce((a, x) => a + x[0], 0), m = v.reduce((a, x) => a + x[1], 0) / n, a = H.tune.moveType(t), b = B.tune.moveType(t);
  mid[t] = +m.toFixed(3);
  const z = v.map((x) => x[1] / x[0]), zm = z.reduce((p, x) => p + x, 0) / z.length, sd = Math.sqrt(z.reduce((p, x) => p + (x - zm) ** 2, 0) / (z.length - 1));
  const k = Math.abs(b.mk - 1) * a.step * H.tune.MOVE.stepsSd[t];
  const band = (d) => Math.min(0.15, Math.max(0.05, 2 * sd * k * Math.abs(d) / Math.sqrt(6)));
  console.log(`${t} mMid ${m.toFixed(3)} (build.patch ${b.mid ? (b.mid / (a.step * H.tune.MOVE.stepsSd[t])).toFixed(3) : 0}) seed SD of the z ${sd.toFixed(3)} | 3a seed SD, in: ivb ${(sd * k * Math.abs(a.dv)).toFixed(3)} hb ${(sd * k * Math.abs(a.dh)).toFixed(3)} | six-league SE ${(sd * k * Math.abs(a.dv) / Math.sqrt(6)).toFixed(3)} ${(sd * k * Math.abs(a.dh) / Math.sqrt(6)).toFixed(3)} | band ivb ${band(a.dv).toFixed(3)} hb ${band(a.dh).toFixed(3)}`);
}
console.log('mMid: ' + JSON.stringify(mid));
