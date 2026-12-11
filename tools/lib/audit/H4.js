// Packet H4: the 2026 confirmation (docs/overhaul/phase1-packets.md Wave 5; plan 4.3: "a verdict stands only with the same sign and class").
// node tools/audit.js run H4 --cache=CACHE --engine=ECACHE [--reuse=1]   (--reuse=1: read CACHE/H4-raw.json instead of re-running)
// Fills every gate's `replicated` that its packet left empty and leaves the filled ones alone; writes those JSONs in place, the
// 2026 cell (or a "2026 (H4)" line) of each touched brief, tools/lib/audit/out/H4.json and docs/overhaul/briefs/H4.md. Nameless.
// THE RULES (Claude's defaults, fixed before any 2026 number below was read):
// Re-run on MLB 2026, each packet's own code and seed with only its season parameter changed (each defaults to 2025):
//   H1 G-HZN.inning, .short: H1.run --season=2026 (MLB 2026 against the same engine seasons 2027 and 2028), gates by H1brief.gates.
//   P1 G-READ: P1's census with the split-half season 2026 (the rule: SB >= 0.25, lower end > 0.10).
//   P4 G-AIM: P4.analyse and P4.aimGate with season 2026 (the residual's split-half and share in 2026; both year-to-year pairs as before).
// Read from the packet's JSON (its own code already computed the 2026 inputs of the rule): H3 G-TTO, G-ADAPT; X2 G-STUFF; X3 G-VAA;
//   X4-SWPATH (its 2025-26 pair); X1-placebo; E2's value stage (MLB 2026's r in MLB 2025's place; physics and generation are engine-only).
// replicated = { season: 2026, value, ci, n, verdict_2026 (the gate's own rule, 2026 in 2025's place), same_sign (sign of the 2026
//   estimate equals 2025's; for a lift, of lift - 1), same_class (verdict_2026 equals the 2025 verdict), passes (verdict_2026 is pass),
//   source }; a gate with no 2026 analogue gets { season: 2026, reason }. "Replicated: yes" in the brief = same_class and same_sign.
'use strict';
const fs = require('fs');
const path = require('path');
const report = require('./report');

const OUT = report.OUT, BR = report.BRIEFS, fin = Number.isFinite;
const BRIEF = { A5: 'A5-engine' };
const r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null), sg = (x) => Math.sign(x), f = (x, d) => (fin(x) ? x.toFixed(d === undefined ? 3 : d) : 'n/a');
const civ = (c, d) => (c ? '[' + f(c[0], d) + ', ' + f(c[1], d) + ']' : '');
const load = (p) => JSON.parse(fs.readFileSync(path.join(OUT, p + '.json'), 'utf8'));

async function rerun(o, say) {
  const B3 = require('../load').loadCore(), P1 = require('./P1'), P4 = require('./P4'), raw = {};
  const h1 = path.join(o.cache, 'H1-raw-2026.json');
  if (!fs.existsSync(h1)) await require('./H1').run(Object.assign({}, o, { season: 2026 }));
  raw.h1 = require('./H1brief').gates(JSON.parse(fs.readFileSync(h1, 'utf8')));
  const C = P1.census(P1.values(await P1.gather(o.cache, say)), B3.rng.create(P1.SEED), '2026');
  raw.read = { half: C.gap.rel.half, dist: C.gap.dist };
  const M = await P4.analyse(o.cache, say, B3.rng.create(P4.SEED), true, '2026'), g = P4.aimGate(M.aim, '2026');
  raw.aim = { half: M.aim.resid.half, y2y: M.aim.resid.y2y, share: g.share, n_fit: M.aim.fits['2026'] && M.aim.fits['2026'].n, verdict: g.verdict };
  fs.writeFileSync(path.join(o.cache, 'H4-raw.json'), JSON.stringify(raw));
  return raw;
}

// ---- each gate's 2026 value: { rep, text } ----
function rep(g, v, ci, n, verdict, extra, signOf) {
  const s = signOf || ((x) => sg(x));
  const r = Object.assign({ season: 2026, value: r3(v), ci: ci ? ci.map(r3) : null, n, verdict_2026: verdict, same_sign: s(v) === s(g.value), same_class: verdict === g.verdict, passes: verdict === 'pass' }, extra);
  return r;
}
const lift = (x) => sg(x - 1);
function build(raw, J) {
  const R = {}, T = {}; // R[packet][gate] = replicated; T[gate] = brief text
  const set = (p, id, r, t) => { (R[p] = R[p] || {})[id] = r; T[id] = t; };
  const G = (p, id) => J[p].gates.find((x) => x.id === id);
  for (const x of raw.h1) { const g = G('H1', x.id), d = x.detail;
    set('H1', x.id, rep(g, x.value, x.ci, x.n, x.verdict, { source: 'H1.run --season=2026 (same code and seed; MLB 2026 against engine 2027)', detail: d }),
      `MLB 2026 ${f(d.mlb_share)} vs engine ${f(d.engine_share)}: diff ${f(x.value)} ${civ(x.ci)} (n ${x.n} pitchers, ${d.n_chunks_mlb} chunks); autocorr ${f(d.autocorr_mlb)} vs null ${f(d.null_mean_mlb)}, p ${f(d.p_mlb)} (${d.n_games_mlb} pitcher-games) → ${x.verdict}`); }
  { const g = G('P1', 'G-READ'), h = raw.read.half, v = h.r >= 0.25 && h.ci[0] > 0.10 ? 'pass' : 'fail';
    set('P1', 'G-READ', rep(g, h.r, h.ci, h.n, v, { sd_2026: raw.read.dist.sd, n_sd: raw.read.dist.n, source: 'P1 census, split-half season 2026 (same code and seed)' }),
      `SB ${f(h.r, 2)} ${civ(h.ci, 2)} (n ${h.n}); SD ${raw.read.dist.sd} pts (n ${raw.read.dist.n}) → ${v}`); }
  { const g = G('P4', 'G-AIM'), a = raw.aim, y = a.y2y.find((q) => q.from === 2025);
    set('P4', 'G-AIM', rep(g, a.half.r, a.half.ci, a.half.n, a.verdict, { residual_share: r3(a.share), n_fit: a.n_fit, y2y: a.y2y, source: 'P4.analyse and aimGate, season 2026 (same code and seed)' }),
      `residual SB ${f(a.half.r, 2)} ${civ(a.half.ci, 2)} (n ${a.half.n}); residual share ${f(a.share, 2)} (n ${a.n_fit}); y2y 25→26 ${f(y.r, 2)} (n ${y.n}) → ${a.verdict}`); }
  { const g = G('X2', 'G-STUFF'), X = J.X2, rl = X.relations.find((q) => q.id === 'stuff_loc.2026'), m = X.metrics;
    const ns = [m.stuff.rel.half['2026'].n, m.loc.rel.half['2026'].n, m.stuff.rel.y2y[1].n, m.loc.rel.y2y[1].n], v = ns.every((q) => q >= 150) ? 'pass' : 'inconclusive';
    set('X2', 'G-STUFF', rep(g, rl.r, rl.ci, rl.n, v, { n_min: Math.min(...ns), source: 'X2.json (stuff_loc.2026; split-half 2026; y2y 2025-26)' }),
      `${f(rl.r, 2)} ${civ(rl.ci, 2)} (n ${rl.n}; smallest n ${Math.min(...ns)}) → ${v}`); }
  { const g = G('H3', 'G-TTO'), n26 = J.H3.populations.find((q) => q.id === 'mlb26').n, ins = (x, c) => x >= c[0] && x <= c[1];
    const q = g.detail.map((d) => ({ quantity: d.quantity, mlb_2026: d.mlb_2026, ci_2026: d.ci_2026, half_width_2026: r3((d.ci_2026[1] - d.ci_2026[0]) / 2),
      inside: ins(d.engine_a, d.ci_2026) && ins(d.engine_b, d.ci_2026) && ins(d.mlb_2025, d.ci_2026), same_sign: sg(d.mlb_2026) === sg(d.mlb_2025) }));
    const v = q.some((x) => x.half_width_2026 > 0.010) ? 'inconclusive' : q.every((x) => x.inside) ? 'pass' : 'fail';
    set('H3', 'G-TTO', Object.assign(rep(g, q[0].mlb_2026, q[0].ci_2026, n26, v, { quantities: q, source: 'H3.json detail (2026 by H3\'s code)' }), { same_sign: q.every((x) => x.same_sign) }),
      `order ${f(1000 * q[0].mlb_2026, 1)} ${civ(q[0].ci_2026.map((x) => 1000 * x), 1)}; 75 pitches ${f(1000 * q[1].mlb_2026, 1)} ${civ(q[1].ci_2026.map((x) => 1000 * x), 1)} (n ${n26}); half-widths ${f(1000 * q[0].half_width_2026, 1)}, ${f(1000 * q[1].half_width_2026, 1)} → ${v}`); }
  { const g = G('H3', 'G-ADAPT'), n26 = J.H3.populations.find((q) => q.id === 'mlb26').n, t = g.detail[0], k = g.detail[1];
    const ok = (x, c) => x >= 0.010 && c[0] > 0, cl = [ok(t.slope_2026, t.ci_2026) ? 'pass' : 'fail', !k.floor_ok || k.n_rookies_2026 < 30 ? 'inconclusive' : ok(k.gap_2026, k.ci_2026) ? 'pass' : 'fail'];
    const v = cl.includes('pass') ? 'pass' : 'fail';
    set('H3', 'G-ADAPT', rep(g, t.slope_2026, t.ci_2026, n26, v, { clauses: cl, rookie_gap_2026: k.gap_2026, rookie_ci_2026: k.ci_2026, n_rookies_2026: k.n_rookies_2026, source: 'H3.json detail (2026 by H3\'s code)' }),
      `tier slope ${f(1000 * t.slope_2026, 1)} ${civ(t.ci_2026.map((x) => 1000 * x), 1)} (n ${n26}); rookies' gap ${f(1000 * k.gap_2026, 1)} (${k.n_rookies_2026} rookies, floor 30 fails) → ${v}`); }
  { const g = G('X3', 'G-VAA'), c = g.detail, meets = (d) => (d.ci_2026[0] > 1 || d.ci_2026[1] < 1) && Math.abs(d.lift_2026 - 1) >= 0.05, v = c.some(meets) ? 'pass' : 'fail';
    set('X3', 'G-VAA', rep(g, c[0].lift_2026, c[0].ci_2026, c[0].n_swings_2026, v, { cells: c.map((d) => ({ cell: d.cell, lift: d.lift_2026, ci: d.ci_2026, n: d.n_swings_2026 })), source: 'X3.json detail' }, lift),
      c.map((d) => `${d.cell} ${f(d.lift_2026, 2)} ${civ(d.ci_2026, 2)} (n ${d.n_swings_2026} swings)`).join('; ') + ` → ${v}`); }
  { const g = G('X4', 'X4-SWPATH'), rl = J.X4.relations.find((q) => q.id === 'swpath_aa_2025-26'), c = rl.coef.find((q) => q.x === 'ratio'), lo = c.ci[0], hi = c.ci[1];
    const ans = rl.n < 150 ? 'inconclusive' : hi < 1 ? 'smaller' : lo > 1 ? 'larger' : lo >= 0.5 ? 'matches' : 'inconclusive', v = ans === 'matches' ? 'pass' : ans === 'inconclusive' ? 'inconclusive' : 'fail';
    set('X4', 'X4-SWPATH', rep(g, c.b, c.ci, rl.n, v, { answer_2026: ans, source: 'X4.json relation swpath_aa_2025-26 (the 2025 value pools it with 2024-25, so this is half of it, not an independent replicate)' }),
      `2025→26 alone: ratio ${f(c.b, 2)} ${civ(c.ci, 2)} (n ${rl.n}) → ${ans}`); }
  { const g = G('X1', 'X1-placebo'), t = J.X1.tables.find((q) => q.id === 'lift_velocity_placebo_2026').n, n = Math.min(t[0][0], t[0][2], t[2][0], t[2][2]), v = g.ci_2026[0] <= 1 && g.ci_2026[1] >= 1 ? 'pass' : 'fail';
    set('X1', 'X1-placebo', rep(g, g.value_2026, g.ci_2026, n, v, { source: 'X1.json (value_2026; n = the smallest 2026 corner, as 2025\'s)' }, lift), `${f(g.value_2026)} ${civ(g.ci_2026)} (n ${n}) → ${v} (holds 1)`); }
  for (const [id, s] of [['G-E2-CONTACT', 'zone_contact'], ['G-E2-LAUNCH', 'la_sd']]) {
    const g = G('E2', id), row = (rid) => J.E2.relations.find((q) => q.id === rid).rows.find((q) => q.x === s);
    if (!row('stat_woba_mlb26')) { set('E2', id, { season: 2026, reason: 'engine-only gate; its one MLB input (' + s + ' with wOBA, bat speed held) comes from the 2025 pitch tables only and E2 has no 2026 value of it' }, 'none: engine-only; E2 has no MLB 2026 ' + s); continue; }
    const m = row('stat_woba_mlb26').bs, e = row('stat_woba_eng').bs.r;
    const weak = e * sg(m.r) < 0.67 * Math.abs(m.r), fl = g.detail.flagged.filter((k) => k !== 'value').concat(weak ? ['value'] : []), v = fl.length === 1 ? 'pass' : 'inconclusive';
    set('E2', id, { season: 2026, reason: 'engine-only gate (pooled engine leagues): physics and generation have no MLB season; MLB enters only the value stage, recomputed here with MLB 2026 in 2025\'s place',
      value_stage: { mlb_r_bs: m.r, ci: m.ci, n: m.n, value_weak: weak }, flagged_2026: fl, verdict_2026: v, same_class: v === g.verdict },
    `value stage with MLB 2026: r ${f(m.r, 2)} ${civ(m.ci, 2)} (n ${m.n}); flagged ${fl.join(', ') || 'none'} → ${v}`);
  }
  const why = (p, id, reason, t, x) => set(p, id, Object.assign({ season: 2026, reason }, x), t || 'none: ' + reason);
  why('A5', 'A5-parity', 'an engine check with no MLB season; its own replicate is the second engine season (2028, seed 8), already equal to its own line in A5\'s notes', 'none (engine check); engine 2028 also equal');
  why('B1', 'B1-parity', 'a pipeline check against Session 11\'s fixed 2024 -> 2025 table; there is no 2025 -> 2026 reference to match');
  why('P1', 'P1-parity', 'a pipeline check against Session 11\'s fixed 2024 -> 2025 table; there is no 2025 -> 2026 reference to match (the meatball call is the architect\'s)');
  const kn = J.P1.tables.find((q) => q.id === 'knuckleballs').rows['2026'];
  why('P1', 'G-KN', 'the rule pools 2024-26, so 2026 is already inside the verdict', `pooled rule (2026 inside); 2026 alone ${kn.pitches} knuckleballs, ${kn.pitchers_10pct} pitcher-seasons at 10%+`, { pitches_2026: kn.pitches, pitchers_10pct_2026: kn.pitchers_10pct });
  return { R, T };
}

// ---- writing: JSONs in place, the briefs' 2026 cells, H4.json and H4.md ----
const cells = (line) => line.split(/(?<!\\)\|/);
function briefEdit(p, ids, T) {
  const file = path.join(BR, (BRIEF[p] || p) + '.md'); let lines = fs.readFileSync(file, 'utf8').split('\n'); for (let j = lines.length - 1; j >= 0; j--) if (lines[j].startsWith('**2026 (H4).**')) lines.splice(lines[j - 1] === '' ? j - 1 : j, lines[j - 1] === '' ? 2 : 1);
  const hi = lines.findIndex((l) => /^\| Gate \|/.test(l)), col = hi >= 0 ? cells(lines[hi]).findIndex((c) => c.trim() === '2026') : -1, left = [];
  for (const id of ids) {
    const i = col > 0 ? lines.findIndex((l, k) => k > hi && l.startsWith('|') && cells(l)[1].replace(/[*`]/g, '').trim().split(' ')[0] === id) : -1;
    if (i < 0) { left.push(id); continue; }
    const c = cells(lines[i]), k = c.length - (cells(lines[hi]).length - col), was = c[k].trim().replace(/(; )?H4: .*$/, ''), keep = was && was !== '—' && was !== 'H4';
    c[k] = ' ' + (keep ? was + '; ' : '') + 'H4: ' + T[id] + ' '; lines[i] = c.join('|');
  }
  if (left.length) { let e = hi; while (e >= 0 && e + 1 < lines.length && lines[e + 1].startsWith('|')) e++; lines.splice(e + 1, 0, '', '**2026 (H4).** ' + left.map((id) => id + ': ' + T[id]).join('; ') + '.'); }
  fs.writeFileSync(file, lines.join('\n'));
}
const yn = (r) => (r === true ? 'yes' : r === false ? 'no' : r && r.reason && r.verdict_2026 ? (r.same_class ? 'yes' : 'no') + ' (value stage only; 2026 ' + r.verdict_2026 + ')' : r && r.reason ? 'none: ' + r.reason : r && 'same_class' in r ? (r.same_class && r.same_sign !== false ? 'yes' : 'no') + (r.verdict_2026 ? ' (2026 ' + r.verdict_2026 + ')' : '')
  : r && 'same_sign' in r ? (r.same_sign ? 'same sign' : 'sign differs') : r && r.y2026 ? (typeof r.y2026 === 'string' ? '2026 ' + r.y2026 : r.y2026.same_sign ? 'same sign' : 'sign differs')
  : Array.isArray(r) ? 'see packet (engine seasons)' : r ? 'see packet' : 'MISSING');
const cell2026 = (p, id) => { const L = fs.readFileSync(path.join(BR, (BRIEF[p] || p) + '.md'), 'utf8').split('\n'), hi = L.findIndex((l) => /^\| Gate \|/.test(l));
  const col = hi >= 0 ? cells(L[hi]).findIndex((c) => c.trim() === '2026') : -1, l = L.find((x, k) => k > hi && x.startsWith('|') && cells(x)[1].replace(/[*`]/g, '').trim().split(' ')[0] === id);
  return col > 0 && l ? cells(l)[cells(l).length - (cells(L[hi]).length - col)].trim().replace(/^H4: /, '') : '—'; };

async function run(o) {
  const say = (s) => console.log('  ' + s), t0 = Date.now(), rp = path.join(o.cache, 'H4-raw.json');
  const raw = o.reuse && fs.existsSync(rp) ? JSON.parse(fs.readFileSync(rp, 'utf8')) : await rerun(o, say);
  const J = {}; for (const fl of fs.readdirSync(OUT)) { const j = JSON.parse(fs.readFileSync(path.join(OUT, fl), 'utf8')); if (j.gates && j.packet !== 'H4') J[j.packet] = j; }
  const { R, T } = build(raw, J);
  for (const p in R) { let n = 0; for (const g of J[p].gates) if (R[p][g.id] && g.replicated == null) { g.replicated = R[p][g.id]; n++; }
    if (n) { const bad = report.check(J[p]); if (bad.length) throw new Error(p + ': ' + bad.join('; ')); fs.writeFileSync(path.join(OUT, p + '.json'), JSON.stringify(J[p], null, 2) + '\n'); briefEdit(p, Object.keys(R[p]), T); } }
  const rows = [], missing = [];
  for (const p of Object.keys(J).sort()) for (const g of J[p].gates) { const r = g.replicated; if (r == null) missing.push(g.id);
    rows.push({ gate: g.id, packet: p, verdict_2025: g.verdict, text_2026: T[g.id] || cell2026(p, g.id), replicated: yn(r), filled_by: R[p] && R[p][g.id] ? 'H4' : p }); }
  const obj = { schema: 'b3-audit/1', packet: 'H4', title: 'The 2026 confirmation', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run H4 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2026', 'engine'], manifest: require('./cache').manifestHash(o.cache), seeds: { H1: require('./H1').SEED, P1: require('./P1').SEED, P4: require('./P4').SEED } },
    populations: [], metrics: {}, relations: [],
    tables: [{ id: 'replication', cell: 'every gate: its 2025 verdict, its 2026 value (the packet\'s brief, or H4\'s), replicated (yes = same class and sign)', rows: rows.map((r) => ({ gate: r.gate, packet: r.packet, verdict_2025: r.verdict_2025, replicated: r.replicated, filled_by: r.filled_by })) }],
    targets: [], gates: [], notes: ['H4 adds no gates; it fills `replicated` in each packet\'s JSON (' + Object.keys(R).join(', ') + ').', 'Gates still without a 2026 value or reason: ' + (missing.join(', ') || 'none') + '.'] };
  const brief = require('./H4text').text(obj, rows, raw, Math.round((Date.now() - t0) / 1000));
  const w = report.write('H4', obj, brief);
  console.log('H4: ' + rows.length + ' gates, missing ' + missing.length + '; wrote ' + w.json + ' and ' + w.brief);
}
module.exports = { run, build };
