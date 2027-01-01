// Step 7b2y3c2 (state.md 740): the thrower's assist on a throw in time that the fielder covering doesn't hold (only with ERR.catch on).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { ratedPair } = require('../lib/testteams');
const { check } = require('../lib/gamecheck');
const ALL = { 1: { P: 1, '1B': 1, '2B': 1 }, 2: { '2B': 1, SS: 1 }, 3: 1, 4: 1 }; // every throw in time is missed
const FEED = { fail: 1, failP: 1, err: { four: [1, 1, 0, 0], P: [1, 1, 0, 0] } }; // every good feed to second fails, charged to the fielder covering
function games(n, err, two) { // each game, and the throwers of its missed throws in the order played
  const B3 = loadCore(), was = B3.ball.inPlay, out = [];
  Object.assign(B3.tune.ERR, { catch: null, drop: null }, err); Object.assign(B3.tune.BALL.two, two);
  let miss = [];
  B3.ball.inPlay = (g, c, go) => {
    const p = was(g, c, go), ev = (p.script && p.script.events) || [], er = ev.find((x) => x.e === 'error' && (x.miss || x.feed));
    if (er) miss.push({ by: ev.find((x) => x.e === 'throw').pos, to: er.pos, feed: !!er.feed });
    return p;
  };
  for (let i = 0; i < n; i++) { miss = []; const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('as-teams:' + i)), { type: 'regular', rng: B3.rng.create('as:' + i) })); out.push({ miss, log: g.log.filter((e) => e.e === 'pa'), c: check(g, B3) }); }
  return out;
}

module.exports = function (t) {
  t.test('missed catches: the thrower gets the assist, the fielder covering the error', () => {
    let n = 0;
    for (const r of games(3, { catch: ALL })) {
      assert.deepStrictEqual(r.c.problems, []);
      assert.strictEqual(r.log.filter((e) => e.res === 'E' && e.a).map((e) => e.a.join() + ' ' + e.fl).join('; '), r.miss.filter((m) => !m.feed).map((m) => m.by + ' ' + m.to).join('; '));
      n += r.miss.length;
    }
    assert.ok(n > 20, 'missed ' + n);
  });

  t.test('missed catches: the same on a feed to second, and with ERR.catch off no assist at all', () => {
    const none = { 1: { P: 0, '1B': 0, '2B': 0 }, 2: { '2B': 0, SS: 0 }, 3: 0, 4: 0 };
    const feeds = (c) => games(9, { catch: c }, FEED).reduce((s, r) => { assert.deepStrictEqual(r.c.problems, []); return [s[0] + r.miss.length, s[1] + r.log.filter((e) => e.err && e.a && e.a.length && !e.po).length]; }, [0, 0]);
    const on = feeds(none), off = feeds(null);
    assert.ok(on[0] > 5 && on[1] === on[0], 'on ' + on); assert.deepStrictEqual(off, [0, 0]);
  });

  t.test('drops: an outfielder\'s by the run and the kind of ball (ERR.drop.outBall); all ones change nothing', () => {
    const inf = { line: 0, fly: 0, popup: 0 }, one = { line: [1, 1], fly: [1, 1], popup: [1, 1] }, only = { line: [1, 0], fly: [0, 1], popup: [0, 0] };
    const play = (drop) => { // six games: their log, and the outfield's drops by kind and run
      const B3 = loadCore(), was = B3.ball.inPlay, n = {}; let log = '';
      B3.tune.ERR.drop = drop;
      B3.ball.inPlay = (g, c, go) => {
        const p = was(g, c, go);
        if (p.code !== 'E' || c.la < 10 || ['LF', 'CF', 'RF'].indexOf(p.fielder) < 0) return p;
        const w = p.script.fielders[p.fielder], e = p.script.events.find((x) => x.e === 'error'), q = w.filter((k) => k[0] <= e.t + 0.011).pop(), d = Math.hypot(q[1] - w[0][1], q[2] - w[0][2]);
        const k = (c.la < 25 ? 'line' : c.la <= 50 ? 'fly' : 'popup') + (d < 79 ? ' near' : d > 81 ? ' far' : ' edge'); n[k] = (n[k] || 0) + 1; return p;
      };
      for (let i = 0; i < 6; i++) log += JSON.stringify(B3.game.sim(Object.assign(ratedPair(B3.rng.create('ob-teams:' + i)), { type: 'regular', rng: B3.rng.create('ob:' + i) })).log);
      return { n, log };
    };
    const base = { far: 80, out: [0.3, 0.3], inf };
    assert.ok(play(base).log === play(Object.assign({ outBall: one }, base)).log, 'all ones moved a game');
    const n = play(Object.assign({ outBall: only }, base)).n;
    assert.ok(n['line near'] > 3 && n['fly far'] > 1 && !n['line far'] && !n['fly near'] && !n['popup near'] && !n['popup far'], JSON.stringify(n));
  });
};
