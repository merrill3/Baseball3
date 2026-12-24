// The rule tested as if a good build existed: the point's own seasons and noise, with the lines it misses put back to today's mean, a gate to MLB (nothing else touched), then the same with each gate a stated step off.   node size.js SEEDS LINE_ID|GATE ... [--build=point]
'use strict';
const path = require('path'), { spawnSync } = require('child_process'), L = require('../rule/lib'), R = require('../rule/rule'), ROOT = path.resolve(__dirname, '../../../..');
const pos = process.argv.slice(2).filter((a) => !a.startsWith('--')), build = (process.argv.find((a) => a.startsWith('--build=')) || '--build=point').slice(8), rule = R.load(path.join(__dirname, 'rule.json')), dir = path.join(ROOT, rule.seasons.dir), seeds = L.seeds(pos[0]), n = seeds.length;
const H = L.loadSeasons(dir, 'today', seeds), B = L.loadSeasons(dir, build, seeds), C = L.columns(rule, H, B), shift = {}; const gate = pos.slice(1).filter((x) => /^\d[ab]?$/.test(x)); for (const id of pos.slice(1).filter((x) => !gate.includes(x))) shift[id] = L.mean(C[id].h) - L.mean(C[id].b);
console.log('put back to today\'s mean:', [...Object.entries(shift).map((x) => x[0] + ' ' + x[1].toFixed(3))].concat(gate.map((g) => 'gate ' + g + ' to 0')).join(', '));
for (const m of [12, 24]) {
  const W = L.draw(n, m, 4000, true, L.rng(1)), X = JSON.parse(spawnSync(rule.reader, { cwd: ROOT, shell: true, encoding: 'utf8', maxBuffer: 1 << 30, input: JSON.stringify({ dir, head: 'today', build, seeds, sets: W.map((w) => Array.from(w)) }) }).stdout); for (const g of gate) shift[g] = -L.mean(X[g].build); const all = (s) => L.chance(rule, C, W, m, X, s), r = all(shift);
  console.log(m + ' seasons: a build like the point with those put back passes everything ' + r.all.toFixed(1) + ' %; lowest alone: ' + Object.entries(r.alone).sort((a, b) => a[1] - b[1]).slice(0, 5).map((x) => x[0] + ' ' + x[1].toFixed(0)).join(', '));
  for (const l of rule.lines.filter((x) => x.kind === 'gate')) console.log('   ' + l.id + ' off by ' + l.off + ': ' + [-1, 1].map((s) => all(Object.assign({}, shift, { [l.id]: s * l.off - L.mean(X[l.id].build) })).all.toFixed(1) + ' %').join(' / '));
}
