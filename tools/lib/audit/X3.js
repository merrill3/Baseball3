// Packet X3: the four missing factors (docs/overhaul/phase1-packets.md; plan 4.1, 4.3, 4.4).
// node tools/audit.js run X3 --cache=CACHE   (CACHE also holds the lb files sprint_YYYY.csv)
// Writes tools/lib/audit/out/X3.json and docs/overhaul/briefs/X3.md (the brief text is built by X3brief.js).
//  1 G-VAA   four-seamers up and sinkers down: whiff per swing (and popup, fly-ball, run value) by the pitch's approach angle (VAA)
//            tercile x the batter's attack-angle tercile (batter terciles from ODD dates, outcomes on EVEN dates).
//  2 G-PLAT  platoon (same hand vs opposite hand) by pitch type, and by horizontal break relative to the batter.
//  3 G-AIR   the same pitchers' break at Coors Field (home_team COL) against their other parks, beside the density ratio 0.82.
//  4 G-STRETCH  the same pitcher with runners on against bases empty (FF speed, extension, release height; fastball share by count),
//            and the fastball share with a fast runner on first (sprint speed joined by runner ID).
// ---- PRE-REGISTRATION: every threshold below was written and committed before any number of this packet was computed ----
'use strict';
const fs = require('fs');
const path = require('path');
const csv = require('../csv');
const cache = require('./cache');
const report = require('./report');

const SEED = 20261214, REPS = 1000, YEARS = [2025, 2024, 2026]; // 2025 first: its cut points are reused for the other seasons
const PRE = {
  lift_rule: 'real interaction (plan 4.4): the 95% interval of lift (cluster bootstrap over games) excludes 1 in 2025, |lift - 1| >= 0.05, and 2026 has the same sign of (lift - 1)',
  lift_floor_swings: 300, // each cell used by a gate needs 300+ swings (else the verdict is inconclusive)
  vaa: { up: 2 / 3, down: 1 / 3, min_swings_batter: 100, hypothesis: { FF_up: 'flattest-VAA tercile x steepest-attack-angle tercile', SI_down: 'steepest-VAA tercile x flattest-attack-angle tercile' },
    primary: 'whiff per swing', pass: 'either named cell meets lift_rule (2025, replicated in 2026)' },
  plat: { primary: 'whiff per swing, the opposite-hand cell of each of 8 pitch types against the type-by-matchup odds-ratio expectation', pass: 'any one type meets lift_rule (2025, replicated in 2026); the number of types passing is reported against the 8 x 5% chance rate',
    bins_in: [-8, -2, 2, 8] },
  air: { ratio: 0.82, interval: [0.78, 0.90], pass: 'pooled break-magnitude ratio (Coors / the same pitchers elsewhere) has its point estimate inside the interval and its 95% interval (cluster bootstrap over pitchers) excluding 1.00, in 2025 and in 2026 (use air density on pitch movement); otherwise batted balls only',
    pair_min_coors: 20, pair_min_other: 100, floor_pairs: 30 },
  stretch: { speed_mph: 0.3, ext_ft: 0.1, share_pts: 2, pass: 'any one change (runners on or fast runner on first, against bases empty; FF speed after the pitch-count adjustment, FF extension, or fastball share by count) at or above its threshold, in the same direction in 2025 and 2026, 2025 interval excluding 0',
    fast: 28.5, slow: 27.0, min_bf: 250, floor_pitchers: 100, floor_fast_pitches: 3000 },
};

const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const TI = Object.fromEntries(TYPES.map((t, i) => [t, i]));
const BBT = { ground_ball: 1, line_drive: 2, fly_ball: 3, popup: 4 };
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const COLS = ['game_pk', 'game_date', 'inning', 'inning_topbot', 'pc', 'pitcher', 'batter', 'stand', 'p_throws', 'balls', 'strikes', 'on_1b', 'on_2b', 'on_3b', 'pitch_type',
  'release_speed', 'release_extension', 'release_pos_z', 'release_spin_rate', 'ivb', 'hb', 'vaa', 'plate_z', 'sz_top', 'sz_bot', 'delta_run_exp', 'attack_angle', 'bb_type', 'launch_angle',
  'events', 'home_team', 'swing', 'whiff', 'inplay', 'bunt'];
const fin = Number.isFinite;
const sig = (x) => (fin(x) ? Number(x.toPrecision(5)) : null);
const quant = (a, q) => { const s = a.filter(fin).sort((x, y) => x - y); return s.length ? s[Math.min(s.length - 1, Math.max(0, Math.floor(q * s.length)))] : NaN; };
const oddsForm = (pr, pc, p) => { const o = (pr / (1 - pr)) * (pc / (1 - pc)) / (p / (1 - p)); return o / (1 + o); };

// ---- one season into typed arrays ----
async function gather(dir, year) {
  const cap = 900000, D = { n: 0, gi: new Int32Array(cap), pit: new Int32Array(cap), bat: new Int32Array(cap), tp: new Int8Array(cap), stand: new Int8Array(cap), thr: new Int8Array(cap),
    speed: new Float32Array(cap), ext: new Float32Array(cap), relz: new Float32Array(cap), spin: new Float32Array(cap), ivb: new Float32Array(cap), hb: new Float32Array(cap), vaa: new Float32Array(cap),
    hf: new Float32Array(cap), rv: new Float32Array(cap), aa: new Float32Array(cap), la: new Float32Array(cap), swing: new Int8Array(cap), whiff: new Int8Array(cap), bb: new Int8Array(cap),
    cc: new Int8Array(cap), risp: new Int8Array(cap), on1: new Int32Array(cap), on: new Int8Array(cap), only1: new Int8Array(cap), col: new Int8Array(cap), park: new Int8Array(cap), top: new Int8Array(cap),
    pcnt: new Int16Array(cap), even: new Int8Array(cap), bunt: new Int8Array(cap), pa: new Int8Array(cap), gs: new Int8Array(cap) };
  const games = new Map(), parks = new Map();
  await cache.each(dir, (r) => {
    const i = D.n++;
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); } D.gi[i] = g;
    let pk = parks.get(r.home_team); if (pk === undefined) { pk = parks.size; parks.set(r.home_team, pk); } D.park[i] = pk; D.col[i] = r.home_team === 'COL' ? 1 : 0;
    D.pit[i] = r.pitcher; D.bat[i] = r.batter; const t = TI[r.pitch_type] !== undefined ? TI[r.pitch_type] : TI[FOLD[r.pitch_type]]; D.tp[i] = t === undefined ? -1 : t;
    D.stand[i] = r.stand === 'R' ? 1 : 0; D.thr[i] = r.p_throws === 'R' ? 1 : 0;
    D.speed[i] = r.release_speed === null ? NaN : r.release_speed; D.ext[i] = r.release_extension === null ? NaN : r.release_extension; D.relz[i] = r.release_pos_z === null ? NaN : r.release_pos_z;
    D.spin[i] = r.release_spin_rate === null ? NaN : r.release_spin_rate; D.ivb[i] = r.ivb === null ? NaN : r.ivb; D.hb[i] = r.hb === null ? NaN : r.hb; D.vaa[i] = r.vaa === null ? NaN : r.vaa;
    D.hf[i] = r.sz_top > r.sz_bot && r.plate_z !== null ? (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot) : NaN;
    D.rv[i] = r.delta_run_exp === null ? NaN : -r.delta_run_exp; D.aa[i] = r.attack_angle === null ? NaN : r.attack_angle; D.la[i] = r.launch_angle === null ? NaN : r.launch_angle;
    D.swing[i] = r.swing === 1 ? 1 : 0; D.whiff[i] = r.whiff === 1 ? 1 : 0; D.bb[i] = r.inplay === 1 ? BBT[r.bb_type] || 0 : 0; D.bunt[i] = r.bunt === 1 ? 1 : 0;
    D.risp[i] = r.on_2b !== null || r.on_3b !== null ? 1 : 0;
    D.cc[i] = r.balls * 3 + r.strikes; D.on1[i] = r.on_1b === null ? 0 : r.on_1b; D.on[i] = r.on_1b !== null || r.on_2b !== null || r.on_3b !== null ? 1 : 0;
    D.only1[i] = r.on_1b !== null && r.on_2b === null && r.on_3b === null ? 1 : 0; D.top[i] = r.inning_topbot === 'Top' ? 1 : 0; D.pcnt[i] = r.pc;
    D.even[i] = Number(r.game_date.slice(8, 10)) % 2 === 0 ? 1 : 0; D.pa[i] = r.events && !NOT_PA.test(r.events) ? 1 : 0; D.gs[i] = r.pc === 0 && r.inning === 1 ? 1 : 0;
  }, { years: [year], cols: COLS });
  D.ngames = games.size; D.nparks = parks.size; D.parkNames = [...parks.keys()];
  return D;
}

// ---- cluster bootstrap on per-unit sums: stat(totals) returns an array; units resampled with B3.rng ----
function boot(U, F, sums, stat, rng) {
  const tot = new Float64Array(F); for (let u = 0; u < U; u++) for (let f = 0; f < F; f++) tot[f] += sums[u * F + f];
  const est = stat(tot), draws = est.map(() => []), t = new Float64Array(F);
  for (let r = 0; r < REPS; r++) {
    t.fill(0);
    for (let i = 0; i < U; i++) { const o = rng.int(U) * F; for (let f = 0; f < F; f++) t[f] += sums[o + f]; }
    const s = stat(t); for (let k = 0; k < est.length; k++) if (fin(s[k])) draws[k].push(s[k]);
  }
  return est.map((e, k) => ({ est: e, ci: [quant(draws[k], 0.025), quant(draws[k], 0.975)] }));
}
const unitSums = (key, nUnit, F) => ({ U: nUnit, F, a: new Float64Array(nUnit * F), key });

// ---- 1 VAA x attack angle ----
const VF = 9; // per cell: pitches, swings, whiffs, bip, popup, fly, laSum, rvSum, rvN
function vaaCuts(D, g) { // VAA terciles of the group's odd-date pitches
  const v = []; for (let i = 0; i < D.n; i++) if (!D.even[i] && D.tp[i] === g.type && fin(D.vaa[i]) && fin(D.hf[i]) && (g.up ? D.hf[i] >= PRE.vaa.up : D.hf[i] <= PRE.vaa.down)) v.push(D.vaa[i]);
  return { n: v.length, cuts: [quant(v, 1 / 3), quant(v, 2 / 3)] };
}
function batterAA(D) { // odd-date mean attack angle per batter, 100+ swings
  const m = new Map();
  for (let i = 0; i < D.n; i++) if (!D.even[i] && D.swing[i] && !D.bunt[i] && fin(D.aa[i])) { const e = m.get(D.bat[i]) || [0, 0]; e[0]++; e[1] += D.aa[i]; m.set(D.bat[i], e); }
  const out = new Map(); for (const [b, e] of m) if (e[0] >= PRE.vaa.min_swings_batter) out.set(b, e[1] / e[0]); return out;
}
function liftsOf(T, num, den) { // T: 9 cells x VF; 9 lifts (observed / odds-ratio expectation) for the outcome num/den
  const rn = [0, 0, 0], rd = [0, 0, 0], cn = [0, 0, 0], cd = [0, 0, 0]; let N = 0, Dn = 0;
  for (let v = 0; v < 3; v++) for (let a = 0; a < 3; a++) { const c = (v * 3 + a) * VF; rn[v] += T[c + num]; rd[v] += T[c + den]; cn[a] += T[c + num]; cd[a] += T[c + den]; N += T[c + num]; Dn += T[c + den]; }
  const out = [];
  for (let v = 0; v < 3; v++) for (let a = 0; a < 3; a++) { const c = (v * 3 + a) * VF; out.push(T[c + den] ? (T[c + num] / T[c + den]) / oddsForm(rn[v] / rd[v], cn[a] / cd[a], N / Dn) : NaN); }
  return out;
}
const hband = (g, h) => Math.min(4, Math.floor((g.up ? h - PRE.vaa.up : PRE.vaa.down - h) / 0.1)); // post hoc: height bands inside the up / down third
function vaaBandCuts(D, g) { const v = [[], [], [], [], []]; for (let i = 0; i < D.n; i++) if (!D.even[i] && D.tp[i] === g.type && fin(D.vaa[i]) && fin(D.hf[i]) && (g.up ? D.hf[i] >= PRE.vaa.up : D.hf[i] <= PRE.vaa.down)) v[hband(g, D.hf[i])].push(D.vaa[i]); return v.map((a) => [quant(a, 1 / 3), quant(a, 2 / 3)]); }
function vaaSeason(D, year, st, rng, ctl) {
  const bAA = batterAA(D);
  if (year === 2025 && !ctl) { st.aaCuts = [quant([...bAA.values()], 1 / 3), quant([...bAA.values()], 2 / 3)]; st.bN = bAA.size; }
  const res = {};
  for (const g of [{ id: 'FF_up', type: TI.FF, up: true }, { id: 'SI_down', type: TI.SI, up: false }]) {
    if (year === 2025) st[(ctl ? 'c' : 'v') + g.id] = ctl ? vaaBandCuts(D, g) : vaaCuts(D, g);
    const vc = ctl ? null : st['v' + g.id].cuts, bc = ctl ? st['c' + g.id] : null, ac = st.aaCuts, S = unitSums(null, D.ngames, 9 * VF);
    for (let i = 0; i < D.n; i++) {
      if (!D.even[i] || D.tp[i] !== g.type || D.bunt[i] || !fin(D.vaa[i]) || !fin(D.hf[i]) || !(g.up ? D.hf[i] >= PRE.vaa.up : D.hf[i] <= PRE.vaa.down)) continue;
      const a = bAA.get(D.bat[i]); if (a === undefined) continue;
      const cv = ctl ? bc[hband(g, D.hf[i])] : vc, cell = ((D.vaa[i] < cv[0] ? 0 : D.vaa[i] < cv[1] ? 1 : 2) * 3 + (a < ac[0] ? 0 : a < ac[1] ? 1 : 2)) * VF, o = D.gi[i] * S.F + cell;
      S.a[o]++; if (D.swing[i]) { S.a[o + 1]++; S.a[o + 2] += D.whiff[i]; }
      if (D.bb[i]) { S.a[o + 3]++; S.a[o + 4] += D.bb[i] === 4 ? 1 : 0; S.a[o + 5] += D.bb[i] === 3 ? 1 : 0; if (fin(D.la[i])) S.a[o + 6] += D.la[i]; }
      if (fin(D.rv[i])) { S.a[o + 7] += D.rv[i]; S.a[o + 8]++; }
    }
    const tot = new Float64Array(S.F); for (let u = 0; u < S.U; u++) for (let f = 0; f < S.F; f++) tot[f] += S.a[u * S.F + f];
    const stat = (T) => liftsOf(T, 2, 1).concat(liftsOf(T, 4, 3), liftsOf(T, 5, 3));
    const b = boot(S.U, S.F, S.a, stat, rng), cell = (k) => ({ v: Math.floor(k / 3), a: k % 3 });
    const cells = [];
    for (let k = 0; k < 9; k++) {
      const o = k * VF;
      cells.push({ vaa_tercile: cell(k).v, aa_tercile: cell(k).a, pitches: tot[o], swings: tot[o + 1], whiffs: tot[o + 2], bip: tot[o + 3], popups: tot[o + 4], fly: tot[o + 5],
        whiff_pct: 100 * tot[o + 2] / tot[o + 1], popup_pct: 100 * tot[o + 4] / tot[o + 3], fly_pct: 100 * tot[o + 5] / tot[o + 3], la_mean: tot[o + 6] / tot[o + 3], rv_per100: 100 * tot[o + 7] / tot[o + 8], rv_n: tot[o + 8],
        lift_whiff: b[k], lift_popup: b[9 + k], lift_fly: b[18 + k] });
    }
    res[g.id] = { cells, pitches: cells.reduce((s, c) => s + c.pitches, 0), swings: cells.reduce((s, c) => s + c.swings, 0), cuts_vaa: ctl ? bc : vc, cuts_aa: ac, hyp: g.id === 'FF_up' ? 8 : 0 };
  }
  return res;
}

// ---- 2 platoon ----
const PF = 8 * 2 * 5 + 3 * 5 * 2 * 2; // per type x matchup: pitches, swings, whiffs, rvSum, rvN; per group x bin x matchup: swings, whiffs
const GROUP_OF = [0, 0, 0, 1, 1, 1, 2, 2]; // FF SI FC | SL ST CU | CH FS
const relBin = (x) => { const e = PRE.plat.bins_in; return x <= e[0] ? 0 : x <= e[1] ? 1 : x < e[2] ? 2 : x < e[3] ? 3 : 4; };
function platStat(T) {
  const out = [];
  const tm = (t, m, f) => T[(t * 2 + m) * 5 + f]; // m: 0 same hand, 1 opposite
  let sw = 0, wh = 0, swm = [0, 0], whm = [0, 0]; for (let t = 0; t < 8; t++) for (let m = 0; m < 2; m++) { sw += tm(t, m, 1); wh += tm(t, m, 2); swm[m] += tm(t, m, 1); whm[m] += tm(t, m, 2); }
  for (let m = 1; m >= 0; m--) for (let t = 0; t < 8; t++) { const st = tm(t, 0, 1) + tm(t, 1, 1), wt = tm(t, 0, 2) + tm(t, 1, 2); out.push((tm(t, m, 2) / tm(t, m, 1)) / oddsForm(wt / st, whm[m] / swm[m], wh / sw)); }
  for (let t = 0; t < 8; t++) out.push(100 * (tm(t, 1, 3) / tm(t, 1, 4) - tm(t, 0, 3) / tm(t, 0, 4))); // run value per 100 pitches, opposite minus same (pitcher's view)
  const base = 80, lor = (a, n, c, d) => Math.log(((a + 0.5) / (n - a + 0.5)) / ((c + 0.5) / (d - c + 0.5)));
  for (let g = 0; g < 3; g++) { // pooled platoon log-odds-ratio, within-bin, and the share the break direction explains
    let a1 = 0, n1 = 0, a0 = 0, n0 = 0, num = 0, den = 0;
    for (let b = 0; b < 5; b++) {
      const o = base + ((g * 5 + b) * 2) * 2, s0 = T[o], w0 = T[o + 1], s1 = T[o + 2], w1 = T[o + 3];
      a1 += w1; n1 += s1; a0 += w0; n0 += s0;
      if (s0 > 20 && s1 > 20) { const wt = 1 / (1 / (w1 + 0.5) + 1 / (s1 - w1 + 0.5) + 1 / (w0 + 0.5) + 1 / (s0 - w0 + 0.5)); num += wt * lor(w1, s1, w0, s0); den += wt; }
    }
    const pooled = lor(a1, n1, a0, n0), within = num / den; out.push(pooled, within, 1 - within / pooled);
  }
  return out;
}
function platSeason(D, rng) {
  const S = unitSums(null, D.ngames, PF);
  for (let i = 0; i < D.n; i++) {
    const t = D.tp[i]; if (t < 0 || D.bunt[i]) continue;
    const m = D.stand[i] === D.thr[i] ? 0 : 1, o = D.gi[i] * PF + (t * 2 + m) * 5;
    S.a[o]++; if (D.swing[i]) { S.a[o + 1]++; S.a[o + 2] += D.whiff[i]; } if (fin(D.rv[i])) { S.a[o + 3] += D.rv[i]; S.a[o + 4]++; }
    if (D.swing[i] && fin(D.hb[i])) { const b = relBin(m === 0 ? D.hb[i] : -D.hb[i]), q = D.gi[i] * PF + 80 + ((GROUP_OF[t] * 5 + b) * 2) * 2 + m * 2; S.a[q]++; S.a[q + 1] += D.whiff[i]; }
  }
  const tot = new Float64Array(PF); for (let u = 0; u < S.U; u++) for (let f = 0; f < PF; f++) tot[f] += S.a[u * PF + f];
  const b = boot(S.U, PF, S.a, platStat, rng), types = [];
  for (let t = 0; t < 8; t++) {
    const c = (m, f) => tot[(t * 2 + m) * 5 + f];
    types.push({ type: TYPES[t], pitches_same: c(0, 0), pitches_opp: c(1, 0), swings_same: c(0, 1), swings_opp: c(1, 1), whiff_same: 100 * c(0, 2) / c(0, 1), whiff_opp: 100 * c(1, 2) / c(1, 1),
      lift_opp: b[t], lift_same: b[8 + t], rv_gap: b[16 + t], rv_same: 100 * c(0, 3) / c(0, 4), rv_opp: 100 * c(1, 3) / c(1, 4) });
  }
  const dir = [];
  for (let g = 0; g < 3; g++) {
    const bins = []; for (let k = 0; k < 5; k++) { const o = 80 + ((g * 5 + k) * 2) * 2; bins.push({ bin: k, swings_same: tot[o], swings_opp: tot[o + 2], whiff_same: 100 * tot[o + 1] / tot[o], whiff_opp: 100 * tot[o + 3] / tot[o + 2] }); }
    dir.push({ group: ['FB (FF SI FC)', 'BRK (SL ST CU)', 'OFF (CH FS)'][g], pooled_logor: b[24 + g * 3], within_logor: b[25 + g * 3], share_explained: b[26 + g * 3], bins });
  }
  return { types, dir, swings: tot.reduce((s, x, k) => s + (k < 80 && k % 5 === 1 ? x : 0), 0) };
}

// ---- 3 Coors ----
function airSeason(D, rng) {
  const key = (i) => D.pit[i] * 8 + D.tp[i], T = new Map(), P = new Map(), pt = new Map();
  const M = (i) => Math.sqrt(D.ivb[i] * D.ivb[i] + D.hb[i] * D.hb[i]), VISIT = (i) => D.col[i] && !D.top[i];
  const mk = () => new Float64Array(10); // n, M, ivb, |hb|, speed, spin, then the same five for visitors only (n, M, ivb ... ) kept short: [n,M,ivb,ahb,speed,spin, nV,MV,ivbV,..]
  const addv = (a, i) => { a[0]++; a[1] += M(i); a[2] += D.ivb[i]; a[3] += Math.abs(D.hb[i]); a[4] += D.speed[i]; a[5] += fin(D.spin[i]) ? D.spin[i] : 0; };
  for (let i = 0; i < D.n; i++) {
    if (D.tp[i] < 0 || D.bunt[i] || !fin(D.ivb[i]) || !fin(D.hb[i]) || !fin(D.speed[i])) continue;
    const k = key(i); let a = T.get(k); if (!a) { a = mk(); T.set(k, a); } addv(a, i);
    const kp = k * 40 + D.park[i]; let b = P.get(kp); if (!b) { b = mk(); P.set(kp, b); } addv(b, i);
    if (VISIT(i)) { let c = pt.get(k); if (!c) { c = mk(); pt.set(k, c); } addv(c, i); }
  }
  const colIdx = D.parkNames.indexOf('COL');
  const pooled = (park, vis, typeFilter) => { // per pitcher: [num M, den M, num ivb, den ivb, num ahb, den ahb, num speed, den speed, num spin, den spin, n pairs, n pitches]
    const U = new Map();
    for (const [k, T0] of T) {
      if (typeFilter !== null && (k % 8) !== typeFilter) continue;
      const pk = vis && park === colIdx ? pt.get(k) : P.get(k * 40 + park), o = pk ? pk : null; if (!o) continue;
      const nC = o[0], nO = T0[0] - (vis && park === colIdx ? P.get(k * 40 + park)[0] : o[0]); if (nC < PRE.air.pair_min_coors || nO < PRE.air.pair_min_other) continue;
      const full = P.get(k * 40 + park), other = (f) => T0[f] - full[f]; const u = U.get(Math.floor(k / 8)) || new Float64Array(12);
      for (let j = 0; j < 5; j++) { const f = j === 0 ? 1 : j + 1; u[j * 2] += o[f]; u[j * 2 + 1] += nC * other(f) / nO; }
      u[10]++; u[11] += nC; U.set(Math.floor(k / 8), u);
    }
    return U;
  };
  const ratio = (U, rng2) => {
    const ids = [...U.keys()], F = 12, a = new Float64Array(ids.length * F); ids.forEach((id, u) => a.set(U.get(id), u * F));
    const st = (t) => [t[0] / t[1], t[2] / t[3], t[4] / t[5], t[6] / t[7], t[8] / t[9]];
    const b = rng2 ? boot(ids.length, F, a, st, rng2) : null; const tot = new Float64Array(F); for (let u = 0; u < ids.length; u++) for (let f = 0; f < F; f++) tot[f] += a[u * F + f];
    return { n_pitchers: ids.length, n_pairs: tot[10], n_pitches: tot[11], m: b ? b[0] : { est: st(tot)[0] }, ivb: b ? b[1] : null, ahb: b ? b[2] : null, speed_ratio: b ? b[3] : null, spin_ratio: b ? b[4] : null,
      speed_diff_mph: (tot[6] - tot[7]) / tot[11] };
  };
  const out = { coors: ratio(pooled(colIdx, false, null), rng), visitors: ratio(pooled(colIdx, true, null), rng), by_type: {} };
  for (let t = 0; t < 8; t++) { const r = ratio(pooled(colIdx, false, t), rng); out.by_type[TYPES[t]] = { n_pitchers: r.n_pitchers, n_pairs: r.n_pairs, n_pitches: r.n_pitches, m: r.m, ivb: r.ivb, ahb: r.ahb }; }
  const others = []; for (let p = 0; p < D.nparks; p++) if (p !== colIdx) { const r = ratio(pooled(p, false, null), null); if (r.n_pairs >= 30) others.push(r.m.est); }
  const mean = others.reduce((s, x) => s + x, 0) / others.length, sd = Math.sqrt(others.reduce((s, x) => s + (x - mean) ** 2, 0) / (others.length - 1));
  out.other_parks = { n: others.length, mean, sd, min: Math.min(...others), max: Math.max(...others), z_coors: (out.coors.m.est - mean) / sd };
  return out;
}

// ---- 4 the stretch ----
function stretchSeason(D, year, sprint, rng, rng2) {
  const pas = new Map(); // per pitcher: bf, gs, games
  for (let i = 0; i < D.n; i++) { let e = pas.get(D.pit[i]); if (!e) { e = { bf: 0, gs: 0, g: new Set() }; pas.set(D.pit[i], e); } e.bf += D.pa[i]; e.gs += D.gs[i]; e.g.add(D.gi[i]); }
  const role = new Map(); for (const [p, e] of pas) if (e.bf >= PRE.stretch.min_bf) role.set(p, e.gs >= 0.5 * e.g.size ? 'SP' : 'RP');
  // pitch-count adjustment: the pooled within-game slope of FF speed, extension, release height on the pitcher's pitch count
  const gk = (i) => D.gi[i] * 1e6 + (D.pit[i] % 1e6), M = new Map(), FFI = [];
  for (let i = 0; i < D.n; i++) if (D.tp[i] === TI.FF && role.has(D.pit[i]) && fin(D.speed[i]) && fin(D.ext[i]) && fin(D.relz[i])) { FFI.push(i); const k = gk(i); let e = M.get(k); if (!e) { e = [0, 0, 0, 0, 0]; M.set(k, e); } e[0]++; e[1] += D.pcnt[i]; e[2] += D.speed[i]; e[3] += D.ext[i]; e[4] += D.relz[i]; }
  const sl = [[0, 0], [0, 0], [0, 0]], vals = (i) => [D.speed[i], D.ext[i], D.relz[i]];
  for (const i of FFI) { const e = M.get(gk(i)), dp = D.pcnt[i] - e[1] / e[0], v = vals(i); for (let j = 0; j < 3; j++) { sl[j][0] += dp * (v[j] - e[2 + j] / e[0]); sl[j][1] += dp * dp; } }
  const slope = sl.map((s) => s[0] / s[1]);
  // per pitcher-game on / off means (adjusted for pitch count): units for the weighted within-game difference
  const G = new Map();
  for (const i of FFI) { const k = gk(i); let e = G.get(k); if (!e) { e = { p: D.pit[i], n: [0, 0], s: [[0, 0, 0, 0, 0, 0], [0, 0, 0, 0, 0, 0]] }; G.set(k, e); } const m = D.on[i], v = vals(i); e.n[m]++; for (let j = 0; j < 3; j++) { e.s[m][j] += v[j]; e.s[m][3 + j] += v[j] - slope[j] * D.pcnt[i]; } }
  const popU = { all: new Map(), SP: new Map(), RP: new Map() };
  for (const e of G.values()) {
    if (e.n[0] < 3 || e.n[1] < 3) continue; const w = e.n[0] * e.n[1] / (e.n[0] + e.n[1]), r = role.get(e.p);
    for (const pop of ['all', r]) { let u = popU[pop].get(e.p); if (!u) { u = new Float64Array(8); popU[pop].set(e.p, u); } for (let j = 0; j < 6; j++) u[j] += w * (e.s[1][j] / e.n[1] - e.s[0][j] / e.n[0]); u[6] += w; u[7]++; }
  }
  const velo = {};
  for (const pop of ['all', 'SP', 'RP']) {
    const ids = [...popU[pop].keys()], F = 8, a = new Float64Array(ids.length * F); ids.forEach((id, u) => a.set(popU[pop].get(id), u * F));
    const b = boot(ids.length, F, a, (t) => [t[0] / t[6], t[1] / t[6], t[2] / t[6], t[3] / t[6], t[4] / t[6], t[5] / t[6]], rng); let ng = 0; for (const u of popU[pop].values()) ng += u[7];
    velo[pop] = { n_pitchers: ids.length, n_games: ng, speed_raw: b[0], ext_raw: b[1], relz_raw: b[2], speed_adj: b[3], ext_adj: b[4], relz_adj: b[5] };
  }
  // fastball share by count: runners on (any), a fast runner alone on first, a slow runner alone on first, each against bases empty
  const CELL = 12, sh = new Map();
  for (let i = 0; i < D.n; i++) {
    if (D.tp[i] < 0 || !role.has(D.pit[i])) continue;
    let e = sh.get(D.pit[i]); if (!e) { e = new Float64Array(CELL * 8); sh.set(D.pit[i], e); }
    const fb = D.tp[i] <= 2 ? 1 : 0, c = D.cc[i] * 8;
    if (!D.on[i]) { e[c + 6]++; e[c + 7] += fb; continue; }
    e[c]++; e[c + 1] += fb;
    if (D.only1[i]) { const s = sprint.get(D.on1[i]); if (s !== undefined && s >= PRE.stretch.fast) { e[c + 2]++; e[c + 3] += fb; } else if (s !== undefined && s < PRE.stretch.slow) { e[c + 4]++; e[c + 5] += fb; } }
  }
  const units = (pop) => { const ids = [...sh.keys()].filter((p) => pop === 'all' || role.get(p) === pop), F = 3 * 3 + 3, a = new Float64Array(ids.length * F), nn = [0, 0, 0, 0];
    ids.forEach((p, u) => { const e = sh.get(p); for (let c = 0; c < CELL; c++) for (let k = 0; k < 3; k++) { const n1 = e[c * 8 + 2 * k], f1 = e[c * 8 + 2 * k + 1], n0 = e[c * 8 + 6], f0 = e[c * 8 + 7]; if (n1 > 0 && n0 > 0) { const w = n1 * n0 / (n1 + n0); a[u * F + k * 3] += w * (f1 / n1 - f0 / n0); a[u * F + k * 3 + 1] += w; a[u * F + k * 3 + 2] += n1; } } nn[3] += 0; });
    return { ids, a, F }; };
  const share = {};
  for (const pop of ['all', 'SP', 'RP']) {
    const { ids, a, F } = units(pop), b = boot(ids.length, F, a, (t) => [100 * t[0] / t[1], 100 * t[3] / t[4], 100 * t[6] / t[7], t[2], t[5], t[8]], rng);
    share[pop] = { n_pitchers: ids.length, any_on: b[0], fast_first: b[1], slow_first: b[2], pitches_on: b[3].est, pitches_fast_first: b[4].est, pitches_slow_first: b[5].est };
  }
  // post hoc, descriptive (not part of the pre-registered gate; its own random stream): by base state, fastball share against bases empty
  const e2 = new Map();
  for (let i = 0; i < D.n; i++) {
    if (D.tp[i] < 0 || !role.has(D.pit[i])) continue; let e = e2.get(D.pit[i]); if (!e) { e = new Float64Array(CELL * 6); e2.set(D.pit[i], e); }
    const fb = D.tp[i] <= 2 ? 1 : 0, c = D.cc[i] * 6;
    if (!D.on[i]) { e[c + 4]++; e[c + 5] += fb; } else if (D.risp[i]) { e[c + 2]++; e[c + 3] += fb; } else { e[c]++; e[c + 1] += fb; }
  }
  const ids2 = [...e2.keys()], F2 = 6, a2 = new Float64Array(ids2.length * F2);
  ids2.forEach((p, u) => { const e = e2.get(p); for (let c = 0; c < CELL; c++) for (let k = 0; k < 2; k++) { const n1 = e[c * 6 + 2 * k], f1 = e[c * 6 + 2 * k + 1], n0 = e[c * 6 + 4], f0 = e[c * 6 + 5]; if (n1 > 0 && n0 > 0) { const w = n1 * n0 / (n1 + n0); a2[u * F2 + k * 3] += w * (f1 / n1 - f0 / n0); a2[u * F2 + k * 3 + 1] += w; a2[u * F2 + k * 3 + 2] += n1; } } });
  const b2 = boot(ids2.length, F2, a2, (t) => [100 * t[0] / t[1], 100 * t[3] / t[4], t[2], t[5]], rng2);
  const base = { n_pitchers: ids2.length, runner_on_first_only_no_risp: b2[0], runners_in_scoring_position: b2[1], pitches_first_only: b2[2].est, pitches_risp: b2[3].est };
  return { slope: slope.map(sig), velo, share, base };
}

async function run(o) {
  const dir = o.cache, say = console.log, B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), rng2 = B3.rng.create(SEED + 1), t0 = Date.now();
  const sprint = {}; for (const y of YEARS) { const f = path.join(dir, `sprint_${y}.csv`); sprint[y] = new Map(fs.existsSync(f) ? csv.rows(f).map((r) => [Number(r.player_id), Number(r.sprint_speed)]) : []); }
  const st = {}, R = {};
  for (const y of YEARS) {
    const D = await gather(dir, y); say(y + ': ' + D.n + ' pitches, ' + D.ngames + ' games, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
    R[y] = { vaa: vaaSeason(D, y, st, rng), vaa_ctl: vaaSeason(D, y, st, rng2, true), plat: platSeason(D, rng), air: airSeason(D, rng), stretch: stretchSeason(D, y, sprint[y], rng, rng2), pitches: D.n, games: D.ngames };
    say(y + ' done, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  }
  const runtime = Math.round((Date.now() - t0) / 1000);
  fs.writeFileSync(path.join(dir, 'X3-raw.json'), JSON.stringify({ PRE, st, R, runtime }));
  return require('./X3brief').build(o, { PRE, st, R, seed: SEED, reps: REPS, runtime: Math.round((Date.now() - t0) / 1000) }, report);
}
module.exports = { run, PRE, SEED, REPS, TYPES };
