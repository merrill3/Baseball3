// The movement bridge (the ratings overhaul's R2.1c, Dec 12, 2026; docs/overhaul/phase2-r21.md section 2): one fixed scenario played
// pitch by pitch, so the code before R2.1c (a pitch's grade, a movement multiplier) and after it (movement in inches against the
// type's norm) can be compared number for number. tools/makebridge.js ran it on the code before R2.1c (branch
// claude/optimistic-rubin-5osy34 at 0cf1779) and wrote tools/tests/fixtures/bridge-r21c.json; tools/tests/bridge.test.js runs it on
// today's code with every pitcher at Spin 50 and his pitches' own shape and speed residuals at 0 (opts.norm), and checks every
// number matches: a pitch at its type's norm plays exactly as its grade did.
'use strict';
const { pair } = require('./testteams');

const CASES = [
  { id: 'avg', mastery: {}, armSlot: 50, extension: 50, throws: 'R', pitches: 0 },
  { id: 'mix1', mastery: { FF: 80, SI: 30, SL: 65, CH: 20, CU: 95 }, armSlot: 20, extension: 70, throws: 'R', pitches: 0 },
  { id: 'mix2', mastery: { FF: 20, SI: 90, SL: 35, CH: 75, CU: 5 }, armSlot: 85, extension: 35, throws: 'L', pitches: 0 },
  { id: 'tired', mastery: { FF: 70, SI: 45, SL: 85, CH: 55, CU: 40 }, armSlot: 60, extension: 50, throws: 'R', pitches: 110 },
  { id: 'worn', mastery: { FF: 99, SI: 1, SL: 50, CH: 90, CU: 70 }, armSlot: 40, extension: 60, throws: 'L', pitches: 160 }
];
const TYPES = ['FF', 'SI', 'SL', 'CH', 'CU'];
const SPOTS = [[0, 2.55], [0.6, 2.2], [-0.9, 3.1], [1.25, 1.7], [0.2, 3.6], [-0.4, 1.4]];
const LEVELS = [1, 10, 20, 35, 50, 65, 80, 90, 99];
const r9 = (x) => (typeof x === 'number' ? Math.round(x * 1e9) / 1e9 : x);

// Plays the scenario on a loaded core: { pitches: [...], use: { type: [usePull at each level] } }. opts.norm: Spin 50 and the
// pitches' own residuals off (sim.pit.resid {}), for today's code; opts.soft: the pitcher's pinned soft. opts.move(B3, type, points): what usePull takes for a pitch of
// that Mastery (the code before R2.1c: its multiplier; today: its inches against the norm).
function run(B3, opts) {
  opts = opts || {};
  const out = [];
  for (const c of CASES) {
    const t = pair();
    const p = t.home.players['HOM-SP'];
    p.throws = c.throws; p.bats = c.throws;
    p.ratings = { extension: c.extension, spin: 50 };
    p.tendencies = { armSlot: c.armSlot };
    p.arsenal = {};
    for (const type of p.pitches) p.arsenal[type] = { mastery: c.mastery[type] === undefined ? 50 : c.mastery[type], shape: 0 };
    // (opts.soft: the pinned pit.soft the old code had, 0.95, where R2.1c's runs moved the pin: the bridge checks the movement alone.)
    // (R2.1f: no scatter either, scat {}: a pitch at its norm breaks the same every throw, as before R2.1f.)
    if (opts.norm) p.sim = { pit: Object.assign({ resid: {}, scat: {} }, opts.soft === undefined ? {} : { soft: opts.soft }) };
    const g = B3.game.create(Object.assign(t, { type: 'regular', rng: B3.rng.create('bridge ' + c.id) }));
    const live = g.teams[1].live['HOM-SP'];
    live.pitches = c.pitches;
    for (const type of TYPES) {
      for (let i = 0; i < 12; i++) {
        const s = SPOTS[i % SPOTS.length];
        const pitch = B3.pitch.throw(g, { type: type, x: s[0], z: s[1] });
        const e = B3.pitch.expect(g, pitch);
        const tm = B3.pitch.cpuTiming(g, pitch);
        const lk = B3.pitch.look(g, pitch);
        const res = B3.pitch.resolve(g, pitch, i % 3 === 2 ? { swing: false } : { swing: true, timing: tm });
        const c2 = res.contact || {};
        out.push([c.id, type, i, pitch.speed, pitch.x, pitch.z, pitch.ms, pitch.read ? 1 : 0, pitch.grade === undefined ? pitch.move : pitch.grade,
          e.mean, e.sd, tm, lk.edge, res.r, res.off, res.bat, res.ev, c2.ev, c2.la, c2.sp].map(r9));
      }
    }
  }
  const use = {};
  for (const type of TYPES) use[type] = LEVELS.map((L) => r9(B3.ratings.usePull(type, opts.move(B3, type, L))));
  return { pitches: out, use: use };
}

module.exports = { run, CASES, TYPES, LEVELS };
