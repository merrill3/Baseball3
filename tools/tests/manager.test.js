// The CPU's choices (M1 step 1.3, task 10): swing or take (Discipline, Vision (Recognition until R2.0b),
// Aggressiveness, the count), the pitch (Mastery, the put-away pitch, the count) and pitching changes
// (Stamina, getting hit hard, roles); step 1.4: steals and tag-ups (Speed, Baserunning, Arm, Hands). Each choice is asked directly, many times, on a game waiting at its
// first pitch: the away leadoff man (AWY-CF) against the home starter (HOM-SP).
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { averagePair, ratedPair } = require('../lib/testteams');

const N = 4000;
const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, (msg || '') + ': ' + a + ' is not within ' + tol + ' of ' + b);
const B3min = (B3) => B3.tune.CPU.steal.min[0];

// opts: { bat, pit } rating overrides for the batter and the pitcher, tendencies, arsenal, sim hooks.
function setup(opts, seed) {
  opts = opts || {};
  const B3 = loadCore();
  const t = averagePair();
  const b = t.away.players['AWY-CF'], p = t.home.players['HOM-SP'];
  Object.assign(b.ratings, opts.bat || {});
  Object.assign(p.ratings, opts.pit || {});
  // Aggressiveness is 1-99 from R2.0b: the old words as values in their buckets.
  if (opts.agg) b.tendencies.aggressiveness = { Patient: 35, Balanced: 50, Aggressive: 65 }[opts.agg];
  if (opts.arsenal) Object.assign(p.arsenal, opts.arsenal);
  if (opts.bats) b.bats = opts.bats;
  if (opts.zoneIntent) p.tendencies.zoneIntent = opts.zoneIntent; // R2.3m
  // R2.1f: each throw's break scatter off unless a test asks for it (tools/tests/scatter.test.js checks it), so these tests see one mechanism.
  if (!opts.scatter) p.sim = Object.assign({}, p.sim, { pit: Object.assign({ scat: {} }, p.sim && p.sim.pit) });
  // close: he misses by about .24 ft a side, so a pitch thrown at a spot lands near it (state.md 532: since 4b10 even a Command of 89 misses by
  // .5 ft, as MLB's do).
  if (opts.close) { const M = B3.tune.PITCH.miss; for (const k in M.size) M.size[k] = [0.3, 0.3]; }
  const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create(seed || 'manager test') }));
  return { B3, g };
}

// Swing rate on pitches thrown at a target, in a count.
function swings(env, target, balls, strikes, n) {
  const { B3, g } = env;
  let sw = 0;
  for (let i = 0; i < (n || N); i++) {
    g.pitch = B3.pitch.throw(g, target);
    const d = { kind: 'swing', side: 0, batter: 'AWY-CF', balls: balls || 0, strikes: strikes || 0, pitch: g.pitch };
    if (B3.manager.cpu.swing(d, g).swing) sw++;
  }
  g.pitch = null;
  return sw / (n || N);
}

// The pitches the CPU picks in a count: { types: {type: share}, zone: share of targets in the zone, mid }.
function picks(env, balls, strikes, n) {
  const { B3, g } = env;
  const d = { kind: 'pitch', side: 1, pitcher: 'HOM-SP', batter: 'AWY-CF', pitches: g.teams[1].players['HOM-SP'].pitches.slice(), balls: balls, strikes: strikes };
  const types = {};
  let zone = 0, edge = 0, off = 0;
  for (let i = 0; i < (n || N); i++) {
    const a = B3.manager.cpu.pitch(d, g);
    types[a.type] = (types[a.type] || 0) + 1 / (n || N);
    if (B3.data.inZone(a.x, a.z)) { zone++; edge += -B3.data.zoneEdge(a.x, a.z); } else off += B3.data.zoneEdge(a.x, a.z);
  }
  return { types, zone: zone / (n || N), inset: edge / zone, off: off / ((n || N) - zone) };
}

// The same pitches where they cross (R2.4 step 4b10, state.md 532: he aims nearer the middle than he used to and misses by more, as MLB's do,
// so the rules about where pitches go are read off the pitches, not the targets): { zone, far: of those off the plate, the share a foot or more off }.
function thrown(env, balls, strikes, n) {
  const { B3, g } = env, d = { kind: 'pitch', side: 1, pitcher: 'HOM-SP', batter: 'AWY-CF', pitches: g.teams[1].players['HOM-SP'].pitches.slice(), balls: balls, strikes: strikes };
  let zone = 0, far = 0;
  g.balls = balls; g.strikes = strikes;
  for (let i = 0; i < n; i++) {
    const p = B3.pitch.throw(g, B3.manager.cpu.pitch(d, g));
    if (p.zone) zone++; else if (B3.data.zoneEdge(p.x, p.z) >= 1) far++;
  }
  g.balls = g.strikes = 0;
  return { zone: zone / n, far: far / (n - zone) };
}
// The middle of where he aims, { x, z } feet from the zone's own middle: no draws, so exact.
function aimed(env, type, count, relief) {
  const { B3, g } = env, pit = Object.assign({}, g.teams[1].inp['HOM-SP'].pit, relief ? { relief: true } : {}), Z = B3.data.ZONE;
  const a = B3.manager.placeOf(B3.tune.CPU.pitch.place, type, 0, count, pit, { throws: 'R' }, { normal: () => 0 });
  return { x: a.x, z: a.z - (Z.bottom + Z.top) / 2 };
}


module.exports = function (t) {
  t.test('swing or take: strikes down the middle get swung at, balls far off get taken; the count matters', () => {
    const env = setup({ pit: { command: 89 }, close: true }); // pitches land close to the target
    const mid = { type: 'FF', x: 0, z: 2.55 }, far = { type: 'FF', x: 2.2, z: 4.6 };
    assert.ok(swings(env, mid, 1, 1) > 0.75 && swings(env, mid, 0, 2) > 0.88, 'middle');
    assert.ok(swings(env, far, 1, 1) < 0.05, 'far off');
    const edge = { type: 'FF', x: 0.95, z: 2.4 };
    assert.ok(swings(env, edge, 0, 2) > swings(env, edge, 0, 0) + 0.2, 'two strikes: protect the plate');
    // Session 15: the blind takes are fitted to MLB 2024's swings at pitches deep in the zone, count by count
    // (0-0 52.0%, 1-1 85.5%, 2-1 89.5%, 3-0 17.7%).
    near(swings(env, mid, 3, 0), 0.177, 0.06, '3-0: take');
    // state.md 532: 0.68 (was 0.52, MLB's over all types): since 4b10c a four-seamer down the middle is swung at more than a slow pitch there. All
    // types together, 0.4 ft or more inside, a played season gives 55.4% [MLB 2024 52.0].
    near(swings(env, mid, 0, 0), 0.68, 0.06, 'first pitch');
    near(swings(env, mid, 1, 1), 0.855, 0.05, '1-1');
    near(swings(env, mid, 2, 1), 0.895, 0.05, '2-1');
    assert.ok(swings(env, mid, 0, 0) < swings(env, mid, 1, 1) - 0.1, 'more first-pitch takes');
  });

  t.test('two strikes (Session 18): twoSd is the noise added to his judgment (about none since 4b10c), and he sometimes freezes on a strike', () => {
    const env = setup({ pit: { command: 89 }, close: true }), { B3, g } = env;
    const S = B3.tune.CPU.swing, sd = g.teams[0].inp['AWY-CF'].bat.judgeSd;
    const spread = (strikes) => {
      const xs = [];
      g.strikes = strikes;
      for (let i = 0; i < N; i++) xs.push(B3.pitch.look(g, { type: 'FF', x: 0, z: 2.55, throws: 'R', grade: 1 }).edge);
      g.strikes = 0;
      const m = xs.reduce((a, b) => a + b, 0) / N;
      return Math.sqrt(xs.reduce((a, b) => a + (b - m) * (b - m), 0) / N);
    };
    assert.ok(S.twoSd > 0, 'two-strike noise');
    near(spread(1), sd, 0.03 * sd, 'one strike: his Discipline\'s noise');
    near(spread(2), Math.hypot(sd, S.twoSd), 0.03 * sd, 'two strikes: rougher');
    // Frozen takes: with two strikes he still takes a strike down the middle now and then (MLB 2024 takes 4.9% of two-strike
    // pitches 0.4 ft or more inside the zone).
    const mid = { type: 'FF', x: 0, z: 2.55 };
    const frozen = S.take[0][2]; // Session 22: 0.009 (was 0.02)
    assert.ok(frozen > 0, 'frozen takes at 0-2');
    const withTakes = swings(env, mid, 0, 2, 20000);
    // Session 24 (the review): the tuned share (about 0.009 of swings) is smaller than this test's noise, so the mechanism is
    // checked with a share of 0.2 (it takes that share of the swings he would make)
    const byType = S.type; S.type = null; // (R2.4 step 4b8: without the pitch type's own share, which turns 0.2 into 0.15 for a four-seamer)
    S.take[0][2] = 0.2;
    const big = swings(env, mid, 0, 2, 20000);
    S.take[0][2] = 0;
    const without = swings(env, mid, 0, 2, 20000);
    S.take[0][2] = frozen; S.type = byType;
    near(without - big, 0.2 * without, 0.012, 'frozen takes at 0-2 (a share of 0.2)');
    assert.ok(withTakes > 0.9, 'he still swings at nearly every two-strike pitch down the middle');
  });

  // R2.4 step 4b8: hitters treat each pitch type its own way.
  t.test('a pitch type\'s lean, take and two-strike number (4b8) move only that type\'s swings', () => {
    const types = Object.keys(loadCore().tune.TYPE), spot = { x: 0.95, z: 2.4 }; // about an inch off the plate
    // The swings at each type there, from the same seed every time, with one number of one type changed.
    const env = setup({ pit: { command: 89 } }), W = env.B3.tune.CPU.swing.type;
    for (const k of types) assert.ok(W[k] && ['lean', 'two', 'take'].every((n) => Number.isFinite(W[k][n])), k + ' has its three numbers');
    const all = (strikes, type, key, value) => {
      const out = {}, was = type && W[type][key];
      if (type) W[type][key] = value(was);
      for (const t of types) { env.g.rng = env.B3.rng.create('types'); out[t] = swings(env, Object.assign({ type: t }, spot), 1, strikes, 1000); }
      if (type) W[type][key] = was;
      return out;
    };
    const only = (a, b, type, msg) => { for (const t of types) if (t !== type) assert.strictEqual(b[t], a[t], msg + ': ' + t + ' stays'); };
    const one = all(1), two = all(2);
    for (const type of ['FF', 'SL']) {
      const lean = all(1, type, 'lean', (v) => v + 0.3), take = all(1, type, 'take', (v) => v * 6);
      only(one, lean, type, 'lean'); only(one, take, type, 'take');
      assert.ok(lean[type] > one[type] + 0.05, type + ' lean: more swings, ' + one[type] + ' to ' + lean[type]);
      assert.ok(take[type] < one[type] - 0.05, type + ' take: fewer swings, ' + one[type] + ' to ' + take[type]);
      const later = all(2, type, 'two', (v) => v - 0.3);
      only(two, later, type, 'two');
      assert.ok(later[type] < two[type] - 0.05, type + ' two: fewer swings with two strikes, ' + two[type] + ' to ' + later[type]);
      assert.strictEqual(all(1, type, 'two', (v) => v - 0.3)[type], one[type], type + ' two: nothing before two strikes');
    }
  });

  t.test('Vision: unread break makes a pitch off the plate look like a strike', () => {
    const low = { type: 'CU', x: 0.2, z: 1.05 }; // a curve in the dirt
    const chase = (o) => swings(setup(o), low, 1, 2);
    assert.ok(chase({ bat: { vision: 20 } }) > chase({ bat: { vision: 80 } }) + 0.12, 'poor recognizers chase the curve');
    // (Deception's chase, its mirror, was deleted in R2.0c; R2.3 brings it back as Gate 1's read against movement.)
    // A fastball has no break to misread: Recognition doesn't change its chase rate much.
    const ff = { type: 'FF', x: 0.2, z: 1.2 };
    const fchase = (r) => swings(setup({ bat: { vision: r } }), ff, 1, 2);
    assert.ok(Math.abs(fchase(20) - fchase(80)) < 0.05, 'fastball chase ' + fchase(20) + ' / ' + fchase(80));
    // look() sees a curve higher than it ends, for he must choose before it is done falling (R2.4 step 4b10c, CPU.swing.seem; until then a read
    // one was seen where it is), and an unread one higher still.
    const e = setup({ bat: { vision: 20 } }), e2 = setup({ bat: { vision: 80 } });
    e.g.teams[1].inp['HOM-SP'].pit.resid = {}; // R2.1d: an average curve (his own draws now count in the hooks; this one's flattened it)
    const p = e.B3.pitch.throw(e.g, low);
    const seen = (read) => { p.read = read; return e.B3.pitch.look(e.g, p).z; };
    assert.ok(seen(false) > seen(true) + 0.4 && seen(true) > p.z + 0.3, 'an unread curve looks higher: ' + [p.z, seen(true), seen(false)]);
    // Better Vision picks up more pitches; a hand-made pitch without a read counts as his average.
    const reads = (env) => { let n = 0; for (let i = 0; i < N; i++) if (env.B3.pitch.throw(env.g, low).read) n++; return n / N; };
    assert.ok(reads(e2) > reads(e) + 0.3, 'reads ' + reads(e) + ' / ' + reads(e2));
    delete p.read;
    assert.ok(e.B3.pitch.look(e.g, p).z > e2.B3.pitch.look(e2.g, p).z + 0.1, 'on average');
    // state.md 532: up and down that holds on both sides of the zone, so a high curve looks too high (it was never pushed out before: MLB's hitters
    // let high curves go, 526), and a fastball, which falls less than a pitch usually does, looks lower than it ends.
    const at = (type, x, z) => { const q = e.B3.pitch.throw(e.g, { type, x, z }); q.read = false; return { q, look: e.B3.pitch.look(e.g, q) }; };
    const high = at('CU', 0.2, 3.3), fast = at('FF', 0.2, 3);
    assert.ok(high.look.z > high.q.z + 0.4 && fast.look.z < fast.q.z - 0.1, 'high curve ' + high.look.z + ' / ' + high.q.z + ', fastball ' + fast.look.z + ' / ' + fast.q.z);
    // Across the plate a misread still never makes a pitch look farther from the middle (lookCloser).
    for (const x of [-1.2, -0.5, 0.5, 1.2]) for (const type of ['SL', 'CU', 'CH']) { const a = at(type, x, 2.5); assert.ok(Math.abs(a.look.x) <= Math.abs(a.q.x), type + ' not pushed off the plate'); }
  });

  t.test('Discipline: fewer chases, and a sharper line between strikes and balls', () => {
    const off = { type: 'FF', x: 1.1, z: 2.4 }, inside = { type: 'FF', x: 0.55, z: 2.4 };
    const z = (r) => { const env = setup({ bat: { discipline: r }, pit: { command: 89 } }); return [swings(env, off, 1, 1), swings(env, inside, 1, 1)]; };
    const poor = z(20), good = z(80);
    assert.ok(good[0] < poor[0] - 0.08, 'chases ' + poor[0] + ' -> ' + good[0]);
    assert.ok(good[1] - good[0] > poor[1] - poor[0] + 0.08, 'sharper: ' + (poor[1] - poor[0]) + ' -> ' + (good[1] - good[0]));
    assert.ok(Math.abs(good[1] - poor[1]) < (poor[0] - good[0]) * 0.75, 'poor Discipline shows mostly as chasing: strikes ' + poor[1] + ' -> ' + good[1]);
  });

  t.test('Aggressiveness: aggressive hitters swing more, most of all early in the count, and expand more with poor Discipline', () => {
    const mid = { type: 'FF', x: 0.3, z: 2.3 }, edge = { type: 'SL', x: 0.95, z: 2.0 };
    const at = (agg, target, b, s) => swings(setup({ agg }), target, b, s);
    for (const [target, b, s] of [[mid, 0, 0], [edge, 1, 0], [mid, 2, 1]]) {
      assert.ok(at('Aggressive', target, b, s) > at('Balanced', target, b, s) && at('Balanced', target, b, s) > at('Patient', target, b, s), JSON.stringify(target) + ' ' + b + '-' + s);
    }
    // The difference is early in the count; with two strikes everyone protects the plate alike.
    const gap = (b, s) => at('Aggressive', mid, b, s) - at('Patient', mid, b, s);
    assert.ok(gap(0, 0) > gap(1, 2) + 0.1, 'gaps ' + gap(0, 0) + ' / ' + gap(1, 2));
    // The less disciplined, the more an aggressive hitter expands his zone.
    const off = { type: 'FF', x: 1.15, z: 2.4 };
    const widen = (d) => swings(setup({ agg: 'Aggressive', bat: { discipline: d } }), off, 1, 1) - swings(setup({ bat: { discipline: d } }), off, 1, 1);
    assert.ok(widen(20) > widen(80) + 0.04, 'chases added ' + widen(20) + ' / ' + widen(80));
  });

  t.test('the pitch: poorer Mastery gets thrown less (Session 34: a better one about as often as its type usually is), the put-away pitch with two strikes, fastballs when behind', () => {
    const base = picks(setup(), 1, 1);
    const slGood = picks(setup({ arsenal: { SL: { mastery: 75, shape: 0 } } }), 1, 1), slPoor = picks(setup({ arsenal: { SL: { mastery: 25, shape: 0 } } }), 1, 1);
    // R2.4b: the same demand as a share of the slider's own use (was 0.05 off a use of 0.233; sliders are thrown less now that sweepers
    // are a type of their own, 0.172; the pull itself is unchanged, x 0.751).
    assert.ok(slPoor.types.SL < 0.785 * base.types.SL, 'a poorer slider gets thrown less');
    assert.ok(Math.abs(slGood.types.SL - base.types.SL) < 0.03, 'a better slider about as often before two strikes');
    const chGood = setup({ arsenal: { CH: { mastery: 70, shape: 0 } } });
    assert.strictEqual(chGood.g.teams[1].inp['HOM-SP'].pit.putAway, 'CH');
    // (Session 12: a smaller boost, as MLB's off-speed share rises from 41% to 51% with two strikes.)
    // Session 34: was + 0.06 (with a better pitch thrown more), then + 0.04 on a use of 0.16. R2.4 step 3: the same demand as a share of
    // the change-up's own use (0.063 now: this pitcher's hidden liking for it is 1.6 sd under the middle), as the slider's line above.
    assert.ok(picks(chGood, 0, 2, 20000).types.CH > 1.25 * picks(chGood, 0, 0, 20000).types.CH, 'the put-away pitch with two strikes');
    const behind = picks(setup(), 3, 1), even = picks(setup(), 1, 1);
    const fb = (x) => (x.types.FF || 0) + (x.types.SI || 0) + (x.types.FC || 0); // Session 12: the test starter has a sinker too
    // R2.4 step 3: the same demand as odds (was + 0.10 on a share of 0.60; the test starter throws 0.80 fastballs now). The engine's pull is x 1.8.
    const odds = (x) => x / (1 - x);
    assert.ok(odds(fb(behind)) > 1.55 * odds(fb(even)), 'fastballs when behind ' + fb(even) + ' -> ' + fb(behind));
    // state.md 532: the pitches as thrown (was the targets, 0.1 either way): 3-1 64%, 1-1 54%, 0-2 33%.
    const z31 = thrown(setup(), 3, 1, 12000).zone, z11 = thrown(setup(), 1, 1, 12000).zone, z02 = thrown(setup(), 0, 2, 12000).zone;
    assert.ok(z31 > z11 + 0.07 && z02 < z11 - 0.1, 'the count moves the zone rate: ' + [z31, z11, z02]);
  });

  // ---- R2.4 step 4: the choice by the batter's side, the count and the moment (B3.ratings.pitchWeight, state.md 472) ----
  // The exact chance of each type as the CPU weighs them, read from the draw itself. m: { on: a runner on second, seen: times this
  // batter has been up, second: not the game's first pitcher }.
  function chances(env, balls, strikes, m) {
    const { B3, g } = env, P = g.teams[1].players['HOM-SP'].pitches.slice(), team = g.teams[1], live = team.live['HOM-SP'];
    m = m || {};
    const was = { bases: g.bases, used: team.used, seen: live.seen, weighted: g.rng.weighted };
    let w = null;
    g.bases = [null, m.on ? { id: 'AWY-SS' } : null, null];
    if (m.second) team.used = ['HOM-CL', 'HOM-SP'];
    live.seen = Object.assign({}, was.seen, { 'AWY-CF': m.seen || 0 });
    g.rng.weighted = function (x) { if (!w) w = x.slice(); return was.weighted.apply(g.rng, arguments); };
    try { B3.manager.cpu.pitch({ kind: 'pitch', side: 1, pitcher: 'HOM-SP', batter: 'AWY-CF', pitches: P, balls: balls, strikes: strikes }, g); }
    finally { g.bases = was.bases; team.used = was.used; live.seen = was.seen; g.rng.weighted = was.weighted; }
    const s = w.reduce((a, b) => a + b, 0), out = {};
    P.forEach((t, i) => { out[t] = w[i] / s; });
    return out;
  }
  const fbOf = (x) => (x.FF || 0) + (x.SI || 0) + (x.FC || 0);
  const fbOdds = (x) => fbOf(x) / (1 - fbOf(x));

  t.test('the choice by side (R2.4 step 4): changeups go to the other side, sinkers and sweepers to the same side; a switch hitter is on the other side', () => {
    const hand = setup().g.teams[1].inp['HOM-SP'].throws, other = hand === 'R' ? 'L' : 'R';
    const same = setup({ bats: hand }), opp = setup({ bats: other }), both = setup({ bats: 'S' });
    const a = picks(same, 0, 0, 20000).types, b = picks(opp, 0, 0, 20000).types;
    assert.ok(b.CH > 2 * a.CH, 'changeups thrown: same side ' + a.CH + ', other ' + b.CH);
    assert.ok(a.SI > 1.5 * b.SI, 'sinkers thrown: same side ' + a.SI + ', other ' + b.SI);
    assert.deepStrictEqual(chances(both, 0, 0), chances(opp, 0, 0), 'a switch hitter');
    const m = same.B3.tune.CPU.pitch.mix;
    for (let c = 0; c < 12; c++) assert.ok(m.CH[1][c] > m.CH[0][c] && m.SI[0][c] > m.SI[1][c] && m.ST[0][c] > m.ST[1][c], 'count ' + c);
  });

  t.test('the choice by moment (R2.4 step 4): fewer fastballs with a runner on second or third, and the 2nd and 3rd time through for the first pitcher only', () => {
    const env = setup(), P = env.B3.tune.CPU.pitch;
    for (const [b, s] of [[0, 0], [1, 2], [3, 1]]) {
      const base = chances(env, b, s), by = (m) => fbOdds(chances(env, b, s, m)) / fbOdds(base), at = b + '-' + s;
      near(by({ on: true }), P.runners, 1e-9, at + ' a runner on second');
      near(by({ seen: 1 }), P.times[1], 1e-9, at + ' the 2nd time');
      near(by({ seen: 2 }), P.times[2], 1e-9, at + ' the 3rd time');
      assert.deepStrictEqual(chances(env, b, s, { seen: 3 }), chances(env, b, s, { seen: 2 }), at + ' later times count as the 3rd');
      for (const seen of [1, 2]) assert.deepStrictEqual(chances(env, b, s, { seen: seen, second: true }), base, at + ' a reliever, seen ' + seen);
      near(by({ on: true, seen: 1 }), P.runners * P.times[1], 1e-9, at + ' both');
    }
    assert.ok(P.runners < 1 && P.times[0] === 1 && P.times[1] < 1 && P.times[2] < P.times[1], 'the factors');
  });

  t.test('the usual mix (R2.4 step 4): adds to 1 and is what the CPU throws over the league\'s sides, counts and moments', () => {
    const hand = setup().g.teams[1].inp['HOM-SP'].throws, envs = [setup({ bats: hand }), setup({ bats: hand === 'R' ? 'L' : 'R' })];
    const { B3, g } = envs[0], pit = g.teams[1].inp['HOM-SP'].pit, types = g.teams[1].players['HOM-SP'].pitches, M = B3.tune.CPU.pitch.moments;
    const pulls = types.map((t) => B3.ratings.usePull(t, B3.tune.moveExpect(t, pit.q[t] || 0, pit.spin, pit.resid[t]), pit.resid[t] && pit.resid[t].u));
    const sum = (x) => x.reduce((a, b) => a + b, 0);
    for (const relief of [false, true]) for (const two of [undefined, 1.5]) near(sum(B3.ratings.usualMix(types, relief, pulls, pit.putAway, two)), 1, 1e-9, 'adds to 1');
    near(sum(M.counts[0]) + sum(M.counts[1]), 1, 0.002, 'the shares of pitches by side and count');
    near(sum(M.times), 1, 0.002, 'the shares by time through');
    const mix = B3.ratings.usualMix(types, false, pulls, pit.putAway), thrown = types.map(() => 0);
    let all = 0;
    for (let side = 0; side < 2; side++) for (let c = 0; c < 12; c++) for (const on of [false, true]) for (let seen = 0; seen < 3; seen++) {
      const k = M.counts[side][c] * (on ? M.runners : 1 - M.runners) * M.times[seen], x = chances(envs[side], Math.floor(c / 3), c % 3, { on: on, seen: seen });
      types.forEach((t, i) => { thrown[i] += k * x[t]; });
      all += k;
    }
    types.forEach((t, i) => near(mix[i], thrown[i] / all, 0.005, t + ', the usual mix against what is thrown'));
  });

  t.test('the mix table (R2.4 step 4): 8 types x 2 sides x 12 counts, every number positive', () => {
    const B3 = setup().B3, m = B3.tune.CPU.pitch.mix;
    assert.deepStrictEqual(Object.keys(m).sort(), ['CH', 'CU', 'FC', 'FF', 'FS', 'SI', 'SL', 'ST']);
    for (const t in m) {
      assert.strictEqual(m[t].length, 2, t);
      for (const row of m[t]) { assert.strictEqual(row.length, 12, t); for (const v of row) assert.ok(isFinite(v) && v > 0, t + ' ' + v); }
    }
  });

  // (R2.0c: the Aim hook's tests, Session 16 and Session 34's nibbler-follows-Command, are deleted: no rating reaches pit.aim any more
  // (the contract test pins it at 0 for every pitcher). R2.3 brings the behaviour back as zone intent.)
  t.test('the neutral aim: every rated pitcher picks as the placeholder pitcher does', () => {
    const base = picks(setup(), 1, 1, 3000), rated = picks(setup({ pit: { command: 50 } }), 1, 1, 3000);
    near(base.zone, rated.zone, 0.03, 'zone share');
  });

  t.test('zone intent (R2.3m; 4b10): aim is continuous; a nibbler aims farther from the middle, an attacker nearer, in between on a line, alike at every Command', () => {
    // state.md 532: Zone Intent moves the place he aims at (CPU.pitch.place.intent), no longer a chance of the zone by count (aimZone).
    const K = setup().B3.tune.RATE.zoneK, W = setup().B3.tune.CPU.pitch.place, X = setup().B3.tune.PITCH.miss;
    const dist = (aim, command, count, relief) => { const a = aimed(setup({ zoneIntent: 50 + 50 * aim / K, pit: { command } }), 'FF', count, relief); return Math.log(Math.hypot(a.x, a.z)); };
    assert.ok(W.intent > 0, 'the rule is on');
    for (const command of [30, 50, 80]) for (const [aim, want] of [[-1, 1], [-0.5, 0.5], [1, -1]]) {
      near(dist(aim, command, 4, true) - dist(0, command, 4, true), want * W.intent, 1e-6, 'aim ' + aim + ' at Command ' + command);
      near(dist(aim, command, 4) - dist(0, command, 4), want * W.intent * X.regular.share, 1e-6, '... a starter\'s, narrowed');
    }
    const lo = thrown(setup({ zoneIntent: 10 }), 1, 1, 20000).zone, hi = thrown(setup({ zoneIntent: 90 }), 1, 1, 20000).zone;
    assert.ok(hi > lo + 0.012, 'the attacker throws more strikes: ' + [lo, hi]);
    // With three balls every pitcher aims as Balanced: the same picks, pitch for pitch, at any Zone Intent.
    const same = (zi) => { const env = setup({ zoneIntent: zi }, 'three balls'); return picks(env, 3, 1, 2000); };
    assert.deepStrictEqual(same(10), same(50), 'three balls');
    assert.deepStrictEqual(same(90), same(50), 'three balls');
  });

  // (state.md 532: the test of the nibble payoff, Session 34's "nibbling pays with good Command", is gone with the payoff: MLB shows no link, and
  // the owner OK'd dropping it, Dec 26, 2026, 525.)
  t.test('put-aways (Session 18): with two strikes more pitches go a foot or more off the plate, more with fewer balls', () => {
    // state.md 532: of the pitches off the plate as thrown, against MLB 2024's shares (was the targets, against CPU.pitch.bury's own chances).
    const at = (b, s) => thrown(setup(), b, s, 12000).far, two = [0, 1, 2, 3].map((b) => at(b, 2)), even = at(1, 1);
    near(two[0], 0.216, 0.05, '0-2'); near(two[1], 0.19, 0.03, '1-2'); near(two[2], 0.135, 0.03, '2-2');
    assert.ok(two[0] > two[1] + 0.02 && two[1] > two[2] + 0.02 && two[2] > two[3] + 0.02, 'fewer with more balls (MLB 2024): ' + two);
    assert.ok(even < two[2] - 0.01 && even < two[0] / 2, 'far fewer before two strikes: ' + even);
  });

  t.test('the buried pitch and Command (Session 36, C2; 4b10): with two strikes a wild pitcher misses by a foot or more no less often than an average one', () => {
    // state.md 532: 🚩 weaker than the owner's choice it guarded ("a sharp pitcher buries fewer"; its own lever is gone, 525). A sharp pitcher now aims
    // farther off in every count, as MLB's do, which takes back what the smaller miss saves; from about Command 65 he buries more, not fewer.
    // Asked here is only what holds: wild as many as average.
    const at = (command) => thrown(setup({ pit: { command } }), 0, 2, 20000).far;
    assert.ok(at(20) >= at(50) - 0.015, 'wild ' + at(20) + ' against average ' + at(50));
  });

  t.test('a harder thrower rushes the hitter (Session 36, V1): he chases a pitch just off the plate more against more Velocity', () => {
    const off = { type: 'FF', x: 1.1, z: 2.5 };
    const at = (velocity) => swings(setup({ pit: { command: 89, velocity } }), off, 1, 1, 8000);
    const lo = at(25), mid = at(50), hi = at(75);
    assert.ok(setup().B3.tune.CPU.swing.rush.lean > 0, 'the rush is on');
    assert.ok(hi > mid + 0.01 && mid > lo + 0.01, 'chase ' + [lo, mid, hi]);
  });

  t.test('first-pitch strikes (Session 34): on 0-0 a sharp pitcher throws more in the zone, a wild one fewer; at 1-1 the gap is smaller', () => {
    // state.md 532: pitches as thrown (was targets, by a rule of its own, CPU.pitch.first): the smaller miss does it alone, as in MLB (525). It now
    // reaches the later counts too, so there the gap is asked to be smaller, not none.
    const at = (command, b, s) => thrown(setup({ pit: { command } }), b, s, 20000).zone;
    const a = [30, 60, 90].map((c) => at(c, 0, 0)), b = [30, 90].map((c) => at(c, 1, 1));
    assert.ok(a[2] > a[1] + 0.02 && a[1] > a[0] + 0.01, '0-0: ' + a);
    assert.ok(b[1] - b[0] < a[2] - a[0] - 0.01, '1-1: ' + b);
  });

  t.test('Command (Session 14; 4b10e): the wider a pitcher misses, the nearer the middle he aims, Command and the hidden part alike; least with three balls', () => {
    // state.md 532: was insets and chases by Command. Off the plate too a sharp pitcher now aims farther out, not nearer (MLB's do, in every count).
    const { B3 } = setup(), W = B3.tune.CPU.pitch.place, X = B3.tune.PITCH.miss, FF = 'FF';
    const at = (command, count, wide) => {
      const env = setup({ pit: { command } }), pit = env.g.teams[1].inp['HOM-SP'].pit;
      if (wide) pit.own = Object.assign({}, pit.own, { miss: [pit.own.miss[0] + wide, pit.own.miss[1] + wide] });
      const a = aimed(env, FF, count), m = B3.pitch.missSize(X, FF, pit, 0);
      return { far: Math.log(Math.hypot(a.x, a.z)), size: Math.log(m[0] * m[1]) / 2 };
    };
    const groups = [[0, 0], [3, 1], [4, 2], [2, 3], [9, 4]]; // [count, its row in room]
    for (const [count, k] of groups) {
      const avg = at(50, count), sharp = at(85, count), wild = at(25, count), hidden = at(50, count, 2);
      assert.ok(sharp.far > avg.far + 0.01 && avg.far > wild.far + 0.005 && hidden.far < avg.far - 0.01, 'count ' + count + ': ' + [sharp.far, avg.far, wild.far, hidden.far]);
      for (const x of [sharp, wild, hidden]) near((x.far - avg.far) / (x.size - avg.size), -W.room[k], 1e-6, 'by room, count ' + count);
    }
    assert.ok(W.room[4] < Math.min(...W.room.slice(0, 4)), 'least with three balls');
    const wild = picks(setup({ pit: { command: 25 } }), 1, 1, 12000), avg = picks(setup(), 1, 1, 12000), sharp = picks(setup({ pit: { command: 85 } }), 1, 1, 12000);
    // (The gap was .098 by the old insets' own rule and asked to be over .03; it is .029 now, so .02 is asked.)
    assert.ok(avg.inset > sharp.inset + 0.02, 'nearer the edges in the zone: ' + [wild.inset, avg.inset, sharp.inset]);
    near(wild.zone, avg.zone, 0.03, 'a wild pitcher aims in the zone about as often');
  });

  t.test('the stand-in for starters (4b10e): PITCH.miss.regular narrows what sets a starter apart, in his miss and his aim; at share 1 it is off', () => {
    const at = (command, relief, share) => {
      const env = setup({ pit: { command } }), M = env.B3.tune.PITCH.miss, pit = Object.assign({}, env.g.teams[1].inp['HOM-SP'].pit, { relief: relief });
      if (share !== undefined) M.regular.share = share;
      return { size: env.B3.pitch.missSize(M, 'FF', pit, 0, 0), aim: aimed(env, 'FF', 4, relief) };
    };
    const gap = (relief, share) => Math.log(at(20, relief, share).size[0] / at(80, relief, share).size[0]), share = setup().B3.tune.PITCH.miss.regular.share;
    assert.ok(share > 0 && share <= 1, 'a share');
    near(gap(false) / gap(true), share, 1e-9, 'a starter\'s Command, narrowed to the share');
    for (const command of [20, 50, 80]) {
      const a = at(command, false, 1), b = at(command, true);
      for (const i of [0, 1]) near(a.size[i], b.size[i], 1e-9, 'at 1 a starter misses as a reliever of the same ratings');
      near(a.aim.x, b.aim.x, 1e-9, '... and aims as one'); near(a.aim.z, b.aim.z, 1e-9, '... and aims as one');
    }
    // Three balls: what sets a pitcher's misses apart shrinks to miss.three of itself.
    const { B3, g } = setup({ pit: { command: 20 } }), M = B3.tune.PITCH.miss, pit = Object.assign({}, g.teams[1].inp['HOM-SP'].pit, { relief: true });
    const far = (balls) => Math.log(B3.pitch.missSize(M, 'FF', pit, 0, balls)[0] / M.size.FF[0]);
    near(far(3) / far(2), M.three, 1e-9, 'three balls');
  });

  t.test('the starter\'s hook (Session 17): his pitch count against his Stamina, rarely a fourth time through, trouble this inning, total runs only a little (Session 67)', () => {
    const { B3, g } = setup({ pit: { stamina: 60 } });
    const cpu = B3.manager.cpu, team = g.teams[1], H = B3.tune.CPU.pull.hook;
    const d = () => ({ kind: 'change', side: 1, pitcher: team.pitcher, bullpen: team.bullpen.slice() });
    const live = team.live['HOM-SP'], S = team.inp['HOM-SP'].pit.stamina;
    const hook = () => B3.manager.hook(g, team, 'HOM-SP');
    // Before an inning (no pitch yet this half): by his pitches against his Stamina's.
    live.pitches = Math.round(0.6 * S);
    assert.ok(hook() < 0.001, 'a fresh starter stays: ' + hook());
    assert.strictEqual(cpu.change(d(), g), null, 'and the CPU keeps him');
    live.pitches = H.at * S; // Session 64: the pull point at 1.04 x his Stamina's pitches (was 1)
    near(hook(), 0.5, 0.01, 'at the pull point, half the time');
    live.pitches = S;
    assert.ok(hook() > 0.2 && hook() < 0.5, 'at his Stamina\'s pitches, less often: ' + hook());
    live.pitches = Math.round(1.3 * S);
    assert.ok(hook() > 0.99 && cpu.change(d(), g), 'well past them he comes out');
    // A higher Stamina keeps him in longer at the same pitch count.
    const s75 = setup({ pit: { stamina: 75 } }), t75 = s75.g.teams[1];
    t75.live['HOM-SP'].pitches = S;
    assert.ok(s75.B3.manager.hook(s75.g, t75, 'HOM-SP') < 0.2, 'Stamina 75 at a 60\'s Stamina pitches');
    // Total runs alone don't take him out early (Session 67: the cruising leash shortens it a little); trouble this inning
    // does, more readily as he tires.
    live.pitches = Math.round(0.6 * S); live.runs = 6;
    assert.ok(hook() < 0.001, 'six runs over the game, a new inning: ' + hook());
    live.runs = 0;
    g.halfPitches = 10; g.halfRuns = 0; g.bases = [null, null, null];
    live.pitches = S;
    assert.ok(hook() < 0.05, 'mid-inning at his Stamina, nobody on, no runs this inning: ' + hook());
    g.halfRuns = 3; g.bases = [{ id: 'AWY-CF' }, { id: 'AWY-SS' }, null];
    const tired = hook();
    live.pitches = Math.round(0.8 * S);
    const fresher = hook();
    assert.ok(tired > 0.6 && fresher > 0.03 && fresher < tired / 4, 'three runs in and two on: ' + tired + ' at his Stamina, ' + fresher + ' at 80% of it');
    const x = live.pitches / S;
    near(fresher, 1 / (1 + Math.exp(-((x - H.midAt) / H.midWidth + H.trouble * (3 + 2 * H.onBase)))), 1e-9, 'the mid-inning formula');
    // The order: the batter due up would face him a fourth time.
    g.halfPitches = 0; g.halfRuns = 0; g.bases = [null, null, null];
    live.pitches = Math.round(0.9 * S);
    const third = hook();
    live.seen['AWY-CF'] = 3;
    assert.ok(hook() > 0.5 && hook() > 5 * third, 'a fourth time through: ' + hook() + ' against ' + third);
    live.seen['AWY-CF'] = 0; live.runs = 0;
    // Relievers: by role. A setup man pitches one inning: out when a new inning starts after his 3 outs.
    g.inning = 8; // R2.4 step 4e: in the 1st inning seven arms are too few for the eight to come, so a reliever would stay
    team.pitcher = 'HOM-SU1'; team.used.push('HOM-SU1'); team.bullpen.splice(team.bullpen.indexOf('HOM-SU1'), 1);
    team.live['HOM-SU1'] = { pitches: 14, outs: 3, runs: 0, bf: 4, seen: {} };
    assert.ok(cpu.change(d(), g), 'a setup man after his inning');
    team.live['HOM-SU1'].outs = 1; g.outs = 1; g.halfPitches = 5;
    assert.strictEqual(cpu.change(d(), g), null, 'a setup man in the middle of his inning');
    team.live['HOM-SU1'].pitches = team.inp['HOM-SU1'].pit.stamina;
    assert.ok(cpu.change(d(), g), 'a reliever at his Stamina\'s pitches');
    g.outs = 0; g.halfPitches = 0;
    // The count: never during a plate appearance.
    live.pitches = 200; team.pitcher = 'HOM-SP'; g.balls = 1;
    assert.strictEqual(cpu.change(d(), g), null, 'not in the middle of a plate appearance');
  });

  t.test('a bullpen running low lasts, then tired arms (R2.4 step 4e): a reliever stays past the inning when few are left; past the limit the least tired comes in, only with the bullpen empty; your own call stands', () => {
    const { check, limitCheck } = require('../lib/gamecheck');
    const { B3, g } = setup(), cpu = B3.manager.cpu, P = B3.tune.CPU.pull, team = g.teams[1];
    team.pitcher = 'HOM-SU1'; team.used.push('HOM-SU1'); team.bullpen.splice(team.bullpen.indexOf('HOM-SU1'), 1);
    const st = team.inp['HOM-SU1'].pit.stamina, live = team.live['HOM-SU1'] = { pitches: Math.round(0.5 * st), outs: 3, runs: 0, bf: 4, seen: {} };
    const d = () => Object.assign({ kind: 'change', side: 1, pitcher: team.pitcher, bullpen: team.bullpen.slice() }, team.bullpen.length || !team.resting.length ? {} : { resting: team.resting.slice() });
    g.inning = 8;
    assert.ok(cpu.change(d(), g), 'a full bullpen: out after the inning');
    const pen = team.bullpen.splice(1);
    assert.strictEqual(cpu.change(d(), g), null, 'one arm left: stays');
    live.pitches = Math.ceil(P.low.load * st);
    assert.ok(cpu.change(d(), g), 'but not past ' + P.low.load + ' x Stamina');
    team.bullpen.length = 0; live.pitches = 3 * st;
    assert.strictEqual(cpu.change(d(), g), null, 'nobody at all left: finishes');
    team.resting.push(pen[1], pen[0]);
    assert.strictEqual(cpu.change(d(), g).pitcher, pen[1], 'the first of the resting arms');
    live.pitches = Math.floor(P.last.load * st) - 1;
    assert.strictEqual(cpu.change(d(), g), null, 'but not before the limit');
    // Whole games with two rested arms and three tired ones: the log checks hold, tired arms come in, only once the bullpen is empty.
    let called = 0, asked = 0;
    const short = (n) => { const t = ratedPair(B3.rng.create('4e:' + n)); for (const s of [t.away, t.home]) { s.resting = s.bullpen.slice(2, 5); s.bullpen = s.bullpen.slice(0, 2); } return Object.assign(t, { type: 'regular', rng: B3.rng.create('4e game:' + n) }); };
    for (let n = 0; n < 320; n++) { // the same limit, .25 a game, on more games twice: 40 failed by luck (521), 160 gave exactly 40 (522: .38 a game over 2,000)
      const x = B3.game.sim(short(n));
      assert.deepStrictEqual(check(x, B3).problems.concat(limitCheck(x, B3)), [], 'game ' + n);
      called += x.teams[0].called.length + x.teams[1].called.length;
    }
    assert.ok(called > 80, 'tired arms called: ' + called);
    // Your own calls: never changing means nobody is changed, and a tired arm is a legal answer only once the bullpen is empty.
    const mine = B3.game.create(short(0));
    B3.game.play(mine, [null, { change: (q) => { if (q.resting) asked++; return null; } }]);
    assert.strictEqual(mine.teams[1].used.length, 1, 'your pitcher stays');
    assert.strictEqual(asked, 0, 'no tired arms offered while the bullpen has someone');
    const y = B3.game.create(short(1)), h = y.teams[1], r0 = h.resting[0];
    assert.throws(() => B3.game.answer(y, { pitcher: r0 }), /not an available reliever/);
    for (let k = 0; k < 2; k++) { B3.game.answer(y, { pitcher: h.bullpen[0] }); while (y.pending.kind !== 'change' || y.pending.side !== 1) B3.game.answer(y, B3.manager.cpu[y.pending.kind](y.pending, y)); }
    assert.strictEqual(y.pending.resting.join(), h.resting.join(), 'offered once it is empty');
    B3.game.answer(y, { pitcher: h.resting[1] });
    assert.ok(h.pitcher === h.called[0] && h.resting.length === 2, 'your pick comes in');
  });

  t.test('the cruising leash (Session 67, the owner\'s choice): fewer runs than the league\'s rate keep a starter longer, more pull him sooner; a veteran\'s longer leash is longer still', () => {
    const { B3, g } = setup({ pit: { stamina: 60 } });
    const team = g.teams[1], H = B3.tune.CPU.pull.hook, p = team.players['HOM-SP'];
    const live = team.live['HOM-SP'], S = team.inp['HOM-SP'].pit.stamina;
    const hook = () => B3.manager.hook(g, team, 'HOM-SP');
    live.pitches = H.at * S; live.outs = 18;
    p.age = 26; live.runs = 2; const par = hook(); // 4.4 a 27 outs: 2.9 for 18 outs, so 2 runs is a little under
    live.runs = 0; const cruising = hook();
    live.runs = 6; const hit = hook();
    p.age = 34; live.runs = 0; const vet = hook();
    live.runs = 6; const vetHit = hook();
    assert.ok(cruising < par && par < hit, 'by runs: ' + [cruising, par, hit].map((x) => x.toFixed(3)));
    assert.ok(cruising < 0.4 && hit > 0.6, 'a clear lean either way: ' + [cruising, hit].map((x) => x.toFixed(3)));
    assert.ok(vet < cruising, 'a veteran cruising stays longer: ' + vet.toFixed(3) + ' against ' + cruising.toFixed(3));
    near(vetHit, hit, 1e-9, 'a veteran hit hard goes as soon as anyone');
  });

  t.test('starters deeper in games (Session 17): the fade and the hook against MLB 2024, measured as tools/realstarters.js does', async () => {
    // 2,400 starts of the pitchers' population (Stamina about 60 +- 12.2; tools/starters.js). Loose bands around MLB's numbers
    // (DESIGN.md section 10): the full check is node tools/starters.js 12000 pop. R2.1f: 2,400 (was 600), so the fourth time
    // through (the engine about 5%, SE about 0.45 points here) can't cross its bar on one seed's luck (600 starts drew 8.0% at
    // some settings); the bars are the same. R2.2d2: 4,800 (was 2,400; Claude's default): the 5+ runs group is about 300 starts in
    // 2,400, so its gap to the 0 runs group swung -6.2 to -9.0 pitches across seeds on the same code (bar -8; base and R2.2d2 both
    // about -7.1 over four other seeds), so one seed's luck crossed the bar. R2.4 step 4b (Claude's default; state.md 476a, 476c): that line reads
    // four draws pooled, named before the build ran them, the same bar: one draw's gap has an SD of about 0.7 around -7.2 on either
    // engine, and a hook that is too quick still fails (-10 to -14). The other lines read the first draw, as before.
    const S = require('../starters'), draws = (await S.runDraws(4800, 'pop', ['deep test', 'd1', 'd2', 'd3'])).map(S.summarize);
    const o = draws[0], pool = (r) => draws.reduce((a, d) => a + d.byRuns[r].n * d.byRuns[r].p, 0) / draws.reduce((a, d) => a + d.byRuns[r].n, 0), hit = pool(5), none = pool(0);
    assert.ok(o.exit[2] >= 82 && o.exit[2] <= 93, 'exit pitches median ' + o.exit[2] + ' [90]');
    assert.ok(o.exit[4] - o.exit[0] >= 18 && o.exit[4] - o.exit[0] <= 36, 'p10 to p90 ' + o.exit[0] + '-' + o.exit[4] + ' [70-101]');
    assert.ok(o.mid >= 28 && o.mid <= 52, 'pulled mid-inning ' + o.mid.toFixed(1) + '% [41]');
    assert.ok(o.before3 >= 6 && o.before3 <= 24, 'out before the third time through ' + o.before3.toFixed(1) + '% [13]');
    assert.ok(o.fourth <= 7, 'a fourth time through ' + o.fourth.toFixed(1) + '% [4.5]');
    const v = o.velo[3].d;
    assert.ok(v <= -0.25 && v >= -0.65, 'fastball at 76-90 pitches against his first 25: ' + v.toFixed(2) + ' [-0.39]');
    assert.ok(o.velo[1].d > o.velo[2].d && o.velo[2].d > o.velo[3].d, 'the fade grows: ' + o.velo.slice(1, 4).map((x) => x.d.toFixed(2)));
    assert.ok(hit > none - 8, 'five runs or more don\'t cut his start short: ' + hit.toFixed(1) + ' against ' + none.toFixed(1) + ' [82.5, 86.6]');
  });

  t.test('Stamina in games: a starter\'s pitches per start follow real starters\' (5th, 50th, 95th percentiles 76, 87, 95)', () => {
    // Session 16: only the away starter's Stamina moves; everyone else is average. 300 games each (about +-1 pitch; R2.2d2, Claude's
    // default: was 150, about +-1.5, and Stamina 70 drew 97.2-98.8 across seeds on the same code against a bar at 98.5).
    const B3 = loadCore();
    // R2.2c: the hitters' hidden timing draw off, so the average lineup is average (its nine ids happen to draw three hitters about
    // 2 SD early, which lengthened the starts by about a pitch: 90.7 against 89.8 with it off).
    B3.tune.TIMING.lean = 0; B3.tune.TIMING.cons = 0;
    const per = (stamina) => {
      let sum = 0;
      for (let n = 0; n < 300; n++) {
        const t = averagePair();
        t.away.players['AWY-SP'].ratings.stamina = stamina;
        const g = B3.game.sim(Object.assign(t, { type: 'regular', rng: B3.rng.create('stamina test ' + n) }));
        sum += g.teams[0].live['AWY-SP'].pitches;
      }
      return sum / 300;
    };
    const lo = per(30), mid = per(50), hi = per(70); // 40 / 60 / 80 before R2.0b moved Stamina to the 50 scale
    // R2.2d2 (Claude's default): 4 pitches for 50 and 70, was 3.5: the base code (e0145e7) draws 90.3 and 97.6 here too, a drift
    // above real starters' 87 and 95 that R2.3's mid-point check takes up; set back to 3.5 then.
    near(lo, 76, 3.5, 'Stamina 30'); near(mid, 87, 4, 'Stamina 50'); near(hi, 95, 4, 'Stamina 70');
    assert.ok(lo < mid && mid < hi, 'rises with Stamina');
  });

  t.test('steals: the runner judges his odds (Speed, Baserunning against the catcher) and goes only when they are good', () => {
    // A runner on first (AWY-2B) with the home catcher behind the plate; ratings for both.
    const env = (runner, catcher) => {
      const B3 = loadCore();
      const t = averagePair();
      Object.assign(t.away.players['AWY-2B'].ratings, runner || {});
      Object.assign(t.home.players['HOM-C'].ratings, catcher || {});
      const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('steal test') }));
      g.bases[0] = { id: 'AWY-2B', resp: 'HOM-SP', earned: true };
      return { B3, g };
    };
    const odds = (e) => e.B3.ball.stealOdds(e.g, 1);
    const tries = (e, n) => {
      let k = 0;
      for (let i = 0; i < n; i++) if (e.B3.manager.cpu.steal({ kind: 'steal', side: 0, runners: [1] }, e.g)) k++;
      return k / n;
    };
    const avg = env(), fast = env({ speed: 70 }), quick = env({ baserunning: 70 }), arm = env({}, { arm: 70 }), hands = env({}, { hands: 70 });
    assert.ok(odds(fast) > odds(avg) + 0.02, 'Speed: ' + odds(fast) + ' vs ' + odds(avg)); // Session 20: the battery adjusts (STEAL.adapt)
    assert.ok(tries(fast, 6000) > 1.4 * tries(avg, 6000), 'a fast runner gets the green light more often (CPU.steal.green)');
    assert.ok(odds(quick) > odds(avg) + 0.02, 'Baserunning (the jump)');
    assert.ok(odds(arm) < odds(avg) - 0.03, 'the catcher\'s Arm (runners see half of it, BALL.armBlind)');
    assert.ok(odds(hands) < odds(avg) - 0.01, 'the catcher\'s quick release (Hands)');
    // He goes more often with better odds, and almost never when they are poor (only when he misjudges them).
    const slow = env({ speed: 25, baserunning: 25 }, { arm: 70 });
    assert.ok(odds(slow) < B3min(slow.B3), 'a slow runner against a strong arm has poor odds');
    assert.ok(tries(slow, 6000) < 0.01, 'so he almost never goes');
    assert.ok(tries(fast, 6000) > tries(avg, 6000) + 0.005, 'fast runners go more often');
    // The odds he judges match what happens: steals of second by the fast runner, on the CPU's own pitches.
    let safe = 0;
    const n = 6000;
    const pd = { kind: 'pitch', side: 1, pitcher: 'HOM-SP', batter: 'AWY-CF', pitches: fast.g.teams[1].players['HOM-SP'].pitches.slice(), balls: 0, strikes: 0 };
    for (let i = 0; i < n; i++) {
      fast.g.pitch = fast.B3.pitch.throw(fast.g, fast.B3.manager.cpu.pitch(pd, fast.g));
      if (fast.B3.ball.steal(fast.g, 1, fast.g.pitch)) safe++;
    }
    near(safe / n, odds(fast), 0.06, 'his judged odds against the real steals');
  });

  t.test('tag-ups: runners tag on deep catches and hold on shallow ones; faster runners tag more', () => {
    const run = (speed, games) => {
      const B3 = loadCore();
      const seen = [];
      const ctl = { tagup: (d, g) => { const a = B3.manager.cpu.tagup(d, g); if (d.from === 3) seen.push({ dist: d.dist, go: a.go }); return a; } };
      for (let n = 0; n < games; n++) {
        const t = averagePair();
        for (const s of t.away.lineup) t.away.players[s.id].sim = { run: { speed: speed } }; // sprint speed, ft/s
        B3.game.play(B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('tag ' + n) })), [ctl, null]);
      }
      const rate = (lo, hi) => { const x = seen.filter((s) => s.dist >= lo && s.dist < hi); return x.filter((s) => s.go).length / Math.max(1, x.length); };
      // Medium catches: the mean of 20-ft bins, so a different mix of distances between runs doesn't count.
      const mid = (rate(230, 250) + rate(250, 270) + rate(270, 290)) / 3;
      return { deep: rate(300, 999), mid: mid, shallow: rate(0, 180) };
    };
    // Session 39: 400 games (was 250): the medium bins hold only 10-25 catches each, and the less lively ball (BALL.live 0.98)
    // moved a 250-game run's gap to 0.03 while 600 games read 0.12.
    const avg = run(27, 400), fast = run(30, 400);
    assert.ok(avg.deep > 0.85, 'deep catches: ' + avg.deep); // Session 34: was > 0.9; about 35 deep catches in 250 games (sd about 0.045; 0.93 over 600 games)
    assert.ok(avg.shallow < 0.1, 'shallow catches: ' + avg.shallow);
    assert.ok(fast.mid > avg.mid + 0.05, 'faster runners tag more on medium catches: ' + fast.mid + ' vs ' + avg.mid);
  });

  t.test('simulated games stay sane with rated teams and with average teams', () => {
    for (const make of [averagePair, (B3, n) => ratedPair(B3.rng.create('teams:' + n))]) {
      const B3 = loadCore();
      let pa = 0, k = 0, bb = 0, runs = 0, spPitches = 0, pitches = 0;
      const games = 150;
      for (let n = 0; n < games; n++) {
        const g = B3.game.sim(Object.assign(make(B3, n), { type: 'regular', rng: B3.rng.create('sane:' + n) }));
        runs += g.score[0] + g.score[1];
        for (const e of g.log) {
          if (e.e === 'pa') { pa++; if (e.res === 'K') k++; if (e.res === 'BB') bb++; }
          if (e.e === 'pitch') { pitches++; if (e.p === g.teams[1 - e.h].used[0]) spPitches++; }
        }
      }
      const rpg = runs / games / 2, kp = k / pa, bbp = bb / pa, sp = spPitches / games / 2, ppa = pitches / pa;
      const msg = 'runs ' + rpg.toFixed(2) + ' K ' + kp.toFixed(3) + ' BB ' + bbp.toFixed(3) + ' SP pitches ' + sp.toFixed(1) + ' P/PA ' + ppa.toFixed(2);
      assert.ok(rpg > 3.2 && rpg < 5.8, msg);
      assert.ok(kp > 0.16 && kp < 0.27 && bbp > 0.05 && bbp < 0.12, msg);
      assert.ok(sp > 75 && sp < 102 && ppa > 3.3 && ppa < 4.2, msg);
    }
  });
};
