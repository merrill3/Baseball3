// The pinstripes style's colors (M3 step 3.1 task 10, Session 48): every team in both schemes passes every check of
// B3.pinstripes.theme (text on a card with tonight's thread under it, the weave on the cloth, Sim today, the script).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const P = B3.pinstripes;

  t('all 30 teams pass every contrast check, by day and by night', () => {
    const bad = [];
    const low = {};
    for (const tm of B3.teams.list) {
      for (const sc of ['light', 'dark']) {
        const th = P.theme(tm.colors, sc);
        assert.ok(th.checks.length >= 20, 'checks for ' + tm.id);
        for (const c of th.checks) {
          if (c.ratio < c.need) bad.push(tm.id + ' ' + sc + ': ' + c.what + ' ' + c.ratio.toFixed(2) + ' (needs ' + c.need + ')');
          const k = c.what;
          if (!low[k] || c.ratio < low[k].ratio) low[k] = { ratio: c.ratio, where: tm.id + ' ' + sc };
        }
      }
    }
    assert.deepStrictEqual(bad, []);
  });

  t('the tokens: every name is the style\'s own, every color a color', () => {
    const th = P.theme(['#1F6F43', '#D9822B'], 'light');
    for (const k in th.tokens) {
      assert.ok(k.indexOf('--ps-') === 0, k);
      assert.ok(/^(#[0-9a-f]{6}|rgba\(|transparent|linear-gradient\()/.test(th.tokens[k]), k + ' ' + th.tokens[k]);
    }
    assert.strictEqual(th.tokens['--ps-cloth'], '#faf9f5');
    assert.strictEqual(P.theme(['#1F6F43', '#D9822B'], 'light'), th, 'cached');
    assert.notStrictEqual(P.theme(['#1F6F43', '#D9822B'], 'dark').tokens['--ps-cloth'], '#faf9f5');
  });

  t('wins are never the faint ones: the colors swap only when the first can\'t stand on the cloth', () => {
    const swapped = [];
    for (const tm of B3.teams.list) for (const sc of ['light', 'dark']) if (P.theme(tm.colors, sc).swap) swapped.push(tm.id + ' ' + sc);
    // Salt Lake's white by day, Indianapolis's asphalt at night (the proposal's decision 6).
    assert.ok(swapped.includes('SLC light') && swapped.includes('IND dark'), swapped.join(', '));
    assert.ok(swapped.length <= 4, swapped.join(', '));
    // Detroit: two colors of one brightness still weave two different inks.
    const d = P.theme(B3.teams.byId('DET').colors, 'light');
    assert.notStrictEqual(d.win, d.loss);
  });

  t('a team\'s last ten in its own inks', () => {
    const r = P.lastTen([{ rs: 5, ra: 2 }, { rs: 1, ra: 12 }], ['#1F6F43', '#D9822B'], 'light');
    assert.strictEqual(r.length, 2);
    assert.ok(r[0].win && r[0].len === 3 && !r[1].win && r[1].len === 6);
    assert.notStrictEqual(r[0].color, r[1].color);
  });
};
