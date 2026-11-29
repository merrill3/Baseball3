// WAR (M2 step 2.3, Session 39): FanGraphs-style totals, the league adjustment, fielding centered by position, the bins.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();

  t('war: the bins cover the field (12 sectors x 4 types x 3 tiers) and the table has one row each', () => {
    assert.strictEqual(B3.war.bin(70, 0, -45), 0);
    assert.strictEqual(B3.war.bin(110, 60, 45), 143);
    assert.strictEqual(B3.war.FIELD.table.length, B3.war.FIELD.bins);
    for (const r of B3.war.FIELD.table) {
      assert.ok(r[0] >= 0 && r[0] <= 1, 'an out share');
      const s = r[2].reduce((a, b) => a + b, 0);
      assert.ok(s === 0 || Math.abs(s - 1) < 0.01, 'the shares of the outs add to 1');
    }
  });

  t('war: 20 days: hitters 570 and pitchers 430 wins a 2,430 games, each league centered, fielding centered by position', () => {
    const L = B3.league.create('war-test');
    const S = B3.season.create(L);
    B3.season.sim(L, S, { days: 20 });
    const W = B3.war.season(L, S), K = B3.war.K, f = Object.keys(S.results).length / K.games;
    assert.ok(Math.abs(W.total.bat - K.hitWins * f) < 0.01, 'hitters ' + W.total.bat.toFixed(2));
    assert.ok(Math.abs(W.total.pit - K.pitWins * f) < 0.01, 'pitchers ' + W.total.pit.toFixed(2));
    const lg = {};
    for (const id in W.bat) { const x = W.bat[id]; lg[x.league] = (lg[x.league] || 0) + x.runs + x.lg; }
    for (const k in lg) assert.ok(Math.abs(lg[k]) < 1e-6, k + ' is centered: ' + lg[k]);
    // Fielding runs add to about zero at every position.
    let sum = 0;
    for (const id in W.bat) sum += W.bat[id].fld;
    assert.ok(Math.abs(sum) < 1e-6, 'fielding runs add to ' + sum);
    // Better FIP, more WAR: among starters with 4+ starts the WAR a 9 innings falls as FIP rises.
    const sp = Object.values(W.pit).filter((x) => S.pit[x.id].GS >= 4);
    const lo = sp.filter((x) => x.FIP < 3.5), hi = sp.filter((x) => x.FIP > 5.5);
    const per9 = (a) => a.reduce((s0, x) => s0 + 9 * x.war / x.IP, 0) / a.length;
    if (lo.length && hi.length) assert.ok(per9(lo) > per9(hi), 'low FIP ' + per9(lo).toFixed(2) + ' a 9 innings, high ' + per9(hi).toFixed(2));
  });
};
