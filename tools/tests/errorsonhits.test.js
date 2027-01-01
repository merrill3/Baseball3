// Step 7b2y3b (state.md 730): MLB's errors on hits, behind ERR.onHit (null is today's game).
'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../lib/load');
const { ratedPair } = require('../lib/testteams');
const { check } = require('../lib/gamecheck');
const ON = JSON.parse(fs.readFileSync(path.join(__dirname, '../lib/audit/r24-07b2y3b/arms/y1.json'), 'utf8'))['ERR.onHit'];
const copy = (x) => JSON.parse(JSON.stringify(x));
const OF = ['LF', 'CF', 'RF'], HB = { '1B': 1, '2B': 2, '3B': 3 };
// The lever with its chances made x times as large, so a few games show every kind.
const often = (x) => { const w = copy(ON); w.miss = w.miss.map((r) => r.map((v) => v * x)); w.toss = w.toss.map((r) => r.map((v) => v * x)); for (const k in w.inf) w.inf[k] *= x; return w; };
function games(n, lever, see) {
  const B3 = loadCore(); B3.tune.ERR.onHit = lever;
  const was = B3.ball.inPlay;
  B3.ball.inPlay = (g, c, go) => { const on = g.bases.map((b) => !!b), p = was(g, c, go); if (see) see(p, c, on); return p; };
  const out = [];
  for (let i = 0; i < n; i++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('onhit-teams:' + i)), { type: 'regular', rng: B3.rng.create('onhit:' + i) })); out.push({ g, c: check(g, B3) }); }
  return { B3, out };
}

module.exports = function (t) {
  const seen = []; let played = null;
  const play = () => played || (played = games(32, often(12), (p, c, on) => { if (p.err && HB[p.code]) seen.push({ p, c, on }); }));

  t.test('errors on hits: an infielder, the pitcher or the catcher is charged on an infield hit on the ground, an outfielder on the rest', () => {
    for (const x of play().out) assert.deepStrictEqual(x.c.problems, []);
    const inf = seen.filter((x) => OF.indexOf(x.p.err.pos) < 0);
    assert.ok(inf.length > 20 && seen.length - inf.length > 25, inf.length + ' of ' + seen.length);
    for (const x of seen) assert.strictEqual(x.p.err.pos, x.p.fielder);
    for (const x of inf) assert.ok(x.c.la < 10 && x.p.err.k === 'throw');
  });

  t.test('errors on hits: an outfielder\'s throw gets away only with a runner on; a misplay can come with nobody on', () => {
    play();
    const of = seen.filter((x) => OF.indexOf(x.p.err.pos) >= 0), throws = of.filter((x) => x.p.err.k === 'throw');
    assert.ok(throws.length > 10 && throws.every((x) => x.on.some(Boolean)), 'throws ' + throws.length);
    assert.ok(of.some((x) => x.p.err.k === 'misplay' && !x.on.some(Boolean)));
  });

  t.test('errors on hits: two bases can come, the batter can stay, somebody always moves, nobody passes, and the picture ends where the play does', () => {
    play();
    assert.ok(seen.some((x) => x.p.err.bases === 2) && seen.some((x) => x.p.err.adv.indexOf(0) < 0), 'two bases, and a batter who stays');
    for (const { p } of seen) {
      assert.ok(p.err.adv.length && p.err.adv.length === p.err.n.length && p.err.n.every((n) => n >= 1));
      assert.strictEqual(p.batter - HB[p.code], p.err.adv.indexOf(0) < 0 ? 0 : p.err.n[p.err.adv.indexOf(0)]);
      let last = p.batter;
      for (const r of p.runners) if (r) { assert.ok(r > last || r === 4); last = r; }
      for (const tr of p.script.runners) assert.strictEqual(tr.end, tr.from === 0 ? p.batter : p.runners[tr.from - 1]);
    }
  });

  t.test('errors on hits: a run that only a two-base error gave is unearned', () => {
    const B3 = loadCore(), sc = [{ r: 'a', p: 'P' }], pa = (b, res, o) => Object.assign({ e: 'pa', b, p: 'P', res, sc: [], bs: [null, null, null] }, o);
    const run = (n) => { return B3.game.earnedHalf([pa('a', '1B', { bs: ['a', null, null] }), pa('b', '1B', { bs: ['b', null, null], sc: sc, err: { pos: 'RF', bases: n, n: [n], r: ['a'], k: 'throw' } }), pa('c', 'K', { bs: ['b', null, null] })], false)[1].sc[0].er; };
    assert.strictEqual(run(2), 0);
  });

  t.test('errors on hits: the play checker refuses an error that moved nobody, one charged to nobody on the field, and bases the players did not take', () => {
    const { B3, out } = play();
    const bad = (f) => { for (const { g } of out) { const h = Object.assign({}, g, { log: g.log.map(copy) }), e = h.log.find((x) => x.e === 'pa' && x.err && x.err.n && f(x)); if (e) try { return check(h, B3).problems.join('; '); } catch (x) { return 'stopped: no fielder on the field'; } } return ''; };
    assert.match(bad((e) => { e.err.r = []; e.err.n = []; return true; }), /moved no one/);
    assert.match(bad((e) => { e.err.pos = 'XX'; return true; }), /no fielder on the field/);
    assert.match(bad((e) => { const i = e.err.r.indexOf(e.b); if (i < 0 || e.err.n[i] !== 1) return false; e.err.n[i] = 2; e.err.bases = 2; return true; }), /not where the hit and the error leave off/);
  });

  t.test('errors on hits: with the lever null none of it happens, and a missing word stops the game', () => {
    const errs = []; games(25, null, (p) => { if (p.err && HB[p.code]) errs.push(p); });
    assert.ok(errs.length > 0 && errs.every((p) => OF.indexOf(p.err.pos) >= 0 && p.err.bases === 1 && !p.err.n && p.err.adv.indexOf(0) >= 0));
    const w = copy(ON); delete w.run;
    assert.throws(() => games(1, w), /ERR.onHit: run is missing/);
  });

  // Step 7b2y3b2 (state.md 733): two more words, each a multiplier on an old one. The arm's own numbers, then the play itself with the word at 0 and 1, so one kind is left.
  const Y2 = JSON.parse(fs.readFileSync(path.join(__dirname, '../lib/audit/r24-07b2y3b2/arms/y2.json'), 'utf8'))['ERR.onHit'];
  const only = (word, last) => { // the lever often(12) with one multiplier word: last where it applies, 0 elsewhere
    const w = often(12); w[word] = (word === 'tossOn' ? w.toss.map((r) => r.map(() => last)) : w.miss.map((r) => r.map(() => last)));
    const got = []; for (const x of games(12, w, (p, c, on) => { if (p.err && HB[p.code] && OF.indexOf(p.err.pos) >= 0) got.push({ p, c, on }); }).out) assert.deepStrictEqual(x.c.problems, []);
    return got.filter((x) => x.p.err.k === (word === 'tossOn' ? 'throw' : 'misplay'));
  };

  t.test('errors on hits: an outfielder\'s throw gets away more on a single with second taken than with first only, and the word is read by the bases taken', () => {
    for (const r of Y2.tossOn[0]) assert.ok(r[1] > 1 && r[1] > r[0], r.join(' '));
    for (const [i, is] of [[0, (b) => b[0] && !b[1] && !b[2]], [1, (b) => b[1]], [2, (b) => b[2] && !b[1]]]) {
      const got = only('tossOn', [0, 1, 2].map((k) => (k === i ? 3 : 0)));
      assert.ok(got.length > 0 && got.every((x) => is(x.on)), 'group ' + i + ': ' + got.length);
    }
    for (const k in Y2.infOn) assert.ok(Y2.infOn[k][1] > 1 && Y2.infOn[k][1] > Y2.infOn[k][0], k);
    const w = often(12), got = []; w.infOn = {}; for (const k in w.inf) w.infOn[k] = [0, 2, 0];
    games(12, w, (p, c, on) => { if (p.err && HB[p.code] && OF.indexOf(p.err.pos) < 0) got.push(on); });
    assert.ok(got.some((b) => b[1]) && got.every((b) => b[1] || !b.some(Boolean)), 'an infielder\'s, ' + got.length);
  });

  t.test('errors on hits: a fly-ball single is misplayed more than a ground-ball one, and the word is read by the launch angle', () => {
    for (const r of Y2.missBall[0]) assert.ok(r[2] > r[0], r.join(' '));
    for (const [i, is] of [[0, (a) => a < 10], [1, (a) => a >= 10 && a < 25], [2, (a) => a >= 25]]) {
      const got = only('missBall', [0, 1, 2].map((k) => (k === i ? 3 : 0)));
      assert.ok(got.length > 0 && got.every((x) => is(x.c.la)), 'group ' + i + ': ' + got.length);
    }
  });

  t.test('errors on hits: the three newer words may be left out, and at 1 they change nothing', () => {
    const ones = often(12); ones.tossOn = ones.toss.map((r) => r.map(() => [1, 1, 1])); ones.missBall = ones.miss.map((r) => r.map(() => [1, 1, 1])); ones.infOn = {}; for (const k in ones.inf) ones.infOn[k] = [1, 1, 1];
    const log = (w) => JSON.stringify(games(6, w).out.map((x) => x.g.log));
    assert.strictEqual(log(ones), log(often(12)));
    const both = often(12); both.tossOn = Y2.tossOn; both.missBall = Y2.missBall; assert.notStrictEqual(log(both), log(often(12)));
  });
};
