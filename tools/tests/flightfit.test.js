// The old flight (R2.3c1, tools/flightfit.js), kept for the tools that compare with it: it lands every ball where the engine before
// state.md 513 did, under its own constants and under others (fixtures/flight-r23c3.json, made on that engine); the minimizers find a
// known minimum. Until 513 this held airFlight to B3.ball.flight itself; the engine now flies the joint build's ball
// (ball.test.js holds that one to fixtures/flight-a3.json).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const F = require('../flightfit');
const OLD = require('./fixtures/flight-r23c3.json');
const near6 = (a, b, m) => assert.ok(Math.abs(a - b) < 2e-6, m + ': ' + a + ' for ' + b);
// The standard park's fence then: 400, 375 at 25 degrees, 330 down the lines.
const fence = (sp) => { const a = Math.min(45, Math.abs(sp)); return a <= 25 ? 400 - a : 375 - 45 * (a - 25) / 20; };

module.exports = function (t) {
  t.test('airFlight lands where the engine before 513 did, home runs included, under several sets of constants', () => {
    const B3 = loadCore(), rng = B3.rng.create('flightfit test');
    const sets = [{}, { drag: 0.0015, dragPow: 0.6, lift: 0.0013, liftFull: 25, sliceLift: 0.02, hookLift: 0.03, hookFrom: 8, hookTo: 30 }];
    let hr = 0, wall = 0, k = 0;
    for (const s of sets) {
      const P = Object.assign(F.oldBall(B3), s);
      for (let i = 0; i < 400; i++) {
        const ev = 70 + 50 * rng.next(), la = 6 + 64 * rng.next(), sp = -45 + 90 * rng.next(), stand = rng.next() < 0.5 ? 'R' : 'L';
        const b = { ev, la, sp, stand, pull: stand === 'R' ? -sp : sp, fence: fence(sp), wallH: 8 }, a = F.airFlight(b, P), e = OLD.plain[k++];
        near6(a.r, e[0], JSON.stringify(b));
        assert.strictEqual(a.hr, !!e[1], JSON.stringify(b));
        hr += e[1]; wall += e[2];
      }
    }
    assert.ok(hr > 20 && wall > 20, hr + ' home runs, ' + wall + ' wall balls');
  });

  t.test('R2.3c3: a contact\'s carry draws fly as airFlight\'s air and spin multipliers', () => {
    const B3 = loadCore(), rng = B3.rng.create('flightfit draws test'), P = F.oldBall(B3);
    let moved = 0;
    for (let i = 0; i < 300; i++) {
      const ev = 70 + 50 * rng.next(), la = 6 + 64 * rng.next(), sp = -45 + 90 * rng.next(), pull = rng.next() < 0.5 ? -sp : sp;
      const spinZ = Math.round(rng.normal(0, 1.5) * 1000) / 1000, airZ = Math.round(rng.normal(0, 1.5) * 1000) / 1000;
      const b = { ev, la, sp, pull, fence: fence(sp), wallH: 8 };
      const a = F.airFlight(b, P, 1 + P.airSd * airZ, Math.max(0, 1 + P.spinSd * spinZ)), e = OLD.draws[i];
      near6(a.r, e[0], JSON.stringify([b, spinZ, airZ]));
      assert.strictEqual(a.hr, !!e[1], JSON.stringify([b, spinZ, airZ]));
      if (a.r !== F.airFlight(b, P).r) moved++;
    }
    assert.ok(moved > 250, moved + ' of 300 balls moved by their draws');
  });

  t.test('nelderMead and golden find a known minimum; rounded keeps tune.js-style precision', () => {
    const r = F.nelderMead((x) => (x[0] - 1) ** 2 + 3 * (x[1] + 2) ** 2 + 0.5 * (x[2] - 0.3) ** 2, [0, 0, 0], [0.5, 0.5, 0.5], 600);
    assert.ok(Math.abs(r.x[0] - 1) < 1e-2 && Math.abs(r.x[1] + 2) < 1e-2 && Math.abs(r.x[2] - 0.3) < 2e-2, JSON.stringify(r));
    assert.ok(Math.abs(F.golden((x) => (x - 0.00157) ** 2, 0.0012, 0.002, 1e-8) - 0.00157) < 1e-7);
    const p = F.rounded({ drag: 0.0015712345, lift: 0.00123456, dragPow: 0.76543, sliceLift: 0.0161234, hookLift: 0.025678, liftFull: 29.04, hookFrom: 12.96, hookTo: 27.31 });
    assert.deepStrictEqual(p, { drag: 0.001571, lift: 0.001235, dragPow: 0.765, sliceLift: 0.0161, hookLift: 0.0257, liftFull: 29, hookFrom: 13, hookTo: 27.3 });
  });
};
