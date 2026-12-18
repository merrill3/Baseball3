'use strict';
// R2.3k1b item (c): the candidate fixes, each alone, as a B3_TWEAK (tools/lib/load.js). Measuring only: nothing here goes into js/ or
// tune.js. Set B3_K1B to one of:
//   aim:W[:axes]   the plate spot by type: each pitch's target moves by W x (the early-path weight ratio b / a_l on H3's definition) x
//                  (its planned push less his primary fastball's), so at W = 1 a pitch aimed at a spot starts on the fastball's early
//                  path to that spot (the break carries it). Push: the type's norm break at his arm angle, extension and planned
//                  speed (B3.tune.moveModel), and gravity over the flight's time. Primary fastball: FF, else SI, else FC; it doesn't
//                  move. axes 'xz' (default), 'x' or 'z'. No random draw.
//   choice:K       the choice of next pitch (R2.3k2's rejection, for every pitcher alike): a plan (type and target) whose planned early
//                  path (H3's definition) matches the PA's previous thrown pitch's is taken x exp(K x match) as often, match = max(0,
//                  1 - distance / 5.213 in), by rejection over at most 20 plans; later plans from a side stream seeded by the game's
//                  state, so the rest of the pitch draws the same numbers.
//   breakFt:F      the early-break shape: PITCH.approach.breakFt = F (the induced break built over the last F ft; 42 now). It moves
//                  the early path and the approach angles (B3.pitch.approach), so play moves too.
const C = require('./common');
const spec = (process.env.B3_K1B || '').split(':');

module.exports = function (B3) {
  const T = B3.tune, mode = spec[0], v = Number(spec[1]);
  if (!mode) return;
  if (mode === 'breakFt') { T.PITCH.approach.breakFt = v; return; }
  const F = () => ({ breakFt: T.PITCH.approach.breakFt, frontFt: T.PITCH.approach.frontFt, g: T.PITCH.approach.g, avgSpeedShare: T.PITCH.avgSpeedShare });
  // The planned push [x, z] ft (catcher's view) and the weights on H3's definition, for type t aimed by pitcher w.
  function plan(w, t) {
    const pit = w.p.pit, ty = B3.data.PITCH[t]; if (!ty || !T.MOVE.model[t]) return null;
    const mirror = w.throws === 'L' ? -1 : 1, ext = pit.ext === undefined ? T.PIT.ext : pit.ext;
    const gap = pit.gaps ? pit.gaps[t] : undefined, speed = gap === undefined ? pit.velo * ty.v : pit.velo - gap;
    const b = T.moveModel(t, speed, pit.armAngle, ext), f0 = F(), yr = 60.5 - ext, D = yr - f0.frontFt, tt = D / (speed * C.MPH * f0.avgSpeedShare);
    const f = 1 / Math.pow(Math.min(1, (f0.breakFt - f0.frontFt) / D), 2), s30 = (yr - 30) / D, s50 = (yr - 50) / D;
    return { push: [f * (-mirror * b[1]) / 12, f * b[0] / 12 - 0.5 * f0.g * tt * tt], al: s30 - s50, b: s30 * (1 - s30) - s50 * (1 - s50), speed, ext, rx: -mirror * (pit.relX || 0), rz: pit.relZ === undefined ? 6 : pit.relZ, ivb: b[0], hx: -mirror * b[1] };
  }
  const cpu = B3.manager.cpu, pitch0 = cpu.pitch;
  if (mode === 'aim') {
    const ax = spec[2] || 'xz';
    cpu.pitch = function (d, g) {
      const a = pitch0(d, g), w = B3.pitch.who(g), prim = ['FF', 'SI', 'FC'].find((t) => d.pitches.includes(t));
      if (!prim || a.type === prim) return a;
      const p = plan(w, a.type), q = plan(w, prim); if (!p || !q) return a;
      const k = v * p.b / p.al;
      return Object.assign({}, a, { x: a.x + (ax.includes('x') ? k * (p.push[0] - q.push[0]) : 0), z: a.z + (ax.includes('z') ? k * (p.push[1] - q.push[1]) : 0) });
    };
    return;
  }
  if (mode === 'choice') {
    const throw0 = B3.pitch.throw;
    B3.pitch.throw = function (g, a) {
      const out = throw0(g, a), w = B3.pitch.who(g), m = 1;
      const T3 = C.terms(F(), out.speed, out.ext === undefined ? T.PIT.ext : out.ext, out.rx || 0, out.rz === undefined ? 6 : out.rz, out.x, out.z, out.hx, out.vz).h3;
      g.__k1bPrev = { type: a.type, ep: [T3[0][0] + T3[1][0] + T3[2][0] + T3[3][0], T3[0][1] + T3[1][1] + T3[2][1] + T3[3][1]] };
      return out;
    };
    cpu.pitch = function (d, g) {
      let a = pitch0(d, g);
      const pv = g.balls === 0 && g.strikes === 0 ? null : g.__k1bPrev; if (!pv) return a;
      const w = B3.pitch.who(g), side = B3.rng.create('k1b:' + g.rng.save().join(','));
      const ep = (pa) => { const p = plan(w, pa.type); if (!p) return null; const q = C.terms(F(), p.speed, p.ext, p.rx, p.rz, pa.x, pa.z, p.hx, p.ivb).h3; return [q[0][0] + q[1][0] + q[2][0] + q[3][0], q[0][1] + q[1][1] + q[2][1] + q[3][1]]; };
      for (let i = 1; i <= 20; i++) {
        const e = ep(a), mt = !e || a.type === pv.type ? 0 : Math.max(0, 1 - 12 * Math.hypot(e[0] - pv.ep[0], e[1] - pv.ep[1]) / C.CUT[0]);
        if (side.chance(Math.exp(v * (mt - 1))) || i === 20) return a;
        const r0 = g.rng; g.rng = side; try { a = pitch0(d, g); } finally { g.rng = r0; }
      }
      return a;
    };
    return;
  }
  throw new Error('B3_K1B: aim:W, choice:K or breakFt:F');
};
