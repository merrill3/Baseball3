// Jersey A's colors and numerals (M3 step 3.1 task 11, Session 48): every team in both schemes passes every contrast rule of
// B3.jersey.theme, and the drawn numerals lay out as block digits.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const J = B3.jersey;

  t('every team, light and dark: each color rule reads (the number 3:1, text 4.5:1)', () => {
    const low = {};
    let n = 0;
    for (const tm of B3.teams.list) {
      for (const scheme of ['light', 'dark']) {
        const th = J.theme(tm.colors, scheme);
        assert.ok(th.checks.length >= 15, 'all the checks');
        for (const c of th.checks) {
          n++;
          assert.ok(c.ratio >= c.need - 1e-9, tm.id + ' ' + scheme + ': ' + c.what + ' reads ' + c.ratio.toFixed(2) + ':1 (needs ' + c.need + ')');
          if (!low[c.what] || c.ratio < low[c.what]) low[c.what] = c.ratio;
        }
        for (const k in th.tokens) {
          assert.ok(/^--jy-/.test(k), 'a token of its own: ' + k);
          assert.ok(/^(#[0-9a-f]{6}|rgba\([\d,.]+\)|transparent)$/.test(th.tokens[k]), k + ' = ' + th.tokens[k]);
        }
      }
    }
    assert.strictEqual(n, 30 * 2 * J.theme(B3.teams.list[0].colors, 'light').checks.length);
  });

  t('the dark alternate is the team\'s, taken down to night; the rules for weak outlines and one brightness', () => {
    const K = B3.color;
    for (const tm of B3.teams.list) {
      const f = J.theme(tm.colors, 'dark').tokens['--jy-fabric'];
      assert.ok(K.lum(f) <= J.NIGHT + 1e-9, tm.id + ': ' + f);
      assert.strictEqual(J.theme(tm.colors, 'light').tokens['--jy-fabric'], '#f6f4ee');
    }
    // Indianapolis (a white second color) keys its white outline in light; Michigan (two colors of one brightness) gets a ring.
    const byId = (id) => B3.teams.byId(id).colors;
    assert.ok(J.theme(byId('IND'), 'light').info.key, 'Indianapolis: a keyline');
    assert.ok(J.theme(byId('MI'), 'light').info.gap, 'Michigan: a ring of fabric');
    assert.strictEqual(J.theme(byId('NYB'), 'light').tokens['--jy-num-fill'], B3.color.hex(B3.color.soft('#1F6F43')), 'the Bodegas wear their green, softened');
    assert.ok(J.theme(byId('NYB'), 'light').info.fillIsFirst);
  });

  t('the numerals: ten digits, set side by side, 162 wider than 96, unknown characters skipped', () => {
    for (let i = 0; i < 10; i++) {
      const g = J.DIGITS[String(i)];
      assert.ok(g && /^M[\dMLHVZ .]+$/.test(g.d), 'digit ' + i);
      assert.ok(g.x1 > g.x0 && g.x0 >= 0 && g.x1 <= 60);
      const nums = g.d.match(/[\d.]+/g).map(Number);
      assert.ok(nums.every((v) => v >= 0 && v <= 100), 'digit ' + i + ' stays on its grid');
    }
    const a = J.layout('96'), b = J.layout('162'), c = J.layout('1');
    assert.strictEqual(a.w, 60 + J.SPACE + 60);
    assert.strictEqual(b.w, 42 + J.SPACE + 60 + J.SPACE + 60);
    assert.strictEqual(c.w, 42);
    assert.ok(/^M0 24/.test(J.layout('2').d), 'the first digit starts at 0');
    assert.ok(J.layout('1').d.indexOf('M0 14') === 0, 'a 1 is moved to its left edge');
    assert.strictEqual(J.layout('x9').w, 60);
  });
};
