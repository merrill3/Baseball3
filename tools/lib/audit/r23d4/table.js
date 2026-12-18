'use strict';
// R2.3d4: the sweep's table from out/NAME-s1.json, -s2.json and -cache.txt. node table.js NAME...
const fs = require('fs'), path = require('path');
const D = path.join(__dirname, 'out');
const BINS = ['<6', '6-9', '9-12', '12-15', '15-18', '18-21', '21+'];
for (const n of process.argv.slice(2)) {
  const j = (s) => { try { return JSON.parse(fs.readFileSync(path.join(D, n + '-' + s + '.json'))); } catch (e) { return null; } };
  const a = j('s1'), b = j('s2'); let c = ''; try { c = fs.readFileSync(path.join(D, n + '-cache.txt'), 'utf8'); } catch (e) { /* not yet */ }
  const lg = /runs ([\d.]+), HR ([\d.]+) a team-game; mean LA ([\d.]+)/.exec(c) || [];
  const all = /^all .*mean LA ([\d.]+) SD ([\d.]+) .*about (-?[\d.]+) runs/m.exec(c) || [];
  const row = (/^all[\s\S]*?wOBA by mean LA[^:]*: (.*)$/m.exec(c) || [])[1] || '';
  const w = row.split('|').map((x) => { const m = /([\d.]+) \((\d+)\)/.exec(x); return m ? +m[1] : null; });
  const best = w.reduce((k, x, i) => (x !== null && (k < 0 || x > w[k]) ? i : k), -1);
  const terc = [...c.matchAll(/^(low|middle|high) power .*about (-?[\d.]+) runs/mg)].map((m) => m[2]).join(' / ');
  const f = (x) => (x === undefined || x === null ? '-' : (Math.round(x * 100) / 100).toFixed(2));
  console.log('| ' + n + ' | ' + (a ? a.sets.join(' ') || 'today' : '-') + ' | ' + f(a && a.worth) + ' / ' + f(b && b.worth) + ' | ' + f(a && a.liftSide) + ' / ' + f(b && b.liftSide) +
    ' | ' + f(a && a.baseLA) + ' | ' + (lg[1] || '-') + ' | ' + (lg[2] || '-') + ' | ' + (lg[3] || '-') + ' | ' + (all[3] || '-') + ' (' + terc + ') | ' + (best >= 0 ? BINS[best] : '-') + ' | ' + w.map((x) => (x === null ? '-' : x.toFixed(3).slice(1))).join(' ') + ' |');
}
