// R2.3f5: a mishit slows the batter out of the box (B3.ball.mishitOf, BALL.mishitBox). The loss is the contact's own when it
// carries one, else the exit speed mapped over BALL.mishitTop; at mishitBox 0 nothing plays differently; a positive size slows
// the batter on a mishit tapper (fewer infield hits) and not on a ball at the average loss.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const R = require('../replay');

module.exports = function (t) {
  t.test('mishitOf: the contact\'s own loss, else 1 - ev / mishitTop, clipped to 0-1', () => {
    const B3 = loadCore(), top = B3.tune.BALL.mishitTop;
    assert.strictEqual(B3.ball.mishitOf({ ev: 60, mis: 0.123 }), 0.123);
    assert.ok(Math.abs(B3.ball.mishitOf({ ev: top / 2 }) - 0.5) < 1e-12);
    assert.strictEqual(B3.ball.mishitOf({ ev: top + 10 }), 0);
    assert.strictEqual(B3.ball.mishitOf(null), null);
  });
  t.test('a swing\'s contact carries its mishit loss (0-1)', () => {
    const B3 = loadCore();
    let n = 0;
    const ip = B3.ball.inPlay;
    B3.ball.inPlay = function (g, c) { n++; assert.ok(c.mis >= 0 && c.mis <= 1, 'mis ' + c.mis); return ip.apply(this, arguments); };
    B3.game.sim(Object.assign(require('../lib/testteams').averagePair(), { type: 'regular', rng: B3.rng.create('mishit test') }));
    assert.ok(n > 20);
  });
  t.test('mishitBox: slower out of the box on mishit tappers only', () => {
    const B3 = loadCore();
    B3.tune.BALL.live = 1;
    const taps = [], mid = [];
    for (let k = 0; k < 400; k++) {
      taps.push({ ev: 50 + (k % 15), la: -12 + (k % 15), sp: -10 + (k * 7) % 20, stand: 'R', res: 'field_out', dist: null });
      mid.push({ ev: 50 + (k % 15), la: -12 + (k % 15), sp: -10 + (k * 7) % 20, stand: 'R', res: 'field_out', dist: null });
    }
    const avg = () => B3.tune.BALL.mishitMid; // a ball at the average loss: its start doesn't move
    const base = R.field(B3, taps, 1, { side: 'batter', crn: true }).t.eh;
    const baseMid = R.field(B3, mid, 1, { side: 'batter', crn: true, mis: avg }).t.eh;
    B3.tune.BALL.mishitBox = 1.5;
    assert.ok(R.field(B3, taps, 1, { side: 'batter', crn: true }).t.eh < base, 'tappers: fewer hits');
    assert.strictEqual(R.field(B3, mid, 1, { side: 'batter', crn: true, mis: avg }).t.eh, baseMid, 'the average loss: the same');
  });
};
