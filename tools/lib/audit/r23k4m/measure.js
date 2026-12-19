'use strict';
// R2.3k4m (state.md 320, phase2-r23.md 6.3 item 3i): location by count, measured. Tools only; ships nothing.
// Shared readers, used on MLB (mlb.js, cache v2) and on the engine (engine.js) the same way, over a k1b pitch store
// (tools/lib/audit/r23k1b/common.js: pit, t, cc = balls * 3 + strikes, px, pz mirrored so + x = the pitcher's glove side).
//
// ---- PRE-REGISTRATION (Claude's defaults, written before any number of this packet was read or computed) ----
// Count groups (k4b's, scatter.js): '0-0'; 'even' (balls = strikes, not 0-0); 'ahead' (strikes > balls); 'behind' (balls > strikes,
// every 3-ball count). Two pooled groups are added for the fork: 'ea' = even + ahead (the packet's "even or ahead"), 'ea0' = 0-0 +
// even + ahead (k4d's and k4e's 'even-ahead' group). The count is the count a pitch is thrown in.
//
// (a) The type gap by count group. A unit is a pitcher-season x type (the engine: one pitcher in one seeded season). The gap of a
//   non-four-seam type (SI FC SL ST CU CH FS) in a group is the unit's mean plate spot (x glove side +, z up, inches) less the SAME
//   pitcher-season's four-seamer mean in the SAME group ('same-group FF', the primary: it is the aim gap the pitcher keeps in that
//   count). Beside it, the gap to the four-seamer's all-count mean ('all-count FF', information).
//   Panel (so the groups are compared on the same pitchers): a unit counts only if the type and the four-seamer both have at least
//   MINC = 15 pitches in each of the four groups (0-0, even, ahead, behind). Weight = the unit's pitches of the type over the four
//   groups, the same in every group, so group differences are gap differences and not mix. "Pitch-weighted" in the fork = this weight.
//   Distance of a unit's gap = hypot(dx, dz). Two readings of the mean distance, both printed:
//     raw      the weighted mean distance (the fork's literal wording; biased up by sampling noise, more in the thinner groups,
//              so it understates a shrink: conservative against the fork's branch for a fifth run);
//     true     sqrt of the weighted mean of (dx^2 + dz^2 less the unit's sampling variance of the gap: var_x/n for both means, and
//              var_z/n likewise), floored at 0: the rms of the true gap.
//   The fork's number: shrink = 1 - behind / ea on the RAW mean distance (primary, the literal reading); the same on 'true', and
//   against each of 0-0, even, ahead and ea0 alone, are printed. A 95 % interval from a pitcher bootstrap (all of a pitcher's
//   units resampled together, BOOT = 200 draws, a fixed LCG seed). The fork's bar: shrink >= 0.25.
//
// (b) The within-pitcher plate-spot SD by count group and type: k4b's `byCount` (scatter.js measure: the pooled SD of px and pz
//   around each pitcher-season x type x group mean, units with 30+ pitches of the type, cells with 10+; inches), pooled over types
//   pitch-weighted as r23k4e/spread.js does it (sqrt of the weighted mean of (px^2 + pz^2) / 2). Read from the same scatter store;
//   MLB's from mlb.js (2024-26 each), the engine's from engine.js.
//
// (e) The matched share by count group (H3's early-path gap, k1b's pairs: two consecutive pitches of one PA, both typed). A pair's
//   count group is the count of its SECOND pitch (the pitch whose type is chosen); the first pitch's group is printed beside it.
//   Matched share = matched pairs (different types, gap within CUT[0] = 5.213 in) over ALL pairs of the group (k1b's reading: the
//   19.9 % and 16.6 %); matched share of different-type pairs and the same-type share beside it. MLB is read on H3's own path
//   ('h3', the benchmark) and on the engine's formula ('formH3', like for like); the engine on 'formH3'. The shortfall (engine less MLB
//   'h3', in points) is split into a RATE part (sum over groups of the engine's pair share x the matched-share difference) and a MIX
//   part (the pair share's difference x MLB's matched share), per group.
const C = require('../r23k1b/common');
const SC = require('../r23k4b/scatter');

const G = ['0-0', 'even', 'ahead', 'behind'];
const MINC = 15, BOOT = 200;
const cgOf = SC.cgOf;
const sig = C.sig;

// ---- (a) ----
// Per unit (pitcher x type): n, sums and squares of x (12 px) and z (12 pz) in each of the four groups.
function units(S) {
  const U = new Map();
  for (let i = 0; i < S.n; i++) {
    const t = S.t[i]; if (t < 0) continue;
    const k = S.pit[i] * 8 + t; let u = U.get(k); if (!u) { u = new Float64Array(20); U.set(k, u); }
    const g = cgOf(S.cc[i]) * 5, x = 12 * S.px[i], z = 12 * S.pz[i];
    u[g]++; u[g + 1] += x; u[g + 2] += z; u[g + 3] += x * x; u[g + 4] += z * z;
  }
  return U;
}
// Pooled cells: a group spec is a list of group indices merged into one cell.
const SPECS = { '0-0': [0], even: [1], ahead: [2], behind: [3], ea: [1, 2], ea0: [0, 1, 2] };
function cell(u, gs) { const o = [0, 0, 0, 0, 0]; for (const g of gs) for (let j = 0; j < 5; j++) o[j] += u[g * 5 + j]; return o; }
function meanVar(c) { const n = c[0], mx = c[1] / n, mz = c[2] / n; return { n, mx, mz, vx: Math.max(0, (c[3] / n - mx * mx) * n / (n - 1)), vz: Math.max(0, (c[4] / n - mz * mz) * n / (n - 1)) }; }

// The panel's unit list: { pit, t, w, gaps: { group: { dx, dz, se2 } }, all: {...} }.
function panel(S) {
  const U = units(S), out = [];
  for (const [k, u] of U) {
    const t = k & 7, pit = (k - t) / 8; if (t === 0) continue;
    const f = U.get(pit * 8); if (!f) continue;
    let ok = true; for (let g = 0; g < 4; g++) if (u[g * 5] < MINC || f[g * 5] < MINC) ok = false;
    if (!ok) continue;
    const o = { pit, t, w: u[0] + u[5] + u[10] + u[15], gaps: {}, vsAll: {} }, fall = meanVar(cell(f, [0, 1, 2, 3]));
    for (const nm of Object.keys(SPECS)) {
      const a = meanVar(cell(u, SPECS[nm])), b = meanVar(cell(f, SPECS[nm]));
      o.gaps[nm] = { dx: a.mx - b.mx, dz: a.mz - b.mz, se2: a.vx / a.n + b.vx / b.n + a.vz / a.n + b.vz / b.n };
      o.vsAll[nm] = { dx: a.mx - fall.mx, dz: a.mz - fall.mz, se2: a.vx / a.n + fall.vx / fall.n + a.vz / a.n + fall.vz / fall.n };
    }
    out.push(o);
  }
  return out;
}
// Weighted readings over a list of units for a gap set ('gaps' or 'vsAll') and a group name.
function read(list, set, nm) {
  let w = 0, raw = 0, t2 = 0, dx = 0, dz = 0;
  for (const u of list) { const g = u[set][nm]; w += u.w; raw += u.w * Math.hypot(g.dx, g.dz); t2 += u.w * (g.dx * g.dx + g.dz * g.dz - g.se2); dx += u.w * g.dx; dz += u.w * g.dz; }
  return { raw: raw / w, true: Math.sqrt(Math.max(0, t2 / w)), dx: dx / w, dz: dz / w };
}
function lcg(seed) { let s = seed >>> 0; return () => { s = (Math.imul(s, 1664525) + 1013904223) >>> 0; return s / 4294967296; }; }
function shrinks(list) {
  const r = {}; for (const nm of Object.keys(SPECS)) r[nm] = read(list, 'gaps', nm);
  const o = {};
  for (const ref of ['0-0', 'even', 'ahead', 'ea', 'ea0']) o[ref] = { raw: 1 - r.behind.raw / r[ref].raw, true: 1 - r.behind.true / r[ref].true };
  return { r, shrink: o };
}
function gapTable(S) {
  const P = panel(S), base = shrinks(P), res = { units: P.length, weight: P.reduce((a, u) => a + u.w, 0), groups: {}, shrink: base.shrink, byType: {}, vsAll: {}, boot: {} };
  for (const nm of Object.keys(SPECS)) { const r = base.r[nm]; res.groups[nm] = { raw: sig(r.raw), true: sig(r.true), dx: sig(r.dx), dz: sig(r.dz) }; const a = read(P, 'vsAll', nm); res.vsAll[nm] = { raw: sig(a.raw), true: sig(a.true), dx: sig(a.dx), dz: sig(a.dz) }; }
  for (let t = 1; t < 8; t++) {
    const L = P.filter((u) => u.t === t); if (L.length < 5) continue;
    const o = { units: L.length, weight: L.reduce((a, u) => a + u.w, 0) };
    for (const nm of ['0-0', 'even', 'ahead', 'behind', 'ea']) { const r = read(L, 'gaps', nm); o[nm] = { raw: sig(r.raw), true: sig(r.true), dx: sig(r.dx), dz: sig(r.dz) }; }
    o.shrink_raw_vs_ea = sig(1 - o.behind.raw / o.ea.raw);
    res.byType[C.TY[t]] = o;
  }
  // The pitcher bootstrap for the fork's number (shrink vs ea, raw and true).
  const by = new Map(); for (const u of P) { let a = by.get(u.pit); if (!a) { a = []; by.set(u.pit, a); } a.push(u); }
  const ids = Array.from(by.keys()), rnd = lcg(20261219), d = { raw: [], true: [] };
  for (let b = 0; b < BOOT; b++) {
    const L = []; for (let j = 0; j < ids.length; j++) L.push(...by.get(ids[Math.floor(rnd() * ids.length)]));
    const s = shrinks(L).shrink.ea; d.raw.push(s.raw); d.true.push(s.true);
  }
  for (const k of ['raw', 'true']) { d[k].sort((a, b) => a - b); res.boot[k] = [sig(d[k][Math.floor(0.025 * BOOT)]), sig(d[k][Math.floor(0.975 * BOOT)])]; }
  return res;
}

// ---- (e) ----
function matchedTable(S, P, def) {
  const A = Array.from({ length: 4 }, () => [0, 0, 0, 0]), F = Array.from({ length: 4 }, () => [0, 0, 0, 0]); let n = 0;
  for (const i of P) {
    const dd = C.dist(S, def, i, i - 1); if (!Number.isFinite(dd)) continue; n++;
    const k = S.t[i] === S.t[i - 1] ? 1 : dd <= C.CUT[0] ? 2 : 3; // 1 same, 2 matched, 3 other different-type
    for (const [T, g] of [[A, cgOf(S.cc[i])], [F, cgOf(S.cc[i - 1])]]) { T[g][0]++; T[g][k]++; }
  }
  const fmt = (T) => { const o = {}; T.forEach((a, g) => { o[G[g]] = { pairs: a[0], share: sig(a[0] / n), same: sig(a[1] / a[0]), matched: sig(a[2] / a[0]), matched_of_diff: sig(a[2] / (a[0] - a[1])) }; }); const m = T.reduce((s, a) => s + a[2], 0); o.all = { pairs: n, matched: sig(m / n) }; return o; };
  return { def, bySecond: fmt(A), byFirst: fmt(F) };
}
// engine (E) less MLB (M): the shortfall in points of the all-pairs matched share, split into rate and mix, per group.
function shortfall(E, M) {
  const out = { groups: {}, total: 0, rate: 0, mix: 0 };
  for (const g of G) {
    const e = E.bySecond[g], m = M.bySecond[g], rate = e.share * (e.matched - m.matched), mix = (e.share - m.share) * m.matched;
    out.groups[g] = { rate_pts: sig(100 * rate), mix_pts: sig(100 * mix), matched_diff_pts: sig(100 * (e.matched - m.matched)) }; out.rate += rate; out.mix += mix;
  }
  out.total = sig(100 * (E.bySecond.all.matched - M.bySecond.all.matched)); out.rate = sig(100 * out.rate); out.mix = sig(100 * out.mix);
  return out;
}

// ---- (b) pooled spread by group from scatter.js's types[].byCount (the same pooling as r23k4e/spread.js) ----
function spreadBy(types) {
  const out = { pooled: {}, byType: {} };
  for (const g of G) { let n = 0, v = 0; for (const t of Object.keys(types)) { const c = types[t].byCount && types[t].byCount[g]; if (!c || !c.pitches || !Number.isFinite(c.px)) continue; n += c.pitches; v += c.pitches * (c.px * c.px + c.pz * c.pz) / 2; } out.pooled[g] = sig(Math.sqrt(v / n)); }
  for (const t of Object.keys(types)) { const o = {}; for (const g of G) { const c = types[t].byCount && types[t].byCount[g]; o[g] = c && c.pitches ? { n: c.pitches, px: c.px, pz: c.pz } : null; } out.byType[t] = o; }
  return out;
}

function all(S) {
  const P = C.pairs(S);
  return { gap: gapTable(S), spread: spreadBy(SC.measure(S, P).types), matched: S.defs.filter((d) => d === 'h3' || d === 'formH3').map((d) => matchedTable(S, P, d)) };
}
module.exports = { G, MINC, BOOT, gapTable, matchedTable, shortfall, spreadBy, all };
