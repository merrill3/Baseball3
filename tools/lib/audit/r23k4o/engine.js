'use strict';
// R2.3k4o (state.md 358), the engine side. Usage (in the scratch worktree WT, build.patch applied, this folder copied in):
//   B3_TWEAK=$WT/tools/lib/audit/r23k4o/tweak.js [B3_K4F=...] [B3_K4O=...] node tools/lib/audit/r23k4o/engine.js --seed=31 [--json=FILE]
// One seeded season (B3.league.create(seed) + B3.season.sim, k4d's run() shape), B3.pitch.throw / resolve and B3.manager.cpu.pitch wrapped to
// LOG, drawing nothing and changing nothing. Reads lib.js's pre-registration. Per pitch it logs (fix 8, checked first: the check at the end
// prints how many pitches lack a finite release, speed, break, plate spot or target, and that formH3 is finite on every pair; the engine has
// no velocity and acceleration columns, its early path is k1b's formula on the pitch's release (rx, rz, ext), speed (spd), break (hx, ivb),
// plate spot (px, pz) and the FLIGHT constants, the same on both sides): the type, the count, the target and the plate spot, the swing, the
// engine's own zone (B3.data.inZone), and (d) the branch of manager.js's pitch() the target came from, by the order of the draws
// r.chance made in the call (low, zone, [bury at two strikes], inside): 0 zone target, 1 inside, 2 buried, 3 chase (the off-plate rest:
// low / high / side). The league line (tools/lib/leagueline.js): runs, K %, BB %. Seeds: 31-36 are READ ONLY (the tables), 45 is the fit.
const fs = require('fs');
const path = require('path');
const { loadCore } = require(path.join(__dirname, '../../load'));
const C = require('../r23k1b/common');
const L = require('./lib');
const LL = require('../../leagueline');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function run(seed) {
  const B3 = loadCore(), cap = 900000, S = C.store(cap, ['formH3', 'form30']), X = L.makeX(cap), iz = new Int8Array(cap).fill(-1);
  const T = B3.tune.PITCH, F = { breakFt: T.approach.breakFt, frontFt: T.approach.frontFt, g: T.approach.g, avgSpeedShare: T.avgSpeedShare };
  if (!(B3.tune.CPU.pitch.inside > 0)) throw new Error('P.inside is 0: the branch order assumption fails');
  const throw0 = B3.pitch.throw, resolve0 = B3.pitch.resolve, cpu = B3.manager.cpu, pitch0 = cpu.pitch, pits = new Map(); let pa = 0, num = 0, bad = 0;
  cpu.pitch = function (d, g) {
    const r = g.rng, ch0 = r.chance, own = Object.prototype.hasOwnProperty.call(r, 'chance'), res = [];
    r.chance = function (p) { const v = ch0.call(this, p); if (res.length < 4) res.push(v); return v; };
    let a; try { a = pitch0.call(this, d, g); } finally { if (own) r.chance = ch0; else delete r.chance; }
    // res[0] low, res[1] zone; at two strikes res[2] bury, res[3] inside; else res[2] inside
    g.__k4oBr = res[1] ? 0 : d.strikes === 2 ? (res[2] ? 2 : res[3] ? 1 : 3) : (res[2] ? 1 : 3);
    return a;
  };
  B3.pitch.throw = function (g, a) {
    if (g.balls === 0 && g.strikes === 0) { pa++; num = 0; }
    num++;
    const out = throw0(g, a), w = B3.pitch.who(g), t = C.typeIndex(a.type), away = w.bats === 'L' ? -1 : 1;
    const id = g.teams[1 - g.half].pitcher; let p = pits.get(id); if (p === undefined) { p = pits.size; pits.set(id, p); }
    g.__k4oi = -1;
    if (t >= 0) {
      const i = C.add(S, F, { pit: p, pa, num, t, m: w.throws === 'L' ? -1 : 1, spd: out.speed, ext: out.ext === undefined ? B3.tune.PIT.ext : out.ext, rx: out.rx || 0, rz: out.rz === undefined ? 6 : out.rz,
        px: out.x, pz: out.z, hx: out.hx, ivb: out.vz, tx: a.x, tz: a.z, cc: g.balls * 3 + g.strikes });
      if (i >= 0) {
        g.__k4oi = i; L.place(X, i, { x: out.x, z: out.z, zt: 3.5, zb: 1.6, away }); X.br[i] = g.__k4oBr === undefined ? -1 : g.__k4oBr;
        const l = L.loc(a.x, a.z, 3.5, 1.6, away); X.td[i] = l.d; X.tband[i] = l.band; iz[i] = B3.data.inZone(out.x, out.z) ? 1 : 0;
        if (![out.speed, out.rx, out.rz, out.x, out.z, out.hx, out.vz, a.x, a.z].every(Number.isFinite)) bad++;
      }
    }
    return out;
  };
  B3.pitch.resolve = function (g, pitch, swing) {
    const r = resolve0(g, pitch, swing), i = g.__k4oi; if (i !== undefined && i >= 0) { X.sw[i] = swing && swing.swing ? 1 : 0; g.__k4oi = -1; }
    return r;
  };
  const w = LL.watch(B3), t0 = Date.now(), Lg = B3.league.create(seed), SS = B3.season.create(Lg, {}); B3.season.sim(Lg, SS); w.stop();
  const ms = Date.now() - t0, line = LL.line(B3, Lg, SS, w, ms, 0);
  return { B3, S, X, iz, pits: pits.size, bad, line, ms };
}

if (require.main === module) {
  const seed = arg('seed', '1'), t0 = Date.now(), { B3, S, X, iz, pits, bad, line, ms } = run(seed), P = C.pairs(S);
  const A = L.accumulate(S, X, P, pits), R = { seed, env: { k4f: process.env.B3_K4F || null, k4o: process.env.B3_K4O || null }, pitches: S.n, pairs: P.length };
  R.groups = L.pooled(A); R.detail = L.detail(S, X, P);
  // the engine's own zone share by group (B3.data.inZone), beside the bands' zone %
  R.engineZone = {}; const zc = [[0, 0], [0, 0], [0, 0], [0, 0], [0, 0]];
  for (let i = 0; i < S.n; i++) { if (iz[i] < 0) continue; for (const k of [L.cgOf(S.cc[i]), 4]) { zc[k][0]++; zc[k][1] += iz[i]; } }
  L.GA.forEach((g, k) => { R.engineZone[g] = 100 * zc[k][1] / zc[k][0]; });
  // (d) the branch of each target, by landing band, by group; the target's distance off the edge by branch
  const BR = ['zone', 'inside', 'bury', 'chase'], by = {};
  for (let i = 0; i < S.n; i++) {
    const b = X.band[i], br = X.br[i]; if (b < 0 || br < 0) continue;
    for (const g of [L.G[L.cgOf(S.cc[i])], 'all']) {
      const o = by[g] || (by[g] = { n: 0, br: [0, 0, 0, 0], land: Array.from({ length: 4 }, () => [0, 0, 0, 0, 0]), td: [[], [], [], []] });
      o.n++; o.br[br]++; o.land[br][b]++; if (br > 0 && X.td[i] > 0) o.td[br].push(X.td[i]);
    }
  }
  R.branch = {};
  for (const g of Object.keys(by)) {
    const o = by[g], q = (a, f) => { if (!a.length) return null; a.sort((x, y) => x - y); return a[Math.floor(f * (a.length - 1))]; };
    R.branch[g] = { n: o.n, share: Object.fromEntries(BR.map((b, j) => [b, 100 * o.br[j] / o.n])),
      land: Object.fromEntries(BR.map((b, j) => [b, o.br[j] ? Object.fromEntries(L.BANDS.map((n, k) => [n, 100 * o.land[j][k] / o.br[j]])) : null])),
      targetMed: Object.fromEntries(BR.slice(1).map((b, j) => [b, q(o.td[j + 1], 0.5)])),
      // of the landings in a band, the branch shares
      ofBand: Object.fromEntries(L.BANDS.map((n, k) => { const t = o.land.reduce((s, r) => s + r[k], 0); return [n, t ? Object.fromEntries(BR.map((b, j) => [b, 100 * o.land[j][k] / t])) : null]; })) };
  }
  R.check = { badPitches: bad, pitchesLoggedNaN: bad, formH3NaNPairs: Array.from(P).filter((i) => !Number.isFinite(C.dist(S, 'formH3', i, i - 1))).length, branchLogged: Array.from(X.br.slice(0, S.n)).filter((v) => v >= 0).length };
  R.line = { runs: line['league.runs'], k_pct: line['league.k_pct'], bb_pct: line['league.bb_pct'], hr: line['league.hr'], pitches_per_pa: line['league.pitches_per_pa'], seconds: line['league.seconds'] };
  R.zoneTable = B3.tune.CPU.pitch.zone; R.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R));
  const g = R.groups; console.log(JSON.stringify({ seed, runs: +R.line.runs.toFixed(3), bb: +R.line.bb_pct.toFixed(2), k: +R.line.k_pct.toFixed(2), behindZone: +g.behind.zone.toFixed(2), behindWaste: +g.behind.waste.toFixed(2), behindMed: +g.behind.med.toFixed(3), cwUnm: +g.all.cwUnm.toFixed(1), unm: +g.all.unm.toFixed(1), bad: R.check.badPitches, nanPairs: R.check.formH3NaNPairs, s: R.runtime_s }));
}
module.exports = { run };
