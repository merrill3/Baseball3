// Balls in play, steals and tag-ups (M1 step 1.2, task 7). The flight's distances, the wall, foul
// ground, and each fielding and running hook moving its own numbers. B3.ball is called directly on a
// game waiting at its first pitch, with runners placed by hand, so only the hook under test changes.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const { pair } = require('../lib/testteams');

const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, (msg || '') + ': ' + a.toFixed(3) + ' is not within ' + tol + ' of ' + b);
const more = (a, b, by, msg) => assert.ok(a > b + by, (msg || '') + ': ' + a.toFixed(3) + ' is not more than ' + b.toFixed(3) + ' by ' + by);
const HITS = ['1B', '2B', '3B', 'HR'];
const INFIELD = ['P', 'C', '1B', '2B', '3B', 'SS'];
const D2R = Math.PI / 180;

// Real batted balls: the contacts of 120 simulated games (both sides, every batter), made once.
let CONTACTS = null;
const contacts = () => CONTACTS || (CONTACTS = contactsOf(120, 'ball contacts '));
function contactsOf(games, seed) {
  const B3 = loadCore();
  const out = [];
  const inPlay = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, steal) { out.push({ ev: c.ev, la: c.la, sp: c.sp, pull: c.pull }); return inPlay(g, c, steal); }; // Session 24: with pull (the hook and slice)
  for (let n = 0; n < games; n++) B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create(seed + n) }));
  return out;
}
const fair = () => contacts().filter((c) => Math.abs(c.sp) <= 45);
const grounders = () => fair().filter((c) => c.la < 10);

// A game at its first pitch: the away side bats (AWY-CF, a left-handed hitter, is up), the home side
// fields. opts: { fld: { pos: {...} }, run: { id: {...} }, bases: [id or null x3], outs }.
// fld.all and run.all apply to every fielder or every away player.
function setup(opts, seed) {
  opts = opts || {};
  const B3 = loadCore();
  if (opts.tune) opts.tune(B3); // a change to B3.tune for this test (Session 20)
  const t = pair();
  const fld = opts.fld || {}, run = opts.run || {};
  for (const id in t.home.players) {
    const pos = id === 'HOM-SP' ? 'P' : id.slice(4);
    const f = Object.assign({}, fld.all || {}, fld[pos] || {});
    if (Object.keys(f).length) t.home.players[id].sim = { fld: f };
  }
  for (const id in t.away.players) {
    const r = Object.assign({}, run.all || {}, run[id] || {});
    if (Object.keys(r).length) t.away.players[id].sim = { run: r };
  }
  const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create(seed || 'ball test') }));
  const place = () => {
    g.outs = opts.outs || 0;
    g.bases = (opts.bases || [null, null, null]).map((id) => (id ? { id: id, resp: 'HOM-SP', earned: true } : null));
  };
  place();
  return { B3, g, place };
}

// Every contact through B3.ball.inPlay with the same runners and outs before each one.
function plays(env, list, steal) {
  const out = [];
  for (const c of list) {
    env.place();
    const st = steal ? steal.map((from) => ({ from: from, runner: env.g.bases[from] })) : null;
    out.push({ c: c, p: env.B3.ball.inPlay(env.g, c, st) });
  }
  return out;
}
const rate = (rows, f) => rows.filter(f).length / rows.length;
const isHit = (x) => HITS.indexOf(x.p.code) >= 0;
const atPos = (POS, k) => { const o = {}; for (const pos in POS) o[pos] = { [k]: POS[pos] }; return o; };

module.exports = function (t) {
  t.test('flight: 100 mph at 28 degrees carries about 383 ft (Session 23: Statcast 2024, 30 balls at 98.5-101.5 mph and 26-30 degrees within 15 degrees of center: 382.6 ft); carry grows with exit speed; the spin bends a ball to the side it goes', () => {
    const B3 = loadCore();
    B3.tune.BALL.live = 1; // 2024's ball, the one fitted (Session 22: the league's ball is livelier, BALL.live)
    near(B3.ball.flight({ ev: 100, la: 28, sp: 0 }).land.r, 383, 8, '100 mph at 28 degrees');
    // The bend (R2.4's joint build, state.md 507 and 512; it replaces Session 23's hook, which made low pulled liners drop 25+ ft sooner
    // and left high ones alone): spin leans with the direction, so a ball to either side curves toward its own line and carries less than
    // one hit a little to the pull side, and one the other way loses more than one pulled.
    const fl = (la, pull) => B3.ball.flight({ ev: 95, la: la, sp: -pull, pull: pull }), way = (p) => Math.atan2(p.land.x, p.land.y) / D2R;
    for (const la of [14, 28]) {
      assert.ok(fl(la, 12).land.r > fl(la, 40).land.r + 8 && fl(la, 40).land.r > fl(la, -40).land.r + 8, la + ' degrees: straight, pulled, the other way ' + [12, 40, -40].map((p) => fl(la, p).land.r.toFixed(0)));
      assert.ok(way(fl(la, 40)) < -41 && way(fl(la, -30)) > 32, la + ' degrees: a pulled ball hooks and one the other way slices: ' + way(fl(la, 40)).toFixed(1) + ', ' + way(fl(la, -30)).toFixed(1));
    }
    // Session 64 (owner's choice, reversing Session 22's livelier ball): the league's ball is 2024's, so it carries the same.
    const L = loadCore();
    assert.strictEqual(L.tune.BALL.live, 1, 'the league plays 2024\'s ball');
    assert.strictEqual(L.ball.flight({ ev: 100, la: 28, sp: 0 }).land.r, B3.ball.flight({ ev: 100, la: 28, sp: 0 }).land.r, 'the league ball carries as 2024\'s');
    let last = 0;
    for (let ev = 70; ev <= 110; ev += 5) {
      const r = B3.ball.flight({ ev: ev, la: 28, sp: 20 }).land.r;
      assert.ok(r > last + 5, ev + ' mph carries farther than ' + (ev - 5) + ' mph');
      last = r;
    }
    // A line drive lands sooner than a fly ball at the same speed, and a pop-up hangs longest.
    const at = (la) => B3.ball.flight({ ev: 95, la: la, sp: 0 }).land.t;
    assert.ok(at(15) < at(30) && at(30) < at(60), 'hang time grows with launch angle');
    // A grounder bounces and rolls to a stop.
    const gb = B3.ball.flight({ ev: 85, la: -5, sp: 5 });
    assert.ok(gb.land.r < 30 && gb.stop && gb.stop.r > 150 && !gb.hr, 'a grounder rolls on');
  });

  t.test('home runs only over the wall; every other fair ball stays inside the fence', () => {
    const B3 = loadCore();
    const F = B3.data.FIELD;
    let hrs = 0, walls = 0;
    for (let ev = 85; ev <= 115; ev += 3) {
      for (let la = 12; la <= 46; la += 2) {
        for (let sp = -44; sp <= 44; sp += 8) {
          const p = B3.ball.flight({ ev: ev, la: la, sp: sp });
          if (p.hr) {
            hrs++;
            assert.ok(p.hr.h > F.wall, 'a home run clears the wall: ' + ev + '/' + la + '/' + sp);
            assert.ok(!p.wall, 'a home run never hits the wall');
          } else {
            // (The fence where the ball is: since state.md 513 a ball bends, so it isn't the fence it started toward. Fair balls: a foul
            // one is dead in the stands.)
            if (p.fair) for (const q of p.pts) assert.ok(q[4] <= B3.data.fenceAt(Math.atan2(q[1], q[2]) / D2R) + 0.5, 'in play inside the fence: ' + ev + '/' + la + '/' + sp + ' at ' + q[4].toFixed(1) + ' ft');
            // Off the wall below its top, or after a bounce (no ground-rule doubles in M1).
            if (p.wall) { walls++; assert.ok(p.wall.h <= F.wall + 1e-9 || (p.land && p.land.t <= p.wall.t), 'a ball off the wall is under its top'); }
          }
        }
      }
    }
    assert.ok(hrs > 200 && walls > 50, 'the grid has home runs (' + hrs + ') and balls off the wall (' + walls + ')');
    // In games, home runs come only from balls that carry past the fence.
    const env = setup();
    for (const x of plays(env, fair())) {
      if (x.p.code !== 'HR') continue;
      const p = B3.ball.flight(x.c);
      assert.ok(p.hr, 'a home run in play is a flight over the wall');
    }
  });

  t.test('the flight is the one the joint build measured: 400 balls with their own draws, four parks (state.md 515, 517)', () => {
    // fixtures/flight-a3.json: 513's 400 contacts, flown again on the copy that plays 516's a3 (tools/lib/audit/r24-04jb5/copy.sh).
    // Stops, wall times and end points recorded again for 521a's arm E2 (the grass past the infield now takes turf and drag, so balls
    // stop and reach the wall elsewhere). No landing, homer or fair call moved (state.md 522).
    const B3 = loadCore(), r6 = (x) => (x === null || x === undefined ? null : x);
    const eq = (a, b, m) => { if (a === null || b === null) assert.strictEqual(a, b, m); else assert.ok(Math.abs(a - b) < 2e-4, m + ': ' + a + ' for ' + b); };
    let fair = 0;
    for (const [c, pk, e] of require('./fixtures/flight-a3.json')) {
      const f = B3.ball.flight(c, pk ? B3.teams.park(pk) : undefined), q = f.pts[f.pts.length - 1], m = JSON.stringify(c) + ' ' + pk;
      eq(f.land ? f.land.t : null, e.land ? e.land[0] : null, m); eq(f.land ? f.land.r : null, e.land ? e.land[1] : null, m);
      for (const k of ['hr', 'wall', 'stop']) eq(r6(f[k] && f[k].t), e[k], k + ' ' + m);
      assert.strictEqual(f.fair, e.fair, m); eq(q[1], e.end[0], m); eq(q[2], e.end[1], m);
      if (e.fair) fair++;
    }
    assert.ok(fair > 150 && fair < 350, 'fair and foul both: ' + fair);
    // Each draw moves the ball; without draws it flies at z = 0.
    const land = (o) => { const p = B3.ball.flight(Object.assign({ ev: 100, la: 28, sp: 10, pull: -10, L: false, aa: 12 }, o)).land; return [p.x, p.y].join(); };
    for (const k of ['spinZ', 'cutZ', 'dragZ', 'airZ']) { assert.notStrictEqual(land({ [k]: 1 }), land({}), k); assert.strictEqual(land({ [k]: 0 }), land({}), k + ' at 0'); }
  });

  t.test('no fielder catches a ball after it has touched the wall (state.md 521a)', () => {
    const env = setup({}, 'wall balls'), r = env.g.rng, list = [];
    for (let i = 0; i < 6000; i++) list.push({ ev: r.range(88, 108), la: r.range(15, 45), sp: r.range(-44, 44) });
    let walled = 0, caught = 0;
    for (const x of plays(env, list)) {
      const f = env.B3.ball.flight(x.c);
      if (!f.wall || f.hr) continue;
      walled++;
      const at = x.p.meta && x.p.meta.catchT;
      if (at === undefined) continue;
      caught++; // catchT is kept to the hundredth
      assert.ok(at <= f.wall.t + 0.006, 'caught at ' + at + ' s, at the wall at ' + f.wall.t);
    }
    assert.ok(walled > 100 && caught > 0, 'balls that reach the wall, some caught first: ' + walled + ', ' + caught);
  });

  t.test('foul flies are caught only in foul ground, fair balls only in fair ground', () => {
    const env = setup({}, 'foul flies');
    const r = env.g.rng;
    const list = [];
    for (let i = 0; i < 3000; i++) {
      const side = r.chance(0.5) ? 1 : -1;
      list.push({ ev: r.range(55, 95), la: r.range(15, 80), sp: side * r.range(46, 140) });
    }
    let caught = 0, inFoul = 0, back = 0;
    for (const x of plays(env, list)) {
      if (x.p.foul) continue;
      // One that bends back over the line and lands fair is an ordinary fair ball (state.md 513), so it can be a hit.
      if (env.B3.ball.flight(x.c).fair) { back++; assert.ok(Math.abs(x.c.sp) <= 57 || x.c.la > 70, 'back over the line from near it: ' + x.c.sp); continue; }
      caught++;
      assert.ok(['FO', 'PO', 'LO', 'E'].indexOf(x.p.code) >= 0, 'a foul ball in play is a catch or a drop: ' + x.p.code);
      if (x.p.code === 'E') continue;
      const at = x.p.meta.catchAt;
      const off = Math.abs(Math.atan2(at[0], at[1])) / D2R;
      if (off > 45 || at[1] < 0) { inFoul++; continue; }
      // Since state.md 513 a ball bends: one that starts foul can come back over the line and be caught fair, from no more than 12 degrees
      // out, or a pop-up by the plate from any side.
      assert.ok(Math.abs(x.c.sp) <= 57 || Math.hypot(at[0], at[1]) < 40, 'caught in fair ground, it started near the line: ' + x.c.sp + ' at ' + JSON.stringify(at));
    }
    assert.ok(caught > 150 && caught < 2400, 'some foul flies are caught, not all: ' + caught);
    assert.ok(inFoul > 0.9 * caught, 'nearly all of them in foul ground: ' + inFoul + ' of ' + caught);
    assert.ok(back < 0.05 * list.length, 'few come back fair: ' + back);
    // Fair by direction and by where it comes down: a pop-up straight up can drift back behind the plate
    // on its backspin, and lands foul (step 1.4).
    const env2 = setup();
    for (const x of plays(env2, fair().filter((c) => env2.B3.ball.flight(Object.assign({}, c, { L: true })).fair))) {
      if (!x.p.caught) continue;
      const at = x.p.meta.catchAt;
      // Within 0.2 ft of the lines counts (Session 22: with the livelier ball a pop-up straight up was caught 0.3 inches behind
      // the point of the plate; Session 37, with the ball's drag x 0.964, one at 85.7 degrees 1.5 inches behind it).
      // state.md 513: backspin now bends a pop-up more, so one by the plate can be caught up to a foot and a half behind the lines on its way
      // back to a fair landing (80 degrees, 79 mph: 0.9 ft). Within 5 ft of the plate only; 0.2 ft still holds everywhere else.
      assert.ok((Math.abs(at[0]) - at[1]) / Math.SQRT2 <= (Math.hypot(at[0], at[1]) < 5 ? 1.5 : 0.2), 'a fair ball is caught in fair ground: ' + JSON.stringify(x.c) + ' at ' + JSON.stringify(at));
    }
  });

  t.test('a foul fly dropped is a foul and an error, the batter still up and the runners back (state.md 517)', () => {
    const env = setup({ bases: ['AWY-SS', null, 'AWY-2B'], tune: (B3) => { B3.tune.ERR.fly = 9; } }, 'dropped foul'), r = env.g.rng, list = []; // every routine fly is dropped
    for (let i = 0; i < 2500; i++) list.push({ ev: r.range(55, 95), la: r.range(15, 80), sp: (r.chance(0.5) ? 1 : -1) * r.range(30, 120) });
    let foul = 0, fair = 0;
    for (const x of plays(env, list)) {
      const e = x.p.script.events.find((q) => q.e === 'error');
      if (!e || x.p.script.events.some((q) => q.e === 'field' && q.t <= e.t && q.pos !== e.pos)) { assert.ok(!x.p.err || !x.p.foul, 'an error with no drop'); continue; }
      const b = x.p.script.ball.find((q) => q[0] >= e.t - 0.006), out = Math.abs(b[1]) > b[2] + 0.17;
      if (x.p.foul) { foul++; assert.ok(out && x.p.err === e.pos && x.p.batter === undefined, 'dropped over foul ground: ' + JSON.stringify(b)); assert.ok(x.p.script.runners.length === 2 && x.p.script.runners.every((q) => q.end === null), 'the runners stay'); }
      else if (x.p.code === 'E') { fair++; assert.ok(!out, 'an error that puts the batter on is over fair ground: ' + JSON.stringify(b)); }
    }
    assert.ok(foul > 100 && fair > 100, 'both are seen: ' + foul + ', ' + fair);
  });

  // The foul-ground rule (owner's choice: the real foul rules; state.md 517). A ball that comes down short of first or third is judged by
  // where the ball is, never the fielder: when it is first touched, or settles, or passes the base. Past the base, by where it lands.
  t.test('fair or foul by where the ball is: touched or settled short of the bases, passing the base, or landing past it', () => {
    const env = setup({}, 'fair or foul'), r = env.g.rng, list = [], n = {}, add = (k) => { n[k] = (n[k] || 0) + 1; };
    for (let i = 0; i < 9000; i++) list.push({ ev: r.range(25, 108), la: r.range(-60, 45), sp: (r.chance(0.5) ? 1 : -1) * r.range(36, 60) });
    const isIn = (q) => Math.abs(q[0]) <= q[1] + 0.17, past = (q) => (q[1] + Math.abs(q[0])) / Math.SQRT2 >= 90;
    for (const x of plays(env, list)) {
      if (x.p.caught || x.p.code === 'E' && !x.p.script.events.some((e) => e.e === 'field')) continue; // in the air: the test above
      const f = env.B3.ball.flight(x.c, env.g.park), ev = x.p.script.events, say = JSON.stringify(x.c) + ' ' + (x.p.foul ? 'foul' : x.p.code);
      if (f.hr || f.wall && (!f.land || f.wall.t < f.land.t)) { assert.ok(!x.p.foul, 'over or off the fence inside the line: ' + say); continue; } // fair where it reached the fence
      const at = (t) => { let k = 0; while (k < f.pts.length - 1 && f.pts[k + 1][0] <= t + 1e-6) k++; return [f.pts[k][1], f.pts[k][2]]; };
      const e = ev.find((q) => q.e === (x.p.foul ? 'foul' : 'field')), t = e ? e.t : Infinity;
      if (!f.short && f.land && t >= f.land.t - 0.011) { // it came down past the bases, or behind the plate, before anyone had it
        assert.ok(!!x.p.foul === !(f.land.y >= 0 && isIn([f.land.x, f.land.y])), 'past the base, by where it lands: ' + say); add(x.p.foul ? 'lands foul' : 'lands fair');
      } else if (f.short && t >= f.decided - 0.011) { // untouched until it passed the base or stopped
        assert.ok(!!x.p.foul === !f.fair, 'untouched, by where it passes the base or stops: ' + say);
        add((f.stop && f.decided >= f.stop.t - 1e-6 && !past(at(f.decided)) ? 'settles ' : 'passes ') + (x.p.foul ? 'foul' : 'fair'));
      } else { // first touched short of the base, or in the air
        assert.ok(!!x.p.foul === !isIn(at(t)), 'touched, by where the ball is: ' + say + ' at ' + at(t)); add('touched ' + (x.p.foul ? 'foul' : 'fair') + (f.fair === !x.p.foul ? '' : ', against its roll'));
      }
    }
    for (const k of ['lands foul', 'lands fair', 'passes foul', 'passes fair', 'settles foul', 'settles fair', 'touched foul', 'touched fair']) assert.ok(n[k] >= 5, k + ' is seen: ' + JSON.stringify(n));
  });

  t.test('Range (first step and route) turns more balls in play into outs', () => {
    const POS = loadCore().tune.POS;
    const react = (d) => { const o = {}; for (const pos in POS) o[pos] = { react: Math.max(0.05, POS[pos][0] + d) }; return o; };
    const good = Object.assign(react(-0.08), {}); for (const pos in good) good[pos].route = 1.0;
    const poor = Object.assign(react(0.08), {}); for (const pos in poor) poor[pos].route = 0.84;
    const list = fair();
    const hits = (fld) => rate(plays(setup({ fld: fld }), list).filter((x) => x.p.code !== 'HR'), isHit);
    const g = hits(good), p = hits(poor), a = hits({});
    more(a, g, 0.015, 'great range takes away hits');
    more(p, a, 0.015, 'poor range gives up hits');
    // Range at one position shows up there: a quick shortstop makes more plays.
    const ss = (fld) => rate(plays(setup({ fld: fld }), grounders()), (x) => x.p.fielder === 'SS' && !isHit(x) && x.p.code !== 'E');
    more(ss({ SS: { react: 0.12, route: 1.0 } }), ss({ SS: { react: 0.4, route: 0.84 } }), 0.01, 'shortstop outs');
  });

  t.test('outfielders (state.md 515, 517): the way back and the fence cost them deep balls, slower legs cost them all', () => {
    const B3 = loadCore(), L = B3.tune.BALL.legs, far = (c, a, b) => { const f = B3.ball.flight(c); return !f.hr && f.land && f.land.r > a && f.land.r < b; };
    const air = fair().filter((c) => c.la >= 15), deep = air.filter((c) => far(c, 340, 420)), all = air.filter((c) => far(c, 200, 420));
    // Five samples of the fielding draws, not one: at 521a's E2 one sample's gain from the way back ran .001 to .066 (20 samples'
    // mean .035, before it .026), so one could miss the limit by luck (state.md 522). The limits are the same.
    const one = (list, legs, seed) => rate(plays(setup({ tune: (B) => Object.assign(B.tune.BALL.legs, legs) }, seed), list), (x) => x.p.caught && ['LF', 'CF', 'RF'].indexOf(x.p.fielder) >= 0);
    const out = (list, legs) => [undefined, 'deep 2', 'deep 3', 'deep 4', 'deep 5'].reduce((sum, seed) => sum + one(list, legs, seed) / 5, 0);
    const now = out(deep, {});
    assert.ok(deep.length > 200, deep.length + ' deep balls');
    more(out(deep, { wall: 0 }), now, 0.01, 'without the fence\'s slowing they catch more');
    more(out(deep, { back: 0 }), now, 0.01, 'without the way back\'s cost they catch more');
    more(out(all, {}), out(all, { top: L.top - 3 }), 0.02, 'slower legs catch less');
  });

  t.test('two at second (state.md 514, 517): a quicker feed and a quicker turn make more double plays', () => {
    const list = grounders(), dp = (two) => rate(plays(setup({ bases: ['AWY-SS', null, null], tune: (B3) => Object.assign(B3.tune.BALL.two, two) }), list), (x) => x.p.code === 'DP');
    const now = dp({});
    more(now, dp({ feed: 0, run: 1 }), 0.005, 'the feed'); more(dp({ pivot: 0.4 }), now, 0.03, 'the turn');
  });

  t.test('Hands: fewer errors; a quick release turns more double plays', () => {
    // R2.4 step 3: a sample of its own, 480 games (it was the 120 every test here shares: about 60 errors, so a sound engine could miss
    // the limits by luck; tools/lib/audit/r24-03/testsamples.js). The limits are the same.
    const list = contactsOf(480, 'hands contacts ').filter((c) => Math.abs(c.sp) <= 45);
    const errors = (h) => rate(plays(setup({ fld: { all: { hands: h } } }), list), (x) => x.p.code === 'E');
    const sure = errors(0.4), avg = errors(1), stone = errors(2.5);
    assert.ok(sure < avg * 0.6 && stone > avg * 1.8, 'errors scale with Hands: ' + [sure, avg, stone].map((x) => x.toFixed(4)).join(', '));
    // R2.3r2 (state.md 300, Tests changed): reaching on an error cut by name (grounders and throws x0.48, flies x0.25), so
    // about 0.95% of fair balls in play, with the old bar's share of slack (0.7 of 2 -> 0.33 of 0.95). Was 2 +- 0.7.
    near(avg * 100, 0.95, 0.33, 'about 0.95% of fair balls in play are reached on errors (r1, state.md 290: MLB 0.21-0.23 a team-game)');
    const dp = (rel) => rate(plays(setup({ fld: { all: { release: rel } }, bases: ['AWY-SS', null, null] }), grounders()), (x) => x.p.code === 'DP');
    more(dp(0.15), dp(0), 0.02, 'double plays with a quick release');
  });

  t.test('R2.3r2: an outfielder\'s error on a hit moves the batter and every runner one base more; the hit stays a hit', () => {
    const list = fair();
    const on = (B3) => { B3.tune.ERR.adv = 1; };
    const off = plays(setup({ tune: (B3) => { B3.tune.ERR.adv = 0; }, bases: ['AWY-SS', null, null] }), list);
    const withErr = plays(setup({ tune: on, fld: { all: { hands: 1 } }, bases: ['AWY-SS', null, null] }), list);
    let n = 0;
    for (const x of withErr) {
      if (!x.p.err || x.p.code === 'FC') continue; // a relay's error, below
      n++;
      assert.ok(['LF', 'CF', 'RF'].indexOf(x.p.err.pos) >= 0 && x.p.err.pos === x.p.fielder, 'only the outfielder who fielded the hit');
      assert.ok(['1B', '2B', '3B'].indexOf(x.p.code) >= 0, 'the play keeps a hit code: ' + x.p.code);
      const hb = ['', '1B', '2B', '3B'].indexOf(x.p.code);
      assert.ok(x.p.batter === hb + 1, 'the batter one base past the hit: ' + x.p.code + ' to ' + x.p.batter);
      assert.ok(x.p.err.adv.indexOf(0) >= 0 && (x.p.err.adv.indexOf(1) >= 0 || x.p.runners[0] === 4), 'the batter and the runner listed (unless the runner had already scored)');
      assert.ok(x.p.runners[0] > x.p.batter || x.p.runners[0] === 4, 'no one passes the runner ahead');
    }
    assert.ok(n > 100, 'errors on outfield hits with ERR.adv at 1: ' + n);
    assert.ok(off.every((x) => !x.p.err), 'no advance-only error without ERR.adv');
    // The relay: with a runner on first, a ground-ball force with a relay throw that goes astray stands as a fielder's choice.
    const rel = plays(setup({ tune: on, bases: ['AWY-SS', null, null] }), grounders()).filter((x) => x.p.err && INFIELD.indexOf(x.p.err.pos) >= 0);
    assert.ok(rel.length > 20, 'relay errors: ' + rel.length);
    for (const x of rel) {
      assert.ok(x.p.code === 'FC' && INFIELD.indexOf(x.p.err.pos) >= 0, 'a relay error is an infielder\'s, on a fielder\'s choice: ' + x.p.code + ' ' + x.p.err.pos);
      assert.ok(x.p.batter === 2, 'the batter takes second on the relay error');
    }
  });

  t.test('Arm: more runners thrown out and fewer extra bases taken', () => {
    const OF = { LF: {}, CF: {}, RF: {} };
    const arm = (mph) => { const o = {}; for (const pos in OF) o[pos] = { arm: mph }; return o; };
    // Tag-ups from third on balls caught in the outfield.
    const deep = fair().filter((c) => c.la >= 20 && c.la <= 45);
    const tags = (mph) => {
      const env = setup({ fld: arm(mph), bases: [null, null, 'AWY-SS'] });
      let safe = 0, n = 0;
      for (const x of plays(env, deep)) {
        if (!x.p.caught || ['LF', 'CF', 'RF'].indexOf(x.p.fielder) < 0 || x.p.meta.dist > 300) continue;
        env.place();
        n++;
        if (env.B3.ball.tagup(env.g, x.p, 3)) safe++;
      }
      return safe / n;
    };
    more(tags(75), tags(97), 0.08, 'tag-ups from third on catches inside 300 ft');
    // Runners on second scoring on a single.
    const scores = (mph) => {
      const rows = plays(setup({ fld: arm(mph), bases: [null, 'AWY-SS', null] }), fair()).filter((x) => x.p.code === '1B' && ['LF', 'CF', 'RF'].indexOf(x.p.fielder) >= 0);
      return rate(rows, (x) => x.p.runners[1] === 4);
    };
    more(scores(75), scores(97), 0.05, 'runners from second scoring on a single');
  });

  t.test('steals: catcher Arm and quick release against the runner\'s Speed and jump', () => {
    const safe = (opts) => {
      const env = setup(Object.assign({ bases: ['AWY-SS', null, null] }, opts));
      let s = 0;
      for (let i = 0; i < 3000; i++) { env.place(); if (env.B3.ball.steal(env.g, 1, { ms: 420 })) s++; }
      return s / 3000;
    };
    const base = safe({});
    more(base, safe({ fld: { C: { arm: 88, release: 0.15 } } }), 0.08, 'a strong, quick catcher');
    more(safe({ fld: { C: { arm: 72 } } }), base, 0.05, 'a weak-armed catcher');
    more(safe({ run: { 'AWY-SS': { speed: 30 } } }), base, 0.02, 'a fast runner');
    // Session 20: the battery makes up STEAL.adapt of a runner's Speed edge; without it his edge is several times bigger.
    const flat = (speed) => safe({ run: { 'AWY-SS': { speed: speed } }, tune: (B3) => { B3.tune.STEAL.adapt = 0; } });
    more(flat(30) - flat(27.5), 2.5 * (safe({ run: { 'AWY-SS': { speed: 30 } } }) - base), 0, 'the battery adjusts to a fast runner');
    more(safe({ run: { 'AWY-SS': { jump: 0 } } }), safe({ run: { 'AWY-SS': { jump: 0.35 } } }), 0.15, 'a good jump (Baserunning)');
    assert.ok(base > 0.5 && base < 0.95, 'an average steal of second is usually safe: ' + base.toFixed(3));
  });

  t.test('step 7b2r2 (levers, off): the lead at contact, a full count with two out, a tag on a high fly', () => {
    const c = { ev: 95, la: 3, sp: 10 }, on = (B3) => { B3.tune.BALL.contactLead = { at: [13.5, 17.2], per: [1, 1], walk: [2.5, 2.3] }; B3.tune.BALL.fullGo = true; B3.tune.CPU.tagup.anyFly = true; };
    const none = (B3) => { B3.tune.BALL.contactLead = null; B3.tune.BALL.fullGo = false; B3.tune.CPU.tagup.anyFly = false; };
    const off = setup({ bases: ['AWY-SS', 'AWY-2B', null], tune: none }), lev = setup({ bases: ['AWY-SS', 'AWY-2B', null], tune: on });
    const lead = (env, id, st) => { env.place(); const q = env.B3.ball.inPlay(env.g, c, st || null).script.runners.find((r) => r.id === id).path[0], b = env.B3.data.FIELD.bases[id === 'AWY-SS' ? 1 : 2]; return Math.hypot(q[1] - b[0], q[2] - b[1]); };
    near(lead(off, 'AWY-SS'), 18, 0.2, 'off first today'); near(lead(off, 'AWY-2B'), 26, 0.2, 'off second today');
    near(lead(lev, 'AWY-SS'), 16, 0.2, 'off first, on'); near(lead(lev, 'AWY-2B'), 19.5, 0.2, 'off second, on');
    // A steal sees neither: the same odds, and a runner off with the pitch is as far along.
    for (const b of [1, 2]) assert.strictEqual(lev.B3.ball.stealOdds(lev.g, b), off.B3.ball.stealOdds(off.g, b));
    const both = (env) => [{ from: 0, runner: env.g.bases[0] }, { from: 1, runner: env.g.bases[1] }];
    const sent = (env, id) => { env.place(); const g = env.g, st = both(env), q = env.B3.ball.inPlay(g, c, st).script.runners.find((r) => r.id === id).path[0]; return q.slice(1).join(); };
    for (const id of ['AWY-SS', 'AWY-2B']) assert.strictEqual(sent(lev, id), sent(off, id));
    // Two out and a full count: the forced runners go, nobody else, and only then.
    const go = (env, bases, outs, balls) => { const g = env.g; g.outs = outs; g.balls = balls; g.strikes = 2; g.steal = null; g.bases = bases.map((id) => (id ? { id: id, resp: 'HOM-SP', earned: true } : null)); return (env.B3.ball.goers(g) || []).map((x) => x.from).join(); };
    assert.strictEqual(go(lev, ['AWY-SS', 'AWY-2B', null], 2, 3), '0,1');
    assert.strictEqual(go(lev, ['AWY-SS', null, 'AWY-2B'], 2, 3), '0');
    assert.strictEqual(go(lev, [null, 'AWY-2B', null], 2, 3), '');
    assert.strictEqual(go(lev, ['AWY-SS', null, null], 1, 3) + go(lev, ['AWY-SS', null, null], 2, 2) + go(off, ['AWY-SS', null, null], 2, 3), '');
    // A fly over 50 degrees: he goes if an outfielder has it, never off an infielder, and never with the lever off.
    const sends = (env, fielder) => { const g = env.g, was = env.B3.ball.tagupOdds; g.bases = [null, null, { id: 'AWY-SS', resp: 'HOM-SP', earned: true }]; g.play = { code: 'PO', fielder: fielder, meta: {} }; env.B3.ball.tagupOdds = () => 1; const r = env.B3.manager.cpu.tagup({ code: 'PO', from: 3, runner: 'AWY-SS', side: g.half, fielder: fielder }, g).go; env.B3.ball.tagupOdds = was; return r; };
    assert.deepStrictEqual([sends(lev, 'CF'), sends(lev, 'SS'), sends(off, 'CF')], [true, false, false]);
  });

  t.test('step 7b2r3 (lever, off): the outfielder turns before his throw home after a catch, and the runner reads it', () => {
    const PT = { from: 30, to: 120, least: 0, most: 0.5 };
    const env = (on) => setup({ bases: [null, null, 'AWY-SS'], tune: (B3) => { B3.tune.BALL.pickTurn = PT; B3.tune.BALL.catchTurn = on; } });
    const off = env(false), lev = env(true);
    // The center fielder's catch at 280 ft, from a start in front of it (his run goes away from home), behind it (toward home) or beside it.
    const t = (e, from, start, pos, by) => { const at = [0, 280], F = {}, BL = e.B3.tune.BALL; ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'].forEach((p) => { F[p] = [[0, 0, 0]]; }); F[pos] = [[0].concat(start)];
      const play = { script: { t: 4, fielders: F, runners: [], ball: [[0, 0, 0, 3]], events: [] }, meta: { catchT: 4, back: [0, 0, 0], fielder: by || pos, free: { t: 4, at: at, pos: pos } } };
      e.g.bases = [null, null, null]; e.g.bases[from - 1] = { id: 'AWY-SS', resp: 'HOM-SP', earned: true };
      const p = e.B3.ball.tagupOdds(e.g, play, from); e.B3.ball.tagup(e.g, play, from); // his seconds to spare as he reads them; when the throw goes in the play
      return [play.script.events.find((x) => x.e === 'throw').t, BL.playSd * Math.log(p / (1 - p))]; };
    const late = (from, start, pos, by) => { const a = t(off, from, start, pos, by), b = t(lev, from, start, pos, by); return [0, 1].map((i) => +(b[i] - a[i]).toFixed(2)); };
    assert.deepStrictEqual(late(3, [0, 240], 'CF'), [0.5, 0.5], 'running away from home: the play and the runner both have it');
    assert.deepStrictEqual(late(3, [0, 320], 'CF'), [0, 0], 'coming in');
    assert.deepStrictEqual(late(3, [40, 280], 'CF'), [0.33, 0.33], 'from the side, 90 degrees');
    assert.deepStrictEqual(late(2, [0, 240], 'CF'), [0, 0], 'not to third');
    assert.deepStrictEqual(late(3, [0, 240], 'SS'), [0, 0], 'not an infielder');
    assert.deepStrictEqual(late(3, [0, 240], 'CF', 'LF'), [0, 0], 'not somebody who took it from the catcher of the ball');
  });

  // BALL.clock as measured (step 7b2r5a, state.md 575).
  const CLOCK = { tau: 0.74, turn: { from: 30, to: 120, least: 0, most: 0.45 }, home: 0.42, third: 0.15, sure: 0.2, hits: null };
  // One tag-up from `from` by AWY-SS on a catch at 4 s (at: where; start: where the fielder stood; by: who caught it, if not pos, who throws):
  // when the throw goes in the play, the seconds to spare the runner reads, and the play as drawn.
  const tagOne = (e, from, start, pos, by, at) => { const F = {}, BL = e.B3.tune.BALL; at = at || [0, 280]; ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'].forEach((p) => { F[p] = [[0, 0, 0]]; }); F[pos] = [[0].concat(start)];
    const play = { script: { t: 4, fielders: F, runners: [{ id: 'AWY-SS', path: [[0, 0, 0]] }], ball: [[0, 0, 0, 3]], events: [] }, meta: { catchT: 4, back: [0, 0, 0], fielder: by || pos, free: { t: 4, at: at, pos: pos } } };
    e.g.bases = [null, null, null]; e.g.bases[from - 1] = { id: 'AWY-SS', resp: 'HOM-SP', earned: true };
    const p = e.B3.ball.tagupOdds(e.g, play, from), safe = e.B3.ball.tagup(e.g, play, from);
    return { t: play.script.events.find((x) => x.e === 'throw').t, spare: BL.playSd * Math.log(p / (1 - p)), safe: safe, S: play.script }; };
  const clockEnv = (clock, run) => setup({ run: { 'AWY-SS': run || {} }, tune: (B3) => { B3.tune.BALL.clock = clock; } });

  t.test('step 7b2r5a (lever, off): with BALL.clock the throw on a tag-up leaves by the way the outfielder ran, to third and home', () => {
    assert.strictEqual(loadCore().tune.BALL.clock, null, 'off by default');
    const off = clockEnv(null), lev = clockEnv(CLOCK), late = (from, start, pos, by) => +(tagOne(lev, from, start, pos, by).t - tagOne(off, from, start, pos, by).t).toFixed(2);
    // The center fielder's catch at 280 ft, from a start in front of it (his run goes away from the base), behind it (toward it) or beside it.
    assert.deepStrictEqual([late(2, [0, 240], 'CF'), late(3, [0, 240], 'CF')], [0.45, 0.87], 'running away: the whole turn, and home its .42 more');
    assert.deepStrictEqual([late(2, [0, 320], 'CF'), late(3, [0, 320], 'CF')], [0, 0.42], 'coming in: no turn');
    assert.strictEqual(late(3, [40, 280], 'CF'), 0.72, 'from the side, 90 degrees: two thirds of it');
    assert.deepStrictEqual([late(2, [0, 240], 'SS'), late(3, [0, 240], 'SS')], [0, 0], 'an infielder has neither');
    assert.deepStrictEqual([late(2, [0, 240], 'CF', 'LF'), late(3, [0, 240], 'CF', 'LF')], [0, 0.42], 'an outfielder who took it from another: no turn');
    // On, the clock stands in for BALL.catchTurn: turning that on as well moves nothing.
    const two = clockEnv(CLOCK); two.B3.tune.BALL.catchTurn = true; two.B3.tune.BALL.pickTurn = { from: 30, to: 120, least: 0, most: 0.5 };
    assert.strictEqual(tagOne(two, 3, [0, 240], 'CF').t, tagOne(lev, 3, [0, 240], 'CF').t);
  });

  t.test('step 7b2r5a (lever, off): the runner\'s run times and his drawing on the clock\'s curve', () => {
    const B3 = loadCore(), V = [25, 27.5, 30];
    V.forEach((v, i) => { near(B3.ball.clockRun(90, v, 0, 0.74), [4.338, 4.009, 3.735][i], 0.0006, '90 ft at ' + v); near(B3.ball.runTime(90, v, 0), [4.225, 3.960, 3.750][i], 0.0006, 'as before, 90 ft at ' + v);
      near(B3.ball.clockRun(70, v, 5, 0.74), [3.386, 3.142, 2.938][i], 0.0006, '70 ft at ' + v + ', already moving'); near(B3.ball.runTime(70, v, 5), [3.200, 3.006, 2.854][i], 0.0006, 'as before, 70 ft at ' + v);
      // The tag-up reads it: to third with the fielder coming in, his run is all that moves the seconds to spare.
      const r = { speed: v }, d = tagOne(clockEnv(CLOCK, r), 2, [0, 320], 'CF').spare - tagOne(clockEnv(null, r), 2, [0, 320], 'CF').spare;
      near(d, B3.ball.runTime(90, v, 0) - B3.ball.clockRun(90, v, 0, 0.74), 1e-6, 'seconds to spare at ' + v); });
    assert.strictEqual(B3.ball.clockRun(0, 27.5, 0, 0.74), 0);
    // A slow runner put out from second on a short fly: drawn where the curve has him.
    const run = { speed: 23 }, e = clockEnv(CLOCK, run), o = tagOne(e, 2, [-60, 190], 'LF', null, [-60, 170]), q = o.S.runners[0].path, a = q[q.length - 2], z = q[q.length - 1];
    assert.strictEqual(o.safe, false); near(e.B3.ball.clockRun(Math.hypot(z[1] - a[1], z[2] - a[2]), 23, 0, 0.74), z[0] - a[0], 0.02, 'feet drawn against seconds run');
  });

  t.test('step 7b2r5a (lever, off): what a runner asks before he tags up goes by the outs after the catch, his error by his Baserunning', () => {
    const lev = clockEnv(CLOCK), off = clockEnv(null), run = { judge: lev.B3.tune.RUN.judge };
    const ask = (from, outs) => { lev.g.outs = outs; return lev.B3.ball.tagupAsk(lev.g, from, run).ask; };
    near(ask(2, 0), 0.293, 0.0006, 'to third, none out'); near(ask(2, 1), 0.449, 0.0006, 'to third, one out'); near(ask(3, 0), 0.157, 0.0006, 'home, none out'); near(ask(3, 1), -0.047, 0.0006, 'home, one out');
    near(lev.B3.ball.tagupAsk(lev.g, 3, run).sd, 0.2, 1e-9, 'average Baserunning'); near(lev.B3.ball.tagupAsk(lev.g, 3, { judge: run.judge * 1.5 }).sd, 0.3, 1e-9, 'half as much error again');
    // The CPU goes from the chance that ask is worth; off, from CPU.tagup.need, as before.
    const goes = (e, from, outs, p) => { const g = e.g, was = e.B3.ball.tagupOdds; g.outs = outs; g.bases = [null, null, null]; g.bases[from - 1] = { id: 'AWY-SS', resp: 'HOM-SP', earned: true }; g.play = { code: 'FO', fielder: 'CF', meta: {} };
      e.B3.ball.tagupOdds = () => p; const r = e.B3.manager.cpu.tagup({ code: 'FO', from: from, runner: 'AWY-SS', side: g.half, fielder: 'CF' }, g).go; e.B3.ball.tagupOdds = was; return r; };
    for (const from of [2, 3]) for (const outs of [0, 1]) { const at = 1 / (1 + Math.exp(-ask(from, outs) / lev.B3.tune.BALL.playSd)), need = off.B3.tune.CPU.tagup.need[from];
      assert.deepStrictEqual([goes(lev, from, outs, at - 0.001), goes(lev, from, outs, at + 0.001)], [false, true], 'on: from ' + from + ', ' + outs + ' out'); assert.deepStrictEqual([goes(off, from, outs, need - 0.001), goes(off, from, outs, need + 0.001)], [false, true], 'off: from ' + from + ', ' + outs + ' out'); }
    assert.strictEqual(goes(lev, 1, 0, 0.99), false, 'from first there is no need: never');
  });

  // The second try's words (step 7b2r5j, state.md 589, 599).
  const CLOCK2 = Object.assign({}, CLOCK, { home: 0.53, plate: 0.25, clean: 0.33, luck: 0.34 });
  const words = (...ks) => { const c = Object.assign({}, CLOCK); for (const k of ks) c[k] = CLOCK2[k]; return c; };
  const SPOT = { LF: [-150, 240], CF: [0, 300], RF: [150, 240], SS: [-50, 180] };
  // A caught fly through the game's own path: AWY-SS on `from`, a swing that puts the ball in play, B3.ball.inPlay handing back a catch by pos
  // (code '1B': a single), and the game asks. taken: the sds of the normal draws after the play came back.
  const ask = (clock, from, pos, o) => {
    o = o || {}; const bases = [null, null, null]; bases[from - 1] = o.half ? 'HOM-SS' : 'AWY-SS';
    const e = setup({ bases: bases, tune: (B3) => { B3.tune.BALL.clock = clock; B3.tune.ERR.ci = 0; } }, o.seed), { B3, g } = e, at = SPOT[pos], F = {}, taken = [], hit = o.code === '1B', was = [B3.pitch.resolve, B3.ball.inPlay];
    if (o.half) g.bases = [null, null, null];
    if (o.half) while (g.half === 0) B3.game.answer(g, B3.manager.cpu[g.pending.kind](g.pending, g)); // the home side: the CPU plays the top half out
    for (let k = 0; g.pending.kind !== 'swing'; k++) { assert.ok(k < 9, 'the first pitch comes'); const d = g.pending; B3.game.answer(g, d.kind === 'pitch' ? { type: d.pitches[0], x: 0, z: 2.5 } : null); }
    e.place(); if (o.at) o.at(g); for (const p of ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF']) F[p] = [[0, 0, 0]]; F[pos] = [[0, at[0] * 1.05, at[1] * 1.05]];
    const meta = { catchT: 4, back: [0, 0, 0], fielder: pos, dist: Math.round(Math.hypot(at[0], at[1])), free: { t: 4, at: at, pos: pos } };
    const runners = [null, null, null]; runners[from - 1] = hit ? 4 : from;
    B3.pitch.resolve = () => ({ r: 'X', contact: { ev: 90, la: 40, sp: 0 } });
    B3.ball.inPlay = () => { const n = g.rng.normal; g.rng.normal = function (m, s) { taken.push(s); return n.call(g.rng, m, s); };
      return hit ? { code: '1B', fielder: pos, batter: 1, runners: runners, meta: meta } : { code: 'FO', fielder: pos, caught: true, batter: 0, runners: runners, meta: meta, script: { t: 4, fielders: F, runners: [], ball: [[0, 0, 0, 3]], events: [] } }; };
    B3.game.answer(g, { swing: true, timing: 0 });
    [B3.pitch.resolve, B3.ball.inPlay] = was;
    return { e: e, g: g, B3: B3, meta: meta, taken: taken };
  };
  const state = (g) => JSON.stringify(g.rng.save());

  t.test('step 7b2r5j (lever, off): the catch\'s draw is made once, by the game, only for a runner on third and an outfielder\'s catch', () => {
    for (const [name, clock] of [['off', null], ['part A, without the new words', CLOCK]]) { const q = ask(clock, 3, 'CF'); assert.strictEqual(q.g.pending.kind, 'tagup'); assert.deepStrictEqual(q.taken, [], name + ': no draw'); assert.ok(!('clean' in q.meta)); }
    assert.strictEqual(state(ask(CLOCK, 3, 'CF').g), state(ask(null, 3, 'CF').g), 'the game\'s luck stands where it did');
    for (const pos of ['LF', 'CF', 'RF']) { const q = ask(CLOCK2, 3, pos); assert.strictEqual(q.g.pending.kind, 'tagup'); assert.deepStrictEqual(q.taken, [0.33], pos); assert.ok(Number.isFinite(q.meta.clean) && q.meta.clean !== 0); }
    const second = ask(CLOCK2, 2, 'CF'), short = ask(CLOCK2, 3, 'SS'), hit = ask(CLOCK2, 3, 'CF', { code: '1B' });
    assert.strictEqual(second.g.pending.kind, 'tagup'); assert.deepStrictEqual(second.taken, [], 'a runner on second');
    assert.strictEqual(short.g.pending.kind, 'tagup'); assert.deepStrictEqual(short.taken, [], 'an infielder\'s catch');
    assert.notStrictEqual(hit.g.pending.kind, 'tagup'); assert.ok(!hit.taken.includes(0.33) && !hit.taken.includes(0.34), 'a hit');
  });

  t.test('step 7b2r5j (lever, off): asking never draws; the catch moves the odds and the throw alike, the luck moves the race alone', () => {
    const SD = loadCore().tune.BALL.playSd, spare = (q, from) => { const p = q.B3.ball.tagupOdds(q.g, q.g.play, from, 0); return SD * Math.log(p / (1 - p)); };
    const q = ask(CLOCK2, 3, 'CF'), s0 = state(q.g), one = spare(q, 3);
    assert.strictEqual(spare(q, 3), one); assert.strictEqual(state(q.g), s0, 'asked twice: the same answer, no draw');
    // When the throw goes and when it gets there, as the race has them: from the script, the ball's last two points.
    const race = (q, from) => { const b = q.g.play.script.ball, S = q.g.play.script; q.B3.ball.tagup(q.g, q.g.play, from); return { leaves: S.events.find((x) => x.e === 'throw').t, comes: b[b.length - 1][0] }; };
    // clean alone, by hand: a catch .4 s cleaner or worse moves what he reads and when the throw goes by the same .4.
    const byHand = (clean) => { const r = ask(words('home', 'plate', 'clean'), 3, 'CF'); r.meta.clean = clean; const s = spare(r, 3); return Object.assign({ spare: s }, race(r, 3)); }, mid = byHand(0);
    for (const c of [-0.4, 0.4]) { const x = byHand(c); near(x.spare - mid.spare, c, 1e-6, 'he sees it'); near(x.leaves - mid.leaves, c, 0.0101, 'the throw has it'); near(x.comes - mid.comes, c, 0.0101, 'and so its arrival'); }
    near(byHand(-9).leaves, 4, 0.0101, 'coming in: at the soonest as he has it');
    // luck alone: the same odds as without it; the throw goes at the same moment and comes in .34 s (sd) sooner or later.
    const d = []; for (let k = 0; k < 400; k++) { const a = ask(words('home', 'plate'), 3, 'CF', { seed: 'luck ' + k }), b = ask(words('home', 'plate', 'luck'), 3, 'CF', { seed: 'luck ' + k }); if (k < 20) assert.strictEqual(spare(a, 3), spare(b, 3), 'the odds'); const x = race(a, 3), y = race(b, 3); assert.strictEqual(x.leaves, y.leaves); d.push(y.comes - x.comes); assert.ok(b.taken.filter((s) => s === 0.34).length === 1 && !a.taken.includes(0.34), 'one draw'); }
    const mean = d.reduce((x, y) => x + y, 0) / d.length; near(mean, 0, 0.06, 'even'); near(Math.sqrt(d.reduce((x, y) => x + y * y, 0) / d.length), 0.34, 0.04, 'its size');
    for (const [from, pos] of [[2, 'CF'], [3, 'SS']]) { const r = ask(CLOCK2, from, pos), p = ask(CLOCK, from, pos); assert.strictEqual(spare(r, from), spare(p, from)); assert.deepStrictEqual(race(r, from), race(p, from)); assert.deepStrictEqual(r.taken, p.taken, 'from ' + from + ', ' + pos + ': as part A'); }
  });

  t.test('step 7b2r5j (lever, off): he asks for `plate` more before he tags for home, and nothing more for third', () => {
    const two = clockEnv(CLOCK2), run = { judge: two.B3.tune.RUN.judge }, want = { 3: [0.407, 0.203], 2: [0.293, 0.449] };
    for (const from of [2, 3]) for (const outs of [0, 1]) { two.g.outs = outs; near(two.B3.ball.tagupAsk(two.g, from, run).ask, want[from][outs], 0.0006, 'from ' + from + ', ' + outs + ' out'); }
  });

  // The score habit (step 7b2r5k, state.md 603, 607).
  const CLOCK3 = Object.assign({}, CLOCK2, { plate: 0.23, behind: { by: 3, from: 4, more: 0.18 } });
  // What the CPU's runner asks when the game asks for the tag-up: the inning, the runs his side is ahead (behind: below 0), the outs before the catch, and whose side.
  const asks = (clock, from, inning, lead, outs, half) => {
    const q = ask(clock, from, 'CF', { half: half, at: (g) => { g.inning = inning; g.outs = outs; g.score[g.half] = 5 + Math.min(lead, 0); g.score[1 - g.half] = 5 - Math.max(lead, 0); } }), B = q.B3.ball, was = B.tagupAsk, seen = [];
    assert.deepStrictEqual([q.g.pending.kind, q.g.pending.from, q.g.half], ['tagup', from, half]);
    B.tagupAsk = function (g, f, run) { const s0 = state(g), x = was(g, f, run); assert.deepStrictEqual(was(g, f, run), x, 'asked twice'); assert.strictEqual(state(g), s0, 'no draw'); seen.push(x.ask); return x; };
    q.B3.manager.cpu.tagup(q.g.pending, q.g); B.tagupAsk = was; assert.strictEqual(seen.length, 1); return seen[0];
  };

  t.test('step 7b2r5k (lever, off): behind by 3 or more from the 4th inning on, a runner on third asks .18 s more; at no other score, and not for third', () => {
    const none = Object.assign({}, CLOCK3); delete none.behind;
    for (const half of [0, 1]) for (const outs of [0, 1]) {
      const usual = [0.387, 0.183][outs], third = [0.293, 0.449][outs], who = (half ? 'home side, ' : 'visitors, ') + outs + ' out';
      for (const [inning, lead] of [[4, -3], [9, -4], [6, -5], [11, -3]]) { near(asks(CLOCK3, 3, inning, lead, outs, half), usual + 0.18, 0.0006, who + ': inning ' + inning + ', ' + lead); near(asks(none, 3, inning, lead, outs, half), usual, 0.0006, who + ': without the word'); near(asks(CLOCK2, 3, inning, lead, outs, half), [0.407, 0.203][outs], 0.0006, who + ': the second try as it was'); }
      for (const [inning, lead] of [[9, -2], [3, -3], [1, -5], [9, 5], [4, 3], [6, 0]]) near(asks(CLOCK3, 3, inning, lead, outs, half), usual, 0.0006, who + ': inning ' + inning + ', ' + lead + ': no habit');
      for (const [inning, lead] of [[4, -3], [9, -5], [6, 0]]) near(asks(CLOCK3, 2, inning, lead, outs, half), third, 0.0006, who + ': for third, inning ' + inning + ', ' + lead);
    }
  });

  // The clock on hits (step 7b2r5m, state.md 611, 613). turn 0 here, so a throw is ready at the same moment for every base.
  const HITS5M = { pick: 0.33, round: 0.33, care: 0.3, wait: 0.72, front: 0.44, see: 0.5, clean: 0.72, dear: 0.11 }, CLOCK4 = Object.assign({}, CLOCK2, { hits: HITS5M });
  const withHits = (o) => Object.assign({}, CLOCK4, { turn: { from: 30, to: 120, least: 0, most: 0 }, hits: Object.assign({}, HITS5M, o) });
  // A real ball in play through the game's own path (the swing answered, B3.ball.inPlay on the contact), with every draw set by hand: errs, the
  // runners' and the batter's errors of judging in the order made; clean, the pick-up; luck, the throw; the rest 0. A close play is safe, and its
  // margin is read from the chance the game asks for.
  const onHit = (clock, ball, bases, outs, errs, o) => {
    o = o || {}; const { B3, g, place } = setup({ bases: bases, outs: outs, tune: (B3) => { B3.tune.BALL.clock = clock; B3.tune.ERR.ci = 0; B3.tune.ERR.adv = 0; } });
    for (let k = 0; g.pending.kind !== 'swing'; k++) { assert.ok(k < 9, 'the first pitch comes'); const d = g.pending; B3.game.answer(g, d.kind === 'pitch' ? { type: d.pitches[0], x: 0, z: 2.5 } : null); }
    place(); const out = { drew: [], margin: null, arm: null }, real = B3.ball.inPlay; let k = 0;
    B3.pitch.resolve = () => ({ r: 'X', contact: Object.assign({}, ball) });
    B3.ball.inPlay = (...a) => {
      g.rng.normal = (m, sd) => { out.drew.push(sd); return m + (sd === 0.2 ? (k < errs.length ? errs[k++] : -9) : sd === 0.72 ? o.clean || 0 : sd === 0.34 ? o.luck || 0 : 0); };
      g.rng.chance = (p) => { if (p > 0.02) out.margin = B3.tune.BALL.playSd * Math.log(p / (1 - p)); return p > 0.02; };
      out.play = real(...a); delete g.rng.normal; delete g.rng.chance; return out.play; };
    B3.game.answer(g, { swing: true, timing: 0 }); out.B3 = B3; return out;
  };
  const LINER = { LF: { ev: 92, la: 11, sp: -22 }, CF: { ev: 92, la: 11, sp: 3 }, RF: { ev: 92, la: 11, sp: 22 } }, start = (p, from) => p.play.script.runners.find((r) => r.from === from).path[1][0];
  // Where he starts to go: the error at which his choice turns, found by halving.
  const turns = (goes) => { let lo = -6, hi = 6; assert.ok(goes(hi) && !goes(lo), 'he can be moved'); for (let k = 0; k < 24; k++) { const m = (lo + hi) / 2; if (goes(m)) hi = m; else lo = m; } return hi; };
  // What a runner on `from` asks for `to`: his spare seconds as the race has them, and the error that just makes him go. The pick-up is set so it's close.
  const runnerAsks = (h, from, to, outs) => {
    const bases = [null, null, null]; bases[from - 1] = 'AWY-SS'; const at = (e, cl) => onHit(withHits(h), LINER.CF, bases, outs, (to === 4 ? [9] : []).concat([e, -9]), { clean: cl });
    let cl = -3, all; for (; cl < 4; cl += 0.15) { all = at(9, cl); if (all.play.runners[from - 1] === to && all.margin !== null && Math.abs(all.margin) < 0.2) break; }
    assert.ok(cl < 4, 'a close throw at him'); return all.margin + turns((e) => at(e, cl).play.runners[from - 1] === to);
  };
  // And the batter: nobody throws at him, so his spare seconds are the throw's as it would be, less his own time there from his track (to .01 s).
  const batterAsks = (h, to, outs) => {
    const at = (e) => onHit(withHits(h), LINER.RF, [null, null, null], outs, (to === 3 ? [9] : []).concat([e, -9]), {}), all = at(9), { B3 } = all, b = all.play.script.ball, off = b[b.length - 2], P = { 2: [0, 90 * Math.SQRT2], 3: [-90 / Math.SQRT2, 90 / Math.SQRT2] }[to];
    assert.strictEqual(all.play.batter, to); const r = all.play.script.runners[0].path;
    return off[0] + B3.ball.throwTime(Math.hypot(off[1] - P[0], off[2] - P[1]), B3.tune.POS.RF[1]) + B3.tune.BALL.tag - r[r.length - 1][0] + turns((e) => at(e).play.batter === to);
  };

  t.test('step 7b2r5m (lever, off): what each runner asks on a hit, by base and outs: `care` at third, `dear` only the runner from second going home under two out', () => {
    const want = [[1, 3, 0.443, 0.443, 0.299], [2, 4, 0.454, 0.267, -0.047], [1, 4, 0.344, 0.157, -0.047]];
    for (const [from, to, ...w] of want) for (const outs of [0, 1, 2]) near(runnerAsks({}, from, to, outs), w[outs], 0.0015, 'from ' + from + ' to ' + to + ', ' + outs + ' out');
    for (const outs of [0, 2]) { near(batterAsks({}, 2, outs), 0.136, 0.025, 'the batter to second'); near(batterAsks({}, 3, outs), [0.443, 0, 0.599][outs], 0.025, 'to third, ' + outs + ' out'); }
    for (const outs of [0, 1, 2]) { near(runnerAsks({ dear: 0.5 }, 2, 4, outs) - runnerAsks({}, 2, 4, outs), outs < 2 ? 0.39 : 0, 0.001, 'dear'); near(runnerAsks({ dear: 0.5 }, 1, 4, outs), runnerAsks({}, 1, 4, outs), 0.001, 'none from first'); }
  });

  t.test('step 7b2r5m (lever, off): one draw for each ball an outfielder picks up and one for each throw at a runner; none on an infielder\'s, none with hits null', () => {
    const list = fair().slice(0, 1500), OF = (p) => ['LF', 'CF', 'RF'].includes(p), n = { clean: 0, luck: 0, inf: 0 };
    const run = (clock, see) => { const env = setup({ bases: ['AWY-SS', 'AWY-2B', null], tune: (B3) => { B3.tune.BALL.clock = clock; } }), was = env.g.rng.normal; let d = []; env.g.rng.normal = function (m, s) { d.push(s); return was.call(this, m, s); };
      return list.map((c) => { d = []; const p = plays(env, [c])[0].p; if (see) see(p, d.filter((s) => s === 0.72).length, d.filter((s) => s === 0.34).length); return p; }); };
    run(CLOCK4, (p, clean, luck) => {
      const picked = isHit({ p: p }) && p.code !== 'HR' && OF(p.fielder), E = p.script.events, thrown = E.filter((e) => e.e === 'throw' && OF(e.pos)), had = E.find((e) => e.e === 'field');
      assert.strictEqual(clean, picked ? 1 : 0, p.code + ' ' + p.fielder); assert.strictEqual(luck, picked ? thrown.length : 0, p.code + ' ' + p.fielder + ': a throw');
      n.clean += clean; n.luck += luck; if (isHit({ p: p }) && !OF(p.fielder)) n.inf++;
      if (picked) for (const x of thrown) assert.ok(x.t >= had.t, 'never before he has it');
    });
    assert.ok(n.clean > 200 && n.luck >= 5 && n.inf > 5, JSON.stringify(n));
    const none = run(CLOCK2, (p, clean, luck) => assert.deepStrictEqual([clean, luck], [0, 0])); assert.ok(JSON.stringify(none) === JSON.stringify(run(null)), 'hits null: the plays as without the clock');
    const q = onHit(withHits({}), LINER.CF, [null, 'AWY-SS', null], 0, [9, 9, -9], { clean: -9 }), E = q.play.script.events; near(E.find((e) => e.e === 'throw').t - E.find((e) => e.e === 'field').t, 0.53, 0.011, 'the soonest: as he has it, and `home`');
  });

  t.test('step 7b2r5m (lever, off): when the runner on second starts, the time lost at a base, the pick-up; luck only in the race', () => {
    const go = (h, ball, from, outs) => { const bases = [null, null, null]; bases[from - 1] = 'AWY-SS'; const p = onHit(withHits(h), ball, bases, outs, [], {}); assert.ok(HITS.includes(p.play.code) && ['LF', 'CF', 'RF'].includes(p.play.fielder), 'a hit to the outfield'); return start(p, from); };
    const G = (sp) => ({ ev: 104, la: 1, sp: sp }), none = { wait: 0, front: 0, see: 0 };
    for (const [name, ball, more] of [['in the air', LINER.CF, 0.72], ['a grounder in front', G(-20), -0.44], ['any other grounder', G(18), 0.5]]) {
      near(go({}, ball, 2, 0) - go(none, ball, 2, 0), more, 0.011, name + ', from second');
      assert.strictEqual(go({}, ball, 1, 0), go(none, ball, 1, 0), name + ', from first'); assert.strictEqual(go({}, ball, 2, 2), go(none, ball, 2, 2), name + ', two out');
    }
    const bat = (h) => { const q = onHit(withHits(h), LINER.RF, [null, null, null], 0, [9, -9], {}).play.script, r = q.runners[0].path, b = q.ball; return { first: r[r.length - 2][0], second: r[r.length - 1][0], ready: b[b.length - 2][0] }; }, a = bat({}), b = bat({ round: 0 }), c = bat({ pick: 0 });
    assert.strictEqual(a.first, b.first); near(a.second - b.second, 0.33, 0.011, 'round'); near(a.ready - c.ready, 0.33, 0.011, 'pick');
    const thr = (luck) => onHit(withHits({}), LINER.CF, [null, 'AWY-SS', null], 0, [9, 9, -9], { clean: 0.6, luck: luck }), x = thr(0), y = thr(0.1), at = (p) => p.play.script.events.find((e) => e.e === 'throw').t;
    assert.strictEqual(at(x), at(y), 'the throw goes at the same moment'); assert.ok(Math.abs(x.margin) < 0.3, 'a close throw'); near(y.margin - x.margin, 0.1, 1e-6, 'and the race has the luck');
  });

  t.test('step 7b2r5m (lever, off): a clock on hits that lacks one of its eight words stops the game, and says which', () => {
    const one = fair().slice(0, 1), go = (hits) => plays(setup({ tune: (B3) => { B3.tune.BALL.clock = Object.assign({}, CLOCK2, { hits: hits }); } }), one);
    go(HITS5M); assert.strictEqual(Object.keys(HITS5M).length, 8);
    for (const k in HITS5M) { const h = Object.assign({}, HITS5M); delete h[k]; assert.throws(() => go(h), new RegExp('BALL.clock.hits: ' + k + ' is missing')); }
  });

  t.test('step 7b2r5s (lever, off): the runner on first leaves sooner on a ball that clearly drops and with two out, and asks more at third with two out; the runner on second as before', () => {
    const W = { jump: 0.16, quick: 0.15, tight: 0.18 }, G = { ev: 104, la: 1, sp: 18 }, GAP = { ev: 98, la: 13, sp: 13 };
    for (const [from, to, w] of [[1, 3, [0.443, 0.443, 0.479]], [1, 4, [0.344, 0.157, -0.047]], [2, 4, [0.454, 0.267, -0.047]]]) for (const outs of [0, 1, 2]) near(runnerAsks(W, from, to, outs), w[outs], 0.0015, 'from ' + from + ' to ' + to + ', ' + outs + ' out');
    near(runnerAsks({}, 1, 3, 2), 0.299, 0.0015, 'without the words');
    const go = (h, ball, from, outs) => { const bases = [null, null, null]; bases[from - 1] = 'AWY-SS'; const p = onHit(withHits(h), ball, bases, outs, [], {}); assert.ok(HITS.includes(p.play.code), 'a hit'); return start(p, from); };
    for (const [name, ball, outs, on, off] of [['clearly drops', GAP, 0, 0.24, 0.4], ['not clear: halfway', LINER.CF, 0, 1.9, 1.9], ['in the air, two out', LINER.CF, 2, 0.05, 0.2], ['on the ground', G, 0, 0.2, 0.2], ['on the ground, two out', G, 2, 0.05, 0.2]]) {
      near(go(W, ball, 1, outs), on, 0.0051, name); near(go({}, ball, 1, outs), off, 0.0051, name + ', without the words'); assert.strictEqual(go(W, ball, 2, outs), go({}, ball, 2, outs), name + ', from second');
    }
    for (const [w, ball, outs, read] of [['quick', LINER.CF, 2, 0.2], ['jump', GAP, 0, 0.4]]) assert.strictEqual(go({ [w]: 9 }, ball, 1, outs), go({ [w]: read }, ball, 1, outs), w + ': at contact at the soonest, never before');
  });

  t.test('step 7b2r5s (lever, off): left out, each of the three is 0 and the game goes on; none of them acts on a ball the infield plays or on the batter', () => {
    const list = fair().slice(0, 1200), all = (h, bases) => plays(setup({ bases: bases, tune: (B3) => { B3.tune.BALL.clock = Object.assign({}, CLOCK4, { hits: Object.assign({}, HITS5M, h) }); } }), list).map((x) => x.p), on = ['AWY-SS', null, null], str = JSON.stringify;
    const had = all({}, on), W = { jump: 0.16, quick: 0.15, tight: 0.18 }; assert.ok(str(all({ jump: 0, quick: 0, tight: 0 }, on)) === str(had), '0 is the same as left out');
    assert.ok(str(all(W, [null, null, null])) === str(all({}, [null, null, null])), 'nobody on: nothing moves'); assert.ok(str(all(W, [null, 'AWY-SS', null])) === str(all({}, [null, 'AWY-SS', null])), 'a runner on second: nothing moves');
    // Ball by ball, each game from the same luck: with a runner on first, only hits change.
    let hits = 0, other = 0; const one = (h, c, outs) => plays(setup({ bases: on, outs: outs, tune: (B3) => { B3.tune.BALL.clock = Object.assign({}, CLOCK4, { hits: Object.assign({}, HITS5M, h) }); } }), [c])[0].p;
    for (const c of list.slice(0, 160)) for (const outs of [0, 2]) { const a = one({}, c, outs), b = one(W, c, outs); if (['GO', 'FC', 'DP', 'E'].includes(a.code)) { other++; assert.ok(str(a) === str(b), a.code + ', ' + outs + ' out'); } else if (str(a) !== str(b)) { hits++; assert.ok(HITS.includes(a.code), a.code); } }
    assert.ok(hits > 10 && other > 30, hits + ' ' + other);
  });

  // The infield's choice (step 7b2q3, state.md 628, 629): a grounder through the game's own path, every draw 0 unless o.draws says (by its place in line), no errors, every close play an out.
  const PICK = { home: 0.6, late: 0.55, homeSd: 0.6, at: { P: [1.0, 0.4], '1B': [0.45, 0.3] } };
  const forceAt = (pick, ball, on, outs, o) => {
    o = o || {}; const ids = ['AWY-SS', 'AWY-2B', 'AWY-3B'], { B3, g, place } = setup({ bases: ids.map((id, i) => (on.includes(i + 1) ? id : null)), outs: outs, tune: (B3) => { B3.tune.BALL.two.pick = pick; B3.tune.ERR.ci = 0; } });
    for (let k = 0; g.pending.kind !== 'swing'; k++) { assert.ok(k < 9, 'the first pitch comes'); const d = g.pending; B3.game.answer(g, d.kind === 'pitch' ? { type: d.pitches[0], x: 0, z: 2.5 } : null); }
    place(); if (o.at) o.at(g); const real = B3.ball.inPlay, drew = []; let play = null;
    B3.pitch.resolve = () => ({ r: 'X', contact: Object.assign({}, ball) });
    B3.ball.inPlay = (...a) => { g.rng.normal = (m, sd) => { drew.push(sd); return m + sd * ((o.draws || {})[drew.length - 1] || 0); }; g.rng.chance = () => false; play = real(...a); delete g.rng.normal; delete g.rng.chance; return play; };
    B3.game.answer(g, { swing: true, timing: 0 });
    const E = play.script.events, f = E.find((e) => e.e === 'field'), x = E.find((e) => (e.e === 'throw' && f && e.pos === f.pos) || (e.e === 'out' && f && e.by === f.pos));
    return { pos: f && f.pos, to: x ? x.base : null, carried: !!x && x.e === 'out', code: play.code, drew: drew, play: play };
  };

  t.test('step 7b2q3 (lever, off): the short goes for two at second, not to third; only who carries it goes to third; the pitcher and the first baseman want time', () => {
    const to = (pick, ball, on, o) => { const x = forceAt(pick, ball, on, 0, o); return [x.pos, x.to, x.carried]; }, G = (ev, la, sp) => ({ ev: ev, la: la, sp: sp });
    for (const [ball, on, off, now] of [[G(105, 2, -8), [1, 2], ['SS', 3, false], ['SS', 2, false]], [G(92, 2, -4), [1, 2], ['SS', 3, false], ['SS', 2, true]], [G(53, -6, -44), [1, 2], ['3B', 3, true], ['3B', 3, true]],
      [G(40, -30, -16), [1], ['P', 2, false], ['P', 1, false]], [G(53, -6, -4), [1], ['P', 2, false], ['P', 2, false]], [G(53, -14, 28), [1], ['1B', 2, false], ['1B', 1, false]], [G(66, 2, 28), [1, 2], ['1B', 2, false], ['1B', 2, false]]]) {
      assert.deepStrictEqual(to(null, ball, on), off, JSON.stringify(ball) + ', off'); assert.deepStrictEqual(to(PICK, ball, on), now, JSON.stringify(ball) + ', on');
    }
    // The seconds he has, found by moving what he asks: more than the .12 he asked before, and he goes by them alone (spread 0).
    for (const [pos, ball] of [['P', G(40, -30, -16)], ['1B', G(53, -14, 28)]]) {
      const goes = (x) => to(Object.assign({}, PICK, { at: { [pos]: [x, 0] } }), ball, [1])[1] === 2, m = -turns((x) => goes(-x));
      assert.ok(m > 0.12 && m < PICK.at[pos][0], pos + ' had ' + m.toFixed(2)); assert.ok(goes(m - 0.01) && !goes(m + 0.01));
      assert.strictEqual(to(Object.assign({}, PICK, { at: {} }), ball, [1])[1], 2, pos + ' left out of `at` asks what the others do');
    }
  });

  t.test('step 7b2q3 (lever, off): home with the bases full by `home`, less `late` from the 7th on within a run, never under .12; one draw an option, home first, taken even when home is chosen', () => {
    const ball = { ev: 66, la: 2, sp: -32 }, full = [1, 2, 3], to = (pick, i, a, b) => forceAt(pick, ball, full, 0, { at: (g) => { g.inning = i; g.score[0] = a; g.score[1] = b; } }).to;
    assert.strictEqual(to(null, 1, 0, 0), 4);
    for (const [i, a, b, want] of [[1, 0, 0, 2], [6, 3, 3, 2], [7, 3, 3, 4], [7, 2, 3, 4], [8, 3, 2, 4], [7, 1, 3, 2], [9, 5, 0, 2]]) assert.strictEqual(to(PICK, i, a, b), want, 'inning ' + i + ', ' + a + ' to ' + b);
    // The pitcher, bases full: with everything refused no throw goes for two, so the two last draws are the choice's: home's, then second's.
    const P = { ev: 40, la: -30, sp: -20 }, no = { home: 90, late: 0, homeSd: 10, at: { P: [90, 10] } }, n = forceAt(no, P, full, 0).drew.length, by = (k) => forceAt(no, P, full, 0, { draws: { [k]: -20 } }).to;
    assert.deepStrictEqual([forceAt(no, P, full, 0).to, by(n - 2), by(n - 1), by(n - 3)], [1, 4, 2, 1], 'home first, then second');
    const near0 = { ev: 40, la: -22, sp: 0 }, x = forceAt(null, near0, full, 0), y = forceAt(PICK, near0, full, 0); assert.deepStrictEqual([x.to, y.to, y.drew.length - x.drew.length], [4, 4, 2], 'both draws, though home is chosen');
    const wild = { home: 0, late: 0, homeSd: 5, at: { P: [90, 0] } }, slow = { ev: 40, la: -6, sp: -20 }, k = forceAt(wild, slow, full, 0, { draws: {} }).drew.length; assert.strictEqual(forceAt(null, slow, full, 0).to, 2, 'no time at home');
    for (let d = -9; d <= 9; d++) assert.notStrictEqual(forceAt(wild, slow, full, 0, { draws: { [k - 2]: d } }).to, 4, 'never under the .12');
    assert.strictEqual(forceAt(wild, P, full, 0, { draws: { [n - 2]: -9 } }).to, 4, 'with time he can go');
  });

  t.test('step 7b2q3 (lever, off): null draws nothing and is the game as it was; two out, and the other infielders at second, are untouched; a missing word stops the game and is named', () => {
    const list = fair().filter((c) => c.la < 5).slice(0, 700), OLD = undefined, run = (pick, bases, outs) => { const env = setup({ bases: bases, outs: outs, tune: (B3) => { assert.strictEqual(B3.tune.BALL.two.pick, null, 'off by default'); if (pick === OLD) delete B3.tune.BALL.two.pick; else B3.tune.BALL.two.pick = pick; } }), was = env.g.rng.normal; let d = 0; env.g.rng.normal = function (m, s) { d++; return was.call(this, m, s); }; return JSON.stringify([plays(env, list).map((x) => x.p), d]); };
    const full = ['AWY-SS', 'AWY-2B', 'AWY-3B'], one = ['AWY-SS', null, null];
    assert.ok(run(null, full, 0) === run(OLD, full, 0), 'null: as without the word'); assert.ok(run(PICK, full, 0) !== run(null, full, 0)); assert.ok(run(PICK, full, 2) === run(null, full, 2), 'two out'); assert.ok(run(PICK, [null, null, null], 0) === run(null, [null, null, null], 0), 'nobody on');
    assert.ok(run(Object.assign({}, PICK, { at: {} }), one, 0) === run(null, one, 0), 'at second everyone but those two asks what they did, with no draw');
    const go = (pick) => plays(setup({ tune: (B3) => { B3.tune.BALL.two.pick = pick; } }), list.slice(0, 1)); go(PICK); go(Object.assign({}, PICK, { at: { P: [1, 0.4] } }));
    for (const k in PICK) { const p = Object.assign({}, PICK); delete p[k]; assert.throws(() => go(p), new RegExp('BALL.two.pick: ' + k + ' is missing'), k); if (k !== 'at') assert.throws(() => go(Object.assign({}, PICK, { [k]: '1' })), new RegExp('pick: ' + k + ' is missing or not a number')); }
    for (const pos of ['P', '1B']) for (const v of [[1], 1, [1, null]]) assert.throws(() => go(Object.assign({}, PICK, { at: { [pos]: v } })), new RegExp('at.' + pos + ' is missing'));
    assert.throws(() => go(Object.assign({}, PICK, { at: { SS: [1, 0.4] } })), /at holds P and 1B only, not SS/);
  });

  t.test('step 7b2r5a (lever, off): with hits left null, balls in play are what they were', () => {
    const list = fair().slice(0, 1500), all = (clock) => JSON.stringify(plays(setup({ bases: ['AWY-SS', 'AWY-2B', null], tune: (B3) => { B3.tune.BALL.clock = clock; } }), list).map((x) => x.p));
    assert.ok(all(CLOCK) === all(null));
  });

  t.test('step 7b2f4 (lever, off): outfielders start at a spread of their own deep and across, by position', () => {
    // Where each outfielder starts, less his spot without luck: [feet deeper, feet to the right], over 3,000 balls.
    const list = fair().slice(0, 100), spread = (of) => {
      const e = setup({ tune: (B3) => { B3.tune.BALL.spot.of = of; } }), z = setup({ tune: (B3) => { B3.tune.BALL.spot.of = 0; } }), sd = {};
      const starts = (env) => { const o = []; for (let k = 0; k < 30; k++) plays(env, list).forEach((x) => o.push(x.p.script.fielders)); return o; };
      const a = starts(e), b = starts(z);
      for (const pos of ['LF', 'CF', 'RF']) { let d2 = 0, x2 = 0; a.forEach((f, i) => { const p = f[pos][0], q = b[i][pos][0], m = Math.hypot(q[1], q[2]), dx = p[1] - q[1], dy = p[2] - q[2]; d2 += Math.pow((dx * q[1] + dy * q[2]) / m, 2); x2 += Math.pow((dx * q[2] - dy * q[1]) / m, 2); }); sd[pos] = [Math.sqrt(d2 / a.length), Math.sqrt(x2 / a.length)]; }
      return sd;
    };
    const near = (got, want, why) => got.forEach((v, i) => assert.ok(Math.abs(v - want[i]) < 0.08 * want[i], why + ': ' + got.map((x) => x.toFixed(1)) + ' for ' + want));
    const one = spread([6, 12]), by = spread({ LF: [7, 10], CF: [6, 15], RF: [5, 9] });
    for (const pos of ['LF', 'CF', 'RF']) near(one[pos], [6, 12], pos + ', one pair');
    near(by.LF, [7, 10], 'left'); near(by.CF, [6, 15], 'center'); near(by.RF, [5, 9], 'right');
  });

  t.test('step 7b2f4 (lever, off): with BALL.ground.first a liner\'s first bounce on the grass goes by the ground\'s rule', () => {
    const G = { spin: [-5314, -158, 138.8, 53.9], spinEnds: [-6000, 9000], loss: 0.15, roll: 6 };
    const fly = (ground, over) => { const B3 = loadCore(); B3.tune.BALL.ground = ground; Object.assign(B3.tune.BALL, over || {}); return (la, ev) => { const p = B3.ball.flight({ ev: ev, la: la, sp: 0, L: false }); return [p.land.r, p.stop ? p.stop.r : p.pts[p.pts.length - 1][4], p.pts.find((q) => q[0] > p.land.t + 0.5)[4] - p.land.r]; }; };
    const old = fly(G), on = fly(Object.assign({ first: true }, G)), odd = { grassOn: 0.9, grassFric: 0.1, grassFrom: 0 };
    const o = old(14, 95), n = on(14, 95);
    assert.ok(o[0] > 150 && o[0] === n[0], 'it lands at the same place');
    assert.ok(n[2] < o[2] - 1, 'and has gone less far half a second later: ' + n[2].toFixed(1) + ' against ' + o[2].toFixed(1));
    assert.deepStrictEqual(on(5, 95), old(5, 95), 'a grounder is the same');
    assert.deepStrictEqual(fly(Object.assign({ first: true }, G), odd)(14, 95), n, 'the grass\'s own three numbers aren\'t read');
    assert.notDeepStrictEqual(fly(G, odd)(14, 95), o, 'they are without it');
  });

  // BALL.ground's three words for a hop (step 7b2h4, state.md 563 and 565).
  const GROUND = { spin: [-5314, -158, 138.8, 53.9], spinEnds: [-6000, 9000], loss: 0.1125, roll: 6, first: true };
  const hopOf = (words) => { const B3 = loadCore(), B = B3.tune.BALL; B.ground = Object.assign({}, GROUND, words); return (vr, vh, rim, far) => Array.from(B3.ball.hop(B, vr, vh, rim, far)); };
  const close = (a, b, why) => assert.ok(Math.abs(a - b) < 1e-9, why + ': ' + a + ' for ' + b);

  t.test('step 7b2h4 (lever, off): with BALL.ground.by a hop\'s loss grows with the square of the forward speed', () => {
    const old = hopOf({}), on = hopOf({ by: 95 }), none = hopOf({ loss: 0 }), lost = (f, vr) => none(vr, 20, vr, 50)[0] - f(vr, 20, vr, 50)[0];
    close(lost(on, 95), lost(old, 95), 'as written at 95 ft/s'); close(lost(old, 47.5), lost(old, 95), 'without it, the same at any speed');
    close(lost(on, 47.5), lost(old, 95) / 4, 'a quarter at half the speed'); close(lost(on, 142.5), lost(old, 95) * 2.25, 'no cap');
    close(on(-47.5, 20, -47.5, 50)[0], -on(47.5, 20, 47.5, 50)[0], 'the same coming back off the wall');
  });

  t.test('step 7b2h4 (lever, off): BALL.ground.circle takes more on a hop near home, BALL.ground.rim holds the spin at the ball\'s speed', () => {
    const old = hopOf({}), on = hopOf({ circle: [13, 0.1] }), more = hopOf({ loss: 0.2125 }), held = hopOf({ rim: true });
    on(90, 40, 60, 12.9).forEach((v, i) => close(v, more(90, 40, 60, 12.9)[i], 'inside 13 ft: .1 more')); assert.ok(on(90, 40, 60, 12.9)[0] < old(90, 40, 60, 12.9)[0] - 1, 'and it costs speed');
    assert.deepStrictEqual(on(90, 40, 60, 13), old(90, 40, 60, 13), 'from 13 ft out: as without it');
    const a = old(60, 20, 60, 50), b = held(60, 20, 60, 50);
    assert.ok(a[2] > a[0], 'without it the rim outruns the ball'); assert.deepStrictEqual(b, [a[0], a[1], a[0]], 'with it, no faster than the ball');
    assert.deepStrictEqual(held(90, 5, 10, 50), old(90, 5, 10, 50), 'a rim slower than the ball is left alone');
  });

  t.test('step 7b2h4 (lever, off): without the three words the path is the old one, and each word moves it', () => {
    const path = (words) => { const B3 = loadCore(); B3.tune.BALL.ground = Object.assign({}, GROUND, words); return JSON.parse(JSON.stringify([[-25, 100], [-10, 95], [-40, 65], [3, 100], [15, 95]].map((c) => B3.ball.flight({ la: c[0], ev: c[1], sp: 5, L: false }).pts))); };
    const old = path({});
    assert.deepStrictEqual(path({ by: null, circle: null, rim: false }), old, 'off is left out');
    for (const w of [{ by: 95 }, { circle: [13, 0.1] }, { rim: true }]) assert.notDeepStrictEqual(path(w), old, JSON.stringify(w));
    const slow = path({ by: 95, circle: [13, 0.1], rim: true }), when = (pts) => pts.find((q) => q[4] >= 110)[0];
    assert.ok(when(slow[0]) > when(old[0]) + 0.05, 'a hard ball hit steeply down reaches the infielders later');
  });

  t.test('Speed: more infield hits and more extra bases', () => {
    const ifh = (speed) => rate(plays(setup({ run: { 'AWY-CF': { speed: speed } } }), grounders()), (x) => x.p.code === '1B' && INFIELD.indexOf(x.p.fielder) >= 0);
    more(ifh(31), ifh(23), 0.01, 'infield hits');
    // Session 20: the infield makes up BALL.adapt of a batter's time to first against the average batter's, so Speed moves
    // infield hits less than without it (Session 20 sized it to MLB's; since R2.3j3b3 Speed moves infield hits about 2x MLB's, j3s 360, a logged caveat for the contact pass, state.md 381; this test guards only the ratio).
    // R2.3j3s2 (owner's choice, state.md 377): the property is read on the mean of 20 contact sets ('ball contacts K n', K = 1..20,
    // j3s's measure 2), not on this file's one set, which is the lowest of the 20 on the combined engine (1.98 against a mean of 2.18).
    // The bar stays Session 20's: the flat effect at least 2x the adapted one.
    const setGrounders = (k) => {
      const B3 = loadCore();
      const out = [];
      const inPlay = B3.ball.inPlay;
      B3.ball.inPlay = function (g, c, steal) { out.push({ ev: c.ev, la: c.la, sp: c.sp, pull: c.pull }); return inPlay(g, c, steal); };
      for (let n = 0; n < 120; n++) B3.game.sim(Object.assign(pair(), { type: 'regular', rng: B3.rng.create('ball contacts ' + k + ' ' + n) }));
      return out.filter((c) => Math.abs(c.sp) <= 45 && c.la < 10);
    };
    const ifhOn = (list, speed, flat) => rate(plays(setup({ run: { 'AWY-CF': { speed: speed } }, tune: flat ? (B3) => { B3.tune.BALL.adapt = 0; } : undefined }), list),
      (x) => x.p.code === '1B' && INFIELD.indexOf(x.p.fielder) >= 0);
    let ratioSum = 0;
    for (let k = 1; k <= 20; k++) {
      const list = setGrounders(k);
      ratioSum += (ifhOn(list, 31, true) - ifhOn(list, 23, true)) / (ifhOn(list, 31, false) - ifhOn(list, 23, false));
    }
    more(ratioSum / 20, 2, 0, 'the infield adjusts to the runner (the mean of 20 contact sets)');
    const extra = (speed) => {
      const rows = plays(setup({ run: { 'AWY-CF': { speed: speed } } }), fair()).filter((x) => isHit(x) && x.p.code !== 'HR');
      return rate(rows, (x) => x.p.code !== '1B');
    };
    more(extra(31), extra(23), 0.03, 'doubles and triples among hits in play');
    const thirdOnSingle = (speed) => {
      const rows = plays(setup({ run: { 'AWY-SS': { speed: speed } }, bases: ['AWY-SS', null, null] }), fair()).filter((x) => x.p.code === '1B' && ['LF', 'CF', 'RF'].indexOf(x.p.fielder) >= 0);
      return rate(rows, (x) => x.p.runners[0] >= 3);
    };
    more(thirdOnSingle(31), thirdOnSingle(23), 0.05, 'first to third on a single');
  });

  t.test('Baserunning: a quick read takes extra bases; good judgment avoids outs on the bases', () => {
    const singles = (run) => plays(setup({ run: { 'AWY-SS': run }, bases: ['AWY-SS', null, null] }), fair())
      .filter((x) => (x.p.code === '1B' || x.p.code === '2B') && ['LF', 'CF', 'RF'].indexOf(x.p.fielder) >= 0);
    const adv = (run) => rate(singles(run), (x) => x.p.runners[0] >= 3);
    more(adv({ read: 0.05 }), adv({ read: 0.45 }), 0.03, 'first to third (or home) with a quick read');
    const outs = (run) => rate(singles(run), (x) => x.p.runners[0] === 0);
    assert.ok(outs({ judge: 0.02 }) <= outs({ judge: 0.4 }), 'fewer runners thrown out with good judgment');
    more(outs({ judge: 0.4 }), outs({ judge: 0.02 }), 0.005, 'poor judgment runs into outs');
  });

  t.test('runners going on the pitch get their jump, and are doubled off on a catch', () => {
    const list = fair();
    const still = plays(setup({ bases: ['AWY-SS', null, null] }), list);
    const going = plays(setup({ bases: ['AWY-SS', null, null] }), list, [0]);
    const third = (rows) => rate(rows.filter((x) => x.p.code === '1B' && ['LF', 'CF', 'RF'].indexOf(x.p.fielder) >= 0), (x) => x.p.runners[0] >= 3);
    more(third(going), third(still), 0.1, 'first to third on a single with the runner going');
    const dbl = (rows) => rate(rows.filter((x) => x.p.caught && x.p.code === 'LO'), (x) => x.p.runners[0] === 0);
    // state.md 517 (514's BALL.freeze): a runner who held can be doubled off too, on a liner (10 to 25 degrees) an infielder catches
    // (MLB 17 % with any runners on, 25 % with first and second; here first and second, eight draws, about .18); on an outfielder's
    // catch still never. Before, never on any.
    const flat = list.filter((c) => c.la >= 10 && c.la < 25), liners = [];
    for (let s = 0; s < 8; s++) liners.push(...plays(setup({ bases: ['AWY-SS', 'AWY-2B', null] }, 'freeze ' + s), flat).filter((x) => x.p.caught));
    const byInf = liners.filter((x) => INFIELD.indexOf(x.p.fielder) >= 0), gone = (x) => x.p.runners[0] === 0 || x.p.runners[1] === 0, held = rate(byInf, gone);
    assert.ok(byInf.length > 400 && held > 0.1 && held < 0.3, 'a runner who held is doubled off on some infielders\' catches: ' + held.toFixed(3) + ' of ' + byInf.length);
    assert.ok(liners.every((x) => INFIELD.indexOf(x.p.fielder) >= 0 || !gone(x)), 'and never on an outfielder\'s');
    more(dbl(going), 0.05, 0, 'line drives double off a runner who was going');
    // Ground balls: the runner going beats the force at second more often.
    const dp = (rows) => rate(rows.filter((x) => x.c.la < 10), (x) => x.p.code === 'DP');
    more(dp(still), dp(going), 0.03, 'fewer double plays with the runner going');
  });
};
