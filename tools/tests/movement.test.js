// Movement with a seam part, Mastery's unseen quality and the four-seamer's spin link (R2.4a, docs/overhaul/phase2-r24.md 3.4 to 3.4d;
// B3.tune.MOVE.seam, mIn, mMid, play, seamPlay, spinPlay; TYPE.FF.usualSd).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

module.exports = function (t) {
  const B3 = loadCore(), T = B3.tune, M = T.MOVE, TYPES = Object.keys(M.model);
  const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, (msg || '') + ': ' + a + ' is not within ' + tol + ' of ' + b);
  const pitch = (type, o) => { // one pitch thrown by a pitcher with these ratings and own draws, no scatter
    const tp = pair(), p = tp.home.players['HOM-SP'];
    if (!p.pitches.includes(type)) p.pitches.push(type);
    p.ratings = { spin: o.spin || 50 }; p.arsenal = {}; for (const x of p.pitches) p.arsenal[x] = { mastery: x === type ? o.mastery || 50 : 50, shape: 0 };
    const g = B3.game.create(Object.assign(tp, { type: 'regular', rng: B3.rng.create('movement') })), pit = g.teams[1].inp['HOM-SP'].pit;
    pit.scat = {}; pit.resid = { [type]: Object.assign({ v: 0, h: 0, s: 0, spd: 0, m: 0 }, o.own || {}) };
    if (o.pitches) g.teams[1].live['HOM-SP'].pitches = o.pitches;
    const w = B3.pitch.throw(g, { type: type, x: 0, z: 2.5 }); w.read = true;
    return { ivb: w.vz, hb: -w.hx, rpm: w.rpm, q: w.q, sz: w.sz, sd: B3.pitch.expect(g, w).sd, right: g.teams[1].players['HOM-SP'].throws !== 'L' };
  };

  t.test('the spread budget: every axis\'s variance is at least 0 and adds up to the type\'s; step and unit are untouched', () => {
    for (const type of TYPES) {
      const K = T.moveType(type), sd = M.model[type].sd;
      assert.ok(K.rv >= 0 && K.rh >= 0, type + ' own draws\' variance ' + K.rv + ', ' + K.rh);
      const sum = (s, e, m, d, own) => s * s + e * e * K.effSd * K.effSd + m * m + M.mIn[type] * M.mIn[type] * d * d + own * own;
      near(sum(K.spinRel * K.norm[0], K.efV, K.smV, K.dv, K.ev) + K.sr * K.sr, sd[0] * sd[0], 1e-9, type + ' up and down');
      near(sum(K.spinRel * K.norm[1], K.efH, K.smH, K.dh, K.eh), sd[1] * sd[1], 1e-9, type + ' across');
      near(K.unit, K.step / (M.bridge.step * (M.bridge.type[type] || 1)), 1e-12, type + ' unit');
    }
  });

  t.test('the seam part: his own draw, at right angles to the type\'s break, in R2.4m\'s sign and size, and the hooks read it as any inch', () => {
    for (const type of TYPES) {
      const K = T.moveType(type), n = Math.hypot(K.norm[0], K.norm[1]);
      near(K.smV * K.norm[0] + K.smH * K.norm[1], 0, 1e-9, type + ' at right angles');
      near(Math.hypot(K.smV, K.smH), M.seam[type], 1e-9, type + ' its size');
      // R2.4m: seam inches = the break x sin(the movement's axis - the spin's), both on Savant's board (the pitcher's view, a right-hander:
      // 180 degrees straight ride, falling as the break runs to the arm side). The seam draw turns the break off its spin by that angle.
      const ax = (v, h) => Math.PI - Math.atan2(h, v), seam = n * Math.sin(ax(K.norm[0] + 0.01 * K.smV, K.norm[1] + 0.01 * K.smH) - ax(K.norm[0], K.norm[1]));
      near(seam, 0.01 * M.seam[type], 0.001, type + ' its sign');
      const zs = Array.from({ length: 4000 }, (x, i) => B3.ratings.residOf({ id: 's' + i }, type).m), sd = Math.sqrt(zs.reduce((s, z) => s + z * z, 0) / zs.length);
      assert.ok(Math.abs(sd - 1) < 0.1, type + ' draws\' SD ' + sd);
    }
    const a = pitch('SL', {}), b = pitch('SL', { own: { m: 1 } }), K = T.moveType('SL');
    near(b.ivb - a.ivb, K.smV, 1e-9, 'up and down'); near((b.hb - a.hb) * (a.right ? 1 : -1), K.smH, 1e-9, 'across');
    near(b.q - a.q, K.smV * K.dv + K.smH * K.dh, 1e-9, 'the hooks');
    const o = B3.ratings.residOf({ id: 'p17' }, 'SL');
    assert.strictEqual(o.v, B3.ratings.idZ({ id: 'p17' }, 'SL|v'), 'the older draws are the same as before it');
    assert.strictEqual(B3.ratings.residOf({}, 'SL').m, 0, 'none without an id');
  });

  t.test('Mastery\'s inches: none on the four-seamer, a share elsewhere, about the league\'s mean', () => {
    const ff = [30, 50, 80].map((m) => pitch('FF', { mastery: m }));
    for (const x of ff) { near(x.ivb, ff[1].ivb, 1e-9, 'ride'); near(x.hb, ff[1].hb, 1e-9, 'run'); }
    for (const type of TYPES) {
      const K = T.moveType(type);
      near(K.mk * K.step * M.stepsSd[type], M.mIn[type], 1e-9, type + ' its SD');
      near(K.mid, M.mMid[type] * K.step * M.stepsSd[type], 1e-9, type + ' the mean');
    }
    const lo = pitch('SL', { mastery: 30 }), hi = pitch('SL', { mastery: 70 }), K = T.moveType('SL');
    near(hi.q - lo.q, K.mk * (B3.ratings.masteryQ('SL', B3.ratings.curve(70)) - B3.ratings.masteryQ('SL', B3.ratings.curve(30))), 1e-9, 'the slider');
    // The fade takes Mastery's points off at their full size (fork.md: the fade keeps its readers).
    const fresh = pitch('FF', {}), late = pitch('FF', { pitches: 110 });
    assert.ok(late.q < fresh.q - 0.5, 'a tired four-seamer flattens: ' + fresh.q + ' -> ' + late.q);
  });

  t.test('Mastery\'s unseen quality: two pitches that move alike, the better-mastered one harder to put the bat on, for every type', () => {
    for (const type of TYPES) {
      assert.ok(M.play[type] > 0 && Number.isFinite(M.playC[type]), type);
      near(T.playOf(type, 1, null) / T.playOf(type, -1, null), Math.exp(2 * M.play[type]), 1e-12, type);
    }
    const lo = pitch('FF', { mastery: 40 }), hi = pitch('FF', { mastery: 70 });
    near(lo.ivb, hi.ivb, 1e-9, 'the same ride'); assert.ok(hi.sd > lo.sd * 1.05, 'where spread ' + lo.sd + ' -> ' + hi.sd);
    assert.strictEqual(T.playOf('XX', 2, { m: 1 }, 1), 1, 'a type outside MOVE');
  });

  t.test('the seam and spin links: the seam for the four-seamer and slider alone, spin rate (not the rating) for the four-seamer alone', () => {
    for (const type of TYPES) {
      const seam = Math.log(T.playOf(type, 0, { m: 1 }) / T.playOf(type, 0, { m: 0 })), spin = Math.log(T.playOf(type, 0, null, 1) / T.playOf(type, 0, null, 0));
      near(seam, (M.seamPlay[type] || 0) * M.seam[type], 1e-12, type + ' seam');
      assert.ok(type === 'FF' ? seam > 0 : type === 'SL' ? seam < 0 : seam === 0, type + ' seam sign');
      assert.ok(type === 'FF' ? spin > 0 : spin === 0, type + ' spin');
    }
    const a = pitch('FF', {}), r = pitch('FF', { spin: 70 }), s = pitch('FF', { own: { s: 1 } }), sd = M.model.FF.sd[2];
    near(r.sz - a.sz, (r.rpm - a.rpm) / sd, 1e-9, 'the rating\'s rpm'); near(s.sz - a.sz, (s.rpm - a.rpm) / sd, 1e-9, 'his own rpm draw');
    near(s.ivb - a.ivb, M.spinRide.FF, 1e-9, 'his own rpm draw adds its ride'); near(s.hb, a.hb, 1e-9, 'and no run');
    near(T.moveOwn('FF', { s: 1 }) - T.moveOwn('FF', { s: 0 }), M.spinRide.FF * T.moveType('FF').dv, 1e-9, 'the CPU\'s mix sees the same inches');
    const keep = M.spinRide.FF; M.spinRide.FF = 0; T.moveClear();
    const a0 = pitch('FF', {}), s0 = pitch('FF', { own: { s: 1 } }); M.spinRide.FF = keep; T.moveClear();
    near(s0.ivb, a0.ivb, 1e-9, 'none at 0'); near(s0.sd / a0.sd, Math.exp(M.spinPlay.FF * s0.sz), 1e-9, 'and its own link: the bat finds it less');
    near(pitch('FF', { own: { s: 1 }, pitches: 110 }).sz, s.sz, 0.05, 'the fade is left out');
  });

  t.test('moveParts: a pitch\'s break split in two by R2.4m\'s law; nothing in play reads it', () => {
    const p = T.moveParts('FF', 2400, 0.913, 94.4, { m: 1 }), q = T.moveParts('FF', 2400, 0.913, 94.4);
    assert.ok(p.spin > 14 && p.spin < 22, 'four-seam spin inches ' + p.spin); near(p.seam - q.seam, M.seam.FF, 1e-12, 'a z of his own draw');
    assert.ok(T.moveParts('FF', 2600, 0.913, 94.4).spin > p.spin && T.moveParts('FF', 2400, 0.8, 94.4).spin < p.spin);
    const x = T.moveParts('XX', 2400, 1, 90); assert.ok(x.spin === 0 && x.seam === 0, 'a type outside MOVE');
  });
};
