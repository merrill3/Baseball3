// The earned-run rule (R2.3r5, state.md 321; MLB rule 9.16): planted half-innings, one of each kind in r4's examples
// (tools/lib/audit/r23r4/out/examples.txt), each with its earned / unearned runs, checked on B3.game.earnedHalf (the rule as
// game.js runs it, replayed on the logged events) and against the answer key. R2.3r6 (state.md 337): the key is v2
// (tools/lib/audit/r23r6/rescore2.js: the strict reading, walk-offs, interference, ROE runners never earned), a TEAM-LEVEL
// count, so it is checked against the rule's team flags (te); the pitchers' flags (er) differ only by 9.16(i)'s reliever
// clause (the case marked `team`). New cases: catcher's interference, the steal throw that gets away, the strict reading. Then real games: the box's ER for every pitcher equals
// the log's earned runs charged to that pitcher, the log repeats under earnedHalf, and the ERA reads from the box's ER.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');
const { rescore } = require('../lib/audit/r23r6/rescore2');

// A half-inning from rows. Bases are [first, second, third] ids (null empty). Runs go to the pitcher charged with the runner.
//   ['pa', res, batter, outsAfter, basesAfter, scorers, extra]  extra: { err: { bases, r }, k3 }
//   [kind, basesBefore, basesAfter, scorers] for wp, pb, bk, poe;  ['sb', r, from];  ['cs', r, from, outsAfter]
//   ['adv', r, from, to];  ['placed', r, base];  ['sub', newPitcher]
function half(rows) {
  let p = 'P1';
  const resp = {}, ev = [];
  const runs = (ids) => ids.map((r) => ({ r, p: resp[r] || p, er: 0 }));
  for (const x of rows) {
    if (x[0] === 'pa') {
      const [, res, b, o, bs, sc, extra] = x;
      resp[b] = resp[b] || p;
      ev.push(Object.assign({ e: 'pa', b, p, res, o, bs, sc: runs(sc) }, extra || {}));
    } else if (['wp', 'pb', 'bk', 'poe', 'sbe'].indexOf(x[0]) >= 0) ev.push({ e: x[0], p, bs: x[1], to: x[2], sc: runs(x[3]) });
    else if (x[0] === 'sb') ev.push({ e: 'sb', r: x[1], from: x[2], p });
    else if (x[0] === 'cs') ev.push({ e: 'cs', r: x[1], from: x[2], o: x[3], p });
    else if (x[0] === 'adv') ev.push({ e: 'adv', r: x[1], from: x[2], to: x[3] });
    else if (x[0] === 'placed') { resp[x[1]] = p; ev.push({ e: 'placed', r: x[1], base: x[2] }); }
    else if (x[0] === 'sub') { ev.push({ e: 'sub', side: 1, out: p, in: x[1] }); p = x[1]; }
  }
  return ev;
}
const flags = (evs) => JSON.parse(JSON.stringify(evs.flatMap((e) => (e.sc || []).map((s) => s.er)))); // plain arrays (the sandbox is another realm)
const tflags = (evs) => JSON.parse(JSON.stringify(evs.flatMap((e) => (e.sc || []).map((s) => s.te)))); // R2.3r6: the team-level flags
const _ = null;

const CASES = [
  { name: 'A: a run scores, then a runner is thrown out for the third out on the hit (r4\'s over-flag): earned', want: [1], rows: [
    ['pa', 'GO', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []], ['pa', 'FC', 'c', 2, ['c', _, _], []],
    ['pa', '1B', 'd', 2, ['d', 'c', _], []], ['pa', '2B', 'e', 3, [_, 'e', _], ['c']]] },
  { name: 'B: a run scores on the batter\'s error (the batter is the out; the strict reading, R2.3r6: the runners hold, so the run is unearned), then a sac fly is R\'s third out', want: [0, 0], rows: [
    ['pa', 'LO', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []], ['pa', '2B', 'c', 1, [_, 'c', 'b'], []],
    ['pa', 'E', 'd', 1, [_, 'd', 'c'], ['b']], ['pa', 'SF', 'e', 2, [_, 'd', _], ['c']], ['pa', 'GO', 'f', 3, [_, _, 'd'], []]] },
  { name: 'C: the runner who reached on an error is caught stealing (not an out in R), then a two-out double: earned', want: [1, 1, 1], rows: [
    ['pa', 'GO', 'a', 1, [_, _, _], []], ['pa', 'HR', 'b', 1, [_, _, _], ['b']], ['pa', 'HR', 'c', 1, [_, _, _], ['c']],
    ['pa', 'E', 'd', 1, ['d', _, _], []], ['cs', 'd', 1, 2], ['pa', 'BB', 'e', 2, ['e', _, _], []],
    ['pa', 'BB', 'f', 2, ['f', 'e', _], []], ['pa', '2B', 'g', 2, [_, 'g', 'f'], ['e']], ['pa', 'LO', 'h', 3, [_, 'g', 'f'], []]] },
  { name: 'D (adv): an outfielder\'s error moves the runner to third; a single scores the runner, who would have stopped at third: unearned', want: [0], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []],
    ['pa', '1B', 'c', 1, [_, 'c', 'b'], [], { err: { pos: 'LF', bases: 1, r: ['c', 'b'] } }],
    ['pa', '1B', 'd', 1, ['d', _, 'c'], ['b']], ['pa', 'DP', 'e', 3, [_, _, 'c'], []]] },
  { name: 'D (pb): a passed ball moves the runner to second; a single scores the runner: unearned', want: [0], rows: [
    ['pa', 'PO', 'a', 1, [_, _, _], []], ['pa', 'GO', 'b', 2, [_, _, _], []], ['pa', '1B', 'c', 2, ['c', _, _], []],
    ['pb', ['c', _, _], [_, 'c', _], []], ['pa', '1B', 'd', 2, ['d', _, _], ['c']], ['pa', 'GO', 'e', 3, [_, 'd', _], []]] },
  { name: 'D (poe): a pickoff throw gets away and the runner takes second; a single scores the runner: unearned', want: [0], rows: [
    ['pa', 'PO', 'a', 1, [_, _, _], []], ['pa', 'GO', 'b', 2, [_, _, _], []], ['pa', 'BB', 'c', 2, ['c', _, _], []],
    ['poe', ['c', _, _], [_, 'c', _], []], ['pa', '1B', 'd', 2, ['d', _, _], ['c']], ['pa', 'GO', 'e', 3, [_, 'd', _], []]] },
  { name: 'D (wp): a wild pitch is no error: the runner it moves scores earned on a single', want: [1], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []], ['wp', ['b', _, _], [_, 'b', _], []],
    ['pa', '1B', 'c', 1, ['c', _, _], ['b']], ['pa', 'K', 'd', 2, ['c', _, _], []], ['pa', 'K', 'e', 3, ['c', _, _], []]] },
  { name: 'D (after3): the fielder\'s choice is R\'s third out (the error took one), so the home run\'s runs are all unearned; the walk\'s run too (the strict reading, R2.3r6: the runner held on the error play)', want: [0, 0, 0, 0, 0], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []], ['pa', 'E', 'c', 1, ['c', 'b', _], []],
    ['pa', '1B', 'd', 1, ['d', 'c', 'b'], []], ['pa', 'BB', 'e', 1, ['e', 'd', 'c'], ['b']], ['pa', 'FC', 'f', 2, ['f', _, 'd'], ['c']],
    ['pa', 'HR', 'g', 2, [_, _, _], ['d', 'f', 'g']], ['pa', 'LO', 'h', 3, [_, _, _], []]] },
  { name: 'the placed runner of extra innings scores unearned (9.16(g)); the batters behind the runner score earned', want: [0, 1, 1], rows: [
    ['placed', 'x', 2], ['pa', '1B', 'a', 0, ['a', _, _], ['x']], ['pa', 'HR', 'b', 0, [_, _, _], ['a', 'b']]] },
  { name: 'a batter who reached on an error is outside R only that time up: batting again in the half, the batter can score earned', want: [0, 1, 1, 1], rows: [
    ['pa', 'E', 'b', 0, ['b', _, _], []], ['pa', 'HR', 'c', 0, [_, _, _], ['b', 'c']],
    ['pa', '1B', 'b', 0, ['b', _, _], []], ['pa', 'HR', 'd', 0, [_, _, _], ['b', 'd']]] },
  { name: 'a dropped third strike is the pitcher\'s (a wild pitch\'s): the batter who reached on it scores earned', want: [1], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', 'K', 'b', 1, ['b', _, _], [], { k3: 1 }], ['pa', '2B', 'c', 1, [_, 'c', _], ['b']],
    ['pa', 'K', 'd', 2, [_, 'c', _], []], ['pa', 'K', 'e', 3, [_, 'c', _], []]] },
  { name: 'on a walk-off the runners left on base are not out: the winning sac fly\'s run is earned (key v2 agrees)', want: [1], walkoff: true, rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '3B', 'b', 1, [_, _, 'b'], []], ['pa', '1B', 'c', 1, ['c', _, 'b'], []],
    ['pa', 'SF', 'd', 2, [_, _, _], ['b']]] },
  { name: '9.16(i), a reliever gets no benefit from the errors before entering: the reliever\'s runs after R\'s third out are earned to the reliever, not to the team (the key\'s team-level count: unearned)',
    want: [0, 1, 1], team: [0, 0, 0], rows: [
      ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', 'E', 'b', 1, ['b', _, _], []], ['sub', 'P2'],
      ['pa', 'GO', 'c', 2, [_, 'b', _], []], ['pa', '1B', 'd', 2, ['d', _, 'b'], []], ['pa', 'HR', 'e', 2, [_, _, _], ['b', 'd', 'e']],
      ['pa', 'K', 'f', 3, [_, _, _], []]] },
  // R2.3r6
  { name: 'catcher\'s interference: the batter is an out in R and outside it; the runner it forces to second holds in R, so a single scores the runner unearned; the interference\'s own runner is never earned', want: [0, 0], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []], ['pa', 'CI', 'c', 1, ['c', 'b', _], [], { fl: 'C' }],
    ['pa', '1B', 'd', 1, ['d', 'c', 'b'], []], ['pa', '1B', 'e', 1, ['e', 'd', 'c'], ['b']], ['pa', 'GO', 'f', 2, [_, 'e', 'd'], ['c']],
    ['pa', 'K', 'g', 3, [_, 'e', 'd'], []]] },
  { name: 'catcher\'s interference with two out is R\'s third out: a home run behind it is all unearned', want: [0, 0, 0], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', 'K', 'b', 2, [_, _, _], []], ['pa', '1B', 'c', 2, ['c', _, _], []],
    ['pa', 'CI', 'd', 2, ['d', 'c', _], [], { fl: 'C' }], ['pa', 'HR', 'e', 2, [_, _, _], ['c', 'd', 'e']], ['pa', 'K', 'f', 3, [_, _, _], []]] },
  { name: 'a steal throw that gets away takes the runner to third; a sac fly scores the runner: unearned (the help is the error\'s)', want: [0], rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []], ['sb', 'b', 1], ['sbe', [_, 'b', _], [_, _, 'b'], []],
    ['pa', 'SF', 'c', 2, [_, _, _], ['b']], ['pa', 'K', 'd', 3, [_, _, _], []]] },
  { name: 'a steal throw that gets away scores the runner from third, unearned; the batter\'s home run later is earned', want: [0, 1], rows: [
    ['pa', '2B', 'a', 0, [_, 'a', _], []], ['sb', 'a', 2], ['sbe', [_, _, 'a'], [_, _, _], ['a']], ['pa', 'HR', 'b', 0, [_, _, _], ['b']]] },
  { name: 'the strict reading on a walk-off: the batter reaches on an error and the runner from third scores: unearned', want: [0], walkoff: true, rows: [
    ['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '3B', 'b', 1, [_, _, 'b'], []], ['pa', 'E', 'c', 1, ['c', _, _], ['b']]] }
];

module.exports = function (t) {
  const B3 = loadCore();

  for (const c of CASES) {
    t.test('planted half-inning, ' + c.name, () => {
      const evs = half(c.rows);
      const out = B3.game.earnedHalf(evs, !!c.walkoff);
      assert.deepStrictEqual(flags(out), c.want, 'the rule, the pitchers\' flags');
      assert.deepStrictEqual(tflags(out), c.team || c.want, 'the rule, the team flags');
      const key = rescore(evs, { walkoff: !!c.walkoff }).map((m) => (m.earned ? 1 : 0));
      assert.deepStrictEqual(key, c.team || c.want, 'the answer key v2 (team-level)');
    });
  }

  // state.md 517, 9.16(b): a time at bat a dropped foul fly prolonged. The answer key knows no such pitch, so these are worked by hand.
  const muff = (b) => ({ e: 'pitch', b, p: 'P1', r: 'F', fe: 'C' });
  t.test('a dropped foul fly: the batter is an out in R, never scores earned, and an ordinary out after it counts once', () => {
    const run = (rows, at, b) => { const evs = half(rows); evs.splice(at, 0, muff(b)); return flags(B3.game.earnedHalf(evs, false)); };
    const start = [['pa', 'K', 'a', 1, [_, _, _], []], ['pa', '1B', 'b', 1, ['b', _, _], []]];
    // c homers after the drop: c would be out and b still on first, so neither run is earned; d's homer is.
    assert.deepStrictEqual(run(start.concat([['pa', 'HR', 'c', 1, [_, _, _], ['b', 'c']], ['pa', 'HR', 'd', 1, [_, _, _], ['d']]]), 2, 'c'), [0, 0, 1]);
    // c's single after the drop is R's second out, d's strikeout the third: e's homer is all unearned.
    assert.deepStrictEqual(run(start.concat([['pa', '1B', 'c', 1, ['c', 'b', _], []], ['pa', 'K', 'd', 2, ['c', 'b', _], []], ['pa', 'HR', 'e', 2, [_, _, _], ['b', 'c', 'e']]]), 2, 'c'), [0, 0, 0]);
    // c strikes out after the drop: one out, as it was; the homer behind it is earned, both runs.
    assert.deepStrictEqual(run(start.concat([['pa', 'K', 'c', 2, ['b', _, _], []], ['pa', 'HR', 'd', 2, [_, _, _], ['b', 'd']]]), 2, 'c'), [1, 1]);
    // c forces b after the drop: one out in R, not two; c scores unearned, the homer's own run is earned.
    assert.deepStrictEqual(run(start.concat([['pa', 'FC', 'c', 2, ['c', _, _], []], ['pa', 'HR', 'd', 2, [_, _, _], ['c', 'd']]]), 2, 'c'), [0, 1]);
    // the drop is forgotten once that time at bat is over
    assert.deepStrictEqual(run(start.concat([['pa', 'K', 'c', 2, ['b', _, _], []], ['pa', '1B', 'd', 2, ['d', 'b', _], []], ['pa', '3B', 'c', 2, [_, _, 'c'], ['b', 'd']], ['pa', 'HR', 'e', 2, [_, _, _], ['c', 'e']]]), 2, 'c'), [1, 1, 1, 1]);
  });

  t.test('real games: the box\'s ER equals the log\'s earned runs by pitcher, the log repeats under earnedHalf, ERA from ER', () => {
    let runs = 0, unearned = 0;
    for (let n = 0; n < 60; n++) {
      const g = B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('earned ' + n) }));
      const box = B3.box.build(g);
      for (const side of [0, 1]) {
        const want = {};
        for (const e of g.log) if (e.h === 1 - side) for (const s of e.sc || []) if (s.er) want[s.p] = (want[s.p] || 0) + 1;
        for (const p of box.teams[side].pitching) {
          assert.strictEqual(p.ER, want[p.id] || 0, 'pitcher ' + p.id + ' ER, game ' + n);
          const era = B3.stats.pit(Object.assign({ BF: 1, H: 0, BB: 0, HBP: 0, K: 0, HR: 0 }, p), { FIP: 3, ERA: 4 }, 1).ERA;
          if (p.outs) assert.ok(Math.abs(era - 27 * p.ER / p.outs) < 1e-9, 'ERA from ER');
        }
      }
      // the half-innings replayed from the log alone give the same flags
      let h = null, evs = [];
      const flush = (wo) => {
        if (!evs.length) return;
        const rep = B3.game.earnedHalf(evs, wo);
        assert.deepStrictEqual(flags(rep), flags(evs), 'replay, game ' + n);
        assert.deepStrictEqual(tflags(rep), tflags(evs), 'replay of the team flags, game ' + n); // R2.3r6
        evs = [];
      };
      for (let k = 0; k < g.log.length; k++) {
        const e = g.log[k];
        if (e.e === 'pitch' && !e.fe || e.e === 'end') continue;
        if (e.e === 'half') { flush(g.log[k + 1] && g.log[k + 1].e === 'end' && g.log[k + 1].reason === 'walkoff'); h = null; continue; }
        if (e.e === 'sub' && h === null) continue; // a change between halves
        const key = e.i + '.' + e.h; if (key !== h) { flush(false); h = key; }
        evs.push(e);
        for (const s of e.sc || []) { runs++; if (!s.er) unearned++; }
      }
      flush(false);
    }
    assert.ok(runs > 300 && unearned > 0, 'some runs, some unearned (' + unearned + ' of ' + runs + ')');
  });
};
