// How much carry must a ball lose toward the opposite field? Distance gaps (ours less MLB's, ft) by launch and side for several sliceLift values, lift refitted so the middle stays. (state.md 496q)   node slicetest.js [CACHE]
'use strict';
const { loadCore } = require('../../load'), F = require('../../../flightfit'); const B3 = loadCore(), P0 = B3.tune.BALL;
(async () => {
  let all = (await F.readBalls(process.argv[2] || '/root/b3-audit/cache', B3, {})).balls.filter((b) => b.ev >= 85 && b.la >= 10 && b.la < 50); all = all.filter((b, i) => i % 3 === 0);
  const D = [['pulled 30+', 30, 91], ['pulled 15-30', 15, 30], ['0-15 pulled', 0, 15], ['0-15 opposite', -15, 0], ['opposite 15-30', -30, -15], ['opposite 30+', -91, -30]], L = [[10, 20], [20, 30], [30, 50]];
  for (const [sl, lf] of [[P0.sliceLift, 1], [0.016, 1.02], [0.02, 1.03], [0.025, 1.04]]) {
    const P = Object.assign({}, P0, { sliceLift: sl, lift: P0.lift * lf }), g = {}; let hr = 0, m = 0;
    for (const b of all) { const f = F.airFlight(b, P); hr += f.hr; m += b.res === 'home_run'; for (const l of L) for (const d of D) if (b.la >= l[0] && b.la < l[1] && b.pull >= d[1] && b.pull < d[2]) { const k = l[0] + d[0]; g[k] = g[k] || [0, 0]; g[k][0] += f.r - b.dist; g[k][1]++; } }
    console.log('sliceLift ' + sl + ', lift x ' + lf + '; homers ours/MLB ' + (hr / m).toFixed(3)); for (const l of L) console.log('  ' + l.join('-') + ' deg: ' + D.map((d) => d[0] + ' ' + (g[l[0] + d[0]][0] / g[l[0] + d[0]][1]).toFixed(1)).join(' | '));
  }
})();
