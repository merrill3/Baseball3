// Packet P3's JSON and brief (P3.js computes; this formats). Nameless: no IDs, no per-pitcher rows.
'use strict';
const cache = require('./cache');
const { GATE, VARIANTS, BINL, MYS, YS, MINBF, SEED } = require('./P3');

const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const r1 = (x) => (Number.isFinite(x) ? Math.round(x * 10) / 10 : null);
const f2 = (x) => (Number.isFinite(x) ? x.toFixed(2) : '—');
const f3 = (x) => (Number.isFinite(x) ? x.toFixed(3) : '—');
const f1 = (x) => (Number.isFinite(x) ? x.toFixed(1) : '—');
const ci = (c, f) => (c ? '[' + c.map(f || f2).join(', ') + ']' : '');
const CN = { rar: 'rarity', spd: 'velocity (within type)', brk: 'break (within type)', vaa: 'approach angle (within type)', mov: 'movement-for-slot residual' };

// A fitted model as JSON; run-value coefficients also in runs per 100 pitches and per 9 innings (conv = pitches per 9 IP).
function model(m, conv, y) {
  const rv = y === 'rv';
  return { y: rv ? 'run value per pitch, pitcher view (-delta_run_exp), OLS' : 'whiff per swing, logistic', n: m.n, clusters: m.K, mfx: rv ? null : r3(m.mfx),
    coef: Object.keys(m.est).map((k) => ({ x: CN[k] || k, b: r3(m.est[k]), ci: m.ci[k] ? m.ci[k].map(r3) : null, n: m.n,
      per100: rv ? r3(100 * m.est[k]) : r3(100 * m.mfx * m.est[k]), per100_ci: rv ? m.ci[k].map((v) => r3(100 * v)) : m.ci[k].map((v) => r3(100 * m.mfx * v)),
      runs9: rv ? r3(conv * m.est[k]) : null, runs9_ci: rv ? m.ci[k].map((v) => r3(conv * v)) : null })) };
}
const runs9 = (m, conv, k) => ({ v: conv * m.est[k], ci: m.ci[k].map((x) => conv * x), n: m.n, K: m.K });

function build(o, R) {
  const M = R.models, ms = (y, k) => M[y][k], cv = (y, g) => R.conv[y][g];
  const g25 = runs9(ms(2025, 'rv_all'), cv(2025, 'all'), 'rar'), g26 = runs9(ms(2026, 'rv_all'), cv(2026, 'all'), 'rar');
  const floor = Math.min(ms(2025, 'rv_all').K, ms(2026, 'rv_all').K) < GATE.min_clusters;
  const sig = g25.ci[0] > 0 || g25.ci[1] < 0, same = Math.sign(g26.v) === Math.sign(g25.v), big = Math.abs(g25.v) >= GATE.min_runs9;
  const pass = sig && same && big, verdict = floor ? 'inconclusive' : pass ? 'pass' : 'fail';
  const pops = [];
  for (const y of MYS) pops.push({ id: 'ps' + y, unit: 'pitcher-season', filter: y + ', 250+ batters faced and a finite arm angle', n: R.counts[y].pitcher_seasons }, { id: 'sp' + y, unit: 'pitcher-season', filter: y + ', starters (games started >= half of appearances), 250+ BF', n: R.counts[y].sp },
    { id: 'rp' + y, unit: 'pitcher-season', filter: y + ', relievers, 250+ BF', n: R.counts[y].rp }, { id: 'pit' + y, unit: 'pitch', filter: y + ', pitches of the 250+ BF pitchers in the eight types with 100+ of the type, location and run value present', n: R.counts[y].pitches });
  pops.push({ id: 'ps2024', unit: 'pitcher-season', filter: '2024, 250+ BF and a finite arm angle', n: Object.keys(R.P).filter((k) => R.P[k].y === 2024 && R.P[k].pop).length });
  const dist = {}; for (const y of YS) dist[y] = Object.fromEntries(Object.entries(R.dist[y]).map(([h, d]) => [h, { n: d.n, mean: r1(d.mean), sd: r1(d.sd), p: Object.fromEntries(Object.entries(d.p).map(([q, v]) => [q, r1(v)])), bin_share: d.share.map(r3), bin_count: d.count }]));
  const tables = [
    { id: 'slot_dist', cell: 'pitcher-season mean arm angle (deg) by hand, 250+ BF; bins ' + BINL.join(', '), rows: dist },
    ...MYS.map((y) => ({ id: 'given_slot_' + y, cell: 'FF speed (mph), FF induced vertical break (in), sweep (-arm-side break of SL+ST, in) given the slot: p10 / p50 / p90 per bin and r with arm angle; pitcher-seasons 250+ BF and 100+ pitches of the measure', rows: Object.fromEntries(Object.entries(R.given[y]).map(([m, d]) => [m, { n: d.n, r: r3(d.r), ci: d.ci.map(r3), bins: d.bins.map((b) => ({ bin: b.bin, n: b.n, q: b.p ? b.p.map((v) => r1(v)) : null })) }])) })),
    ...MYS.map((y) => ({ id: 'platoon_' + y, cell: 'xwOBA and K-BB per PA, same-handed against opposite-handed batters, by slot bin; gap = opposite minus same (xwOBA) and same minus opposite (K-BB); interval: bootstrap over pitcher-seasons', rows: R.plat[y].map((b) => (b.xw_same === undefined ? { bin: b.bin, n: b.pitchers } : { bin: b.bin, n: b.pitchers, pa_same: b.pa_same, pa_opp: b.pa_opp, xw_same: r3(b.xw_same), xw_opp: r3(b.xw_opp), gap_xw: r3(b.gap_xw), gap_xw_ci: b.gap_xw_ci.map(r3), kbb_same: r3(b.kbb_same), kbb_opp: r3(b.kbb_opp), gap_kbb: r3(b.gap_kbb), gap_kbb_ci: b.gap_kbb_ci.map(r3) })) })),
    { id: 'pitches_per_9', cell: 'pitches per 9 innings (27 outs) by role, the conversion from runs per pitch to runs per 9', rows: Object.fromEntries(MYS.map((y) => [y, { n: R.counts[y].pitcher_seasons, all: r1(R.conv[y].all), sp: r1(R.conv[y].sp), rp: r1(R.conv[y].rp) }])) },
  ];
  const relations = [];
  for (const y of MYS) for (const g of ['all', 'sp', 'rp']) {
    for (const [pre, yy] of [['rv', 'rv'], ['wh', 'wh'], ['rvT', 'rv'], ['whT', 'wh']]) {
      const m = M[y][pre + '_' + g]; if (!m) continue;
      relations.push(Object.assign({ id: pre + '_' + g + '_' + y, season: y, role: g, method: 'cluster bootstrap over pitcher-seasons, ' + 1000 + ' resamples' + (/T$/.test(pre) ? '; coefficients are rarity at TTO 1 (rar1), at TTO 2 (rar2), at TTO 3+ (rar3) and the interactions (d2, d3)' : '') }, model(m, cv(y, g), yy)));
    }
    if (g === 'all') for (const [k, nm] of [['v_pooled', 'pooled'], ['v_arm', 'arm_ctrl'], ['v_alone', 'alone']]) relations.push(Object.assign({ id: 'variant_' + nm + '_' + y, season: y, role: 'all', method: 'variant ' + nm + ', run value, cluster bootstrap' }, model(M[y][k], cv(y, 'all'), 'rv')));
  }
  const gate = { id: 'G-SLOT', question: 'Does rarity of the arm slot carry run value beyond velocity, break, approach angle and the movement the slot makes?', rule: GATE.rule, value: r3(g25.v), ci: g25.ci.map(r3), n: g25.n, clusters: g25.K, season: 2025, verdict,
    replicated: { y2026: { value: r3(g26.v), ci: g26.ci.map(r3), n: g26.n, same_sign: same } },
    sp: Object.fromEntries(MYS.map((y) => { const r = runs9(M[y].rv_sp, cv(y, 'sp'), 'rar'); return [y, { value: r3(r.v), ci: r.ci.map(r3), n: r.n, clusters: r.K }]; })),
    rp: Object.fromEntries(MYS.map((y) => { const r = runs9(M[y].rv_rp, cv(y, 'rp'), 'rar'); return [y, { value: r3(r.v), ci: r.ci.map(r3), n: r.n, clusters: r.K }]; })),
    consequence: 'pass: Arm Slot is priced in the overall by rarity (role-aware, sizes by SP and RP), beyond the physics it makes; fail: the slot is worth only the movement, velocity and approach angle it produces, so it enters through those and as a generation constraint' };
  return { schema: 'b3-audit/1', packet: 'P3', title: 'Arm slot', built: new Date().toISOString().slice(0, 10), code: { commit: o.commit, command: 'node tools/audit.js run P3 --cache=$CACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), seed: SEED, reps: 1000 },
    populations: pops,
    metrics: {
      arm_stability: { def: 'pitcher-season mean arm angle, year to year, 250+ BF both seasons', unit: 'deg', y2y: R.stab.map((x) => ({ from: x.from, to: x.to, r: r3(x.r), n: x.n, ci: x.ci.map(r3) })) },
      arm_parity: { def: 'my pitcher-season mean arm angle against the arm-angle leaderboard', unit: 'deg', rows: Object.fromEntries(YS.map((y) => [y, R.parity[y] ? { r: r3(R.parity[y].r), n: R.parity[y].n, mad: r1(R.parity[y].mad) } : null])) },
      oos_r2: { def: 'run-value model fitted on odd days, R2 on even days, with and without rarity', unit: 'R2', rows: Object.fromEntries(MYS.map((y) => [y, { n: R.oddeven[y].n_even, with: Math.round(R.oddeven[y].with * 1e6) / 1e6, without: Math.round(R.oddeven[y].without * 1e6) / 1e6 }])) },
    },
    relations, tables, targets: [], gates: [gate],
    notes: ['Units: pitcher-seasons (distributions, platoon), pitches (models; clusters are pitcher-seasons). Every estimate carries n.', 'Rarity: -log of a Gaussian KDE (bandwidth 4 deg, batters-faced weights, leave-one-out) of pitcher-season arm angle within hand, then standardized across pitcher-seasons.', 'The league movement model is P2\'s (type means from speed, arm angle, arm angle squared, extension), copied into P3.js; the movement-for-slot residual is the pitcher-type-season residual projected on the type\'s mean break direction, standardized within type.'] };
}

function text(o, R, obj) {
  const G = obj.gates[0], M = R.models, rel = Object.fromEntries(obj.relations.map((r) => [r.id, r]));
  const co = (id, x) => rel[id].coef.find((c) => c.x === x);
  const roleRow = (y, g) => { const m = rel['rv_' + g + '_' + y], w = rel['wh_' + g + '_' + y], c = m.coef.find((z) => z.x === 'rarity'), cw = w.coef.find((z) => z.x === 'rarity'); return `| ${y} | ${g.toUpperCase()} | ${m.clusters} / ${m.n} | ${f3(c.runs9)} ${ci(c.runs9_ci, f3)} | ${f2(c.per100)} ${ci(c.per100_ci)} | ${f2(cw.per100)} ${ci(cw.per100_ci)} |`; };
  const cT = (y, g) => { const m = rel['rvT_' + g + '_' + y], w = rel['whT_' + g + '_' + y], cv = R.conv[y][g], f = (id, k) => m.coef.find((z) => z.x === k); return `| ${y} | ${g.toUpperCase()} | ${['rar1', 'rar2', 'rar3'].map((k) => f3(f(0, k).runs9) + ' ' + ci(f(0, k).runs9_ci, f3)).join(' | ')} | ${f3(f(0, 'd3').runs9)} ${ci(f(0, 'd3').runs9_ci, f3)} | ${f2(w.coef.find((z) => z.x === 'd3').per100)} ${ci(w.coef.find((z) => z.x === 'd3').per100_ci)} |`; };
  const phys = (y) => ['velocity (within type)', 'break (within type)', 'approach angle (within type)', 'movement-for-slot residual', 'rarity'].map((x) => { const a = co('rv_all_' + y, x), b = co('wh_all_' + y, x); return `| ${x} | ${f2(a.per100)} ${ci(a.per100_ci)} | ${f3(a.runs9)} | ${f2(b.per100)} ${ci(b.per100_ci)} |`; }).join('\n');
  const dist = obj.tables[0].rows['2025'];
  const dT = ['R', 'L', 'all'].map((h) => `| ${h} | ${dist[h].n} | ${dist[h].mean} (${dist[h].sd}) | ${[5, 25, 50, 75, 95].map((q) => dist[h].p[q]).join(' / ')} | ${dist[h].bin_share.map((s) => f1(100 * s)).join(' / ')} |`).join('\n');
  const gv = obj.tables.find((t) => t.id === 'given_slot_2025').rows, gT = Object.entries(gv).map(([m, d]) => `| ${m} | ${f2(d.r)} ${ci(d.ci)} (${d.n}) | ${d.bins.map((b) => (b.q ? b.q.join('/') + ' (' + b.n + ')' : '— (' + b.n + ')')).join(' | ')} |`).join('\n');
  const pl = (y) => obj.tables.find((t) => t.id === 'platoon_' + y).rows.map((b) => (b.xw_same === undefined ? `| ${b.bin} | ${b.n} | too few | | | |` : `| ${b.bin} | ${b.n} / ${b.pa_same + b.pa_opp} | ${f3(b.xw_same)} / ${f3(b.xw_opp)} | ${f3(b.gap_xw)} ${ci(b.gap_xw_ci, f3)} | ${f3(b.kbb_same)} / ${f3(b.kbb_opp)} | ${f3(b.gap_kbb)} ${ci(b.gap_kbb_ci, f3)} |`)).join('\n');
  const vT = ['pooled', 'arm_ctrl', 'alone'].map((v, i) => { const a = co('variant_' + v + '_2025', 'rarity'), b = co('variant_' + v + '_2026', 'rarity'); return `| ${VARIANTS[i][1]} | ${f3(a.runs9)} ${ci(a.runs9_ci, f3)} | ${f3(b.runs9)} ${ci(b.runs9_ci, f3)} | ${a.n} |`; }).join('\n');
  const oe = obj.metrics.oos_r2.rows;
  return `# P3 · Arm slot
Packet P3 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · seed ${SEED} · runtime ${Math.round(R.ms / 1000)} s

**Answer.** **G-SLOT: ${G.verdict}.** Rarity at +1 SD is worth ${f3(G.value)} ${ci(G.ci, f3)} runs per 9 innings in 2025 (${G.n} pitches, ${G.clusters} pitcher-seasons; positive = better for the pitcher) and ${f3(G.replicated.y2026.value)} ${ci(G.replicated.y2026.ci, f3)} in 2026 (${G.replicated.y2026.n} pitches). Starters ${f3(G.sp[2025].value)} ${ci(G.sp[2025].ci, f3)} (2025, ${G.sp[2025].clusters} pitcher-seasons), ${f3(G.sp[2026].value)} (2026); relievers ${f3(G.rp[2025].value)} ${ci(G.rp[2025].ci, f3)} (${G.rp[2025].clusters}), ${f3(G.rp[2026].value)} (2026). (Reading: see "What it changes".)

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| G-SLOT | ${G.rule} | ${f3(G.value)} ${ci(G.ci, f3)} runs/9 (n ${G.n} pitches, ${G.clusters} pitcher-seasons) | ${f3(G.replicated.y2026.value)} ${ci(G.replicated.y2026.ci, f3)} (n ${G.replicated.y2026.n}); same sign: ${G.replicated.y2026.same_sign} | ${G.verdict} |

**Rarity by role** (primary model; clusters = pitcher-seasons / pitches; runs per 9 innings and per 100 pitches at +1 SD of rarity; whiff in points per swing; 95% cluster-bootstrap intervals).

| Season | Role | n (clusters / pitches) | Runs/9 | Runs/100 pitches | Whiff pts/100 swings |
|---|---|---|---|---|---|
${MYS.flatMap((y) => ['all', 'sp', 'rp'].map((g) => roleRow(y, g))).join('\n')}

**Pitch-level model, 2025, all pitchers 250+ BF** (standardized: per +1 SD; run value in pitcher's favor per 100 pitches, whiff in points per 100 swings).

| Term | Runs/100 pitches | Runs/9 | Whiff pts/100 swings |
|---|---|---|---|
${phys(2025)}

Out of sample (fit on odd days, R² on even days, n ${oe['2025'].n} pitches): run-value model with rarity ${oe['2025'].with}, without ${oe['2025'].without}.

**Pre-set variants** (rarity, runs/9, all pitchers).

| Variant | 2025 | 2026 | n (2025 pitches) |
|---|---|---|---|
${vT}

**Rarity × time through the order** (runs/9 at +1 SD of rarity at each look; interaction d3 = the TTO3+ effect minus the first look; a faster decay is a negative d3 when rarity helps).

| Season | Role | TTO 1 | TTO 2 | TTO 3+ | d3 (runs/9) | d3 whiff pts/100 swings |
|---|---|---|---|---|---|---|
${MYS.flatMap((y) => ['all', 'sp', 'rp'].map((g) => cT(y, g))).join('\n')}

**The slot's distribution, 2025** (pitcher-seasons 250+ BF; mean (SD) and percentiles 5/25/50/75/95 of arm angle in degrees; share % in bins ${BINL.join(' / ')}). Stability year to year: ${obj.metrics.arm_stability.y2y.map((x) => f2(x.r) + ' ' + ci(x.ci) + ' (n ' + x.n + ')').join('; ')}. Parity with the leaderboard (2025): r ${f3(obj.metrics.arm_parity.rows['2025'].r)}, n ${obj.metrics.arm_parity.rows['2025'].n}, mean absolute difference ${obj.metrics.arm_parity.rows['2025'].mad}°.

| Hand | n | Mean (SD) | Percentiles | Bin shares % |
|---|---|---|---|---|
${dT}

**Velocity, ride and sweep given the slot, 2025** (r with arm angle [95%] (n); then p10/p50/p90 (n) in the bins ${BINL.join(', ')}).

| Measure | r | ${BINL.join(' | ')} |
|---|---|---|---|---|---|---|
${gT}

**Platoon by slot bin** (pitcher-seasons / PAs; xwOBA same / opposite hand; gap = opposite − same; K−BB per PA same / opposite; gap = same − opposite).

2025:

| Bin | n | xwOBA | Gap | K−BB | Gap |
|---|---|---|---|---|---|
${pl(2025)}

2026:

| Bin | n | xwOBA | Gap | K−BB | Gap |
|---|---|---|---|---|---|
${pl(2026)}

**What it changes in Phase 2.** (see below)
**Caveats.** (see below)
**Reproduce.** \`node tools/audit.js run P3 --cache=$CACHE\` (about ${Math.round(R.ms / 60000)} min; needs the cache and armangle_YYYY.csv).
`;
}

function write(o, R) {
  const obj = build(o, R);
  return require('./report').write('P3', obj, text(o, R, obj));
}
module.exports = { write, build };
