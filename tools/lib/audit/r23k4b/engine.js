'use strict';
// R2.3k4b (state.md 287), the engine side. Usage: node tools/lib/audit/r23k4b/engine.js [--seed=1] [--json=FILE]
// One season of a generated league (seasontest's), B3.pitch.throw and B3.pitch.resolve wrapped to log (no random draw, play unchanged).
// A B3_TWEAK (this folder's tweak.js: k4's closest point and the levers) applies first. Reads scatter.js's spreads (a pitcher is one
// player in this season: the same unit as MLB's pitcher-season), k1b's matched shares, k4's spots, zone % and chase %, and k2's tunnel chase.
const fs = require('fs');
const { loadCore } = require('../../load');
const C = require('../r23k1b/common');
const K4 = require('../r23k4/engine');
const SC = require('./scatter');
const Z = require('../zones');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 }, pad = 1.45 / 12;

function run(seed) {
  const B3 = loadCore(), cap = 900000, S = C.store(cap, ['formH3', 'form30']);
  const sw = new Int8Array(cap).fill(-1), zn = new Int8Array(cap).fill(-1), iz = new Int8Array(cap).fill(-1);
  const T = B3.tune.PITCH, F = { breakFt: T.approach.breakFt, frontFt: T.approach.frontFt, g: T.approach.g, avgSpeedShare: T.avgSpeedShare };
  const throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve, pits = new Map(); let pa = 0, num = 0;
  B3.pitch.throw = function (g, a) {
    if (g.balls === 0 && g.strikes === 0) { pa++; num = 0; }
    num++;
    const out = throw0(g, a), w = B3.pitch.who(g), t = C.typeIndex(a.type);
    const id = g.teams[1 - g.half].pitcher; let p = pits.get(id); if (p === undefined) { p = pits.size; pits.set(id, p); }
    g.__k4bi = -1;
    if (t >= 0) g.__k4bi = C.add(S, F, { pit: p, pa, num, t, m: w.throws === 'L' ? -1 : 1, spd: out.speed, ext: out.ext === undefined ? B3.tune.PIT.ext : out.ext, rx: out.rx || 0, rz: out.rz === undefined ? 6 : out.rz,
      px: out.x, pz: out.z, hx: out.hx, ivb: out.vz, tx: a.x, tz: a.z, cc: g.balls * 3 + g.strikes });
    return out;
  };
  B3.pitch.resolve = function (g, pitch, swing) {
    const r = resolve0(g, pitch, swing), i = g.__k4bi;
    if (i !== undefined && i >= 0) { sw[i] = swing && swing.swing ? 1 : 0; zn[i] = ZN[Z.attack(pitch.x, pitch.z, 3.5 - pad, 1.6 + pad)]; iz[i] = B3.data.inZone(pitch.x, pitch.z) ? 1 : 0; g.__k4bi = -1; }
    return r;
  };
  const Lg = B3.league.create(seed), SS = B3.season.create(Lg, {}); B3.season.sim(Lg, SS);
  return { B3, S, sw, zn, iz };
}

if (require.main === module) {
  const seed = arg('seed', '1'), t0 = Date.now(), { S, sw, zn, iz } = run(seed), P = C.pairs(S);
  const R = { seed, tweak: { k4: process.env.B3_K4 || null, k4b: process.env.B3_K4B || null }, pitches: S.n, groups: {} };
  for (const d of S.defs) R.groups[d] = C.groups(S, P, d);
  R.scatter = SC.measure(S, P);
  R.spots = K4.spots(S, 'p');
  R.byPair = C.byPair(S, P, 'formH3');
  R.tunnel = K4.tunnel(S, sw, zn); R.plate = K4.plate(S, sw, iz);
  R.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R, null, 1));
  const p = R.scatter.pairs.pooled;
  console.log(JSON.stringify({ matched: R.groups.formH3.matched, gap: [p.gx, p.gz], zone: R.plate.zone_pct, chase: R.plate.chase_pct, runtime_s: R.runtime_s }));
}
module.exports = { run };
