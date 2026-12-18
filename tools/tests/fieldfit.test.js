// The fielders' fit (R2.3c4, tools/fieldfit.js): the score's in-park arithmetic on made-up cells, and the evaluation's
// common random numbers (the same balls and constants give the same counts every time; other constants give other counts).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const F = require('../fieldfit');

module.exports = function (t) {
  t.test('the score reads hits and total bases per in-park ball, cells weighted alike', () => {
    const acc = new Array(61 * 7).fill(0);
    // cell 0: 100 real in-park balls, 30 hits, 40 TB; engine 100 in-park, 20 hits, 40 TB. Cell 1: 60 and 60, all equal.
    acc.splice(0, 7, 100, 100, 30, 40, 100, 20, 40);
    acc.splice(7, 7, 60, 60, 6, 6, 60, 6, 6);
    acc.splice(14, 7, 10, 10, 9, 9, 10, 0, 0); // under 50 real in-park balls: left out of the cells
    acc.splice(60 * 7, 7, 170, 170, 45, 55, 170, 26, 46);
    const s = F.score(acc);
    assert.strictEqual(s.cells, 2);
    assert.ok(Math.abs(s.rms - Math.sqrt(0.01 / 2)) < 1e-12, 'rms ' + s.rms);
    assert.ok(Math.abs(s.real.h - 45 / 170) < 1e-12 && Math.abs(s.eng.tb - 46 / 170) < 1e-12);
  });
  t.test('each ball draws from its own generator: the same inputs give the same counts', () => {
    const B3 = loadCore();
    B3.tune.BALL.live = 1;
    const ev = F.makeEval(B3);
    const balls = [], ids = [];
    const rng = B3.rng.create('fieldfit test');
    for (let k = 0; k < 400; k++) {
      const la = -20 + 80 * rng.next(), evm = 60 + 50 * rng.next(), sp = -40 + 80 * rng.next();
      balls.push([evm, la, sp, 0, 0, 0]); ids.push(k);
    }
    const P = { reach: 8.3, glove: 4.4, catchAt: 0.045, bounceFric: 1.07 };
    const a = ev(balls, P, ids), b = ev(balls, P, ids);
    assert.deepStrictEqual(a, b);
    const c = ev(balls, Object.assign({}, P, { glove: 2.5 }), ids);
    assert.ok(c[60 * 7 + 5] > a[60 * 7 + 5], 'a smaller glove gives more hits: ' + c[60 * 7 + 5] + ' vs ' + a[60 * 7 + 5]);
  });
};
