// Season stats (M2 step 2.2, Session 38): the rates on known lines, the league's constants, leaders by league and overall.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const near = (a, b, msg, tol) => assert.ok(Math.abs(a - b) < (tol || 1e-9), (msg || '') + ': ' + a + ' vs ' + b);

  t('stats: a batting line\'s rates', () => {
    const C = { w: B3.stats.WOBA, wOBA: 0.32, scale: 1.242, RperPA: 0.12, OBP: 0.32, SLG: 0.42 };
    const l = { G: 10, PA: 50, AB: 42, R: 8, H: 14, '2B': 3, '3B': 1, HR: 2, RBI: 9, BB: 6, HBP: 1, K: 10, SB: 1, CS: 0, SF: 1, GIDP: 1, FC: 0, ROE: 0 };
    const r = B3.stats.bat(l, C, 1);
    near(r.AVG, 14 / 42, 'AVG');
    near(r.OBP, 21 / 50, 'OBP');
    near(r.SLG, (14 + 3 + 2 + 6) / 42, 'SLG');
    near(r.BABIP, 12 / (42 - 10 - 2 + 1), 'BABIP');
    near(r.Kp, 20, 'K%');
    const w = B3.stats.WOBA, woba = (w.BB * 6 + w.HBP + w['1B'] * 8 + w['2B'] * 3 + w['3B'] + w.HR * 2) / 50;
    near(r.wOBA, woba, 'wOBA');
    near(r.OPSplus, 100 * (r.OBP / 0.32 + r.SLG / 0.42 - 1), 'OPS+');
    // A hitter's park: the same line is worth less.
    assert.ok(B3.stats.bat(l, C, 1.05).wRCplus < r.wRCplus);
    assert.ok(B3.stats.parkFactor('NM') > 1.04 && B3.stats.parkFactor('DAK') < 1);
  });

  t('stats: a pitching line\'s rates', () => {
    const C = { FIP: 3.1, ERA: 4.2 };
    const l = { outs: 60, BF: 85, H: 18, R: 9, ER: 8, BB: 6, HBP: 1, K: 22, HR: 3 };
    const r = B3.stats.pit(l, C, 1);
    assert.strictEqual(r.IP, '20.0');
    near(r.ERA, 3.6, 'ERA');
    near(r.WHIP, 24 / 20, 'WHIP');
    near(r.FIP, (39 + 21 - 44) / 20 + 3.1, 'FIP');
    near(r.KBBp, 100 * 16 / 85, 'K-BB%');
    near(r.ERAplus, 100 * 4.2 / 3.6, 'ERA+');
  });

  t('stats: the league\'s wOBA is its OBP and its FIP its ERA; leaders by league and overall, rates only qualified', () => {
    const L = B3.league.create('stats-test');
    const S = B3.season.create(L, { keepDays: 0 });
    B3.season.sim(L, S, { days: 3 });
    const C = B3.stats.constants(L, S);
    near(B3.stats.bat(C.bat, C, 1).wOBA, C.OBP, 'league wOBA', 1e-9);
    near(B3.stats.pit(C.pit, C, 1).FIP, C.ERA, 'league FIP', 1e-9);
    const ld = B3.stats.leaders(L, S, { n: 5 });
    const rows = B3.stats.players(L, S, 'bat', C);
    const byId = {};
    for (const r of rows) byId[r.id] = r;
    for (const scope of ['UL', 'DL', 'all']) {
      const avg = ld[scope].AVG;
      assert.ok(avg.length > 0);
      for (let i = 1; i < avg.length; i++) assert.ok(avg[i].value <= avg[i - 1].value);
      for (const x of avg) {
        assert.ok(byId[x.id].qualified, 'only qualified hitters lead a rate');
        if (scope !== 'all') assert.strictEqual(L.byId(x.team).league, scope);
      }
      const era = ld[scope].ERA;
      for (let i = 1; i < era.length; i++) assert.ok(era[i].value >= era[i - 1].value, 'ERA: lowest first');
    }
    assert.strictEqual(ld.all.HR[0].value, Math.max(ld.UL.HR[0].value, ld.DL.HR[0].value));
    const T = B3.stats.teams(L, S, C);
    assert.strictEqual(T.length, 30);
    let r = 0;
    for (const x of T) r += x.bat.R;
    assert.strictEqual(r, C.bat.R);
  });
};
