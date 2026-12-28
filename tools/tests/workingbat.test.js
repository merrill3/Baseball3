// The working bat, m9 (R2.4 step 7b2g1n, state.md 592; the sheet: tools/lib/audit/r24-07b2g1m/sheet.md): the *when* error set for the
// pitcher's own fastballs (TIMING.off, pit.usual) and the bat's four new parts (SWING.bat's rise, side, high and tie). All off by default.
'use strict';
const assert = require('assert');
const path = require('path');
const { loadCore } = require('../lib/load');
const { pair, average, generatedPair } = require('../lib/testteams');

const AUDIT = path.join(__dirname, '..', 'lib', 'audit');
const M9 = require(path.join(AUDIT, 'r24-07b2g1m', 'arms', 'm9.json'));
const BAT546 = require(path.join(AUDIT, 'r24-07b2g1', 'arms', 'a.json')); // 546's own arm: SWING.bat without the four new parts
const near = (a, b, tol, msg) => assert.ok(Math.abs(a - b) <= tol, (msg || '') + ': ' + a.toFixed(4) + ' is not within ' + tol + ' of ' + b.toFixed(4));

// A game at its first pitch, AWY-CF up against HOM-SP, with an arm's levers on (null: today's bat).
function setup(arm, o) {
  o = o || {};
  const B3 = loadCore();
  for (const k in arm || {}) { const p = k.split('.'), z = p.pop(); p.reduce((x, y) => x[y], B3.tune)[z] = JSON.parse(JSON.stringify(arm[k])); }
  if (B3.tune.moveClear) B3.tune.moveClear();
  if (o.tune) o.tune(B3.tune);
  const t = pair(), b = t.away.players['AWY-CF'], p = t.home.players['HOM-SP'];
  b.bats = o.bats || 'R'; p.throws = o.throws || 'R';
  p.sim = { pit: Object.assign({ scat: {} }, o.pit || {}) };
  if (o.bat) b.sim = { bat: o.bat };
  const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('working bat') }));
  if (o.usual) g.teams[1].inp['HOM-SP'].pit.usual = o.usual; // his usual fastball, by hand
  return { B3: B3, g: g };
}
// Everything a pitch gives, in one number: 1,000 throws of every type here and there, each timed and swung at; the rng's state with it.
function played(e, part) {
  const { B3, g } = e, TY = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], out = [];
  for (let i = 0; i < 1000; i++) {
    g.balls = i % 4; g.strikes = i % 3;
    const p = B3.pitch.throw(g, { type: TY[i % 7], x: (i % 5 - 2) * 0.4, z: 1.6 + (i % 4) * 0.6 }), tm = B3.pitch.cpuTiming(g, p);
    out.push(part === 'timing' ? tm : [tm, B3.pitch.resolve(g, p, { swing: true, timing: tm })]);
  }
  let h = 2166136261; for (const c of JSON.stringify([out, g.rng.save()])) h = Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0;
  return h.toString(16);
}
const plain = (o) => Object.assign({ type: 'FF', speed: 94, x: 0, z: 2.4, hx: 0, vz: 8, rx: 0, ext: 6.4, move: 1, throws: 'R', read: true, fade: 0 }, o);
// The *when* error of the same pitch on the same luck.
const timed = (e, p) => { e.g.rng.load(e.B3.rng.create('one draw').save()); return e.B3.pitch.cpuTiming(e.g, p); };

module.exports = function (t) {
  t.test('off by default: the timing, the swing and the luck they use are what they were before the step', () => {
    const e = setup(null);
    assert.strictEqual(e.B3.tune.TIMING.off, null); assert.strictEqual(e.B3.tune.SWING.bat, null);
    // The numbers: this same function on the engine before the step (the work branch at acbe37b6).
    assert.strictEqual(played(e, 'timing'), '8044f2c1', 'cpuTiming');
    assert.strictEqual(played(setup(null)), 'a508b087', 'and resolve');
  });

  t.test('546\'s arm, whose SWING.bat has none of the four new parts, plays as before', () => {
    const J = BAT546['SWING.bat']; for (const k of ['rise', 'side', 'high', 'tie']) assert.strictEqual(J[k], undefined);
    assert.strictEqual(played(setup(BAT546)), '219fddd5');
  });

  t.test('TIMING.off: a plain pitch is met at `mid` for its gap under his usual fastball', () => {
    // A 94 mph fastball is one the average hitter gears up for in full (timingTop 92), so `late` adds nothing; first pitch of the at-bat.
    const O = M9['TIMING.off'], e = setup(M9, { usual: 94, pit: { perc: 1 }, bat: { timingLean: 0 } }), wait = e.B3.tune.TIMING.wait[0][0];
    O.gap.forEach((gap, i) => {
      let s = 0; for (let n = 0; n < 20000; n++) s += e.B3.pitch.cpuTiming(e.g, plain({ speed: 94 - gap }));
      near(s / 20000 - O.count[0] * wait - O.keep[0], O.mid[i], 0.5, gap + ' mph under');
    });
  });

  t.test('TIMING.off: whether he read the pitch doesn\'t move his timing', () => {
    const e = setup(M9), today = setup(null);
    for (const type of ['FF', 'FC', 'SL', 'CU', 'CH']) {
      const p = { type: type, speed: type === 'FF' ? 94 : 85, x: 0.3, hx: 4, vz: 3, rx: -1.8 };
      assert.strictEqual(timed(e, plain(Object.assign({ read: true }, p))), timed(e, plain(Object.assign({ read: false }, p))), type);
    }
    assert.notStrictEqual(timed(today, plain({ type: 'CH', speed: 85, read: true })), timed(today, plain({ type: 'CH', speed: 85, read: false })), 'today it does');
  });

  t.test('TIMING.off: a left-hander against a left-hander is the right-handed pair in the mirror, but for `left`', () => {
    const O = M9['TIMING.off'], noLeft = (T) => { T.TIMING.off.left = 0; }, pit = { perc: 1 };
    const RR = setup(M9, { usual: 95.5, pit: pit }), LL = setup(M9, { bats: 'L', throws: 'L', usual: 95.5, pit: pit }), LL0 = setup(M9, { bats: 'L', throws: 'L', usual: 95.5, pit: pit, tune: noLeft }), M = RR.B3.tune.TIMING, top = RR.B3.tune.BAT.timingTop;
    const lateAt = (mph) => M.latePerMph * M.lateSoft * Math.log(1 + Math.exp((mph - top) / M.lateSoft)), part = O.late * (lateAt(95.5 + O.left) - lateAt(95.5)) * (1 - M.gearUp);
    assert.ok(part > 0.05, 'left is worth something here: ' + part);
    for (const p of [{ speed: 95, x: -0.6, hx: -7, vz: 16, rx: -2 }, { type: 'SI', speed: 94, x: 0.5, hx: -15, vz: 7, rx: -2.6 }, { type: 'SL', speed: 86, x: 0.7, hx: 5, vz: 2, rx: -1.5 }, { type: 'CH', speed: 86, x: -0.4, hx: -14, vz: 5, rx: -2.2 }]) {
      const r = timed(RR, plain(p)), q = plain(Object.assign({ throws: 'L' }, p, { x: -p.x, hx: -p.hx, rx: -p.rx }));
      assert.strictEqual(timed(LL0, q), r, 'the mirror, ' + (p.type || 'FF')); near(timed(LL, q) - r, part, 0.0101, 'and `left`, ' + (p.type || 'FF'));
      // Each of the three signs counts: turning one alone moves it.
      for (const k of ['x', 'hx', 'rx']) assert.notStrictEqual(timed(LL0, Object.assign({}, q, { [k]: p[k] })), r, k + ', ' + (p.type || 'FF'));
    }
  });

  t.test('pit.usual: his four-seamer and sinker as he throws them; without either, his velocity; not there with the lever off', () => {
    const on = setup(M9).B3, off = setup(null).B3, T = on.tune;
    const who = (pitches) => { const x = average('HOM', 'Home Testers').players['HOM-SP']; x.pitches = pitches; x.arsenal = {}; for (const k of pitches) x.arsenal[k] = { mastery: 50, shape: 0 }; return x; };
    const own = (pit, x) => pit.velo * T.shareOf(x) + T.ownSpeed(x, pit.resid[x]);
    const si = on.ratings.hooks(who(['SI', 'SL', 'CH'])).pit, ff = on.ratings.hooks(who(['FF', 'SL', 'CH'])).pit, two = on.ratings.hooks(who(['FF', 'SI', 'SL'])).pit, none = on.ratings.hooks(who(['FC', 'SL', 'CU'])).pit;
    near(si.usual, own(si, 'SI'), 1e-9, 'a sinkerballer: his sinker'); near(ff.usual, own(ff, 'FF'), 1e-9, 'a four-seamer only');
    const a = own(two, 'FF'), b = own(two, 'SI'); assert.ok(Math.abs(a - b) > 0.01 && two.usual > Math.min(a, b) && two.usual < Math.max(a, b), 'both: between the two');
    assert.strictEqual(none.usual, none.velo, 'neither: his velocity');
    assert.ok(!('usual' in off.ratings.hooks(who(['FF', 'SI', 'SL'])).pit), 'off: not worked out');
  });

  t.test('pit.usual reaches a game: a generated pitcher\'s inputs carry it with the lever on; off, they are as before the step', () => {
    const inputs = (arm) => { const { B3 } = setup(arm), out = []; for (let k = 0; k < 3; k++) { const p = generatedPair(B3, B3.rng.create('usual ' + k)), g = B3.game.create(Object.assign(p, { type: 'regular', rng: B3.rng.create('g' + k) }));
      g.teams.forEach((t, i) => { const P = (i ? p.home : p.away).players; for (const id in P) if (P[id].pitches && P[id].pitches.length) out.push({ x: P[id], pit: t.inp[id].pit, T: B3.tune }); }); } return out; };
    const on = inputs(M9), off = inputs(null), only = on.filter((r) => r.x.pitches.includes('SI') && !r.x.pitches.includes('FF'));
    assert.ok(on.length >= 50 && only.length > 0, on.length + ' pitchers, ' + only.length + ' with a sinker and no four-seamer');
    for (const r of on) assert.ok(Number.isFinite(r.pit.usual), r.x.id + ' has it');
    for (const r of only) near(r.pit.usual, r.pit.velo * r.T.shareOf('SI') + r.T.ownSpeed('SI', r.pit.resid.SI), 1e-9, 'his sinker\'s speed');
    for (const r of off) assert.strictEqual(r.pit.usual, undefined, 'off: none');
    let h = 2166136261; for (const c of JSON.stringify(off.map((r) => r.pit))) h = Math.imul(h ^ c.charCodeAt(0), 16777619) >>> 0;
    assert.strictEqual(h.toString(16), '6595af33', 'off: every pitcher\'s inputs are the ones of the engine at acbe37b6');
  });

  t.test('SWING.bat.tie: a degree of the bat\'s own draw of direction lifts its climb .59', () => {
    // The same swings on the same luck, the bat's own draw set to 0 and then to 10 degrees.
    const climbs = (arm, turned) => { const e = setup(arm), { B3, g } = e, J = B3.tune.SWING.bat, was = g.rng.normal, out = []; let p = plain({ vaa: -5, hx: -7, vz: 15, rx: -2 });
      for (let i = 0; i < 400; i++) { g.rng.load(B3.rng.create('tie ' + i).save()); g.rng.normal = function (m, s) { const x = was.call(g.rng, m, s); return s === J.sd ? turned : x; }; const r = B3.pitch.resolve(g, p, { swing: true, timing: 0 }); out.push(r.contact && Math.abs(r.contact.la) < 80 ? r.contact.aa : null); }
      return out; };
    const lift = (arm) => { const a = climbs(arm, 0), b = climbs(arm, 10), d = a.map((x, i) => (x === null || b[i] === null ? null : b[i] - x)).filter((x) => x !== null); assert.ok(d.length > 80, d.length + ' balls'); return d; };
    for (const d of lift(M9)) near(d, 5.9, 0.101, 'ten degrees');
    const loose = Object.assign({}, M9, { 'SWING.bat': Object.assign({}, M9['SWING.bat'], { tie: 0 }) });
    for (const d of lift(loose)) near(d, 0, 0.101, 'without it, nothing');
  });
};
