// The movement bridge (R2.1c, docs/overhaul/phase2-r21.md section 2; like R2.0a's anchor proof): a pitch at its type's norm (Spin
// 50, its own shape and speed draws at 0) plays exactly as its grade did before R2.1c, pitch by pitch and number for number, at
// Mastery 1 to 99, with arm slots, extensions, both hands and the fade; and the CPU throws each pitch exactly as often. The fixture
// was made on the code before R2.1c (tools/makebridge.js, tools/lib/bridge.js). The pitcher's pinned soft is set back to the
// old code's 0.95 (R2.1c moved the pin to bring the league's runs back to the middle of 4.3-4.6: B3.tune.PIT.soft), so the bridge
// checks the movement alone.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const bridge = require('../lib/bridge');
const fixture = require('./fixtures/bridge-r21c.json');

module.exports = function (t) {
  t.test('a pitch at its type\'s norm plays exactly as grade 1 did, and each Mastery point as it did', () => {
    const B3 = loadCore();
    B3.tune.SWING.vaa = null; // R2.1d's approach-angle term off: the bridge checks the movement alone (as soft's pin)
    // Every later fit of the swing set back to the code before it, as soft's pin (the bridge checks the movement alone):
    // R2.2b and R2.4: Raw Power's costs, effort, Contact's power, velocity's; R2.4 4b8: the shares by strikes; 4b19: the slow swings;
    // 4b9 and 4b21: where the bat passes and the edges by type; 4b14: Lift's and the hidden high-ball misses.
    const S = B3.tune.SWING;
    Object.assign(S, { effort: 0.5, effortBar: 0, speedCost: 0.04, barrelCost: 0.0035, batCap: 1.3, batSd: 3.8, noStrike: 1, oneStrike: 1, twoStrike: 1, contactAll: 1, veloSd: 2.7,
      meet: { at: 0, height: 0, rise: 0 }, missAt: { inside: 0, outside: 0, up: 0, low: 0, round: -99 }, pathMiss: { at: [0, 5], fast: [0, 0], slow: [0, 0] } });
    for (const k in S.near.by) S.near.by[k] = {};
    Object.assign(S.slow, { up: 0, late: [0, 0], early: 0, reach: 0, two: 0, tail: 0, own: 0 });
    S.highLow.sd = 0;
    B3.tune.TYPE.SI.chase = 0.7; B3.tune.TYPE.FC.chase = 0.7;
    B3.tune.BAT.contactSd = 1.19;
    // R2.2c's Barrel refit set back too: Barrel's share of timingSd, square on Timing's table, the hidden timing draw off.
    Object.assign(B3.tune.RATE.bat, { timingSd: ['barrel', 'mul', 0.85, 'timingSd'], square: ['barrel', 'mul', 0.87, 'timingSd'] });
    B3.tune.TIMING.lean = 0; B3.tune.TIMING.cons = 0;
    // R2.3j3b's Gate 1 read per pitch off (devRead) and every type's reach back to 1.
    B3.tune.PITCH.devRead = undefined;
    for (const type in B3.tune.TYPE) B3.tune.TYPE[type].reach = 1;
    // R2.4 step 4b5's round corners and called edge by count set back too (they judge the place, not the movement).
    Object.assign(B3.tune.PITCH, { callRound: 0, callOut: 0, callBall: 0, callStrike: 0 }); Object.assign(B3.tune.CPU.swing, { eyeRound: 0, eyeOut: 0 });
    // state.md 513: the contact itself is another model now (SWING.hit, dir), with its own random draws, so what happens after the bat
    // reaches the ball (foul or fair, exit speed, launch, direction) can't match the old fixture and is left out: columns 16 on, and
    // 'F' against 'X' in column 13. Everything the pitch and the swing do before it is still checked number for number: speed, spot, flight
    // time, read, move, the *where* error's mean and spread, the timing, the look, the call, the miss, the bat's speed. After each
    // contact the random numbers go to where the old contact left them (each normal two draws: a foul back 2 normals, a ball in play 6).
    const hit = (r) => (r === 'F' || r === 'X' ? 'hit' : r), cut = (row) => row.slice(0, 13).concat(hit(row[13]), row.slice(14, 16));
    const resolve = B3.pitch.resolve;
    let n = 0, hits = 0;
    B3.pitch.resolve = (g, pitch, swing) => {
      const old = fixture.pitches[n++], st = g.rng.save(), res = resolve(g, pitch, swing);
      if (swing.swing && hit(old[13]) === 'hit') { hits++; g.rng.load(st); for (let i = 0; i < (old[17] === null ? 2 : 6); i++) g.rng.normal(0, 1); }
      return res;
    };
    // (Through JSON, as the fixture was saved: a missing contact's numbers read null.)
    const res = JSON.parse(JSON.stringify(bridge.run(B3, { norm: true, soft: 0.95, move: (B, type, L) => B.ratings.masteryQ(type, B.ratings.curve(L)) })));
    assert.strictEqual(res.pitches.length, fixture.pitches.length, 'the same pitches');
    for (let i = 0; i < res.pitches.length; i++) {
      assert.deepStrictEqual(cut(res.pitches[i]), cut(fixture.pitches[i]), 'pitch ' + i + ' (' + fixture.pitches[i].slice(0, 3).join(' ') + ')');
    }
    assert.ok(hits > 80, hits + ' contacts among them');
    assert.deepStrictEqual(res.use, fixture.use, 'the CPU\'s pitch mix by Mastery');
    // The average pitch's move is exactly 1 at its norm.
    for (const type of bridge.TYPES) assert.strictEqual(B3.tune.moveOf(type, 0), 1, type);
  });

  t.test('R2.1d: the hooks read the break as thrown: his own draws on the quality line, and the park\'s thin air', () => {
    const B3 = loadCore(), T = B3.tune;
    const base = bridge.run(B3, { move: (B, type, L) => B.ratings.masteryQ(type, B.ratings.curve(L)) });
    // With his own draws on (no opts.norm) each pitch's move is its type's norm plus Mastery's inches plus his own draws' inches on
    // the line, at Spin 50 and the mean park; with them off (the fixture) it was Mastery's alone.
    const { pair } = require('../lib/testteams');
    const t2 = pair(), p = t2.home.players['HOM-SP'];
    p.ratings = { spin: 50 }; p.arsenal = {}; for (const type of p.pitches) p.arsenal[type] = { mastery: 50, shape: 0 };
    const own = B3.ratings.residOf(p, 'FF');
    const pitchAt = (park) => {
      const g = B3.game.create(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('air'), park: park }));
      const q = g.teams[1].inp['HOM-SP'].pit; q.resid = {}; q.scat = {}; // no own draws and (R2.1f) no scatter: the air alone
      return B3.pitch.throw(g, { type: 'FF', x: 0, z: 2.5 });
    };
    assert.ok(Math.abs(T.moveOwn('FF', own)) > 0.01, 'his own draws move the four-seamer on its line');
    let changed = 0;
    for (let i = 0; i < base.pitches.length; i++) if (base.pitches[i][8] !== fixture.pitches[i][8]) changed++;
    assert.ok(changed > base.pitches.length / 2, 'his own draws now change most pitches\' move (' + changed + ')');
    // The park's thin air takes break away, so the four-seamer at 5,280 ft plays below its norm and its move below 1.
    const thin = pitchAt({ id: 'THIN', elevation: 5280 }), mean = pitchAt(null);
    assert.ok(Math.abs(mean.q) < 1e-9 && mean.move === 1, 'at the mean park, Spin and Mastery 50 and no own draws: the norm');
    assert.ok(thin.q < -1 && thin.move < 0.95, 'thin air: q ' + thin.q + ', move ' + thin.move);
    assert.ok(Math.abs(thin.vz / mean.vz - T.airBreak(5280)) < 1e-6, 'the break scales by the air');
  });
};
