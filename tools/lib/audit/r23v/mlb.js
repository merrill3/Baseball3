'use strict';
// R2.3v (docs/overhaul/phase2-r23.md 6.3 item 1c): the tunnel views, checked against MLB (audit cache v2). Tools only: nothing
// here goes into js/ or tune.js. Usage: node tools/lib/audit/r23v/mlb.js CACHE [--json=FILE] [--years=2024,2025,2026] [--reps=500]
//
// ---- PRE-REGISTRATION (written and committed before any number of this packet was computed; Claude's defaults unless marked) ----
// Reused from k1 (tools/lib/audit/r23k1/mlb.js, state.md 246): the early path (20 ft past the 50 ft mark), H3's pairs (consecutive
//   pitches of one PA, types FF SI FC SL ST CU CH FS with k1's folds), the cuts (the terciles of 2025's different-type pairs, used for
//   every season; k1: 5.21 and 8.75 in), and the residuals: chase (a swing on a chase or waste pitch), each against its stratum
//   (season x type x count x attack zone) over all second pitches. A check: the groups' league chase residuals should repeat k1's
//   (+4.3 / -4.2 points matched / unmatched).
// Units and labels:
//   A pitcher-pair = pitcher-season x ORDERED different-type pair (previous type -> this type), since the chase is read on the second
//   pitch and the map's arrows are directed. Its distance = the mean early-path distance of its pairs. Its label: green (near) if the
//   mean <= 5.21, red = a TELL if > 8.75, middle otherwise (k1's cuts applied to the unit's mean). A label needs 10 pairs (a half) /
//   20 (a season).
// (1) Tells.
//   (1a) Distance stability: the pitcher-pair's mean distance, split halves by game (k1's hash of game_pk), floor 15 pairs a half, 30
//        a season for year to year; the label's agreement (share the same, Cohen's kappa on green / middle / red) between halves
//        and between seasons.
//   (1b) The chase penalty per pitcher-pair: P = the chase residual of its second pitches (outside the zone, attack zones chase and
//        waste), minus the same pitcher-season's chase residual on the same second type after any OTHER previous pitch (same type
//        included), both in the same half. Floors: 25 outside pitches in the unit and 25 in the comparison a half; 50 / 50 a season.
//        Read for all different-type units, and for tells only (the unit's season label red). And Q = the same with each pitch's
//        residual first reduced by the league's chase residual at its distance (0.5 in bins to 20 in, per season, different-type
//        pairs; same-type pairs their own group's mean), so Q is the pitcher-pair's payoff beyond what its distance predicts. If P is
//        stable and Q is noise, the penalty is "only league-wide" (it follows the distance).
//   (1c) Exposure (league level, pooled over seasons): the chase residual on tells' outside second pitches minus that on middle-label
//        units' (a difference in differences), by times through the order (1, 2, 3+: this pitcher's PAs against this batter in this
//        game so far) and by the pair's count within the game (this pitcher's earlier throws of the same ordered pair in this game,
//        to any batter: 0, 1-2, 3-5, 6+). Grows = the last bin minus the first bin is more negative, its 95 % interval (a bootstrap
//        over games) excluding 0. Secondary (said so): the same with the pair's own distance groups (unmatched vs middle).
// (3) The pairing map: per pitcher-season and count group (the second pitch's count: pitcher ahead s > b, even, behind b > s), the
//   transition matrix P(this type | previous type) over all consecutive pitches of a PA with both types known. Cells with 20
//   previous-type pitches in each half (40 a season). Stability = the correlation of the cells between halves and between seasons,
//   pooled over cells; also the "sequencing excess" form: each cell minus the pitcher's own share of that type in that count group
//   (same half), so the arsenal's usage is taken out. Per pair, the green / red label: (1a)'s agreement and kappa.
// (5) Hitters who read tells: per batter-season, B = the chase residual on unmatched pairs (the pair's own distance > 8.75) minus that
//   on middle pairs (5.21-8.75), outside pitches only. Floors 30 outside pitches in each group a half, 60 a season. More than
//   discipline: the correlation of B with the batter's raw O-swing % (all outside pitches, same half / season), and B's split-half and
//   year-to-year r after B is regressed on the O-swing % across batters (within each half / season): the partial form.
// Stability (all): r between halves (Spearman-Brown SB = 2r / (1 + r)), year to year r (2024 -> 25 and 2025 -> 26 pooled), true SD
//   = sqrt(the halves' covariance); 95 % intervals by a bootstrap (500) over CLUSTERS: the pitcher for pitcher-pairs and cells, the
//   batter for batters (units within one player aren't independent). n = units (and clusters).
// Sizes (runs a team-game, the batting side's magnitude): c = runs a chase is worth to the pitcher on an outside pitch, swing minus
//   take, matched within k1's take cells (count x stand x 1/3 ft of plate_x x a fifth of the zone's height; takes cell-valued as k1).
//   (1) per SD = true SD of P among tells (points) / 100 x tells' outside second pitches a team-game x c (a staff whose tells all cost
//   1 SD more). (5) per SD = true SD of B / 100 x unmatched outside pitches a team-game x c (a lineup 1 SD better at reading tells).
//   Context: the league's tell penalty in runs a team-game (red minus middle, x tells' outside pitches x c).
// Verdicts (pre-set): noise = SB's interval or the year-to-year r's interval includes 0 (k1's rule). Run-valued measures (P, Q, B):
//   stable and worth showing if the size per SD >= 0.02 runs a team-game (about 3 runs a season); else stable but tiny. Descriptive
//   measures (distance, matrix, labels): stable and worth showing if SB >= 0.7 and the year-to-year r >= 0.5 (labels: kappa >= 0.4
//   both ways); else stable but tiny (weak).
// ---- end of the pre-registration ----
// ADDED AFTER THE FIRST LOOK (said so in the report; the pre-registered run is out/mlb.json):
//   --penfloor=N / --batfloor=N: lower floors (a half; a season is 2N), a sensitivity read, because the pre-registered floors left
//   only 24 tell units for (1b) (out/mlb-low.json). --labcuts=a,b: the green / red label cut at the TERCILES OF THE UNIT MEANS (2025's
//   pitcher-pairs with 30+ pairs), because k1's pair-level cuts applied to a unit's mean make almost nothing green (0.8 %).
//   The run prints those unit-mean terciles (res.tells.unit_mean_terciles_2025).
const fs = require('fs');
const cache = require('../cache');
const K1 = require('../r23k1/mlb');
const { TY, TI, FOLD, ZN, path20, residuals, hashHalf, sig } = K1;

const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'inning_topbot', 'batter', 'pitcher', 'stand', 'balls', 'strikes', 'pitch_type',
  'release_pos_x', 'release_pos_z', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone', 'swing', 'whiff', 'delta_run_exp'];
const SEED = 20261219;
const FL = { distHalf: 15, distSeason: 30, labHalf: 10, labSeason: 20, penHalf: 25, penSeason: 50, cellHalf: 20, cellSeason: 40, batHalf: 30, batSeason: 60 };
if (process.argv.some((a) => a.startsWith('--penfloor='))) { const n = Number(process.argv.find((a) => a.startsWith('--penfloor=')).slice(11)); FL.penHalf = n; FL.penSeason = 2 * n; }
if (process.argv.some((a) => a.startsWith('--batfloor='))) { const n = Number(process.argv.find((a) => a.startsWith('--batfloor=')).slice(11)); FL.batHalf = n; FL.batSeason = 2 * n; }
const LABCUTS = (process.argv.find((a) => a.startsWith('--labcuts=')) || '').slice(10).split(',').filter(Boolean).map(Number);
const CUTS_K1 = [5.213, 8.747];
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const REPS = Number(arg('reps', 500));
function rng(seed) { let s = seed >>> 0; return { int: (n) => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return Math.floor((((t ^ (t >>> 14)) >>> 0) / 4294967296) * n); } }; }
const q = (a, p) => { const b = a.slice().sort((x, y) => x - y); return b[Math.floor(p * (b.length - 1))]; };

// ---------- gather one season ----------
async function gather(dir, year) {
  const cap = 800000, A = { n: 0, g: new Int32Array(cap), pit: new Int32Array(cap), bat: new Int32Array(cap), cc: new Int8Array(cap), t: new Int8Array(cap), z: new Int8Array(cap),
    sw: new Int8Array(cap), wh: new Int8Array(cap), rv: new Float32Array(cap).fill(NaN), cell: new Int32Array(cap), take: new Int8Array(cap), grp: new Int8Array(cap).fill(-1), d: new Float32Array(cap),
    hf: new Int8Array(cap), pt: new Int8Array(cap).fill(-1), tto: new Int8Array(cap), gc: new Int16Array(cap), cg: new Int8Array(cap) };
  const games = new Map(); let curKey = -1, pv = null, curG = -1, faced = null, pairCnt = null;
  await cache.each(dir, (r) => {
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); }
    if (g !== curG) { curG = g; faced = new Map(); pairCnt = new Map(); }
    const key = g * 1000 + r.at_bat_number; let newPA = false; if (key !== curKey) { curKey = key; pv = null; newPA = true; }
    const fk = r.pitcher * 1e7 + r.batter; if (newPA) faced.set(fk, (faced.get(fk) || 0) + 1);
    const ti = TI[r.pitch_type] !== undefined ? TI[r.pitch_type] : TI[FOLD[r.pitch_type]], p = path20(r), zi = ZN[r.zone];
    if (A.n >= cap) return;
    const i = A.n++;
    A.g[i] = g; A.pit[i] = r.pitcher; A.bat[i] = r.batter; A.cc[i] = r.balls * 3 + r.strikes; A.t[i] = ti === undefined ? -1 : ti; A.z[i] = zi === undefined ? -1 : zi;
    A.sw[i] = r.swing === 1 ? 1 : 0; A.wh[i] = r.whiff === 1 ? 1 : 0; A.rv[i] = r.delta_run_exp === null ? NaN : -r.delta_run_exp; A.take[i] = r.swing === 1 ? 0 : 1; A.hf[i] = hashHalf(r.game_pk);
    A.tto[i] = Math.min(3, faced.get(fk)) - 1; A.cg[i] = r.strikes > r.balls ? 0 : r.strikes === r.balls ? 1 : 2;
    if (r.plate_x !== null && r.plate_z !== null && r.sz_top !== null && r.sz_bot !== null && r.sz_top > r.sz_bot) {
      const xb = Math.max(0, Math.min(11, Math.floor((r.plate_x + 2) * 3))), zn = (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot), zb = Math.max(0, Math.min(14, Math.floor((zn + 1) / 0.2)));
      A.cell[i] = (((A.cc[i] * 2 + (r.stand === 'L' ? 1 : 0)) * 12 + xb) * 15 + zb);
    } else A.cell[i] = -1;
    if (pv && pv.num + 1 === r.pitch_number && pv.t >= 0 && ti !== undefined) {
      A.pt[i] = pv.t;
      if (pv.t !== ti) { const pk = r.pitcher * 100 + pv.t * 10 + ti, c = pairCnt.get(pk) || 0; A.gc[i] = c; pairCnt.set(pk, c + 1); }
      if (pv.p && p && zi !== undefined) { A.d[i] = 12 * Math.hypot(p[0] - pv.p[0], p[1] - pv.p[1]); A.grp[i] = ti === pv.t ? 0 : 9; }
    }
    pv = { num: r.pitch_number, t: ti === undefined ? -1 : ti, p };
  }, { years: [year], cols: COLS });
  return { A, ngames: games.size, gameIds: [...games.keys()] };
}

// ---------- stability helpers (cluster bootstrap) ----------
function corr(P) { const n = P.length; if (n < 5) return null; let ma = 0, mb = 0; for (const p of P) { ma += p[0]; mb += p[1]; } ma /= n; mb /= n; let sab = 0, saa = 0, sbb = 0; for (const p of P) { sab += (p[0] - ma) * (p[1] - mb); saa += (p[0] - ma) ** 2; sbb += (p[1] - mb) ** 2; } return { r: sab / Math.sqrt(saa * sbb), cov: sab / (n - 1), sdA: Math.sqrt(saa / (n - 1)), n }; }
function clusters(P) { const m = new Map(); P.forEach((p, i) => { let a = m.get(p[2]); if (!a) { a = []; m.set(p[2], a); } a.push(i); }); return [...m.values()]; }
function boot(P, rg, f) { const C = clusters(P), out = []; for (let k = 0; k < REPS; k++) { const B = []; for (let j = 0; j < C.length; j++) for (const i of C[rg.int(C.length)]) B.push(P[i]); const v = f(B); if (v !== null && Number.isFinite(v)) out.push(v); } return out; }
function stab(P, rg) {
  const c = corr(P); if (!c) return null;
  const rs = boot(P, rg, (B) => { const b = corr(B); return b ? b.r : null; }), cs = boot(P, rg, (B) => { const b = corr(B); return b ? b.cov : null; });
  const sb = (r) => 2 * r / (1 + r), nCl = clusters(P).length;
  return { n: c.n, clusters: nCl, r: sig(c.r), r_ci: [sig(q(rs, 0.025)), sig(q(rs, 0.975))], sb: sig(sb(c.r)), sb_ci: [sig(sb(q(rs, 0.025))), sig(sb(q(rs, 0.975)))], obs_sd: sig(c.sdA),
    true_sd: sig(Math.sqrt(Math.max(0, c.cov))), true_sd_ci: [sig(Math.sqrt(Math.max(0, q(cs, 0.025)))), sig(Math.sqrt(Math.max(0, q(cs, 0.975))))] };
}
function kappaOf(P) { const n = P.length; if (n < 5) return null; const M = [[0, 0, 0], [0, 0, 0], [0, 0, 0]]; for (const p of P) M[p[0]][p[1]]++; let po = 0, pe = 0; for (let a = 0; a < 3; a++) { po += M[a][a] / n; pe += (M[a][0] + M[a][1] + M[a][2]) / n * (M[0][a] + M[1][a] + M[2][a]) / n; } return { k: (po - pe) / (1 - pe), agree: po, n }; }
function kappa(P, rg) { const k = kappaOf(P); if (!k) return null; const ks = boot(P, rg, (B) => { const b = kappaOf(B); return b ? b.k : null; }), as = boot(P, rg, (B) => { const b = kappaOf(B); return b ? b.agree : null; });
  return { n: k.n, clusters: clusters(P).length, kappa: sig(k.k), kappa_ci: [sig(q(ks, 0.025)), sig(q(ks, 0.975))], agree: sig(k.agree), agree_ci: [sig(q(as, 0.025)), sig(q(as, 0.975))] }; }
const lab = (d) => { const c = LABCUTS.length === 2 ? LABCUTS : CUTS; return d <= c[0] ? 0 : d > c[1] ? 2 : 1; };
let CUTS = CUTS_K1;

// ---------- per season ----------
function season(A, ngames, cutsFixed) {
  if (!cutsFixed) { const d = []; for (let i = 0; i < A.n; i++) if (A.grp[i] === 9) d.push(A.d[i]); d.sort((a, b) => a - b); CUTS = [d[Math.floor(d.length / 3)], d[Math.floor(2 * d.length / 3)]]; }
  const grpBefore = A.grp.slice();
  const { rvA, R } = residuals(A, CUTS); // sets grp 1 / 2 / 3 from 9
  void grpBefore;
  const out = (i) => A.z[i] >= 3 && Number.isFinite(R.ch[i]);
  const S = { pitches: A.n, games: ngames, teamGames: 2 * ngames, groups: {} };
  for (const g of [0, 1, 2, 3]) { let n = 0, ch = 0, cn = 0; for (let i = 0; i < A.n; i++) if (A.grp[i] === g) { n++; if (Number.isFinite(R.ch[i])) { ch += R.ch[i]; cn++; } } S.groups[['same', 'matched', 'middle', 'unmatched'][g]] = { n, chase_pts: sig(100 * ch / cn) }; }
  // distance-adjusted chase residual R' (Q's input)
  const gb = new Float64Array(41 * 2); let s0 = 0, n0 = 0;
  for (let i = 0; i < A.n; i++) if (out(i)) { if (A.grp[i] === 0) { s0 += R.ch[i]; n0++; } else if (A.grp[i] > 0) { const b = Math.min(40, Math.floor(A.d[i] / 0.5)); gb[b * 2] += R.ch[i]; gb[b * 2 + 1]++; } }
  const Rq = new Float32Array(A.n).fill(NaN);
  for (let i = 0; i < A.n; i++) if (out(i)) { if (A.grp[i] === 0) Rq[i] = R.ch[i] - s0 / n0; else if (A.grp[i] > 0) { const b = Math.min(40, Math.floor(A.d[i] / 0.5)); Rq[i] = R.ch[i] - (gb[b * 2 + 1] >= 30 ? gb[b * 2] / gb[b * 2 + 1] : 0); } }
  // c: runs a chase is worth on an outside pitch, swing minus take, cell-matched
  const cs = new Map(); for (let i = 0; i < A.n; i++) if (A.z[i] >= 3 && A.cell[i] >= 0 && Number.isFinite(rvA[i])) { let a = cs.get(A.cell[i]); if (!a) { a = [0, 0, 0, 0]; cs.set(A.cell[i], a); } const o = A.sw[i] ? 0 : 2; a[o] += rvA[i]; a[o + 1]++; }
  let cw = 0, cv = 0; for (const a of cs.values()) if (a[1] >= 10 && a[3] >= 10) { const w = a[1] + a[3]; cw += w; cv += w * (a[0] / a[1] - a[2] / a[3]); }
  S.c_runs_per_chase = sig(cv / cw);
  // ---- pitcher-pairs ----
  const U = new Map(); // key pit*100+pt*10+t -> Float64Array per half h (0,1,2): [nPairs, sumD, nOut, sumCh, sumQ]
  const BT = new Map(); // pit*100+prevT*10+t (prevT incl. same) -> per half [nOut, sumCh, sumQ]  (comparison sums, by previous type)
  for (let i = 0; i < A.n; i++) {
    if (A.grp[i] >= 1) { const k = A.pit[i] * 100 + A.pt[i] * 10 + A.t[i]; let x = U.get(k); if (!x) { x = new Float64Array(15); U.set(k, x); }
      for (const h of [A.hf[i], 2]) { const o = h * 5; x[o]++; x[o + 1] += A.d[i]; if (out(i)) { x[o + 2]++; x[o + 3] += R.ch[i]; x[o + 4] += Rq[i]; } } }
    if (A.grp[i] >= 0 && out(i)) { const k = A.pit[i] * 100 + A.pt[i] * 10 + A.t[i]; let x = BT.get(k); if (!x) { x = new Float64Array(9); BT.set(k, x); } for (const h of [A.hf[i], 2]) { x[h * 3]++; x[h * 3 + 1] += R.ch[i]; x[h * 3 + 2] += Rq[i]; } }
  }
  const PP = new Map();
  for (const [k, x] of U) {
    const pit = Math.floor(k / 100), a = Math.floor(k / 10) % 10, b = k % 10, v = { pit };
    for (const h of [0, 1, 2]) {
      const o = h * 5, sea = h === 2, r = {};
      if (x[o] >= (sea ? FL.distSeason : FL.distHalf)) r.dist = x[o + 1] / x[o];
      if (x[o] >= (sea ? FL.labSeason : FL.labHalf)) r.lab = lab(x[o + 1] / x[o]);
      let cn = 0, cc = 0, cq = 0; for (let pt = 0; pt < 8; pt++) if (pt !== a) { const y = BT.get(pit * 100 + pt * 10 + b); if (y) { cn += y[h * 3]; cc += y[h * 3 + 1]; cq += y[h * 3 + 2]; } }
      const fl = sea ? FL.penSeason : FL.penHalf;
      if (x[o + 2] >= fl && cn >= fl) { r.P = 100 * (x[o + 3] / x[o + 2] - cc / cn); r.Q = 100 * (x[o + 4] / x[o + 2] - cq / cn); }
      v[['h0', 'h1', 'all'][h]] = r;
    }
    PP.set(k, v);
  }
  // ---- exposure, per game (pooled later): [measure 0 = unit label, 1 = own distance group][bin 0..6 = tto 0..2, gc 0..3][red/unm 0, mid 1][sum, n]
  const gcBin = (c) => (c === 0 ? 0 : c <= 2 ? 1 : c <= 5 ? 2 : 3);
  const EX = new Float64Array(ngames * 56);
  let nRedOut = 0, nUnmOut = 0;
  for (let i = 0; i < A.n; i++) if (A.grp[i] >= 1 && out(i)) {
    const u = PP.get(A.pit[i] * 100 + A.pt[i] * 10 + A.t[i]), L = u && u.all.lab !== undefined ? u.all.lab : -1;
    if (L === 2) nRedOut++; if (A.grp[i] === 3) nUnmOut++;
    const sides = [L === 2 ? 0 : L === 1 ? 1 : -1, A.grp[i] === 3 ? 0 : A.grp[i] === 2 ? 1 : -1];
    for (let m = 0; m < 2; m++) { const s = sides[m]; if (s < 0) continue; for (const bin of [A.tto[i], 3 + gcBin(A.gc[i])]) { const o = A.g[i] * 56 + ((m * 7 + bin) * 2 + s) * 2; EX[o] += R.ch[i]; EX[o + 1]++; } }
  }
  S.tells_out_per_team_game = sig(nRedOut / (2 * ngames)); S.unmatched_out_per_team_game = sig(nUnmOut / (2 * ngames));
  // league tell penalty: red minus middle (unit labels)
  { let a = [0, 0, 0, 0]; for (let gi = 0; gi < ngames; gi++) for (let bin = 0; bin < 3; bin++) for (let s = 0; s < 2; s++) { const o = gi * 56 + ((0 * 7 + bin) * 2 + s) * 2; a[s * 2] += EX[o]; a[s * 2 + 1] += EX[o + 1]; } S.tell_minus_middle_pts = sig(100 * (a[0] / a[1] - a[2] / a[3])); }
  // ---- matrix: per pitcher-season, count group, prev -> next, per half (0,1,2)
  const MX = new Map(); // pit -> Float64Array(3 halves * 3 cg * 8 prev * 9) : 8 next counts + prev total ; usage per cg: separate
  const US = new Map(); // pit -> Float64Array(3 * 3 * 9): 8 type counts + total (second pitches in that count group)
  for (let i = 0; i < A.n; i++) if (A.pt[i] >= 0 && A.t[i] >= 0) {
    let x = MX.get(A.pit[i]); if (!x) { x = new Float64Array(3 * 3 * 8 * 9); MX.set(A.pit[i], x); } let u = US.get(A.pit[i]); if (!u) { u = new Float64Array(3 * 3 * 9); US.set(A.pit[i], u); }
    for (const h of [A.hf[i], 2]) { const o = ((h * 3 + A.cg[i]) * 8 + A.pt[i]) * 9; x[o + A.t[i]]++; x[o + 8]++; const uo = (h * 3 + A.cg[i]) * 9; u[uo + A.t[i]]++; u[uo + 8]++; }
  }
  // ---- batters
  const BA = new Map(); // bat -> per half [unmN, unmS, midN, midS, outN, outSw]
  for (let i = 0; i < A.n; i++) {
    if (A.z[i] < 3) continue; let x = BA.get(A.bat[i]); if (!x) { x = new Float64Array(18); BA.set(A.bat[i], x); }
    for (const h of [A.hf[i], 2]) { const o = h * 6; x[o + 4]++; x[o + 5] += A.sw[i]; if (Number.isFinite(R.ch[i])) { if (A.grp[i] === 3) { x[o]++; x[o + 1] += R.ch[i]; } else if (A.grp[i] === 2) { x[o + 2]++; x[o + 3] += R.ch[i]; } } }
  }
  const BB = new Map(); for (const [b, x] of BA) { const v = {}; for (const h of [0, 1, 2]) { const o = h * 6, fl = h === 2 ? FL.batSeason : FL.batHalf, r = {}; if (x[o] >= fl && x[o + 2] >= fl) { r.B = 100 * (x[o + 1] / x[o] - x[o + 3] / x[o + 2]); r.osw = 100 * x[o + 5] / x[o + 4]; } v[['h0', 'h1', 'all'][h]] = r; } BB.set(b, v); }
  return { S, PP, EX, MX, US, BB };
}

// ---------- the matrix cells ----------
function cellsOf(MX, US, h, fl, excess) {
  const out = new Map(); // key pit*1000 + cg*100 + prev*10 + next -> value
  for (const [pit, x] of MX) { const u = US.get(pit); for (let cg = 0; cg < 3; cg++) for (let pv = 0; pv < 8; pv++) { const o = ((h * 3 + cg) * 8 + pv) * 9; if (x[o + 8] < fl) continue; const uo = (h * 3 + cg) * 9;
    for (let nx = 0; nx < 8; nx++) { if (u[uo + nx] === 0) continue; let v = x[o + nx] / x[o + 8]; if (excess) v -= u[uo + nx] / u[uo + 8]; out.set(pit * 1000 + cg * 100 + pv * 10 + nx, v); } } }
  return out;
}
function ols(xs, ys) { const n = xs.length; let mx = 0, my = 0; for (let i = 0; i < n; i++) { mx += xs[i]; my += ys[i]; } mx /= n; my /= n; let sxy = 0, sxx = 0; for (let i = 0; i < n; i++) { sxy += (xs[i] - mx) * (ys[i] - my); sxx += (xs[i] - mx) ** 2; } const b = sxy / sxx; return ys.map((y, i) => y - my - b * (xs[i] - mx)); }

async function main() {
  const dir = process.argv[2]; if (!dir) throw new Error('usage: mlb.js CACHE [--json=FILE]');
  const years = arg('years', '2024,2025,2026').split(',').map(Number), outF = arg('json', null), rg = rng(SEED), t0 = Date.now(), say = (s) => console.log(s);
  const res = { built: new Date().toISOString().slice(0, 10), manifest: cache.manifestHash(dir), floors: FL, reps: REPS, seasons: {} };
  const order = years.includes(2025) ? [2025].concat(years.filter((y) => y !== 2025)) : years;
  const D = {}; let first = true;
  for (const y of order) {
    const { A, ngames } = await gather(dir, y);
    const r = season(A, ngames, !first); if (first) { res.cuts = CUTS.map(sig); first = false; }
    D[y] = r; res.seasons[y] = r.S;
    say(y + ': ' + A.n + ' pitches, ' + ngames + ' games, ' + Math.round((Date.now() - t0) / 1000) + ' s; groups ' + JSON.stringify(r.S.groups) + '; tell - middle ' + r.S.tell_minus_middle_pts + ' pts; c ' + r.S.c_runs_per_chase);
  }
  // pairs for stability: half (h0,h1) and year to year (all,all), with the cluster
  const pairsOf = (M, get, clusterOf, filt) => { const half = [], y2y = [];
    for (const y of years) for (const [k, v] of D[y][M]) { if (filt && !filt(v, y, k)) continue; const a = get(v.h0), b = get(v.h1); if (Number.isFinite(a) && Number.isFinite(b)) half.push([a, b, clusterOf(k, v)]); }
    for (const y of years) if (D[y + 1]) for (const [k, v] of D[y][M]) { if (filt && !filt(v, y, k)) continue; const w = D[y + 1][M].get(k); if (!w) continue; const a = get(v.all), b = get(w.all); if (Number.isFinite(a) && Number.isFinite(b)) y2y.push([a, b, clusterOf(k, v)]); }
    return { half, y2y }; };
  const both = (pp) => ({ split_half: stab(pp.half, rg), year_to_year: stab(pp.y2y, rg) });
  const pc = (k) => Math.floor(k / 100);
  // (1a)
  res.tells = {};
  res.tells.distance = both(pairsOf('PP', (r) => r.dist, pc));
  { const pp = pairsOf('PP', (r) => r.lab, pc); res.tells.label = { split_half: kappa(pp.half, rg), year_to_year: kappa(pp.y2y, rg) }; }
  { const d = []; if (D[2025]) for (const [, v] of D[2025].PP) if (Number.isFinite(v.all.dist)) d.push(v.all.dist); if (d.length) res.tells.unit_mean_terciles_2025 = [sig(q(d, 1 / 3)), sig(q(d, 2 / 3))]; }
  // label shares
  { const c = [0, 0, 0]; for (const y of years) for (const [, v] of D[y].PP) if (v.all.lab !== undefined) c[v.all.lab]++; const n = c[0] + c[1] + c[2]; res.tells.label_shares = { green: sig(c[0] / n), middle: sig(c[1] / n), red: sig(c[2] / n), units: n }; }
  // (1b)
  const isRed = (v) => v.all.lab === 2;
  res.tells.P_all = both(pairsOf('PP', (r) => r.P, pc));
  res.tells.P_tells = both(pairsOf('PP', (r) => r.P, pc, isRed));
  res.tells.Q_all = both(pairsOf('PP', (r) => r.Q, pc));
  res.tells.Q_tells = both(pairsOf('PP', (r) => r.Q, pc, isRed));
  // P against distance (descriptive)
  { const P = []; for (const y of years) for (const [k, v] of D[y].PP) if (Number.isFinite(v.all.P) && Number.isFinite(v.all.dist)) P.push([v.all.dist, v.all.P, pc(k)]); const c = corr(P); const rs = boot(P, rg, (B) => { const b = corr(B); return b ? b.r : null; }); res.tells.P_vs_distance = { r: sig(c.r), r_ci: [sig(q(rs, 0.025)), sig(q(rs, 0.975))], n: c.n }; }
  // (1c) exposure, pooled over seasons, bootstrap over games
  { const G = []; for (const y of years) { const ex = D[y].EX, ng = ex.length / 56; for (let g = 0; g < ng; g++) G.push(ex.subarray(g * 56, g * 56 + 56)); }
    const diffs = (idx) => { const s = new Float64Array(56); for (const g of idx) { const x = G[g]; for (let j = 0; j < 56; j++) s[j] += x[j]; } const d = []; for (let m = 0; m < 2; m++) for (let bin = 0; bin < 7; bin++) { const o = ((m * 7 + bin) * 2) * 2; d.push(100 * (s[o] / s[o + 1] - s[o + 2] / s[o + 3])); } const n = []; for (let m = 0; m < 2; m++) for (let bin = 0; bin < 7; bin++) { const o = ((m * 7 + bin) * 2) * 2; n.push(s[o + 1]); } return { d, n }; };
    const all = [...G.keys()], base = diffs(all), B = []; for (let k = 0; k < REPS; k++) { const idx = []; for (let j = 0; j < G.length; j++) idx.push(rg.int(G.length)); B.push(diffs(idx).d); }
    const ci = (f) => { const v = B.map(f); return [sig(q(v, 0.025)), sig(q(v, 0.975))]; };
    const names = ['tto1', 'tto2', 'tto3+', 'gc0', 'gc1-2', 'gc3-5', 'gc6+'];
    res.exposure = {};
    for (let m = 0; m < 2; m++) { const o = m * 7, r = { bins: {} };
      for (let b = 0; b < 7; b++) r.bins[names[b]] = { diff_pts: sig(base.d[o + b]), ci: ci((d) => d[o + b]), n_tell_side: base.n[o + b] };
      r.tto_last_minus_first = { pts: sig(base.d[o + 2] - base.d[o]), ci: ci((d) => d[o + 2] - d[o]) };
      r.gc_last_minus_first = { pts: sig(base.d[o + 6] - base.d[o + 3]), ci: ci((d) => d[o + 6] - d[o + 3]) };
      res.exposure[m === 0 ? 'unit_label_red_vs_middle' : 'own_distance_unmatched_vs_middle (secondary)'] = r; }
  }
  // (3) the matrix
  res.matrix = {};
  for (const ex of [false, true]) {
    const half = [], y2y = [];
    for (const y of years) { const a = cellsOf(D[y].MX, D[y].US, 0, FL.cellHalf, ex), b = cellsOf(D[y].MX, D[y].US, 1, FL.cellHalf, ex); for (const [k, v] of a) if (b.has(k)) half.push([v, b.get(k), Math.floor(k / 1000)]); }
    for (const y of years) if (D[y + 1]) { const a = cellsOf(D[y].MX, D[y].US, 2, FL.cellSeason, ex), b = cellsOf(D[y + 1].MX, D[y + 1].US, 2, FL.cellSeason, ex); for (const [k, v] of a) if (b.has(k)) y2y.push([v, b.get(k), Math.floor(k / 1000)]); }
    // per-pitcher r (descriptive): the median over pitcher-seasons with 8+ cells
    const perP = (P) => { const m = new Map(); for (const p of P) { let a = m.get(p[2]); if (!a) { a = []; m.set(p[2], a); } a.push(p); } const rs = []; for (const a of m.values()) if (a.length >= 8) { const c = corr(a); if (c && Number.isFinite(c.r)) rs.push(c.r); } return { median_r: sig(q(rs, 0.5)), q25: sig(q(rs, 0.25)), q75: sig(q(rs, 0.75)), units: rs.length }; };
    res.matrix[ex ? 'sequencing_excess' : 'raw'] = { split_half: stab(half, rg), year_to_year: stab(y2y, rg), per_pitcher_half: perP(half), per_pitcher_y2y: perP(y2y) };
  }
  // (5) batters
  { const pb = (k) => k; const pp = pairsOf('BB', (r) => r.B, pb); res.batters = { B: both(pp) };
    const rc = []; for (const y of years) for (const [k, v] of D[y].BB) if (Number.isFinite(v.all.B)) rc.push([v.all.B, v.all.osw, k]);
    const c = corr(rc), rs = boot(rc, rg, (B) => { const b = corr(B); return b ? b.r : null; }); res.batters.B_vs_oswing = { r: sig(c.r), r_ci: [sig(q(rs, 0.025)), sig(q(rs, 0.975))], n: c.n };
    // partial: B regressed on O-swing within each half / season
    const half = [], y2y = [];
    for (const y of years) { const ks = [], b0 = [], o0 = [], b1 = [], o1 = []; for (const [k, v] of D[y].BB) if (Number.isFinite(v.h0.B) && Number.isFinite(v.h1.B)) { ks.push(k); b0.push(v.h0.B); o0.push(v.h0.osw); b1.push(v.h1.B); o1.push(v.h1.osw); }
      const r0 = ols(o0, b0), r1 = ols(o1, b1); ks.forEach((k, i) => half.push([r0[i], r1[i], k])); }
    const resid = {}; for (const y of years) { const ks = [], b = [], o = []; for (const [k, v] of D[y].BB) if (Number.isFinite(v.all.B)) { ks.push(k); b.push(v.all.B); o.push(v.all.osw); } const r = ols(o, b); resid[y] = new Map(ks.map((k, i) => [k, r[i]])); }
    for (const y of years) if (resid[y + 1]) for (const [k, v] of resid[y]) if (resid[y + 1].has(k)) y2y.push([v, resid[y + 1].get(k), k]);
    res.batters.B_partial = { split_half: stab(half, rg), year_to_year: stab(y2y, rg) };
  }
  // sizes and verdicts
  const mean = (f) => years.reduce((t, y) => t + f(res.seasons[y]), 0) / years.length;
  const c = mean((s) => s.c_runs_per_chase), nTell = mean((s) => s.tells_out_per_team_game), nUnm = mean((s) => s.unmatched_out_per_team_game);
  res.conv = { c_runs_per_chase: sig(c), tells_out_per_team_game: sig(nTell), unmatched_out_per_team_game: sig(nUnm), league_tell_penalty_runs_per_team_game: sig(mean((s) => s.tell_minus_middle_pts) / 100 * nTell * c) };
  const stable = (s) => !!(s && s.split_half && s.year_to_year && s.split_half.sb_ci[0] > 0 && s.year_to_year.r_ci[0] > 0);
  const runV = (s, n) => { if (!stable(s)) return { verdict: 'noise' }; const size = s.split_half.true_sd / 100 * n * c; return { verdict: size >= 0.02 ? 'stable and worth showing' : 'stable but tiny', runs_per_sd: sig(size), runs_per_sd_ci: s.split_half.true_sd_ci.map((v) => sig(v / 100 * n * c)) }; };
  const descV = (s) => { if (!stable(s)) return { verdict: 'noise' }; return { verdict: s.split_half.sb >= 0.7 && s.year_to_year.r >= 0.5 ? 'stable and worth showing' : 'stable but tiny (weak)' }; };
  const labV = (s) => { const ok = s.split_half && s.year_to_year && s.split_half.kappa_ci[0] > 0 && s.year_to_year.kappa_ci[0] > 0; if (!ok) return { verdict: 'noise' }; return { verdict: s.split_half.kappa >= 0.4 && s.year_to_year.kappa >= 0.4 ? 'stable and worth showing' : 'stable but tiny (weak)' }; };
  res.verdicts = {
    tell_distance: descV(res.tells.distance), tell_label: labV(res.tells.label),
    tell_penalty_P_all: runV(res.tells.P_all, nTell), tell_penalty_P_tells: runV(res.tells.P_tells, nTell), tell_penalty_Q_all: runV(res.tells.Q_all, nTell), tell_penalty_Q_tells: runV(res.tells.Q_tells, nTell),
    exposure_tto: res.exposure.unit_label_red_vs_middle.tto_last_minus_first.ci[1] < 0 ? 'grows' : 'no growth shown', exposure_gc: res.exposure.unit_label_red_vs_middle.gc_last_minus_first.ci[1] < 0 ? 'grows' : 'no growth shown',
    matrix_raw: descV(res.matrix.raw), matrix_excess: descV(res.matrix.sequencing_excess),
    batters_B: runV(res.batters.B, nUnm), batters_B_partial: runV(res.batters.B_partial, nUnm),
  };
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (outF) fs.writeFileSync(outF, JSON.stringify(res, null, 1));
  const line = (name, s) => { if (!s) return say('  ' + name + ': -'); const a = s.split_half, b = s.year_to_year; say('  ' + name.padEnd(34) + (a ? 'half r ' + a.r + ' [' + a.r_ci + '] SB ' + a.sb + ' [' + a.sb_ci + '] trueSD ' + a.true_sd + ' [' + a.true_sd_ci + '] obsSD ' + a.obs_sd + ' n ' + a.n + '/' + a.clusters : '-') + ' | ' + (b ? 'y2y r ' + b.r + ' [' + b.r_ci + '] n ' + b.n + '/' + b.clusters : '-')); };
  say('cuts ' + res.cuts + '; unit-mean terciles 2025 ' + res.tells.unit_mean_terciles_2025 + '; label cuts ' + (LABCUTS.length ? LABCUTS : 'k1') + '; label shares ' + JSON.stringify(res.tells.label_shares));
  line('(1a) pitcher-pair distance (in)', res.tells.distance);
  say('  (1a) label kappa: half ' + JSON.stringify(res.tells.label.split_half) + ' | y2y ' + JSON.stringify(res.tells.label.year_to_year));
  line('(1b) P all pairs (pts)', res.tells.P_all); line('(1b) P tells (pts)', res.tells.P_tells); line('(1b) Q all pairs (pts)', res.tells.Q_all); line('(1b) Q tells (pts)', res.tells.Q_tells);
  say('  (1b) P vs distance ' + JSON.stringify(res.tells.P_vs_distance));
  say('  (1c) exposure ' + JSON.stringify(res.exposure, null, 1));
  line('(3) matrix raw', res.matrix.raw); say('    per pitcher ' + JSON.stringify(res.matrix.raw.per_pitcher_half) + ' y2y ' + JSON.stringify(res.matrix.raw.per_pitcher_y2y));
  line('(3) matrix sequencing excess', res.matrix.sequencing_excess); say('    per pitcher ' + JSON.stringify(res.matrix.sequencing_excess.per_pitcher_half) + ' y2y ' + JSON.stringify(res.matrix.sequencing_excess.per_pitcher_y2y));
  line('(5) batter B (pts)', res.batters.B); line('(5) batter B partial (pts)', res.batters.B_partial); say('  (5) B vs O-swing ' + JSON.stringify(res.batters.B_vs_oswing));
  say('conv ' + JSON.stringify(res.conv)); say('verdicts ' + JSON.stringify(res.verdicts, null, 1)); say('runtime ' + res.runtime_s + ' s');
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
