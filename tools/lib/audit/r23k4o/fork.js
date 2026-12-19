'use strict';
// R2.3k4o (state.md 358): reads out/mlb.json (mlb.js), out/tables/*.json (engine.js, seeds 31-36: head, build, buildfix) and out/probe/*.json
// (seed 45) and prints the report's tables (markdown) and the fork's branch. Usage: node tools/lib/audit/r23k4o/fork.js [--md=FILE]
// ---- THE FORK, as written in mlb.js's header before any number was read (restated here with the exact tests) ----
// Interval (MLB): per group and statistic, [min(bootstrap 2.5 %, the three seasons' min), max(bootstrap 97.5 %, the seasons' max)].
// FARTHER OUT (the build, then the head and buildfix beside it): the behind group's waste share OR median distance off the edge has its
//   seeds 31-36 mean above MLB's upper bound AND at least 5 of the 6 seeds above it. Printed for every group and for all counts too.
// THE PROBE (e), on seed 45 (the only seed the probe is fitted on): at a point, 'behind zone % halfway' = (point - build) / (MLB - build) >= 0.5
//   with the move over 2 SD of the build's seed spread (seeds 31-36); 'mismatch halfway' = the same for the chase-and-waste second pitches'
//   unmatched share (cwUnm, all pairs) from the build's to MLB's, move over 2 SD. Both on ONE point = branch (i) (with FARTHER OUT); one
//   alone = (ii); none = (ii-0). Not farther out: (iii-a) if the build's all-counts cwUnm is inside MLB's interval or under it, (iii-b) if over it.
// Zone % is read on the bands (heart + shadowIn) on both sides; MLB's mismatched share on formH3 (like with like; the real h3 is information).
const fs = require('fs'), path = require('path');
const L = require('./lib');
const opt = {}; for (const a of process.argv) { const m = /^--(\w+)=(.*)$/.exec(a); if (m) opt[m[1]] = m[2]; }
const D = path.join(__dirname, 'out'), J = (f) => JSON.parse(fs.readFileSync(f, 'utf8'));
const M = J(path.join(D, 'mlb.json')), SEEDS = [31, 32, 33, 34, 35, 36], VARS = ['head', 'build', 'buildfix'];
const E = {}; for (const v of VARS) E[v] = SEEDS.map((s) => J(path.join(D, 'tables', v + '-s' + s + '.json')));
const mean = (a) => a.reduce((x, y) => x + y, 0) / a.length, sd = (a) => { const m = mean(a); return Math.sqrt(a.reduce((x, y) => x + (y - m) ** 2, 0) / (a.length - 1)); };
const f = (x, d = 2) => (Number.isFinite(x) ? x.toFixed(d) : '-');
const out = []; const P = (s) => { out.push(s); console.log(s); };
// MLB: the interval and the pooled value
function mlb(g, k) {
  const v = M.pooled.groups[g][k], yrs = Object.keys(M.years).map((y) => M.years[y].groups[g][k]).filter(Number.isFinite), b = M.interval[g + '|' + k] || [NaN, NaN];
  return { v, lo: Math.min(b[0], ...yrs), hi: Math.max(b[1], ...yrs), yrs };
}
function eng(v, g, k) { const a = E[v].map((r) => r.groups[g][k]); return { m: mean(a), sd: sd(a), a }; }
const above = (v, g, k) => { const hi = mlb(g, k).hi, e = eng(v, g, k); return { mean: e.m > hi, seeds: e.a.filter((x) => x > hi).length }; };
const row = (cells) => '| ' + cells.join(' | ') + ' |';

P('### MLB 2024-26 against the head, the build and the corrected build, by count group (seeds 31-36 mean ± SD; MLB pooled [interval])');
for (const k of ['zone', 'heart', 'shadowIn', 'shadowOut', 'chase', 'waste', 'split', 'med', 'q1', 'q3']) {
  P('\n**' + k + (k === 'med' || k === 'q1' || k === 'q3' ? ' (ft off the edge, out-of-zone pitches)' : k === 'split' ? ' (waste / (chase + waste), %)' : ' (% of pitches)') + '**');
  P(row(['group', 'MLB [interval]', 'head', 'build', 'buildfix'])); P(row(['---', '---', '---', '---', '---']));
  for (const g of L.GA) { const m = mlb(g, k), d = k === 'med' || k === 'q1' || k === 'q3' ? 3 : 2; P(row([g, f(m.v, d) + ' [' + f(m.lo, d) + '-' + f(m.hi, d) + ']'].concat(VARS.map((v) => { const e = eng(v, g, k); return f(e.m, d) + ' ± ' + f(e.sd, d) + (e.m > m.hi ? ' ▲' : e.m < m.lo ? ' ▼' : ''); })))); }
}
// cells, with n
P('\n### By count cell (two-strike cells apart): zone %, waste %, median off the edge; n = MLB pitches / head pitches seed 31');
P(row(['cell', 'n MLB', 'n head s31', 'zone MLB', 'zone head', 'zone build', 'waste MLB', 'waste head', 'waste build', 'med MLB', 'med head', 'med build'])); P(row(Array(12).fill('---')));
const cellM = (c, k) => { const ys = Object.keys(M.years).map((y) => M.years[y].detail.cells[c]); let n = 0, s = 0; for (const o of ys) { n += o.n; s += o.n * o[k]; } return [n, s / n]; };
const cellE = (v, c, k) => mean(E[v].map((r) => r.detail.cells[c][k]));
for (const c of L.CELL) P(row([c, cellM(c, 'zone')[0], E.head[0].detail.cells[c].n, f(cellM(c, 'zone')[1]), f(cellE('head', c, 'zone')), f(cellE('build', c, 'zone')), f(cellM(c, 'waste')[1]), f(cellE('head', c, 'waste')), f(cellE('build', c, 'waste')), f(cellM(c, 'med')[1], 3), f(cellE('head', c, 'med'), 3), f(cellE('build', c, 'med'), 3)]));
// by type: waste and zone behind / all
P('\n### By pitch type, behind and all counts: zone %, waste %, median off the edge (MLB pooled; head / build seeds 31-36 mean)');
P(row(['type|group', 'zone MLB', 'zone head', 'zone build', 'waste MLB', 'waste head', 'waste build', 'med MLB', 'med head', 'med build'])); P(row(Array(10).fill('---')));
const typeM = (key, k) => { let n = 0, s = 0; for (const y of Object.keys(M.years)) { const o = M.years[y].detail.byType[key]; if (o) { n += o.n; s += o.n * o[k]; } } return s / n; };
for (const g of ['behind', 'all']) for (const t of ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']) { const key = t + '|' + g, em = (v, k) => mean(E[v].map((r) => (r.detail.byType[key] || { [k]: NaN })[k])); P(row([key, f(typeM(key, 'zone')), f(em('head', 'zone')), f(em('build', 'zone')), f(typeM(key, 'waste')), f(em('head', 'waste')), f(em('build', 'waste')), f(typeM(key, 'med'), 3), f(em('head', 'med'), 3), f(em('build', 'med'), 3)])); }
// sides
P('\n### Out-of-zone pitches by side (share of the group\'s out-of-zone pitches %, median ft off the edge)');
P(row(['group|side', 'share MLB', 'share head', 'share build', 'med MLB', 'med head', 'med build'])); P(row(Array(7).fill('---')));
for (const g of ['even', 'ahead', 'behind', 'all']) for (const s of ['inside', 'away', 'high', 'low']) { const key = g + '|' + s, mm = (k) => { let n = 0, t = 0; for (const y of Object.keys(M.years)) { const o = M.years[y].detail.sides[key]; n += o.n; t += o.n * o[k]; } return t / n; }, ee = (v, k) => mean(E[v].map((r) => r.detail.sides[key][k])); P(row([key, f(mm('share')), f(ee('head', 'share')), f(ee('build', 'share')), f(mm('med'), 3), f(ee('head', 'med'), 3), f(ee('build', 'med'), 3)])); }
// pairs
P('\n### (c) Pairs: the second pitch\'s band (formH3; share of all pairs unmatched = > 8.747 in; matched <= 5.213 in)');
P(row(['split', 'n MLB', 'share of pairs MLB', 'share head', 'share build', 'unm MLB', 'unm head', 'unm build', 'unm buildfix', 'unmDiff MLB', 'unmDiff head', 'unmDiff build', 'matched MLB', 'matched head', 'matched build'])); P(row(Array(15).fill('---')));
const pm = (key, k) => { let n = 0, t = 0; for (const y of Object.keys(M.years)) { const o = M.years[y].detail.pairs[key]; if (o && Number.isFinite(o[k])) { n += o.n; t += o.n * o[k]; } } return n ? t / n : NaN; };
const pn = (key) => Object.keys(M.years).reduce((s, y) => s + ((M.years[y].detail.pairs[key] || { n: 0 }).n), 0), pe = (v, key, k) => mean(E[v].map((r) => (r.detail.pairs[key] || { [k]: NaN })[k]));
const pnE = (v, key) => mean(E[v].map((r) => (r.detail.pairs[key] || { n: 0 }).n)), tot = (v) => pnE(v, 'all'), totM = pn('all');
const keys = ['all'].concat(L.BANDS.map((b) => '2nd ' + b), ['2nd Z', '2nd S', '2nd CW'], L.BANDS.map((b) => '1st ' + b), ['1st Z', '1st S', '1st CW']);
for (const c of 'ZSCW') for (const d of 'ZSCW') keys.push('pair ' + c + '>' + d);
for (const g of L.G) { keys.push('grp ' + g); keys.push('grp ' + g + ' 2nd CW'); keys.push('grp ' + g + ' 2nd notCW'); }
for (const key of keys) { if (!pn(key) && !pnE('head', key)) continue; P(row([key, pn(key), f(100 * pn(key) / totM, 1), f(100 * pnE('head', key) / tot('head'), 1), f(100 * pnE('build', key) / tot('build'), 1), f(pm(key, 'unm'), 1), f(pe('head', key, 'unm'), 1), f(pe('build', key, 'unm'), 1), f(pe('buildfix', key, 'unm'), 1), f(pm(key, 'unmDiff'), 1), f(pe('head', key, 'unmDiff'), 1), f(pe('build', key, 'unmDiff'), 1), f(pm(key, 'matched'), 1), f(pe('head', key, 'matched'), 1), f(pe('build', key, 'matched'), 1)])); }
P('\n(c) by type pair, second pitch in the chase or waste band (typesCW): the ten largest by MLB count; unmatched share of different-type pairs (formH3)');
P(row(['pair', 'n MLB', 'unm MLB', 'unm head', 'unm build', 'matched MLB', 'matched head', 'matched build', 'mean dist MLB (in)', 'mean dist build'])); P(row(Array(10).fill('---')));
const tk = Object.keys(M.years['2024'].detail.pairs).filter((k) => k.startsWith('typesCW ')).sort((a, b) => pn(b) - pn(a)).slice(0, 10);
for (const key of tk) P(row([key, pn(key), f(pm(key, 'unm'), 1), f(pe('head', key, 'unm'), 1), f(pe('build', key, 'unm'), 1), f(pm(key, 'matched'), 1), f(pe('head', key, 'matched'), 1), f(pe('build', key, 'matched'), 1), f(pm(key, 'meanDist'), 2), f(pe('build', key, 'meanDist'), 2)]));
// (d) branches
P('\n### (d) Where the engine\'s targets come from: the branch shares of all pitches, and of the landings in each band (seeds 31-36 mean); the target\'s median distance off the edge (ft)');
for (const v of ['head', 'build']) { P('\n**' + v + '**'); P(row(['group', 'zone', 'inside', 'bury', 'chase', 'of waste: zone', 'inside', 'bury', 'chase', 'of chase: zone', 'inside', 'bury', 'chase', 'target med: inside', 'bury', 'chase'])); P(row(Array(16).fill('---')));
  for (const g of ['even', 'ahead', 'behind', 'all', '0-0']) { const b = (k) => mean(E[v].map((r) => r.branch[g][k[0]][k[1]])), w = (band, br) => mean(E[v].map((r) => r.branch[g].ofBand[band][br])), tm = (br) => mean(E[v].map((r) => r.branch[g].targetMed[br]));
    P(row([g].concat(['zone', 'inside', 'bury', 'chase'].map((br) => f(b(['share', br]), 1)), ['zone', 'inside', 'bury', 'chase'].map((br) => f(w('waste', br), 1)), ['zone', 'inside', 'bury', 'chase'].map((br) => f(w('chase', br), 1)), ['inside', 'bury', 'chase'].map((br) => f(tm(br), 2))))); } }

// added after the first read (Claude's default, named in the report): where the pitches whose TARGET is in the zone land (the build's zone % is lost
// here, not to the off-plate targets), by group, head and build (seeds 31-36 mean)
P('\n### Pitches aimed in the zone: the share that lands in the zone (heart + shadowIn), and the share of all pitches aimed in the zone');
P(row(['group', 'head: aimed in zone %', 'head: lands in zone %', 'build: aimed in zone %', 'build: lands in zone %', 'buildfix: lands in zone %'])); P(row(Array(6).fill('---')));
for (const g of ['0-0', 'even', 'ahead', 'behind', 'all']) { const z = (v) => mean(E[v].map((r) => r.branch[g].land.zone.heart + r.branch[g].land.zone.shadowIn)), a = (v) => mean(E[v].map((r) => r.branch[g].share.zone)); P(row([g, f(a('head'), 1), f(z('head'), 1), f(a('build'), 1), f(z('build'), 1), f(z('buildfix'), 1)])); }
// league
P('\n### League line (seeds 31-36 mean ± SD)');
P(row(['variant', 'runs', 'K %', 'BB %', 'chase % (engine zone u>1)', 'swing %', 'pitches / PA'])); P(row(Array(7).fill('---')));
for (const v of VARS) { const a = (fn) => E[v].map(fn); const s = (fn, d = 2) => f(mean(a(fn)), d) + ' ± ' + f(sd(a(fn)), d); P(row([v, s((r) => r.line.runs, 3), s((r) => r.line.k_pct), s((r) => r.line.bb_pct), s((r) => r.groups.all.chasePct), s((r) => r.groups.all.swing), s((r) => r.line.pitches_per_pa, 3)])); }
P('\nMLB chase % (swings at u > 1): ' + f(M.pooled.groups.all.chasePct) + ' [' + f(mlb('all', 'chasePct').lo) + '-' + f(mlb('all', 'chasePct').hi) + ']');
// the farther-out test
P('\n### The fork, step 1: farther out? (seeds 31-36: mean above MLB\'s upper bound, and the seeds above it of 6)');
P(row(['variant', 'group', 'waste: MLB hi', 'mean', 'seeds above', 'med: MLB hi', 'mean', 'seeds above', 'farther out']));P(row(Array(9).fill('---')));
const FO = {};
for (const v of VARS) for (const g of ['behind', 'all', 'even', 'ahead', '0-0']) { const aw = above(v, g, 'waste'), am = above(v, g, 'med'), fo = (aw.mean && aw.seeds >= 5) || (am.mean && am.seeds >= 5); FO[v + '|' + g] = fo; P(row([v, g, f(mlb(g, 'waste').hi), f(eng(v, g, 'waste').m), aw.seeds, f(mlb(g, 'med').hi, 3), f(eng(v, g, 'med').m, 3), am.seeds, fo ? 'YES' : 'no'])); }
// the probe
const PD = path.join(D, 'probe'); let probe = [];
if (fs.existsSync(PD)) probe = fs.readdirSync(PD).filter((n) => /\.json$/.test(n)).map((n) => ({ name: n.replace('.json', ''), r: J(path.join(PD, n)) }));
const base = probe.find((p) => p.name === 'build-s45');
P('\n### The fork, step 2: the probe on seed 45 (fitted here only)');
let halfZ = false, halfM = false, both = false, rows = [], kHz = false, kHm = false, kBoth = false;
if (base) {
  const bz = base.r.groups.behind.zone, bm = base.r.groups.all.cwUnm, mz = mlb('behind', 'zone').v, mm = mlb('all', 'cwUnm').v, sdz = eng('build', 'behind', 'zone').sd, sdm = eng('build', 'all', 'cwUnm').sd;
  P('build on seed 45: behind zone ' + f(bz) + ' (MLB ' + f(mz) + ', build seed SD ' + f(sdz) + '), chase-and-waste unmatched ' + f(bm, 1) + ' (MLB ' + f(mm, 1) + ', build seed SD ' + f(sdm, 1) + ')');
  P(row(['point', 'behind zone %', 'share of the gap', 'cwUnm %', 'share of the gap', 'unm % (all pairs)', 'behind waste %', 'behind med ft', 'split by group 0-0/even/ahead/behind (MLB ' + L.G.map((g) => f(mlb(g, 'split').v, 1)).join('/') + ')', 'BB %', 'chase %', 'K %', 'runs'])); P(row(Array(13).fill('---')));
  for (const p of probe) {
    const r = p.r, z = r.groups.behind.zone, m = r.groups.all.cwUnm, fz = (z - bz) / (mz - bz), fm = (m - bm) / (mm - bm), hz = fz >= 0.5 && Math.abs(z - bz) > 2 * sdz, hm = fm >= 0.5 && Math.abs(m - bm) > 2 * sdm;
    const kept = L.G.every((g) => Math.abs(r.groups[g].split - mlb(g, 'split').v) <= 3); // added after the first read (Claude's default): the point keeps every group's chase / waste split within 3 points of MLB's
    rows.push({ name: p.name, hz, hm, kept }); if (kept && p.name !== 'build-s45' && !/^head/.test(p.name)) { kHz = kHz || hz; kHm = kHm || hm; kBoth = kBoth || (hz && hm); } if (p.name !== 'build-s45' && !/^head/.test(p.name)) { halfZ = halfZ || hz; halfM = halfM || hm; both = both || (hz && hm); }
    P(row([p.name, f(z), f(fz, 2) + (hz ? ' ✓' : ''), f(m, 1), f(fm, 2) + (hm ? ' ✓' : ''), f(r.groups.all.unm, 1), f(r.groups.behind.waste), f(r.groups.behind.med, 3), L.G.map((g) => f(r.groups[g].split, 1)).join('/'), f(r.line.bb_pct), f(r.groups.all.chasePct), f(r.line.k_pct), f(r.line.runs, 3)].concat(kept ? ['kept'] : [])));
  }
}
const farther = FO['build|behind'], cwE = eng('build', 'all', 'cwUnm').m, cwM = mlb('all', 'cwUnm');
let branch;
if (farther) branch = both ? '(i)' : (halfZ !== halfM ? '(ii) (only the ' + (halfZ ? 'behind zone %' : 'mismatched share') + ' reaches halfway)' : '(ii-0) (neither reaches halfway)');
else branch = cwE > cwM.hi ? '(iii-b)' : '(iii-a)';
P('\n**Fork: build farther out behind = ' + (farther ? 'YES' : 'no') + '; probe halfway: zone ' + halfZ + ', mismatch ' + halfM + ', both at one point ' + both + '; build all-counts cwUnm ' + f(cwE, 1) + ' vs MLB hi ' + f(cwM.hi, 1) + ' → branch ' + branch + '**');
P('Added after the first read: restricted to the points that keep every group\'s split within 3 points of MLB\'s (kept): zone halfway ' + kHz + ', mismatch halfway ' + kHm + ', both ' + kBoth + ' → ' + (farther ? (kBoth ? '(i)' : kHz !== kHm ? '(ii)' : '(ii-0)') : branch));
if (opt.md) fs.writeFileSync(opt.md, out.join('\n') + '\n');
