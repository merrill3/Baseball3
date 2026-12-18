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

// The player in the keys of R2.0b's reset: Contact -> Barrel (Timing dropped), Recognition -> Vision, Deception dropped, a pitch's
// grade -> its Mastery, the tendencies' words -> 1-99 values in their buckets (Aim dropped).
const WORD = { Patient: 35, Balanced: 50, Aggressive: 65, 'Ground-ball': 35, Level: 50, Lift: 65 };
function toNew(p) {
  const q = JSON.parse(JSON.stringify(p)), r = q.ratings || {};
  if (r.contact !== undefined) r.barrel = r.contact;
  if (r.recognition !== undefined) r.vision = r.recognition;
  for (const k of ['contact', 'timing', 'recognition', 'deception']) delete r[k];
  for (const t in q.arsenal || {}) if (q.arsenal[t].grade !== undefined) { q.arsenal[t].mastery = q.arsenal[t].grade; delete q.arsenal[t].grade; }
  const td = q.tendencies || {};
  delete td.aim;
  for (const k in td) td[k] = WORD[td[k]];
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

  // R2.0b's key reset changes what the old keys did (Barrel, Vision, Mastery; Deception, Aim and the pair synergies gone), so the
  // full proof, every input and the overall, last ran on the old keys at commit 7a98dd8 (R2.0b part 1, Stamina included; it
  // passed). From the reset on, it checks the outputs the reset can't touch, on the fixture's players in the new keys: Stamina's
  // pitches before fatigue for every pitcher, and the fielding and running inputs for every hitter whose Speed and Baserunning
  // weren't both above the average (where the retired Speed x Baserunning pair paid).
  t.test('every rating - 10 gives the 60-anchored Stamina, fielding and running inputs (fixtures/anchor60.json, to 1e-12)', () => {
    const B3 = loadCore();
    assert.ok(FIX.players.length >= 90, 'the fixture has its players');
    let pit = 0, hit = 0;
    for (const { player, old } of FIX.players) {
      const q = toNew(relabel(player));
      const inp = B3.ratings.inputs(q);
      if (q.pitches && player.ratings && player.ratings.stamina !== undefined) {
        const d = diff(inp.pit.stamina, old.inputs.pit.stamina, player.id + ' pit.stamina');
        assert.ok(!d, d);
        pit++;
      }
      const r = player.ratings || {};
      if (!q.pitches && !(r.speed > 60 && r.baserunning > 60)) {
        for (const side of ['fld', 'run']) { const d = diff(inp[side], old.inputs[side], player.id + ' ' + side); assert.ok(!d, d); }
        hit++;
      }
    }
    assert.ok(pit >= 40 && hit >= 20, 'enough players checked: ' + pit + ' pitchers, ' + hit + ' hitters');
    if (process.env.ANCHOR_COUNT) console.log('      checked ' + pit + ' pitchers, ' + hit + ' hitters');
  });

  t.test('a missing rating is average: 50, Stamina\'s too', () => {
    const B3 = loadCore();
    const e = B3.ratings.effective({ id: 'X', ratings: {} });
    for (const k of B3.ratings.HIT.concat(B3.ratings.PIT, B3.ratings.DEF)) assert.strictEqual(e[k], 50, k);
    assert.strictEqual(e.stamina, 50);
  });
};
