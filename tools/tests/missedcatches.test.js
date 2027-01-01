// Step 7b2y3c (state.md 736): the missed catch of a throw (ERR.catch) and drops in the air by how hard the chance was (ERR.drop); null is today's game.
'use strict';
const assert = require('assert');
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../lib/load');
const { ratedPair } = require('../lib/testteams');
const { check } = require('../lib/gamecheck');
const ARM = JSON.parse(fs.readFileSync(path.join(__dirname, '../lib/audit/r24-07b2y3c/arms/y4.json'), 'utf8')), DROP = ARM['ERR.drop'];
const copy = (x) => JSON.parse(JSON.stringify(x));
const OF = ['LF', 'CF', 'RF'], COVERS = { 1: ['1B', '2B', 'P'], 2: ['SS', '2B'], 3: ['3B', 'SS'], 4: ['C', 'P'] };
const ALL = { 1: { P: 1, '1B': 1, '2B': 1 }, 2: { '2B': 1, SS: 1 }, 3: 1, 4: 1 }; // every throw in time is missed
const times = (x) => ({ far: DROP.far, out: DROP.out.map((v) => v * x), inf: { line: DROP.inf.line * x, fly: DROP.inf.fly * x, popup: DROP.inf.popup * x } });
function games(n, lever, see, more) {
  const B3 = loadCore(); Object.assign(B3.tune.ERR, { catch: null, drop: null }, lever); if (more) Object.assign(B3.tune.BALL.two, more);
  const was = B3.ball.inPlay, out = [];
  B3.ball.inPlay = (g, c, go) => { const outs = g.outs, p = was(g, c, go); see(p, c, outs); return p; };
  for (let i = 0; i < n; i++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('miss-teams:' + i)), { type: 'regular', rng: B3.rng.create('miss:' + i) })); out.push({ g, c: check(g, B3) }); }
  return { B3, out };
}
const events = (p, e) => ((p.script && p.script.events) || []).filter((x) => x.e === e);
const missed = (p) => events(p, 'error').some((x) => x.miss);
const fell = (p) => p.code === 'E' && !events(p, 'field').length; // dropped in the air

module.exports = function (t) {
  t.test('missed catches: a throw in time can be dropped by the fielder covering: the out is lost, and the error is charged there', () => {
    let n = 0;
    const r = games(6, { catch: ALL }, (p) => {
      if (p.caught || !p.script) return;
      const th = events(p, 'throw')[0], er = events(p, 'error')[0];
      if (th && events(p, 'field').length) assert.ok(!events(p, 'out').some((o) => o.t <= er?.t), 'an out on a throw that was missed');
      if (!missed(p)) return;
      n++;
      assert.ok(COVERS[th.base].indexOf(er.pos) >= 0 && er.pos !== th.pos && p.fielder === er.pos, 'the fielder covering is charged');
      assert.ok(p.code === 'E' && p.batter > 0 && p.runners.every((x) => x !== 0), 'nobody is out');
    });
    assert.ok(n > 50, 'missed ' + n);
    for (const x of r.out) assert.deepStrictEqual(x.c.problems, []);
  });

  t.test('missed catches: a feed to second that BALL.two.err rules draws none; with two out it does', () => {
    const at = { under: 0, two: 0 };
    const two = { fail: ARM['BALL.two.fail'], failP: ARM['BALL.two.failP'], err: ARM['BALL.two.err'] };
    const play = (n, more) => { at.under = at.two = 0; games(n, { catch: { 1: { P: 0, '1B': 0, '2B': 0 }, 2: { '2B': 1, SS: 1 }, 3: 0, 4: 0 } }, (p, c, outs) => { if (missed(p) && p.script) at[outs === 2 ? 'two' : 'under'] += events(p, 'throw')[0].pos === 'C' ? 0 : 1; }, more); };
    play(5); assert.ok(at.under > 5, 'without two.err ' + at.under);
    play(40, two); assert.ok(at.under === 0 && at.two > 5, JSON.stringify(at));
  });

  t.test('drops: a hard chance in the air is dropped, and more often than an easy one; today only an easy one is', () => {
    const count = (lever) => { const n = [[0, 0], [0, 0]]; games(20, lever, (p, c) => { // outfielders, by a run of 80 ft or more: [chances, drops]
      if (OF.indexOf(p.fielder) < 0 || c.la < 10 || !(p.caught || fell(p))) return;
      const w = p.script.fielders[p.fielder], e = events(p, p.caught ? 'catch' : 'error')[0], q = w.filter((k) => k[0] <= e.t + 0.011).pop();
      const row = n[Math.hypot(q[1] - w[0][1], q[2] - w[0][2]) < 80 ? 0 : 1]; row[0]++; if (!p.caught) row[1]++; }); return n.map((r) => r[1] / r[0]); };
    const [easy, far] = count({ drop: times(60) });
    assert.ok(easy > 0.03 && easy < 0.15 && far > 0.25 && far < 0.7, easy + ' ' + far);
  });

  t.test('drops: an infielder\'s go by the kind of ball, a liner most; a ball over foul ground keeps today\'s rule', () => {
    assert.ok(DROP.inf.line > DROP.inf.fly && DROP.inf.fly > DROP.inf.popup && DROP.out[1] > DROP.out[0]);
    const kinds = {}; let caught = 0;
    const r = games(12, { drop: { far: 80, out: [0, 0], inf: { line: 1, fly: 0, popup: 0 } } }, (p, c) => { if (fell(p)) kinds[p.bb] = (kinds[p.bb] || 0) + 1; if (p.caught && p.bb === 'line' && c.la >= 10 && OF.indexOf(p.fielder) < 0 && Math.abs(p.meta.catchAt[0]) < p.meta.catchAt[1]) caught++; });
    assert.ok(kinds.line > 5 && caught === 0, JSON.stringify(kinds) + ' ' + caught);
    for (const x of r.out) assert.deepStrictEqual(x.c.problems, []);
  });

  t.test('missed catches: the play checker refuses an error that lost no out and moved nobody', () => {
    const { B3, out } = games(3, { catch: ALL }, () => {});
    const bad = (f) => { for (const { g } of out) { const h = Object.assign({}, g, { log: g.log.map(copy) }), e = h.log.find((x) => x.e === 'pa' && x.res === 'E' && x.bs && x.bs.indexOf(x.b) >= 0); if (e) { f(e); return check(h, B3).problems.join('; '); } } return ''; };
    assert.strictEqual(bad(() => {}), '');
    assert.match(bad((e) => { e.bs = e.bs.map((x) => (x === e.b ? null : x)); }), /lost no out/); // the batter never got there
    assert.match(bad((e) => { e.err = { pos: '1B', bases: 1, r: [] }; }), /moved no one|advance-only error on a E/);
  });

  t.test('missed catches and drops: with the levers null no throw is missed and no hard chance dropped', () => {
    let n = 0, drops = 0;
    games(30, {}, (p) => { if (missed(p)) n++; if (fell(p)) drops++; });
    assert.ok(n === 0 && drops < 8, n + ' ' + drops);
  });
};
