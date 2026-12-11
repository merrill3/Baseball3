// Packet X1: the mirroring matrix (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4; Part 2 section 3).
// node tools/audit.js run X1 --cache=CACHE   writes tools/lib/audit/out/X1.json and docs/overhaul/briefs/X1.md (X1brief.js).
// For each testable cell of Part 2's matrix (pitcher attribute x batter skill): skills and attributes estimated on the odd dates
// (day of the month) of a season, outcomes on its even dates; each even-date pitch's expected outcome is log5 (odds ratio; an
// additive form for exit speed and launch angle) of the batter's and the pitcher's odd-date rates, shrunk toward the league
// (empirical Bayes); a 3 x 3 table of lift = observed / expected by pitcher-attribute tercile x batter-skill tercile; the cell's
// interaction is the corner double ratio, its interval a two-way (pitchers and batters) bootstrap. 2025 decides, 2026 replicates.
// Nameless output: tables of tercile cells, correlations and counts only.
'use strict';
const S = require('../stats');
const cache = require('./cache');
const T = require('./tables');
const X2 = require('./X2');
const B2 = require('./B2');

const SEED = 20261214, REPS = 1000, YS = [2025, 2026];
const EXT_MPH = 1.6761, EXT0 = 6.438; // P6: perceived speed per foot of extension; the 2025 mean extension
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const INTENT = new Set(['2-0', '3-0', '3-1', '2-1']); // strike-intent counts (P4's scatter proxy)
// Outcomes: [id, definition, gate, orientation (+1 good for the pitcher, -1 good for the batter, 0 neither), kind].
const OUT = [
  ['oo_chase', 'swings per off-speed pitch out of the zone', 1, 1, 'rate'],
  ['oo_whiff', 'whiffs per swing at off-speed pitches out of the zone', 1, 1, 'rate'],
  ['z_swing', 'swings per in-zone pitch', 2, 0, 'rate'],
  ['chase', 'swings per pitch out of the zone', 2, 1, 'rate'],
  ['bb', 'walks per PA (intentional walks left out)', 2, -1, 'rate'],
  ['whiff', 'whiffs per swing', 3, 1, 'rate'],
  ['sq', 'squared-up per competitive contact (B2, Savant\'s rule)', 3, -1, 'rate'],
  ['ev', 'exit speed, balls in play (mph)', 3, -1, 'mean'],
  ['la', 'launch angle, balls in play (deg)', 3, 0, 'mean'],
];
const NO = OUT.length, OI = Object.fromEntries(OUT.map((o, i) => [o[0], i]));
// Proxies (high = better for that side). Pitcher attributes and batter skills, as the packet names them.
const ATTR = {
  velocity: 'primary fastball (most-thrown of FF, SI; else FC) speed + 1.6761 mph per foot of extension above 6.438 ft (P6), 30+ fastballs',
  movement: 'X2\'s Stuff on break: each pitch\'s Stuff with speed, extension, release height, arm angle and the speed gap at their group means, minus the group\'s intercept; runs per 100 pitches, 100+ scorable pitches',
  slot: 'arm-slot rarity: -log density of the mean arm angle among qualified pitchers of the same hand (Gaussian KDE, 4 deg, weighted by batters faced, leave-one-out; P3\'s); not standardized (terciles use ranks)',
  stuff: 'post hoc (chosen after the pre-registered run showed Stuff on break has almost no main effect): X2\'s full Stuff per pitch (every physics term and the type\'s intercept, so arsenal mix counts), mean, runs per 100 pitches, 100+ scorable pitches; descriptive only, no verdict',
  command: 'mean of z(X2\'s Location, runs per 100 pitches) and z(- location spread in the strike-intent counts 2-0, 3-0, 3-1, 2-1: pooled within-cell SD of plate x and height from the zone middle, cells pitch type x batter side, 20+ df); the one available if the other is missing',
};
const SKILL = {
  timing: 'timing consistency: - SD of contact depth around the league model (B1\'s timing_sd), 30+ contacts',
  contact: 'zone contact: contact per in-zone swing (B1), 20+ swings',
  launch: 'vertical where-error: - SD of launch angle minus attack angle on balls in play (B1\'s vwe_sd), 30+',
  vision: 'Vision: - (off-speed chase minus fastball chase, out of the zone; B1\'s gap), 20+ pitches each',
  discipline: 'Discipline: - chase % (B1), 50+ pitches out of the zone',
  placebo: 'placebo: batter terciles drawn at random (seeded), to check the method returns 1',
};
// The testable cells of Part 2's matrix: [pitcher attribute, batter skill, Part 2's strength, primary outcome]. The primary
// outcome follows the batter skill's gate: Timing and Launch -> squared-up (gate 3), Contact -> whiff (gate 3), Vision -> off-speed
// chase off the plate (gate 1), Discipline -> chase (gate 2). Deception is retired: its read goes to Movement, Velocity, Arm Slot.
const CELLS = [
  ['velocity', 'timing', 'strong', 'sq'], ['velocity', 'discipline', 'moderate', 'chase'], ['velocity', 'contact', 'moderate', 'whiff'],
  ['movement', 'contact', 'strong', 'whiff'], ['movement', 'vision', 'strong', 'oo_chase'], ['movement', 'launch', 'moderate', 'sq'],
  ['slot', 'vision', 'strong', 'oo_chase'], ['slot', 'timing', 'moderate', 'sq'],
  ['command', 'discipline', 'strong', 'chase'], ['command', 'contact', 'moderate', 'whiff'], ['command', 'launch', 'moderate', 'sq'],
  ['velocity', 'placebo', 'none', 'whiff'],
  ['stuff', 'contact', 'post hoc', 'whiff'], ['stuff', 'vision', 'post hoc', 'oo_chase'], ['stuff', 'launch', 'post hoc', 'sq'],
];
const UNTESTABLE = [['Craftiness - pitch order', 'Discipline (strong); Timing (moderate)'], ['Craftiness - pitch tunneling', 'Vision, Bat Control (strong); Discipline, Timing (moderate)']];
// G-MIRROR, fixed before any number was computed (Claude's default, from plan 4.4's "a real interaction").
const MIN_P = 150, MIN_B = 150, MIN_CORNER = 300, HI = 1.05, LO = 0.95, STRONG = 1.10;
const RULE = 'per cell, the oriented corner double ratio L* of its primary outcome: lift over log5 (observed / expected on even dates) of top-tercile pitchers against top-tercile batters times bottom against bottom, divided by the two off-corners; oriented so L* > 1 means the batter skill counters the pitcher attribute as Part 2 says. pass if the 2025 95% two-way bootstrap interval (pitchers and batters resampled, 1,000) lies above 1, L* >= 1.05, and the 2026 estimate is above 1: "strong" if 2025 L* >= 1.10, else "moderate". "contradicted" (fail) if the 2025 interval lies below 1, L* <= 0.95 and the 2026 estimate is below 1. "additive only" (fail) otherwise. inconclusive only if fewer than 150 pitchers or 150 batters have terciles in a season, or a corner holds fewer than 300 events of the primary outcome\'s denominator';
const PLACEBO_RULE = 'the placebo cell (velocity x batter terciles drawn at random, whiff) must have a 95% interval of L* that contains 1 in 2025 and in 2026; otherwise the method itself makes interactions (a stop)';
const fin = Number.isFinite;
// tables.js's columns (addPitch reads them) plus what the proxies and squared-up need.
const COLS = ['game_pk', 'game_date', 'batter', 'pitcher', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'ivb', 'hb', 'release_extension',
  'release_pos_z', 'arm_angle', 'release_spin_rate', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'bb_type', 'events',
  'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'delta_run_exp', 'bat_speed', 'swing_length', 'miss_distance', 'attack_angle', 'attack_direction',
  'swing_path_tilt', 'zone', 'swing', 'whiff', 'contact', 'inplay', 'bunt', 'intercept_ball_minus_batter_pos_x_inches', 'intercept_ball_minus_batter_pos_y_inches'];

// One pitch's contributions to the outcomes: v[3o] n, v[3o+1] sum, v[3o+2] sum of squares. Returns [pa, competitive swing].
function outcomes(r, p10, v) {
  v.fill(0); let pa = 0;
  const put = (o, x) => { v[3 * o]++; v[3 * o + 1] += x; v[3 * o + 2] += x * x; };
  if (r.events && !NOT_PA.test(r.events) && r.events !== 'intent_walk') { pa = 1; put(OI.bb, r.events === 'walk' ? 1 : 0); }
  if (r.bunt || !r.zone) return [pa, 0];
  const sw = r.swing === 1 ? 1 : 0, wh = r.whiff === 1 ? 1 : 0, inz = r.zone === 'heart' || r.zone === 'shadowIn', off = T.OFF.has(r.pitch_type);
  if (inz) put(OI.z_swing, sw); else { put(OI.chase, sw); if (off) { put(OI.oo_chase, sw); if (sw) put(OI.oo_whiff, wh); } }
  if (!sw) return [pa, 0];
  put(OI.whiff, wh);
  const bs = r.bat_speed, ev = r.launch_speed, comp = fin(bs) && (bs >= p10 || (ev >= 90 && bs >= 60)) ? 1 : 0;
  if (comp && !wh && fin(r.release_speed)) put(OI.sq, r.inplay && fin(ev) && ev >= 0.8 * (1.23 * bs + 0.23 * B2.plateSpeed(r, 0.915)) ? 1 : 0);
  if (r.inplay && fin(ev)) put(OI.ev, ev);
  if (r.inplay && fin(r.launch_angle)) put(OI.la, r.launch_angle);
  return [pa, comp];
}

// Two passes over one season: (1) bat-speed histograms (competitive swings) and each pitcher's primary fastball per game (X2's
// gap terms); (2) odd dates -> proxies and odd-date outcome sums per player; even dates -> outcome sums per pitcher-batter pair.
async function season(dir, y, M, say) {
  const bsH = {}, gfb = {};
  await cache.each(dir, (r) => {
    if (r.swing === 1 && !r.bunt && fin(r.bat_speed)) { const h = (bsH[r.batter] = bsH[r.batter] || {}), k = Math.round(r.bat_speed / 0.5); h[k] = (h[k] || 0) + 1; }
    const t = r.pitch_type; if (t !== 'FF' && t !== 'SI' && t !== 'FC') return;
    const g = (gfb[r.game_pk + ':' + r.pitcher] = gfb[r.game_pk + ':' + r.pitcher] || {}), a = (g[t] = g[t] || [0, 0, 0, 0, 0, 0, 0]);
    a[0]++; [r.release_speed, r.ivb, r.hb].forEach((x, j) => { if (fin(x)) { a[1 + 2 * j] += x; a[2 + 2 * j]++; } });
  }, { years: [y], cols: ['game_pk', 'batter', 'pitcher', 'pitch_type', 'release_speed', 'ivb', 'hb', 'swing', 'bunt', 'bat_speed'] });
  const p10 = {}; for (const id in bsH) p10[id] = T.quantHist(bsH[id], 0.5, 0.10);
  for (const k in gfb) { const g = gfb[k], t = (g.FF || g.SI) ? ((g.FF ? g.FF[0] : 0) >= (g.SI ? g.SI[0] : 0) ? 'FF' : 'SI') : 'FC', a = g[t]; gfb[k] = { speed: a[1] / a[2], ivb: a[3] / a[4], hb: a[5] / a[6] }; }
  const P = {}, B = {}, pair = new Map(), v = new Float64Array(3 * NO);
  const M0 = M.model, fold = M0.fold_in, types = M0.types;
  const pE = (id, hand) => (P[id] = P[id] || { bf: 0, hand, o: new Float64Array(3 * NO), fb: {}, mov: [0, 0], stf: [0, 0], loc: [0, 0], arm: [0, 0], sp: {} });
  const bE = (id) => (B[id] = B[id] || { pa: 0, cSw: 0, o: new Float64Array(3 * NO), a: {} });
  const n = await cache.each(dir, (r) => {
    const p = pE(r.pitcher, r.p_throws), b = bE(r.batter), odd = +r.game_date.slice(8, 10) % 2 === 1;
    const [pa, comp] = outcomes(r, p10[r.batter], v);
    p.bf += pa; b.pa += pa; b.cSw += comp;
    if (!odd) {
      const k = r.pitcher * 1e7 + r.batter; let e = pair.get(k);
      if (!e) { e = new Float64Array(2 * NO + 2); e[2 * NO] = r.pitcher; e[2 * NO + 1] = r.batter; pair.set(k, e); }
      for (let o = 0; o < NO; o++) { e[2 * o] += v[3 * o]; e[2 * o + 1] += v[3 * o + 1]; }
      return;
    }
    for (let i = 0; i < 3 * NO; i++) { p.o[i] += v[i]; b.o[i] += v[i]; }
    T.addPitch(b.a, r, p10[r.batter]);
    const t = r.pitch_type; if (r.bunt) return;
    if ((t === 'FF' || t === 'SI' || t === 'FC') && fin(r.release_speed)) { const f = (p.fb[t] = p.fb[t] || [0, 0, 0, 0]); f[0]++; f[1] += r.release_speed; if (fin(r.release_extension)) { f[2]++; f[3] += r.release_extension; } }
    if (fin(r.arm_angle)) { p.arm[0]++; p.arm[1] += r.arm_angle; }
    if (fin(r.plate_x) && fin(r.plate_z) && r.sz_top > r.sz_bot && t && INTENT.has(r.balls + '-' + r.strikes)) {
      const c = (p.sp[t + r.stand] = p.sp[t + r.stand] || [0, 0, 0, 0, 0]), zz = r.plate_z - (r.sz_top + r.sz_bot) / 2;
      c[0]++; c[1] += r.plate_x; c[2] += r.plate_x * r.plate_x; c[3] += zz; c[4] += zz * zz;
    }
    const tt = types.includes(t) ? t : fold[t] || null;
    if (!tt || ![r.release_speed, r.ivb, r.hb, r.plate_x, r.plate_z, r.balls, r.strikes].every(fin) || !(r.sz_top > r.sz_bot) || (r.stand !== 'L' && r.stand !== 'R')) return;
    const fb = gfb[r.game_pk + ':' + r.pitcher] || {}, g = types.indexOf(tt) * 2 + (r.stand === r.p_throws ? 0 : 1), G = M0.groups[g], nn = (x) => (fin(x) ? x : NaN);
    const xr = r.stand === 'R' ? -r.plate_x : r.plate_x, zn = (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot), q = r.balls * 3 + r.strikes;
    const brk = [NaN, r.ivb, r.hb, NaN, NaN, NaN, nn(r.release_spin_rate), NaN, r.ivb - nn(fb.ivb), r.hb - nn(fb.hb)];
    const s1 = X2.scoreRaw(M0, g, brk, xr, zn, q), s0 = G.stuff.coef[0];
    const all = [r.release_speed, r.ivb, r.hb, nn(r.release_extension), nn(r.release_pos_z), nn(r.arm_angle), nn(r.release_spin_rate), r.release_speed - nn(fb.speed), r.ivb - nn(fb.ivb), r.hb - nn(fb.hb)];
    p.stf[0]++; p.stf[1] += 100 * X2.scoreRaw(M0, g, all, xr, zn, q).stuff;
    p.mov[0]++; p.mov[1] += 100 * (s1.stuff - s0); p.loc[0]++; p.loc[1] += 100 * s1.location;
  }, { years: [y], cols: COLS });
  say(y + ': ' + n + ' pitches, ' + Object.keys(P).length + ' pitchers, ' + Object.keys(B).length + ' batters, ' + pair.size + ' even-date pairs');
  return { P, B, pair, p10 };
}

// Proxies per qualified player (pitchers 250+ batters faced; batters 250+ PA or 300+ competitive swings, B1's rule).
function proxies(D) {
  const pid = Object.keys(D.P).filter((id) => D.P[id].bf >= 250), bid = Object.keys(D.B).filter((id) => D.B[id].pa >= 250 || D.B[id].cSw >= 300);
  const A = { velocity: {}, movement: {}, stuff: {}, slot: {}, command: {} }, Sk = { timing: {}, contact: {}, launch: {}, vision: {}, discipline: {}, placebo: {} };
  const loc = {}, spr = {};
  for (const id of pid) {
    const p = D.P[id], t = (p.fb.FF || p.fb.SI) ? ((p.fb.FF ? p.fb.FF[0] : 0) >= (p.fb.SI ? p.fb.SI[0] : 0) ? 'FF' : 'SI') : p.fb.FC ? 'FC' : null, f = t && p.fb[t];
    A.velocity[id] = f && f[0] >= 30 ? f[1] / f[0] + (f[2] >= 30 ? EXT_MPH * (f[3] / f[2] - EXT0) : 0) : NaN;
    A.movement[id] = p.mov[0] >= 100 ? p.mov[1] / p.mov[0] : NaN;
    A.stuff[id] = p.stf[0] >= 100 ? p.stf[1] / p.stf[0] : NaN;
    loc[id] = p.loc[0] >= 100 ? p.loc[1] / p.loc[0] : NaN;
    let ss = 0, nn = 0, nc = 0; for (const c of Object.values(p.sp)) { if (c[0] < 2) continue; ss += c[2] - c[1] * c[1] / c[0] + c[4] - c[3] * c[3] / c[0]; nn += c[0]; nc++; }
    spr[id] = nn - nc >= 20 ? Math.sqrt(ss / (2 * (nn - nc))) : NaN;
  }
  const zs = (o, sign) => { const ks = Object.keys(o).filter((k) => fin(o[k])), m = S.mean(ks.map((k) => o[k])), s = S.sd(ks.map((k) => o[k])), r = {}; for (const k of ks) r[k] = sign * (o[k] - m) / s; return r; };
  const zl = zs(loc, 1), zp = zs(spr, -1);
  for (const id of pid) { const a = [zl[id], zp[id]].filter(fin); A.command[id] = a.length ? S.mean(a) : NaN; }
  for (const hand of ['R', 'L']) { // rarity, as P3
    const g = pid.filter((id) => D.P[id].hand === hand && D.P[id].arm[0] >= 30), am = (id) => D.P[id].arm[1] / D.P[id].arm[0];
    for (const id of g) { let num = 0, den = 0; for (const j of g) { if (j === id) continue; const d = (am(id) - am(j)) / 4; num += D.P[j].bf * Math.exp(-0.5 * d * d); den += D.P[j].bf; } A.slot[id] = -Math.log(Math.max(1e-4, num / den / (4 * Math.sqrt(2 * Math.PI)))); }
  }
  const K = T.K, XtX = Array.from({ length: K }, () => new Array(K).fill(0)), Xty = new Array(K).fill(0);
  for (const id in D.B) { const a = D.B[id].a; if (!a.xtx) continue; for (let i = 0; i < K; i++) { Xty[i] += a.xty[i]; for (let j = 0; j < K; j++) XtX[i][j] += a.xtx[i * K + j]; } }
  const bm = S.inverse(XtX).map((r) => r.reduce((t, x, j) => t + x * Xty[j], 0));
  const pct = (x, d, min) => ((d || 0) >= min ? 100 * (x || 0) / d : NaN), sdv = (a, k, min) => { const n = a[k + 'N'] || 0; return n >= min ? Math.sqrt((a[k + 'Q'] - a[k + 'S'] ** 2 / n) / (n - 1)) : NaN; };
  const rng = D.rng;
  for (const id of bid) {
    const a = D.B[id].a;
    let ts = NaN; const nd = a.depN || 0;
    if (nd >= 30 && a.xtx) { let ss = a.yty, sr = a.depS; for (let i = 0; i < K; i++) { ss -= 2 * bm[i] * a.xty[i]; sr -= bm[i] * a.xtx[i]; for (let j = 0; j < K; j++) ss += bm[i] * bm[j] * a.xtx[i * K + j]; } ts = Math.sqrt(Math.max(0, (ss - sr * sr / nd) / (nd - 1))); }
    Sk.timing[id] = -ts; Sk.contact[id] = 100 - pct(a.zWh, a.zSw, 20); Sk.launch[id] = -sdv(a, 'vwe', 30);
    Sk.vision[id] = -(pct(a.ooSw, a.ooP, 20) - pct(a.ofSw, a.ofP, 20)); Sk.discipline[id] = -pct(a.oSw, a.oP, 50); Sk.placebo[id] = rng.next();
  }
  return { pid, bid, A, Sk, loc, spr };
}

// Empirical-Bayes rates: each player's odd-date mean shrunk toward the league's by k = within variance / between variance.
function shrink(D, ids, side, lg) {
  const out = {}, ks = [];
  for (let o = 0; o < NO; o++) {
    let w = 0, df = 0; const ms = [], vs = [];
    for (const id of ids) { const x = side[id].o, n = x[3 * o]; if (n >= 2) { w += x[3 * o + 2] - x[3 * o + 1] ** 2 / n; df += n - 1; } if (n >= 20) { ms.push(x[3 * o + 1] / n); vs.push(n); } }
    const within = w / df, between = S.sd(ms) ** 2 - S.mean(vs.map((n) => within / n)), k = between > 0 ? within / between : 1e9; ks.push(k);
    for (const id of ids) { const x = side[id].o; (out[id] = out[id] || new Float64Array(NO))[o] = (x[3 * o + 1] + k * lg[o]) / (x[3 * o] + k); }
  }
  return { r: out, k: ks };
}
const clamp = (p) => Math.min(1 - 1e-4, Math.max(1e-4, p));

// The pairs' arrays and each cell's terciles; then the 3 x 3 tables, the corner double ratios and their two-way bootstrap.
function analyse(D, X, rng) {
  const lg = new Float64Array(NO), tot = new Float64Array(2 * NO);
  for (const id in D.P) for (let o = 0; o < NO; o++) { tot[2 * o] += D.P[id].o[3 * o]; tot[2 * o + 1] += D.P[id].o[3 * o + 1]; }
  for (let o = 0; o < NO; o++) lg[o] = tot[2 * o + 1] / tot[2 * o];
  const sp = shrink(D, X.pid, D.P, lg), sb = shrink(D, X.bid, D.B, lg), pIx = new Map(X.pid.map((id, i) => [+id, i])), bIx = new Map(X.bid.map((id, i) => [+id, i]));
  const rows = []; for (const e of D.pair.values()) { const i = pIx.get(e[2 * NO]), j = bIx.get(e[2 * NO + 1]); if (i !== undefined && j !== undefined) rows.push([i, j, e]); }
  const NP = rows.length, PI = new Int32Array(NP), BI = new Int32Array(NP), DEN = new Float64Array(NP * NO), NUM = new Float64Array(NP * NO), EXP = new Float64Array(NP * NO);
  rows.forEach(([i, j, e], k) => {
    PI[k] = i; BI[k] = j; const pp = sp.r[X.pid[i]], pb = sb.r[X.bid[j]];
    for (let o = 0; o < NO; o++) {
      const ex = OUT[o][4] === 'rate' ? S.log5(clamp(pb[o]), clamp(pp[o]), clamp(lg[o])) : pb[o] + pp[o] - lg[o];
      DEN[k * NO + o] = e[2 * o]; NUM[k * NO + o] = e[2 * o + 1]; EXP[k * NO + o] = e[2 * o] * ex;
    }
  });
  const ter = (vals, ids) => { const ok = ids.map((id, i) => [vals[id], i]).filter((x) => fin(x[0])).sort((a, b) => a[0] - b[0]), t = new Int8Array(ids.length).fill(-1); ok.forEach(([, i], r) => { t[i] = Math.min(2, Math.floor(3 * r / ok.length)); }); return { t, n: ok.length }; };
  const TA = Object.fromEntries(Object.keys(X.A).map((k) => [k, ter(X.A[k], X.pid)])), TS = Object.fromEntries(Object.keys(X.Sk).map((k) => [k, ter(X.Sk[k], X.bid)]));
  const NC = CELLS.length;
  // sums[c][o][cell 0..8][O, E, D]
  const tables = (wp, wb, corners) => {
    const s = new Float64Array(NC * NO * 9 * 3);
    for (let k = 0; k < NP; k++) {
      const w = wp ? wp[PI[k]] * wb[BI[k]] : 1; if (!w) continue;
      for (let c = 0; c < NC; c++) {
        const i = TA[CELLS[c][0]].t[PI[k]], j = TS[CELLS[c][1]].t[BI[k]]; if (i < 0 || j < 0 || (corners && (i === 1 || j === 1))) continue;
        const base = (c * NO * 9 + i * 3 + j) * 3;
        for (let o = 0; o < NO; o++) { const x = k * NO + o, b = base + o * 27; s[b] += w * NUM[x]; s[b + 1] += w * EXP[x]; s[b + 2] += w * DEN[x]; }
      }
    }
    return s;
  };
  const at = (s, c, o, i, j) => { const b = (c * NO * 9 + i * 3 + j) * 3 + o * 27; return [s[b], s[b + 1], s[b + 2]]; };
  const lift = (s, c, o, i, j) => { const [O, E, Dn] = at(s, c, o, i, j); return OUT[o][4] === 'rate' ? O / E : (O - E) / Dn; };
  const inter = (s, c, o) => { // oriented: > 1 (rates) or > 0 (means) = the batter skill counters the pitcher attribute
    const a = lift(s, c, o, 2, 2), b = lift(s, c, o, 0, 0), x = lift(s, c, o, 2, 0), y = lift(s, c, o, 0, 2), sg = OUT[o][3];
    if (OUT[o][4] === 'rate') { const L = (a * b) / (x * y); return sg === 1 ? 1 / L : L; }
    const d = a - x - y + b; return sg === 1 ? -d : d;
  };
  const full = tables(null, null, false), est = CELLS.map((c, ci) => OUT.map((o, oi) => inter(full, ci, oi)));
  const boot = CELLS.map(() => OUT.map(() => []));
  const nPi = X.pid.length, nBi = X.bid.length, wp = new Float64Array(nPi), wb = new Float64Array(nBi);
  for (let r = 0; r < REPS; r++) {
    wp.fill(0); wb.fill(0); for (let i = 0; i < nPi; i++) wp[rng.int(nPi)]++; for (let i = 0; i < nBi; i++) wb[rng.int(nBi)]++;
    const s = tables(wp, wb, true); for (let c = 0; c < NC; c++) for (let o = 0; o < NO; o++) { const v = inter(s, c, o); if (fin(v)) boot[c][o].push(v); }
  }
  const cells = CELLS.map((cell, c) => ({
    attr: cell[0], skill: cell[1], part2: cell[2], primary: cell[3], n_pitchers: TA[cell[0]].n, n_batters: TS[cell[1]].n,
    lift: OUT.map((o, oi) => [0, 1, 2].map((i) => [0, 1, 2].map((j) => lift(full, c, oi, i, j)))),
    den: OUT.map((o, oi) => [0, 1, 2].map((i) => [0, 1, 2].map((j) => at(full, c, oi, i, j)[2]))),
    inter: OUT.map((o, oi) => ({ est: est[c][oi], ci: [S.quantile(boot[c][oi], 0.025), S.quantile(boot[c][oi], 0.975)], reps: boot[c][oi].length })),
  }));
  // Main effects: r of each proxy with the player's own even-date rates (pairs summed), n players with 50+ of the denominator.
  const own = (ix, n) => { const s = Array.from({ length: n }, () => new Float64Array(2 * NO)); for (let k = 0; k < NP; k++) for (let o = 0; o < NO; o++) { s[ix[k]][2 * o] += DEN[k * NO + o]; s[ix[k]][2 * o + 1] += NUM[k * NO + o]; } return s; };
  const po = own(PI, nPi), bo = own(BI, nBi), main = {};
  const rOf = (vals, ids, sums) => OUT.map((o, oi) => { const a = [], b = []; ids.forEach((id, i) => { if (fin(vals[id]) && sums[i][2 * oi] >= 50) { a.push(vals[id]); b.push(sums[i][2 * oi + 1] / sums[i][2 * oi]); } }); return { r: S.corr(a, b), n: a.length }; });
  for (const k in X.A) main[k] = rOf(X.A[k], X.pid, po);
  for (const k in X.Sk) if (k !== 'placebo') main[k] = rOf(X.Sk[k], X.bid, bo);
  const pc = {}; for (const a in X.A) for (const b in X.A) if (a < b) { const ids = X.pid.filter((id) => fin(X.A[a][id]) && fin(X.A[b][id])); pc[a + '|' + b] = { r: S.corr(ids.map((id) => X.A[a][id]), ids.map((id) => X.A[b][id])), n: ids.length }; }
  for (const a in X.Sk) for (const b in X.Sk) if (a < b && a !== 'placebo' && b !== 'placebo') { const ids = X.bid.filter((id) => fin(X.Sk[a][id]) && fin(X.Sk[b][id])); pc[a + '|' + b] = { r: S.corr(ids.map((id) => X.Sk[a][id]), ids.map((id) => X.Sk[b][id])), n: ids.length }; }
  return { cells, main, pc, lg: Array.from(lg), k: { pitcher: sp.k, batter: sb.k }, n: { pitchers: nPi, batters: nBi, pairs: NP, events: OUT.map((o, oi) => { let t = 0; for (let k = 0; k < NP; k++) t += DEN[k * NO + oi]; return t; }) } };
}

function verdict(R) {
  return CELLS.map((cell, c) => {
    const a = R[2025].cells[c], b = R[2026].cells[c], o = OI[cell[3]], e = a.inter[o], e2 = b.inter[o];
    const corner = (x) => Math.min(...[[0, 0], [0, 2], [2, 0], [2, 2]].map(([i, j]) => x.den[o][i][j]));
    const thin = [a, b].some((x) => x.n_pitchers < MIN_P || x.n_batters < MIN_B || corner(x) < MIN_CORNER);
    let cls = 'additive only';
    if (e.ci[0] > 1 && e.est >= HI && e2.est > 1) cls = e.est >= STRONG ? 'strong' : 'moderate';
    else if (e.ci[1] < 1 && e.est <= LO && e2.est < 1) cls = 'contradicted';
    const v = cls === 'strong' || cls === 'moderate' ? 'pass' : thin ? 'inconclusive' : 'fail';
    return { cell: cell[0] + ' x ' + cell[1], cls, verdict: v, est: e.est, ci: e.ci, est26: e2.est, ci26: e2.ci, corner25: corner(a), corner26: corner(b), thin };
  });
}

async function run(o) {
  const t0 = Date.now(), say = (s) => console.log('  ' + s), B3 = require('../load').loadCore(), rng = B3.rng.create(SEED);
  const M = JSON.parse(require('fs').readFileSync(require('path').join(__dirname, 'out', 'X2-model.json'), 'utf8'));
  const R = {}, X = {};
  for (const y of YS) {
    const D = await season(o.cache, y, M, say); D.rng = rng; X[y] = proxies(D);
    say(y + ': ' + X[y].pid.length + ' pitchers, ' + X[y].bid.length + ' batters qualified; bootstrapping');
    R[y] = analyse(D, X[y], rng); say(y + ': done in ' + Math.round((Date.now() - t0) / 1000) + ' s');
  }
  const V = verdict(R);
  return require('./X1brief').write(o, { R, V, X, t0, man: cache.manifestHash(o.cache), consts: { SEED, REPS, RULE, PLACEBO_RULE, OUT, CELLS, ATTR, SKILL, UNTESTABLE, YS } });
}

module.exports = { run, OUT, CELLS, RULE, PLACEBO_RULE, outcomes };
