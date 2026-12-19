'use strict';
// R2.3k2b (state.md 330): Game Calling's paired worth (reported, not gated: owner's choice, 273). Paired replays (tools/lib/value.js,
// average teams, R2.3k2's 'worth' way): every catcher's Game Calling at 50 - D and 50 + D against the same plate appearances (each
// pitch from the same random numbers; Game Calling's later plans from its side stream), per +10 = the run gap / (2 D / 10), the
// pitching side's gain, with its SE. Usage: node worth.js [--games=2000] [--seed=1] [--delta=15] [--json=FILE] (B3_TWEAK applies).
const fs = require('fs');
const { loadCore } = require('../../load');
const V = require('../../value');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);
const B3 = loadCore(), games = parseInt(arg('games', '2000'), 10), seed = arg('seed', '1'), D = Number(arg('delta', '15')), t0 = Date.now();
const at = (v) => (p, kind, pos) => { if (pos === 'C') p.ratings.gameCalling = v; };
const s = V.sample(B3, games, 'k2bw:' + seed, at(50));
const lo = V.measure(B3, s, at(50 - D), { keep: true }), hi = V.measure(B3, s, at(50 + D), { keep: true }), n = lo.vals.length;
let m = 0, sd = 0; for (let i = 0; i < n; i++) m += lo.vals[i] - hi.vals[i]; m /= n; for (let i = 0; i < n; i++) sd += (lo.vals[i] - hi.vals[i] - m) ** 2; sd = Math.sqrt(sd / (n - 1));
const f = 10 / (2 * D), rate = (mm, x, y) => 100 * mm.counts[x] / mm.counts[y];
const res = { games, seed, delta: D, knobs: { tunnelHit: B3.tune.PITCH.tunnelHit, tunnelMiss: B3.tune.PITCH.tunnelMiss, tunnelNorm: B3.tune.PITCH.tunnelNorm, callW: B3.tune.PITCH.callW, callLeague: B3.tune.PITCH.callLeague },
  per10: sig(V.runs(s, hi, lo) * f), se: sig(sd / Math.sqrt(n) * s.paPerTeamGame * f), n,
  dK_pts_per10: sig((rate(hi, 'K', 'pa') - rate(lo, 'K', 'pa')) * f), dBB_pts_per10: sig((rate(hi, 'BB', 'pa') - rate(lo, 'BB', 'pa')) * f), dChase_pts_per10: sig((rate(hi, 'ozsw', 'oz') - rate(lo, 'ozsw', 'oz')) * f),
  runtime_s: Math.round((Date.now() - t0) / 1000) };
console.log(JSON.stringify(res));
if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(res, null, 1) + '\n');
