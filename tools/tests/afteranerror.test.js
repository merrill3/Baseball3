// Steps 7b2y3d to 7b2y3d3 (state.md 747, 751): where everyone ends after an error that lost an out (ERR.bases, MLB's whole endings by who is on), and the steal throw that gets away (ERR.steal).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { ratedPair } = require('../lib/testteams');
const { check } = require('../lib/gamecheck');
const KINDS = ['fumble', 'wild', 'catch', 'dropOut', 'dropIn'];
const NONE = { throw: 0, ground: 0, fly: 0 };
// One kind's tables with a single ending in every state. far 0: the batter on first (second with two out) and nobody further than pushed. far 1: everyone home, the batter on third.
function ending(far, o2, occ) {
  const e = [far ? 3 : 1 + o2, null, null, null]; let b = e[0];
  for (let i = 0; i < 3; i++) if (occ >> i & 1) e[i + 1] = b = far ? 4 : Math.min(4, Math.max(i + 1, b + 1));
  return e;
}
const table = (far) => [0, 1].map((o2) => [0, 1, 2, 3, 4, 5, 6, 7].map((occ) => [[1].concat(ending(far, o2, occ))]));
const only = (kind) => KINDS.reduce((o, k) => { o[k] = table(k === kind ? 0 : 1); return o; }, {});
function play(n, err, seed, see, ball) { // see(play, who was on, two out) on each ball in play
  const B3 = loadCore(), was = B3.ball.inPlay, out = [];
  Object.assign(B3.tune.ERR, { throw: 0.1, ground: 0.1, fly: 0.1 }, err); Object.assign(B3.tune.BALL, ball);
  B3.ball.inPlay = (g, c, go) => { const occ = g.bases.reduce((s, r, i) => s + (r ? 1 << i : 0), 0), o2 = g.outs === 2 ? 1 : 0, p = was(g, c, go); if (see) see(p, occ, o2); return p; };
  for (let i = 0; i < n; i++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('ae-teams:' + i)), { type: 'regular', rng: B3.rng.create(seed + i) })); out.push({ log: g.log, problems: check(g).problems }); }
  return out;
}
const LAST = 32; // a game that ends on the winning run from third on such a throw
const MIS = { misplay: { at: 0.3, ev: 0.01, time: 1.3, err: 1 } }, CATCH = { 1: 0.15, 2: 0.15, 3: 0.15, 4: 0.15 };

module.exports = function (t) {
  t.test('after an error: every place an error is made reads its own kind\'s table, by who is on and the outs', () => {
    const sites = [ // one source of errors each; the misplay's is the ground ball's own ending, as the game with the joined levers plays it
      ['fumble', { ground: 0.15 }, null], ['fumble', {}, MIS], ['wild', { throw: 0.15 }, null], ['catch', { catch: CATCH }, null], ['dropOut', { fly: 0.3 }, null], ['dropIn', { fly: 0.3 }, null]];
    for (const [kind, err, ball] of sites) {
      const states = {}; let n = 0;
      for (const r of play(err.fly ? 9 : 6, Object.assign({}, NONE, err, { bases: only(kind) }), 'ae:', (p, occ, o2) => {
        if (p.code !== 'E') return;
        if (err.fly && /^[LCR]F$/.test(p.fielder) !== (kind === 'dropOut')) return;
        n++; states[occ] = 1;
        assert.deepStrictEqual([p.batter].concat(p.runners), ending(0, o2, occ), kind + (ball ? ' (misplay)' : '') + ' with ' + occ + ' on');
      }, ball)) assert.deepStrictEqual(r.problems, []);
      assert.ok(n > 4 && Object.keys(states).length > 1, kind + (ball ? ' (misplay)' : '') + ': errors ' + n + ', states ' + Object.keys(states));
    }
  });

  t.test('after an error: the endings come by their shares', () => {
    const w = table(0), seen = [0, 0, 0]; let n = 0;
    for (const o2 of [0, 1]) w[o2][0] = [[0.5, 1, null, null, null], [0.3, 2, null, null, null], [0.2, 3, null, null, null]];
    for (const o2 of [0, 1]) w[o2][1] = [[1, 4, 4, null, null]]; // everybody home, the batter too
    let home = 0;
    play(14, { throw: 0, fly: 0, ground: 0.8, bases: { fumble: w } }, 'as:', (p, occ) => { if (p.code === 'E' && !occ) { n++; seen[p.batter - 1]++; } if (p.code === 'E' && occ === 1) { home++; assert.deepStrictEqual([p.batter, p.runners[0]], [4, 4]); } });
    assert.ok(n > 60 && home > 4, 'errors ' + n + ', all home ' + home);
    [0.5, 0.3, 0.2].forEach((s, i) => assert.ok(Math.abs(seen[i] / n - s) < 4 * Math.sqrt(s * (1 - s) / n), seen.join() + ' of ' + n));
  });

  t.test('after an error: null is the old rule (a base each off a ground ball, the batter to first or second), and a kind left out plays as null', () => {
    const two = {}; let n = 0;
    const B3 = loadCore(); assert.strictEqual(B3.tune.ERR.bases, null); assert.strictEqual(B3.tune.ERR.steal, null);
    play(3, {}, 'an:', (p, occ) => {
      if (p.code !== 'E' || p.bb !== 'ground') return;
      n++; two[p.batter] = 1;
      for (let i = 0; i < 3; i++) if (occ >> i & 1) assert.strictEqual(p.runners[i], i + 2);
    });
    assert.ok(n > 8 && two[1] && two[2] && !two[3], n + JSON.stringify(two));
    let far = 0; // an outfielder's drop: the men on second and third two bases, the batter never level with or past a runner
    play(16, { throw: 0, ground: 0, fly: 0.3 }, 'an:', (p, occ) => {
      if (p.code !== 'E' || !/^[LCR]F$/.test(p.fielder)) return;
      for (let i = 1; i < 3; i++) if (occ >> i & 1) { far++; assert.strictEqual(p.runners[i], 4); }
      const on = p.runners.filter((r) => r !== null); assert.ok(p.batter <= 2 && (!on.length || p.batter < Math.min.apply(null, on)), JSON.stringify(p.runners) + ' ' + p.batter);
    });
    assert.ok(far > 15, 'men moved ' + far);
    const log = (bases) => JSON.stringify(play(2, { ground: 0, fly: 0, bases }, 'an:').map((r) => r.log)), row = table(1); // only wild throws
    assert.strictEqual(log({ fumble: row, catch: row, dropOut: row, dropIn: row }), log(null)); assert.notStrictEqual(log({ wild: row }), log(null));
  });

  const steals = (n, seed, W, see, from, set) => {
    const B3 = loadCore(); Object.assign(B3.tune.ERR, NONE, { steal: W }); B3.tune.CPU.steal.rate = [0.9, 0.9]; if (set) set(B3);
    for (let i = from || 0; i < (from || 0) + n; i++) {
      const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('st-teams:' + i)), { type: 'regular', rng: B3.rng.create(seed + i) }));
      assert.deepStrictEqual(check(g).problems, []);
      see(g, g.log.filter((e) => e.e === 'sbe'), B3);
    }
  };
  t.test('steal throw: the chance goes by the base stolen and third taken; the fielder by the base, on that fielder\'s own box line', () => {
    for (const q of [0, 1, 2]) {
      const p = [0, 0, 0]; p[q] = 1; let n = 0, others = 0;
      steals(5, 'sp:', { p: p, alone: [0.5, 0.5], third: [0, 1, 0], who: [{ SS: 1 }, { '3B': 1 }] }, (g, ev, B3) => {
        const box = B3.box.build(g), want = [{}, {}];
        for (const e of ev) { const k = e.bs.indexOf(e.r); n++; assert.strictEqual(k === 2 ? 2 : e.bs[2] ? 1 : 0, q); assert.strictEqual(e.pos, q === 2 ? '3B' : 'SS'); want[1 - e.h][e.c] = (want[1 - e.h][e.c] || 0) + 1; }
        for (const side of [0, 1]) {
          const team = box.teams[side]; // the line's errors: these, and any the log has on a ball in play
          for (const r of team.fielding) { const err = g.log.filter((e) => e.h !== side && ((e.e === 'pa' && (e.res === 'E' ? e.fl : e.err && e.err.pos) === r.pos) || e.fe === r.pos)).length; if (r.pos === 'SS' || r.pos === '3B') assert.strictEqual(r.E, (want[side][r.id] || 0) + err); }
          for (const id in want[side]) assert.ok(team.errors.filter((x) => x === id).length >= want[side][id]);
        }
        others += g.log.filter((e) => e.e === 'sb').length;
      });
      assert.ok(n > 2 && others > n, q + ': ' + n + ' of ' + others);
    }
  });

  t.test('steal throw: no base, one and two; the runner from third scores; the text says where each ended; the winning run ends it', () => {
    const seen = {};
    for (const [n3, from, n] of [[0, 0, 4], [1, 0, 4], [2, 0, 4], [1, LAST, 1]]) steals(n, 'sn:', { p: [1, 1, 1], alone: n3 === 2 ? [0, 1] : [1, 0], third: [0, 1, 2].map((i) => (i === n3 ? 1 : 0)), who: [{ C: 1 }, { C: 1 }] }, (g, ev, B3) => {
      const text = B3.box.plays(g).join('\n');
      for (const e of ev) {
        const k = e.bs.indexOf(e.r), on3 = k === 1 && !!e.bs[2], over = on3 && g.walkoff && g.log.indexOf(e) === g.log.length - 3, n = over ? 0 : k === 2 ? 1 : on3 ? n3 : n3 === 2 ? 2 : 1;
        assert.strictEqual(e.n, n); seen[(on3 ? 'on' : 'k' + k) + n] = 1; if (over && n3) seen.over = 1;
        assert.strictEqual(e.to[2], k + n === 2 ? e.r : null); assert.strictEqual(e.sc.length, (on3 ? 1 : 0) + (k + n >= 3 ? 1 : 0));
      }
      const c = (re) => (text.match(re) || []).length, f = (fn) => ev.filter(fn).length, K = (e) => e.bs.indexOf(e.r);
      assert.strictEqual(c(/takes third on the throwing error/g), f((e) => K(e) === 1 && e.n === 1)); assert.strictEqual(c(/ scores on the throwing error/g), f((e) => K(e) + e.n === 3 || !e.n));
      assert.strictEqual(c(/on the throwing error; .* scores\./g), f((e) => K(e) === 1 && e.bs[2] && e.n));
    }, from);
    for (const s of ['on0', 'on1', 'on2', 'k11', 'k12', 'k21', 'over']) assert.ok(seen[s], s + ' not seen: ' + Object.keys(seen));
  });

  t.test('after an error: a kind left out plays as with null at each place an error is made, not by another kind\'s table', () => {
    const sites = [['fumble', { ground: 0.15 }, null], ['fumble', {}, MIS], ['catch', { catch: CATCH }, null], ['dropOut', { fly: 0.3 }, null], ['dropIn', { fly: 0.3 }, null]];
    for (const [kind, err, ball] of sites) {
      const bases = {}; for (const k of KINDS) if (k !== kind) bases[k] = table(1); // the others: the batter on third, where null never puts the batter
      const name = kind + (ball ? ' (misplay)' : ''), run = (b, see) => JSON.stringify(play(err.fly ? 9 : 5, Object.assign({}, NONE, err, { bases: b }), 'lo:', see, ball).map((r) => { assert.deepStrictEqual(r.problems, [], name); return r.log; }));
      let n = 0, other = 0;
      const log = run(bases, (p) => {
        if (p.code !== 'E') return;
        if (err.fly && /^[LCR]F$/.test(p.fielder) !== (kind === 'dropOut')) { other++; assert.strictEqual(p.batter, 3); return; }
        n++; assert.ok(p.batter < 3, name + ': the batter on third');
      });
      assert.ok(n > 4 && (!err.fly || other > 4), name + ': ' + n + ' and ' + other);
      if (kind === 'dropIn') { delete bases.dropOut; assert.strictEqual(run(bases), run(null), 'both drops'); } else if (!err.fly) assert.strictEqual(log, run(null), name);
    }
  });

  t.test('steal throw: mixed shares, each outcome seen and within four standard errors of its share; no such error after a break on a pickoff', () => {
    const W = { p: [1, 1, 1], alone: [0.7, 0.3], third: [0.3, 0.45, 0.25], who: [{ C: 0.5, SS: 0.3, P: 0.2 }, { '3B': 0.25, C: 0.45, P: 0.3 }] };
    const got = { who0: {}, who1: {}, alone: {}, third: {} }, add = (q, k) => { got[q][k] = (got[q][k] || 0) + 1; };
    steals(125, 'sm:', W, (g, ev, B3) => {
      const box = B3.box.build(g); // each error on the line of the position charged, the pitcher's too
      for (const side of [0, 1]) for (const pos of ['C', 'P', 'SS', '3B']) assert.strictEqual(box.teams[side].fielding.filter((r) => r.pos === pos).reduce((s, r) => s + r.E, 0),
        g.log.filter((e) => e.h !== side && ((e.e === 'sbe' && e.pos === pos) || (e.e === 'pa' && (e.res === 'E' ? e.fl : e.err && e.err.pos) === pos) || e.fe === pos || (e.res === 'CI' && pos === 'C') || (e.e === 'poe' && pos === 'P'))).length, 'box line of ' + pos);
      for (const e of ev) { const k = e.bs.indexOf(e.r); add('who' + (k - 1), e.pos); if (k === 1 && !(e.bs[2] && g.walkoff && g.log.indexOf(e) === g.log.length - 3)) add(e.bs[2] ? 'third' : 'alone', e.n); }
    });
    for (const [q, want] of [['who0', W.who[0]], ['who1', W.who[1]], ['alone', { 1: 0.7, 2: 0.3 }], ['third', { 0: 0.3, 1: 0.45, 2: 0.25 }]]) {
      const n = Object.values(got[q]).reduce((s, x) => s + x, 0); assert.ok(n >= 60, q + ': only ' + n);
      for (const k in got[q]) assert.ok(want[k] > 0, q + ' ' + k);
      for (const k in want) assert.ok(got[q][k] > 0 && Math.abs(got[q][k] / n - want[k]) < 4 * Math.sqrt(want[k] * (1 - want[k]) / n), q + ' ' + k + ': ' + got[q][k] + ' of ' + n + ' for ' + want[k]);
    }
    const seen = [0, 0]; let early = {}; // pitches on which the steal began as a break on a pickoff
    steals(4, 'sh:', W, (g) => {
      for (const e of g.log) if (e.e === 'sb' && e.from === 1) { const i = g.log.indexOf(e), x = g.log[i + 1], err = !!x && x.e === 'sbe', b = !!early[i]; if (b) assert.ok(!err, 'an error after a break on a pickoff'); seen[b ? 0 : 1] += b || err ? 1 : 0; }
      early = {};
    }, 0, (B3) => {
      B3.tune.BALL.clock = { tau: 0.74, turn: { from: 30, to: 120, least: 0, most: 0.45 }, home: 0.53, third: 0.15, sure: 0.2 }; // a handed start is timed on it
      Object.assign(B3.tune.STEAL, { handed: { early: [0.3, 0.3], big: [0, 0] }, handedFeet: { early: [20, 30], big: [15, 20] } });
      const was = B3.ball.steal; B3.ball.steal = (g, b, pitch) => { const safe = was(g, b, pitch); if (safe && b === 1 && g.handed && g.handed.early) early[g.log.length] = 1; return safe; };
    });
    assert.ok(seen[0] > 8 && seen[1] > 8, seen.join());
  });

  t.test('steal throw: the checker refuses a position MLB never charges, the wrong fielder, and bases out of range', () => {
    const seen = {};
    steals(4, 'sc:', { p: [1, 1, 1], alone: [0.5, 0.5], third: [0.4, 0.3, 0.3], who: [{ C: 0.5, P: 0.2, SS: 0.3 }, { C: 0.5, '3B': 0.5 }] }, (g, ev) => {
      for (const e of ev) {
        const was = Object.assign({}, e), ft = e.h ? 0 : 1, by = g.teams[ft].byPos, on3 = e.bs.indexOf(e.r) === 1 && !!e.bs[2];
        const bad = (name, change, text) => { Object.assign(e, change); const p = check(g).problems.join('\n'); Object.assign(e, was); assert.ok(p.includes(text), name + ': ' + p.slice(0, 200)); seen[name] = 1; };
        if (Object.keys(seen).length < 7 || e.pos === 'P' && !seen.pitcher) {
          bad('position', { pos: 'LF', c: by.LF }, 'charged to position LF'); bad('first base', { pos: '1B', c: by['1B'] }, 'charged to position 1B');
          bad('fielder', { c: by.RF }, 'not the fielder at ' + e.pos); if (e.pos === 'P') bad('pitcher', { c: by.C }, 'not the fielder at P');
          bad('under none', { n: -1 }, 'a steal throw error of -1 bases'); bad('three', { n: 3 }, 'a steal throw error of 3 bases'); if (!on3) bad('none alone', { n: 0 }, 'a steal throw error of 0 bases');
        }
      }
    });
    assert.strictEqual(Object.keys(seen).length, 7, Object.keys(seen).join());
  });
};
