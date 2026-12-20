// R2.4c1b part C, part 1 (fork.md 6.1-6.2): liners (10 <= LA < 25) hit rate by EV x direction cell, MLB against an arm (73-75); the
// excess per cell (n_arm x (rate_arm - rate_MLB)), split over the cell's hits by their engine-only category; the row by the map.
//   node partC1.js ARM [ARM2 ...]   -> out/partC1-<ARM>.json, and a table on stdout (ARM2...: read beside)
'use strict';
const fs = require('fs'), path = require('path');
const X = require('./lib');
const bl = require('./balls');
const S = [73, 74, 75];
const M = X.mlb().pooled;
const EVL = ['<80', '80–90', '90–95', '95–100', '100–105', '105–110', '110+'], DIR = ['pull', 'center', 'opp'];
function read(arm) {
  const A = X.armMean(arm, S);
  const n = Array(21).fill(0), h = Array(21).fill(0), cat = Array.from({ length: 21 }, () => Array(6).fill(0)), catN = Array(6).fill(0);
  for (const B of A.B) { for (let c = 0; c < 21; c++) { n[c] += B.ldN[c]; h[c] += B.ldH[c]; for (let k = 0; k < 6; k++) cat[c][k] += B.catH[c][k]; } for (let k = 0; k < 6; k++) catN[k] += B.catN[k]; }
  const ex = { over: 0, inf: 0, front: 0, behind: 0, tail: 0, other: 0 }, cells = [];
  for (let c = 0; c < 21; c++) {
    const rate = h[c] / n[c], mr = M.ldR[c], e = n[c] * (rate - mr);
    cells.push({ c, ev: EVL[Math.floor(c / 3)], dir: DIR[c % 3], n: n[c] / 3, rate, mlb: mr, mlbN: M.ldN[c], excess: e / 3 });
    if (!(e > 0)) continue;
    if (Math.floor(c / 3) >= 5) { ex.tail += e; continue; } // 105+ mph counted first
    const H = cat[c], tot = H.reduce((a, b) => a + b, 0); if (!tot) { ex.other += e; continue; }
    ex.over += e * H[0] / tot; ex.inf += e * H[1] / tot; ex.front += e * (H[2] + H[4] / 2) / tot; ex.behind += e * (H[3] + H[4] / 2) / tot; ex.other += e * H[5] / tot;
  }
  const total = Object.values(ex).reduce((a, b) => a + b, 0);
  const share = Object.fromEntries(Object.entries(ex).map(([k, v]) => [k, v / total]));
  let rows;
  if (share.tail >= 0.5) rows = ['E'];
  else {
    const order = [['A', share.over], ['B', share.inf], ['C', share.front], ['D', share.behind]].sort((a, b) => b[1] - a[1]);
    rows = [order[0][0]]; if (order[1][1] >= 0.3) rows.push(order[1][0]);
  }
  return { arm, cells, excessPerSeason: Object.fromEntries(Object.entries(ex).map(([k, v]) => [k, v / 3])), share, totalPerSeason: total / 3, rows, catN: catN.map((x) => x / 3), babip_ld: A.mean.babip_ld };
}
if (require.main === module) {
  const arms = process.argv.slice(2);
  for (const arm of arms) {
    const r = read(arm);
    fs.writeFileSync(path.join(X.OUT, 'partC1-' + X.safe(arm) + '.json'), JSON.stringify(r, null, 1) + '\n');
    console.log(`\n## ${arm}: liners' BABIP ${r.babip_ld.toFixed(3)}; excess hits a season ${r.totalPerSeason.toFixed(0)}; shares ` + Object.entries(r.share).map(([k, v]) => k + ' ' + (100 * v).toFixed(1) + '%').join(', ') + `; rows ${r.rows.join(', ')}`);
    console.log('| EV | dir | n a season | rate | MLB rate | excess hits a season |');
    for (const c of r.cells) console.log(`| ${c.ev} | ${c.dir} | ${c.n.toFixed(0)} | ${c.rate.toFixed(3)} | ${c.mlb.toFixed(3)} | ${c.excess.toFixed(1)} |`);
  }
}
module.exports = { read };
