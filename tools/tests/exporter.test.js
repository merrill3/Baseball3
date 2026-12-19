// R2.4t: the engine exporter (tools/lib/audit/engine.js gameLines) replays the between-pitch events (wp, pb, bk, poe, sbe):
// the bases move, the runs reach the score columns on the pitch they followed (state.md 384).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { gameLines, COLUMNS } = require('../lib/audit/engine');
const { generatedPair } = require('../lib/testteams');

module.exports = function (t) {
  t.test('exporter: the between-pitch events move the bases and the score columns, all five seen', () => {
    const B3 = loadCore();
    // Sandbox only: the five events made frequent (a loaded core of this test's own; nothing outside it changes).
    B3.tune.WP.scale *= 8; B3.tune.WP.bk = 0.03; B3.tune.ERR.stealThrow = 0.3;
    const iB = COLUMNS.indexOf('bat_score'), iP = COLUMNS.indexOf('post_bat_score');
    const iI = COLUMNS.indexOf('inning'), iT = COLUMNS.indexOf('inning_topbot');
    const seen = { wp: 0, pb: 0, bk: 0, poe: 0, sbe: 0 }, runsOn = { wp: 0, pb: 0, bk: 0, poe: 0, sbe: 0 };
    for (let n = 0; n < 40; n++) {
      const rng = B3.rng.create('exporter:' + n);
      const g = B3.game.sim(Object.assign(generatedPair(B3, B3.rng.create('exporter-teams:' + n)), { rng, type: 'regular' }));
      const ctx = { pk: n, date: '2027-04-01', day: 0, last: { bat: {}, pit: {} }, sz: { top: 3.5, bot: 1.5 }, bad: { bases: 0, outs: 0, order: 0 } };
      const lines = gameLines(g, ctx).map((l) => l.split('\t'));
      for (const e of g.log) if (seen[e.e] !== undefined) { seen[e.e]++; runsOn[e.e] += e.sc.length; }
      assert.strictEqual(JSON.stringify(ctx.bad), '{"bases":0,"outs":0,"order":0}', 'game ' + n + ': ' + JSON.stringify(ctx.bad));
      const side = [0, 0]; // each side's last post_bat_score
      let prev = null;
      for (const r of lines) {
        const h = r[iT] === 'Bot' ? 1 : 0, key = r[iI] + r[iT];
        if (prev && prev.key === key) assert.strictEqual(+r[iB], prev.post, 'game ' + n + ': continuous inside ' + key);
        else assert.strictEqual(+r[iB], side[h], 'game ' + n + ': a half-inning starts at its side\'s score');
        assert.ok(+r[iP] >= +r[iB], 'post below pre');
        side[h] = +r[iP]; prev = { key, post: +r[iP] };
      }
      assert.ok(side[0] === g.score[0] && side[1] === g.score[1], 'game ' + n + ': the columns end at the final score ' + side + ' vs ' + g.score);
    }
    for (const k in seen) assert.ok(seen[k] > 0, 'event ' + k + ' never occurred');
    assert.ok(Object.values(runsOn).some((v) => v > 0), 'no run came on a between-pitch event');
  });
};
