'use strict';
// R2.3k4b (state.md 287): the candidate levers, as a B3_TWEAK (tools/lib/load.js). Nothing here is in js/ or tune.js; the packet
// ships nothing. k4's closest point comes first (B3_K4, its tweak.js: 'resid:1.28' = typeSpot in residual form, CPU.pitch.zone x 1.28),
// then the levers in B3_K4B = 'name=value,name=value' (each off when absent):
//   cmdx, cmdz   Command's scatter x this on that axis (>= 1): the target moved by N(0, his commandSd x his fade x sqrt(k^2 - 1)),
//                so the plate spot's scatter is his x k (in quadrature; the wild-miss tail and the manager's use of his scatter as they are).
//   brk          MOVE.scatter (each throw's own break scatter, every type) v and h x this.
//   relx, relz   a per-throw release draw, inches, SD on that axis (the engine has none: one release point a pitcher): his relX / relZ
//                moved for that throw only, so the approach angles follow (pitch.js approach()).
//   relt         1 = the per-type release offsets, MLB's mean and between-pitcher SD (out/mlb.json, 2024), a fixed draw per pitcher x type.
//   spts         the typeSpot's spread across pitchers x this (1 = MLB's between-pitcher SD of the type's spot gap less the engine's):
//                a fixed draw per pitcher x type around k4's league offset.
// Draws come from a side stream (B3.rng.create of a fixed string: per throw 'k4b:' + game seed text is not available, so one stream
// per sandbox; per pitcher x type draws from a stream seeded by the player's id, the half's pitcher, and type), so the game's own stream is untouched
// except through what the moved pitches change.
const path = require('path');

module.exports = function (B3) {
  if (process.env.B3_K4) require(path.join(__dirname, '../r23k4/tweak.js'))(B3);
  const spec = process.env.B3_K4B || '';
  const L = {}; for (const kv of spec.split(',')) { if (!kv) continue; const [k, v] = kv.split('='); L[k] = Number(v); }
  if (!Object.keys(L).length) return;
  const T = B3.tune, side = B3.rng.create('k4b-side');
  if (L.brk && L.brk !== 1) for (const t of Object.keys(T.MOVE.scatter)) { const s = T.MOVE.scatter[t]; if (s) T.MOVE.scatter[t] = Object.assign({}, s, { v: s.v * L.brk, h: s.h * L.brk }); }
  const fixed = new Map();
  function draw(id, type, sdx, sdz, tag) {
    const k = tag + id + ':' + type; let o = fixed.get(k);
    if (!o) { const r = B3.rng.create(k); o = [r.normal(0, 1), r.normal(0, 1)]; fixed.set(k, o); }
    return [o[0] * sdx, o[1] * sdz];
  }
  let REL = null, SPT = null;
  if (L.relt) REL = require('./out/rel-type.json');
  if (L.spts) SPT = require('./out/spot-spread.json');
  const cx = L.cmdx && L.cmdx > 1 ? Math.sqrt(L.cmdx * L.cmdx - 1) : 0, cz = L.cmdz && L.cmdz > 1 ? Math.sqrt(L.cmdz * L.cmdz - 1) : 0;
  const throw0 = B3.pitch.throw;
  B3.pitch.throw = function (g, a) {
    const w = B3.pitch.who(g), pit = w.p.pit, id = g.teams[1 - g.half].pitcher, glove = w.throws === 'L' ? -1 : 1;
    let b = a;
    if (cx || cz || SPT) {
      const sd = pit.commandSd * Math.exp(T.PITCH.fade.command * B3.pitch.fade(w.p, w.live));
      let dx = cx ? side.normal(0, sd * cx) : 0, dz = cz ? side.normal(0, sd * cz) : 0;
      if (SPT && SPT[a.type]) { const s = draw(id, a.type, L.spts * SPT[a.type].x, L.spts * SPT[a.type].z, 'spt'); dx += glove * s[0]; dz += s[1]; }
      b = Object.assign({}, a, { x: a.x + dx, z: a.z + dz });
    }
    const rx0 = pit.relX, rz0 = pit.relZ;
    let ox = 0, oz = 0;
    if (L.relx) ox += side.normal(0, L.relx / 12);
    if (L.relz) oz += side.normal(0, L.relz / 12);
    if (REL && REL[a.type]) { const R = REL[a.type], s = draw(id, a.type, R.sdx / 12, R.sdz / 12, 'rel'); ox += R.dx / 12 + s[0]; oz += R.dz / 12 + s[1]; }
    // relX is to his arm side (pitch.js: rx = -mirror x relX, catcher's view); x' (+ glove side) = -relX, so a glove-side move is -relX.
    if (ox || oz) { pit.relX = rx0 - ox; pit.relZ = rz0 + oz; }
    try { return throw0(g, b); } finally { pit.relX = rx0; pit.relZ = rz0; }
  };
};
