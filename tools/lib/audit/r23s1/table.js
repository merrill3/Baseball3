'use strict';
// R2.3s1: prints the engine (mean of the seed files given) against MLB (out/mlb.json) in the cells of cells.js.
//   node tools/lib/audit/r23s1/table.js out/base-s1.json out/base-s2.json ... [--type=SI] [--group=zone,az,str,loc,plat]
const path = require('path');
const a = process.argv.slice(2);
const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const files = a.filter((s) => !s.startsWith('--'));
const E = files.map((f) => require(path.resolve(f)));
const M = require(path.join(__dirname, 'out', 'mlb.json')).cells;
const types = opt('type', 'FF,SI,FC,SL,CU,CH,FS').split(','), groups = opt('group', 'all,zone,az,str,cnt,loc,zloc,plat,platzone').split(',');
const sumE = (k) => { const s = { n: 0, sw: 0, wh: 0 }; for (const e of E) { const c = e.cells[k]; if (c) for (const f in c) s[f] = (s[f] || 0) + c[f]; } return s; };
const m = (k) => M['all#' + k] || { n: 0, sw: 0, wh: 0 };
const f1 = (x) => (Number.isFinite(x) ? x.toFixed(1) : '-');
const allKeys = new Set(); for (const e of E) for (const k in e.cells) allKeys.add(k); for (const k in M) if (k.startsWith('all#')) allKeys.add(k.slice(4));
for (const t of types) {
  const te = sumE(t + '|all'), tm = m(t + '|all');
  console.log('\n== ' + t + '  engine whiff ' + f1(100 * te.wh / te.sw) + ' (swing ' + f1(100 * te.sw / te.n) + ')  MLB ' + f1(100 * tm.wh / tm.sw) + ' (swing ' + f1(100 * tm.sw / tm.n) + ')');
  for (const gname of groups) {
    const ks = [...allKeys].filter((k) => k.startsWith(t + '|' + gname + ':') || (gname === 'all' && k === t + '|all')).sort();
    if (!ks.length) continue;
    // shift-share over this group's cells: the gap in whiffs per swing = within (MLB's swing mix x the engine's whiff less MLB's)
    // + mix (the engine's swing mix less MLB's x the engine's whiff)
    let within = 0, mix = 0;
    console.log('  ' + gname.padEnd(9) + 'cell'.padEnd(22) + 'pitch% E/M     swing% E/M     whiff% E/M    swings% E/M');
    for (const k of ks) {
      const e = sumE(k), q = m(k);
      const shE = e.sw / te.sw, shM = q.sw / tm.sw, wE = e.sw ? e.wh / e.sw : 0, wM = q.sw ? q.wh / q.sw : 0;
      within += shM * (wE - wM); mix += (shE - shM) * wE;
      console.log('  ' + ' '.repeat(9) + k.split('|')[1].padEnd(22) + (f1(100 * e.n / te.n) + '/' + f1(100 * q.n / tm.n)).padEnd(15) +
        (f1(100 * e.sw / e.n) + '/' + f1(100 * q.sw / q.n)).padEnd(15) + (f1(100 * wE) + '/' + f1(100 * wM)).padEnd(14) + f1(100 * shE) + '/' + f1(100 * shM));
    }
    if (gname !== 'all') console.log('  ' + ' '.repeat(9) + 'gap split: within cells ' + f1(100 * within) + ', swing mix ' + f1(100 * mix));
  }
}
