// R2.4bm, Q6: Mastery's and Spin's worth on a sweeper, by R2.4a's paired replays (r24a2/worth.js): every pitcher's rating at 50 +- 12.2.
// SWAP=ST renames the test staffs' slider to a sweeper (they hold none), so the replays throw one. Without it: the staffs as they are.
// [SWAP=ST] node worth.js COPY_ROOT SEED GAMES OUT.json mastery|spin   -> runs a team-game a z (above 0: better for the pitcher), whiff points a z
'use strict';
const path = require('path'), fs = require('fs');
const root = path.resolve(process.argv[2]), [seed, games, out, what] = process.argv.slice(3);
const { loadCore } = require(path.join(root, 'tools/lib/load.js')), V = require(path.join(root, 'tools/lib/value.js'));
const B3 = loadCore(), D = 12.2, SW = process.env.SWAP;
const swap = (p, kind) => {
  if (!SW || kind !== 'pitcher' || !p.arsenal.SL) return;
  p.pitches = p.pitches.map((t) => (t === 'SL' ? SW : t));
  p.arsenal[SW] = p.arsenal.SL; delete p.arsenal.SL;
};
const set = (d) => (p, kind) => {
  if (kind !== 'pitcher') return;
  swap(p, kind);
  if (what === 'spin') p.ratings.spin = 50 + d;
  else if (what === 'mastery') for (const t in p.arsenal) p.arsenal[t].mastery = 50 + d;
};
const s = V.sample(B3, +games, 'r24a-' + seed, swap);
const a = V.measure(B3, s, set(-D), { keep: true, seed }), b = V.measure(B3, s, set(D), { keep: true, seed }), n = a.n, d = new Array(n);
let m = 0; for (let i = 0; i < n; i++) m += d[i] = (a.vals[i] - b.vals[i]) / 2; m /= n;
let v = 0; for (let i = 0; i < n; i++) v += (d[i] - m) ** 2;
const k = s.paPerTeamGame, r = { seed, what, swap: SW || null, runs: m * k, se: Math.sqrt(v / n / n) * k, whiff: 50 * (b.counts.whiff / b.counts.sw - a.counts.whiff / a.counts.sw), n };
fs.writeFileSync(out, JSON.stringify(r)); console.log(path.basename(root), what, seed, SW || 'SL', 'runs a z', r.runs.toFixed(3), 'whiff', r.whiff.toFixed(2));
