// Pitches, the two-error swing and contact (M1 step 1.2, task 6). Each rating hook moves its own
// numbers the right way. The functions are called directly on a game waiting at its first pitch.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

const N = 3000;
const avg = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const sd = (xs) => { const m = avg(xs); return Math.sqrt(avg(xs.map((x) => (x - m) * (x - m)))); };
const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, (msg || '') + ': ' + a.toFixed(3) + ' is not within ' + tol + ' of ' + b);

// A game at its first pitch: the away leadoff man (AWY-CF) bats against the home starter (HOM-SP).
// opts: { bat, pit, fld } hook overrides for the batter, pitcher and catcher; bats/throws for hands.
function setup(opts, seed) {
  opts = opts || {};
  const B3 = loadCore();
  const t = pair();
  const b = t.away.players['AWY-CF'], p = t.home.players['HOM-SP'], c = t.home.players['HOM-C'];
  if (opts.bats) b.bats = opts.bats;
  if (opts.throws) p.throws = opts.throws;
  if (opts.bat) b.sim = { bat: opts.bat };
  // R2.1f: each throw's break scatter off unless a test asks for it (tools/tests/scatter.test.js checks it), so these tests see one mechanism.
  p.sim = { pit: Object.assign({ scat: {} }, opts.pit || {}) };
  if (opts.fld) c.sim = { fld: opts.fld };
  const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create(seed || 'pitch test') }));
  return { B3, g };
}

// Throws n pitches at a target and resolves each with a swing (timing ms, or 'cpu') or a take (null).
function trial(env, target, timing, n) {
  const { B3, g } = env;
  const out = [];
  for (let i = 0; i < (n || N); i++) {
    const p = B3.pitch.throw(g, target);
    const tm = timing === 'cpu' ? B3.pitch.cpuTiming(g, p) : timing;
    const r = B3.pitch.resolve(g, p, tm === null ? { swing: false } : { swing: true, timing: tm });
    out.push({ p, r, tm });
  }
  return out;
}
const rate = (rows, f) => rows.filter(f).length / rows.length;
const inPlay = (rows) => rows.filter((x) => x.r.contact);
const MID = { type: 'FF', x: 0, z: 2.55 };
// R2.1c: a pitch's inches against its type's norm that play as the old grade g (B3.tune.moveOf's unit).
const qFor = (type, g) => (g - 1) * loadCore().tune.moveType(type).unit; // (with resid {}: R2.1d's hooks read his own draws too)

// A hand-made pitch from HOM-SP (a right-hander). Since state.md 513 a swing also reads the pitch's movement (SWING.near), so one made
// by hand carries its type's usual.
const made = (B3, type, o) => Object.assign({ type: type, speed: B3.tune.PIT.velo * B3.data.PITCH[type].v, vz: B3.data.PITCH[type].vz, hx: B3.data.PITCH[type].hx, x: 0, z: 2.5, move: 1 }, o);

module.exports = function (t) {
  t.test('pitch speed and movement by type; a left-hander mirrors the break', () => {
    const env = setup();
    const speed = {};
    for (const type of ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS']) {
      const rows = trial(env, { type, x: 0, z: 2.5 }, null, 400);
      speed[type] = avg(rows.map((x) => x.p.speed));
      assert.ok(rows.every((x) => Number.isInteger(x.p.ms) && x.p.ms > 300 && x.p.ms < 600), type + ' flight time');
    }
    near(speed.FF, 93.5, 0.2, 'four-seam speed');
    assert.ok(speed.FF > speed.SI && speed.SI > speed.FC && speed.FC > speed.FS && speed.FC > speed.CH && Math.min(speed.FS, speed.CH) > speed.CU, JSON.stringify(speed));
    near(speed.FF - speed.CH, 8.1, 0.2, 'the change-up comes in its own gap under his fastball (Session 34)');
    near(env.B3.pitch.flightMs(93.5), 404, 6, 'flight of a 93.5 mph pitch');
    // (Each a game's first pitch: R2.1c's break follows the pitch's speed, so both are thrown at the same draws.)
    const first = (o) => { const e = setup(o); return e.B3.pitch.throw(e.g, { type: 'SL', x: 0, z: 2.5 }); };
    const right = first(), left = first({ throws: 'L' });
    assert.ok(right.hx > 0 && left.hx < 0 && Math.abs(right.hx + left.hx) < 1e-9, 'a slider breaks to the glove side');
  });

  t.test('a change-up\'s speed gap (Session 34): it comes in that many mph under his fastball, and a bigger gap is missed more', () => {
    const whiff = (gap) => {
      const env = setup({ pit: { gaps: { CH: gap } } });
      const rows = trial(env, { type: 'CH', x: 0.2, z: 2.3 }, 'cpu', 120000); // 6,000 left luck of .007 on a gap of .034 (520)
      return { speed: avg(rows.map((x) => x.p.speed)), whiff: rate(rows, (x) => x.r.r === 'S') };
    };
    const small = whiff(5), big = whiff(11);
    near(small.speed - big.speed, 6, 0.15, 'the gap sets its speed');
    assert.ok(big.whiff > small.whiff + 0.03, 'whiffs ' + small.whiff + ' -> ' + big.whiff);
  });

  t.test('MLB\'s speeds (state.md 552: MOVE.share, lean, gap, PITCH.speedSdOf): each lever does its own job, and off nothing changes', () => {
    const usual = (f, o, type) => { const env = setup(o || {}); f(env.B3.tune); return trial(env, { type: type, x: 0, z: 2.5 }, null, 6000).map((x) => x.p.speed); };
    const off = (T) => { T.MOVE.share = null; T.MOVE.lean = 0; T.MOVE.gap = null; T.PITCH.speedSdOf = null; };
    const own = (z) => ({ pit: { resid: { FC: { v: 0, h: 0, s: 0, spd: z, e: 0, u: 0 } } } });
    const T = loadCore().tune, sd0 = T.MOVE.speedSd;
    // His step: the kind's share of his fastball, and his own draw stretched to the slow side.
    const on = (T) => { off(T); T.MOVE.share = { FC: 0.96 }; T.MOVE.speedSd = Object.assign({}, sd0, { FC: 2 }); T.MOVE.lean = 0.2; };
    const ff = T.PIT.velo, slow = avg(usual(on, own(-2), 'FC')) - 0.96 * ff, mid = avg(usual(on, own(0), 'FC')) - 0.96 * ff, fast = avg(usual(on, own(2), 'FC')) - 0.96 * ff;
    assert.ok(slow < -4.3 && fast < 3.7 && fast > 3 && mid > 0.1 && mid < 0.3, 'leaning slow: ' + [slow, mid, fast]);
    T.MOVE.lean = 0.2;
    let m = 0, v = 0, w = 0; for (let z = -8; z <= 8; z += 0.01) { const d = Math.exp(-z * z / 2), x = T.stepZ(z); w += d; m += d * x; v += d * x * x; }
    near(m / w, 0, 1e-6, 'the lean leaves the mean'); near(Math.sqrt(v / w), 1, 1e-6, 'and the spread');
    // A change-up's drawn gap, thrown on the new line; the kinds' own scatter.
    T.MOVE.lean = 0; T.MOVE.gap = { from: [8, 2], to: [7.5, 1] }; near(T.gapOf(10), 8.5, 1e-9, 'one sd more gap'); near(T.gapOf(8), 7.5, 1e-9, 'the middle');
    const wide = (T) => { off(T); T.PITCH.speedSdOf = { SL: 1.4 }; };
    near(sd(usual(wide, null, 'SL')), 1.4, 0.06, 'the slider\'s own scatter'); near(sd(usual(wide, null, 'FF')), T.PITCH.speedSd, 0.04, 'the rest as before');
    off(T); assert.strictEqual(T.gapOf(9.3), 9.3); assert.strictEqual(T.stepZ(1.7), 1.7); assert.strictEqual(T.shareOf('FC'), loadCore().data.PITCH.FC.v); assert.strictEqual(T.speedSdOf('CU'), T.PITCH.speedSd);
  });

  t.test('Command scatters pitches around the target; his fade (Session 17) widens it, costs speed and flattens his pitches', () => {
    // state.md 532: he misses along a slanted axis, by type (4b10b, B3.pitch.missSize), no longer commandSd feet both ways.
    const missing = (pit) => {
      const env = setup({ pit }), { B3 } = env, p = env.g.teams[1].inp['HOM-SP'].pit, M = B3.tune.PITCH.miss, rows = trial(env, { type: 'FF', x: 0.4, z: 2.2 }, null, 12000);
      const xs = rows.map((x) => x.p.x - 0.4), zs = rows.map((x) => x.p.z - 2.2), th = (p.armAngle + M.axis) * Math.PI / 180;
      near(avg(xs), 0, 0.03, 'mean x'); near(avg(zs), 0, 0.03, 'mean z');
      const u = rows.map((x, i) => -xs[i] * Math.cos(th) + zs[i] * Math.sin(th)), v = rows.map((x, i) => xs[i] * Math.sin(th) + zs[i] * Math.cos(th)), size = B3.pitch.missSize(M, 'FF', p, 0, 0);
      near(sd(u), size[0], size[0] * 0.03, 'along the arm\'s axis'); near(sd(v), size[1], size[1] * 0.03, 'across it');
      assert.ok(size[0] > size[1], 'longer along it');
      return { u, v, size };
    };
    const sharp = missing({ commandSd: 0.25 }), usual = missing({ commandSd: 0.48 }), wild = missing({ commandSd: 0.6 });
    for (const i of [0, 1]) assert.ok(sharp.size[i] < usual.size[i] - 0.05 && usual.size[i] < wild.size[i] - 0.02, 'sharper Command, smaller misses: ' + [sharp.size, usual.size, wild.size]);
    // Real wildness (Session 34, the owner's choice of a heavy tail for wild pitchers) went with 4b10: MLB's tails are normal (523: .3 to .4% past three
    // spreads), so a wild pitcher misses by more every time, with no bad misses of another kind. Its random draw is still made (PITCH.wild).
    for (const x of [usual, wild]) { const f = x.u.filter((y) => Math.abs(y) > 3 * x.size[0]).length / x.u.length; assert.ok(f < 0.006, 'no heavy tail: ' + f); }
    // The curve: nothing at the first pitch, points x x^2 to his Stamina's pitches, steeper past them; one rule for every role.
    const env = setup(), B3 = env.B3, F = B3.tune.PITCH.fade, team = env.g.teams[1];
    const S = team.inp['HOM-SP'].pit.stamina;
    const at = (n, id) => { const l = { pitches: n }; return B3.pitch.fade(team.inp[id || 'HOM-SP'], l); };
    near(S, B3.tune.STAMINA.SP, 1e-9, 'the placeholder starter');
    near(at(0), 0, 1e-9, 'fresh');
    near(at(S / 2), F.points / 4, 1e-9, 'half his Stamina');
    near(at(S), F.points, 1e-9, 'at his Stamina');
    assert.ok(at(1.2 * S) - at(S) > 2 * (at(S) - at(0.8 * S)), 'steeper past his Stamina');
    const rp = team.inp['HOM-MR1'].pit.stamina;
    near(at(rp, 'HOM-MR1'), F.points, 1e-9, 'a reliever at his Stamina\'s pitches fades as a starter at his');
    assert.ok(at(30) < at(30, 'HOM-MR1'), 'at the same pitch count a low-Stamina pitcher has faded more');
    // Session 20: the fade stops at F.max, so a pitcher left in far past his Stamina still throws real pitches.
    near(at(8 * rp, 'HOM-MR1'), F.max, 1e-9, 'the fade stops at its most');
    const worn = setup();
    worn.g.teams[1].live['HOM-SP'].pitches = 10 * S;
    const w = worn.B3.pitch.throw(worn.g, { type: 'FF', x: 0, z: 2.5 });
    assert.ok(w.speed > 60 && isFinite(w.x) && isFinite(w.z), 'a worn-out pitcher still throws a pitch: ' + w.speed + ' mph');
    const fresh = trial(setup(), MID, null);
    const tired = setup();
    tired.g.teams[1].live['HOM-SP'].pitches = Math.round(1.5 * S);
    const d = tired.B3.pitch.fade(tired.g.teams[1].inp['HOM-SP'], tired.g.teams[1].live['HOM-SP']);
    const late = trial(tired, MID, null);
    assert.ok(late.every((x) => x.p.fade === d) && fresh.every((x) => x.p.fade === 0), 'the pitch carries his fade');
    near(avg(fresh.map((x) => x.p.speed)) - avg(late.map((x) => x.p.speed)), F.velo * d, 0.1, 'speed lost');
    // state.md 532: by PITCH.miss.fade a point (.003, MLB's; was fade.command, .0066), 1.05 here (was 1.12), so more pitches are asked.
    const wide = (e) => sd(trial(e, MID, null, 20000).map((x) => x.p.x)), grown = wide(tired) / wide(setup());
    assert.ok(grown > 1.02, 'he misses by more: ' + grown); near(grown, Math.exp(tired.B3.tune.PITCH.miss.fade * d), 0.03, 'scatter growth');
    tired.g.teams[1].inp['HOM-SP'].pit.resid = {}; // R2.1d: his own draws now count in the hooks; off, to see the fade alone
    const sl = tired.B3.pitch.throw(tired.g, { type: 'SL', x: 0, z: 2.5 });
    const K = tired.B3.tune.moveType('SL');
    near(sl.move, 1 - F.mastery * K.step * d / K.unit, 1e-9, 'the slider flattens (a lower move, Mastery\'s points at its type\'s step: Session 30, R2.1c)');
    near(sl.move, 1 - 0.0123 * 0.957 * d, 1e-9, 'a point of fade is still the old grade point');
  });

  t.test('familiarity (Session 17): a hitter who has faced this pitcher already reads him, times him and squares him up a little better', () => {
    const env = setup(), B3 = env.B3, g = env.g, live = g.teams[1].live['HOM-SP'];
    assert.strictEqual(Object.keys(live.seen).length, 0, 'nobody has faced him yet');
    const rec0 = B3.pitch.expect(g, Object.assign({ move: 1 }, MID)).rec;
    live.seen['AWY-CF'] = 2;
    const rec2 = B3.pitch.expect(g, Object.assign({ move: 1 }, MID)).rec;
    const Lr = B3.tune.PLATOON.recognition; // AWY-CF bats left against a right-hander: the platoon edge adds to his read
    near(1 - rec2 + Lr, (1 - rec0 + Lr) * Math.pow(B3.tune.PITCH.familiar.unread, 2 * B3.tune.PITCH.familiar.points), 1e-9, 'the share he does not pick up');
    assert.ok(rec2 > rec0, 'he reads more');
    live.seen['AWY-CF'] = 0;
    // The timing spread and the mishit's exit speed, with familiarity made large so sampling shows it.
    const F = B3.tune.PITCH.familiar;
    F.points = 10;
    const pitch = B3.pitch.throw(g, MID);
    const spread = (seen) => { live.seen['AWY-CF'] = seen; const xs = []; for (let i = 0; i < N; i++) xs.push(B3.pitch.cpuTiming(g, pitch)); return sd(xs); };
    near(spread(2) / spread(0), Math.pow(F.timingSd, 20), 0.05, 'the timing spread');
    const ev = (seen) => { live.seen['AWY-CF'] = seen; const env2 = { B3, g }; g.rng = B3.rng.create('familiar ev'); return avg(inPlay(trial(env2, MID, 0)).map((x) => x.r.contact.ev)); };
    assert.ok(ev(2) > ev(0) + 0.5, 'he squares the ball up better: ' + ev(2).toFixed(1) + ' against ' + ev(0).toFixed(1));
  });

  t.test('the platoon edge by type (R2.4b): x TYPE.side on both numbers; a type without one has the flat edge', () => {
    const read = (bats, type, side) => {
      const env = setup({ bats: bats }), Ty = env.B3.tune.TYPE[type];
      if (side !== undefined) Ty.side = side;
      const e = env.B3.pitch.expect(env.g, made(env.B3, type, { speed: 85 }));
      return { rec: e.rec, sd: e.sd };
    };
    const L = setup().B3.tune.PLATOON, S = setup().B3.tune.TYPE;
    for (const t in S) assert.strictEqual(S[t].side !== undefined, t === 'ST', t + ': only the sweeper has its own');
    const gap = (t, s) => read('L', t, s).rec - read('R', t, s).rec; // against a right-hander
    near(gap('SL'), 2 * L.recognition, 1e-9, 'the slider\'s flat edge');
    near(gap('SL', 1), gap('SL'), 1e-12, '1 is the same');
    near(gap('ST'), 2 * L.recognition * S.ST.side, 1e-9, 'the sweeper\'s');
    near(gap('ST', 0), 0, 1e-12, '0: none');
    assert.ok(read('R', 'ST').sd - read('L', 'ST').sd > read('R', 'SL').sd - read('L', 'SL').sd, 'same-handed batters miss it by more');
  });

  t.test('the game counts each batter\'s times against each pitcher', () => {
    const B3 = loadCore();
    const g = B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('seen test') }));
    for (const side of [0, 1]) {
      const team = g.teams[side];
      for (const id of team.used) {
        const pas = g.log.filter((e) => e.e === 'pa' && e.p === id);
        const seen = {};
        for (const e of pas) seen[e.b] = (seen[e.b] || 0) + 1;
        assert.strictEqual(JSON.stringify(team.live[id].seen, Object.keys(seen).sort()), JSON.stringify(seen, Object.keys(seen).sort()), id);
        assert.strictEqual(Object.keys(team.live[id].seen).length, Object.keys(seen).length, id + ' batters');
        assert.strictEqual(team.live[id].bf, pas.length, id + ' batters faced');
      }
    }
  });

  t.test('hit by pitch (Session 37): a taken pitch far inside hits the batter by MLB\'s chance; one away or swung at never does', () => {
    const env = setup({ bats: 'R' }); // a right-handed batter: inside is toward third base (x below 0)
    const H = env.B3.tune.PITCH.hbp;
    const want = (ft, z) => 1 / (1 + Math.exp(-(H.base + H.perFt * ft + (z < H.lowZ ? H.low : 0) + (z >= H.highZ ? H.high : 0))));
    const at = (x, z, n) => { const g = env.g, out = []; for (let i = 0; i < n; i++) out.push(env.B3.pitch.resolve(g, { type: 'FF', speed: 94, x: x, z: z, zone: false, ms: 400, read: true }, { swing: false }).r); return out; };
    near(rate(at(-2.4, 2.5, 4000).map((r) => ({ r })), (x) => x.r === 'H'), want(2.4, 2.5), 0.03, 'hips, 2.4 ft inside');
    near(rate(at(-2.0, 3.6, 4000).map((r) => ({ r })), (x) => x.r === 'H'), want(2.0, 3.6), 0.03, 'up and in, 2 ft inside');
    assert.ok(want(2.0, 3.6) > 3 * want(2.0, 2.5), 'up and in hits more often than at the hips');
    assert.ok(at(2.4, 2.5, 500).every((r) => r === 'B'), 'a pitch far away never hits him');
    assert.ok(at(-0.5, 2.5, 500).every((r) => r === 'B' || r === 'C'), 'a strike never hits him');
    const sw = trial(env, { type: 'FF', x: -2.2, z: 3.0 }, 0, 500);
    assert.ok(sw.every((x) => x.r.r !== 'H'), 'a swing is never a hit batter');
  });

  t.test('contact quality from Contact to Timing (Session 37): Contact sets whiffs, hardly exit speed; Timing\'s square sets exit speed', () => {
    const ev = (env) => avg(inPlay(trial(env, MID, 0, 3000)).map((x) => x.r.contact.ev));
    const whiff = (env) => rate(trial(env, MID, 0, 3000), (x) => x.r.r === 'S');
    // about Contact 70 against 45, and Timing 75 against 45 (a pitch down the middle, perfect timing)
    // (R2.2b: x 1.30 / 1.19, BAT.contactSd's new average, so they stay about Contact 70 and 45)
    const good = setup({ bat: { contactSd: 1.09 } }), poor = setup({ bat: { contactSd: 1.53 } });
    assert.ok(whiff(good) < whiff(poor) - 0.05, 'Contact still sets whiffs');
    const dContact = ev(good) - ev(poor);
    assert.ok(Math.abs(dContact) < 1.5, 'Contact hardly moves exit speed on contact: ' + dContact.toFixed(2));
    const dTiming = ev(setup({ bat: { square: 0.8 } })) - ev(setup({ bat: { square: 1.2 } }));
    assert.ok(dTiming > 3 * Math.max(1, Math.abs(dContact)), 'Timing squares him up: ' + dTiming.toFixed(2));
  });

  t.test('the umpire: strikes down the middle, balls well outside, either way at the edge; Framing moves the edge', () => {
    const call = (env, x, z) => { let c = 0; for (let i = 0; i < 2000; i++) if (env.B3.pitch.call(env.g, { type: 'FF', x, z }) === 'C') c++; return c / 2000; };
    const env = setup({ fld: { framing: 0 } });
    const edge = env.B3.data.ZONE.halfWidth;
    assert.strictEqual(call(env, 0, 2.55), 1);
    assert.strictEqual(call(env, edge + 1, 2.55), 0);
    // state.md 532: each edge now sits where MLB's umpires have it (4b10c, PITCH.callAt), .07 ft off the plate and .09 under the knees, so the coin
    // flip is there; on the zone's own edge it is a strike 73% and 79% of the time (was the coin flip).
    const A = env.B3.tune.PITCH.callAt, low = env.B3.data.ZONE.bottom;
    near(call(env, edge + A.side[0], 2.55), 0.48, 0.05, 'either way at the called edge'); near(call(env, 0, low - A.low[0]), 0.49, 0.05, '... and under the knees');
    near(call(env, edge, 2.55), 0.73, 0.05, 'a pitch on the edge');
    near(call(env, 0, low), 0.79, 0.05, 'a pitch at the knees');
    assert.ok(call(env, edge, low) < 0.35, 'off two edges at once: mostly a ball');
    // (Was 28%, Session 15's: MLB's calls at every side and height taken together. At the sides alone MLB's are later and sharper.)
    near(call(env, edge + 0.08, 2.55), 0.43, 0.05, 'a pitch an inch off is a ball more often than not');
    assert.ok(call(env, edge + 0.25, 2.55) < 0.07, 'three inches off is nearly always a ball');
    const framer = setup({ fld: { framing: 0.06 } });
    assert.ok(call(framer, edge, 2.55) > 0.62 && call(framer, edge + 0.08, 2.55) > 0.38, 'a good framer gets the edge');
    const takes = trial(env, { type: 'SL', x: 1.6, z: 1.0 }, null).map((x) => x.r.r);
    assert.ok(takes.every((r) => r === 'B' || r === 'C' || r === 'H')); // H: far inside it can hit the batter (Session 37)
  });

  // R2.4 step 4b5 (the owner's OK, Dec 24, 2026: umpires and swings by count match MLB).
  t.test('the called zone shrinks with strikes and grows with balls', () => {
    const env = setup({ fld: { framing: 0 } }), { B3, g } = env, x = B3.data.ZONE.halfWidth;
    const at = (balls, strikes) => { let c = 0; g.balls = balls; g.strikes = strikes; for (let i = 0; i < 6000; i++) if (B3.pitch.call(g, { type: 'FF', x, z: 2.55 }) === 'C') c++; g.balls = g.strikes = 0; return c / 6000; };
    const even = at(0, 0), ahead = at(0, 2), behind = at(3, 0);
    assert.ok(ahead < even - 0.15, 'on the edge, 0-2 against 0-0: ' + ahead + ' / ' + even);
    assert.ok(behind > even + 0.07, 'on the edge, 3-0 against 0-0: ' + behind + ' / ' + even);
    for (let b = 0; b < 4; b++) for (let s = 0; s < 3; s++) {
      if (b) assert.ok(B3.pitch.callEdge(x, 2.55, b, s) < B3.pitch.callEdge(x, 2.55, b - 1, s), 'a ball more, a bigger zone');
      if (s) assert.ok(B3.pitch.callEdge(x, 2.55, b, s) > B3.pitch.callEdge(x, 2.55, b, s - 1), 'a strike more, a smaller zone');
    }
  });

  t.test('round corners: just off two edges a pitch is called and swung at less than just off one, at the same distance', () => {
    const env = setup({ fld: { framing: 0 } }), { B3, g } = env, Z = B3.data.ZONE, off = 0.06;
    const side = { type: 'FF', x: Z.halfWidth + off, z: 2.55 }, corner = { type: 'FF', x: Z.halfWidth + off, z: Z.top + off };
    near(B3.data.zoneEdge(side.x, side.z), B3.data.zoneEdge(corner.x, corner.z), 1e-9, 'the same distance from the box');
    const called = (p) => { let c = 0; for (let i = 0; i < 6000; i++) if (B3.pitch.call(g, p) === 'C') c++; return c / 6000; };
    assert.ok(called(corner) < called(side) - 0.12, 'called: corner ' + called(corner) + ', side ' + called(side));
    g.balls = g.strikes = 1;
    const swung = (p) => { let c = 0; g.pitch = Object.assign({ throws: 'R', move: 1, grade: 1 }, p); for (let i = 0; i < 6000; i++) if (B3.manager.cpu.swing({ kind: 'swing', side: 0, batter: 'AWY-CF', balls: 1, strikes: 1, pitch: g.pitch }, g).swing) c++; g.pitch = null; return c / 6000; };
    const c = swung(corner), s = swung(side);
    g.balls = g.strikes = 0;
    assert.ok(c < s - 0.1, 'swung at: corner ' + c + ', side ' + s);
  });

  t.test('the *where* error: Contact sets whiffs; over the ball is a ground ball, under it a fly ball', () => {
    const good = trial(setup({ bat: { contactSd: 1.0 } }), MID, 0);
    const poor = trial(setup({ bat: { contactSd: 2.6 } }), MID, 0);
    const whiff = (rows) => rate(rows, (x) => x.r.r === 'S');
    // (Step 1.4: location matters from near the middle, so even these pitches carry a little location spread.)
    assert.ok(whiff(good) < 0.2 && whiff(poor) > 0.3 && whiff(poor) > whiff(good) + 0.15, 'whiffs ' + whiff(good) + ' / ' + whiff(poor));
    assert.ok(rate(good, (x) => x.r.r === 'X') > rate(poor, (x) => x.r.r === 'X'));
    // The bat's height against the ball sets the launch angle.
    const rows = inPlay(trial(setup(), MID, 0));
    // (Session 12: a fastball's fair core is narrower, SWING.foulPow, so its fair mishits are smaller.)
    const over = rows.filter((x) => x.r.off > 0.5), under = rows.filter((x) => x.r.off < -0.5);
    const laOver = avg(over.map((x) => x.r.contact.la)), laUnder = avg(under.map((x) => x.r.contact.la));
    assert.ok(laOver < 10 && laUnder > 25 && laUnder > laOver + 30, 'launch angle over ' + laOver + ', under ' + laUnder);
    // Pitches outside the zone are harder to hit well.
    const chase = trial(setup(), { type: 'FF', x: 0, z: 0.9 }, 0);
    assert.ok(whiff(chase) > whiff(trial(setup(), MID, 0)) + 0.15, 'chasing a low ball misses more');
  });

  t.test('misses by strikes (4b8): the shares for no and one strike at 1 change nothing; each moves only its own strikes', () => {
    // The same seed every time: what each swing gave, with these shares and this many strikes.
    // A slider: since 4b10g fastballs have three shares of their own (SWING.pass.strikes, below; state.md 532).
    const run = (strikes, shares, target, own) => {
      const env = setup({}, 'shares'), S = env.B3.tune.SWING; Object.assign(S, shares); S.slow.two = 0; env.g.strikes = strikes;
      if (own) S.pass.strikes = own;
      return JSON.stringify(trial(env, target || { type: 'SL', x: 0, z: 2.55 }, 0).map((x) => x.r)); // (as text: each run has its own sandbox)
    };
    const whiff = (text) => rate(JSON.parse(text), (r) => r.r === 'S'), one = { noStrike: 1, oneStrike: 1 };
    const plain = run(0, one);
    // At 1 a swing's *where* error is the hitter's own: the same with none and one, and as with two when that share is 1 too
    // (and two strikes don't slow the swing: SWING.slow.two, twoStrike's second number until state.md 513).
    assert.strictEqual(run(1, one), plain, 'at 1: one strike as none');
    assert.strictEqual(run(2, { noStrike: 1.5, oneStrike: 1.5, twoStrike: 1 }), plain, 'two strikes read neither share');
    assert.strictEqual(run(1, { noStrike: 1.5, oneStrike: 1 }), plain, 'one strike does not read none\'s');
    assert.strictEqual(run(0, { noStrike: 1, oneStrike: 1.5 }), plain, 'none does not read one\'s');
    assert.ok(whiff(run(0, { noStrike: 1.5 })) > whiff(plain) + 0.05 && whiff(run(1, { oneStrike: 1.5 })) > whiff(plain) + 0.05, 'a bigger share misses more');
    // A fastball reads only its own three, each only its own strikes.
    const ff = run(0, one, MID, [1, 1, 1]);
    assert.strictEqual(run(0, { noStrike: 1.5, oneStrike: 1.5, twoStrike: 1.5 }, MID, [1, 1.5, 1.5]), ff, 'fastballs, no strikes');
    assert.strictEqual(run(1, { noStrike: 1.5, oneStrike: 1.5, twoStrike: 1.5 }, MID, [1.5, 1, 1.5]), ff, 'fastballs, one strike');
    assert.strictEqual(run(2, { noStrike: 1.5, oneStrike: 1.5, twoStrike: 1.5 }, MID, [1.5, 1.5, 1]), ff, 'fastballs, two strikes');
    assert.ok(whiff(run(0, one, MID, [1.5, 1, 1])) > whiff(ff) + 0.05, 'a bigger share misses more fastballs');
  });

  t.test('the *when* error: early pulls, late goes the other way, perfect timing hits hardest, far off misses', () => {
    for (const bats of ['R', 'L']) {
      const pullSign = bats === 'R' ? -1 : 1;
      const early = inPlay(trial(setup({ bats }), MID, -25)), late = inPlay(trial(setup({ bats }), MID, 25));
      assert.ok(pullSign * avg(early.map((x) => x.r.contact.sp)) > 15, bats + ' pulls an early swing');
      assert.ok(pullSign * avg(late.map((x) => x.r.contact.sp)) < -10, bats + ' takes a late swing the other way');
    }
    const ev = (tm) => avg(inPlay(trial(setup(), MID, tm)).map((x) => x.r.contact.ev));
    // R2.3j3s (state.md 360, "Tests changed"): with the depth link on (j3b3's point), the squarest contact is a little out front, as
    // MLB's exit speed by contact depth peaks in its fourth fifth (85.0 / 88.6 / 91.1 / 93.3 / 90.9 mph), not at the when error's 0 ms.
    // So the 4 mph fall-off is read from the best of -20 / -10 / 0 ms (was from 0 ms; same 4 mph), and out front beats deep, as MLB's.
    // state.md 517 (516's SWING.along): an early swing falls off again, as it did until 513: the bat has turned past the ball and meets it
    // with its end (-40 / -20 / 0 / 20 / 40 ms: 88.5 / 95.2 / 93.8 / 85.3 / 69.8 mph; in 513 95.1 / 93.4 / 91.5 / 88.9 / 84.2). So the
    // 4 mph is asked both ways again, and far off either way still puts fewer balls in play.
    const best = Math.max(ev(-20), ev(-10), ev(0));
    assert.ok(best > ev(40) + 4 && ev(0) > ev(40) + 4, 'exit speed falls off with a late swing');
    assert.ok(best > ev(-40) + 4 && ev(0) > ev(-40) + 4, 'and with an early one');
    const inP = (tm) => rate(trial(setup(), MID, tm), (x) => !!x.r.contact);
    assert.ok(inP(-60) < inP(0) - 0.05 && inP(60) < inP(0) - 0.05, 'far off either way puts fewer in play');
    assert.ok(ev(-20) > ev(20) + 4, 'met out front harder than met deep (MLB: fourth depth fifth 93.3 against the second 88.6)');
    const env = setup();
    assert.ok(trial(env, MID, env.B3.tune.SWING.missMs + 1, 300).every((x) => x.r.r === 'S'), 'too early or late misses');
    // Timing squares it up (Session 11, owner's choice): bat.square scales the exit speed lost to a mishit, not the whiffs.
    const sq = (square, tm) => trial(setup({ bat: { square } }), MID, tm);
    const evOf = (rows) => avg(inPlay(rows).map((x) => x.r.contact.ev));
    assert.ok(evOf(sq(0.5, 30)) > evOf(sq(1.5, 30)) + 4, 'a hitter who keeps the barrel on it loses less to a late swing');
    assert.ok(evOf(sq(0.5, 0)) > evOf(sq(1.5, 0)) + 2, 'and less to an off-center hit');
    near(rate(sq(0.5, 30), (x) => x.r.r === 'S'), rate(sq(1.5, 30), (x) => x.r.r === 'S'), 1e-9, 'the same whiffs');
    // The engine's pit.soft hook (Session 19) scales the same loss from the pitcher's side; no rating reaches it from R2.0b (pinned
    // at 0.93 by the contract test, R2.1c; 0.95 from R2.0b; R2.3 replaces it), so this checks the hook itself.
    const so = (soft, tm) => trial(setup({ pit: { soft } }), MID, tm);
    assert.ok(evOf(so(0.7, 30)) > evOf(so(1.4, 30)) + 3, 'a deceptive pitcher is squared up less on a late swing');
    assert.ok(evOf(so(0.7, 0)) > evOf(so(1.4, 0)) + 1.5, 'and on an off-center hit');
    near(rate(so(0.7, 30), (x) => x.r.r === 'S'), rate(so(1.4, 30), (x) => x.r.r === 'S'), 1e-9, 'the same whiffs');
    // (R2.0b: soft's placeholder is below 1, 0.93 from R2.1c, so the hitter's side is compared against a pitcher at soft 1.)
    near(evOf(so(1.3, 0)), evOf(trial(setup({ bat: { square: 1.3 }, pit: { soft: 1 } }), MID, 0)), 1e-9, 'his soft and the hitter\'s square multiply the same loss');
  });

  t.test('Raw Power sets exit speed at a cost in accuracy; Launch sets the launch-angle band and spray', () => {
    // free: without the cost, the squared-up formula's 1.23 per mph (less the average mishit)
    const swings = (batSpeed, free) => {
      const env = setup({ bat: { batSpeed } });
      if (free) { env.B3.tune.SWING.speedCost = 0; env.B3.tune.SWING.barrelCost = 0; env.B3.tune.SWING.barrelSlip = 0; } // (barrelSlip: the price's second part since 4b10h, state.md 532)
      return trial(env, MID, 0);
    };
    const ev = (rows) => avg(inPlay(rows).map((x) => x.r.contact.ev));
    const whiff = (rows) => rate(rows, (x) => x.r.r === 'S');
    near(ev(swings(80, true)) - ev(swings(66, true)), 14 * 1.2 * 0.85, 4, 'exit speed per mph of bat speed, without the cost');
    // The cost (step 1.5, owner's choice, Session 10): a faster bat misses more and gains less exit speed per mph.
    const fast = swings(80), slow = swings(66);
    near(ev(fast) - ev(slow), 14 * 0.63, 2.5, 'exit speed per mph of bat speed, with the cost');
    assert.ok(whiff(fast) > whiff(slow) + 0.05, 'a faster bat misses more: ' + whiff(fast).toFixed(3) + ' against ' + whiff(slow).toFixed(3));
    near(whiff(swings(80, true)), whiff(swings(66, true)), 0.03, 'no cost, no extra misses');
    const tight = inPlay(trial(setup({ bat: { launchK: 12, launchSd: 4, sprayNoise: 8 } }), MID, 0));
    const loose = inPlay(trial(setup({ bat: { launchK: 30, launchSd: 12, sprayNoise: 30 } }), MID, 0));
    assert.ok(sd(tight.map((x) => x.r.contact.la)) < sd(loose.map((x) => x.r.contact.la)) - 6, 'launch-angle spread');
    // (state.md 517: looser, was 8 degrees: where along the bat the ball is met now turns it too (SWING.along.turn, to, loose), one draw spray
    // control doesn't narrow, so even the tightest hitter's balls spread 20 degrees: 20.5 against 25.8.)
    assert.ok(sd(tight.map((x) => x.r.contact.sp)) < sd(loose.map((x) => x.r.contact.sp)) - 4, 'spray spread');
  });

  // R2.4 steps 4b10d to 4b10g (state.md 527 to 529): a mistimed swing misses, a slow pitch most when the bat is early.
  t.test('mistiming (4b10): fastballs are missed most when the bat is late or far off, slow pitches nearly always when it is far ahead; a harder swing pays more', () => {
    const whiff = (type, z, tm, change) => { const env = setup({}, 'mistimed'); if (change) change(env.B3.tune.SWING); return rate(trial(env, { type, x: 0, z }, tm, 6000), (x) => x.r.r === 'S'); };
    const ff = [-60, -30, 0, 30, 60].map((tm) => whiff('FF', 2.55, tm)), sl = [-60, -30, 0, 30, 60].map((tm) => whiff('SL', 2.2, tm));
    // Rough sizes, at an average hitter's ms: 72 / 21 / 9 / 28 / 37 and 94 / 52 / 22 / 42 / 79%.
    [0.72, 0.21, 0.09, 0.28, 0.37].forEach((x, i) => near(ff[i], x, 0.06, 'fastball ' + i)); [0.94, 0.52, 0.22, 0.42, 0.79].forEach((x, i) => near(sl[i], x, 0.06, 'slider ' + i));
    assert.ok(ff[2] < ff[1] - 0.05 && ff[3] > ff[1] + 0.02, 'a fastball: on time least, 30 ms late more than 30 early: ' + ff);
    assert.ok(sl[1] > ff[1] + 0.2 && sl[0] > 0.9 && sl[1] > sl[3] + 0.04, 'a slow pitch: early costs most: ' + sl);
    // mistime.cost is what does it: at 0 a mistimed swing misses no more than a timed one.
    const free = (S) => { S.mistime.cost = [0, 0]; };
    near(whiff('SL', 2.2, -40, free), whiff('SL', 2.2, 0, free), 0.03, 'no cost, no extra misses');
    // A swing harder than his usual pays more for the same mistiming (push): the harder half of the swings against the softer half.
    const harder = (late) => {
      const env = setup({}, 'mistimed'); if (late) env.B3.tune.SWING.push.late = late;
      const rows = trial(env, MID, 30, 8000).sort((a, b) => a.r.bat - b.r.bat), miss = (r) => rate(r, (x) => x.r.r === 'S');
      return miss(rows.slice(4000)) - miss(rows.slice(0, 4000));
    };
    assert.ok(harder() > 0.1 && Math.abs(harder([0, 0])) < 0.04, 'push on fastballs: ' + [harder(), harder([0, 0])]);
  });

  t.test('Swing path (Session 11): Lift raises the launch angle and pulls more, Ground-ball the reverse; a Lift swing misses a little more', () => {
    // (R2.2b: 8,000 swings, was 3,000: at 3,000 the launch angle's gap is about +-1 degree of noise against the 2.5 asked)
    // state.md 532: each swing starts from the same draws at every Swing Path. Over 60,000 swings the pull's gaps are as before 4b10 (2.7 and 3.0 degrees,
    // was 3.0 and 2.9), but 8,000 unmatched swings carry +-.5 of luck, and gave 2.2.
    const rows = (swingPath) => {
      const env = setup({ bats: 'R', bat: { swingPath } }), out = [];
      for (let i = 0; i < 8000; i++) { env.g.rng = env.B3.rng.create('path ' + i); out.push(trial(env, MID, 0, 1)[0]); }
      return out;
    };
    // R2.2e: continuous, in SDs; +-THIRDS (1.29) is the old Lift / Ground-ball buckets' mean hitter.
    const lift = rows(1.29), level = rows(0), gb = rows(-1.29);
    const la = (r) => avg(inPlay(r).map((x) => x.r.contact.la)), pull = (r) => -avg(inPlay(r).map((x) => x.r.contact.sp));
    const whiff = (r) => rate(r, (x) => x.r.r === 'S');
    assert.ok(la(lift) > la(level) + 2.5 && la(gb) < la(level) - 2.5, 'launch angle: ' + [la(gb), la(level), la(lift)].map((x) => x.toFixed(1)).join(' / '));
    assert.ok(pull(lift) > pull(level) + 2.5 && pull(gb) < pull(level) - 2.5, 'pull: ' + [pull(gb), pull(level), pull(lift)].map((x) => x.toFixed(1)).join(' / '));
    assert.ok(whiff(lift) > whiff(gb), 'whiffs: ' + whiff(gb).toFixed(3) + ' against ' + whiff(lift).toFixed(3));
  });

  t.test('Vision: reading pitches means fewer whiffs on breaking balls', () => {
    const CU = { type: 'CU', x: 0, z: 2.4 };
    // A thrown pitch carries one read (step 1.5 task 4); without one (deleted here) it counts as his average share.
    const e = (o, read) => { const env = setup(o); const p = env.B3.pitch.throw(env.g, CU); if (read === undefined) delete p.read; else p.read = read; return env.B3.pitch.expect(env.g, p); };
    // (R2.0c: Deception's mirror assertion, pit.deception 2.5 against a read of 0.5, is deleted: the hook is pinned at 1 and
    // R2.3 brings the read against movement back. The neutral hook changes nothing:)
    near(e({ bat: { recognition: 0.5 }, pit: { deception: 1 } }).mean, e({ bat: { recognition: 0.5 } }).mean, 1e-9, 'the neutral deception hook');
    // (An average curve, his own draws off: R2.1f's re-drawn own draws flattened this pitcher's.)
    assert.ok(e({ bat: { recognition: 0.5 }, pit: { resid: {} } }).mean > e({ bat: { recognition: 0.95 }, pit: { resid: {} } }).mean + 0.5, 'an unread curve leaves the bat over the ball');
    // (state.md 513: a read pitch's mean is where the bat's own path passes, SWING.meet, no longer 0; the surprise is what unread adds.)
    const at = (read) => e({ pit: { resid: {} } }, read).mean, half = e({ pit: { resid: {} }, bat: { recognition: 0.5 } }).mean;
    assert.ok(at(false) - at(true) > 2 && half > at(true) && half < at(false), 'the whole surprise on an unread pitch, none on a read one');
    const whiff = (rec) => rate(trial(setup({ bat: { recognition: rec } }), CU, 'cpu'), (x) => x.r.r === 'S');
    assert.ok(whiff(0.4) > whiff(0.95) + 0.05, 'whiffs on curves fall with Recognition');
    // An unread change-up makes a CPU hitter early.
    const tm = (rec) => avg(trial(setup({ bat: { recognition: rec } }), { type: 'CH', x: 0, z: 2.4 }, 'cpu').map((x) => x.tm));
    assert.ok(tm(0.3) < tm(0.95) - 8 && tm(0.3) < -10, 'early on change-ups');
  });

  t.test('Velocity: faster pitches make CPU hitters late and less consistent; Contact sets where lateness starts (Session 11)', () => {
    const tm = (o) => trial(setup(o), MID, 'cpu').map((x) => x.tm);
    const slow = tm({ pit: { velo: 90 } }), fast = tm({ pit: { velo: 100 } });
    assert.ok(avg(fast) > avg(slow) + 4, 'late against 100 mph');
    assert.ok(sd(fast) > sd(slow) * 1.25, 'wider timing against 100 mph');
    near(sd(tm({ bat: { timingSd: 10 }, pit: { velo: 92 } })), 10, 1, 'Timing sets the spread');
    assert.ok(avg(tm({ bat: { timingTop: 102 }, pit: { velo: 100 } })) < avg(fast) - 4, 'a hitter with a high timingTop is not late at 100 (Timing\'s from Session 33)');
    const whiff = (velo) => rate(trial(setup({ pit: { velo } }), MID, 'cpu'), (x) => x.r.r === 'S');
    assert.ok(whiff(100) > whiff(90), 'more whiffs against velocity');
  });

  t.test('pitch movement and shapes (grades until R2.1c): more break, more whiffs; a ground-ball shape, more ground balls', () => {
    const whiff = (grade) => rate(trial(setup({ pit: { resid: {}, q: { SL: qFor('SL', grade) } } }), { type: 'SL', x: 0.3, z: 2.3 }, 'cpu'), (x) => x.r.r === 'S');
    assert.ok(whiff(1.4) > whiff(0.7) + 0.04, 'a better slider misses more bats');
    // R2.1c: the inches move the break along the slider's quality line, away from his four-seamer.
    const thrown = (q) => { const env = setup({ pit: { resid: {}, q: { SL: q } } }); return env.B3.pitch.throw(env.g, { type: 'SL', x: 0, z: 2.5 }); };
    const K = loadCore().tune.moveType('SL'), p0 = thrown(0), p2 = thrown(2);
    near(p2.vz - p0.vz, 2 * K.dv, 1e-9, 'the inches move the break: up and down');
    near(-(p2.hx - p0.hx), 2 * K.dh, 1e-9, 'the inches move the break: across (a right-hander\'s arm side is minus x)');
    const la = (shape) => avg(inPlay(trial(setup({ pit: { shapes: { FF: shape } } }), MID, 0)).map((x) => x.r.contact.la));
    assert.ok(la(4) < la(-4) - 3, 'a sinking shape lowers the launch angle');
  });

  t.test('fastballs (Session 19): a better four-seamer or sinker is harder to put the bat on, a flat one easier', () => {
    const TY = loadCore().tune.TYPE;
    // The spread against the same pitch without the effect (the grade also widens it through the bite).
    const sdAt = (type, grade, off) => {
      const env = setup({ pit: { resid: {}, q: { [type]: qFor(type, grade) } } });
      if (off) env.B3.tune.TYPE[type].moveSd = [0, 0];
      return env.B3.pitch.expect(env.g, made(env.B3, type, { move: grade, read: true, x: MID.x, z: MID.z })).sd;
    };
    for (const type of ['FF', 'SI']) {
      const k = TY[type].moveSd;
      near(sdAt(type, 1, false), sdAt(type, 1, true), 1e-12, type + ' at an average grade');
      near(sdAt(type, 1.3, false) / sdAt(type, 1.3, true), Math.pow(1.3, k[1]), 1e-9, type + ' above average');
      near(sdAt(type, 0.7, false) / sdAt(type, 0.7, true), Math.pow(0.7, k[0]), 1e-9, type + ' below average');
      assert.ok(k[1] > k[0], type + ': an elite one stands out more than a flat one falls behind');
    }
    // Session 30: an off-speed pitch below an average grade is easier to put the bat on too; above average it keeps its own grade effects.
    for (const type of ['SL', 'CU', 'CH', 'FS']) {
      const k = TY[type].moveSd;
      assert.strictEqual(k[1], 0, type + ': nothing extra above average');
      near(sdAt(type, 1.3, false), sdAt(type, 1.3, true), 1e-12, type + ' above average');
      near(sdAt(type, 0.7, false) / sdAt(type, 0.7, true), Math.pow(0.7, k[0]), 1e-9, type + ' below average');
    }
    const whiff = (grade) => rate(trial(setup({ pit: { resid: {}, q: { FF: qFor('FF', grade) } } }), MID, 'cpu'), (x) => x.r.r === 'S');
    assert.ok(whiff(1.35) > whiff(0.7) + 0.04, 'a riding four-seamer misses more bats: ' + whiff(1.35).toFixed(3) + ' against ' + whiff(0.7).toFixed(3));
  });

  t.test('a foul back or away has an exit speed (Session 33, Savant\'s squared-up count) and draws no random numbers for its speed', () => {
    const rows = trial(setup(), { type: 'FF', x: 0.7, z: 2.55 }, 0);
    const back = rows.filter((x) => x.r.r === 'F' && !x.r.contact);
    assert.ok(back.length > 100, 'enough fouls back: ' + back.length);
    assert.ok(back.every((x) => Number.isFinite(x.r.ev) && x.r.ev >= 20 && x.r.ev < 120), 'each has an exit speed');
    const fair = rows.filter((x) => x.r.contact).map((x) => x.r.contact.ev);
    assert.ok(avg(back.map((x) => x.r.ev)) < avg(fair), 'fouls back come off softer than contact that goes to the field');
    // The same pitch and swing twice from the same random state: a foul back leaves the generator where the swing's own draws do. (Two
    // until state.md 513; now two more: whether a ball met there stays in front, SWING.hit.keep, and the bat's climb; state.md 517: and where along the bat it is met.)
    const env = setup(), p = env.B3.pitch.throw(env.g, MID), st = env.g.rng.save();
    let after = null;
    for (let i = 0; i < 200 && after === null; i++) {
      env.g.rng.load(st); for (let k = 0; k < i; k++) env.g.rng.next();
      const s0 = env.g.rng.save(), r = env.B3.pitch.resolve(env.g, p, { swing: true, timing: 0 });
      if (r.r === 'F' && !r.contact) { const used = env.g.rng.save(); env.g.rng.load(s0); for (let k = 0; k < 3; k++) env.g.rng.normal(0, 1); env.g.rng.next(); env.g.rng.normal(0, 1); after = { used, own: env.g.rng.save() }; }
    }
    assert.ok(after, 'a foul back came up');
    assert.deepStrictEqual(after.used, after.own, 'a foul back uses only the swing\'s own draws (bat speed, the *where* error, the place along the bat, in front or back, the climb)');
  });

  t.test('Velocity (Session 13): a harder thrower\'s pitches are harder to put the bat on, his off-speed ones too', () => {
    const S = loadCore().tune.SWING, P = loadCore().tune.PIT;
    const sdAt = (velo, type) => { const env = setup({ pit: { velo } }); const p = env.B3.pitch.throw(env.g, { type: type, x: 0, z: 2.5 }); return env.B3.pitch.expect(env.g, p).sd; };
    for (const type of ['FF', 'SL']) near(sdAt(99, type) / sdAt(P.velo, type), Math.pow(99 / P.velo, S.veloSd), 1e-9, type + ' spread');
    // The fair core comes from the type's typical speed (foulSpeedShare 0), so with the spread held (veloSd 0 here) contact
    // is fouled back as often against a soft thrower as against a hard one.
    const fouls = (velo) => { const env = setup({ pit: { velo } }); env.B3.tune.SWING.veloSd = 0; return rate(trial(env, MID, 0).filter((x) => x.r.r !== 'S'), (x) => x.r.r === 'F' && !x.r.contact); };
    if (S.foulSpeedShare === 0) assert.ok(Math.abs(fouls(85) - fouls(99)) < 0.03, 'a pitcher\'s velocity does not move the foul share of contact');
  });

  t.test('Recognition\'s lay-off (Session 33): a read breaking ball off the plate looks farther off, a fastball or a strike does not', () => {
    const lookAt = (layOff, pitch) => { const env = setup({ bat: { layOff } }); env.g.rng = env.B3.rng.create('lay'); return env.B3.pitch.look(env.g, pitch).edge; };
    const off = { type: 'SL', x: 1.3, z: 2.5, move: 1, read: true };
    near(lookAt(0.2, off) - lookAt(0, off), 0.2, 1e-9, 'a read slider off the plate');
    assert.strictEqual(lookAt(0.2, Object.assign({}, off, { read: false })), lookAt(0, Object.assign({}, off, { read: false })), 'an unread one is not');
    assert.strictEqual(lookAt(0.2, Object.assign({}, off, { type: 'FF' })), lookAt(0, Object.assign({}, off, { type: 'FF' })), 'a fastball is not');
    assert.strictEqual(lookAt(0.2, Object.assign({}, off, { x: 0.2 })), lookAt(0, Object.assign({}, off, { x: 0.2 })), 'a strike is not');
  });

  t.test('pitch movement (Session 13, grades until R2.1c): a better pitch is harder to pick up and fools more when he misses it', () => {
    const unread = (grade) => rate(trial(setup({ pit: { resid: {}, q: { SL: qFor('SL', grade) } } }), { type: 'SL', x: 0.3, z: 2.3 }, null), (x) => !x.p.read);
    const avgShare = unread(1), P = loadCore().tune.PITCH;
    near(unread(1.4), avgShare * (1 + P.moveHide * 0.4), 0.03, 'the unread share grows with the grade');
    assert.ok(unread(0.5) < 0.035, 'a poor pitch is nearly always read'); // Session 24: the read chance tops out at 0.98, so about 0.02 (was < 0.02, a coin flip)
    // The *where* error's mean on an unread pitch, and the timing on an unread change-up (TYPE.foolTime), grow with the grade.
    const miss = (type, grade) => { const env = setup({ pit: { resid: {}, q: { [type]: qFor(type, grade) } } }); const p = env.B3.pitch.throw(env.g, { type: type, x: 0, z: 2.5 }); p.read = false; return { env, p }; };
    // (state.md 513: over what the same pitch gives him when he reads it, where his bat's path passes.)
    const mean = (grade) => { const m = miss('SL', grade), of = (read) => { m.p.read = read; return m.env.B3.pitch.expect(m.env.g, m.p).mean; }; return of(false) - of(true); };
    near(mean(1.4) / mean(1), 1 + P.moveSurprise * 0.4, 1e-9, 'an unread slider fools more');
    // Session 24 (the review): one game per grade, its random stream running on (a fresh game for each draw repeated one draw)
    const early = (type, grade) => { const env = setup({ pit: { resid: {}, q: { [type]: qFor(type, grade) } } }); return avg(Array.from({ length: 400 }, () => { const p = env.B3.pitch.throw(env.g, { type: type, x: 0, z: 2.5 }); p.read = false; return env.B3.pitch.cpuTiming(env.g, p); })); };
    assert.ok(early('CH', 1.4) < early('CH', 1) - 5, 'an unread change-up of a better grade makes him earlier');
    assert.ok(Math.abs(early('CU', 1.4) - early('CU', 1)) < 3, 'a curve\'s grade does not change his timing');
  });

  t.test('handedness: switch hitters bat opposite the pitcher; a small platoon edge', () => {
    assert.strictEqual(setup({ bats: 'S', throws: 'R' }).B3.pitch.who(setup({ bats: 'S', throws: 'R' }).g).bats, 'L');
    const s = setup({ bats: 'S', throws: 'L' });
    assert.strictEqual(s.B3.pitch.who(s.g).bats, 'R');
    const e = (bats) => { const env = setup({ bats, throws: 'R' }); return env.B3.pitch.expect(env.g, env.B3.pitch.throw(env.g, { type: 'SL', x: 0, z: 2.5 })); };
    const opp = e('L'), same = e('R');
    assert.ok(opp.rec > same.rec && opp.sd < same.sd, 'opposite hand reads better');
    assert.ok(opp.rec - same.rec < 0.1, 'the edge is small');
  });

  t.test('pitch functions change nothing in the game but its random draws', () => {
    const env = setup();
    const snap = () => JSON.stringify(Object.assign({}, env.g, { rng: null }));
    const before = snap();
    trial(env, MID, 'cpu', 500);
    trial(env, MID, null, 200);
    assert.strictEqual(snap(), before);
  });

  // It replaces R2.2s's quality offset test: that map is gone with the old contact, and SWING.hit's place does its job (state.md 510, 513).
  t.test('where the bat meets the ball (state.md 510, 513): inside the reach, the order kept, the same spread for a good and a poor Contact, no draws', () => {
    const { B3, g } = setup({}), w = B3.pitch.who(g), p = made(B3, 'FF', {}), H = B3.tune.SWING.hit, st = JSON.stringify(g.rng.save());
    const at = (off, mean, sd, reach) => B3.pitch.place(w, p, off, mean, sd, reach, 0, 1); // (0, 1: a ball met in the bat's middle, state.md 517)
    // + is the bat under the ball, so the farther over (off up), the lower the place.
    for (const [mean, sd, reach] of [[0.1, 1.2, 2.7], [-0.3, 1.6, 2.7], [2.5, 1.2, 2.7], [-6, 0.8, 3], [0, 4, 2]]) {
      let last = Infinity;
      for (let i = 0; i <= 40; i++) {
        const x = at(-reach + 2 * reach * i / 40, mean, sd, reach);
        assert.ok(x > -1 && x < 1, 'on the bat: ' + x);
        assert.ok(x <= last + 1e-9, 'keeps the order'); last = x;
      }
      assert.ok(at(-reach, mean, sd, reach) > 0.98 && at(reach, mean, sd, reach) < -0.98, 'the ends of the reach are the ends of the bat');
    }
    assert.strictEqual(JSON.stringify(g.rng.save()), st, 'no random numbers');
    // Contact decides whether he reaches the ball, not how well he meets it: the places spread alike for a tight and a wide *where* error.
    const spread = (sd0) => { const r = B3.rng.create('place'), xs = []; while (xs.length < 4000) { const o = r.normal(0, sd0); if (Math.abs(o) < 2.7) xs.push(at(o, 0, sd0, 2.7) * H.R); } return sd(xs); };
    near(spread(1), spread(1.6), 0.04, 'the same spread'); // hit.s inches, cut at the ends of the bat. (state.md 517: with the types' own middles, near.by.aim, set to 0 for this: they are larger
    // now, so the cut isn't even. What a bell cut at c of its SDs keeps is worked out, .902 now, not written in; it was .885 at 2.03.)
    const aim = B3.tune.SWING.near.by.aim, c = H.R / H.s, cut = Math.sqrt(1 - 2 * c * Math.exp(-c * c / 2) / Math.sqrt(2 * Math.PI) / (2 * B3.league.pnorm(c) - 1));
    B3.tune.SWING.near.by.aim = {}; near(spread(1), cut * H.s, 0.05, 'the spread: hit.s cut at the ends of the bat'); B3.tune.SWING.near.by.aim = aim;
    // A better Launch rating meets it tighter.
    const tight = B3.pitch.who(setup({ bat: { launchK: B3.tune.BAT.launchK * 0.8 } }).g);
    assert.ok(Math.abs(B3.pitch.place(tight, p, 1.2, 0, 1.3, 2.7, 0, 1) - at(0, 0, 1.3, 2.7)) < Math.abs(at(1.2, 0, 1.3, 2.7) - at(0, 0, 1.3, 2.7)), 'Launch tightens it');
    // At the bat's end (state.md 516, 517): farther over the ball the place falls, and the bell is wider there.
    assert.ok(B3.pitch.place(w, p, 0.5, 0, 1.3, 2.7, 0.2, 1) < at(0.5, 0, 1.3, 2.7), 'the bat over it: lower');
    assert.ok(B3.pitch.place(w, p, 1.2, 0, 1.3, 2.7, 0, 1.2) < at(1.2, 0, 1.3, 2.7) && B3.pitch.place(w, p, -1.2, 0, 1.3, 2.7, 0, 1.2) > at(-1.2, 0, 1.3, 2.7), 'wider');
  });

  t.test('R2.3c3: the carry draws: the day\'s air drawn once at the game\'s start, off the game\'s own stream; each contact draws its spin', () => {
    // The day's air: one draw a game, repeating from the seed, standard normal across seeds, and the game's own generator untouched.
    const zs = [];
    for (let i = 0; i < 400; i++) {
      const env = setup({}, 'air ' + i), again = setup({}, 'air ' + i);
      assert.strictEqual(env.g.airZ, again.g.airZ, 'the same seed, the same air');
      if (i < 5) assert.deepStrictEqual(env.g.rng.save(), env.B3.rng.create('air ' + i).save(), 'the game\'s stream not moved');
      zs.push(env.g.airZ);
    }
    near(avg(zs), 0, 0.15, 'the air draw\'s mean'); near(sd(zs), 1, 0.12, 'the air draw\'s SD');
    // Each contact carries the game's air and its own spin draw.
    const env = setup({}, 'carry'), rows = inPlay(trial(env, MID, 'cpu', 3000));
    assert.ok(rows.length > 200, rows.length + ' balls in play');
    for (const x of rows) assert.strictEqual(x.r.contact.airZ, env.g.airZ);
    const sz = rows.map((x) => x.r.contact.spinZ);
    near(avg(sz), 0, 0.12, 'the spin draw\'s mean'); near(sd(sz), 1, 0.08, 'the spin draw\'s SD');
    // Since state.md 513 every contact draws its sidespin and drag too, each its own (before, no spin spread meant no draw).
    for (const k of ['cutZ', 'dragZ']) {
      const z = rows.map((x) => x.r.contact[k]);
      near(avg(z), 0, 0.12, k + ' mean'); near(sd(z), 1, 0.08, k + ' SD');
      near(avg(z.map((v, i) => v * sz[i])), 0, 0.12, k + ' apart from the backspin');
    }
  });

  // R2.3j3a's depth link; since state.md 513 it is always on, and direction and the bat's climb read the depth themselves (SWING.dir,
  // SWING.hit), in place of the tables depthPull, depthLoss, depthDeep and depthLA. So the test's "off" half went with them.
  t.test('the depth link: every contact has its depth by the table; a late swing met deep goes the other way, lower and softer', () => {
    const all = inPlay(trial(setup({}, 'depth'), MID, 'cpu', 600)), M = loadCore().tune.SWING.depthMap;
    assert.ok(all.length > 0 && all.every((x) => Number.isFinite(x.r.contact.depth)), 'every contact has its depth');
    const at = (tm) => inPlay(trial(setup({}, 'depth'), MID, tm, 3000)).map((x) => x.r.contact), mean = (xs, k) => avg(xs.map((c) => c[k]));
    for (const i of [2, 6, 11, 16, 19]) for (const c of at(M.tm[i]).slice(0, 5)) near(c.depth, M.depth[i], 0.051, 'the depth table at ' + M.tm[i] + ' ms');
    near(at(17)[0].depth, (23.51 + 22.05) / 2, 0.051, 'and between two of its points');
    const deep = at(25), front = at(-25);
    assert.ok(mean(deep, 'pull') < mean(front, 'pull') - 30, 'deep goes the other way: pull ' + mean(deep, 'pull').toFixed(1) + ' against ' + mean(front, 'pull').toFixed(1));
    assert.ok(mean(deep, 'aa') < mean(front, 'aa') - 10, 'the bat climbs less there: ' + mean(deep, 'aa').toFixed(1) + ' against ' + mean(front, 'aa').toFixed(1));
    assert.ok(mean(deep, 'ev') < mean(front, 'ev') - 4, 'deep loses exit speed: ' + mean(deep, 'ev').toFixed(1) + ' against ' + mean(front, 'ev').toFixed(1));
  });

  t.test('Gate 1 read per pitch (centred): off without PITCH.devRead; with it a pitch that strays more than the type\'s mean is read less', () => {
    // scat: the throw's break scatter (FF's multiplier 1), or none ({}): with no scatter devRead changes nothing.
    // R2.3j3s (state.md 360, "Tests changed"): devRead ships on (0.21, j3b3's point), so dr 0 sets it off here (was: left as the default,
    // which was off), and the shipped default is pinned on: a scattered throw carries its dev.
    const run = (dr, scat) => { const e = setup({ pit: { scat: scat ? { FF: 1 } : {} } }, 'devread'); if (dr) { e.B3.tune.PITCH.devRead = dr; e.B3.tune.PITCH.devMean = { FF: 1.5 }; } else e.B3.tune.PITCH.devRead = undefined;
      return Array.from({ length: 4000 }, () => e.B3.pitch.throw(e.g, MID)); };
    { const e = setup({ pit: { scat: { FF: 1 } } }, 'devread'); assert.ok(e.B3.tune.PITCH.devRead > 0, 'on by default (shipped)');
      const ps = Array.from({ length: 200 }, () => e.B3.pitch.throw(e.g, MID)); assert.ok(ps.every((p) => Number.isFinite(p.dev)), 'every scattered throw has its dev by default'); }
    const unread = (ps) => ps.filter((p) => !p.read).length / ps.length;
    assert.strictEqual(unread(run(0.5, false)), unread(run(0, false)), 'no scatter, no change');
    for (const p of run(0, true)) assert.strictEqual(p.dev, undefined, 'no dev on the pitch while off');
    const on = run(0.5, true), mean = on.reduce((a, p) => a + p.dev, 0) / on.length;
    const far = on.filter((p) => p.dev > mean), near = on.filter((p) => p.dev <= mean);
    assert.ok(unread(far) > unread(near) + 0.03, 'a far throw is read less: ' + unread(far).toFixed(3) + ' against ' + unread(near).toFixed(3));
  });

  t.test('the same seed gives the same pitches and swings', () => {
    const a = trial(setup({}, 'same'), { type: 'CH', x: 0.2, z: 2 }, 'cpu', 300);
    const b = trial(setup({}, 'same'), { type: 'CH', x: 0.2, z: 2 }, 'cpu', 300);
    assert.strictEqual(JSON.stringify(a), JSON.stringify(b));
  });
};
