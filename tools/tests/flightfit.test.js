// The flight fit (R2.3c1, tools/flightfit.js): its fast copy of the first flight matches B3.ball.flight ball by ball, under
// today's constants and under others; the minimizers find a known minimum.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const F = require('../flightfit');

module.exports = function (t) {
  t.test('airFlight lands where B3.ball.flight does, home runs and wall balls included, under several sets of constants', () => {
    const B3 = loadCore(), rng = B3.rng.create('flightfit test');
    const sets = [{}, { drag: 0.0015, dragPow: 0.6, lift: 0.0013, liftFull: 25, sliceLift: 0.02, hookLift: 0.03, hookFrom: 8, hookTo: 30 }];
    const saved = Object.assign({}, B3.tune.BALL);
    let hr = 0, wall = 0;
    try {
      for (const s of sets) {
        Object.assign(B3.tune.BALL, saved, s);
        const P = Object.assign({}, B3.tune.BALL);
        for (let i = 0; i < 400; i++) {
          const ev = 70 + 50 * rng.next(), la = 6 + 64 * rng.next(), sp = -45 + 90 * rng.next(), stand = rng.next() < 0.5 ? 'R' : 'L';
          const b = { ev, la, sp, stand, pull: stand === 'R' ? -sp : sp, fence: B3.data.fenceAt(sp), wallH: B3.data.wallAt(sp) };
          const a = F.airFlight(b, P), e = B3.ball.flight({ ev, la, sp, pull: b.pull, spinZ: 0, airZ: 0 });
          assert.strictEqual(a.r, e.land.r, JSON.stringify(b));
          assert.strictEqual(a.hr, !!e.hr, JSON.stringify(b));
          if (e.hr) hr++; if (e.wall) wall++;
        }
      }
    } finally { Object.assign(B3.tune.BALL, saved); }
    assert.ok(hr > 20 && wall > 20, hr + ' home runs, ' + wall + ' wall balls');
  });

  t.test('R2.3c3: a contact\'s carry draws fly as airFlight\'s air and spin multipliers; no draw is z = 0; the spin floor is 0', () => {
    const B3 = loadCore(), rng = B3.rng.create('flightfit draws test'), B = B3.tune.BALL, P = Object.assign({}, B);
    let moved = 0;
    for (let i = 0; i < 300; i++) {
      const ev = 70 + 50 * rng.next(), la = 6 + 64 * rng.next(), sp = -45 + 90 * rng.next(), pull = rng.next() < 0.5 ? -sp : sp;
      const spinZ = Math.round(rng.normal(0, 1.5) * 1000) / 1000, airZ = Math.round(rng.normal(0, 1.5) * 1000) / 1000;
      const b = { ev, la, sp, pull, fence: B3.data.fenceAt(sp), wallH: B3.data.wallAt(sp) };
      const e = B3.ball.flight({ ev, la, sp, pull, spinZ, airZ });
      const a = F.airFlight(b, P, 1 + B.airSd * airZ, Math.max(0, 1 + B.spinSd * spinZ));
      assert.strictEqual(a.r, e.land.r, JSON.stringify([b, spinZ, airZ]));
      assert.strictEqual(a.hr, !!e.hr, JSON.stringify([b, spinZ, airZ]));
      assert.strictEqual(B3.ball.flight({ ev, la, sp, pull }).land.r, F.airFlight(b, P).r, 'a contact with no draws flies at z = 0');
      if (e.land.r !== F.airFlight(b, P).r) moved++;
    }
    assert.ok(moved > 250, moved + ' of 300 balls moved by their draws');
    // A spin draw past -1 / spinSd is no lift at all (no topspin from the draw): every such z lands the same.
    const deep = (z) => B3.ball.flight({ ev: 100, la: 30, sp: 0, pull: 0, spinZ: z }).land.r;
    assert.strictEqual(deep(-3), deep(-5));
    assert.ok(deep(-3) < deep(0) && deep(0) < deep(1), [deep(-3), deep(0), deep(1)].join(' '));
  });

  t.test('nelderMead and golden find a known minimum; rounded keeps tune.js-style precision', () => {
    const r = F.nelderMead((x) => (x[0] - 1) ** 2 + 3 * (x[1] + 2) ** 2 + 0.5 * (x[2] - 0.3) ** 2, [0, 0, 0], [0.5, 0.5, 0.5], 600);
    assert.ok(Math.abs(r.x[0] - 1) < 1e-2 && Math.abs(r.x[1] + 2) < 1e-2 && Math.abs(r.x[2] - 0.3) < 2e-2, JSON.stringify(r));
    assert.ok(Math.abs(F.golden((x) => (x - 0.00157) ** 2, 0.0012, 0.002, 1e-8) - 0.00157) < 1e-7);
    const p = F.rounded({ drag: 0.0015712345, lift: 0.00123456, dragPow: 0.76543, sliceLift: 0.0161234, hookLift: 0.025678, liftFull: 29.04, hookFrom: 12.96, hookTo: 27.31 });
    assert.deepStrictEqual(p, { drag: 0.001571, lift: 0.001235, dragPow: 0.765, sliceLift: 0.0161, hookLift: 0.0257, liftFull: 29, hookFrom: 13, hookTo: 27.3 });
  });
};
