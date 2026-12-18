// Ratings into the physics' inputs (M1 step 1.3, task 9): B3.ratings. A rating of 50 (B3.ratings.AVG; 60 before R2.0a, the 50 anchor) gives the
// placeholder; each rating moves only its own hooks, the right way; the top-end curve, the combination
// cap, Stamina, the arsenal and the tendencies. What the inputs then do in games is tools/worth.js's
// table (and pitch.test.js, ball.test.js for each hook).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair, average, rated, STAMINA } = require('../lib/testteams');

const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, (msg || '') + ': ' + a + ' is not within ' + tol + ' of ' + b);
const hitter = (ratings, more) => Object.assign({ id: 'H', bats: 'R', ratings: ratings || {} }, more || {});
const pitcher = (ratings, more) => Object.assign({ id: 'P', role: 'SP', throws: 'R', pitches: ['FF', 'SL', 'CH', 'CU'], ratings: ratings || {} }, more || {});


// THE CONTRACT (R2.0c; docs/overhaul/spec.md sections 2-3). One row per stored key: where it lives (rating, tendency; `of` hitter
// or pitcher), its group, the hooks it may move when stepped alone (hook: +1 rises with the key, -1 falls) and the phase it becomes
// live ('R2.0b' = live now; an inert key has `hooks: {}` and the step that wires it). Every range is 1-99. Later packets flip a key
// from inert to live by editing its row, so this table tracks Phase 2. `stored: false` keys (Timing, Bat Control, Movement,
// Deception, Aim) are rollups or retired and have no row; `RETIRED` lists the old names no code may carry.
const CONTRACT = {
  // hitting
  // R2.2s (owner's choice, Dec 12: the Contact / Barrel split): Contact is bat to ball (the spatial *where* error, its share of the timing
  // spread, handling velocity); Barrel is the quality of contact (squared-up). Contact came back as a live key (it was retired in R2.0b).
  contact:        { kind: 'rating', of: 'hitter', group: 'hitting', live: 'R2.0b', hooks: { 'bat.contactSd': -1, 'bat.timingSd': -1, 'bat.timingTop': 1 } },
  barrel:         { kind: 'rating', of: 'hitter', group: 'hitting', live: 'R2.0b', hooks: { 'bat.square': -1 } },
  launch:         { kind: 'rating', of: 'hitter', group: 'hitting', live: 'R2.0b', hooks: { 'bat.launchK': -1, 'bat.launchSd': -1, 'bat.sprayNoise': -1 } },
  rawPower:       { kind: 'rating', of: 'hitter', group: 'hitting', live: 'R2.0b', hooks: { 'bat.batSpeed': 1 } },
  vision:         { kind: 'rating', of: 'hitter', group: 'hitting', live: 'R2.0b', hooks: { 'bat.recognition': 1, 'bat.breakRead': -1, 'bat.track': -1, 'bat.layOff': 1 } },
  discipline:     { kind: 'rating', of: 'hitter', group: 'hitting', live: 'R2.0b', hooks: { 'bat.judgeSd': -1, 'bat.judgeLean': -1 } },
  // pitching
  velocity:       { kind: 'rating', of: 'pitcher', group: 'pitching', live: 'R2.0b', hooks: { 'pit.velo': 1 } },
  command:        { kind: 'rating', of: 'pitcher', group: 'pitching', live: 'R2.0b', hooks: { 'pit.commandSd': -1 } },
  stamina:        { kind: 'rating', of: 'pitcher', group: 'pitching', live: 'R2.0b', hooks: { 'pit.stamina': 1 } },
  // R2.1c: Spin is his rpm (pit.spin, a z) and the Spin part of each pitch's movement against its type's norm (pit.q, inches), on
  // the types where more spin takes the pitch farther from his fastball (the test pitcher's FF, SL, CH and CU; not a cutter or
  // splitter, B3.tune.MOVE). Mastery (an arsenal key, not a row here) moves pit.q of its own type ('the arsenal' below).
  spin:           { kind: 'rating', of: 'pitcher', group: 'pitching', live: 'R2.1c', hooks: { 'pit.spin': 1, 'pit.q.FF': 1, 'pit.q.SL': 1, 'pit.q.CH': 1, 'pit.q.CU': 1 } },
  extension:      { kind: 'rating', of: 'pitcher', group: 'pitching', live: 'R2.1b', hooks: { 'pit.ext': 1, 'pit.perc': 1 } },
  // defense and running
  range:          { kind: 'rating', of: 'any', group: 'defense', live: 'R2.0b', hooks: { 'fld.first': -1, 'fld.route': 1 } },
  hands:          { kind: 'rating', of: 'any', group: 'defense', live: 'R2.0b', hooks: { 'fld.hands': -1, 'fld.release': 1 } },
  arm:            { kind: 'rating', of: 'any', group: 'defense', live: 'R2.0b', hooks: { 'fld.armPlus': 1 } },
  framing:        { kind: 'rating', of: 'any', group: 'defense', live: 'R2.0b', hooks: { 'fld.framing': 1 } },
  // R2.3k2a (owner's choice, Dec 18): Game Calling, a catcher's rating like Framing, stored and inert (in B3.ratings.INERT, outside
  // the defense cap) until R2.3k2.
  gameCalling:    { kind: 'rating', of: 'any', group: 'defense', live: 'R2.3', hooks: {} },
  speed:          { kind: 'rating', of: 'any', group: 'defense', live: 'R2.0b', hooks: { 'run.speed': 1 } },
  baserunning:    { kind: 'rating', of: 'any', group: 'defense', live: 'R2.0b', hooks: { 'run.read': -1, 'run.jump': -1, 'run.judge': -1, 'run.lead': 1 } },
  // tendencies (read through today's three buckets until R2.2)
  aggressiveness: { kind: 'tendency', of: 'hitter', group: 'tendency', live: 'R2.0b', hooks: { 'bat.aggressiveness': 1 } },
  swingPath:      { kind: 'tendency', of: 'hitter', group: 'tendency', live: 'R2.0b', hooks: { 'bat.swingPath': 1 } },
  armSlot:        { kind: 'tendency', of: 'pitcher', group: 'tendency', live: 'R2.1b', hooks: { 'pit.armAngle': 1, 'pit.relZ': 1, 'pit.relX': -1 } },
  zoneIntent:     { kind: 'tendency', of: 'pitcher', group: 'hidden', live: 'R2.3m', hooks: { 'pit.aim': 1 } }
};
const RETIRED = ['timing', 'recognition', 'deception', 'aim', 'grade'];
const NEUTRAL_PIT = { deception: 1, soft: 0.89 }; // the engine's pinned hooks until R2.3 (soft: R2.0b's default 0.95, R2.1c's 0.93, R2.1d's 0.91, R2.2d2's 0.89; aim: Zone Intent's from R2.3m)
const LIVE_NOW = (k) => ['R2.0b', 'R2.1b', 'R2.1c', 'R2.3m'].indexOf(CONTRACT[k].live) >= 0;
// R2.1b: a pitcher's spot on the rubber comes from his id (B3.ratings, rubberZ), so pit.relX differs between players with the same
// ratings; the placeholder comparisons below leave it out (the contract test steps one player's keys, so it checks relX there).
// R2.1c: his own draws per pitch type (pit.resid) come from his id the same way. R2.1f: pit.scat, Mastery's scatter multiplier
// per pitch type (B3.tune.scatterOf), exists only for a rated pitcher's arsenal (the placeholder has no pitches to scatter).
// R2.3k4d: pit.place, his own release and spot offsets per type (B3.ratings.placeOf), comes from his id the same way; it's
// checked on its own below (same id, same values; an id-less player gets zeros).
const BY_ID = ['relX', 'resid', 'scat', 'place'];
// R2.2c: a hitter's hidden timing (bat.timingLean, bat.timingCons) comes from his id too (B3.ratings.timingOf), so it is left out
// of the placeholder comparisons and checked on its own below.
const BAT_BY_ID = ['timingLean', 'timingCons'];
const noId = (bat) => { const o = Object.assign({}, bat); for (const k of BAT_BY_ID) delete o[k]; return o; };
// A side's hooks flattened, one level of objects deep ('pit.q.SL'), so a per-type hook is checked type by type.
const flat = (inp, sides) => {
  const o = {};
  for (const s of sides || ['bat', 'pit', 'fld', 'run']) {
    for (const h in inp[s]) {
      const v = inp[s][h];
      if (v && typeof v === 'object' && !Array.isArray(v)) { for (const k in v) o[s + '.' + h + '.' + k] = v[k]; } else o[s + '.' + h] = v;
    }
  }
  return o;
};

module.exports = function (t) {
  t.test('no ratings, or every rating at 50, gives exactly the placeholder inputs', () => {
    const B3 = loadCore();
    const plain = pair().away;
    for (const id in plain.players) {
      const p = plain.players[id], a = B3.ratings.inputs(p), b = B3.tune.inputs(p);
      assert.deepStrictEqual(noId(a.bat), noId(b.bat), id + ' bat');
      for (const side of ['fld', 'run']) assert.deepStrictEqual(a[side], b[side], id + ' ' + side);
      for (const k in a.pit) {
        if (k === 'q') assert.ok(Object.values(a.pit.q).every((x) => x === 0), id + ' q');
        else if (k === 'shapes') assert.ok(Object.values(a.pit.shapes).every((x) => x === 0), id + ' shapes');
        else if (k === 'gaps') assert.ok(Object.values(a.pit.gaps).every((x) => x === 8.1), id + ' gaps'); // Session 34: the average change-up's gap
        else if (k !== 'putAway' && BY_ID.indexOf(k) < 0) assert.deepStrictEqual(a.pit[k], b.pit[k], id + ' pit.' + k);
      }
    }
    const avg = average('AVG', 'Average');
    for (const id in avg.players) {
      const a = B3.ratings.inputs(avg.players[id]), b = B3.ratings.inputs(plain.players[id.replace('AVG', 'AWY')]);
      assert.deepStrictEqual(noId(a.bat), noId(b.bat), id + ' bat');
      for (const k in a.pit) if (k !== 'stamina' && k !== 'gaps' && BY_ID.indexOf(k) < 0) assert.deepStrictEqual(a.pit[k], b.pit[k], id + ' pit.' + k);
      near(a.pit.stamina, b.pit.stamina, 0.1, id + ' stamina');
      assert.ok(Object.values(a.pit.gaps || {}).every((x) => x === 8.1), id + ' gaps'); // Session 34: the average change-up's own gap
    }
  });

  t.test('each rating moves its own hooks the right way, and no others', () => {
    const B3 = loadCore();
    // rating -> { 'side.hook': +1 (rises with the rating) or -1 (falls) }
    const own = {};
    for (const k in CONTRACT) own[k] = CONTRACT[k].hooks;
    const PITR = Object.keys(CONTRACT).filter((k) => CONTRACT[k].kind === 'rating' && CONTRACT[k].of === 'pitcher');
    const base = B3.ratings.inputs(pitcher(Object.assign({ stamina: 50 })));
    const baseH = B3.ratings.inputs(hitter());
    for (const k in own) {
      if (CONTRACT[k].kind !== 'rating') continue;
      for (const at0 of [30, 60, 85]) {
        const pit = PITR.indexOf(k) >= 0;
        const at = at0, mid = 50;
        const r = {}; r[k] = at; if (pit && k !== 'stamina') r.stamina = 50;
        const inp = pit ? B3.ratings.inputs(pitcher(r)) : B3.ratings.inputs(hitter(r));
        const b = pit ? base : baseH;
        const fi = flat(inp), fb = flat(b);
        for (const hk in fi) {
          if (hk.startsWith('pit.resid.') || hk.startsWith('pit.scat.')) continue; // from his id, or Mastery's scatter (BY_ID)
          const d = JSON.stringify(fi[hk]) === JSON.stringify(fb[hk]) ? 0 : Math.sign(fi[hk] - fb[hk]);
          const want = own[k][hk] ? own[k][hk] * Math.sign(at - mid) : 0;
          assert.strictEqual(d, want, k + ' at ' + at + ' moved ' + hk + ' by sign ' + d);
        }
      }
    }
    const R = B3.tune.RATE;
    // The scales: each hook moves by its step per step from 50 (the rating's table in RATE.steps).
    const st = (k, r) => B3.ratings.steps(k, r);
    // R2.2s: Contact's hooks read the tables they had (contactSd Barrel's, by name).
    near(B3.ratings.inputs(hitter({ contact: 60 })).bat.contactSd, B3.tune.BAT.contactSd * Math.pow(R.bat.contactSd[2], st('barrel', 60)), 1e-12, 'contact step');
    // R2.0b: Timing's hooks keep Timing's table, read on Contact's points (Barrel's until R2.2s).
    near(B3.ratings.inputs(hitter({ contact: 60 })).bat.timingSd, B3.tune.BAT.timingSd * Math.pow(R.bat.timingSd[2], st('timingSd', 60)), 1e-12, 'timingSd on its own table');
    // R2.2c: square moved to Barrel's own table (contactSd's); a 50 Barrel hitter still squares up as the placeholder (1).
    near(B3.ratings.inputs(hitter({ barrel: 60 })).bat.square, B3.tune.BAT.square * Math.pow(R.bat.square[2], st('barrel', 60)), 1e-12, 'square on Barrel\'s own table');
    assert.strictEqual(B3.ratings.inputs(hitter({ barrel: 50 })).bat.square, 1, 'a 50 Barrel squares up as before');
    near(B3.ratings.inputs(pitcher({ velocity: 40 })).pit.velo, B3.tune.PIT.velo + R.pit.velo[2] * st('velocity', 40), 1e-12, 'velocity step');
    // Session 33: a moved job reads its own table on the new rating's points.
    near(B3.ratings.inputs(hitter({ contact: 60 })).bat.timingTop, B3.tune.BAT.timingTop + R.bat.timingTop[2] * st('timingTop', 60), 1e-12, 'timingTop on its own table');
    near(B3.ratings.inputs(hitter({ vision: 30 })).bat.track, Math.pow(R.bat.track[2], st('track', 30)), 1e-12, 'track on its own table');
    near(B3.ratings.inputs(hitter({ arm: 60 })).fld.armPlus, R.fld.armPlus[2] * st('arm', 60), 1e-12, 'arm step');
    near(B3.ratings.inputs(hitter({ speed: 40 })).run.speed, B3.tune.RUN.speed + R.run.speed[2] * st('speed', 40), 1e-12, 'speed step');
    near(B3.ratings.inputs(hitter({ vision: 60 })).bat.recognition, 1 - (1 - B3.tune.BAT.recognition) * Math.pow(R.bat.recognition[2], st('vision', 60)), 1e-12, 'vision nears 1');
    // (Deception's contact job, pit.soft by tens of points, is retired in R2.0b; R2.3 brings the contact skill back from the physics.)
    // A table's steps: 50 is 0, they rise with the points, and straight lines run between rows and past the ends.
    for (const k in R.steps) {
      assert.strictEqual(st(k, 50), 0, k + ' at 50');
      for (let r = 1; r < 105; r += 5) assert.ok(st(k, r + 5) > st(k, r), k + ' rises at ' + r);
    }
  });

  t.test('the contract: every key stepped 50 -> 70 alone moves exactly its live hooks, and nothing else', () => {
    const B3 = loadCore();
    const make = (k, v) => {
      const c = CONTRACT[k], pit = c.of === 'pitcher';
      const base = pit ? pitcher({ stamina: 50 }) : hitter();
      if (c.kind === 'rating') base.ratings[k] = v; else base.tendencies = { [k]: v };
      return base;
    };
    for (const k in CONTRACT) {
      const c = CONTRACT[k];
      const a = flat(B3.ratings.inputs(make(k, 50))), b = flat(B3.ratings.inputs(make(k, 70)));
      const moved = {};
      for (const h in b) if (JSON.stringify(a[h]) !== JSON.stringify(b[h])) moved[h] = Math.sign(b[h] - a[h]);
      for (const h in a) assert.ok(h in b, k + ' dropped ' + h);
      assert.deepStrictEqual(moved, LIVE_NOW(k) ? c.hooks : {}, k + ' moved ' + JSON.stringify(moved) + (LIVE_NOW(k) ? '' : ' but is inert until ' + c.live));
      assert.ok(LIVE_NOW(k) || Object.keys(c.hooks).length === 0, k + ' is inert but lists hooks');
      // Both ends of the range are accepted; one past each is refused.
      B3.ratings.inputs(make(k, 1)); B3.ratings.inputs(make(k, 99));
      assert.throws(() => B3.ratings.inputs(make(k, 0)), new RegExp(k), k + ' at 0');
      assert.throws(() => B3.ratings.inputs(make(k, 100)), new RegExp(k), k + ' at 100');
    }
  });

  t.test('the contract matches B3.ratings: the same keys, groups and kinds', () => {
    const B3 = loadCore();
    const A = (x) => Array.from(x);
    const mine = (f) => Object.keys(CONTRACT).filter(f).sort();
    assert.deepStrictEqual(mine((k) => CONTRACT[k].kind === 'rating'), A(B3.ratings.ALL).sort());
    assert.deepStrictEqual(mine((k) => CONTRACT[k].kind === 'tendency'), A(B3.ratings.TENDENCIES).sort());
    assert.deepStrictEqual(mine((k) => CONTRACT[k].group === 'hitting'), A(B3.ratings.HIT).sort());
    // R2.3k2a: INERT holds a defense key (Game Calling, kept out of DEF's cap until R2.3k2); R2.3k3 took its pitching key (Craftiness).
    const INERT_DEF = ['gameCalling'];
    assert.deepStrictEqual(mine((k) => CONTRACT[k].group === 'defense'), A(B3.ratings.DEF).concat(INERT_DEF).sort());
    assert.deepStrictEqual(mine((k) => CONTRACT[k].group === 'pitching'), A(B3.ratings.PIT).concat(['stamina'], A(B3.ratings.PHYS), A(B3.ratings.INERT).filter((k) => INERT_DEF.indexOf(k) < 0)).sort());
    assert.deepStrictEqual(A(B3.ratings.INERT).sort(), mine((k) => CONTRACT[k].kind === 'rating' && !LIVE_NOW(k) ).sort());
    assert.strictEqual(B3.ratings.MIN, 1); assert.strictEqual(B3.ratings.MAX, 99);
  });

  t.test('unknown rating, tendency and arsenal keys are refused, old names included', () => {
    const B3 = loadCore();
    for (const k of RETIRED) {
      assert.throws(() => B3.ratings.inputs(hitter({ [k]: 20 })), new RegExp('unknown rating "' + k + '"'), k + ' as a rating');
      assert.throws(() => B3.ratings.inputs(hitter({}, { tendencies: { [k]: 20 } })), /unknown tendency/, k + ' as a tendency');
    }
    assert.throws(() => B3.ratings.inputs(pitcher({}, { arsenal: { SL: { grade: 70 } } })), /unknown arsenal key "grade"/);
    assert.throws(() => B3.ratings.effective(hitter({ nonsense: 60 })), /unknown rating "nonsense"/);
    // Through a game too: a team with an old key will not play.
    assert.throws(() => B3.game.create({ type: 'regular', away: average('AWY', 'A'), home: (() => { const h = average('HOM', 'H'); h.players['HOM-C'].ratings.timing = 20; return h; })(), rng: B3.rng.create('x') }), /HOM-C has an unknown rating "timing"/);
  });

  t.test('guards: no old key in js/ as a rating or arsenal key; every generated player carries exactly the contract\'s keys; the pinned hooks are neutral', () => {
    const fs = require('fs'), path = require('path');
    const files = [];
    (function walk(d) { for (const f of fs.readdirSync(d, { withFileTypes: true })) { const p = path.join(d, f.name); if (f.isDirectory()) walk(p); else if (f.name.endsWith('.js')) files.push(p); } })(path.join(__dirname, '..', '..', 'js'));
    assert.ok(files.length > 20);
    // A key as a property name or an object key: `.contact`, `contact:`, `'contact'`, `ratings.contact`, `rt.recognition` ... The engine's own
    // physics names (bat.recognition, pit.deception, pit.soft, pit.aim, pit.q) stay: they are hook names, not rating keys.
    const bad = [];
    for (const f of files) {
      const src = fs.readFileSync(f, 'utf8');
      src.split('\n').forEach((line, i) => {
        const code = line.replace(/\/\/.*$/, '');
        for (const k of RETIRED) {
          // Accessor forms only (ratings.k, arsenal[t].k, tendencies.k, ratings['k']): the engine's hook names in tune.js and ball.js's
          // 'contact' event are not rating keys, and the Library's old pages (reference.js) are R2.0d's to remove.
          const re = new RegExp("\\b(ratings|tendencies|rt|arsenal\\[[^\\]]*\\]|arsenal\\.\\w+)\\.(" + k + ")\\b|\\b(ratings|tendencies|rt)\\['" + k + "'\\]");
          if (re.test(code)) bad.push(path.relative(process.cwd(), f) + ':' + (i + 1) + ' ' + k + ': ' + line.trim().slice(0, 100));
        }
      });
    }
    assert.deepStrictEqual(bad, [], 'old keys in js/');
    // R2.2s (plan check item 3): one hitting list. No js/ file but ratings.js spells it out, so a later rating can't miss a copy.
    const lists = [];
    for (const f of files) {
      if (path.basename(f) === 'ratings.js') continue;
      fs.readFileSync(f, 'utf8').split('\n').forEach((line, i) => { if (/'launch',\s*'rawPower'/.test(line.replace(/\/\/.*$/, ''))) lists.push(path.relative(process.cwd(), f) + ':' + (i + 1)); });
    }
    assert.deepStrictEqual(lists, [], 'a copy of the hitting list outside ratings.js (read B3.ratings.HIT)');
    // Generated players: exactly the contract's keys, and the pinned hooks neutral for every pitcher.
    const B3 = loadCore();
    const rng = B3.rng.create('contract guard'), ctx = B3.players.context();
    const squads = [];
    for (let i = 0; i < 6; i++) squads.push(B3.players.squad(rng, ctx));
    const all = [].concat(...squads.map((s) => [].concat(s.regulars, s.bench, s.starters, s.relievers, s.reserves)));
    let nP = 0, nH = 0;
    for (const p of all) {
      const pit = !!p.pitches;
      const rk = Object.keys(p.ratings).sort(), tk = Object.keys(p.tendencies).sort();
      const wantR = Object.keys(CONTRACT).filter((k) => CONTRACT[k].kind === 'rating' && (CONTRACT[k].of === (pit ? 'pitcher' : 'hitter') || (!pit && CONTRACT[k].of === 'any'))).sort();
      const wantT = Object.keys(CONTRACT).filter((k) => CONTRACT[k].kind === 'tendency' && CONTRACT[k].of === (pit ? 'pitcher' : 'hitter')).sort();
      // Catchers only (R2.3k2a adds Game Calling beside Framing): a catcher carries both, anyone else neither.
      const CATCHER_ONLY = ['framing', 'gameCalling'];
      assert.deepStrictEqual(rk.filter((k) => CATCHER_ONLY.indexOf(k) < 0), wantR.filter((k) => CATCHER_ONLY.indexOf(k) < 0), p.id + ' rating keys');
      for (const k of CATCHER_ONLY) assert.strictEqual(k in p.ratings, p.pos === 'C', p.id + ' (' + p.pos + ') ' + k);
      assert.deepStrictEqual(tk, wantT, p.id + ' tendency keys');
      for (const k in p.ratings) assert.ok(Number.isInteger(p.ratings[k]) && p.ratings[k] >= 1 && p.ratings[k] <= 99, p.id + ' ' + k + ' ' + p.ratings[k]);
      for (const k in p.tendencies) assert.ok(p.tendencies[k] >= 1 && p.tendencies[k] <= 99, p.id + ' ' + k);
      if (pit) {
        nP++;
        for (const ty of p.pitches) assert.deepStrictEqual(Object.keys(p.arsenal[ty]).sort(), ['gap', 'mastery', 'shape'].filter((k) => k in p.arsenal[ty]).sort(), p.id + ' ' + ty + ' keys');
        for (const ty of p.pitches) assert.ok('mastery' in p.arsenal[ty], p.id + ' ' + ty + ' mastery');
        const hk = B3.ratings.inputs(p).pit;
        for (const h in NEUTRAL_PIT) assert.strictEqual(hk[h], NEUTRAL_PIT[h], p.id + ' pit.' + h);
      } else nH++;
    }
    assert.ok(nP > 40 && nH > 60, 'enough players: ' + nP + ' pitchers, ' + nH + ' others');
    // Every pitcher with any ratings at all, down the range, has the same neutral hooks.
    for (const v of [1, 30, 50, 70, 99]) {
      const hk = B3.ratings.inputs(pitcher({ velocity: v, command: v, stamina: v, spin: v, extension: v }, { tendencies: { armSlot: v, zoneIntent: v } })).pit;
      for (const h in NEUTRAL_PIT) assert.strictEqual(hk[h], NEUTRAL_PIT[h], 'pit.' + h + ' at ' + v);
    }
  });

  t.test('Range and Arm are graded against the position; defense and running share their own cap', () => {
    const B3 = loadCore();
    // The fielders the ball sees: a shortstop and a right fielder with Range 60 and Arm 60 against 50s.
    const play = (rt) => {
      const t = average('AWY', 'A'), h = average('HOM', 'H');
      for (const id of ['HOM-SS', 'HOM-RF']) Object.assign(h.players[id].ratings, rt);
      const g = B3.game.create({ type: 'regular', away: t, home: h, rng: B3.rng.create('def') });
      return { ss: g.teams[1].inp['HOM-SS'].fld, rf: g.teams[1].inp['HOM-RF'].fld };
    };
    const a = play({}), b = play({ range: 60, arm: 60 });
    assert.strictEqual(a.ss.first, 1);
    assert.strictEqual(a.ss.armPlus, 0);
    near(b.ss.first, Math.pow(B3.tune.RATE.fld.first[2], B3.ratings.steps('range', 60)), 1e-12, 'a quicker first step');
    near(b.rf.armPlus, B3.tune.RATE.fld.armPlus[2] * B3.ratings.steps('arm', 60), 1e-12, 'more arm');
    assert.strictEqual(b.ss.react, null, 'the first step itself stays the position\'s');
    // The cap: the defense-and-running group is separate from hitting.
    const e = B3.ratings.effective(hitter({ barrel: 85, range: 85, speed: 85 }));
    near(e.barrel, 90, 1e-9, 'hitting keeps its full extra');
    near(e.range + e.speed, 85 + 5 + 85 + 2.5, 1e-9, 'Range and Speed share a group');
  });

  t.test('the hidden timing draw (R2.2c): from his id, independent of his ratings and of each other, sized by TIMING.lean and cons', () => {
    const B3 = loadCore(), T = B3.tune.TIMING;
    // No id: no lean, consistency 1 (the placeholder).
    const none = B3.ratings.inputs({ bats: 'R', ratings: { barrel: 70 } }).bat;
    assert.strictEqual(none.timingLean, 0); assert.strictEqual(none.timingCons, 1);
    // The same id gives the same draws whatever his ratings; they are TIMING's sizes x his z's.
    const a = B3.ratings.inputs(hitter()).bat, b = B3.ratings.inputs(hitter({ barrel: 20, launch: 90, rawPower: 80, vision: 30, discipline: 70 })).bat;
    assert.strictEqual(a.timingLean, b.timingLean); assert.strictEqual(a.timingCons, b.timingCons);
    const z = B3.ratings.timingOf({ id: 'H' });
    near(a.timingLean, T.lean * z.l, 1e-12, 'lean'); near(a.timingCons, Math.exp(T.cons * z.c), 1e-12, 'consistency');
    // Across many ids: z's about N(0, 1), uncorrelated with each other.
    const L = [], C = [];
    for (let i = 0; i < 4000; i++) { const d = B3.ratings.timingOf({ id: 'p' + i }); L.push(d.l); C.push(d.c); }
    const mean = (x) => x.reduce((t, v) => t + v, 0) / x.length, sd = (x) => Math.sqrt(mean(x.map((v) => (v - mean(x)) ** 2)));
    const r = mean(L.map((v, i) => (v - mean(L)) * (C[i] - mean(C)))) / (sd(L) * sd(C));
    near(mean(L), 0, 0.06, 'lean mean'); near(sd(L), 1, 0.06, 'lean sd'); near(mean(C), 0, 0.06, 'consistency mean'); near(sd(C), 1, 0.06, 'consistency sd');
    near(r, 0, 0.06, 'lean x consistency r');
  });

  t.test('the release and spot offsets per type (R2.3k4d): from his id, the same whatever his ratings, drawn once and kept', () => {
    const B3 = loadCore();
    const a = B3.ratings.inputs(pitcher()).pit.place, b = B3.ratings.inputs(pitcher({ command: 80, stamina: 30 })).pit.place;
    for (const t of ['FF', 'SL', 'CH', 'CU']) {
      assert.deepStrictEqual(Object.keys(a[t]).sort(), ['rx', 'rz', 'sx', 'sz'], t + ' keys');
      assert.strictEqual(a[t], b[t], t + ' kept: the same object on the second build');
      for (const k of ['rx', 'rz', 'sx', 'sz']) assert.ok(Number.isFinite(a[t][k]) && a[t][k] !== 0, t + ' ' + k + ' drawn');
    }
    assert.notDeepStrictEqual(a.SL, a.CH, 'each type its own draw');
    assert.notDeepStrictEqual(a.SL, B3.ratings.inputs(pitcher({}, { id: 'Q' })).pit.place.SL, 'each pitcher his own draw');
    const none = B3.ratings.inputs(pitcher({}, { id: undefined })).pit.place;
    for (const t of ['FF', 'SL']) assert.deepStrictEqual(Object.assign({}, none[t]), { rx: 0, rz: 0, sx: 0, sz: 0 }, t + ' no id: zeros');
    // a fresh load draws the same values (a pure function of the id)
    assert.deepStrictEqual(Object.assign({}, loadCore().ratings.inputs(pitcher()).pit.place.SL), Object.assign({}, a.SL), 'same id, same values');
  });

  t.test('the steep curve past 75 (85 before the 50 anchor), and the capped combination bonus', () => {
    const B3 = loadCore();
    assert.strictEqual(B3.ratings.curve(30), 30);
    assert.strictEqual(B3.ratings.curve(75), 75);
    near(B3.ratings.curve(80), 81.25, 1e-9, '80');
    near(B3.ratings.curve(89), 98.8, 1e-9, '89');
    near(B3.ratings.curve(99), 99 + 0.05 * 24 * 24, 1e-9, '99');
    // Per point, the top is steeper than the middle.
    assert.ok(B3.ratings.curve(89) - B3.ratings.curve(79) > 1.5 * (B3.ratings.curve(60) - B3.ratings.curve(50)));
    // One elite rating gets its full extra; a second gets half; many together stop at the cap.
    const one = B3.ratings.effective(hitter({ barrel: 85 }));
    near(one.barrel, 90, 1e-9, 'one 85');
    const two = B3.ratings.effective(hitter({ barrel: 85, rawPower: 80 }));
    near(two.barrel, 90, 1e-9, 'the best of two');
    near(two.rawPower, 80 + 0.5 * 1.25, 1e-9, 'the second of two');
    const all = B3.ratings.effective(hitter({ contact: 99, barrel: 99, launch: 99, rawPower: 99, vision: 99, discipline: 99 }));
    // R2.2s: Contact and Barrel share one entry in the cap (B3.ratings.JOINT), so they count once, by their worth's shares.
    const J = B3.ratings.JOINT, extra = B3.ratings.HIT.reduce((s, k) => s + (J[k] === undefined ? 1 : J[k]) * (all[k] - 99), 0);
    near(extra, B3.tune.RATE.top.cap, 1e-9, 'the cap');
    // R2.2s, the bridge: with Contact = Barrel the pair plays exactly as one Barrel did (R2.2c's numbers above: best full, second half).
    const eq = B3.ratings.effective(hitter({ contact: 85, barrel: 85, rawPower: 80 }));
    near(eq.contact, 90, 1e-9, 'Contact = Barrel 85'); near(eq.barrel, 90, 1e-9, 'Barrel 85'); near(eq.rawPower, 80 + 0.5 * 1.25, 1e-9, 'the second of two, as before');
    const eq2 = B3.ratings.effective(hitter({ contact: 80, barrel: 80, rawPower: 85 }));
    near(eq2.rawPower, 90, 1e-9, 'Raw Power the best'); near(eq2.barrel, 80 + 0.5 * 1.25, 1e-9, 'the pair at half'); assert.strictEqual(eq2.contact, eq2.barrel);
    near(all.contact, 99 + 4, 1e-9, 'all 99: the pair takes the best\'s share'); near(all.launch, 99 + 2, 1e-9, 'all 99: each other half');
    // Hitting and pitching are separate groups; each pitch's Mastery shares the pitching group.
    const p = B3.ratings.effective(pitcher({ command: 85 }, { arsenal: { SL: { mastery: 85 } } }));
    near(p.command + p.mastery.SL, 85 + 5 + 85 + 2.5, 1e-9, 'command and the slider share a group');
    // The inert keys (R2.0b) are outside every group: a Spin of 99 takes nothing from Command's extra.
    near(B3.ratings.effective(pitcher({ command: 85, spin: 99, extension: 99 })).command, 90, 1e-9, 'the inert keys stay out of the cap');
    // Stamina is outside the cap, and its curve starts at 75 as the others' (85 on its own scale before R2.0b).
    near(B3.ratings.effective(pitcher({ velocity: 85, stamina: 85 })).stamina, 90, 1e-9, 'Stamina is outside the cap');
    near(B3.ratings.effective(pitcher({ stamina: 75 })).stamina, 75, 1e-12, 'Stamina\'s curve starts at 75');
  });

  // (The pair synergies' test, Session 26, went with the pairs in R2.0b: retired, owner's choice, spec 6.2. R2.0c's contract
  // guards that no pair is left.)

  t.test('Stamina sets the pitches before fatigue, one scale for every role', () => {
    const B3 = loadCore();
    near(B3.ratings.stamina(50), B3.tune.STAMINA.SP, 1e-9, 'a 50 is the placeholder starter (60 on its own scale before R2.0b)');
    // Session 16: relievers sit at about 10-20 on the scale (from 20 up it follows real starters' pitches per start).
    near(B3.ratings.stamina(STAMINA.other), B3.tune.STAMINA.other, 1e-9, 'the test teams\' reliever Stamina is the placeholder reliever');
    near(B3.ratings.stamina(STAMINA.LR), B3.tune.STAMINA.LR, 1e-9, 'and the long man\'s');
    assert.ok(STAMINA.other > 10 && STAMINA.LR < 20, 'relievers between 10 and 20');
    let last = 0;
    for (let r = 10; r <= 100; r += 2.5) { const s = B3.ratings.stamina(r); assert.ok(s > last, 'rises at ' + r); last = s; }
    near(B3.ratings.stamina(1), B3.ratings.stamina(10), 1e-12, 'flat below 10 (R2.0b, a placeholder)');
    const sp = B3.ratings.inputs(pitcher({ stamina: 30 })), rp = B3.ratings.inputs(pitcher({ stamina: 30 }, { role: 'MR' }));
    assert.strictEqual(sp.pit.stamina, rp.pit.stamina, 'the role does not matter once there is a rating');
    assert.strictEqual(B3.ratings.inputs(pitcher({}, { role: 'MR' })).pit.stamina, B3.tune.STAMINA.other, 'no rating: the role placeholder');
  });

  t.test('the arsenal: Mastery adds inches against the norm, shapes add drop, the put-away pitch is the best Mastery', () => {
    const B3 = loadCore();
    const p = B3.ratings.inputs(pitcher({}, { arsenal: { FF: { mastery: 40, shape: -0.5 }, SL: { mastery: 70 }, CH: { mastery: 60, shape: 1 } } }));
    // R2.1c: Mastery's steps x the type's inches a step (B3.tune.MOVE), and the hooks' move at the old grade's size (Session 30:
    // each type's own step, its old gradeStep, 1 for the four-seamer).
    const qs = (r, t) => B3.ratings.steps('mastery', r) * B3.tune.moveType(t).step;
    near(p.pit.q.FF, qs(40, 'FF'), 1e-12, 'FF mastery');
    near(p.pit.q.SL, qs(70, 'SL'), 1e-12, 'SL mastery');
    near(B3.tune.moveOf('SL', p.pit.q.SL), 1 + 0.12 * 0.957 * B3.ratings.steps('mastery', 70), 1e-12, 'the slider\'s move is its old grade');
    near(B3.ratings.masterySteps('CH', p.pit.q.CH), B3.ratings.steps('mastery', 60), 1e-12, 'masterySteps turns inches back into the table\'s steps');
    assert.strictEqual(p.pit.q.CU, 0, 'a pitch with no Mastery is at its type\'s norm');
    // Spin adds its part on the types where it takes the pitch from the fastball; a cutter's and splitter's are 0.
    const sp = B3.ratings.inputs(pitcher({ spin: 74.4 }, { pitches: ['FF', 'FC', 'SL', 'CU', 'FS'] })).pit;
    near(sp.spin, 2, 1e-12, 'Spin as a z');
    for (const t of ['FF', 'SL', 'CU']) { near(sp.q[t], 2 * B3.tune.moveType(t).spinQ, 1e-12, t + ' Spin'); assert.ok(sp.q[t] > 0, t); }
    for (const t of ['FC', 'FS']) assert.strictEqual(sp.q[t], 0, t + ': Spin plays as nothing');
    assert.strictEqual(p.pit.shapes.FF, -0.5 * B3.tune.RATE.shape);
    assert.strictEqual(p.pit.shapes.CH, B3.tune.RATE.shape);
    assert.strictEqual(p.pit.putAway, 'SL');
    assert.ok(B3.tune.moveOf('CU', B3.ratings.inputs(pitcher({}, { arsenal: { CU: { mastery: 1 } } })).pit.q.CU) >= B3.tune.MOVE.min);
    // A tie goes to the type that misses the most bats.
    assert.strictEqual(B3.ratings.inputs(pitcher()).pit.putAway, 'SL');
    assert.strictEqual(B3.ratings.inputs(pitcher({}, { pitches: ['FF', 'SI', 'CH'] })).pit.putAway, 'CH');
    assert.strictEqual(B3.ratings.inputs(pitcher({}, { pitches: ['FF', 'CU'], arsenal: { FF: { mastery: 65 } } })).pit.putAway, 'FF');
  });

  t.test('tendencies map to the hooks; bad ratings, Mastery, shapes and tendencies are refused', () => {
    const B3 = loadCore();
    // R2.0b: the tendencies are 1-99; R2.2e reads them continuously, in SDs of the draw from 50 (RATE.tend.sd 12.2).
    const agg = (v) => B3.ratings.inputs(hitter({}, { tendencies: { aggressiveness: v } })).bat.aggressiveness;
    [1, 41, 50, 59, 99].forEach((v) => near(agg(v), (v - 50) / 12.2, 1e-12, 'Aggressiveness ' + v));
    // Swing path (owner's choice, Session 11): Ground-ball below 0, Level 0, Lift above.
    near(B3.ratings.inputs(hitter({}, { tendencies: { swingPath: 70 } })).bat.swingPath, 20 / 12.2, 1e-12, 'Lift 70');
    near(B3.ratings.inputs(hitter({}, { tendencies: { swingPath: 30 } })).bat.swingPath, -20 / 12.2, 1e-12, 'Ground-ball 30');
    assert.strictEqual(B3.ratings.inputs(hitter({})).bat.swingPath, 0);
    // The words (tools only): the old buckets, 41 or under -1, 59 or over 1.
    assert.deepStrictEqual([1, 41, 42, 50, 58, 59, 99].map(B3.ratings.bucket), [-1, -1, 0, 0, 0, 1, 1]);
    // Zone Intent (R2.3m) sets the CPU's aim, continuously: (v - 50) / 50 x RATE.zoneK, 0 at 50, and nothing else. Arm Slot sets the
    // release (R2.1b): low is sidearm, a lower and wider release.
    const pa = B3.ratings.inputs(pitcher({}, { tendencies: { zoneIntent: 90 } })), pb = B3.ratings.inputs(pitcher({}));
    near(pa.pit.aim, 40 / 50 * B3.tune.RATE.zoneK, 1e-12, 'Zone Intent 90');
    near(B3.ratings.inputs(pitcher({}, { tendencies: { zoneIntent: 20 } })).pit.aim, -30 / 50 * B3.tune.RATE.zoneK, 1e-12, 'Zone Intent 20');
    assert.strictEqual(pb.pit.aim, 0, 'Zone Intent 50 aims as Balanced');
    pa.pit.aim = 0;
    assert.strictEqual(JSON.stringify(pa), JSON.stringify(pb), 'Zone Intent moves only pit.aim');
    const side = B3.ratings.inputs(pitcher({}, { tendencies: { armSlot: 10 } })).pit, over = B3.ratings.inputs(pitcher({}, { tendencies: { armSlot: 90 } })).pit;
    assert.ok(side.armAngle < 20 && over.armAngle > 55 && side.relZ < pb.pit.relZ && side.relX > pb.pit.relX, 'Arm Slot 10 is sidearm: ' + side.armAngle);
    assert.throws(() => B3.ratings.inputs(hitter({}, { tendencies: { swingPath: 'Lift' } })), /swingPath must be a number from 1 to 99/);
    assert.throws(() => B3.ratings.inputs(pitcher({}, { tendencies: { zoneIntent: 0 } })), /zoneIntent/);
    assert.throws(() => B3.ratings.inputs(hitter({ barrel: 100 })), /barrel must be a number from 1 to 99/);
    assert.throws(() => B3.ratings.inputs(hitter({ barrel: '70' })), /barrel/);
    assert.throws(() => B3.ratings.inputs(pitcher({ spin: 120 })), /spin/);
    assert.throws(() => B3.ratings.inputs(pitcher({}, { arsenal: { SL: { mastery: 0 } } })), /SL mastery/);
    assert.throws(() => B3.ratings.inputs(pitcher({}, { arsenal: { SL: { shape: 2 } } })), /SL shape/);
    // player.sim still overrides a rating.
    assert.strictEqual(B3.ratings.inputs(hitter({ barrel: 90 }, { sim: { bat: { contactSd: 2.2 } } })).bat.contactSd, 2.2);
  });

  t.test('Bat Control (R2.2f): the display rollup of Contact, Barrel and Launch: not stored, no hook, on the player page after Launch', () => {
    const B3 = loadCore(), bc = B3.ratings.batControl, W = B3.tune.RATE.batControl;
    // The weights: MLB's value per +10 (spec 2): Barrel the most, then Contact, then Launch; they sum to 1.
    near(W.contact + W.barrel + W.launch, 1, 1e-9, 'the weights sum to 1');
    assert.ok(W.barrel > W.contact && W.contact > W.launch, 'Barrel > Contact > Launch');
    assert.strictEqual(bc(hitter({})), 50, 'all average: 50');
    assert.strictEqual(bc(hitter({ contact: 70, barrel: 60, launch: 40 })), Math.round(0.24 * 70 + 0.61 * 60 + 0.15 * 40));
    assert.strictEqual(bc(hitter({ contact: 99, barrel: 99, launch: 99 })), 99);
    assert.strictEqual(bc(hitter({ contact: 1, barrel: 1, launch: 1 })), 1);
    // Only its three ratings move it.
    for (const k of ['contact', 'barrel', 'launch']) assert.ok(bc(hitter({ [k]: 70 })) > 50, k + ' raises it');
    for (const k of ['rawPower', 'vision', 'discipline', 'speed']) assert.strictEqual(bc(hitter({ [k]: 90 })), 50, k + ' does not');
    // Not a stored key: refused as a rating, and no generated player carries it.
    assert.ok(B3.ratings.ALL.indexOf('batControl') < 0);
    assert.throws(() => B3.ratings.inputs(hitter({ batControl: 60 })), /batControl/);
    // The player page: right after Launch, marked as a rollup, its value the rollup's.
    const L = B3.league.create(3), S = B3.season.create(L, { user: 'NYB' });
    const h = L.teams[0].org.regulars[0], P = B3.library.player(L, S, h.id);
    assert.ok(!('batControl' in h.ratings), 'not stored');
    const hit = P.groups.find((g) => g.name === 'hitting').ratings, i = hit.findIndex((r) => r.k === 'batControl');
    assert.ok(i > 0 && hit[i - 1].k === 'launch', 'after Launch');
    assert.deepStrictEqual([hit[i].value, hit[i].ref, hit[i].rollup], [bc(h), 'ratings/batcontrol', true]);
    assert.ok(L.teams.some((t) => t.org.regulars.some((q) => bc(q) !== 50)), 'generated hitters spread around 50');
    assert.ok(B3.reference.get ? !!B3.reference.get('ratings/batcontrol') : true, 'its Library page');
    assert.ok(B3.library.REFS().indexOf('ratings/batcontrol') >= 0);
  });

  t.test('games use the ratings: rated teams play, and their inputs come from their ratings', () => {
    const B3 = loadCore();
    const rng = B3.rng.create('rated teams');
    const away = rated('AWY', 'Away', rng), home = rated('HOM', 'Home', rng);
    const g = B3.game.create({ type: 'regular', away: away, home: home, rng: B3.rng.create('game') });
    for (const id of ['AWY-CF', 'HOM-SP', 'HOM-CL']) {
      assert.deepStrictEqual(g.teams[id[0] === 'A' ? 0 : 1].inp[id], B3.ratings.inputs((id[0] === 'A' ? away : home).players[id]), id);
    }
    assert.ok(g.teams[1].inp['HOM-SP'].pit.stamina > g.teams[1].inp['HOM-CL'].pit.stamina, 'starters last longer');
    B3.game.play(g);
    assert.ok(g.over && g.result.reason);
    assert.throws(() => B3.game.create({ type: 'regular', away: Object.assign(average('AWY', 'A'), {}), home: (() => { const h = average('HOM', 'H'); h.players['HOM-C'].ratings.barrel = 120; return h; })(), rng: B3.rng.create('x') }), /HOM-C barrel/);
  });
};
