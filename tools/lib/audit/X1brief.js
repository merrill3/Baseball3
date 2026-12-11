// Packet X1, part 2 (called by X1.js run): the JSON (schema b3-audit/1) and the brief. Nameless: tercile cells, r and counts.
'use strict';
const S = require('../stats');
const TEXT = require('./X1text');

const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const f = (x, d) => (Number.isFinite(x) ? x.toFixed(d === undefined ? 3 : d) : '—');
const iv = (e) => f(e.est) + ' [' + f(e.ci[0]) + ', ' + f(e.ci[1]) + ']';
const yy = (y) => String(y).slice(2);
const UNIT = { velocity: 'mph (perceived)', movement: 'runs per 100 pitches', stuff: 'runs per 100 pitches', slot: '-log density', command: 'SD (composite)', timing: 'in (negated SD)', contact: '%', launch: 'deg (negated SD)', vision: 'pts (negated gap)', discipline: '% (negated chase)' };

function build(o, x) {
  const { R, V, X, consts: C } = x, Y = C.YS, OUT = C.OUT, CELLS = C.CELLS, test = CELLS.filter((c) => c[2] === 'strong' || c[2] === 'moderate');
  const pops = [];
  for (const y of Y) pops.push({ id: 'pit' + yy(y), unit: 'pitcher-season', filter: y + ', 250+ batters faced (intentional walks out); proxies from odd dates', n: R[y].n.pitchers },
    { id: 'bat' + yy(y), unit: 'batter-season', filter: y + ', 250+ PA or 300+ competitive swings (B1); proxies from odd dates', n: R[y].n.batters },
    { id: 'pairs' + yy(y), unit: 'pitcher-batter pairs', filter: y + ' even dates, both qualified', n: R[y].n.pairs });
  const metrics = {};
  for (const [k, def] of Object.entries(C.ATTR).concat(Object.entries(C.SKILL))) {
    if (k === 'placebo') continue; const side = C.ATTR[k] ? 'A' : 'Sk', v = Object.values(X[2025][side][k]).filter(Number.isFinite);
    metrics[k] = { def, unit: UNIT[k], pop: side === 'A' ? 'pit25' : 'bat25', dist: { mean: r3(S.mean(v)), sd: r3(S.sd(v)), p: Object.fromEntries(Object.entries(S.quantiles(v)).map(([p, q]) => [p, r3(q)])) }, n: v.length, engine: null };
  }
  const relations = [];
  for (const y of Y) {
    for (const k in R[y].main) relations.push({ id: 'main_' + k + '_' + y, season: y, x: k, y: OUT.map((q) => q[0]).join(', '), method: 'Pearson r of the odd-date proxy with the player\'s own even-date rate (50+ of its denominator)', by_outcome: Object.fromEntries(OUT.map((q, i) => [q[0], { r: r3(R[y].main[k][i].r), n: R[y].main[k][i].n }])) });
    relations.push({ id: 'proxy_r_' + y, season: y, method: 'Pearson r between odd-date proxies (pitcher attributes among pitchers, batter skills among batters)', pairs: Object.fromEntries(Object.entries(R[y].pc).map(([k, v]) => [k.replace('|', '_x_'), { r: r3(v.r), n: v.n }])) });
  }
  const tables = [];
  for (const y of Y) {
    CELLS.forEach((c, ci) => {
      const cell = R[y].cells[ci], oi = OUT.findIndex((q) => q[0] === c[3]);
      tables.push({ id: 'lift_' + c[0] + '_' + c[1] + '_' + y, season: y, cell: 'lift over log5 of ' + c[3] + ' (observed / expected, even dates)',
        rows: { label: c[0] + ' tercile (pitchers, low to high)', edges: [0, 1, 2] }, cols: { label: c[1] + ' tercile (batters, low to high)', edges: [0, 1, 2] },
        values: cell.lift[oi].map((r) => r.map(r3)), n: cell.den[oi].map((r) => r.map((v) => Math.round(v))), n_unit: 'events of the outcome\'s denominator' });
    });
    tables.push({ id: 'gate_map_' + y, season: y, cell: 'oriented corner double ratio L* per outcome (rates: > 1 = the skill counters the attribute; exit speed and launch angle: double difference, mph / deg, > 0 = counters)',
      rows: { label: 'cell', keys: CELLS.map((c) => c[0] + '_x_' + c[1]) }, cols: { label: 'outcome (gate)', keys: OUT.map((q) => q[0] + ' (' + q[2] + ')') },
      values: R[y].cells.map((c) => c.inter.map((e) => r3(e.est))), lo: R[y].cells.map((c) => c.inter.map((e) => r3(e.ci[0]))), hi: R[y].cells.map((c) => c.inter.map((e) => r3(e.ci[1]))),
      n: R[y].cells.map((c) => c.den.map((d) => Math.round(d[0][0] + d[0][2] + d[2][0] + d[2][2]))), n_unit: 'events in the four corners' });
  }
  const targets = test.map((c) => { const v = V[CELLS.indexOf(c)], ci = CELLS.indexOf(c);
    return { id: 'L2.mirror.' + c[0] + '_' + c[1], layer: 2, rating: c[1], hook: c[0], kind: 'interaction', stat: 'oriented corner double ratio of ' + c[3] + ' over log5 (2025)',
      value: r3(v.est), ci: v.ci.map(r3), n: R[2025].cells[ci].den[OUT.findIndex((q) => q[0] === c[3])].flat().reduce((a, b) => a + b, 0), value_2026: r3(v.est26) }; });
  const gates = test.map((c) => { const v = V[CELLS.indexOf(c)];
    return { id: 'G-MIRROR.' + c[0] + '-' + c[1], question: 'Does ' + c[1] + ' counter ' + c[0] + ' beyond log5 (Part 2: ' + c[2] + '), on ' + c[3] + '?', rule: C.RULE,
      value: r3(v.est), ci: v.ci.map(r3), season: 2025, n: v.corner25, value_2026: r3(v.est26), ci_2026: v.ci26.map(r3), verdict: v.verdict, class: v.cls,
      replicated: v.est26 > 1 === v.est > 1, consequence: 'pass: Phase 2 sizes the physics so this pair shows MLB\'s lift (target L2.mirror.*); fail (additive only): the pair meets in the gate, but its effect is the two main effects combined (log5); Phase 2 adds no interaction hook; contradicted: the physics must not make the pair counter' }; });
  const pl = V[CELLS.findIndex((c) => c[1] === 'placebo')], plOk = pl.ci[0] <= 1 && pl.ci[1] >= 1 && pl.ci26[0] <= 1 && pl.ci26[1] >= 1;
  gates.push({ id: 'X1-placebo', question: 'Does the method return no interaction when there is none?', rule: C.PLACEBO_RULE, value: r3(pl.est), ci: pl.ci.map(r3), value_2026: r3(pl.est26), ci_2026: pl.ci26.map(r3), season: 2025, n: pl.corner25, verdict: plOk ? 'pass' : 'fail', consequence: 'fail: stop (the method is biased)' });
  const notes = C.UNTESTABLE.map((u) => u[0] + ' (counters: ' + u[1] + '): not testable in Phase 1, no clean real proxy (H3\'s pitch-pair check is its first look).')
    .concat(['Deception is retired: its rows are tested through Movement (X2\'s Stuff on break), Velocity and Arm Slot.', 'EB shrinkage k per outcome (pitchers, batters), 2025: ' + OUT.map((q, i) => q[0] + ' ' + Math.round(R[2025].k.pitcher[i]) + ' / ' + Math.round(R[2025].k.batter[i])).join('; ')]);
  return { schema: 'b3-audit/1', packet: 'X1', title: 'The mirroring matrix', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run X1 --cache=CACHE' }, inputs: { sets: ['sc2025', 'sc2026'], manifest: x.man, seed: C.SEED, model: 'tools/lib/audit/out/X2-model.json' },
    populations: pops, metrics, relations, tables, targets, gates, notes };
}

function write(o, x) {
  if (process.env.X1_DUMP) require('fs').writeFileSync(process.env.X1_DUMP, JSON.stringify({ R: x.R, V: x.V }));
  const obj = build(o, x), secs = Math.round((Date.now() - x.t0) / 1000);
  return require('./report').write('X1', obj, TEXT.brief(o, x, obj, { f, iv, secs }));
}
module.exports = { write, build };
