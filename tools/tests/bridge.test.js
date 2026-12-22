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
    // R2.2b's batter refit set back to the code before it (Raw Power's costs, the launch split and the runs hold), as soft's pin: the
    // bridge checks the movement alone.
    Object.assign(B3.tune.SWING, { effort: 0.5, effortBar: 0, speedCost: 0.04, barrelCost: 0.0035, batCap: 1.3, twoStrike: [0.80, 2], costLA: 0, offLoss: 0.37, foulLoss: 1, launchCurve: 1.5, attack: 15.8, heightLA: 13.5, offUnder: 0.855, offPow: 2.5, launchCurveUnder: undefined, foulBack: 0.545, contactLoss: 0.35 });
    B3.tune.SWING.bar = Object.assign({}, B3.tune.SWING.bar, { loss: 0.11 });
    B3.tune.BAT.contactSd = 1.19;
    // R2.3d2's launch shift (share 0.5) set back too, as the other launch fits: launchK, launchSd and launchBase (attack, launchCurve,
    // launchCurveUnder and offUnder are set back above), and its runs hold, collision 0.2277 (was 0.23).
    Object.assign(B3.tune.BAT, { launchK: 15, launchSd: 16 }); Object.assign(B3.tune.SWING, { launchBase: 0.75, collision: 0.23 });
    // (R2.2e's foul exit speed, foulLoss, set back too: it only counts a foul's exit speed, which the fixture records.)
    // (R2.2d's and R2.2d2's launch and exit-speed fits set back in the same pin: launchCurve, launchCurveUnder, attack, heightLA, offUnder, offPow.)
    // R2.2c's Barrel refit set back too: Barrel's share of timingSd, square on Timing's table, the hidden timing draw off.
    Object.assign(B3.tune.RATE.bat, { timingSd: ['barrel', 'mul', 0.85, 'timingSd'], square: ['barrel', 'mul', 0.87, 'timingSd'] });
    B3.tune.TIMING.lean = 0; B3.tune.TIMING.cons = 0;
    // R2.3c3's per-ball carry draw set back too (BALL.spinSd 0: no draw, so the random numbers run as before; the bridge checks
    // the movement alone).
    B3.tune.BALL.spinSd = 0;
    // R2.3j3b's Gate 1, mix and Lift keys (shipped with j3b3 in R2.3j3s, state.md 360) set back too, as the other fits: the depth link
    // off (depthMap, depthPull, depthLoss, depthDeep, depthLA; pathDepth 0), lateLoss and sprayLA back to their values before it,
    // pathPull back to 5 / THIRDS (3.876), Gate 1's per-pitch read off (devRead) and every type's reach back to 1 (the swing's radius as
    // before). The bridge checks the movement alone.
    Object.assign(B3.tune.SWING, { depthMap: undefined, depthPull: undefined, depthLoss: undefined, depthDeep: undefined, depthLA: undefined, pathDepth: 0, lateLoss: 0.47, sprayLA: 2.25, pathPull: 5 / 1.29 });
    B3.tune.PITCH.devRead = undefined;
    for (const type in B3.tune.TYPE) B3.tune.TYPE[type].reach = 1;
    // R2.4a set back too: no seam part, Mastery's inches its steps' in full (mIn), no unseen quality (play, with the seam's and the spin's
    // links) and the four-seamer's usual ride through moveSd (usualSd).
    Object.assign(B3.tune.MOVE, { seam: {}, mIn: {}, mMid: {}, play: {} }); B3.tune.TYPE.FF.usualSd = undefined; B3.tune.moveClear();
    // (Through JSON, as the fixture was saved: a missing contact's numbers read null.)
    const res = JSON.parse(JSON.stringify(bridge.run(B3, { norm: true, soft: 0.95, move: (B, type, L) => B.ratings.masteryQ(type, B.ratings.curve(L)) })));
    assert.strictEqual(res.pitches.length, fixture.pitches.length, 'the same pitches');
    for (let i = 0; i < res.pitches.length; i++) {
      assert.deepStrictEqual(res.pitches[i], fixture.pitches[i], 'pitch ' + i + ' (' + fixture.pitches[i].slice(0, 3).join(' ') + ')');
    }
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
    // R2.4a: Mastery's inches shrink toward the league's mean (MOVE.mMid), so at Mastery 50 the four-seamer sits that far off its norm.
    const K = T.moveType('FF'), q0 = (1 - K.mk) * K.mid;
    assert.ok(Math.abs(q0) < 0.25 && Math.abs(mean.q - q0) < 1e-9 && Math.abs(mean.move - 1 - q0 / K.unit) < 1e-9, 'at the mean park, Spin and Mastery 50 and no own draws: the norm');
    assert.ok(thin.q < -1 && thin.move < 0.95, 'thin air: q ' + thin.q + ', move ' + thin.move);
    assert.ok(Math.abs(thin.vz / mean.vz - T.airBreak(5280)) < 1e-6, 'the break scales by the air');
  });
};
