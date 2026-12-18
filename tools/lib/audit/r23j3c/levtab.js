// R2.3j3c: the lever table in ledger units. node levtab.js PTSDIR REF POINT... : for each point, the run ledger's contact groups
// (tools/runledger.js's "contact against conversion": count = runs a team-game from how many of each group, against MLB) and their
// change from REF, with runs, HR, K, mean LA and the mix a team-game. Measuring only.
'use strict';
const fs = require('fs'), path = require('path');
const [dir, ref, ...pts] = process.argv.slice(2);
const short = { 'hard grounders (90+, <10)': 'hardGB', 'liners (10-25 deg)': 'LD', 'soft grounders (<90 mph, <10 deg)': 'softGB', 'pop-ups (50+ deg)': 'PU',
  'fly balls 25-50 deg, <95 mph': 'softFB', 'fly balls 25-50 deg, 95+ mph': 'hardFB' };
const order = ['softGB', 'hardGB', 'LD', 'softFB', 'hardFB', 'PU'];
const read = (p) => { const j = JSON.parse(fs.readFileSync(path.join(dir, p + '.ledger.json'), 'utf8')); const g = {};
  for (const r of j.groups) g[short[r.group]] = r; const c = Object.fromEntries(order.map((k) => [k, g[k].count]));
  c.total = order.reduce((s, k) => s + g[k].count, 0); c.runs = j.runs.eng_score_cols; c.gap = j.runs.eng_re - j.runs.mlb_re;
  c.n = Object.fromEntries(order.map((k) => [k, g[k].eng_per_tg])); c.mlbn = Object.fromEntries(order.map((k) => [k, g[k].mlb_per_tg])); return c; };
const R = read(ref), f = (x) => (x >= 0 ? '+' : '') + x.toFixed(3);
console.log('count part a team-game (runs, engine against MLB), then [change from ' + ref + ']');
console.log('point'.padEnd(10) + order.map((k) => k.padStart(16)).join('') + '      mix total     runs (RE gap)');
for (const p of [ref, ...pts]) { const c = read(p);
  console.log(p.padEnd(10) + order.map((k) => (f(c[k]) + (p === ref ? '' : ' [' + f(c[k] - R[k]) + ']')).padStart(16)).join('') +
    ('  ' + f(c.total) + (p === ref ? '' : ' [' + f(c.total - R.total) + ']')).padStart(20) + '  ' + c.runs.toFixed(3) + ' (' + f(c.gap) + ')'); }
console.log('MLB a team-game: ' + order.map((k) => k + ' ' + R.mlbn[k].toFixed(3)).join('  '));
