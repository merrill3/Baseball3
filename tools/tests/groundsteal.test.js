// Step 7b2pt1 (state.md 726): the working ground ball's and the working steal's levers, all off in js/. Each test turns levers on and says which way the
// named thing moves, never by how much. The values are the working arms' (tools/lib/audit/r24-07b2pt1/arms).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');
const { check } = require('../lib/gamecheck');
const GROUND = require('../lib/audit/r24-07b2pt1/arms/t16f.json'), STEAL = require('../lib/audit/r24-07b2pt1/arms/e4.json');

const copy = (x) => JSON.parse(JSON.stringify(x));
// A fresh engine with an arm's levers on, then more: { 'BALL.misplay.P.at': 2 }; undefined takes the key away.
function engine(...sets) {
  const B3 = loadCore();
  for (const set of sets) for (const k in set) {
    const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x];
    if (set[k] === undefined) delete o[z]; else o[z] = copy(set[k]);
  }
  if (B3.tune.moveClear) B3.tune.moveClear();
  return B3;
}
const on = (id) => (id ? { id: id, resp: 'HOM-SP', earned: true } : null);
// Made balls with these men on and this many out: what came of each (fair ones).
function balls(B3, bases, outs, evs, las, sps, times, slow) {
  const g = B3.game.create(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('groundsteal') })), out = [];
  if (slow) g.teams[0].inp[slow[0]].run.speed *= slow[1];
  for (let n = 0; n < times; n++) for (const ev of evs) for (const la of las) for (const sp of sps) {
    g.outs = outs; g.bases = bases.map(on);
    const p = B3.ball.inPlay(g, { ev: ev, la: la, sp: sp }, null);
    if (!p.foul) out.push(p);
  }
  return out;
}
const range = (a, b, d) => { const r = []; for (let x = a; x <= b; x += d) r.push(x); return r; };
const share = (rows, f) => { assert.ok(rows.length > 100, 'plays ' + rows.length); return rows.filter(f).length / rows.length; };
const FAN = range(-39, 39, 3), IN = ['P', '1B', '2B', '3B', 'SS'];
const LOW = [[75, 90, 100], [-10, -2], FAN];

module.exports = function (reg) {
  const t = reg.test;

  t('the ground ball and the steal: every new lever is off in js/', () => {
    const T = loadCore().tune, B = T.BALL, S = T.STEAL;
    for (const k of ['way', 'misplay', 'push']) assert.strictEqual(B[k], null, k);
    assert.strictEqual(B.nil, false); assert.strictEqual(B.spot.by, undefined);
    assert.deepStrictEqual(Object.keys(B.two).sort(), ['feed', 'pick', 'pivot', 'run', 'sd', 'wide']);
    for (const k of ['far', 'throwIn', 'throwBy']) assert.strictEqual(T.ERR[k], undefined, k);
    for (const k of ['feet', 'luck', 'run', 'try', 'after', 'hold', 'lead', 'handed', 'handedFeet', 'adaptAt']) assert.strictEqual(S[k], null, k);
    assert.deepStrictEqual([S.clock, copy(S.level), S.leftLead, S.leftCost, S.path, T.CPU.steal.when, T.CPU.steal.habit], [false, [0, 0], 0, 0, 90, null, null]);
  });

  t('misplay: the more often a grounder is misplayed, the more batters reach; the pitcher drops more level balls in the air', () => {
    const at = (x) => balls(engine(GROUND, { 'BALL.misplay.four.at': { '1B': x, '2B': x, '3B': x, SS: x } }), [0, 0, 0], 0, ...LOW, 3).filter((p) => IN.includes(p.fielder));
    const reach = (p) => p.batter > 0;
    assert.ok(share(at(0.5), reach) > share(at(0), reach));
    const air = (x) => balls(engine(GROUND, { 'BALL.misplay.P.air': x }), [0, 0, 0], 0, [80, 90], [2, 4, 6], range(-3, 3, 0.5), 20).filter((p) => p.fielder === 'P');
    assert.ok(share(air(0.9), (p) => p.caught) < share(air(0), (p) => p.caught));
  });

  t('push: with less push from the ground, a topped ball gets to the infielders later', () => {
    const when = (x) => { const B3 = engine(GROUND, { 'BALL.push': x }); // seconds to 120 ft, summed over made balls with no luck in them
      return [-20, -12, -6].reduce((s, la) => s + B3.ball.flight({ ev: 95, la: la, sp: 10 }).pts.find((q) => Math.hypot(q[1], q[2]) >= 120)[0], 0); };
    assert.ok(when({ grip: 0 }) > when(null));
  });

  t('spot.by: a man stands where the lever puts him, by the bat and the bases', () => {
    const deep = (d) => { const by = copy(GROUND['BALL.spot.by']); for (const b of ['R', 'L']) { by.empty[b].SS = [0, 0]; by.empty[b]['3B'] = [d, 0]; }
      return balls(engine(GROUND, { 'BALL.spot.by': by }), [0, 0, 0], 0, [90], [-5], [0], 12).map((p) => p.script.fielders); };
    const at = (f, pos) => f[pos][0].slice(1).join();
    assert.strictEqual(new Set(deep(0).map((f) => at(f, 'SS'))).size, 1, 'no spread, one place');
    assert.strictEqual(new Set(deep(0).map((f) => at(f, '3B'))).size, 1);
    assert.ok(new Set(deep(8).map((f) => at(f, '3B'))).size > 6, 'a spread, many places');
  });

  t('wild throws: the floor of ERR.far and the pitcher\'s ERR.throwIn each make more of them', () => {
    const wild = (x) => { const r = balls(engine(GROUND, { 'BALL.misplay': undefined }, x), [0, 0, 0], 0, [45, 55, 65], [-25, -12], range(-20, 20, 4), 12).filter((p) => p.fielder === 'P'); return share(r, (p) => p.code === 'E'); };
    const far = (f) => ({ 'ERR.far': { q: 0.3, floor: f } });
    assert.ok(wild(far(0.05)) > wild(far(0)));
    assert.ok(wild({ 'ERR.throwIn': { ft: 200, by: 40 } }) > wild({ 'ERR.throwIn': { ft: 200, by: 0 } }));
  });

  const second = (x) => balls(engine(GROUND, x), ['AWY-SS', 0, 0], 0, [80, 90, 100], [-10, -3], range(-35, 20, 2.5), 4).filter((p) => ['2B', '3B', 'SS'].includes(p.fielder) && ['GO', 'FC', 'DP'].includes(p.code));
  t('two.fail and two.bar: more feeds come to nothing, more batters and runners are safe; a longer ask, fewer throws to second', () => {
    const none = (p) => p.noOut === true && p.runners[0] !== 0 && p.batter > 0;
    assert.ok(share(second({ 'BALL.two.fail': 0.5 }), none) > share(second({ 'BALL.two.fail': 0 }), none));
    const fed = (p) => p.runners[0] === 0;
    assert.ok(share(second({ 'BALL.two.bar': { at: 0.9 } }), fed) < share(second({ 'BALL.two.bar': { at: 0 } }), fed));
  });

  t('two.pivot and two.own1.tag: a longer turn, fewer double plays; the first baseman steps on first and throws for the tag only with the lever', () => {
    const dp = (p) => p.code === 'DP';
    assert.ok(share(second({ 'BALL.two.pivot': 1.2 }), dp) < share(second({ 'BALL.two.pivot': 0.5 }), dp));
    const own1 = (x) => balls(engine(GROUND, { 'BALL.two.own1': x }), ['AWY-SS', 0, 0], 0, [75, 90], [-10, -3], range(30, 44, 1), 6);
    const tagged = (p) => { const o = p.script.events.filter((e) => e.e === 'out').sort((a, b) => a.t - b.t); return o.length === 2 && o[0].base === 1 && o[1].base === 2; };
    assert.ok(own1(GROUND['BALL.two.own1']).some(tagged));
    assert.ok(!own1({}).some(tagged));
  });

  t('a tag for the third out: a run from third counts only if the runner crossed before it, and never on a force', () => {
    // First and third, one out, balls to first. The first baseman is made to step on first and the runner on third to go, whatever the margin; a slow
    // runner then crosses after the tag.
    const x = { 'BALL.two.own1': Object.assign({}, GROUND['BALL.two.own1'], { bar: { at: 9 } }), 'BALL.leadMargin': 9, 'BALL.dare': -9,
      'BALL.spot.by': Object.assign({}, GROUND['BALL.spot.by'], { other: GROUND['BALL.spot.by'].first }) };
    const n = { before: 0, after: 0, force: 0 };
    for (const pace of [1, 0.7]) {
      const B3 = engine(GROUND, x); B3.tune.BALL.spots.other = B3.tune.BALL.spots.first;
      for (const p of balls(B3, ['AWY-SS', 0, 'AWY-CF'], 1, [60, 75, 85, 95], [-15, -8, -2, 4], range(25, 44, 1), 3, ['AWY-CF', pace])) {
        if (p.code !== 'DP' || p.runners[2] !== 4) continue;
        const o = p.script.events.filter((e) => e.e === 'out').sort((a, b) => a.t - b.t), way = p.script.runners.find((r) => r.from === 3).path, home = way[way.length - 1][0];
        if (o[0].base !== 1) { n.force++; assert.ok(!p.runsCount, 'a run counted on a force'); continue; }
        if (Math.abs(home - o[1].t) < 0.02) continue; // the script's times are rounded
        n[home < o[1].t ? 'before' : 'after']++;
        assert.strictEqual(p.runsCount, home < o[1].t, 'home ' + home + ', the tag ' + o[1].t);
      }
    }
    assert.ok(n.before > 10 && n.after > 10 && n.force > 10, JSON.stringify(n));
  });

  t('the play checker takes a fielder\'s choice with an error and no out, and a game refuses one with neither', () => {
    const one = (play) => { // the first ball put in play with a man on first alone becomes this play
      const B3 = loadCore(), was = B3.ball.inPlay; let done = 0;
      B3.ball.inPlay = (g, c, go) => { const p = was(g, c, go); if (done || !g.bases[0] || g.bases[1] || g.bases[2] || g.outs > 1) return p; done = 1; return play(); };
      const g = B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('fc') })); assert.ok(done); return check(g, B3);
    };
    const fc = (x) => () => Object.assign({ code: 'FC', bb: 'ground', fielder: 'SS', caught: false, batter: 1, runners: [3, null, null] }, x);
    assert.deepStrictEqual(one(fc({ noOut: true, err: { pos: '2B', bases: 1, adv: [1], scored: [], far: true } })).problems, []);
    assert.throws(() => one(fc({})), /fielder's choice/);
  });

  // The steal: one runner's chance before the pitch, a man on first.
  const odds = (x, f) => { const B3 = engine(STEAL, x), g = B3.game.create(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('steal') })); g.bases = [on('AWY-SS'), null, null]; g.stealJump = 0; if (f) f(g); return B3.ball.stealOdds(g, 1, 0); };
  t('the steal\'s race: seconds given to the runner, a longer lead and a good jump raise the chance; a pitcher with Hold lowers it', () => {
    assert.ok(odds({ 'STEAL.level': [0.3, 0.3] }) > odds({ 'STEAL.level': [0, 0] }));
    assert.ok(odds({ 'STEAL.lead': [14, 15.5] }) > odds({ 'STEAL.lead': [10, 15.5] }));
    assert.ok(odds({}, (g) => { g.stealJump = 1.5; }) > odds({}, (g) => { g.stealJump = -1.5; }));
    const hold = (z) => odds({}, (g) => { const f = g.teams[1 - g.half]; f.inp[f.pitcher].pit.hold = z; });
    assert.ok(hold(1.5) < hold(-1.5));
  });

  t('who goes: a runner with the habit and a wanted score send more; a handed start always goes', () => {
    const tries = (x, f) => { const B3 = engine(STEAL, x), g = B3.game.create(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('goes') })); g.bases = [on('AWY-SS'), null, null]; g.stealJump = 1; if (f) f(g);
      let n = 0; for (let i = 0; i < 1500; i++) if (B3.manager.cpu.steal({ kind: 'steal', side: 0, runners: [1], count: 0 }, g)) n++; return n; };
    const habit = (z) => tries({}, (g) => { g.teams[0].inp['AWY-SS'].run.stealHabit = z; });
    assert.ok(habit(1.5) > habit(-1.5));
    const when = (k) => { const w = copy(STEAL['CPU.steal.when']); w.outs = w.outs.map((r) => r.map((v) => v * k)); return tries({ 'CPU.steal.when': w }); };
    assert.ok(when(2) > when(0.2));
    assert.strictEqual(tries({}, (g) => { g.handed = { feet: 30, early: false }; }), 1500);
  });
};
