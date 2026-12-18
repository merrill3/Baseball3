'use strict';
// R2.3d4: the split in groups, seeds 1 and 2 averaged: change in count and in runs per 600 PA, Lift +1 SD and Ground-ball -1 SD.
// node groups.js NAME...
const fs = require('fs'), path = require('path');
const D = path.join(__dirname, 'out');
const G = [['K', /^K$/], ['BB/HBP', /^BB/], ['grounders', /^ground/], ['liners', /^line/], ['fly <300 ft', /^fly (<250|250-300)/], ['fly 300+ in park', /^fly (300-350|350\+) (out|1B|2B|E)/], ['fly HR', /^fly .* HR$/], ['pop-ups', /^popup/], ['other', /^other/]];
console.log('| point | side | ' + G.map((g) => g[0]).join(' | ') + ' | total |');
for (const n of process.argv.slice(2)) {
  const js = ['s1', 's2'].map((s) => JSON.parse(fs.readFileSync(path.join(D, n + '-' + s + '.json'))));
  for (const side of ['lift', 'ground']) {
    let tot = 0; const cells = G.map(([, re]) => {
      let dn = 0, dr = 0; for (const j of js) for (const c in j.split) if (re.test(c)) { dn += j.split[c][side + 'N'] / 2; dr += j.split[c][side + 'Runs'] / 2; }
      tot += dr; return (dn >= 0 ? '+' : '') + dn.toFixed(1) + ' / ' + (dr >= 0 ? '+' : '') + dr.toFixed(2);
    });
    console.log('| ' + n + ' | ' + side + ' | ' + cells.join(' | ') + ' | ' + tot.toFixed(2) + ' |');
  }
}
