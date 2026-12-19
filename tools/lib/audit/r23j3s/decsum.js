// R2.3j3s: measure 3's slopes (adapted): head, combined, and each engine with the other's BALL keys.  node decsum.js out/speed-dec
'use strict';
const fs = require('fs'), path = require('path'), dir = process.argv[2], C = {};
for (const f of fs.readdirSync(dir)) { const [e, l] = f.split('-'); const x = JSON.parse(fs.readFileSync(path.join(dir, f), 'utf8')); const k = e + '|' + l;
  C[k] = C[k] || { ft: x.ft, bip: 0, ifh: 0, dp: 0, g: 0 }; for (const q of ['bip', 'ifh', 'dp', 'g']) C[k][q] += x[q]; }
for (const e of ['head', 'headCB', 'combHB', 'comb']) { const lo = C[e + '|L30'], hi = C[e + '|L70'], p = (c) => 100 * c.ifh / c.bip, se = (c) => 100 * Math.sqrt(c.ifh / c.bip * (1 - c.ifh / c.bip) / c.bip);
  const s = (p(hi) - p(lo)) / (hi.ft - lo.ft), sse = Math.hypot(se(hi), se(lo)) / (hi.ft - lo.ft);
  console.log(e.padEnd(7) + ' infield hits ' + p(lo).toFixed(2) + ' / ' + p(hi).toFixed(2) + ' % of BIP, slope +' + s.toFixed(3) + ' +- ' + sse.toFixed(3) + '; DP ' + (100 * lo.dp / lo.bip).toFixed(2) + ' / ' + (100 * hi.dp / hi.bip).toFixed(2) + ' %'); }
