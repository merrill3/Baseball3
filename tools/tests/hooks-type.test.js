// The movement hooks per type (ratings overhaul R2.3s3, docs/overhaul/phase2-r23.md 6.3 item 4, state.md 252): MOVE.scType weights
// how much of a throw's own scatter the hooks read (the break still scatters as thrown), and MOVE.spinType scales the type's own Spin
// effect on its quality line, in the hooks and in the break as thrown. A type not listed plays exactly as before (weight 1).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

module.exports = function (t) {
  const B3 = loadCore(), T = B3.tune;
  const game = (seed, spin) => {
    const tp = pair(), p = tp.home.players['HOM-SP'];
    p.pitches = ['FF', 'FC', 'SL', 'FS']; p.ratings = { spin: spin === undefined ? 50 : spin }; p.arsenal = {}; for (const type of p.pitches) p.arsenal[type] = { mastery: 50, shape: 0 };
    return B3.game.create(Object.assign(tp, { type: 'regular', rng: B3.rng.create(seed) }));
  };

  t.test('weights left out are 1: the hook and the break as thrown are exactly the code before R2.3s3', () => {
    const b = [5, -3], sc = { v: 1.2, h: -0.7 }, own = { v: 0.4, h: -0.2 };
    for (const type of ['FF', 'SI', 'CU', 'CH']) {
      const K = T.moveType(type), bd = b[0] * K.dv + b[1] * K.dh, sp = 0.05, air = 0.97;
      const old = air * (0.3 + sp * bd + T.moveOwn(type, own) + sc.v * K.dv + sc.h * K.dh) + (air - 1) * bd;
      assert.ok(Math.abs(T.moveHook(type, b, 0.3, sp, own, air, sc) - old) < 1e-12, type);
      assert.strictEqual(T.spinExtra(type, sp), 0, type);
    }
  });

  t.test('scType: a slider\'s and a splitter\'s hooks read their scatter at their weight; the break still scatters as thrown', () => {
    assert.ok(T.MOVE.scType.SL > 0 && T.MOVE.scType.SL < 0.5 && T.MOVE.scType.FS === 0, 'the fitted weights');
    const b = [2, -6], sc = { v: 2, h: 1 };
    for (const type of ['SL', 'FS']) {
      const K = T.moveType(type), w = T.MOVE.scType[type];
      const d = T.moveHook(type, b, 0, 0, null, 1, sc) - T.moveHook(type, b, 0, 0, null, 1, null);
      assert.ok(Math.abs(d - w * (sc.v * K.dv + sc.h * K.dh)) < 1e-12, type + ' hook reads ' + w + ' of the scatter');
    }
    const g = game('s3-scatter'), q = [], vz = [];
    for (let i = 0; i < 3000; i++) { const p = B3.pitch.throw(g, { type: 'FS', x: 0, z: 2 }); q.push(p.move); vz.push(p.vz); }
    const sd = (a) => { const m = a.reduce((x, y) => x + y, 0) / a.length; return Math.sqrt(a.reduce((x, y) => x + (y - m) * (y - m), 0) / (a.length - 1)); };
    assert.ok(sd(q) < 1e-9, 'a splitter\'s hooks no longer move throw to throw (' + sd(q) + ')');
    assert.ok(sd(vz) > 1, 'its break still scatters as thrown (' + sd(vz).toFixed(2) + ')');
  });

  t.test('spinType: FC\'s and FS\'s Spin moves them along their lines as MLB\'s does, in the hook (and so in the break as thrown)', () => {
    // r23s3/spin.js's like-for-like targets (cache v2, MLB in / SD x spinLoad): FC +0.62, FS -0.37 inches a Spin z, within 0.15.
    const target = { FC: 0.62, FS: -0.37 };
    for (const type of ['FC', 'FS']) {
      const K = T.moveType(type), bdN = K.norm[0] * K.dv + K.norm[1] * K.dh, inZ = K.spinRel * bdN * T.spinW(type);
      assert.ok(Math.abs(inZ - target[type]) < 0.15, type + ' ' + inZ.toFixed(3) + ' in a z');
      // At the norm's release, the hook's Spin part is spinType x today's.
      const sp = K.spinRel * 1, h1 = T.moveHook(type, K.norm, 0, sp, null, 1, null), h0 = T.moveHook(type, K.norm, 0, 0, null, 1, null);
      assert.ok(Math.abs(h1 - h0 - inZ) < 1e-9, type + ' hook ' + (h1 - h0).toFixed(3));
    }
    // A cutter thrown by a high-Spin pitcher plays as a better cutter than a low-Spin one's (before R2.3s3 it played as a worse one).
    const move = (spin) => { const g = game('s3-spin', spin); let s = 0; for (let i = 0; i < 400; i++) s += B3.pitch.throw(g, { type: 'FC', x: 0, z: 2 }).move; return s / 400; };
    assert.ok(move(80) > move(20), 'high Spin ' + move(80).toFixed(3) + ', low ' + move(20).toFixed(3));
    // The break as thrown carries the same inches on the line as the hook (breakOf adds spinExtra to both).
    const K = T.moveType('FS'), sp = K.spinRel;
    assert.ok(Math.abs(T.spinExtra('FS', sp) - (T.spinW('FS') - 1) * sp * (K.norm[0] * K.dv + K.norm[1] * K.dh)) < 1e-12);
  });
};
