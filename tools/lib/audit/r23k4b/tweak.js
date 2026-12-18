'use strict';
// R2.3k4b (state.md 287): the candidate levers, as a B3_TWEAK (tools/lib/load.js). Nothing here is in js/ or tune.js; the packet
// ships nothing. k4's closest point comes first (B3_K4, its tweak.js: 'resid:1.28' = typeSpot in residual form, CPU.pitch.zone x 1.28),
// then the levers in B3_K4B = 'name=value,name=value' (each off when absent):
//   cmdx, cmdz   Command's scatter x this on that axis (>= 1): the target moved by N(0, the pitcher's commandSd x fade x sqrt(k^2 - 1)),
//                so the plate spot's scatter is the old one x k (in quadrature; the wild-miss tail and the manager's use of that scatter as they are).
//   brk          MOVE.scatter (each throw's own break scatter, every type) v and h x this.
//   relx, relz   a per-throw release draw, inches, SD on that axis (the engine has none: one release point a pitcher): the pitcher's relX / relZ
//                moved for that throw only, so the approach angles follow (pitch.js approach()).
//   relt         k = the per-type release offsets, MLB's mean and k x its between-pitcher SD (out/mlb.json, 2024), a fixed draw per pitcher x type.
//   driftx, driftz   a per-game aim drift, inches: a fixed offset per pitcher x game x type, N(0, this), on that axis (x glove-side
//                mirrored). MLB's season spread of the plate spot is wider than its pitch-to-pitch spread (the aim moves from game to
//                game); the engine's is not. Consecutive pitches in one game share it, so the pitch-to-pitch spread barely moves.
//   relc         the plate spot follows the release offsets (relx/relz/relt, less the type's mean offset) by this share (glove-side release, glove-side
//                plate): MLB's release and plate terms of the pair gap correlate (+0.22 x, +0.19 z, 2024-26); the engine's do not.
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
  const games = new WeakMap();
  function drift(g, id, type) {
    let m = games.get(g); if (!m) { m = new Map(); games.set(g, m); }
    const k = id + ':' + type; let o = m.get(k);
    if (!o) { o = [L.driftx ? side.normal(0, L.driftx / 12) : 0, L.driftz ? side.normal(0, L.driftz / 12) : 0]; m.set(k, o); }
    return o;
  }
  const throw0 = B3.pitch.throw;
  B3.pitch.throw = function (g, a) {
    const w = B3.pitch.who(g), pit = w.p.pit, id = g.teams[1 - g.half].pitcher, glove = w.throws === 'L' ? -1 : 1;
    const rx0 = pit.relX, rz0 = pit.relZ;
    let ox = 0, oz = 0, mx = 0, mz = 0; // mx, mz: the type's mean release offset (relt), which relc doesn't carry to the plate
    if (L.relx) ox += side.normal(0, L.relx / 12);
    if (L.relz) oz += side.normal(0, L.relz / 12);
    if (REL && REL[a.type]) { const R = REL[a.type], s = draw(id, a.type, L.relt * R.sdx / 12, L.relt * R.sdz / 12, 'rel'); mx = R.dx / 12; mz = R.dz / 12; ox += mx + s[0]; oz += mz + s[1]; }
    let b = a;
    if (cx || cz || SPT || L.driftx || L.driftz || (L.relc && (ox !== mx || oz !== mz))) {
      const sd = pit.commandSd * Math.exp(T.PITCH.fade.command * B3.pitch.fade(w.p, w.live));
      let dx = cx ? side.normal(0, sd * cx) : 0, dz = cz ? side.normal(0, sd * cz) : 0;
      if (SPT && SPT[a.type]) { const s = draw(id, a.type, L.spts * SPT[a.type].x, L.spts * SPT[a.type].z, 'spt'); dx += glove * s[0]; dz += s[1]; }
      if (L.driftx || L.driftz) { const o = drift(g, id, a.type); dx += glove * o[0]; dz += o[1]; }
      if (L.relc) { dx += glove * L.relc * (ox - mx); dz += L.relc * (oz - mz); }
      b = Object.assign({}, a, { x: a.x + dx, z: a.z + dz });
    }
    // relX is to the arm side (pitch.js: rx = -mirror x relX, catcher's view); x' (+ glove side) = -relX, so a glove-side move is -relX.
    if (ox || oz) { pit.relX = rx0 - ox; pit.relZ = rz0 + oz; }
    try { return throw0(g, b); } finally { pit.relX = rx0; pit.relZ = rz0; }
  };
};
