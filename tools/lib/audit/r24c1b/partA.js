// R2.4c1b part A (fork.md 4.2-4.4) on 73-75: each key's arms, per-unit effects, its best point inside its solve range (R_A smallest
// with no held number broken; linear in the key through its low arm, the head and its high arm), the reach test; the prototype grids.
//   node partA.js            -> out/partA.json, out/partA.md (choices on 73-75 only)
//   node partA.js --fork     -> adds A's 91-93 batch reading (second use of 91-93) and the branch, out/partA-fork.json / .md
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const S = [73, 74, 75], F = [91, 92, 93];
const HD = JSON.parse(fs.readFileSync(path.join(X.OUT, 'head.json'), 'utf8'));
const KEYS = [
  ['batSd', 3.8, 1.9, 5.7, null], ['collision', 0.2277, 0.11385, 0.34155, 'runs'], ['offLoss', 0.34, 0.17, 0.51, 'runs'],
  ['offPow', 2.25, 1.125, 3.375, 'hr'], ['timeLoss', 0.245, 0.1225, 0.3675, null], ['evSd', 2.5, 1.25, 3.75, null],
  ['batCap', 2.5, 1.25, 3.75, null], ['barLoss', 0.135, 0.0675, 0.2025, 'runs'], ['barPow', 1.8, 0.9, 2.7, null],
  ['locLoss', 0, null, 0.02, null], ['soft', 0.89, 0.445, 1.335, 'runs']
];
const armOf = (k, v) => k + '@' + v;
const TGT = ['ev_95_105', 'ev_110p', 'gb_ev_95_105'];
const HELD = ['runs', 'hr', 'k_pct', 'bb_pct', 'doubles', 'triples', 'gidp', 'earned_share'];
const READ = ['ev_mean', 'hard_pct', 'barrel_pct', 'sq_pct', 'maxev_mean', 'mis_mean', 'mis30', 'foul_ev', 'foul_95', 'fast75', 'weakfb_hit', 'bloop_hit',
  'lg_soft_gb', 'lg_hard_gb', 'lg_liners', 'lg_hard_fb', 'hr_la_lt20', 'hr_la_20_25', 'hr_la_25_30', 'hr_la_30_35', 'hr_la_35p', 'babip_ld', 'babip', 'avg', 'slg',
  'pitches_per_pa', 'foul_share', 'opp_fb_hr', 'mix_gb', 'mix_ld', 'mix_fb', 'mix_pu', 'mean_la', 'seconds'];
const cellsA = HD.cells.A;
const RA = (m) => cellsA.reduce((s, c) => s + ((m[c.id] - c.centre) / c.w) ** 2, 0);
// the single arms that feed the pooled SE (fork.md 3): every key arm and prototype grid arm with all three seeds
function singleArms() {
  const a = [];
  for (const [k, , lo, hi] of KEYS) for (const v of [lo, hi]) if (v !== null && S.every((s) => X.has(armOf(k, v), s))) a.push(armOf(k, v));
  for (const v of [0.8, 0.85, 0.9, 0.95]) if (S.every((s) => X.has('pA@' + v, s))) a.push('pA@' + v);
  for (const v of [100, 105, 110]) if (S.every((s) => X.has('pAcap@' + v, s))) a.push('pAcap@' + v);
  return a;
}
function main() {
  const head = X.armMean('head', S).mean, arms = singleArms();
  const ALL = TGT.concat(HELD, READ, cellsA.map((c) => c.id));
  const SE = {}; for (const k of ALL) SE[k] = X.pooledSE(arms, 'head', S, k);
  const band = (k) => X.band(k);
  // held test (fork.md 3): broken if outside its band and moved away (or out) by more than 2 SE
  const heldBroken = (k, v) => {
    const b = band(k), h = head[k], se = SE[k].se;
    if (v >= b.lo && v <= b.hi) return false;
    if (h >= b.lo && h <= b.hi) return Math.min(Math.abs(v - b.lo), Math.abs(v - b.hi)) > 2 * se; // left the band
    return Math.abs(v - b.centre) - Math.abs(h - b.centre) > 2 * se; // moved away from it
  };
  const tgtOk = (k, v) => { const b = band(k), r = HD.targets[k]; if (r.under) return (v - head[k]) / (b.centre - head[k]) >= 0.8; return v >= b.lo && v <= b.hi; };
  const out = { pooled: { arms: arms.length, df: SE.ev_95_105.df }, keys: {}, proto: {} };
  const R0 = RA(head);
  for (const [k, hv, lo, hi, fitted] of KEYS) {
    if (!S.every((s2) => X.has(armOf(k, hi), s2) && (lo === null || X.has(armOf(k, lo), s2)))) continue;
    const L = lo === null ? null : X.armMean(armOf(k, lo), S).mean, Hh = X.armMean(armOf(k, hi), S).mean;
    const pts = [[hv, head]]; if (L) pts.unshift([lo, L]); pts.push([hi, Hh]);
    const at = (v, q) => { // piecewise-linear through the arms
      for (let i = 0; i < pts.length - 1; i++) { const [a, ma] = pts[i], [b, mb] = pts[i + 1]; if (v <= b || i === pts.length - 2) { const u = (v - a) / (b - a); return ma[q] + u * (mb[q] - ma[q]); } }
    };
    const per = {}; for (const q of ALL) per[q] = (Hh[q] - (L ? L[q] : head[q])) / (hi - (L ? lo : hv));
    // solve range: the arms' bound, narrowed for a fitted key to where its fitted number (runs or HR) stays in its band
    let sLo = L ? lo : hv, sHi = hi;
    if (fitted) {
      const b = band(fitted), ok = (v) => { const y = at(v, fitted); return y >= b.lo && y <= b.hi; };
      const grid = Array.from({ length: 201 }, (_, i) => sLo + (sHi - sLo) * i / 200), inside = grid.filter(ok);
      if (inside.length) { sLo = Math.min(...inside, hv); sHi = Math.max(...inside, hv); } else { sLo = hv; sHi = hv; }
    }
    let best = null;
    for (let i = 0; i <= 80; i++) {
      const v = sLo + (sHi - sLo) * i / 80, m = {}; for (const q of ALL) m[q] = at(v, q);
      const broken = HELD.filter((q) => heldBroken(q, m[q])), r = RA(m);
      if (broken.length) continue;
      if (!best || r < best.R) best = { v, R: r, m };
    }
    const reach = !!best && tgtOk('ev_95_105', best.m.ev_95_105) && tgtOk('ev_110p', best.m.ev_110p) && best.R <= 0.5 * R0;
    const arm = (m) => ({ R: RA(m), t: Object.fromEntries(TGT.concat(HELD, READ).map((q) => [q, m[q]])) });
    out.keys[k] = { head: hv, lo, hi, fitted, solve: [sLo, sHi], low: L ? arm(L) : null, high: arm(Hh), per: Object.fromEntries(TGT.concat(HELD, READ).map((q) => [q, per[q]])),
      best: best ? { v: best.v, R: best.R, t: Object.fromEntries(TGT.concat(HELD).map((q) => [q, best.m[q]])) } : null, reach,
      // the change from the low arm to the high arm on the histogram (pp of balls in play), and each held number's
      dCells: Object.fromEntries(cellsA.map((c) => [c.id, Hh[c.id] - (L ? L[c.id] : head[c.id])])) };
  }
  for (const [form, vals] of [['pA', [0.8, 0.85, 0.9, 0.95]], ['pAcap', [100, 105, 110]]]) {
    out.proto[form] = {};
    for (const v of vals) { if (!S.every((s) => X.has(form + '@' + v, s))) continue; const m = X.armMean(form + '@' + v, S).mean; out.proto[form][v] = { R: RA(m), t: Object.fromEntries(TGT.concat(HELD, READ).map((q) => [q, m[q]])), broken: HELD.filter((q) => heldBroken(q, m[q])), tgt: TGT.map((q) => tgtOk(q, m[q])) }; }
  }
  // extra prototype arms already run (the refined point, the companion): any arm named pA@/pAcap@ with three seeds not in the grids
  const dir = path.join(X.OUT, 'arms');
  out.extra = {};
  for (const a of fs.readdirSync(dir)) if (/^pA(cap)?@/.test(a) && !/^pA@(0\.8|0\.85|0\.9|0\.95)$/.test(a) && !/^pAcap@(100|105|110)$/.test(a) && S.every((s) => X.has(a, s))) {
    const m = X.armMean(a, S).mean; out.extra[a] = { R: RA(m), t: Object.fromEntries(TGT.concat(HELD, READ).map((q) => [q, m[q]])), broken: HELD.filter((q) => heldBroken(q, m[q])), tgt: TGT.map((q) => tgtOk(q, m[q])) };
  }
  out.R0 = R0; out.head = Object.fromEntries(TGT.concat(HELD, READ).map((q) => [q, head[q]])); out.SE = Object.fromEntries(TGT.concat(HELD, READ).map((q) => [q, SE[q].se]));
  out.cellSE = Object.fromEntries(cellsA.map((c) => [c.id, SE[c.id].se]));
  fs.writeFileSync(path.join(X.OUT, 'partA.json'), JSON.stringify(out, null, 1) + '\n');
  return out;
}
module.exports = { heldRule: true, main, KEYS, RA, TGT, HELD, READ };
if (require.main === module) {
  const o = main();
  const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
  let md = `# R2.4c1b part A on 73–75 (pooled paired SE over ${o.pooled.arms} single arms, ${o.pooled.df} df)\n\nR_A at the head ${f(o.R0, 1)}.\n\n`;
  md += '| key | arms | Δ ev_95_105 | Δ ev_110p | Δ gb_ev_95_105 | Δ runs | Δ HR | R_A low / high | solve range | best point | R_A there | reaches |\n|---|---|---|---|---|---|---|---|---|---|---|---|\n';
  for (const k in o.keys) { const K = o.keys[k], lo = K.low ? K.low : { R: o.R0, t: o.head }; const d = (q) => f(K.high.t[q] - lo.t[q], q === 'hr' || q === 'runs' ? 3 : 2);
    md += `| \`${k}\` | ${K.lo === null ? 'head' : K.lo} / ${K.hi} | ${d('ev_95_105')} | ${d('ev_110p')} | ${d('gb_ev_95_105')} | ${d('runs')} | ${d('hr')} | ${f(lo.R, 0)} / ${f(K.high.R, 0)} | ${f(K.solve[0], 4)}–${f(K.solve[1], 4)} | ${K.best ? f(K.best.v, 4) : 'none'} | ${K.best ? f(K.best.R, 0) : '—'} | ${K.reach ? '**yes**' : 'no'} |\n`; }
  md += '\n(± SE of a three-seed mean difference: ev_95_105 ' + f(o.SE.ev_95_105, 3) + ', ev_110p ' + f(o.SE.ev_110p, 3) + ', gb_ev_95_105 ' + f(o.SE.gb_ev_95_105, 3) + ', runs ' + f(o.SE.runs, 3) + ', HR ' + f(o.SE.hr, 3) + '.)\n\n';
  md += '## Prototype grids (73–75)\n\n| arm | R_A | ev_95_105 | ev_110p | gb_ev_95_105 | runs | HR | K % | doubles | targets in | held broken |\n|---|---|---|---|---|---|---|---|---|---|---|\n';
  const pr = (a, P) => `| \`${a}\` | ${f(P.R, 0)} | ${f(P.t.ev_95_105, 2)} | ${f(P.t.ev_110p, 2)} | ${f(P.t.gb_ev_95_105, 2)} | ${f(P.t.runs, 3)} | ${f(P.t.hr, 3)} | ${f(P.t.k_pct, 2)} | ${f(P.t.doubles, 3)} | ${P.tgt.map((x) => (x ? 'y' : 'n')).join('')} | ${P.broken.join(', ') || '—'} |\n`;
  md += `| head | ${f(o.R0, 0)} | ${f(o.head.ev_95_105, 2)} | ${f(o.head.ev_110p, 2)} | ${f(o.head.gb_ev_95_105, 2)} | ${f(o.head.runs, 3)} | ${f(o.head.hr, 3)} | ${f(o.head.k_pct, 2)} | ${f(o.head.doubles, 3)} | | |\n`;
  for (const form in o.proto) for (const v in o.proto[form]) md += pr(form + '@' + v, o.proto[form][v]);
  for (const a in o.extra) md += pr(a, o.extra[a]);
  fs.writeFileSync(path.join(X.OUT, 'partA.md'), md); console.log(md);
}
