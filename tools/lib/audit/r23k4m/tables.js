'use strict';
// R2.3k4m (state.md 320): the report's tables, as markdown, from out/mlb.json (MLB, cache v2 2024-26) and out/runs/*.json (the
// engine runs of runs.sh, seeds 1-2), plus k4b's out/mlb.json for (d) (pairs.between by year). Nothing is computed here that is not
// a read of those files, except the per-part shares of (c): extra = (behind out-of-zone % of the build) - (the head's), part = (the
// build's out-of-zone %) - (the same with the part off); share = part / extra. Usage: node tables.js [part]
const fs = require('fs'), path = require('path');
const O = path.join(__dirname, 'out'), M = require(path.join(O, 'mlb.json')), K = require('../r23k4b/out/mlb.json');
const run = (n, s) => require(path.join(O, 'runs', n + '-s' + s + '.json'));
const f = (x, d = 2) => (x === null || x === undefined || Number.isNaN(x) ? '-' : (+x).toFixed(d));
const Y = ['2024', '2025', '2026'], G = ['0-0', 'even', 'ahead', 'behind'];
const part = process.argv[2] || 'all', out = [];
const row = (...c) => out.push('| ' + c.join(' | ') + ' |');
const hdr = (...c) => { row(...c); row(...c.map(() => '---')); };

if (part === 'all' || part === 'a') {
  out.push('**(a) MLB: the type gap (non-four-seam types\' mean plate spot less the same pitcher-season\'s four-seamer in the same group), inches**');
  hdr('year', 'units', '0-0 raw/true', 'even', 'ahead', 'behind', 'ea (even+ahead)', 'shrink vs ea raw [95 %]', 'true', 'vs even', 'vs ahead', 'vs ea0', 'vs 0-0');
  for (const y of Y) { const g = M.years[y].gap, s = g.shrink, c = (k) => f(g.groups[k].raw, 2) + ' / ' + f(g.groups[k].true, 2);
    row(y, g.units, c('0-0'), c('even'), c('ahead'), c('behind'), c('ea'), f(s.ea.raw, 3) + ' [' + g.boot.raw.join(', ') + ']', f(s.ea.true, 3), f(s.even.raw, 3), f(s.ahead.raw, 3), f(s.ea0.raw, 3), f(s['0-0'].raw, 3)); }
  out.push('', '**(a) MLB by type, 2024-26 mean of the raw distance (in), and the shrink vs ea**');
  hdr('type', 'units/yr', '0-0', 'even', 'ahead', 'behind', 'ea', 'shrink vs ea');
  for (const t of Object.keys(M.years['2024'].gap.byType)) { const m = (k) => Y.reduce((a, y) => a + M.years[y].gap.byType[t][k].raw, 0) / 3;
    row(t, f(Y.reduce((a, y) => a + M.years[y].gap.byType[t].units, 0) / 3, 0), f(m('0-0')), f(m('even')), f(m('ahead')), f(m('behind')), f(m('ea')), f(1 - m('behind') / m('ea'), 3)); }
  out.push('', '**(a) MLB, x and z components of the gap (signed means, in; z below the four-seamer is negative), 2024-26 mean**');
  hdr('group', 'dx (glove side +)', 'dz');
  for (const g of [...G, 'ea']) row(g, f(Y.reduce((a, y) => a + M.years[y].gap.groups[g].dx, 0) / 3, 2), f(Y.reduce((a, y) => a + M.years[y].gap.groups[g].dz, 0) / 3, 2));
  out.push('', '**(a) the engine: the head, and the build at q2 (seeds 1, 2)**');
  hdr('run', 'units', '0-0 raw/true', 'even', 'ahead', 'behind', 'ea', 'shrink vs ea raw [95 %]', 'true', 'vs even', 'vs ahead', 'vs ea0', 'vs 0-0');
  for (const n of ['head', 'q2']) for (const s of [1, 2]) { const g = run(n, s).measure.gap, sh = g.shrink, c = (k) => f(g.groups[k].raw, 2) + ' / ' + f(g.groups[k].true, 2);
    row(n + ' s' + s, g.units, c('0-0'), c('even'), c('ahead'), c('behind'), c('ea'), f(sh.ea.raw, 3) + ' [' + g.boot.raw.join(', ') + ']', f(sh.ea.true, 3), f(sh.even.raw, 3), f(sh.ahead.raw, 3), f(sh.ea0.raw, 3), f(sh['0-0'].raw, 3)); }
  out.push('', '**(a) the engine head by type, raw distance (in), seed 1 / seed 2 mean**');
  hdr('type', '0-0', 'even', 'ahead', 'behind', 'ea', 'shrink vs ea');
  for (const t of Object.keys(run('head', 1).measure.gap.byType)) { const m = (k) => [1, 2].reduce((a, s) => a + (run('head', s).measure.gap.byType[t] ? run('head', s).measure.gap.byType[t][k].raw : NaN), 0) / 2;
    row(t, f(m('0-0')), f(m('even')), f(m('ahead')), f(m('behind')), f(m('ea')), f(1 - m('behind') / m('ea'), 3)); }
}
if (part === 'all' || part === 'b') {
  out.push('', '**(b) the within-pitcher plate-spot SD (in; px and pz pooled, pitch-weighted over types), by count group**');
  hdr('source', ...G, 'behind / ea-pool');
  const ea = (p, w) => p.even; // placeholder replaced below
  const line = (nm, p) => row(nm, ...G.map((g) => f(p[g], 3)), f(p.behind / ((p.even + p.ahead) / 2), 3));
  for (const y of Y) line('MLB ' + y, M.years[y].spread.pooled);
  for (const n of ['head', 'q2']) for (const s of [1, 2]) line(n + ' s' + s, run(n, s).measure.spread.pooled);
  out.push('', '(behind / ea-pool = behind over the mean of even and ahead, unweighted.)', '', '**(b) by type, MLB 2024-26 mean (px, pz in) and the engine head (seed 1)**');
  hdr('type', ...G.map((g) => 'MLB ' + g), ...G.map((g) => 'head ' + g));
  for (const t of Object.keys(M.years['2024'].spread.byType)) {
    const mm = (g) => { let n = 0, v = 0; for (const y of Y) { const c = M.years[y].spread.byType[t][g]; if (c) { n += c.n; v += c.n * (c.px ** 2 + c.pz ** 2) / 2; } } return Math.sqrt(v / n); };
    const hh = (g) => { const c = run('head', 1).measure.spread.byType[t] && run('head', 1).measure.spread.byType[t][g]; return c ? Math.sqrt((c.px ** 2 + c.pz ** 2) / 2) : NaN; };
    row(t, ...G.map((g) => f(mm(g), 2)), ...G.map((g) => f(hh(g), 2))); }
}
if (part === 'all' || part === 'c') {
  out.push('', '**(c) the build (q2): pitches outside the engine\'s zone, by count group, with each part off alone (levers kept)**');
  const names = [['head', 'the head'], ['levers1', 'build, levers at 1'], ['q2', 'build q2 (all parts on)'], ['offtype', 'q2, location by type off'], ['offspot', 'q2, spot offsets off'], ['offdrift', 'q2, drift off'], ['offrelc', 'q2, release link off'], ['offtypespot', 'q2, type + spot off'], ['offall4', 'q2, all four parts off'], ['offlevers', 'q2, levers at 1 (parts on)']];
  for (const s of [1, 2]) {
    out.push('', 'seed ' + s + ' (the share = the part\'s points of behind pitches returned to the zone over the build\'s extra misses = q2 less the head)');
    hdr('run', 'zone % behind', 'out-of-zone % behind', 'zone % even-ahead', 'zone % 0-0', 'zone % even', 'zone % ahead', 'behind: chase+waste %', 'part (pts)', 'share of extra');
    const base = run('q2', s).byGroup.behind.zone_pct, head = run('head', s).byGroup.behind.zone_pct, extra = head - base; // extra misses in points of pitches
    for (const [n, label] of names) { const r = run(n, s), b = r.byGroup.behind, ea = r.countGroups['even-ahead'].zone_pct, d = r.byGroup.behind.zone_pct - base;
      row(label, f(b.zone_pct), f(100 - b.zone_pct), f(ea), f(r.byGroup['0-0'].zone_pct), f(r.byGroup.even.zone_pct), f(r.byGroup.ahead.zone_pct), f(b.bin_pct.chase + b.bin_pct.waste), n.startsWith('off') ? f(d) : '', n.startsWith('off') ? f(d / extra, 2) : ''); }
    out.push('(extra misses = the head\'s behind zone % less q2\'s = ' + f(extra) + ' points of behind pitches)');
  }
  out.push('', '**(c) the same parts-off runs from the build with its levers at 1 (set=1, relc 1.35: no zone scale, no count multiplier); extra = the head\'s behind zone % less this build\'s**');
  hdr('seed', 'run', 'zone % behind', 'out-of-zone % behind', 'part (pts)', 'share of extra');
  for (const s of [1, 2]) { const base = run('levers1', s).byGroup.behind.zone_pct, extra = run('head', s).byGroup.behind.zone_pct - base;
    row(s, 'the head', f(run('head', s).byGroup.behind.zone_pct), f(100 - run('head', s).byGroup.behind.zone_pct), '', '');
    row(s, 'build, levers at 1', f(base), f(100 - base), '', 'extra ' + f(extra));
    for (const [n, l] of [['l1offtype', 'location by type off'], ['l1offspot', 'spot offsets off'], ['l1offdrift', 'drift off'], ['l1offrelc', 'release link off'], ['l1offtypespot', 'type + spot off'], ['l1offall4', 'all four off']]) { const z = run(n, s).byGroup.behind.zone_pct; row(s, l, f(z), f(100 - z), f(z - base), f((z - base) / extra, 2)); } }
  out.push('', '**(c) the behind group\'s pitches by Savant\'s attack-zone bin (%)**');
  hdr('run', 'seed', 'heart', 'shadowIn', 'shadowOut', 'chase', 'waste');
  for (const n of ['head', 'q2', 'offall4']) for (const s of [1, 2]) { const b = run(n, s).byGroup.behind.bin_pct; row(n, s, f(b.heart), f(b.shadowIn), f(b.shadowOut), f(b.chase), f(b.waste)); }
}
if (part === 'all' || part === 'd') {
  out.push('', '**(d) the between-pitcher part of the pair gap (in; k4b\'s pairSpread, formH3 gap and its terms, x / z)**');
  hdr('source', 'gap x', 'gap z', 'release r x', 'r z', 'plate spot l x', 'l z', 'break b x', 'b z');
  const bl = (nm, b) => row(nm, f(b.gx, 3), f(b.gz, 3), f(b.rx, 3), f(b.rz, 3), f(b.lx, 3), f(b.lz, 3), f(b.bx, 3), f(b.bz, 3));
  for (const y of Y) bl('MLB ' + y, K.years[y].pairs.between);
  const nm = [['head', 'the head'], ['levers1', 'build, levers at 1'], ['q2', 'q2'], ['offtype', 'q2, location by type off'], ['offspot', 'q2, spot offsets off'], ['offdrift', 'q2, drift off'], ['offrelc', 'q2, release link off'], ['offtypespot', 'q2, type + spot off'], ['offall4', 'q2, all four off'], ['offlevers', 'q2, levers at 1']];
  for (const s of [1, 2]) for (const [n, l] of nm) bl(l + ' s' + s, run(n, s).scatter.pairs.between);
  out.push('', 'the same on the pooled (within + between) gap SD, for scale: MLB ' + Y.map((y) => y + ' ' + f(K.years[y].pairs.pooled.gx, 2) + ' / ' + f(K.years[y].pairs.pooled.gz, 2)).join(', '));
}
if (part === 'all' || part === 'e') {
  out.push('', '**(e) the matched share by count group (matched pairs / all pairs, %; the pair\'s second pitch\'s count), and the pair share of each group**');
  hdr('source', ...G.map((g) => g + ' matched'), 'all', ...G.map((g) => g + ' pair share'));
  const mt = (nm, T) => row(nm, ...G.map((g) => f(100 * T.bySecond[g].matched, 2)), f(100 * T.bySecond.all.matched, 2), ...G.map((g) => f(100 * T.bySecond[g].share, 1)));
  for (const y of Y) { const A = M.years[y].matched; mt('MLB ' + y + ' h3', A.find((x) => x.def === 'h3')); mt('MLB ' + y + ' formH3', A.find((x) => x.def === 'formH3')); }
  for (const n of ['head', 'q2']) for (const s of [1, 2]) mt(n + ' s' + s + ' formH3', run(n, s).measure.matched[0]);
  const sf = require('./measure').shortfall;
  out.push('', '**(e) the head\'s shortfall against MLB\'s formH3 (the 19.9 % target; the engine\'s own formula on MLB), points: total, rate part, mix part; and per group**');
  hdr('head seed', 'MLB year', 'total', 'rate', 'mix', ...G.map((g) => g + ' rate'), ...G.map((g) => g + ' mix'), ...G.map((g) => g + ' matched diff'));
  for (const s of [1, 2]) for (const y of Y) { const r = sf(run('head', s).measure.matched[0], M.years[y].matched.find((x) => x.def === 'formH3')); row(s, y, f(r.total), f(r.rate), f(r.mix), ...G.map((g) => f(r.groups[g].rate_pts)), ...G.map((g) => f(r.groups[g].mix_pts)), ...G.map((g) => f(r.groups[g].matched_diff_pts))); }
  out.push('', '(by the first pitch\'s count, 2024 h3 and head s1)');
  hdr('source', ...G);
  row('MLB 2024 h3', ...G.map((g) => f(100 * M.years['2024'].matched.find((x) => x.def === 'h3').byFirst[g].matched, 2)));
  row('head s1', ...G.map((g) => f(100 * run('head', 1).measure.matched[0].byFirst[g].matched, 2)));
}
console.log(out.join('\n'));
