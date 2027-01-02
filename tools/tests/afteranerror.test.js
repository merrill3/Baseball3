// Step 7b2y3d (state.md 744): where everyone ends after an error that lost an out (ERR.bases), and the steal throw that gets away (ERR.steal).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { ratedPair } = require('../lib/testteams');
const { check } = require('../lib/gamecheck');
const KINDS = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn'];
const all = (row) => KINDS.reduce((o, k) => { o[k] = row; return o; }, {});
function play(n, err, seed, see) { // n games with more errors than usual; see(play, the bases before, outs) on each ball in play
  const B3 = loadCore(), was = B3.ball.inPlay, out = [];
  Object.assign(B3.tune.ERR, { throw: 0.1, ground: 0.1, fly: 0.1 }, err);
  B3.ball.inPlay = (g, c, go) => { const on = g.bases.map((r) => !!r), o = g.outs, p = was(g, c, go); if (see) see(p, on, o); return p; };
  for (let i = 0; i < n; i++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('ae-teams:' + i)), { type: 'regular', rng: B3.rng.create(seed + i) })); out.push({ log: g.log, problems: check(g).problems }); }
  return out;
}

module.exports = function (t) {
  t.test('after an error: the row says where the batter ends, and a player behind pushes the ones ahead', () => {
    const hold = [[1, 0, 0, 0], [1, 0, 0, 0]]; // nobody takes a base unless pushed
    for (const base of [1, 2, 3]) {
      const bat = [0, 0, 0, 0]; bat[base - 1] = 1; let n = 0;
      const row = { bat, run: [hold, [[1, 0, 0], [1, 0, 0]], [[1, 0], [1, 0]]] };
      for (const r of play(3, { bases: all(row) }, 'ae' + base + ':', (p, on) => {
        if (p.code !== 'E') return;
        n++; assert.strictEqual(p.batter, base);
        let behind = base;
        for (let i = 0; i < 3; i++) if (on[i]) { const to = Math.min(4, Math.max(i + 1, behind < 4 ? behind + 1 : 4)); assert.strictEqual(p.runners[i], to); behind = to; }
      })) assert.deepStrictEqual(r.problems, []);
      assert.ok(n > 8, 'errors ' + n);
    }
  });

  t.test('after an error: a runner on third by who is on and the outs (the four lists)', () => {
    const free = [[0, 1], [1, 0], [0, 1], [0, 1]]; // free with two out: holds; otherwise goes
    const row = { bat: [1, 0, 0, 0], run: [[[0, 1, 0, 0], [0, 0, 1, 0]], [[0, 1, 0], [0, 1, 0]], [free, free]] };
    let held = 0, went = 0;
    play(12, { bases: all(row) }, 'af:', (p, on, o) => {
      if (p.code !== 'E' || !on[2]) return;
      const stays = o === 2 && !(on[0] && on[1]) && !(on[1]); // one from second comes to third and pushes
      assert.strictEqual(p.runners[2], stays ? 3 : 4); if (stays) held++; else went++;
    });
    assert.ok(held > 0 && went > 0, held + ' ' + went);
  });

  t.test('steal throw: each play\'s bases and the fielder charged pass every rule; the text and box say the same', () => {
    const B3 = loadCore(), seen = {};
    B3.tune.ERR.steal = { p: 1, alone: [0.5, 0.5], third: [0.4, 0.3, 0.3], who: { C: 0.4, P: 0.3, SS: 0.3 } };
    for (let i = 0; i < 25; i++) {
      const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('st-teams:' + i)), { type: 'regular', rng: B3.rng.create('st:' + i) }));
      assert.deepStrictEqual(check(g).problems, []);
      const ev = g.log.filter((e) => e.e === 'sbe');
      for (const e of ev) { seen[e.pos] = 1; seen['n' + e.n] = 1; }
      const text = [].concat(B3.box.plays(g)).join('\n');
      assert.strictEqual((text.match(/on the throwing error/g) || []).length, ev.length);
    }
    assert.ok(seen.C && seen.P && seen.SS && seen.n1 && seen.n2, JSON.stringify(seen));
  });

  t.test('after an error: null is the old rule (a base each off a ground ball, the batter to first or second), and a kind left out plays as null', () => {
    const two = {}; let n = 0;
    const B3 = loadCore(); assert.strictEqual(B3.tune.ERR.bases, null); assert.strictEqual(B3.tune.ERR.steal, null);
    play(3, {}, 'an:', (p, on) => {
      if (p.code !== 'E' || p.bb !== 'ground') return;
      n++; two[p.batter] = 1;
      for (let i = 0; i < 3; i++) if (on[i]) assert.strictEqual(p.runners[i], i + 2);
    });
    assert.ok(n > 8 && two[1] && two[2] && !two[3], n + JSON.stringify(two));
    const log = (bases) => JSON.stringify(play(2, { ground: 0, fly: 0, bases }, 'an:').map((r) => r.log)), row = { bat: [0, 0, 1, 0], run: [[[1], [1]], [[1], [1]], [[1], [1]]] }; // only wild throws
    assert.strictEqual(log({ fumble: row, catch: row, dropOut: row, dropIn: row }), log(null)); assert.notStrictEqual(log({ wild: row }), log(null));
  });
};
