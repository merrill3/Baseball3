// Packet H3: the order, fatigue and adaptation (docs/overhaul/phase1-packets.md; plan 4.3 H3 row, 4.4). node tools/audit.js run H3 --cache=CACHE --engine=ECACHE
//  1 G-TTO    PA outcomes against log5 + time-through-the-order dummies + a pitch-count spline (+ "faced today", linear per meeting): MLB 2025, 2026 and the engine, the same model.
//  2 rarity x order (P3's arm-slot rarity x the order dummies; MLB only: the engine has no arm angle).
//  3 G-ADAPT  across games: repeated meetings (0, 1-2, 3+ earlier PAs this season), a starter's repeated starts against a team, first-season pitchers' halves against veterans'.
//  4 pitch pairs (descriptive, no gate): the second pitch's whiff and chase after a different pitch with a matching early path (release point + the first 20 ft) against after a same-type pitch.
// ---- PRE-REGISTRATION: every rule below was written and committed before any number of this packet was computed (Claude's defaults; plan 4.4 gives G-ADAPT's 0.010) ----
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('./cache');
const report = require('./report');

const SEED = 20261215, REPS = 500, YEARS = [2025, 2026];
const PRE = {
  model: 'per PA: y = outcome - log5 expectation (leave-one-PA-out batter and pitcher rates, each shrunk to the league by 100 PA/BF; additive for wOBA and xwOBA, odds-ratio for K, BB, HR) regressed on const, same-hand, batter-at-home, ' +
    'the order dummies (2nd and 3rd+ time the batter faces this pitcher in the game, own count from the log), a pitch-count linear spline (the pitcher\'s pitches before the PA; knots 30, 60, 90); 95% intervals from 500 cluster-bootstrap reps over games',
  outcomes: { w: 'wOBA (fixed 2024 weights: BB .689 HBP .720 1B .882 2B 1.254 3B 1.590 HR 2.050; no sac bunts, intentional walks, catcher interference)', k: 'strikeout', bb: 'unintentional walk', hr: 'home run', xw: 'xwOBA (estimated_woba_using_speedangle, else woba_value; MLB only)' },
  tto: { quantities: ['the 3rd-time-or-later dummy (wOBA, all pitchers)', 'the pitch-count effect at 75 pitches (wOBA, all pitchers, same model)'], half_width_floor: 0.010,
    pass: 'for BOTH quantities the engine\'s first season lies inside MLB 2025\'s 95% interval and the engine\'s second season and MLB 2026\'s point estimate lie inside it too (no refit of PITCH.familiar / fade); fail: any quantity outside (refit; the MLB / engine ratio is the scale); inconclusive: MLB 2025\'s interval half-width above 0.010 wOBA for either quantity' },
  adapt: { threshold: 0.010, rule: 'a meeting-tier slope (xwOBA per tier, tiers 0 / 1-2 / 3+ earlier PAs this season, after the order, pitch-count and log5 controls) or the rookies-minus-veterans second-half-minus-first-half gap (xwOBA, batter-quality adjusted) at or above +0.010 (the hitters gain) with the 2025 95% interval excluding 0, and the same sign in 2026 (replicated)',
    floors: { meeting_tier3_pa: 3000, rookies: 30, half_bf: 100 }, rookie: 'MLB debut date in the season year (MLB Stats API); veterans debuted earlier; 100+ batters faced in each half of the pitcher\'s own PAs; survivors only (an upper bound)' },
  starts: 'a starter\'s 2nd and 3rd-or-later start of the season against the same team, same controls (descriptive, beside the gate)',
  pairs: { types: ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], tunnel: 'consecutive pitches of one PA; the position at 20 ft after the 50 ft mark = release point + the vx0 vy0 vz0 ax ay az path (release point stands for x0, z0); distance in inches; matched = the lowest tercile of different-type pairs (cut from 2025), unmatched = the highest',
    expected: 'the second pitch\'s whiff per swing and chase (swing on a chase or waste zone pitch) against its own stratum (type x count x attack zone) over all pairs; lift = observed / expected, cluster bootstrap over pitchers; no gate' },
};

const W = { walk: 0.689, hit_by_pitch: 0.720, single: 0.882, double: 1.254, triple: 1.590, home_run: 2.050 };
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const SKIP = /intent_walk|sac_bunt|catcher_interf/;
const TY = PRE.pairs.types, TI = Object.fromEntries(TY.map((t, i) => [t, i])), FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 };
const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'batter', 'pitcher', 'stand', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'release_pos_x', 'release_pos_z',
  'arm_angle', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'events', 'estimated_woba_using_speedangle', 'woba_value', 'n_thruorder_pitcher', 'home_team', 'zone', 'swing', 'whiff', 'pc'];
const fin = Number.isFinite;
const sig = (x) => (fin(x) ? Number(x.toPrecision(5)) : null);
const OUT = ['w', 'k', 'bb', 'hr', 'xw'];

// ---- one season into typed arrays: PAs, and (MLB) second-pitch pairs ----
async function gather(dir, year) {
  const cap = 260000, qcap = 760000, P = { n: 0, gi: new Int32Array(cap), pit: new Int32Array(cap), bat: new Int32Array(cap), same: new Int8Array(cap), hb: new Int8Array(cap), pc: new Int16Array(cap), seen: new Int8Array(cap),
    meet: new Int16Array(cap), tg: new Int8Array(cap), day: new Int16Array(cap), tm: new Int8Array(cap), top: new Int8Array(cap), y: OUT.map(() => new Float32Array(cap).fill(NaN)), st: new Int8Array(cap), snum: new Int8Array(cap), opp: new Int8Array(cap) };
  const Q = { n: 0, t: new Int8Array(qcap), same: new Int8Array(qcap), d: new Float32Array(qcap), cc: new Int8Array(qcap), z: new Int8Array(qcap), sw: new Int8Array(qcap), wh: new Int8Array(qcap), pit: new Int32Array(qcap), gap: new Float32Array(qcap) };
  const games = new Map(), teams = new Map(), meet = new Map(), arm = new Map(), starters = new Set();
  let gcur = -1, seenMap = new Map(), curKey = -1, c = null, pv = null;
  const commit = () => { for (const [k, v] of seenMap) meet.set(k, (meet.get(k) || 0) + v); seenMap = new Map(); };
  const path20 = (r) => { // position (ft) at 20 ft after the 50 ft mark
    if (r.vy0 === null || r.ay === null || r.vx0 === null || r.vz0 === null || r.ax === null || r.az === null || r.release_pos_x === null || r.release_pos_z === null) return null;
    const disc = r.vy0 * r.vy0 - 40 * r.ay; if (disc < 0 || r.ay === 0) return null; const t = (-r.vy0 - Math.sqrt(disc)) / r.ay;
    return [r.release_pos_x + r.vx0 * t + 0.5 * r.ax * t * t, r.release_pos_z + r.vz0 * t + 0.5 * r.az * t * t];
  };
  await cache.each(dir, (r) => {
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); }
    if (g !== gcur) { commit(); gcur = g; }
    const key = g * 1000 + r.at_bat_number;
    if (key !== curKey) {
      curKey = key; pv = null; let tm = teams.get(r.home_team); if (tm === undefined) { tm = teams.size; teams.set(r.home_team, tm); }
      const pk = r.pitcher * 1e6 + r.batter;
      c = { pit: r.pitcher, bat: r.batter, same: r.stand === r.p_throws ? 1 : 0, hb: r.inning_topbot === 'Bot' ? 1 : 0, top: r.inning_topbot === 'Top' ? 1 : 0, pc: r.pc, seen: seenMap.get(pk) || 0, meet: meet.get(pk) || 0, tg: r.n_thruorder_pitcher || 0,
        day: Math.round((Date.parse(r.game_date) - Date.parse(year + '-01-01')) / 864e5), tm, pk };
    }
    if (r.pc === 0 && r.inning === 1) starters.add(g * 1e7 + r.pitcher);
    if (r.arm_angle !== null) { let a = arm.get(r.pitcher); if (!a) { a = [0, 0, 0, r.p_throws === 'R' ? 1 : 0]; arm.set(r.pitcher, a); } a[0] += r.arm_angle; a[1]++; }
    // pitch pairs
    const t = TI[r.pitch_type] !== undefined ? TI[r.pitch_type] : TI[FOLD[r.pitch_type]], pth = t === undefined ? null : path20(r), zi = ZN[r.zone] === undefined ? -1 : ZN[r.zone];
    if (pv && pv.num + 1 === r.pitch_number && pv.t !== undefined && pv.p && pth && t !== undefined && zi >= 0 && r.release_speed !== null && pv.sp !== null && Q.n < qcap) {
      const i = Q.n++; Q.t[i] = t; Q.same[i] = t === pv.t ? 1 : 0; Q.d[i] = 12 * Math.hypot(pth[0] - pv.p[0], pth[1] - pv.p[1]); Q.cc[i] = r.balls * 3 + r.strikes; Q.z[i] = zi; Q.sw[i] = r.swing === 1 ? 1 : 0; Q.wh[i] = r.whiff === 1 ? 1 : 0;
      Q.pit[i] = r.pitcher; Q.gap[i] = Math.abs(r.release_speed - pv.sp);
    }
    pv = { num: r.pitch_number, t, p: pth, sp: r.release_speed };
    if (r.events && !NOT_PA.test(r.events)) { // the PA ends here
      seenMap.set(c.pk, c.seen + 1);
      if (P.n < cap) {
        const i = P.n++, ev = r.events;
        P.gi[i] = g; P.pit[i] = c.pit; P.bat[i] = c.bat; P.same[i] = c.same; P.hb[i] = c.hb; P.pc[i] = c.pc; P.seen[i] = c.seen; P.meet[i] = c.meet; P.tg[i] = c.tg; P.day[i] = c.day; P.tm[i] = c.tm; P.top[i] = c.top;
        if (!SKIP.test(ev)) {
          const w = ev === 'walk' || W[ev] !== undefined ? W[ev] : 0, wv = ev === 'walk' ? W.walk : (W[ev] || 0);
          P.y[0][i] = wv; P.y[1][i] = /^strikeout/.test(ev) ? 1 : 0; P.y[2][i] = ev === 'walk' ? 1 : 0; P.y[3][i] = ev === 'home_run' ? 1 : 0;
          P.y[4][i] = r.estimated_woba_using_speedangle !== null ? r.estimated_woba_using_speedangle : r.woba_value !== null ? r.woba_value : NaN; void w;
        }
        let a = arm.get(c.pit); if (!a) { a = [0, 0, 0, r.p_throws === 'R' ? 1 : 0]; arm.set(c.pit, a); } a[2]++;
      }
    }
  }, { years: [year], cols: COLS });
  commit();
  for (let i = 0; i < P.n; i++) P.st[i] = starters.has(P.gi[i] * 1e7 + P.pit[i]) ? 1 : 0;
  return { P, Q, arm, ngames: games.size };
}

// ---- who the batting team is: a Top-half batter's team is the home team of his nearest Bot-half PA; the game's away team is the mode; a starter's opponent and his start number against it ----
function teamsAndStarts(P) {
  const rec = new Map();
  for (let i = 0; i < P.n; i++) if (!P.top[i]) { let a = rec.get(P.bat[i]); if (!a) { a = []; rec.set(P.bat[i], a); } a.push([P.day[i], P.tm[i]]); }
  const tally = new Map();
  for (let i = 0; i < P.n; i++) if (P.top[i]) {
    const a = rec.get(P.bat[i]); if (!a) continue; let b = a[0]; for (const x of a) if (Math.abs(x[0] - P.day[i]) < Math.abs(b[0] - P.day[i])) b = x;
    const k = P.gi[i] * 64 + b[1]; tally.set(k, (tally.get(k) || 0) + 1);
  }
  const away = new Map(); for (const [k, v] of tally) { const g = Math.floor(k / 64); if (!away.has(g) || away.get(g)[1] < v) away.set(g, [k % 64, v]); }
  const seen = new Map(); let pend = new Map(), gcur = -1;
  for (let i = 0; i < P.n; i++) {
    if (P.gi[i] !== gcur) { for (const [k, v] of pend) seen.set(k, (seen.get(k) || 0) + v); pend = new Map(); gcur = P.gi[i]; }
    const opp = P.top[i] ? (away.has(P.gi[i]) ? away.get(P.gi[i])[0] : -1) : P.tm[i]; P.opp[i] = opp;
    if (P.st[i] && opp >= 0) { const k = P.pit[i] * 100 + opp; P.snum[i] = Math.min(2, seen.get(k) || 0); pend.set(k, 1); } else P.snum[i] = -1;
  }
}

// ---- log5 expectations (leave-one-PA-out, shrunk) ----
function expectations(P, mode) {
  const E = OUT.map(() => new Float32Array(P.n).fill(NaN)), Eb = OUT.map(() => new Float32Array(P.n).fill(NaN)), K = 100;
  OUT.forEach((_, o) => {
    const y = P.y[o], bs = new Map(), ps = new Map(); let L = 0, N = 0;
    for (let i = 0; i < P.n; i++) if (fin(y[i])) { L += y[i]; N++; for (const [m, id] of [[bs, P.bat[i]], [ps, P.pit[i]]]) { const a = m.get(id) || [0, 0]; a[0] += y[i]; a[1]++; m.set(id, a); } }
    if (!N) return; L /= N; const bin = o >= 1 && o <= 3, cl = (x) => Math.min(0.998, Math.max(0.002, x));
    for (let i = 0; i < P.n; i++) if (fin(y[i])) {
      const b = bs.get(P.bat[i]), p = ps.get(P.pit[i]), pb = (b[0] - y[i] + K * L) / (b[1] - 1 + K), pp = (p[0] - y[i] + K * L) / (p[1] - 1 + K);
      E[o][i] = bin ? require('../stats').log5(cl(pb), cl(pp), cl(L)) : L + (pb - L) + (pp - L); Eb[o][i] = pb;
    }
  });
  return { E, Eb, mode };
}

// ---- the regression with a cluster bootstrap ----
function solve(A, v, k) {
  const M = new Float64Array(A), x = new Float64Array(v);
  for (let c = 0; c < k; c++) {
    let m = c; for (let r = c + 1; r < k; r++) if (Math.abs(M[r * k + c]) > Math.abs(M[m * k + c])) m = r;
    if (m !== c) { for (let b = 0; b < k; b++) { const t = M[c * k + b]; M[c * k + b] = M[m * k + b]; M[m * k + b] = t; } const t = x[c]; x[c] = x[m]; x[m] = t; }
    const d = M[c * k + c]; if (Math.abs(d) < 1e-12) return null;
    for (let r = c + 1; r < k; r++) { const f = M[r * k + c] / d; if (f) { for (let b = c; b < k; b++) M[r * k + b] -= f * M[c * k + b]; x[r] -= f * x[c]; } }
  }
  for (let c = k - 1; c >= 0; c--) { let s = x[c]; for (let b = c + 1; b < k; b++) s -= M[c * k + b] * x[b]; x[c] = s / M[c * k + c]; }
  return x;
}
const FATIGUE = [25, 50, 75, 100], fatigue = (b, p) => b[0] * p / 25 + b[1] * Math.max(0, p - 30) / 25 + b[2] * Math.max(0, p - 60) / 25 + b[3] * Math.max(0, p - 90) / 25;
// cols: names; rows: index list; y: the dependent per row; cl: cluster per PA
function fit(P, rows, ydep, colNames, cl, rng, extra) {
  const k = colNames.length, F = k * k + k, idx = new Map(); let nc = 0;
  for (const i of rows) if (!idx.has(cl[i])) idx.set(cl[i], nc++);
  const S = new Float64Array(nc * F), row = new Float64Array(k), colf = colNames.map((n) => COL[n]);
  for (const i of rows) {
    const o = idx.get(cl[i]) * F; for (let a = 0; a < k; a++) row[a] = colf[a](P, i, extra);
    for (let a = 0; a < k; a++) { const ra = row[a]; if (!ra) continue; for (let b = 0; b < k; b++) S[o + a * k + b] += ra * row[b]; S[o + k * k + a] += ra * ydep[i]; }
  }
  const dnames = []; const has = (n) => colNames.indexOf(n);
  const sp = ['s0', 's1', 's2', 's3'].map(has), derive = (b) => {
    const d = []; if (sp[0] >= 0 && sp.every((x) => x >= 0)) for (const p of FATIGUE) d.push(fatigue(sp.map((x) => b[x]), p)); return d;
  };
  if (sp.every((x) => x >= 0)) FATIGUE.forEach((p) => dnames.push('fatigue@' + p));
  const stat = (tot) => { const A = tot.subarray(0, k * k), b = solve(A, tot.subarray(k * k), k); return b ? Array.from(b).concat(derive(Array.from(b))) : null; };
  const tot = new Float64Array(F); for (let u = 0; u < nc; u++) for (let f = 0; f < F; f++) tot[f] += S[u * F + f];
  const est = stat(tot); if (!est) return null;
  const draws = est.map(() => []), t = new Float64Array(F);
  for (let r = 0; r < REPS; r++) { t.fill(0); for (let u = 0; u < nc; u++) { const o = rng.int(nc) * F; for (let f = 0; f < F; f++) t[f] += S[o + f]; } const s = stat(t); if (s) s.forEach((x, j) => draws[j].push(x)); }
  const q = (a, p) => { a.sort((x, y) => x - y); return a[Math.min(a.length - 1, Math.floor(p * a.length))]; };
  return { n: rows.length, clusters: nc, names: colNames.concat(dnames), est: est.map(sig), ci: draws.map((d) => [sig(q(d, 0.025)), sig(q(d, 0.975))]) };
}
const rarityZ = (arm, MINBF) => { // P3's rarity: -log of the leave-one-out KDE of mean arm angle (bandwidth 4 deg, weighted by BF) within hand, standardized within hand
  const out = new Map(), BW = 4;
  for (const h of [0, 1]) {
    const g = [...arm].filter(([, a]) => a[3] === h && a[1] >= 200 && a[2] >= MINBF).map(([id, a]) => [id, a[0] / a[1], a[2]]), v = [];
    for (const [id, m] of g.map((x) => [x[0], x[1]])) { let num = 0, den = 0; for (const [j, mj, w] of g) { if (j === id) continue; const d = (m - mj) / BW; num += w * Math.exp(-0.5 * d * d); den += w; } v.push([id, -Math.log(Math.max(1e-4, num / den / (BW * Math.sqrt(2 * Math.PI))))]); }
    const mu = v.reduce((s, x) => s + x[1], 0) / v.length, sd = Math.sqrt(v.reduce((s, x) => s + (x[1] - mu) ** 2, 0) / (v.length - 1)); for (const [id, x] of v) out.set(id, (x - mu) / sd);
  }
  return out;
};
const COL = {
  const: () => 1, same: (P, i) => P.same[i], hb: (P, i) => P.hb[i], tto2: (P, i) => (P.seen[i] === 1 ? 1 : 0), tto3: (P, i) => (P.seen[i] >= 2 ? 1 : 0), per: (P, i) => Math.min(3, P.seen[i]),
  s0: (P, i) => P.pc[i] / 25, s1: (P, i) => Math.max(0, P.pc[i] - 30) / 25, s2: (P, i) => Math.max(0, P.pc[i] - 60) / 25, s3: (P, i) => Math.max(0, P.pc[i] - 90) / 25,
  m1: (P, i) => (P.meet[i] >= 1 && P.meet[i] <= 2 ? 1 : 0), m2: (P, i) => (P.meet[i] >= 3 ? 1 : 0), mlin: (P, i) => (P.meet[i] === 0 ? 0 : P.meet[i] <= 2 ? 1 : 2),
  n1: (P, i) => (P.snum[i] === 1 ? 1 : 0), n2: (P, i) => (P.snum[i] === 2 ? 1 : 0), nlin: (P, i) => P.snum[i],
  rar: (P, i, x) => x.rz.get(P.pit[i]), rar2: (P, i, x) => x.rz.get(P.pit[i]) * (P.seen[i] === 1 ? 1 : 0), rar3: (P, i, x) => x.rz.get(P.pit[i]) * (P.seen[i] >= 2 ? 1 : 0),
};
const CTL = ['const', 'same', 'hb'], SPL = ['s0', 's1', 's2', 's3'];

async function season(dir, year, rng, isMlb, say) {
  const t0 = Date.now(), { P, Q, arm, ngames } = await gather(dir, year); teamsAndStarts(P); const X = expectations(P);
  say(year + ': ' + P.n + ' PAs, ' + ngames + ' games, ' + Q.n + ' pairs, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  const R = { pas: P.n, games: ngames, pairs_n: Q.n, fits: {}, parity: {} };
  const pops = { all: () => true, SP: (i) => P.st[i] === 1, RP: (i) => P.st[i] === 0 };
  const rowsOf = (o, pop, extra) => { const r = []; for (let i = 0; i < P.n; i++) if (fin(X.E[o][i]) && pops[pop](i) && (!extra || extra(i))) r.push(i); return r; };
  const dep = X.E.map((e, o) => { const d = new Float32Array(P.n); for (let i = 0; i < P.n; i++) d[i] = P.y[o][i] - e[i]; return d; });
  const F = (id, o, pop, cols, extraRows, extra) => { const f = fit(P, rowsOf(o, pop, extraRows), dep[o], cols, P.gi, rng, extra); if (f) { f.outcome = OUT[o]; f.pop = pop; R.fits[id] = f; } return f; };
  for (let o = 0; o < OUT.length; o++) { if (OUT[o] === 'xw' && !isMlb) continue; for (const pop of ['all', 'SP', 'RP']) F('both_' + OUT[o] + '_' + pop, o, pop, CTL.concat(['tto2', 'tto3'], SPL)); }
  for (const pop of ['all', 'SP']) { F('order_w_' + pop, 0, pop, CTL.concat(['tto2', 'tto3'])); F('count_w_' + pop, 0, pop, CTL.concat(SPL)); F('lin_w_' + pop, 0, pop, CTL.concat(['per'], SPL)); }
  // parity: the log's own order count against n_thruorder_pitcher (MLB)
  if (isMlb) { let ag = 0, nn = 0; for (let i = 0; i < P.n; i++) if (P.tg[i] > 0) { nn++; if (P.tg[i] === Math.min(3, P.seen[i] + 1) || (P.tg[i] >= 3 && P.seen[i] >= 2)) ag++; } R.parity = { n: nn, agree: ag / nn }; }
  // rarity x order (MLB: arm angle present)
  if (isMlb) {
    const rz = rarityZ(arm, 250), x = { rz }, ok = (i) => rz.has(P.pit[i]); R.rarity_n = rz.size;
    for (const o of [0, 1]) for (const pop of ['all', 'SP']) F('rar_' + OUT[o] + '_' + pop, o, pop, CTL.concat(['tto2', 'tto3', 'rar', 'rar2', 'rar3'], SPL), ok, x);
  }
  // adaptation: meeting tiers (all PAs) and starts against a team (starters), xwOBA (MLB) and wOBA (both: the engine has no memory across games, a null check)
  for (const o of isMlb ? [4, 0] : [0]) {
    F('meet_' + OUT[o], o, 'all', CTL.concat(['tto2', 'tto3', 'm1', 'm2'], SPL)); F('meetlin_' + OUT[o], o, 'all', CTL.concat(['tto2', 'tto3', 'mlin'], SPL));
    F('meetsp_' + OUT[o], o, 'SP', CTL.concat(['tto2', 'tto3', 'm1', 'm2'], SPL)); F('meetsplin_' + OUT[o], o, 'SP', CTL.concat(['tto2', 'tto3', 'mlin'], SPL));
    F('start_' + OUT[o], o, 'SP', CTL.concat(['tto2', 'tto3', 'n1', 'n2'], SPL), (i) => P.snum[i] >= 0); F('startlin_' + OUT[o], o, 'SP', CTL.concat(['tto2', 'tto3', 'nlin'], SPL), (i) => P.snum[i] >= 0);
  }
  let t3 = 0; for (let i = 0; i < P.n; i++) if (P.meet[i] >= 3 && fin(P.y[0][i])) t3++; R.meet_tiers = [0, 0, 0]; for (let i = 0; i < P.n; i++) if (fin(P.y[0][i])) R.meet_tiers[P.meet[i] === 0 ? 0 : P.meet[i] <= 2 ? 1 : 2]++;
  R.starts_tiers = [0, 0, 0]; for (let i = 0; i < P.n; i++) if (P.snum[i] >= 0 && fin(P.y[0][i])) R.starts_tiers[P.snum[i]]++;
  return { R, P, Q, X, arm };
}

// ---- first-season pitchers' halves against veterans' ----
function rookies(S, debut, year, rng) {
  const { P, X } = S, o = 4, byP = new Map();
  for (let i = 0; i < P.n; i++) if (fin(X.E[o][i])) { let a = byP.get(P.pit[i]); if (!a) { a = []; byP.set(P.pit[i], a); } a.push(P.y[o][i] - X.Eb[o][i]); }
  const units = { rookie: [], veteran: [] };
  for (const [id, a] of byP) { const d = debut.get(id); if (d === undefined || a.length < 2 * PRE.adapt.floors.half_bf) continue; const h = Math.ceil(a.length / 2), m1 = a.slice(0, h).reduce((s, x) => s + x, 0) / h, m2 = a.slice(h).reduce((s, x) => s + x, 0) / (a.length - h);
    units[d >= year ? 'rookie' : 'veteran'].push([m2 - m1, h * (a.length - h) / a.length, a.length]); }
  const mean = (u) => u.reduce((s, x) => s + x[0] * x[1], 0) / u.reduce((s, x) => s + x[1], 0), draw = (u) => u.map(() => u[rng.int(u.length)]);
  const est = mean(units.rookie) - mean(units.veteran), bs = [], bsR = [], bsV = [];
  for (let r = 0; r < REPS; r++) { const a = mean(draw(units.rookie)), b = mean(draw(units.veteran)); bs.push(a - b); bsR.push(a); bsV.push(b); }
  const q = (a, p) => { a.sort((x, y) => x - y); return a[Math.floor(p * a.length)]; };
  const sum = (u) => u.reduce((s, x) => s + x[2], 0);
  return { gap: sig(est), ci: [sig(q(bs, 0.025)), sig(q(bs, 0.975))], rookie: sig(mean(units.rookie)), rookie_ci: [sig(q(bsR, 0.025)), sig(q(bsR, 0.975))], veteran: sig(mean(units.veteran)), veteran_ci: [sig(q(bsV, 0.025)), sig(q(bsV, 0.975))],
    n_rookies: units.rookie.length, n_veterans: units.veteran.length, pa_rookies: sum(units.rookie), pa_veterans: sum(units.veteran) };
}

// ---- pitch pairs ----
function pairs(Q, cuts, rng) {
  const diff = []; for (let i = 0; i < Q.n; i++) if (!Q.same[i]) diff.push(Q.d[i]);
  diff.sort((a, b) => a - b); const lo = cuts ? cuts[0] : diff[Math.floor(diff.length / 3)], hi = cuts ? cuts[1] : diff[Math.floor(diff.length * 2 / 3)];
  const grp = (i) => (Q.same[i] ? 0 : Q.d[i] <= lo ? 1 : Q.d[i] > hi ? 3 : 2), st = (i) => (Q.t[i] * 12 + Q.cc[i]) * 5 + Q.z[i], out = (i) => Q.z[i] >= 3;
  const sw = new Float64Array(8 * 12 * 5 * 2), ch = new Float64Array(8 * 12 * 5 * 2);
  for (let i = 0; i < Q.n; i++) { const s = st(i) * 2; if (Q.sw[i]) { sw[s]++; sw[s + 1] += Q.wh[i]; } if (out(i)) { ch[s]++; ch[s + 1] += Q.sw[i]; } }
  const U = new Map(); // per pitcher: for each group, whiff obs, whiff exp, swings, chase obs, chase exp, pitches outside, n, d sum, gap sum
  for (let i = 0; i < Q.n; i++) {
    const g = grp(i), s = st(i) * 2; let u = U.get(Q.pit[i]); if (!u) { u = new Float64Array(40); U.set(Q.pit[i], u); } const o = g * 10;
    u[o + 6]++; u[o + 7] += Q.d[i]; u[o + 8] += Q.gap[i];
    if (Q.sw[i]) { u[o] += Q.wh[i]; u[o + 1] += sw[s + 1] / sw[s]; u[o + 2]++; }
    if (out(i)) { u[o + 3] += Q.sw[i]; u[o + 4] += ch[s + 1] / ch[s]; u[o + 5]++; }
  }
  const ids = [...U.keys()], nu = ids.length, A = new Float64Array(nu * 40); ids.forEach((id, j) => A.set(U.get(id), j * 40));
  const stat = (t) => { const r = []; for (let g = 0; g < 4; g++) { const o = g * 10; r.push(t[o] / t[o + 1], t[o + 3] / t[o + 4]); } return r; };
  const tot = new Float64Array(40); for (let j = 0; j < nu; j++) for (let f = 0; f < 40; f++) tot[f] += A[j * 40 + f];
  const est = stat(tot), draws = est.map(() => []), t = new Float64Array(40);
  for (let r = 0; r < REPS; r++) { t.fill(0); for (let j = 0; j < nu; j++) { const o = rng.int(nu) * 40; for (let f = 0; f < 40; f++) t[f] += A[o + f]; } stat(t).forEach((x, i) => draws[i].push(x)); }
  const q = (a, p) => { a.sort((x, y) => x - y); return a[Math.floor(p * a.length)]; };
  const G = [0, 1, 2, 3].map((g) => { const o = g * 10; return { group: ['same type', 'different, matched path', 'different, middle', 'different, unmatched path'][g], pairs: tot[o + 6], swings: tot[o + 2], outside: tot[o + 5],
    whiff_pct: sig(100 * tot[o] / tot[o + 2]), whiff_lift: sig(est[g * 2]), whiff_ci: [sig(q(draws[g * 2], 0.025)), sig(q(draws[g * 2], 0.975))], chase_pct: sig(100 * tot[o + 3] / tot[o + 5]), chase_lift: sig(est[g * 2 + 1]), chase_ci: [sig(q(draws[g * 2 + 1], 0.025)), sig(q(draws[g * 2 + 1], 0.975))],
    mean_d_in: sig(tot[o + 7] / tot[o + 6]), mean_speed_gap: sig(tot[o + 8] / tot[o + 6]) }; });
  return { cuts: [lo, hi], groups: G, n_pairs: Q.n, n_pitchers: nu };
}

async function run(o) {
  const dir = o.cache, say = console.log, B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), t0 = Date.now(), R = {}, S = {};
  if (!o.engine) throw new Error('H3 needs --engine=ECACHE (node tools/audit.js engine-cache ...)');
  const debut = {}; for (const y of YEARS) { debut[y] = new Map(); const f = path.join(dir, `mlbapi_${y}.json`); for (const p of JSON.parse(fs.readFileSync(f, 'utf8')).people) if (p.mlbDebutDate) debut[y].set(p.id, Number(p.mlbDebutDate.slice(0, 4))); }
  let cuts = null;
  for (const y of YEARS) {
    const s = await season(dir, y, rng, true, say); R[y] = s.R; R[y].rookies = rookies(s, debut[y], y, rng); R[y].pairs = pairs(s.Q, cuts, rng); if (!cuts) cuts = R[y].pairs.cuts;
    say(y + ' done, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s');
  }
  const eyears = cache.files(o.engine).map((f) => Number(f.month.slice(0, 4))).filter((v, i, a) => a.indexOf(v) === i).sort();
  const E = {}; for (const y of eyears.slice(0, 2)) { const s = await season(o.engine, y, rng, false, say); E[y] = s.R; say('engine ' + y + ' done, ' + ((Date.now() - t0) / 1000).toFixed(0) + ' s'); }
  const tune = { familiar: B3.tune.PITCH.familiar, fade: B3.tune.PITCH.fade };
  const data = { PRE, R, E, eyears, tune, seed: SEED, reps: REPS, runtime: Math.round((Date.now() - t0) / 1000) };
  fs.writeFileSync(path.join(dir, 'H3-raw.json'), JSON.stringify(data));
  return require('./H3brief').build(o, data, report);
}
module.exports = { run, PRE, SEED, REPS, OUT };
