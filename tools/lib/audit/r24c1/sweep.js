// R2.4c1 step 3 and 5's model (fork.md sections 5, 7, 8, 9): the single arms' paired differences against the head (73-75), the
// pooled SE per measure, each lever's per-unit effect, the fitted keys' solve bounds, and the pair-arm rule.
//   node sweep.js [--pairs]   -> out/sweep.json, out/sweep.md (and, with --pairs, the two pair arms by the formula)
'use strict';
const fs = require('fs'), path = require('path');
const { OUT, TARGETS, HELD, READ, has, armSeed, mean } = require('./lib');
const { LEVERS } = require('./arms');
const BANDS = JSON.parse(fs.readFileSync(path.join(OUT, 'bands.json'), 'utf8'));
const HEAD = JSON.parse(fs.readFileSync(path.join(OUT, 'head.json'), 'utf8'));
const SINGLES = [['attack', 5.175, 15.525, 10.35], ['depthPull', 0.5, 1.5, 1], ['sprayLA', 0.33, 0.99, 0.66], ['sprayTop', 0.205, 0.615, 0.41],
  ['pullAt0', -8.5, -25.5, -17], ['pathPull', 0.969, 2.907, 1.938], ['sprayAng', -0.25, 0.25, 0], ['reach', 0.5, 1.5, 1], ['depthLoss', 0.5, 1.5, 1],
  ['depthLA', 0.5, 1.5, 1], ['launchCurve', 0.0878, 0.2634, 0.1756], ['launchCurveUnder', 0.083, 0.249, 0.166], ['launchSd', 5.6175, 16.8525, 11.235],
  ['liftFull', 40, 48.5, 43.3], ['infReact', 0.5, 1.5, 1], ['infXfer', 0.5, 1.5, 1], ['wallBack', 0.05, 0.15, 0.1], ['ofDeep', 0.5, 1.5, 1]];
const FITTED = { attack: 'mean_la', launchCurve: 'mix_pu', launchCurveUnder: 'mix_pu', launchSd: 'la_sd', depthLoss: 'opp100', infReact: 'babip_gb', infXfer: 'babip_gb' };
const SEEDS = [73, 74, 75];
const IDS = TARGETS.concat(HELD, READ);
const cut = HEAD.cut;
const headSeed = {}; for (const s of SEEDS) headSeed[s] = armSeed('head', s, cut);
const armDiffs = (arm) => {
  const d = {};
  for (const s of SEEDS) { if (!has(arm, s, 'season')) return null; }
  const ms = SEEDS.map((s) => armSeed(arm, s, cut));
  for (const id of IDS) { const xs = SEEDS.map((s, i) => ms[i][id] - headSeed[s][id]); if (xs.every(Number.isFinite)) d[id] = xs; }
  return { d, ms };
};
function main() {
  const arms = {};
  for (const [lv, lo, hi] of SINGLES) for (const v of [lo, hi]) { const a = lv + '@' + v; const r = armDiffs(a); if (r) arms[a] = Object.assign(r, { lever: lv, v }); }
  // pooled variance per measure over all single arms (fork.md 7)
  const pooled = {};
  for (const id of IDS) {
    let ss = 0, df = 0;
    for (const a in arms) { const xs = arms[a].d[id]; if (!xs) continue; const m = mean(xs); ss += xs.reduce((q, x) => q + (x - m) ** 2, 0); df += xs.length - 1; }
    if (df) pooled[id] = { var: ss / df, df, se3: Math.sqrt(ss / df / 3) };
  }
  const levers = {};
  for (const [lv, lo, hi, v0] of SINGLES) {
    const A = arms[lv + '@' + lo], B = arms[lv + '@' + hi]; if (!A || !B) continue;
    const L = { lo, hi, head: v0, range: hi - lo, perUnit: {}, se: {}, curv: {}, dlo: {}, dhi: {}, std: {} };
    for (const id of IDS) {
      if (!A.d[id] || !B.d[id] || !pooled[id]) continue;
      const ml = mean(A.d[id]), mh = mean(B.d[id]);
      L.dlo[id] = ml; L.dhi[id] = mh;
      L.perUnit[id] = (mh - ml) / (hi - lo); L.se[id] = Math.SQRT2 * pooled[id].se3 / Math.abs(hi - lo); L.curv[id] = (mh + ml) / 2;
      if (BANDS[id] && BANDS[id].half) L.std[id] = L.perUnit[id] * (hi - lo) / BANDS[id].half;
    }
    // the solve's bounds (fork.md 5): fitted keys narrowed by their fitted number
    let slo = Math.min(lo, hi), shi = Math.max(lo, hi);
    const fn = FITTED[lv];
    if (fn && BANDS[fn]) {
      const b = BANDS[fn], h = HEAD.fit[fn].mean, inside = h >= b.lo && h <= b.hi;
      const side = (vEnd, dEnd) => { // the narrowed end on one side
        const slope = dEnd / (vEnd - v0); if (!Number.isFinite(slope) || slope === 0) return vEnd;
        const at = (y) => v0 + (y - h) / slope;
        const yEnd = h + dEnd;
        if (inside) { if (yEnd > b.hi) return at(b.hi); if (yEnd < b.lo) return at(b.lo); return vEnd; }
        const toward = (h > b.hi && dEnd < 0) || (h < b.lo && dEnd > 0);
        return toward ? vEnd : v0;
      };
      const eLo = side(lo, L.dlo[fn]), eHi = side(hi, L.dhi[fn]);
      slo = Math.min(eLo, eHi, v0); shi = Math.max(eLo, eHi, v0);
      L.fitted = { number: fn, band: [b.lo, b.hi], head: h, atLo: h + L.dlo[fn], atHi: h + L.dhi[fn], inside };
    }
    L.solveLo = slo; L.solveHi = shi;
    levers[lv] = L;
  }
  const res = { cut, pooled, levers, arms: Object.fromEntries(Object.entries(arms).map(([a, r]) => [a, { lever: r.lever, v: r.v, d: r.d }])) };
  // the pair rule (fork.md 8)
  if (process.argv.includes('--pairs')) res.pairs = pairs(levers);
  fs.writeFileSync(path.join(OUT, 'sweep.json'), JSON.stringify(res, null, 1) + '\n');
  return res;
}
function pairs(levers) {
  const m = {}; for (const t of TARGETS) if (HEAD.decidability[t]) m[t] = HEAD.decidability[t].miss;
  const top = {};
  for (const t in m) { let best = null; for (const lv in levers) { const e = levers[lv].std[t]; if (!Number.isFinite(e) || (t.startsWith('ifh') && !levers[lv].dlo[t] && levers[lv].dlo[t] !== 0)) continue; if (!best || Math.abs(e) > Math.abs(best.e)) best = { lv, e }; } top[t] = best; }
  const ts = Object.keys(m), cand = [];
  for (let i = 0; i < ts.length; i++) for (let j = i + 1; j < ts.length; j++) {
    const t1 = ts[i], t2 = ts[j], L1 = top[t1], L2 = top[t2]; if (!L1 || !L2 || L1.lv === L2.lv) continue;
    const dir1 = -Math.sign(m[t1]) * Math.sign(L1.e), dir2 = -Math.sign(m[t2]) * Math.sign(L2.e);
    const e12 = levers[L1.lv].std[t2], e21 = levers[L2.lv].std[t1];
    const worse2 = Number.isFinite(e12) && Math.sign(dir1 * e12) === Math.sign(m[t2]) && e12 !== 0;
    const worse1 = Number.isFinite(e21) && Math.sign(dir2 * e21) === Math.sign(m[t1]) && e21 !== 0;
    if (!(worse1 || worse2)) continue;
    cand.push({ t1, t2, sum: Math.abs(m[t1]) + Math.abs(m[t2]), eff: Math.abs(L1.e) + Math.abs(L2.e), L1: L1.lv, L2: L2.lv, dir1, dir2, worse1, worse2 });
  }
  cand.sort((a, b) => b.sum - a.sum || b.eff - a.eff);
  const out = [];
  for (const c of cand) {
    if (out.length === 2) break;
    if (out.length === 1 && [out[0].t1, out[0].t2].some((t) => t === c.t1 || t === c.t2)) continue;
    const at = (lv, dir) => (dir > 0 ? Math.max(levers[lv].lo, levers[lv].hi) : Math.min(levers[lv].lo, levers[lv].hi));
    c.arm = c.L1 + '@' + at(c.L1, c.dir1) + '+' + c.L2 + '@' + at(c.L2, c.dir2);
    out.push(c);
  }
  return { miss: m, top, chosen: out, candidates: cand.length };
}
module.exports = { main, SINGLES, FITTED };
if (require.main === module) {
  const r = main();
  console.log('arms', Object.keys(r.arms).length, 'levers', Object.keys(r.levers).length);
  if (r.pairs) console.log(JSON.stringify(r.pairs.chosen, null, 1));
}
