// The pitch card (R2.1e, B3.pitchCard): a pitcher's usual speed, spin and break per pitch as the engine throws them, mirrored
// for the hand on the chart, moving the way the ratings say (Spin raises rpm, Mastery moves a pitch along its type's line, a
// higher slot rides more), with the league's mark per type; hitters have none; the Library's player page carries it.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const C = B3.pitchCard;
  let L = null;
  const league = () => L || (L = B3.league.create(5));
  const pitchers = () => [].concat.apply([], league().teams.map((x) => x.org.starters.concat(x.org.relievers)));
  const clone = (p, f) => { const q = JSON.parse(JSON.stringify(p)); f(q); return q; };
  const fin = (v) => typeof v === 'number' && isFinite(v);

  t('every pitcher has a card: one row a pitch, numbers in MLB\'s range, the league\'s mark for each type; hitters have none', () => {
    for (const p of pitchers()) {
      const c = C.of(p);
      assert.ok(c, p.id + ' has a card');
      assert.strictEqual(c.pitches.length, p.pitches.length);
      assert.strictEqual(c.league.length, p.pitches.length);
      for (const x of c.pitches) {
        for (const k of ['speed', 'rpm', 'ride', 'brk', 'gyro', 'x', 'y']) assert.ok(fin(x[k]), p.id + ' ' + x.code + ' ' + k);
        assert.ok(x.speed > 60 && x.speed < 106, p.id + ' ' + x.code + ' speed ' + x.speed);
        assert.ok(x.rpm > 500 && x.rpm < 3800, p.id + ' ' + x.code + ' rpm ' + x.rpm);
        assert.ok(Math.abs(x.ride) < 30 && Math.abs(x.brk) < 30, p.id + ' ' + x.code + ' break');
        assert.ok(x.gyro >= 0 && x.gyro <= 100);
        assert.strictEqual(x.mastery, p.arsenal[x.code].mastery);
      }
      assert.ok(fin(c.extension.ft) && c.extension.ft > 4.5 && c.extension.ft < 9, p.id + ' extension ' + c.extension.ft);
      assert.strictEqual(c.slot.name, C.slotName(c.slot.angle));
    }
    const hitter = league().teams[0].org.regulars[0];
    assert.strictEqual(C.of(hitter), null);
  });

  t('the chart is the catcher\'s view: a left-hander\'s pitches mirror a right-hander\'s, ride and break the same', () => {
    const p = pitchers()[0];
    const r = C.of(clone(p, (q) => { q.throws = 'R'; })), l = C.of(clone(p, (q) => { q.throws = 'L'; }));
    r.pitches.forEach((x, i) => {
      const y = l.pitches[i];
      assert.ok(Math.abs(x.x + y.x) < 1e-9 && Math.abs(x.y - y.y) < 1e-9, x.code + ' mirrored');
      assert.strictEqual(x.ride, y.ride); assert.strictEqual(x.brk, y.brk);
    });
    // A right-hander's four-seamer and sinker run to the arm side: toward third base, minus x.
    for (const x of r.pitches) if (x.code === 'FF' || x.code === 'SI') assert.ok(x.x < 0 && x.brk > 0, x.code + ' runs arm side');
    r.league.forEach((m, i) => assert.ok(Math.abs(m.x + l.league[i].x) < 1e-9, m.code + ' league mark mirrored'));
  });

  t('Spin raises every pitch\'s rpm; Mastery moves a pitch along its type\'s line; a higher slot rides more', () => {
    const p = pitchers().find((x) => x.pitches.indexOf('FF') >= 0) || pitchers()[0];
    const lo = C.of(clone(p, (q) => { q.ratings.spin = 30; })), hi = C.of(clone(p, (q) => { q.ratings.spin = 70; }));
    lo.pitches.forEach((x, i) => assert.ok(hi.pitches[i].rpm > x.rpm, x.code + ' rpm rises with Spin'));
    for (const code of p.pitches) {
      const K = B3.tune.moveType(code);
      const a = C.of(clone(p, (q) => { q.arsenal[code].mastery = 30; })).pitches.find((x) => x.code === code);
      const b = C.of(clone(p, (q) => { q.arsenal[code].mastery = 70; })).pitches.find((x) => x.code === code);
      const along = (x) => x.ride * K.dv + x.brk * K.dh;
      assert.ok(along(b) > along(a) + 0.5, code + ' moves along its line with Mastery');
    }
    if (p.pitches.indexOf('FF') >= 0) {
      const ff = (slot) => C.of(clone(p, (q) => { q.tendencies.armSlot = slot; })).pitches.find((x) => x.code === 'FF');
      assert.ok(ff(80).ride > ff(20).ride + 1, 'a high slot rides more');
    }
    const s20 = C.of(clone(p, (q) => { q.tendencies.armSlot = 20; })).slot, s80 = C.of(clone(p, (q) => { q.tendencies.armSlot = 80; })).slot;
    assert.ok(s80.angle > s20.angle);
  });

  t('slot names run from sidearm to over the top; the median slot reads Three-quarters; the rings are the owner\'s', () => {
    assert.strictEqual(JSON.stringify(C.RINGS), '[6,12,18,24]');
    assert.strictEqual(C.slotName(-5), 'Submarine');
    assert.strictEqual(C.slotName(10), 'Sidearm');
    assert.strictEqual(C.slotName(25), 'Low three-quarters');
    assert.strictEqual(C.slotName(39), 'Three-quarters');
    assert.strictEqual(C.slotName(50), 'High three-quarters');
    assert.strictEqual(C.slotName(70), 'Over the top');
  });

  t('the Library\'s player page carries the card for a pitcher and none for a hitter', () => {
    const L2 = B3.league.create(6), S = B3.season.create(L2, { user: 'NYB' });
    B3.season.sim(L2, S, { to: 2 });
    const t0 = L2.teams[0];
    const P = B3.library.player(L2, S, t0.org.starters[0].id), H = B3.library.player(L2, S, t0.org.regulars[0].id);
    assert.ok(P.card && P.card.pitches.length === t0.org.starters[0].pitches.length);
    assert.strictEqual(H.card, null);
  });
};
