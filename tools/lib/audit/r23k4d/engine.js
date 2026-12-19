'use strict';
// R2.3k4d (state.md 310), the engine side: k4b's engine.js measure (tools/lib/audit/r23k4b/engine.js: the H3 matched share, the
// scatter and pair spreads, k4's spots, zone % and chase %, k2's tunnel chase) plus, by count group, zone % and BB %.
// Usage: node tools/lib/audit/r23k4d/engine.js [--seed=1] [--json=FILE]   (a B3_TWEAK applies first, as in k4b's)
// Count groups (Claude's defaults, pre-set): 'even-ahead' = balls <= strikes (0-0 included), 'behind' = balls > strikes (every
// 3-ball count). Zone % = the pitches in the engine's zone box (B3.data.inZone) among those thrown in the group. BB % in a group =
// walks / plate appearances that saw at least one pitch in the group (a walk: a ball taken at three balls).
const fs = require('fs');
const { loadCore } = require('../../load');
const C = require('../r23k1b/common');
const K4 = require('../r23k4/engine');
const SC = require('../r23k4b/scatter');
const Z = require('../zones');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 }, pad = 1.45 / 12;
const grp = (b, s) => (b > s ? 1 : 0), GN = ['even-ahead', 'behind'];

function run(seed) {
  const B3 = loadCore(), cap = 900000, S = C.store(cap, ['formH3', 'form30']);
  const sw = new Int8Array(cap).fill(-1), zn = new Int8Array(cap).fill(-1), iz = new Int8Array(cap).fill(-1);
  const T = B3.tune.PITCH, F = { breakFt: T.approach.breakFt, frontFt: T.approach.frontFt, g: T.approach.g, avgSpeedShare: T.avgSpeedShare };
  const throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve, pits = new Map(); let pa = 0, num = 0;
  // A PA is counted in a group when any of its pitches came in a count of that group (MLB's reading in mlb-count.js), and it is
  // closed when the next PA's first pitch comes (so every PA that saw a pitch is counted once, whatever ended it); a walk is a ball
  // taken at three balls.
  const cg = { n: [0, 0], z: [0, 0], pa: [0, 0], bb: [0, 0] }; let seen = [0, 0], walked = false;
  const close = () => { for (let k = 0; k < 2; k++) if (seen[k]) { cg.pa[k]++; if (walked) cg.bb[k]++; } seen = [0, 0]; walked = false; };
  B3.pitch.throw = function (g, a) {
    if (g.balls === 0 && g.strikes === 0) { close(); pa++; num = 0; }
    num++;
    const out = throw0(g, a), w = B3.pitch.who(g), t = C.typeIndex(a.type);
    const id = g.teams[1 - g.half].pitcher; let p = pits.get(id); if (p === undefined) { p = pits.size; pits.set(id, p); }
    g.__k4bi = -1; g.__k4dg = grp(g.balls, g.strikes); g.__k4db = g.balls; g.__k4ds = g.strikes;
    if (t >= 0) g.__k4bi = C.add(S, F, { pit: p, pa, num, t, m: w.throws === 'L' ? -1 : 1, spd: out.speed, ext: out.ext === undefined ? B3.tune.PIT.ext : out.ext, rx: out.rx || 0, rz: out.rz === undefined ? 6 : out.rz,
      px: out.x, pz: out.z, hx: out.hx, ivb: out.vz, tx: a.x, tz: a.z, cc: g.balls * 3 + g.strikes });
    return out;
  };
  B3.pitch.resolve = function (g, pitch, swing) {
    const r = resolve0(g, pitch, swing), i = g.__k4bi, k = g.__k4dg, inz = B3.data.inZone(pitch.x, pitch.z);
    if (i !== undefined && i >= 0) { sw[i] = swing && swing.swing ? 1 : 0; zn[i] = ZN[Z.attack(pitch.x, pitch.z, 3.5 - pad, 1.6 + pad)]; iz[i] = inz ? 1 : 0; g.__k4bi = -1; }
    if (k !== undefined) { cg.n[k]++; if (inz) cg.z[k]++; seen[k] = 1; }
    if (r && r.r === 'B' && g.__k4db === 3) walked = true;
    return r;
  };
  const t0 = Date.now(), Lg = B3.league.create(seed), SS = B3.season.create(Lg, {}); B3.season.sim(Lg, SS); close();
  return { B3, S, sw, zn, iz, cg, simS: (Date.now() - t0) / 1000 };
}

if (require.main === module) {
  const seed = arg('seed', '1'), t0 = Date.now(), { S, sw, zn, iz, cg, simS } = run(seed), P = C.pairs(S);
  const R = { seed, tweak: { k4c: process.env.B3_K4C || null, k4d: process.env.B3_K4D || null }, pitches: S.n, groups: {} };
  for (const d of S.defs) R.groups[d] = C.groups(S, P, d);
  R.scatter = SC.measure(S, P);
  R.spots = K4.spots(S, 'p');
  R.byPair = C.byPair(S, P, 'formH3');
  R.tunnel = K4.tunnel(S, sw, zn); R.plate = K4.plate(S, sw, iz);
  R.countGroups = {};
  for (let k = 0; k < 2; k++) R.countGroups[GN[k]] = { pitches: cg.n[k], zone_pct: 100 * cg.z[k] / cg.n[k], pa: cg.pa[k], bb_pct: 100 * cg.bb[k] / cg.pa[k] };
  R.sim_s = simS; R.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R, null, 1));
  const p = R.scatter.pairs.pooled;
  console.log(JSON.stringify({ matched: R.groups.formH3.matched, gap: [p.gx, p.gz], zone: R.plate.zone_pct, chase: R.plate.chase_pct, countGroups: R.countGroups, runtime_s: R.runtime_s }));
}
module.exports = { run };
