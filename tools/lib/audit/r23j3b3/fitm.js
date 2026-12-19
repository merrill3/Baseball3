// R2.3j3b3: the fit's targets read from point JSONs (measure.js output), pooled over the point's seeds: the opposite fly balls' 100+
// share (depthDeep -> 7.96 %), the low tercile's bloops with terciles cut per season (fix (c); the outfield offset -> .669), doubles
// (rollDecel -> 1.579), triples (dareBat3 -> 0.137), GIDP (pivot -> 0.650): every target j3b2's measure.js on cache v2 (fix (c)).
// Beside: runs, HR, K %, mean LA.   node fitm.js POINT.json...
'use strict';
const fs = require('fs');
const M = require('../r23j3b2/measure');
const T = { opp100: 7.96, bloops: 0.669, doubles: 1.579, triples: 0.137, gidp: 0.650 };
for (const f of process.argv.slice(2)) {
  const R = JSON.parse(fs.readFileSync(f, 'utf8')), P = R.pooled;
  const by = {};
  for (const a of R.hs) (by[a[0]] = by[a[0]] || []).push({ year: a[0], la: a[1], ev90: a[2], pa: a[3], wb: a[4], wr: a[5], w: a[4] + a[5], bl: a[6], blh: a[7], wf: a[8], wfh: a[9] });
  let n = 0, h = 0;
  for (const y in by) { const hs = M.hitterSide(by[y]); n += hs['bloopN' + y]; h += hs.bloops[y] * hs['bloopN' + y]; }
  const o = { opp100: P.opp100, bloops: h / n, doubles: P.doubles, triples: P.triples, gidp: P.gidp, runs: P.runs, hr: P.hr, k: P.kPct, la: P.meanLA };
  const fx = (x, d) => x.toFixed(d);
  console.log(f.replace(/.*\//, '').padEnd(22) + ' opp100 ' + fx(o.opp100, 2) + ' [7.96]  bloops ' + fx(o.bloops, 3) + ' [.669]  2B ' + fx(o.doubles, 3) + ' [1.579]  3B ' + fx(o.triples, 3) +
    ' [.137]  GIDP ' + fx(o.gidp, 3) + ' [.650]  | runs ' + fx(o.runs, 3) + ' HR ' + fx(o.hr, 3) + ' K ' + fx(o.k, 2) + ' LA ' + fx(o.la, 2) + '  seeds ' + Object.keys(R.seasons).join(','));
}
