// The carry spread's parts (R2.3c2 step 1, tools/lib/audit/carry/split.js): on made-up nested data with known park, game and
// ball SDs, the moment estimates find them; the bins take a systematic part out and leave the spread.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const C = require('../lib/audit/carry/split');

function made(rng, sdPark, sdGame, sdBall, sys) {
  const balls = [];
  for (let p = 0; p < 30; p++) {
    const pe = rng.normal(0, sdPark);
    for (let g = 0; g < 120; g++) {
      const ge = rng.normal(0, sdGame), n = 10 + Math.floor(rng.next() * 30); // unequal games
      for (let i = 0; i < n; i++) {
        const ev = 70 + 50 * rng.next(), la = 6 + 64 * rng.next(), pull = -45 + 90 * rng.next();
        balls.push({ ev, la, pull, park: 'p' + p, game: p * 1000 + g, e: (sys ? sys(ev, la) : 0) + pe + ge + rng.normal(0, sdBall) });
      }
    }
  }
  return balls;
}

module.exports = function (t) {
  t.test('the nested split finds known park, game and ball SDs', () => {
    const B3 = loadCore(), rng = B3.rng.create('carry split test');
    const balls = made(rng, 4, 6, 12);
    for (const b of balls) b.u = b.e;
    const r = C.nested(balls);
    assert.ok(Math.abs(Math.sqrt(r.ball) - 12) < 0.15, 'ball ' + Math.sqrt(r.ball));
    assert.ok(Math.abs(Math.sqrt(r.game) - 6) < 0.4, 'game ' + Math.sqrt(r.game));
    assert.ok(Math.abs(Math.sqrt(r.park) - 4) < 1.5, 'park ' + Math.sqrt(r.park)); // 30 parks: a loose estimate
    assert.strictEqual(r.parks, 30);
    // No game part: its estimate stays near 0.
    const none = made(rng, 0, 0, 12);
    for (const b of none) b.u = b.e;
    assert.ok(Math.sqrt(C.nested(none).game) < 1, 'game with none ' + Math.sqrt(C.nested(none).game));
  });

  t.test('the fine bins take a systematic part out and keep the spread', () => {
    const B3 = loadCore(), rng = B3.rng.create('carry bins test');
    const balls = made(rng, 0, 5, 10, (ev, la) => (ev - 95) - 0.02 * (la - 30) * (la - 30));
    const kept = C.demean(balls, 8);
    assert.ok(kept.length > balls.length * 0.5, kept.length + ' of ' + balls.length);
    const r = C.nested(kept);
    assert.ok(Math.abs(Math.sqrt(r.ball) - 10) < 0.6, 'ball ' + Math.sqrt(r.ball)); // the bin's own slope adds a little
    assert.ok(Math.abs(Math.sqrt(r.game) - 5) < 0.6, 'game ' + Math.sqrt(r.game));
  });

  t.test('the one-way split finds a known group SD', () => {
    const B3 = loadCore(), rng = B3.rng.create('carry oneway test'), balls = [];
    for (let k = 0; k < 400; k++) { const ke = rng.normal(0, 3); for (let i = 0; i < 40; i++) balls.push({ k: k, x: ke + rng.normal(0, 10) }); }
    const r = C.oneWay(balls, (b) => b.k, (b) => b.x, 20);
    assert.ok(Math.abs(Math.sqrt(r.between) - 3) < 0.5, 'between ' + Math.sqrt(r.between));
    assert.ok(Math.abs(Math.sqrt(r.within) - 10) < 0.2, 'within ' + Math.sqrt(r.within));
  });
};
