// Packet P2's JSON and brief (tools/lib/audit/P2.js computes; this file only formats). Nameless: no IDs, no per-pitcher rows.
'use strict';
const S = require('../stats');
const cache = require('./cache');
const { GATE, VARIANTS, TYPES, GROUPS } = require('./P2');

const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const r1 = (x) => (Number.isFinite(x) ? Math.round(x * 10) / 10 : null);
const f2 = (x) => (Number.isFinite(x) ? x.toFixed(2) : '—');
const ci3 = (c) => (c ? c.map(r3) : null);
const relJ = (x) => (x ? { r: r3(x.r), n: x.n, ci: ci3(x.ci) } : null);
const NAME = { v: 'vertical (induced vertical break)', h: 'arm-side (horizontal break)', s: 'spin rate' };
const gJ = (g) => ({ med: r3(g.med), med_ci: ci3(g.med_ci), share: r3(g.share), share_ci: ci3(g.share_ci), n: g.n, npairs: g.npairs, structure: g.structure,
  groups: Object.fromEntries(Object.entries(g.groups).map(([k, x]) => [k, { med: r3(x.med), share: r3(x.share), n: g.n,
    pairs: x.pairs.map((p) => ({ a: p.a, b: p.b, r: r3(p.r), n: p.n })), loadings: x.loadings.map((l) => ({ v: l.v, l: r3(l.l) })) }])) });

function build(o, X) {
  const { Mo, gate, mats, sf, rel, LD, ASP, counts } = X, P = gate.primary;
  const pops = [{ id: 'type25', unit: 'pitcher-season', filter: '2025, any pitcher with 100+ pitches of a type (n = pitchers with 100+ pitches of at least one of the eight types)', n: P.n }];
  for (const y of ['2024', '2026']) pops.push({ id: 'type' + y.slice(2), unit: 'pitcher-season', filter: y + ', as type25', n: gate.variants['y' + y].n });
  pops.push({ id: 'p1pop25', unit: 'pitcher-season', filter: '2025, 250+ batters faced (P1\'s population)', n: gate.variants.p1_pop.n });
  const robust = Object.values(gate.variants).every((v) => v.structure === P.structure);
  const verdict = P.structure === 'A' ? 'pass' : 'fail';
  const g = { id: 'G-MOV', question: 'Movement structure A (pitcher-level Ride / Break / Gyro) or B (per-pitch shape on a pitcher-level spin capacity)?',
    rule: GATE.rule, value: r3(P.med), ci: ci3(P.med_ci), share: r3(P.share), share_ci: ci3(P.share_ci), n: P.n, npairs: P.npairs, season: 2025, verdict,
    replicated: { y2024: gate.variants.y2024.structure, y2026: gate.variants.y2026.structure, robust_all_variants: robust },
    consequence: 'pass (A): three pitcher-level sub-ratings plus a small per-pitch Mastery; fail (B): a pitcher-level spin capacity, with Ride / Break / Gyro as each pitch\'s shape coordinates and Mastery carrying the per-pitch residual' };
  const models = [];
  for (const t of TYPES) for (const c of ['v', 'h', 's']) { const m = Mo['2025'][t][c]; if (m) models.push({ id: 'model_' + t + '_' + c, y: t + ' ' + NAME[c], x: ['speed', 'arm angle', '(arm angle - 35)^2', 'extension'], method: 'ols over pitcher-seasons, 2025',
    coef: ['intercept', 'speed', 'arm', 'arm2', 'ext'].map((x, i) => ({ x, b: r3(m.b[i]), se: r3(m.se[i]) })), r2: r3(m.r2), n: m.n, sd_y: r3(m.sd_y), sd_res: r3(m.sd_res) }); }
  const matJ = (m, id, cell) => ({ id, cell, rows: m.vars, values: m.r.map((r) => r.map(r3)), n: m.n, eigen: m.eigen.map(r3), eigen_vars: m.eig_vars.length, cross_med_abs: r3(m.cross_med_abs), cross_pairs: m.cross_pairs });
  const metrics = {};
  for (const t of TYPES) for (const c of ['v', 'h', 's']) {
    const k = t + '.' + c, a = rel.all[k], b = rel.p1[k], m = Mo['2025'][t][c];
    metrics['resid_' + t + '_' + c] = { def: t + ' ' + NAME[c] + ' residual after the league model (speed, arm angle and its square, extension), per pitcher-season with 100+ pitches of the type', unit: c === 's' ? 'rpm' : 'in',
      dist: m ? { n: m.n, sd: r3(m.sd_res), sd_raw: r3(m.sd_y), r2: r3(m.r2) } : null,
      rel: { half: relJ(a.half), y2y: a.y2y.map((x) => Object.assign({ from: x.from, to: x.to }, relJ(x))), skill: a.verdict },
      rel_p1: { half: relJ(b.half), y2y: b.y2y.map((x) => Object.assign({ from: x.from, to: x.to }, relJ(x))), skill: b.verdict }, engine: null };
  }
  return {
    schema: 'b3-audit/1', packet: 'P2', title: 'Movement structure (Ride / Break / Gyro)', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run P2 --cache=$CACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), seed: 20261212, reps: 1000 },
    populations: pops,
    metrics,
    relations: models,
    tables: [
      matJ(mats.resid_move, 'resid_move_2025', 'r between per-type residuals (v = vertical, h = arm-side), pitchers with 100+ pitches of both types; n = pitchers; null when n < 30'),
      matJ(mats.raw_move, 'raw_move_2025', 'the same on raw type means (no league model)'),
      matJ(mats.resid_spin, 'resid_spin_2025', 'r between per-type spin-rate residuals'),
      matJ(mats.raw_spin, 'raw_spin_2025', 'r between per-type raw spin rates'),
      { id: 'spin_one_factor_2025', cell: 'one factor on the spin matrices (every off-diagonal cell is cross-type): share = mean squared loading', n: P.n, resid: { share: r3(sf.resid_spin.share), loadings: sf.resid_spin.loadings.map((l) => ({ v: l.v, l: r3(l.l) })) }, raw: { share: r3(sf.raw_spin.share), loadings: sf.raw_spin.loadings.map((l) => ({ v: l.v, l: r3(l.l) })) } },
      { id: 'cross_loadings_2025', cell: 'r of each type\'s residual with the pitcher\'s Ride (FF ride residual), Break and Gyro scores (other types only) and spin capacity (other types\' spin residuals); n = pitchers', n: P.n,
        rows: LD.map((r) => Object.fromEntries(Object.entries(r).map(([k, v]) => [k, v && typeof v === 'object' ? { r: r3(v.r), n: v.n } : v]))) },
      { id: 'counts', cell: 'pitcher-seasons with 100+ pitches of each type (all; P1\'s 250+ batters faced)', n: P.n, rows: counts },
      { id: 'active_spin', cell: 'Savant\'s active spin % by type (leaderboard\'s own minimum); y2y r over pitchers listed in both seasons', n: P.n,
        rows: Object.fromEntries(Object.entries(ASP).map(([t, x]) => [t, { dist: Object.fromEntries(Object.entries(x.dist).map(([y, d]) => [y, { n: d.n, mean: r1(d.mean), sd: r1(d.sd), p: Object.fromEntries(Object.entries(d.p).map(([p, v]) => [p, r1(v)])) }])), y2y: x.y2y.map((z) => Object.assign({ from: z.from, to: z.to }, relJ(z))) }])) },
      { id: 'gmov_variants', cell: 'G-MOV\'s two statistics under each pre-set variant', n: P.n, rows: Object.fromEntries(Object.entries(gate.variants).map(([k, v]) => [k, Object.assign({ what: (VARIANTS.find((x) => x[0] === k) || [])[1] }, gJ(v))])) },
      Object.assign({ id: 'gmov_primary', cell: 'G-MOV on 2025: every pair and loading' }, gJ(P)),
    ],
    targets: [
      ...TYPES.flatMap((t) => ['v', 'h'].map((c) => { const m = Mo['2025'][t][c]; return m ? { id: 'L1.mastery.' + t + '_' + c + '_sd', layer: 1, rating: 'Mastery (per pitch)', kind: 'sd', stat: t + ' ' + NAME[c] + ' residual SD, in, 2025 (the per-pitch spread the league model leaves)', n: m.n, value: r3(m.sd_res) } : null; })).filter(Boolean),
    ],
    gates: [g],
    notes: ['Units: pitcher-seasons (correlations: pitchers with 100+ pitches of both types). Every r carries n.', 'Knuckle curves (KC) counted as curves (CU); slurves, screwballs, forkballs, eephus, knuckleballs left out.'],
  };
}

function write(o, X) {
  const obj = build(o, X);
  const brief = require('./P2text').brief(o, X, obj);
  return require('./report').write('P2', obj, brief);
}
module.exports = { write, build };
