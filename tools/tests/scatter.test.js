// Pitch-to-pitch break scatter and each pitcher's own spin efficiency (ratings overhaul R2.1f, docs/overhaul/phase2-r21.md):
// each throw draws its own break (B3.tune.MOVE.scatter) and the hooks read it, so a hanger plays as one; Mastery tightens it;
// a pitcher's own efficiency (from his id) moves his break as MLB's does and leaves the type's spread P2's.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

module.exports = function (t) {
  const B3 = loadCore(), T = B3.tune;
  const game = (seed, f) => {
    const tp = pair(), p = tp.home.players['HOM-SP'];
    p.ratings = { spin: 50 }; p.arsenal = {}; for (const type of p.pitches) p.arsenal[type] = { mastery: 50, shape: 0 };
    if (f) f(p);
    return B3.game.create(Object.assign(tp, { type: 'regular', rng: B3.rng.create(seed) }));
  };

  t.test('each throw breaks its own way, about MLB\'s within-pitcher spread, and the hooks read it', () => {
    const g = game('scatter'), xs = [], qs = [];
    for (let i = 0; i < 3000; i++) { const p = B3.pitch.throw(g, { type: 'SL', x: 0, z: 2.5 }); xs.push(p.vz); qs.push(p.move); }
    const m = xs.reduce((a, b) => a + b, 0) / xs.length, sd = Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / (xs.length - 1));
    const S = T.MOVE.scatter.SL, mult = g.teams[1].inp['HOM-SP'].pit.scat.SL;
    assert.ok(Math.abs(sd - S.v * mult) < 0.25, 'SL ride SD ' + sd.toFixed(2) + ' against ' + (S.v * mult).toFixed(2));
    assert.ok(new Set(qs).size > 2000, 'the hooks\' move differs throw to throw');
  });

  t.test('the scatter moves outcomes: a pitch\'s least-breaking tenth is whiffed at less than its most-breaking tenth', () => {
    // R2.3s3 set the slider's hook weight on its scatter to MOVE.scType.SL (state.md 252); this test checks R2.1f's mechanism at full
    // weight, so the slider's weight is set back to 1 here (hooks-type.test.js checks the weights).
    const sc0 = T.MOVE.scType; T.MOVE.scType = {};
    const g = game('hanger'), rows = [];
    for (let i = 0; i < 8000; i++) {
      const p = B3.pitch.throw(g, { type: 'SL', x: 0.4, z: 2.2 });
      const r = B3.pitch.resolve(g, p, { swing: true, timing: B3.pitch.cpuTiming(g, p) });
      rows.push([p.q, r.r === 'S' ? 1 : 0]);
    }
    rows.sort((a, b) => a[0] - b[0]);
    const n = rows.length / 10, rate = (a) => a.reduce((x, y) => x + y[1], 0) / a.length;
    const lo = rate(rows.slice(0, n)), hi = rate(rows.slice(-n));
    T.MOVE.scType = sc0;
    assert.ok(hi > lo + 0.03, 'whiffs: hanging tenth ' + lo.toFixed(3) + ', sharp tenth ' + hi.toFixed(3));
  });

  t.test('Mastery tightens the scatter (a polished pitch repeats); the league\'s mean square stays MLB\'s', () => {
    const lo = T.scatterOf('SL', B3.ratings.steps('mastery', 20)), hi = T.scatterOf('SL', B3.ratings.steps('mastery', 80));
    assert.ok(hi < 1 && lo > 1 && hi < lo, 'Mastery 80 ' + hi.toFixed(3) + ', 20 ' + lo.toFixed(3));
    // Over a normal Mastery z, the mean of the multiplier squared is 1.
    let w = 0, s = 0; const k = T.MOVE.scatter.SL.k;
    for (let z = -4; z <= 4; z += 0.01) { const d = Math.exp(-z * z / 2), m = Math.exp(-k * z - k * k); w += d; s += d * m * m; }
    assert.ok(Math.abs(s / w - 1) < 1e-3);
  });

  t.test('a pitcher\'s own efficiency: drawn from MLB\'s spread by type, moving the break as MLB\'s does, out of his own draws', () => {
    for (const type of Object.keys(T.MOVE.effP)) {
      const K = T.moveType(type), P = T.MOVE.effP[type], sd = T.MOVE.model[type].sd;
      const e = [];
      for (let i = 0; i < 2000; i++) e.push(100 * T.effOf(type, B3.ratings.residOf({ id: 'x' + i }, type)));
      e.sort((a, b) => a - b);
      assert.ok(Math.abs(e[1000] - P[2]) < 2.5, type + ' median ' + e[1000].toFixed(1) + ' against ' + P[2]);
      // The own draws plus efficiency hold the variance the own draws held before (the type's spread stays P2's).
      const ownV = K.ev * K.ev + K.efV * K.efV * K.effSd * K.effSd, ownH = K.eh * K.eh + K.efH * K.efH * K.effSd * K.effSd;
      assert.ok(ownV <= sd[0] * sd[0] + 1e-9 && ownH <= sd[1] * sd[1] + 1e-9, type + ' within the residual');
    }
    // A low-efficiency four-seamer rides and runs less; a gyro change-up drops more (less ride).
    const ff = (e) => T.effBreak('FF', { e: e }), ch = (e) => T.effBreak('CH', { e: e });
    assert.ok(ff(-2)[0] < ff(2)[0] && ff(-2)[1] < ff(2)[1], 'four-seamer');
    assert.ok(ch(-2)[0] < ch(2)[0], 'change-up');
    // No draw (the bridge's norm, or no id): the type's median and no break of its own.
    assert.ok(T.effBreak('FF', {}).every((x) => x === 0));
    assert.strictEqual(T.effOf('FF', {}), T.MOVE.eff.FF);
  });

  t.test('his own draws are independent of each other (R2.1f: the id hash finished with fmix32)', () => {
    const ks = ['v', 'h', 's', 'spd', 'e', 'm'], D = {}; ks.forEach((k) => { D[k] = []; });
    for (let i = 0; i < 3000; i++) { const r = B3.ratings.residOf({ id: 'p' + i }, 'SI'); ks.forEach((k) => D[k].push(r[k])); }
    const corr = (a, b) => { const n = a.length, ma = a.reduce((x, y) => x + y) / n, mb = b.reduce((x, y) => x + y) / n; let s = 0, sa = 0, sb = 0; for (let i = 0; i < n; i++) { s += (a[i] - ma) * (b[i] - mb); sa += (a[i] - ma) ** 2; sb += (b[i] - mb) ** 2; } return s / Math.sqrt(sa * sb); };
    for (let i = 0; i < ks.length; i++) for (let j = i + 1; j < ks.length; j++) assert.ok(Math.abs(corr(D[ks[i]], D[ks[j]])) < 0.08, ks[i] + ' ' + ks[j]);
  });
};
