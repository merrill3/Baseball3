'use strict';
// R2.3k4m (state.md 320), the engine side. Usage: node tools/lib/audit/r23k4m/engine.js [--seed=1] [--json=FILE]
// Run in the scratch worktree (build.patch applied) or on the head (no tweak: the build with every key off plays as the head). It is
// k4d's engine.js run() (one seeded season, B3.pitch.throw / resolve wrapped to log, no draw) with B3_TWEAK = tools/lib/audit/r23k4m/tweak.js,
// then k4d's main's tables (the matched share, scatter and pair spreads, plate and count-group zone % and BB %) and measure.js's
// (a) (b) (e) tables, plus, for (c): each count group's pitches by Savant attack-zone bin (heart, shadowIn, shadowOut, chase, waste:
// zones.js attack(), the same bins k4's tunnel reads) and by the engine's own zone (B3.data.inZone), from the same pitches.
// PRE-SET (Claude's default): "outside the zone" in (c) is the engine's own zone box (B3.data.inZone), the zone k4d and k4e fitted on.
const fs = require('fs');
const path = require('path');
const K4D = require(path.join(process.cwd(), 'tools/lib/audit/r23k4d/engine'));
const K4 = require(path.join(process.cwd(), 'tools/lib/audit/r23k4/engine'));
const SC = require(path.join(process.cwd(), 'tools/lib/audit/r23k4b/scatter'));
const C = require(path.join(process.cwd(), 'tools/lib/audit/r23k1b/common'));
const M = require(path.join(__dirname, 'measure'));
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

const seed = arg('seed', '1'), t0 = Date.now(), { S, sw, zn, iz, cg, simS } = K4D.run(seed), P = C.pairs(S);
const R = { seed, env: { k4e: process.env.B3_K4E || null, k4m: process.env.B3_K4M || null }, pitches: S.n, groups: {} };
for (const d of S.defs) R.groups[d] = C.groups(S, P, d);
R.scatter = SC.measure(S, P); R.byPair = C.byPair(S, P, 'formH3'); R.tunnel = K4.tunnel(S, sw, zn); R.plate = K4.plate(S, sw, iz);
R.countGroups = {}; const GN = ['even-ahead', 'behind'];
for (let k = 0; k < 2; k++) R.countGroups[GN[k]] = { pitches: cg.n[k], zone_pct: 100 * cg.z[k] / cg.n[k], pa: cg.pa[k], bb_pct: 100 * cg.bb[k] / cg.pa[k] };
R.measure = { gap: M.gapTable(S), spread: M.spreadBy(R.scatter.types), matched: [M.matchedTable(S, P, 'formH3')] };
// (c): by the four count groups, the engine's-zone share and the attack-zone bins.
const BIN = ['heart', 'shadowIn', 'shadowOut', 'chase', 'waste'], cgOf = SC.cgOf;
R.byGroup = {}; for (const g of M.G) R.byGroup[g] = { pitches: 0, inZone: 0, bins: [0, 0, 0, 0, 0] };
for (let i = 0; i < S.n; i++) { const o = R.byGroup[M.G[cgOf(S.cc[i])]]; if (iz[i] < 0) continue; o.pitches++; o.inZone += iz[i]; o.bins[zn[i]]++; }
for (const g of M.G) { const o = R.byGroup[g]; o.zone_pct = 100 * o.inZone / o.pitches; o.bin_pct = Object.fromEntries(BIN.map((b, j) => [b, +(100 * o.bins[j] / o.pitches).toFixed(3)])); }
R.sim_s = simS; R.runtime_s = Math.round((Date.now() - t0) / 1000);
if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R, null, 1));
console.log(JSON.stringify({ seed, matched: R.groups.formH3.matched, zone: R.plate.zone_pct, countGroups: R.countGroups, byGroupZone: M.G.map((g) => R.byGroup[g].zone_pct.toFixed(2)), runtime_s: R.runtime_s }));
