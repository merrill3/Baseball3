'use strict';
// R2.3's final review, the 2026 holdout for c3's flight and carry spread (Claude's default, the cheaper check): the shipped
// constants scored on 2024-25 and on 2026 apart; then a shorter refit on 2024-25 alone (Nelder-Mead from the shipped
// constants, the spreads held, a 2024-25 train sample, 3 x 3 nodes; carryfit.js's objective, hookFrom held) scored on 2026.
// node holdflight.js V2 [--sample=12000] [--evals=150]
const path = require('path');
const ROOT = path.join(__dirname, '..', '..', '..', '..');
const { loadCore } = require(path.join(ROOT, 'tools/lib/load'));
const F = require(path.join(ROOT, 'tools/flightfit'));
const C = require(path.join(ROOT, 'tools/carryfit'));
const opt = (k, d) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
(async () => {
  const B3 = loadCore(); B3.tune.BALL.live = 1;
  const { balls } = await F.readBalls(process.argv[2], B3, { years: [2024, 2025, 2026] });
  const sig = { spin: B3.tune.BALL.spinSd, air: B3.tune.BALL.airSd };
  const P0 = Object.assign({}, B3.tune.BALL);
  const tr = balls.filter((b) => b.year !== 2026), te = balls.filter((b) => b.year === 2026);
  const sc = (set, P, five) => C.scoreOf(C.sums(set, P, sig, five ? C.GH5 : C.GH3, C.GH3));
  const show = (name, s) => console.log(name.padEnd(34) + ' cell rms ' + s.cellRms.toFixed(2) + ' ft, ball rms ' + s.ballRms.toFixed(1) + ', HR ' + s.hr.toFixed(0) + ' [' + s.rhr + '] ' + (100 * s.hrGap).toFixed(1) + ' %');
  console.log('balls: 2024-25 ' + tr.length + ', 2026 ' + te.length + '; spreads held at spin ' + sig.spin + ', air ' + sig.air);
  show('shipped on 2024-25', sc(tr, P0, true));
  show('shipped on 2026', sc(te, P0, true));
  const n = +opt('sample', '12000'), k = Math.max(1, Math.floor(tr.length / n)), sample = tr.filter((_, i) => i % k === 0);
  const toP = (x) => { const P = Object.assign({}, P0); C.KEYS.forEach((kk, i) => { P[kk] = P0[kk] * Math.exp(x[i]); }); P.hookFrom = C.HOOK_FROM; return P; };
  const f = (x) => sc(sample, toP(x), false).J;
  const r = F.nelderMead(f, C.KEYS.map(() => 0), C.KEYS.map(() => 0.08), +opt('evals', '150'));
  const P1 = toP(r.x);
  console.log('refit on 2024-25 (sample ' + sample.length + ', ' + (r.evals || '') + ' evals): ' + C.KEYS.map((kk) => kk + ' ' + P0[kk] + ' -> ' + +P1[kk].toPrecision(4)).join(', '));
  show('refit on 2024-25', sc(tr, P1, true));
  show('refit on 2026 (held out)', sc(te, P1, true));
})();
