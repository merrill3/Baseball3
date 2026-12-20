// R2.4c1b part C, part 2 (fork.md 6.3) on 73-75: each key's arms on A's chosen arm (C's reach is read there) and on the head (beside);
// per-unit effects; each key's best point inside its range (the liners' BABIP nearest its band with the hard fly balls' ledger group and
// doubles not moved away by more than 2 SE and no held number broken; linear through the low arm, the base and the high arm).
//   node partC.js BASE   -> out/partC.json, out/partC.md
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const PA = require('./partA');
const S = [73, 74, 75];
const [BASE] = process.argv.slice(2);
const HD = JSON.parse(fs.readFileSync(path.join(X.OUT, 'head.json'), 'utf8'));
const KEYS = [['ofReact', 1, 0.5, 1.5], ['route', 0.915, 0.83, 1.0], ['catchAt', 0.045, 0.0225, 0.0675], ['ofDeep', 1, 0.5, 1.5], ['catchSd', 0.09, 0.045, 0.135]];
const cellsC = HD.cells.C;
const RC = (m) => cellsC.reduce((s, c) => s + ((m[c.id] - c.centre) / c.w) ** 2, 0);
const TGT = ['babip_ld', 'lg_liners'], CO = ['lg_hard_fb', 'doubles'], HELD = PA.HELD;
const READ = ['babip', 'runs', 'triples', 'babip_fb', 'babip_pu', 'lg_soft_gb', 'lg_hard_gb', 'weakfb_hit', 'bloop_hit', 'errors', 'sb', 'seconds', 'hr'];
const NAME = { 'route@1': 'route@1.0' };
const armOn = (base, kv) => { kv = NAME[kv] || kv; return base === 'head' ? kv : base + '+' + kv; };
// the pooled SE over every c1b single arm (part A's keys and grids on the head; part C's keys on both bases, paired with their base)
function pooled(k) {
  let ss = 0, df = 0;
  const add = (arm, base) => { if (!S.every((s) => X.has(arm, s) && X.has(base, s))) return; const d = X.paired(arm, base, S, k); if (d.some((x) => !X.fin(x))) return; const m = X.mean(d); ss += d.reduce((a, x) => a + (x - m) ** 2, 0); df += 2; };
  for (const [kk, , lo, hi] of PA.KEYS) for (const v of [lo, hi]) if (v !== null) add(kk + '@' + v, 'head');
  for (const v of [0.8, 0.85, 0.9, 0.95]) add('pA@' + v, 'head'); for (const v of [100, 105, 110, 102.5]) add('pAcap@' + v, 'head');
  for (const [kk, , lo, hi] of KEYS) for (const v of [lo, hi]) { add(kk + '@' + v, 'head'); add(armOn(BASE, kk + '@' + v), BASE); }
  return { se: df ? Math.sqrt(ss / df / 3) : NaN, df };
}
const ALL = TGT.concat(CO, HELD, READ, cellsC.map((c) => c.id));
const SE = {}; for (const k of ALL) SE[k] = pooled(k);
function keyOn(base) {
  const b = X.armMean(base, S).mean, out = {};
  for (const [k, hv, lo, hi] of KEYS) {
    if (!S.every((s) => X.has(armOn(base, k + '@' + lo), s) && X.has(armOn(base, k + '@' + hi), s))) continue;
    const L = X.armMean(armOn(base, k + '@' + lo), S).mean, H = X.armMean(armOn(base, k + '@' + hi), S).mean;
    const pts = [[lo, L], [hv, b], [hi, H]];
    const at = (v, q) => { const i = v <= hv ? 0 : 1; const [a, ma] = pts[i], [c, mc] = pts[i + 1]; return ma[q] + (v - a) / (c - a) * (mc[q] - ma[q]); };
    const bandLD = X.band('babip_ld');
    let best = null;
    for (let i = 0; i <= 80; i++) {
      const v = lo + (hi - lo) * i / 80, m = {}; for (const q of ALL) m[q] = at(v, q);
      const away = (q) => { const bd = X.band(q), d0 = Math.abs(b[q] - bd.centre) - bd.half, d1 = Math.abs(m[q] - bd.centre) - bd.half; return Math.max(0, d1) - Math.max(0, d0) > 2 * SE[q].se; };
      const brokenHeld = HELD.filter((q) => q !== 'doubles' && away(q)), coAway = CO.filter(away);
      if (brokenHeld.length || coAway.length) continue;
      const dist = Math.abs(m.babip_ld - bandLD.centre);
      if (!best || dist < best.dist) best = { v, dist, m };
    }
    const reach = !!best && best.m.babip_ld >= bandLD.lo && best.m.babip_ld <= bandLD.hi;
    const pick = (m) => Object.fromEntries(TGT.concat(CO, HELD, READ).map((q) => [q, m[q]]));
    out[k] = { lo, hi, head: hv, low: Object.assign(pick(L), { RC: RC(L) }), high: Object.assign(pick(H), { RC: RC(H) }),
      per: Object.fromEntries(TGT.concat(CO, HELD, READ).map((q) => [q, (H[q] - L[q]) / (hi - lo)])),
      best: best ? { v: best.v, t: pick(best.m), RC: RC(best.m) } : null, reach };
  }
  return { base, b: Object.assign(Object.fromEntries(TGT.concat(CO, HELD, READ).map((q) => [q, b[q]])), { RC: RC(b) }), keys: out };
}
const res = { base: BASE, SE: Object.fromEntries(TGT.concat(CO, HELD, READ).map((q) => [q, SE[q].se])), df: SE.babip_ld.df, onA: keyOn(BASE), onHead: keyOn('head') };
fs.writeFileSync(path.join(X.OUT, 'partC.json'), JSON.stringify(res, null, 1) + '\n');
const f = (x, d) => (X.fin(x) ? x.toFixed(d) : '—');
let md = `# R2.4c1b part C, part 2 on 73–75 (pooled paired SE, ${res.df} df)\n\n`;
for (const R of [res.onA, res.onHead]) {
  md += `## On \`${R.base}\`: liners' BABIP ${f(R.b.babip_ld, 3)}, liners' ledger ${f(R.b.lg_liners, 3)}, hard fly balls' ledger ${f(R.b.lg_hard_fb, 3)}, doubles ${f(R.b.doubles, 3)}, R_C ${f(R.b.RC, 0)}\n\n`;
  md += '| key | arms | Δ babip_ld | Δ lg_liners | Δ lg_hard_fb | Δ doubles | Δ runs | Δ triples | best point | babip_ld there | reaches |\n|---|---|---|---|---|---|---|---|---|---|---|\n';
  for (const k in R.keys) { const K = R.keys[k], d = (q, n) => f(K.high[q] - K.low[q], n);
    md += `| \`${k}\` | ${K.lo} / ${K.hi} | ${d('babip_ld', 3)} | ${d('lg_liners', 3)} | ${d('lg_hard_fb', 3)} | ${d('doubles', 3)} | ${d('runs', 3)} | ${d('triples', 3)} | ${K.best ? f(K.best.v, 4) : 'none'} | ${K.best ? f(K.best.t.babip_ld, 3) : '—'} | ${K.reach ? '**yes**' : 'no'} |\n`; }
  md += '\n';
}
md += `(± SE of a three-seed mean difference: babip_ld ${f(res.SE.babip_ld, 4)}, lg_liners ${f(res.SE.lg_liners, 4)}, lg_hard_fb ${f(res.SE.lg_hard_fb, 4)}, doubles ${f(res.SE.doubles, 4)}, runs ${f(res.SE.runs, 3)}.)\n`;
fs.writeFileSync(path.join(X.OUT, 'partC.md'), md); console.log(md);
