// tools/replay.js's field part with the batter's side (R2.3f1): a right-handed batter's ball plays the same either way, a
// left-handed batter's ball is played by a left-handed batter (BALL.lefty counts), and the groups add up to the totals.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const R = require('../replay');

function made(B3, n, stand) {
  const rng = B3.rng.create('replay test ' + stand), out = [];
  for (let k = 0; k < n; k++) {
    const la = -25 + 70 * rng.next(), ev = 55 + 55 * rng.next(), sp = -40 + 80 * rng.next();
    out.push({ ev: ev, la: la, sp: sp, stand: stand, res: rng.next() < 0.3 ? 'single' : 'field_out', dist: null });
  }
  return out;
}

module.exports = function (t) {
  t.test('field: a right-handed batter plays the same with and without the side; a left-handed one runs to first quicker', () => {
    const B3 = loadCore();
    B3.tune.BALL.live = 1;
    const rh = made(B3, 300, 'R');
    const a = R.field(B3, rh, 1, { side: 'mirror', crn: true }), b = R.field(B3, rh, 1, { side: 'batter', crn: true });
    assert.deepStrictEqual(a.t, b.t, 'right-handed balls: the side changes nothing');
    // Soft grounders, the same ball each time: with BALL.lefty raised, a left-handed batter beats more throws; a right-handed
    // batter doesn't notice it.
    const soft = [];
    for (let k = 0; k < 400; k++) soft.push({ ev: 55 + (k % 30), la: -15 + (k % 20), sp: -35 + (k * 7) % 70, stand: 'L', res: 'field_out', dist: null });
    const base = R.field(B3, soft, 1, { side: 'batter', crn: true }).t.eh;
    const saved = B3.tune.BALL.lefty;
    B3.tune.BALL.lefty = 0.5;
    const quick = R.field(B3, soft, 1, { side: 'batter', crn: true }).t.eh;
    const mirrored = R.field(B3, soft, 1, { side: 'mirror', crn: true }).t.eh;
    B3.tune.BALL.lefty = saved;
    assert.ok(quick > base, 'BALL.lefty counts for a left-handed batter: ' + quick + ' vs ' + base);
    const mirroredBase = R.field(B3, soft, 1, { side: 'mirror', crn: true }).t.eh;
    assert.strictEqual(mirrored, mirroredBase, 'the mirrored way plays a right-handed batter (BALL.lefty unused)');
  });
  t.test('field: the groups and the sides add up to the totals, and the group gaps to the in-park gap', () => {
    const B3 = loadCore();
    B3.tune.BALL.live = 1;
    const balls = made(B3, 300, 'R').concat(made(B3, 200, 'L'));
    const F = R.field(B3, balls, 1, { crn: true });
    for (const k of ['n', 'rh', 'eh', 'rtb', 'etb', 'rhr', 'ehr']) {
      assert.strictEqual(F.groups.reduce((s, x) => s + x[k], 0), F.t[k], 'groups ' + k);
      assert.strictEqual(F.stand.R[k] + F.stand.L[k], F.t[k], 'sides ' + k);
    }
    const T = R.inPark(F.t), G = R.groupGaps(F);
    assert.ok(Math.abs(G.reduce((s, x) => s + x.dh, 0) - (T.eh - T.rh)) < 1e-12, 'hits');
    assert.ok(Math.abs(G.reduce((s, x) => s + x.dtb, 0) - (T.etb - T.rtb)) < 1e-12, 'total bases');
    assert.strictEqual(R.groupOf(85, 5), 0); assert.strictEqual(R.groupOf(95, 5), 1); assert.strictEqual(R.groupOf(95, 15), 2);
    assert.strictEqual(R.groupOf(75, 40), 3); assert.strictEqual(R.groupOf(85, 40), 4);
  });
};
