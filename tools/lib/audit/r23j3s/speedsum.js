// R2.3j3s: speed.js's runs summed: infield hits % of balls in play by engine, adapt and Speed; the slope a ft/s (70 against 30) with a
// binomial SE, the flat / adapted ratio, against MLB's +0.34 (runningdefense.js REAL).  node speedsum.js out/speed
'use strict';
const fs = require('fs'), path = require('path');
const dir = process.argv[2], C = {};
for (const f of fs.readdirSync(dir)) { if (!f.endsWith('.json')) continue; const [e, l, a] = f.replace('.json', '').split('-'); const k = e + '|' + l + '|' + a; const x = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8'));
  C[k] = C[k] || { ft: x.ft, adapt: x.adapt, bip: 0, ifh: 0, g: 0, dp: 0 }; for (const q of ['bip', 'ifh', 'g', 'dp']) C[k][q] += x[q]; }
const out = {};
for (const e of ['head', 'comb']) for (const a of ['adef', 'a0']) {
  const lo = C[e + '|L30|' + a], hi = C[e + '|L70|' + a];
  const p = (c) => 100 * c.ifh / c.bip, se = (c) => 100 * Math.sqrt((c.ifh / c.bip) * (1 - c.ifh / c.bip) / c.bip);
  const dft = hi.ft - lo.ft, slope = (p(hi) - p(lo)) / dft, sse = Math.sqrt(se(hi) ** 2 + se(lo) ** 2) / dft;
  out[e + '|' + a] = { adapt: lo.adapt, ft: [lo.ft, hi.ft], ifh: [p(lo), p(hi)], se: [se(lo), se(hi)], slope, sse, games: lo.g };
  console.log(e.padEnd(5) + ' adapt ' + String(lo.adapt).padEnd(4) + ' Speed 30 (' + lo.ft.toFixed(2) + ' ft/s) ' + p(lo).toFixed(2) + '%  70 (' + hi.ft.toFixed(2) + ') ' + p(hi).toFixed(2) + '%  slope +' + slope.toFixed(3) + ' +- ' + sse.toFixed(3) + ' points a ft/s  (' + lo.g + ' games a cell)');
}
for (const e of ['head', 'comb']) { const A = out[e + '|adef'], F = out[e + '|a0'], r = F.slope / A.slope, rse = r * Math.sqrt((F.sse / F.slope) ** 2 + (A.sse / A.slope) ** 2);
  out[e + '|ratio'] = { r, rse }; console.log(e + ': flat / adapted ' + r.toFixed(2) + ' +- ' + rse.toFixed(2) + '; adapted vs MLB 0.34: ' + (A.slope - 0.34 >= 0 ? '+' : '') + (A.slope - 0.34).toFixed(3)); }
const dA = out['comb|adef'].slope - out['head|adef'].slope, dse = Math.hypot(out['comb|adef'].sse, out['head|adef'].sse);
console.log('combined - head adapted slope: ' + dA.toFixed(3) + ' +- ' + dse.toFixed(3));
fs.writeFileSync(path.join(dir, '..', 'speed.json'), JSON.stringify(out, null, 1) + '\n');
