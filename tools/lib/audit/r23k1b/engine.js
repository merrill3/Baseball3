'use strict';
// R2.3k1b, the engine side. Usage: node tools/lib/audit/r23k1b/engine.js [--seed=1] [--json=FILE] [--table=FILE]
// Plays one season of a generated league (seasontest's: B3.league.create(seed), B3.season.sim) with B3.pitch.throw wrapped to log every
// throw (no random draw, play unchanged: the logger only reads the throw's output), and reads it as mlb.js reads MLB: the groups on the
// engine's flight formula (formH3: H3's definition; form30: R2.3k2's, y = 30 ft from the release), the type pairs, the release by
// type, the arsenal-only share, the sequence, and the target against the scatter. A B3_TWEAK (tools/lib/load.js) applies first, so a
// sweep point is read the same way; the flight constants come from B3.tune (PITCH.approach, avgSpeedShare) after the tweak.
const fs = require('fs');
const { loadCore } = require('../../load');
const C = require('./common');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function logger(B3, S) {
  const throw0 = B3.pitch.throw, pits = new Map(); let pa = 0, num = 0;
  const T = B3.tune.PITCH, F = { breakFt: T.approach.breakFt, frontFt: T.approach.frontFt, g: T.approach.g, avgSpeedShare: T.avgSpeedShare };
  B3.pitch.throw = function (g, a) {
    if (g.balls === 0 && g.strikes === 0) { pa++; num = 0; }
    num++;
    const out = throw0(g, a), w = B3.pitch.who(g), t = C.typeIndex(a.type);
    const key = (1 - g.half) + ':' + g.teams[1 - g.half].pitcher; let p = pits.get(key); if (p === undefined) { p = pits.size; pits.set(key, p); }
    if (t >= 0) C.add(S, F, { pit: p, pa, num, t, m: w.throws === 'L' ? -1 : 1, spd: out.speed, ext: out.ext === undefined ? B3.tune.PIT.ext : out.ext, rx: out.rx || 0, rz: out.rz === undefined ? 6 : out.rz,
      px: out.x, pz: out.z, hx: out.hx, ivb: out.vz, tx: a.x, tz: a.z, cc: g.balls * 3 + g.strikes });
    return out;
  };
  return F;
}

function run(seed, tweakFirst) {
  const B3 = loadCore(), S = C.store(900000, ['formH3', 'form30']);
  const F = logger(B3, S);
  const L = B3.league.create(seed), SS = B3.season.create(L, {}); B3.season.sim(L, SS);
  return { B3, S, F, L, SS };
}

// Scatter against target: SD of plate spot - target (in), by type; the target's own spread within pitcher-type (in).
function aim(S) {
  const out = {};
  for (let t = 0; t < 8; t++) {
    let n = 0, qx = 0, qz = 0; const acc = new Map();
    for (let i = 0; i < S.n; i++) if (S.t[i] === t && Number.isFinite(S.tx[i])) { n++; qx += (12 * (S.px[i] - S.tx[i])) ** 2; qz += (12 * (S.pz[i] - S.tz[i])) ** 2; let o = acc.get(S.pit[i]); if (!o) { o = [0, 0, 0, 0, 0]; acc.set(S.pit[i], o); } o[0]++; o[1] += S.tx[i]; o[2] += S.tz[i]; o[3] += S.tx[i] ** 2; o[4] += S.tz[i] ** 2; }
    let a = 0, sx = 0, sz = 0; for (const o of acc.values()) if (o[0] >= 30) { a++; sx += 12 * Math.sqrt(o[3] / o[0] - (o[1] / o[0]) ** 2); sz += 12 * Math.sqrt(o[4] / o[0] - (o[2] / o[0]) ** 2); }
    if (n) out[C.TY[t]] = { n, scatter_x: C.sig(Math.sqrt(qx / n)), scatter_z: C.sig(Math.sqrt(qz / n)), target_sd_x: C.sig(sx / a), target_sd_z: C.sig(sz / a) };
  }
  return out;
}

// Plate spot by type (league, mirrored), mean and SD within pitcher-type (in): the same for both sides, for the location table.
function spots(S) {
  const out = {};
  for (let t = 0; t < 8; t++) {
    let n = 0, sx = 0, sz = 0; const acc = new Map();
    for (let i = 0; i < S.n; i++) if (S.t[i] === t) { n++; sx += S.px[i]; sz += S.pz[i]; let o = acc.get(S.pit[i]); if (!o) { o = [0, 0, 0, 0, 0]; acc.set(S.pit[i], o); } o[0]++; o[1] += S.px[i]; o[2] += S.pz[i]; o[3] += S.px[i] ** 2; o[4] += S.pz[i] ** 2; }
    let a = 0, qx = 0, qz = 0; for (const o of acc.values()) if (o[0] >= 30) { a++; qx += 12 * Math.sqrt(Math.max(0, o[3] / o[0] - (o[1] / o[0]) ** 2)); qz += 12 * Math.sqrt(Math.max(0, o[4] / o[0] - (o[2] / o[0]) ** 2)); }
    if (n) out[C.TY[t]] = { n, x_ft: C.sig(sx / n), z_ft: C.sig(sz / n), sd_x_in: C.sig(qx / a), sd_z_in: C.sig(qz / a) };
  }
  return out;
}

module.exports = { logger, run, aim, spots };

if (require.main === module) {
  const seed = arg('seed', '1'), t0 = Date.now(), { S } = run(seed), P = C.pairs(S);
  const mlb = require('./mlb-lib');
  const R = { seed, pitches: S.n, pairs: P.length, groups: {}, flight: null };
  for (const d of S.defs) R.groups[d] = C.groups(S, P, d);
  R.byPair = C.byPair(S, P, 'formH3');
  R.release = mlb.releaseByType(S);
  R.shuffled = { formH3: mlb.shuffled(S, P, 'formH3', 7), form30: mlb.shuffled(S, P, 'form30', 7) };
  R.sequence = mlb.sequence(S, P);
  R.aim = aim(S); R.spots = spots(S);
  const tab = C.pairTable(S, P); R.pairMix = {}; for (const k of tab.keys) R.pairMix[k] = (R.pairMix[k] || 0) + 1;
  if (arg('table')) fs.writeFileSync(arg('table'), JSON.stringify({ keys: tab.keys, G: tab.G.map((g) => g.map((v) => Math.round(v * 1000) / 1000)) }));
  R.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R, null, 1));
  console.log(JSON.stringify({ groups: R.groups, shuffled: R.shuffled, same: R.sequence.same_share, runtime_s: R.runtime_s }, null, 1));
}
