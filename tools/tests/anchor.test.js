// The 50 anchor (the ratings overhaul's R2.0a, Dec 11, 2026; backlog item 9, owner's choice): an average big-leaguer's rating
// moved from 60 to 50 as a pure relabel. fixtures/anchor60.json holds the 60-anchored code's outputs for 99 hand-made players
// (every rating in 30-99, Stamina in 20-99), made once before the change; at every rating - 10 the 50-anchored code must give
// the same physics inputs, overall, wins and raw runs, and the same raw Arsenal numbers 10 lower. R2.0b: Stamina too (it kept
// its own scale, an average starter 60, through R2.0a), and the scale runs 1-99 (owner's choice).
'use strict';
const assert = require('assert');
const path = require('path');
const { loadCore } = require('../lib/load');

const FIX = require(path.join(__dirname, 'fixtures', 'anchor60.json'));
const TOL = 1e-12;

// The player with every rating 10 lower (Stamina too, from R2.0b).
function relabel(p) {
  const q = JSON.parse(JSON.stringify(p));
  for (const k in q.ratings) q.ratings[k] -= 10;
  for (const t in q.arsenal || {}) if (q.arsenal[t].grade !== undefined) q.arsenal[t].grade -= 10;
  return q;
}

// Every number in a and b equal to TOL, every other value the same; the first difference's path, or null.
function diff(a, b, at) {
  if (typeof a === 'number' && typeof b === 'number') return Math.abs(a - b) <= TOL * Math.max(1, Math.abs(b)) ? null : at + ': ' + a + ' vs ' + b;
  if (a === null || b === null || typeof a !== 'object' || typeof b !== 'object') return a === b ? null : at + ': ' + a + ' vs ' + b;
  const keys = new Set(Object.keys(a).concat(Object.keys(b)));
  for (const k of keys) { const d = diff(a[k], b[k], at + '.' + k); if (d) return d; }
  return null;
}

module.exports = function (t) {
  t.test('the scale: B3.ratings.AVG is 50, the bounds 1-99, Stamina on the same scale', () => {
    const B3 = loadCore();
    assert.strictEqual(B3.ratings.AVG, 50);
    assert.strictEqual(B3.ratings.MIN, 1);
    assert.strictEqual(B3.ratings.MAX, 99);
    assert.strictEqual(B3.ratings.STAMINA_AVG, undefined);
    assert.strictEqual(B3.tune.RATE.top.from, 75);
  });

  t.test('every rating - 10 gives the 60-anchored inputs, overall and runs (fixtures/anchor60.json, to 1e-12)', () => {
    const B3 = loadCore();
    assert.ok(FIX.players.length >= 90, 'the fixture has its players');
    for (const { player, old } of FIX.players) {
      const q = relabel(player);
      const d = diff(B3.ratings.inputs(q), old.inputs, player.id + ' inputs');
      assert.ok(!d, d);
      const det = B3.overall.detail(q);
      assert.strictEqual(det.overall, old.overall, player.id + ' overall');
      assert.ok(!diff(det.war, old.war, ''), player.id + ' war ' + det.war + ' vs ' + old.war);
      assert.ok(!diff(B3.overall.raw(q), old.raw, ''), player.id + ' raw runs');
      if (old.arsenal) {
        const a = B3.overall.arsenal(q, true);
        // The raw Arsenal numbers move with the scale; above the old top (99) the old table ran out of rows, so those aren't compared.
        for (const k in old.arsenal) {
          if (old.arsenal[k] === null) { assert.strictEqual(a[k], null, player.id + ' ' + k); continue; }
          if (old.arsenal[k] < 99) assert.ok(!diff(a[k], old.arsenal[k] - 10, ''), player.id + ' arsenal ' + k + ' ' + a[k] + ' vs ' + (old.arsenal[k] - 10));
        }
      }
    }
  });

  t.test('a missing rating is average: 50, Stamina\'s too', () => {
    const B3 = loadCore();
    const e = B3.ratings.effective({ id: 'X', ratings: {} });
    for (const k of B3.ratings.HIT.concat(B3.ratings.PIT, B3.ratings.DEF)) assert.strictEqual(e[k], 50, k);
    assert.strictEqual(e.stamina, 50);
  });
};
