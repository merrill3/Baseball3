// R2.4a gate 5 and the read worths (fork.md): paired replays (tools/lib/value.js) with every pitcher's rating at 50 +- 12.2 (one draw SD).
// LEVERS=... node worth.js REPO_ROOT SEED GAMES OUT.json [spin|eff]   -> runs a team-game a z (above 0: better for the pitcher), whiff points a z
'use strict';
const path = require('path'), fs = require('fs');
const root = path.resolve(process.argv[2]), [seed, games, out, what] = process.argv.slice(3);
process.env.B3_TWEAK = path.join(__dirname, 'tweak.js');
const { loadCore } = require(path.join(root, 'tools/lib/load.js')), V = require(path.join(root, 'tools/lib/value.js'));
const B3 = loadCore(), D = 12.2, s = V.sample(B3, +games, 'r24a-' + seed);
const set = (d) => (p, kind) => {
  if (kind !== 'pitcher') return;
  if (what === 'spin') p.ratings.spin = 50 + d;
  else for (const t in p.arsenal) p.arsenal[t].mastery = 50 + d;
};
// Efficiency: a z on every pitch's own draw (B3.ratings.residOf's e).
const run = (d) => {
  if (what !== 'eff') return V.measure(B3, s, set(d), { keep: true, seed });
  const old = B3.tune.effBreak, z = d / D;
  B3.tune.effBreak = old; const inp = B3.ratings.inputs;
  B3.ratings.inputs = function (p) { const o = inp.apply(this, arguments); if (o.pit.resid) for (const t in o.pit.resid) o.pit.resid[t] = Object.assign({}, o.pit.resid[t], { e: o.pit.resid[t].e + z }); return o; };
  const r = V.measure(B3, s, null, { keep: true, seed }); B3.ratings.inputs = inp; return r;
};
const a = run(-D), b = run(D), n = a.n, d = new Array(n);
let m = 0; for (let i = 0; i < n; i++) m += d[i] = (a.vals[i] - b.vals[i]) / 2; m /= n;
let v = 0; for (let i = 0; i < n; i++) v += (d[i] - m) ** 2;
const k = s.paPerTeamGame, r = { seed, what: what || 'mastery', levers: process.env.LEVERS || null, runs: m * k, se: Math.sqrt(v / n / n) * k,
  whiff: 50 * (b.counts.whiff / b.counts.sw - a.counts.whiff / a.counts.sw), n };
fs.writeFileSync(out, JSON.stringify(r)); console.log(path.basename(root), r.what, seed, 'runs a z', r.runs.toFixed(3), '+-', r.se.toFixed(3), 'whiff', r.whiff.toFixed(2));
