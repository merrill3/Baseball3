// Step 7b2q10 (state.md 646, 656): the man on second on an infielder's grounder, B3.tune.BALL.second (null: the game as it is), and his Daring.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

// The judged values (tools/lib/audit/r24-07b2q9/arms/second3-js.json).
const SECOND = require('../lib/audit/r24-07b2q9/arms/second3-js.json')['BALL.second'];
const LISTS = ['regulars', 'bench', 'reserves'];
const hitters = (L) => [].concat(...L.teams.map((t) => [].concat(...LISTS.map((k) => t.org[k])))).filter((p) => !(p.pitches && p.pitches.length));

// 1,560 made ground balls, a man on second alone, none or one out: every play as text, his next base when an infielder has it, and which way it went.
function grounders(second, daring) {
  const B3 = loadCore(); B3.tune.BALL.second = second;
  const T = pair(); if (daring !== undefined) T.away.players['AWY-SS'].sim = { run: { daring: daring } };
  const g = B3.game.create(Object.assign(T, { type: 'regular', rng: B3.rng.create('second') })), out = [];
  for (let n = 0; n < 4; n++) for (const ev of [70, 80, 90, 98, 105]) for (const la of [-12, -4, 3]) for (let sp = -39; sp <= 39; sp += 3.12) {
    g.outs = n % 2; g.bases = [null, { id: 'AWY-SS', resp: 'HOM-SP', earned: true }, null];
    const p = B3.ball.inPlay(g, { ev: ev, la: la, sp: sp }, null);
    out.push({ sp: sp, inf: !p.foul && ['1B', '2B', '3B', 'SS'].includes(p.fielder) && ['GO', 'FC', 'DP'].includes(p.code), to: p.runners && p.runners[1], text: JSON.stringify([p.code, p.fielder, p.batter, p.runners]) });
  }
  return out;
}
const hash = (s) => { let h = 2166136261; for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 16777619) >>> 0; return h.toString(16); };
const all = (rows) => hash(rows.map((x) => x.text).join());

module.exports = function (reg) {
  const t = reg.test, B3 = loadCore(), L = B3.league.create('second');
  const on = (fn) => { B3.tune.BALL.second = SECOND; try { return fn(); } finally { B3.tune.BALL.second = null; } };

  t('the man on second: the lever is off by default, and then nobody has a Daring and every input is what it was', () => {
    assert.strictEqual(loadCore().tune.BALL.second, null);
    for (const p of hitters(L)) {
      const off = B3.ratings.inputs(p), with_ = on(() => B3.ratings.inputs(p));
      assert.strictEqual(off.run.daring, undefined);
      delete with_.run.daring; delete off.run.daring;
      assert.deepStrictEqual(with_, off); // the lever adds Daring and moves nothing else
    }
  });

  t('the man on second: with the lever on, Daring is a number a player keeps, spread as a normal z over the league', () => {
    on(() => {
      const P = hitters(L), d = P.map((p) => B3.ratings.inputs(p).run.daring), m = d.reduce((s, x) => s + x, 0) / d.length;
      assert.ok(P.length > 300 && d.every((x) => typeof x === 'number' && Number.isFinite(x)) && d.some((x) => x !== 0));
      const sd = Math.sqrt(d.reduce((s, x) => s + (x - m) ** 2, 0) / d.length);
      assert.ok(sd > 0.8 && sd < 1.2, 'sd ' + sd.toFixed(3));
      // A season older with other legs, and on another club.
      const older = Object.assign({}, P[0], { age: P[0].age + 1, ratings: Object.assign({}, P[0].ratings, { speed: P[0].ratings.speed - 5 }) });
      assert.notStrictEqual(B3.ratings.inputs(older).run.speed, B3.ratings.inputs(P[0]).run.speed);
      assert.strictEqual(B3.ratings.inputs(older).run.daring, d[0]);
      const a = L.teams[0].org.reserves, b = L.teams[1].org.reserves, p = a[0], q = b[0], was = [p, q].map((x) => B3.ratings.inputs(x).run.daring);
      a[0] = q; b[0] = p;
      try { assert.deepStrictEqual([b[0], a[0]].map((x) => B3.ratings.inputs(x).run.daring), was); } finally { a[0] = p; b[0] = q; }
    });
  });

  t('the man on second: null leaves every ground ball\'s play as it was; on, he goes by where it is hit and by his Daring', () => {
    assert.strictEqual(all(grounders(null)), '3e96e583'); // written down on the code before the lever (docs version 607)
    const goes = (rows, f) => { const k = rows.filter((x) => x.inf && f(x)); assert.ok(k.length > 100, 'plays ' + k.length); return k.filter((x) => x.to !== 2).length / k.length; };
    const mid = grounders(SECOND, 0), bold = grounders(SECOND, 1.5), shy = grounders(SECOND, -1.5), any = () => true;
    assert.ok(goes(mid, (x) => x.sp > 5) > goes(mid, (x) => x.sp < -15) + 0.4, 'behind him, not in front');
    assert.ok(goes(bold, any) > goes(shy, any) + 0.1, 'the daring go more');
  });
};
