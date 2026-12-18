'use strict';
// R2.3k4b: prints the engine's spreads against MLB's (scatter.js's measure). Usage: node compare.js MLB.json ENGINE.json [YEAR]
const M = require(require('path').resolve(process.argv[2])), E = require(require('path').resolve(process.argv[3])).scatter, y = process.argv[4] || '2024';
const m = M.years[y], yrs = Object.keys(M.years);
const r = (a, b) => (b ? (a / b).toFixed(2) : '-');
console.log('pair gap SD (in), engine / MLB ' + y + ' [ratio]; MLB other years');
for (const k of ['pooled', 'within', 'between']) console.log(' ', k.padEnd(8), ['gx', 'gz', 'rx', 'rz', 'lx', 'lz', 'bx', 'bz', 'Gz'].map((c) => c + ' ' + E.pairs[k][c] + '/' + m.pairs[k][c] + ' [' + r(E.pairs[k][c], m.pairs[k][c]) + ']').join('  '));
const V = ['px', 'pz', 'rx', 'rz', 'hx', 'ivb', 'ex', 'ez'];
for (const kind of ['within', 'count', 'p2p']) {
  console.log('\n' + kind + ' (in): engine / MLB ' + y + ' [ratio]');
  for (const t of Object.keys(m.types)) { const e = E.types[t]; if (!e) continue; console.log(' ', t.padEnd(3), V.map((v) => v + ' ' + e[kind][v] + '/' + m.types[t][kind][v] + ' [' + r(e[kind][v], m.types[t][kind][v]) + ']').join('  ')); }
}
console.log('\nbetween pitchers, type less FF (mean ± true SD across pitcher-seasons, sampling noise out, in): engine / MLB ' + y);
for (const t of Object.keys(m.types)) { const e = E.types[t]; if (!e || t === 'FF') continue; console.log(' ', t.padEnd(3), V.map((v) => v + ' ' + (e.between[v] ? e.between[v].mean + '±' + e.between[v].true : '-') + ' / ' + (m.types[t].between[v] ? m.types[t].between[v].mean + '±' + m.types[t].between[v].true : '-')).join('  ')); }
console.log('\nby count group, within SD of the plate spot and early path (in): engine / MLB ' + y);
for (const t of Object.keys(m.types)) { const e = E.types[t]; if (!e) continue; console.log(' ', t.padEnd(3), Object.keys(e.byCount).map((c) => c + ' ' + ['px', 'pz', 'ex', 'ez'].map((v) => e.byCount[c][v] + '/' + m.types[t].byCount[c][v]).join(' ')).join(' | ')); }
