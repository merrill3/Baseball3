// Packet P3: arm slot (docs/overhaul/phase1-packets.md; plan sections 4.3, 4.4). node tools/audit.js run P3 --cache=CACHE
// The slot's distribution by hand and its rarity (-log density); velocity, ride and sweep given the slot; the platoon split by
// slot bin; pitch-level run value and whiff on velocity, break, approach angle, movement-for-slot residual and rarity (cluster
// bootstrap over pitcher-seasons); rarity x time through the order; SP against RP. Nameless output (P3brief.js formats).
// Everything below up to "run" was fixed before any number was computed (Claude's defaults).
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const csv = require('../csv');
const cache = require('./cache');

const SEED = 20261213, REPS = 1000, MINBF = 250, MINTYPE = 100, YS = [2024, 2025, 2026], MYS = [2025, 2026];
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], ALIAS = { KC: 'CU' };
const EDGES = [-90, 15, 30, 45, 60, 90], BINL = ['<15', '15-30', '30-45', '45-60', '60+']; // arm-angle bins, degrees
const BW = 4, FLOOR = 1e-4; // rarity: Gaussian KDE bandwidth (deg) over pitcher-seasons (250+ BF) weighted by batters faced, leave-one-out, within the pitcher's hand
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const OUTS = { strikeout: 1, strikeout_double_play: 2, field_out: 1, force_out: 1, grounded_into_double_play: 2, double_play: 2, triple_play: 3, sac_fly: 1, sac_bunt: 1, sac_fly_double_play: 2, sac_bunt_double_play: 2, fielders_choice_out: 1, fielders_choice: 1 };
const GATE = {
  rule: 'rarity (pitcher-season -log density of the arm angle within hand, standardized) in a pitch-level run-value model (pitcher view, per pitch, controls: type, count, location, matchup hand, speed, break, approach angle, movement-for-slot residual; pitcher-seasons with 250+ batters faced): ' +
    'the 95% cluster-bootstrap interval excludes 0 in 2025, the 2026 estimate has the same sign, and |estimate| >= 0.10 runs per 9 innings at +1 SD (2025); inconclusive only if fewer than 150 pitcher-seasons in either season',
  min_clusters: 150, min_runs9: 0.10,
};
// Pre-set variants of the gate's model (same two seasons): pooled-hand rarity; plus arm angle and its square as controls; rarity with no physics controls.
const VARIANTS = [['pooled', 'rarity from the density pooled over both hands'], ['arm_ctrl', 'arm angle and its square added as controls'], ['alone', 'no velocity, break, approach-angle or movement controls (rarity\'s total association)']];

// ---- design columns ----
const C = {}; ['const', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'].forEach((k, i) => { C[k] = i; });
let nc = 8; for (let b = 0; b < 4; b++) for (let s = 0; s < 3; s++) if (b + s) C['c' + b + s] = nc++;
['same', 'pz', 'pz2', 'apx', 'spd', 'brk', 'vaa', 'mov', 'rar', 'tto2', 'tto3', 'rt2', 'rt3', 'arm', 'arm2', 'rarp', 'rarp2'].forEach((k) => { C[k] = nc++; });
const NC = nc, ALLC = Object.keys(C);
const BASE = ['const', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS', 'same', 'pz', 'pz2', 'apx'].concat(ALLC.filter((k) => /^c\d\d$/.test(k)));
const PHYS = ['spd', 'brk', 'vaa', 'mov'];
const colsOf = (names) => names.map((k) => C[k]);

// ---- pass over the cache ----
async function gather(dir) {
  const P = {}, A = {}; // P[y:pid]: pitcher-season aggregates; A[y]: pitch arrays for the model seasons
  for (const y of MYS) A[y] = { k: [], day: [], t: [], spd: [], ext: [], arm: [], ivb: [], hb: [], vaa: [], px: [], pz: [], b: [], s: [], same: [], tto: [], rv: [], sw: [], wh: [] };
  const cols = ['game_pk', 'game_date', 'inning', 'pitcher', 'stand', 'p_throws', 'pitch_type', 'release_speed', 'release_extension', 'arm_angle', 'ivb', 'hb', 'vaa', 'plate_x', 'plate_z', 'balls', 'strikes', 'events',
    'estimated_woba_using_speedangle', 'woba_value', 'woba_denom', 'delta_run_exp', 'swing', 'whiff', 'n_thruorder_pitcher', 'pc'];
  const n = await cache.each(dir, (r) => {
    const y = +r.game_date.slice(0, 4), key = y + ':' + r.pitcher;
    const p = P[key] || (P[key] = { y, id: r.pitcher, hand: r.p_throws, pa: 0, outs: 0, pitches: 0, g: new Set(), gs: 0, arm: [0, 0], ty: {}, sw: [0, 0], pl: { same: [0, 0, 0, 0], opp: [0, 0, 0, 0] } });
    p.pitches++; p.g.add(r.game_pk);
    if (r.pc === 0 && r.inning === 1) p.gs++;
    if (Number.isFinite(r.arm_angle)) { p.arm[0] += r.arm_angle; p.arm[1]++; }
    const same = r.stand === r.p_throws ? 1 : 0;
    if (r.events && !NOT_PA.test(r.events)) {
      p.pa++; p.outs += OUTS[r.events] || 0;
      if (r.woba_denom === 1) { const xw = Number.isFinite(r.estimated_woba_using_speedangle) ? r.estimated_woba_using_speedangle : r.woba_value, c = p.pl[same ? 'same' : 'opp']; c[0]++; c[1] += xw || 0; if (/^strikeout/.test(r.events)) c[2]++; if (r.events === 'walk') c[3]++; }
    }
    const t = ALIAS[r.pitch_type] || r.pitch_type;
    if (TYPES.includes(t)) {
      const s = p.ty[t] || (p.ty[t] = new Float64Array(11)); s[0]++;
      [r.release_speed, r.release_extension, r.arm_angle, r.ivb, r.hb].forEach((v, i) => { if (Number.isFinite(v)) { s[1 + 2 * i] += v; s[2 + 2 * i]++; } });
      if ((t === 'SL' || t === 'ST') && Number.isFinite(r.hb)) { p.sw[0] -= r.hb; p.sw[1]++; }
    }
    const a = A[y]; if (!a) return;
    a.k.push(key); a.day.push(Math.floor(Date.parse(r.game_date) / 864e5)); a.t.push(t); a.spd.push(r.release_speed); a.ext.push(r.release_extension); a.arm.push(r.arm_angle); a.ivb.push(r.ivb); a.hb.push(r.hb);
    a.vaa.push(r.vaa); a.px.push(r.plate_x); a.pz.push(r.plate_z); a.b.push(r.balls); a.s.push(r.strikes); a.same.push(same); a.tto.push(Math.min(3, r.n_thruorder_pitcher || 1));
    a.rv.push(Number.isFinite(r.delta_run_exp) ? -r.delta_run_exp : NaN); a.sw.push(r.swing); a.wh.push(r.whiff);
  }, { cols });
  for (const k in P) { const p = P[k]; p.g = p.g.size; p.armm = p.arm[1] ? p.arm[0] / p.arm[1] : NaN; p.sp = p.gs >= 0.5 * p.g; p.pop = p.pa >= MINBF && Number.isFinite(p.armm); }
  return { P, A, n };
}

// ---- rarity ----
function rarity(P, y, pooled) {
  const pop = Object.keys(P).filter((k) => P[k].y === y && P[k].pop), out = {};
  const groups = pooled ? [pop] : ['R', 'L'].map((h) => pop.filter((k) => P[k].hand === h));
  for (const g of groups) for (const k of g) {
    let num = 0, den = 0;
    for (const j of g) { if (j === k) continue; const d = (P[k].armm - P[j].armm) / BW; num += P[j].pa * Math.exp(-0.5 * d * d); den += P[j].pa; }
    out[k] = -Math.log(Math.max(FLOOR, num / den / (BW * Math.sqrt(2 * Math.PI))));
  }
  const v = Object.values(out), m = S.mean(v), sd = S.sd(v);
  for (const k in out) out[k] = (out[k] - m) / sd;
  return { z: out, n: v.length, sd_raw: sd };
}

// ---- league movement model (P2's: per type, break from speed, arm angle and its square, extension, over pitcher-seasons) ----
const xOf = (q) => [q.spd, q.arm, (q.arm - 35) ** 2, q.ext];
function moveResid(P, y) {
  const rows = {}, mz = {};
  for (const k in P) if (P[k].y === y) for (const t in P[k].ty) {
    const s = P[k].ty[t]; if (s[0] < MINTYPE || s.slice(2, 11).some((x, i) => i % 2 === 0 && x < MINTYPE / 2)) continue;
    const q = { spd: s[1] / s[2], ext: s[3] / s[4], arm: s[5] / s[6], ivb: s[7] / s[8], hb: s[9] / s[10] };
    (rows[t] = rows[t] || []).push([k, q]);
  }
  for (const t in rows) {
    const R = rows[t]; if (R.length < 30) continue;
    const fv = S.olsFit(R.map((x) => x[1].ivb), R.map((x) => xOf(x[1]))), fh = S.olsFit(R.map((x) => x[1].hb), R.map((x) => xOf(x[1])));
    const mv = S.mean(R.map((x) => x[1].ivb)), mh = S.mean(R.map((x) => x[1].hb)), nrm = Math.hypot(mv, mh) || 1;
    const al = R.map((x, i) => (fv.resid[i] * mv + fh.resid[i] * mh) / nrm), m = S.mean(al), sd = S.sd(al);
    R.forEach((x, i) => { mz[x[0] + ':' + t] = (al[i] - m) / sd; });
  }
  return mz;
}

// ---- pitch-level design ----
function design(P, A, y, rz, rzp) {
  const mz = moveResid(P, y), a = A[y], N = a.k.length, keep = [];
  const stat = {}, add = (t, i, v) => { const s = (stat[t] = stat[t] || { n: 0, m: [0, 0, 0], q: [0, 0, 0] }); s.n++; [a.spd[i], v.brk, a.vaa[i]].forEach((x, j) => { s.m[j] += x; s.q[j] += x * x; }); };
  const brk = new Float64Array(N); let pzs = [0, 0, 0], pxs = [0, 0, 0];
  for (let i = 0; i < N; i++) {
    brk[i] = Math.hypot(a.ivb[i], a.hb[i]); const k = a.k[i], t = a.t[i];
    if (!TYPES.includes(t) || !rz[k] || !P[k].pop || mz[k + ':' + t] === undefined || ![a.spd[i], brk[i], a.vaa[i], a.px[i], a.pz[i]].every(Number.isFinite)) continue;
    keep.push(i); add(t, i, { brk: brk[i] }); pzs[0]++; pzs[1] += a.pz[i]; pzs[2] += a.pz[i] ** 2; pxs[1] += Math.abs(a.px[i]); pxs[2] += a.px[i] ** 2;
  }
  const n = keep.length, X = new Float32Array(n * NC), D = { n, X, rv: new Float64Array(n), wh: new Float64Array(n), sw: new Uint8Array(n), cl: new Int32Array(n), sp: new Uint8Array(n), odd: new Uint8Array(n), tto: new Uint8Array(n), keys: [] };
  const zm = (s, j) => [s.m[j] / s.n, Math.sqrt(Math.max(1e-9, s.q[j] / s.n - (s.m[j] / s.n) ** 2))];
  const pzm = pzs[1] / pzs[0], pzsd = Math.sqrt(pzs[2] / pzs[0] - pzm * pzm), cid = {};
  let allArm = [], allRar = [];
  keep.forEach((i, r) => {
    const k = a.k[i], t = a.t[i], x = (c, v) => { X[r * NC + C[c]] = v; }; x('const', 1);
    if (t !== 'FF') x(t, 1);
    if (a.b[i] + a.s[i] > 0) x('c' + a.b[i] + a.s[i], 1);
    x('same', a.same[i]); const z = (a.pz[i] - pzm) / pzsd; x('pz', z); x('pz2', z * z); x('apx', Math.abs(a.px[i]));
    const s = stat[t]; x('spd', (a.spd[i] - zm(s, 0)[0]) / zm(s, 0)[1]); x('brk', (brk[i] - zm(s, 1)[0]) / zm(s, 1)[1]); x('vaa', (a.vaa[i] - zm(s, 2)[0]) / zm(s, 2)[1]);
    x('mov', mz[k + ':' + t]); x('rar', rz[k]); x('rarp', rzp[k]); x('rarp2', rzp[k]);
    const to = a.tto[i]; if (to === 2) { x('tto2', 1); x('rt2', rz[k]); } if (to === 3) { x('tto3', 1); x('rt3', rz[k]); }
    const am = (P[k].armm - 35) / 15; x('arm', am); x('arm2', am * am);
    if (!(k in cid)) { cid[k] = D.keys.length; D.keys.push(k); }
    D.cl[r] = cid[k]; D.rv[r] = a.rv[i]; D.sw[r] = a.sw[i] === 1 ? 1 : 0; D.wh[r] = a.wh[i] === 1 ? 1 : 0; D.sp[r] = P[k].sp ? 1 : 0; D.odd[r] = a.day[i] % 2; D.tto[r] = to;
  });
  return D;
}

// ---- fitting: OLS or logistic with per-cluster sufficient statistics, cluster bootstrap (one Newton step for the logistic) ----
function chol(H, g, p) { // solve (H + tiny ridge) b = g; H is the upper triangle packed by rows
  const L = new Float64Array(p * p); let tr = 0; for (let i = 0, o = 0; i < p; i++) { for (let j = i; j < p; j++, o++) L[i * p + j] = H[o]; tr += L[i * p + i]; }
  const eps = 1e-9 * tr / p; for (let i = 0; i < p; i++) L[i * p + i] += eps;
  const U = new Float64Array(p * p); // L = U'U
  for (let i = 0; i < p; i++) for (let j = i; j < p; j++) { let s = L[i * p + j]; for (let k = 0; k < i; k++) s -= U[k * p + i] * U[k * p + j]; if (i === j) U[i * p + i] = Math.sqrt(Math.max(s, 1e-12)); else U[i * p + j] = s / U[i * p + i]; }
  const z = new Float64Array(p); for (let i = 0; i < p; i++) { let s = g[i]; for (let k = 0; k < i; k++) s -= U[k * p + i] * z[k]; z[i] = s / U[i * p + i]; }
  const b = new Float64Array(p); for (let i = p - 1; i >= 0; i--) { let s = z[i]; for (let k = i + 1; k < p; k++) s -= U[i * p + k] * b[k]; b[i] = s / U[i * p + i]; }
  return b;
}
// D: design; rows: row ids; names: columns; y: 'rv' | 'wh' (logistic on swings); track: { name: { col: weight } }
function fit(D, rows, names, y, track, rng, reps) {
  const logit = y === 'wh', cs = colsOf(names), p = cs.length, m = p * (p + 1) / 2, sz = m + p;
  rows = logit ? rows.filter((r) => D.sw[r]) : rows.filter((r) => Number.isFinite(D.rv[r]));
  const cmap = new Map(); rows.forEach((r) => { if (!cmap.has(D.cl[r])) cmap.set(D.cl[r], cmap.size); });
  const K = cmap.size, st = new Float64Array(K * sz), x = new Float64Array(p), b = new Float64Array(p), tot = new Float64Array(sz);
  const pass = (beta) => {
    st.fill(0); let mf = 0;
    for (const r of rows) {
      let eta = 0; for (let j = 0; j < p; j++) { x[j] = D.X[r * NC + cs[j]]; if (beta) eta += beta[j] * x[j]; }
      let w = 1, res = D.rv[r]; if (logit) { const pr = 1 / (1 + Math.exp(-eta)); w = Math.max(pr * (1 - pr), 1e-9); res = D.wh[r] - pr; mf += w; }
      const o = cmap.get(D.cl[r]) * sz; let q = o;
      for (let i = 0; i < p; i++) { const xi = x[i] * w; for (let j = i; j < p; j++) st[q++] += xi * x[j]; st[o + m + i] += x[i] * res; }
    }
    return mf / rows.length;
  };
  const sum = (idx) => { tot.fill(0); for (const c of idx) { const o = c * sz; for (let i = 0; i < sz; i++) tot[i] += st[o + i]; } return tot; };
  const all = Array.from({ length: K }, (v, i) => i); let mfx = NaN;
  if (logit) { for (let it = 0; it < 12; it++) { mfx = pass(it ? b : null === 0 ? null : b); const t = sum(all), d = chol(t.subarray(0, m), t.subarray(m), p); let mx = 0; for (let i = 0; i < p; i++) { b[i] += d[i]; mx = Math.max(mx, Math.abs(d[i])); } if (mx < 1e-6) break; } mfx = pass(b); }
  else { pass(null); const t = sum(all); b.set(chol(t.subarray(0, m), t.subarray(m), p)); }
  const con = (bb) => Object.fromEntries(Object.entries(track).map(([k, w]) => [k, Object.entries(w).reduce((s, [c, wt]) => s + wt * bb[cs.indexOf(C[c])], 0)]));
  const est = con(b), draws = Object.fromEntries(Object.keys(track).map((k) => [k, []]));
  for (let rep = 0; rep < reps; rep++) {
    const idx = Array.from({ length: K }, () => rng.int(K)), t = sum(idx), d = chol(t.subarray(0, m), t.subarray(m), p), bb = logit ? Float64Array.from(b, (v, i) => v + d[i]) : d, c = con(bb);
    for (const k in c) draws[k].push(c[k]);
  }
  const ci = {}; for (const k in draws) ci[k] = reps ? [S.quantile(draws[k], 0.025), S.quantile(draws[k], 0.975)] : null;
  return { est, ci, n: rows.length, K, mfx, beta: Array.from(b), cs };
}
const pitchesPer9 = (P, keys) => { let pit = 0, o = 0; for (const k of keys) { pit += P[k].pitches; o += P[k].outs; } return 27 * pit / o; };

// ---- descriptive parts ----
const binOf = (a) => EDGES.findIndex((e, i) => i < EDGES.length - 1 && a >= e && a < EDGES[i + 1]);
function slotDist(P, y) {
  const pop = Object.keys(P).filter((k) => P[k].y === y && P[k].pop), out = {};
  for (const h of ['R', 'L', 'all']) {
    const v = pop.filter((k) => h === 'all' || P[k].hand === h), a = v.map((k) => P[k].armm);
    out[h] = { n: a.length, mean: S.mean(a), sd: S.sd(a), p: S.quantiles(a, [5, 25, 50, 75, 95]), share: BINL.map((l, b) => a.filter((x) => binOf(x) === b).length / a.length), count: BINL.map((l, b) => a.filter((x) => binOf(x) === b).length) };
  }
  return out;
}
function givenSlot(P, y, rng) { // FF speed, FF ride, sweep (-hb of SL+ST): quantiles by bin, r with arm angle (pitcher-seasons, 250+ BF, 100+ pitches of the measure)
  const meas = { ff_speed: (p) => (p.ty.FF && p.ty.FF[0] >= MINTYPE ? p.ty.FF[1] / p.ty.FF[2] : NaN), ff_ride: (p) => (p.ty.FF && p.ty.FF[0] >= MINTYPE ? p.ty.FF[7] / p.ty.FF[8] : NaN), sweep: (p) => (p.sw[1] >= MINTYPE ? p.sw[0] / p.sw[1] : NaN) };
  const pop = Object.keys(P).filter((k) => P[k].y === y && P[k].pop), out = {};
  for (const m in meas) {
    const rows = pop.map((k) => [P[k].armm, meas[m](P[k])]).filter((r) => Number.isFinite(r[1]));
    const bt = S.bootstrap(rows.length, (ix) => S.corr(ix.map((i) => rows[i][0]), ix.map((i) => rows[i][1])), rng, { reps: REPS });
    out[m] = { n: rows.length, r: bt.est, ci: bt.ci, bins: BINL.map((l, b) => { const v = rows.filter((r) => binOf(r[0]) === b).map((r) => r[1]); return { bin: l, n: v.length, p: v.length >= 5 ? (() => { const q = S.quantiles(v, [10, 50, 90]); return [q[10], q[50], q[90]]; })() : null }; }) };
  }
  return out;
}
function platoon(P, y, rng) {
  const out = [], pop = Object.keys(P).filter((k) => P[k].y === y && P[k].pop);
  const stat = (ks) => { const s = { same: [0, 0, 0, 0], opp: [0, 0, 0, 0] }; for (const k of ks) for (const h of ['same', 'opp']) for (let i = 0; i < 4; i++) s[h][i] += P[k].pl[h][i]; const f = (c) => ({ n: c[0], xw: c[1] / c[0], kbb: (c[2] - c[3]) / c[0] }); const a = f(s.same), o = f(s.opp); return { same: a, opp: o, gap_xw: o.xw - a.xw, gap_kbb: a.kbb - o.kbb }; };
  BINL.forEach((l, b) => {
    const ks = pop.filter((k) => binOf(P[k].armm) === b); if (ks.length < 10) { out.push({ bin: l, pitchers: ks.length }); return; }
    const e = stat(ks), bx = S.bootstrap(ks.length, (ix) => stat(ix.map((i) => ks[i])).gap_xw, rng, { reps: REPS }), bk = S.bootstrap(ks.length, (ix) => stat(ix.map((i) => ks[i])).gap_kbb, rng, { reps: REPS });
    out.push({ bin: l, pitchers: ks.length, pa_same: e.same.n, pa_opp: e.opp.n, xw_same: e.same.xw, xw_opp: e.opp.xw, gap_xw: e.gap_xw, gap_xw_ci: bx.ci, kbb_same: e.same.kbb, kbb_opp: e.opp.kbb, gap_kbb: e.gap_kbb, gap_kbb_ci: bk.ci });
  });
  return out;
}
function parity(P, y, dir) { // my pitcher-season mean arm angle against Savant's leaderboard
  const f = path.join(dir, 'armangle_' + y + '.csv'); if (!fs.existsSync(f)) return null;
  const L = Object.fromEntries(csv.rows(f).map((r) => [r.pitcher, +r.ball_angle])), v = Object.keys(P).filter((k) => P[k].y === y && P[k].pop && Number.isFinite(L[P[k].id]));
  return { r: S.corr(v.map((k) => P[k].armm), v.map((k) => L[P[k].id])), n: v.length, mad: S.mean(v.map((k) => Math.abs(P[k].armm - L[P[k].id]))) };
}
function stability(P, rng) { // arm angle year to year, pitcher-seasons with 250+ BF in both
  const out = [];
  for (let i = 0; i + 1 < YS.length; i++) {
    const ks = Object.keys(P).filter((k) => P[k].y === YS[i] && P[k].pop && P[YS[i + 1] + ':' + P[k].id] && P[YS[i + 1] + ':' + P[k].id].pop);
    const a = ks.map((k) => P[k].armm), b = ks.map((k) => P[YS[i + 1] + ':' + P[k].id].armm), bt = S.bootstrap(a.length, (ix) => S.corr(ix.map((j) => a[j]), ix.map((j) => b[j])), rng, { reps: REPS });
    out.push({ from: YS[i], to: YS[i + 1], r: bt.est, ci: bt.ci, n: a.length });
  }
  return out;
}

// ---- run ----
async function run(o) {
  const t0 = Date.now(), B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = console.log;
  const { P, A, n } = await gather(o.cache); say('read ' + n + ' pitches');
  const R = { P, ms: 0, dist: {}, given: {}, plat: {}, parity: {}, models: {}, conv: {}, counts: {}, oddeven: {} };
  R.stab = stability(P, rng);
  for (const y of YS) { R.dist[y] = slotDist(P, y); R.parity[y] = parity(P, y, o.cache); }
  for (const y of MYS) {
    R.given[y] = givenSlot(P, y, rng); R.plat[y] = platoon(P, y, rng);
    const rz = rarity(P, y, false), rzp = rarity(P, y, true), D = design(P, A, y, rz.z, rzp.z), M = (R.models[y] = {});
    const keys = Object.keys(P).filter((k) => P[k].y === y && P[k].pop), sp = keys.filter((k) => P[k].sp), rp = keys.filter((k) => !P[k].sp);
    R.conv[y] = { all: pitchesPer9(P, keys), sp: pitchesPer9(P, sp), rp: pitchesPer9(P, rp) };
    R.counts[y] = { pitcher_seasons: keys.length, sp: sp.length, rp: rp.length, pitches: D.n, rar_sd_raw: rz.sd_raw };
    const idx = Array.from({ length: D.n }, (v, i) => i), by = { all: idx, sp: idx.filter((r) => D.sp[r]), rp: idx.filter((r) => !D.sp[r]) };
    const full = BASE.concat(PHYS, ['rar']), tr = { rar: { rar: 1 }, spd: { spd: 1 }, brk: { brk: 1 }, vaa: { vaa: 1 }, mov: { mov: 1 } };
    const tto = BASE.concat(PHYS, ['rar', 'tto2', 'tto3', 'rt2', 'rt3']), trT = { rar1: { rar: 1 }, rar2: { rar: 1, rt2: 1 }, rar3: { rar: 1, rt3: 1 }, d2: { rt2: 1 }, d3: { rt3: 1 } };
    for (const g in by) {
      M['rv_' + g] = fit(D, by[g], full, 'rv', tr, rng, REPS); M['wh_' + g] = fit(D, by[g], full, 'wh', tr, rng, REPS);
      M['rvT_' + g] = fit(D, by[g], tto, 'rv', trT, rng, REPS); M['whT_' + g] = fit(D, by[g], tto, 'wh', trT, rng, REPS);
      say(y + ' ' + g + ': rv rarity ' + (M['rv_' + g].est.rar * R.conv[y][g]).toFixed(3) + ' runs/9 per SD (n ' + M['rv_' + g].n + ')');
    }
    // pre-set variants, all pitchers, run value
    const swap = (names, a, b) => names.map((k) => (k === a ? b : k));
    M.v_pooled = fit(D, idx, swap(full, 'rar', 'rarp'), 'rv', { rar: { rarp: 1 } }, rng, REPS);
    M.v_arm = fit(D, idx, full.concat(['arm', 'arm2']), 'rv', tr, rng, REPS);
    M.v_alone = fit(D, idx, BASE.concat(['rar']), 'rv', { rar: { rar: 1 } }, rng, REPS);
    // fitted on odd days, checked on even days: out-of-sample R2 of the run-value model with and without rarity
    const odd = idx.filter((r) => D.odd[r]), even = idx.filter((r) => !D.odd[r]);
    const oos = (names) => { const f = fit(D, odd, names, 'rv', { c: { const: 1 } }, rng, 0), ev = even.filter((r) => Number.isFinite(D.rv[r])); let mu = 0; ev.forEach((r) => { mu += D.rv[r]; }); mu /= ev.length; let se = 0, st = 0;
      for (const r of ev) { let pr = 0; f.cs.forEach((c, j) => { pr += f.beta[j] * D.X[r * NC + c]; }); se += (D.rv[r] - pr) ** 2; st += (D.rv[r] - mu) ** 2; } return 1 - se / st; };
    R.oddeven[y] = { with: oos(full), without: oos(full.filter((k) => k !== 'rar')), n_even: even.length };
  }
  R.ms = Date.now() - t0;
  return require('./P3brief').write(o, R);
}
module.exports = { run, GATE, VARIANTS, BINL, MYS, YS, MINBF, SEED };
