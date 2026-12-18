'use strict';
// R2.3k1 (docs/overhaul/phase2-r23.md 6.2): Craftiness and Game Calling, measured on MLB (audit cache v2). Measuring only:
// nothing here goes into js/ or tune.js. Usage: node tools/lib/audit/r23k1/mlb.js CACHE [--json=FILE] [--years=2024,2025,2026]
// CACHE also holds the raw mlbapi_YYYY.json (positions) and frame_YYYY.csv (Savant's framing board, a check) from the release.
//
// ---- PRE-REGISTRATION (written before any number of this packet was computed; Claude's defaults unless marked) ----
// Pairs: H3's (consecutive pitches of one PA; the second pitch's type in FF SI FC SL ST CU CH FS, folds KC SV CS -> CU, FO SC -> FS;
//   the early path = the position 20 ft after the 50 ft mark from release_pos + vx0 vy0 vz0 ax ay az; distance in inches).
//   Groups: same type / different with a matched path (d <= lo) / middle / unmatched (d > hi); lo, hi = the terciles of 2025's
//   different-type pairs (H3's cut points, 5.2 and 8.7 in), used for every season.
// Outcomes of the second pitch, each against its stratum (season x type x count x attack zone) over all second pitches:
//   chase = swing on a chase or waste pitch; whiff = whiff per swing; rv = the pitcher's run value, -delta_run_exp, with every TAKE
//   valued at the mean of takes in its cell (season x count x stand x 1/3 ft of plate_x x a fifth of the zone's height), so the
//   umpire's call, framing, blocking and wild pitches on takes don't enter (they are Framing's and other jobs, not the pairing).
// (a) Per pitcher-season: D = mean residual after a matched path minus after an unmatched one (chase, whiff in points; rv in runs a
//   pitch); V = D_rv x the pitcher's matched share of his pitches x the league's pitches a team-game = the pairing's runs a team-game.
//   Split halves by game (a hash of game_pk). Floors: 60 matched and 60 unmatched pitches in each half (40 outside / 40 swings for
//   chase / whiff); 120 each in the season for year to year.
// (b) Per catcher-season (the catcher inferred: the one batter with MLB's primary position C who batted for the fielding team in
//   that game; games where 0 or 2+ did are dropped, and their share reported): the same D and V on residuals with the pitcher-season's
//   own mean residual in that group (same half) taken out, so a catcher is read against the same pitchers with other catchers. And
//   the called-pitch mix: y = rv (takes cell-valued as above) per pitch, fit y = count + pitcher-season + catcher-season by
//   alternating projections (25 sweeps), the catcher's effect in runs per 100 pitches. Floor: 1,500 pitches a half (3,000 a season).
// Stability: r between halves (Spearman-Brown SB = 2r/(1+r)), year to year r (2024->25, 2025->26 pooled), true SD = sqrt(cov of the
//   halves) (the noise is independent between halves), 95% intervals by a bootstrap over units (500). Stable = SB's interval and the
//   year-to-year r's interval both exclude 0. A stable measure is sized as true SD per team-game x 10 / 12.2 (spec: 1 SD = 12.2
//   points, "per +10" = a whole staff +10); noise gives the floor (spec 6.4: 0.05 per +10). A stable size under 0.05 also gives 0.05.
const fs = require('fs');
const path = require('path');
const cache = require('../cache');

const TY = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], TI = Object.fromEntries(TY.map((t, i) => [t, i])), FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS' };
const ZN = { heart: 0, shadowIn: 1, shadowOut: 2, chase: 3, waste: 4 };
const COLS = ['game_pk', 'at_bat_number', 'pitch_number', 'inning_topbot', 'batter', 'pitcher', 'stand', 'balls', 'strikes', 'pitch_type',
  'release_pos_x', 'release_pos_z', 'vx0', 'vy0', 'vz0', 'ax', 'ay', 'az', 'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'zone', 'swing', 'whiff', 'delta_run_exp', 'description'];
const REPS = 500, SEED = 20261218;
const F = { half: 60, halfOut: 40, halfSw: 40, season: 120, cHalf: 1500, cSeason: 3000 };

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
function rng(seed) { let s = seed >>> 0; return { int: (n) => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return Math.floor((((t ^ (t >>> 14)) >>> 0) / 4294967296) * n); } }; }
const hashHalf = (pk) => (Math.imul(pk, 2654435761) >>> 16) & 1;
const sig = (x) => (Number.isFinite(x) ? Number(x.toPrecision(4)) : null);

function path20(r) {
  if ([r.vy0, r.ay, r.vx0, r.vz0, r.ax, r.az, r.release_pos_x, r.release_pos_z].some((v) => v === null)) return null;
  const disc = r.vy0 * r.vy0 - 40 * r.ay; if (disc < 0 || r.ay === 0) return null; const t = (-r.vy0 - Math.sqrt(disc)) / r.ay;
  return [r.release_pos_x + r.vx0 * t + 0.5 * r.ax * t * t, r.release_pos_z + r.vz0 * t + 0.5 * r.az * t * t];
}

function catchersOf(dir, year) {
  const f = path.join(dir, 'mlbapi_' + year + '.json');
  const j = JSON.parse(fs.readFileSync(f, 'utf8'));
  return new Set(j.people.filter((p) => p.primaryPosition && p.primaryPosition.code === '2').map((p) => p.id));
}

async function gather(dir, year, C) {
  const cap = 800000, A = { n: 0, g: new Int32Array(cap), fs: new Int8Array(cap), pit: new Int32Array(cap), cc: new Int8Array(cap), t: new Int8Array(cap), z: new Int8Array(cap),
    sw: new Int8Array(cap), wh: new Int8Array(cap), rv: new Float32Array(cap).fill(NaN), cell: new Int32Array(cap), take: new Int8Array(cap), grp: new Int8Array(cap).fill(-1), d: new Float32Array(cap), hf: new Int8Array(cap),
    px: new Float32Array(cap).fill(NaN), pz: new Float32Array(cap).fill(NaN), prev: new Int32Array(cap).fill(-1) };
  const games = new Map(), cBat = new Map(); // game*2 + batting side (0 away = Top, 1 home = Bot) -> Set of primary-C batters
  let curKey = -1, pv = null, pk = [];
  await cache.each(dir, (r) => {
    let g = games.get(r.game_pk); if (g === undefined) { g = games.size; games.set(r.game_pk, g); pk[g] = r.game_pk; }
    const bs = r.inning_topbot === 'Bot' ? 1 : 0;
    if (C.has(r.batter)) { const k = g * 2 + bs; let s = cBat.get(k); if (!s) { s = new Set(); cBat.set(k, s); } s.add(r.batter); }
    const key = g * 1000 + r.at_bat_number; if (key !== curKey) { curKey = key; pv = null; }
    const ti = TI[r.pitch_type] !== undefined ? TI[r.pitch_type] : TI[FOLD[r.pitch_type]], p = path20(r), zi = ZN[r.zone];
    if (A.n >= cap) return;
    const i = A.n++;
    A.g[i] = g; A.fs[i] = 1 - bs; A.pit[i] = r.pitcher; A.cc[i] = r.balls * 3 + r.strikes; A.t[i] = ti === undefined ? -1 : ti; A.z[i] = zi === undefined ? -1 : zi;
    A.sw[i] = r.swing === 1 ? 1 : 0; A.wh[i] = r.whiff === 1 ? 1 : 0; A.rv[i] = r.delta_run_exp === null ? NaN : -r.delta_run_exp; A.take[i] = r.swing === 1 ? 0 : 1; A.hf[i] = hashHalf(r.game_pk);
    if (r.plate_x !== null && r.plate_z !== null && r.sz_top !== null && r.sz_bot !== null && r.sz_top > r.sz_bot) {
      const xb = Math.max(0, Math.min(11, Math.floor((r.plate_x + 2) * 3))), zn = (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot), zb = Math.max(0, Math.min(14, Math.floor((zn + 1) / 0.2)));
      A.cell[i] = (((A.cc[i] * 2 + (r.stand === 'L' ? 1 : 0)) * 12 + xb) * 15 + zb);
    } else A.cell[i] = -1;
    if (pv && pv.num + 1 === r.pitch_number && pv.t >= 0 && pv.p && p && ti !== undefined && zi !== undefined) {
      A.d[i] = 12 * Math.hypot(p[0] - pv.p[0], p[1] - pv.p[1]); A.grp[i] = ti === pv.t ? 0 : 9; A.prev[i] = i - 1; // 9: different, cut later
    }
    if (p && ti !== undefined) { A.px[i] = p[0]; A.pz[i] = p[1]; }
    pv = { num: r.pitch_number, t: ti === undefined ? -1 : ti, p };
  }, { years: [year], cols: COLS });
  // the catcher of each pitch: the fielding side's one primary-C batter in that game
  const cat = new Int32Array(A.n); let kept = 0;
  for (let i = 0; i < A.n; i++) { const s = cBat.get(A.g[i] * 2 + A.fs[i]); cat[i] = s && s.size === 1 ? s.values().next().value : 0; if (cat[i]) kept++; }
  A.cat = cat;
  return { A, ngames: games.size, keptShare: kept / A.n };
}

// residuals of the second pitches against their strata; takes valued at their cell's mean
function residuals(A, cuts) {
  const N = A.n, cellS = new Map();
  for (let i = 0; i < N; i++) if (A.take[i] && A.cell[i] >= 0 && Number.isFinite(A.rv[i])) { const c = cellS.get(A.cell[i]) || [0, 0]; c[0] += A.rv[i]; c[1]++; cellS.set(A.cell[i], c); }
  const rvA = new Float32Array(N).fill(NaN);
  for (let i = 0; i < N; i++) { if (A.take[i]) { const c = A.cell[i] >= 0 ? cellS.get(A.cell[i]) : null; rvA[i] = c && c[1] >= 20 ? c[0] / c[1] : NaN; } else rvA[i] = A.rv[i]; }
  for (let i = 0; i < N; i++) if (A.grp[i] === 9) A.grp[i] = A.d[i] <= cuts[0] ? 1 : A.d[i] > cuts[1] ? 3 : 2;
  const st = (i) => (A.t[i] * 12 + A.cc[i]) * 5 + A.z[i], S = new Float64Array(8 * 12 * 5 * 6);
  for (let i = 0; i < N; i++) if (A.grp[i] >= 0) { const o = st(i) * 6; if (Number.isFinite(rvA[i])) { S[o] += rvA[i]; S[o + 1]++; } if (A.z[i] >= 3) { S[o + 2] += A.sw[i]; S[o + 3]++; } if (A.sw[i]) { S[o + 4] += A.wh[i]; S[o + 5]++; } }
  const R = { rv: new Float32Array(N).fill(NaN), ch: new Float32Array(N).fill(NaN), wh: new Float32Array(N).fill(NaN) };
  for (let i = 0; i < N; i++) if (A.grp[i] >= 0) {
    const o = st(i) * 6;
    if (Number.isFinite(rvA[i]) && S[o + 1] >= 30) R.rv[i] = rvA[i] - S[o] / S[o + 1];
    if (A.z[i] >= 3 && S[o + 3] >= 30) R.ch[i] = A.sw[i] - S[o + 2] / S[o + 3];
    if (A.sw[i] && S[o + 5] >= 30) R.wh[i] = A.wh[i] - S[o + 4] / S[o + 5];
  }
  return { rvA, R };
}

// per unit and half (0, 1, 2 = all): for groups matched (1) and unmatched (3): n, sum rv resid; outside n, chase resid; swings n, whiff resid; plus all pitches and matched
function pairStats(A, R, unitOf, adj) {
  const U = new Map();
  const get = (u) => { let x = U.get(u); if (!x) { x = new Float64Array(3 * 14); U.set(u, x); } return x; };
  for (let i = 0; i < A.n; i++) {
    const u = unitOf(i); if (!u) continue; const x = get(u);
    for (const h of [A.hf[i], 2]) {
      const o = h * 14; x[o + 12]++;
      const g = A.grp[i]; if (g === 1) x[o + 13]++;
      if (g !== 1 && g !== 3) continue; const b = o + (g === 1 ? 0 : 6);
      const a = adj ? adj(i, g, h) : [0, 0, 0];
      if (Number.isFinite(R.rv[i])) { x[b]++; x[b + 1] += R.rv[i] - a[0]; }
      if (Number.isFinite(R.ch[i])) { x[b + 2]++; x[b + 3] += R.ch[i] - a[1]; }
      if (Number.isFinite(R.wh[i])) { x[b + 4]++; x[b + 5] += R.wh[i] - a[2]; }
    }
  }
  return U;
}
// D and V for one unit-half, or null under the floors
function dv(x, h, ppg, season) {
  const o = h * 14, fl = season ? F.season : F.half, flO = season ? 2 * F.halfOut : F.halfOut, flS = season ? 2 * F.halfSw : F.halfSw;
  const m = (b, k) => x[o + b + k + 1] / x[o + b + k];
  const r = { };
  if (x[o] >= fl && x[o + 6] >= fl) { r.rv = m(0, 0) - m(6, 0); r.V = r.rv * (x[o + 13] / x[o + 12]) * ppg; }
  if (x[o + 2] >= flO && x[o + 8] >= flO) r.ch = 100 * (m(0, 2) - m(6, 2));
  if (x[o + 4] >= flS && x[o + 10] >= flS) r.wh = 100 * (m(0, 4) - m(6, 4));
  if (x[o + 12] >= (season ? 600 : 300)) r.share = x[o + 13] / x[o + 12];
  return r;
}

function corr(P) { const n = P.length; if (n < 5) return null; let ma = 0, mb = 0; for (const [a, b] of P) { ma += a; mb += b; } ma /= n; mb /= n; let sab = 0, saa = 0, sbb = 0; for (const [a, b] of P) { sab += (a - ma) * (b - mb); saa += (a - ma) ** 2; sbb += (b - mb) ** 2; } return { r: sab / Math.sqrt(saa * sbb), cov: sab / (n - 1), sdA: Math.sqrt(saa / (n - 1)), n }; }
function stab(P, rg) {
  const c = corr(P); if (!c) return null;
  const rs = [], cs = []; for (let k = 0; k < REPS; k++) { const B = []; for (let j = 0; j < P.length; j++) B.push(P[rg.int(P.length)]); const b = corr(B); if (b) { rs.push(b.r); cs.push(b.cov); } }
  const q = (a, p) => { a.sort((x, y) => x - y); return a[Math.floor(p * (a.length - 1))]; };
  const sb = (r) => 2 * r / (1 + r);
  return { n: c.n, r: sig(c.r), r_ci: [sig(q(rs, 0.025)), sig(q(rs, 0.975))], sb: sig(sb(c.r)), sb_ci: [sig(sb(q(rs, 0.025))), sig(sb(q(rs, 0.975)))], obs_sd: sig(c.sdA),
    true_sd: sig(Math.sqrt(Math.max(0, c.cov))), true_sd_ci: [sig(Math.sqrt(Math.max(0, q(cs, 0.025)))), sig(Math.sqrt(Math.max(0, q(cs, 0.975))))] };
}

// The pairing CHOICE (added after the first look, Claude's default, said so in the report): a pair's matched indicator against the
// same second pitch after a random pitch of the same pitcher-season (4 draws): excess = observed matched share - the shuffled one, so
// the arsenal's shape (how alike his pitches' early paths are) is taken out and what is left is the sequencing. Per pair e = obs - mean(draws).
function choice(A, cuts, rg) {
  const pool = new Map();
  for (let i = 0; i < A.n; i++) if (A.t[i] >= 0 && Number.isFinite(A.px[i])) { let a = pool.get(A.pit[i]); if (!a) { a = []; pool.set(A.pit[i], a); } a.push(i); }
  const e = new Float32Array(A.n).fill(NaN);
  for (let i = 0; i < A.n; i++) if (A.grp[i] >= 0) {
    const a = pool.get(A.pit[i]); if (!a || a.length < 50) continue; let m = 0;
    for (let k = 0; k < 4; k++) { const j = a[rg.int(a.length)]; if (A.t[j] !== A.t[i] && 12 * Math.hypot(A.px[i] - A.px[j], A.pz[i] - A.pz[j]) <= cuts[0]) m++; }
    e[i] = (A.grp[i] === 1 ? 1 : 0) - m / 4;
  }
  return e;
}
function choiceStats(A, e, unitOf, adj) {
  const U = new Map();
  for (let i = 0; i < A.n; i++) { if (!Number.isFinite(e[i])) continue; const u = unitOf(i); if (!u) continue; let x = U.get(u); if (!x) { x = new Float64Array(6); U.set(u, x); }
    for (const h of [A.hf[i], 2]) { x[h * 2]++; x[h * 2 + 1] += e[i] - (adj ? adj(i, h) : 0); } }
  const M = new Map(); for (const [u, x] of U) { const f = (h, fl) => (x[h * 2] >= fl ? 100 * x[h * 2 + 1] / x[h * 2] : undefined); M.set(u, { h0: { ex: f(0, 300) }, h1: { ex: f(1, 300) }, all: { ex: f(2, 600) }, x }); }
  return M;
}

// two-way fixed effects: y = count + pitcher + catcher (alternating projections); returns the catcher effects and their n
function catcherFE(A, rvA, keep) {
  const idx = []; for (let i = 0; i < A.n; i++) if (A.cat[i] && Number.isFinite(rvA[i]) && keep(i)) idx.push(i);
  const pe = new Map(), ce = new Map(), cnt = new Float64Array(12);
  for (const i of idx) { pe.set(A.pit[i], 0); ce.set(A.cat[i], 0); }
  const mean = (key, eff, val) => { const s = new Map(); for (const i of idx) { const k = key(i); const a = s.get(k) || [0, 0]; a[0] += val(i); a[1]++; s.set(k, a); } for (const [k, a] of s) eff.set(k, a[0] / a[1]); return s; };
  let nC = null;
  for (let it = 0; it < 25; it++) {
    const cm = new Map(); mean((i) => A.cc[i], cm, (i) => rvA[i] - pe.get(A.pit[i]) - ce.get(A.cat[i])); for (const [k, v] of cm) cnt[k] = v;
    mean((i) => A.pit[i], pe, (i) => rvA[i] - cnt[A.cc[i]] - ce.get(A.cat[i]));
    nC = mean((i) => A.cat[i], ce, (i) => rvA[i] - cnt[A.cc[i]] - pe.get(A.pit[i]));
  }
  const out = new Map(); for (const [k, a] of nC) out.set(k, { eff: 100 * ce.get(k), n: a[1] });
  return out;
}

async function main() {
  const dir = process.argv[2]; if (!dir) throw new Error('usage: mlb.js CACHE [--json=FILE]');
  const years = arg('years', '2024,2025,2026').split(',').map(Number), out = arg('json', null), rg = rng(SEED), t0 = Date.now();
  const say = (s) => console.log(s);
  const res = { built: new Date().toISOString().slice(0, 10), manifest: cache.manifestHash(dir), floors: F, seasons: {} };
  let cuts = null; const Ps = {}, Cs = {}, CF = {}, PX = {}, CX = {};
  // H3's cuts from 2025 first
  const order = years.includes(2025) ? [2025].concat(years.filter((y) => y !== 2025)) : years;
  for (const y of order) {
    const C = catchersOf(dir, y); for (const yy of years) if (yy !== y && fs.existsSync(path.join(dir, 'mlbapi_' + yy + '.json'))) for (const id of catchersOf(dir, yy)) C.add(id);
    const { A, ngames, keptShare } = await gather(dir, y, C);
    if (!cuts) { const d = []; for (let i = 0; i < A.n; i++) if (A.grp[i] === 9) d.push(A.d[i]); d.sort((a, b) => a - b); cuts = [d[Math.floor(d.length / 3)], d[Math.floor(2 * d.length / 3)]]; res.cuts = cuts.map(sig); }
    const { rvA, R } = residuals(A, cuts), ppg = A.n / (ngames * 2);
    // sign check: a called strike is good for the pitcher
    let cs = 0, csn = 0; void cs;
    const S = { pitches: A.n, games: ngames, ppg: sig(ppg), catcher_kept_share: sig(keptShare), groups: {} };
    for (const g of [0, 1, 2, 3]) { let n = 0, rv = 0, rn = 0, ch = 0, cn = 0, wh = 0, wn = 0; for (let i = 0; i < A.n; i++) if (A.grp[i] === g) { n++; if (Number.isFinite(R.rv[i])) { rv += R.rv[i]; rn++; } if (Number.isFinite(R.ch[i])) { ch += R.ch[i]; cn++; } if (Number.isFinite(R.wh[i])) { wh += R.wh[i]; wn++; } }
      S.groups[['same', 'matched', 'middle', 'unmatched'][g]] = { n, rv_per100: sig(100 * rv / rn), chase_pts: sig(100 * ch / cn), whiff_pts: sig(100 * wh / wn) }; }
    void csn;
    // (a) pitchers
    // the pairing choice, pitchers then catchers (the pitcher-season-half's own mean excess taken out)
    const ex = choice(A, cuts, rg);
    PX[y] = choiceStats(A, ex, (i) => A.pit[i]);
    CX[y] = choiceStats(A, ex, (i) => A.cat[i], (i, h) => { const x = PX[y].get(A.pit[i]).x; return x[h * 2] ? x[h * 2 + 1] / x[h * 2] : 0; });
    { let n = 0, nm = 0, sm = 0, so = 0, no = 0, np = 0; for (let i = 0; i < A.n; i++) if (A.grp[i] >= 0) { np++; if (Number.isFinite(R.rv[i])) { if (A.grp[i] === 1) { sm += R.rv[i]; nm++; } else { so += R.rv[i]; no++; } } if (Number.isFinite(ex[i])) { n++; } }
      S.choice = { pairs_per_pitch: sig(np / A.n), matched_minus_rest_rv_per100: sig(100 * (sm / nm - so / no)), pairs_with_draws: n };
      let s2 = 0, c2 = 0; for (let i = 0; i < A.n; i++) if (Number.isFinite(ex[i])) { s2 += ex[i]; c2++; } S.choice.league_excess_pts = sig(100 * s2 / c2); }
    const PU = pairStats(A, R, (i) => A.pit[i]);
    Ps[y] = new Map(); for (const [u, x] of PU) Ps[y].set(u, { h0: dv(x, 0, ppg), h1: dv(x, 1, ppg), all: dv(x, 2, ppg, true) });
    // pitcher-season group means per half for the catchers' adjustment
    const pm = new Map(); for (const [u, x] of PU) pm.set(u, x);
    const adj = (i, g, h) => { const x = pm.get(A.pit[i]), o = h * 14 + (g === 1 ? 0 : 6); return [x[o] ? x[o + 1] / x[o] : 0, x[o + 2] ? x[o + 3] / x[o + 2] : 0, x[o + 4] ? x[o + 5] / x[o + 4] : 0]; };
    const CU = pairStats(A, R, (i) => A.cat[i], adj);
    Cs[y] = new Map(); for (const [u, x] of CU) Cs[y].set(u, { h0: dv(x, 0, ppg), h1: dv(x, 1, ppg), all: dv(x, 2, ppg, true) });
    // (b) the called-pitch mix
    const fe0 = catcherFE(A, rvA, (i) => A.hf[i] === 0), fe1 = catcherFE(A, rvA, (i) => A.hf[i] === 1), feA = catcherFE(A, rvA, () => true);
    CF[y] = { fe0, fe1, feA, ppg };
    // framing board check: our takes per catcher against Savant's called pitches
    try {
      const lines = fs.readFileSync(path.join(dir, 'frame_' + y + '.csv'), 'utf8').replace(/^\uFEFF/, '').split('\n').slice(1).filter(Boolean);
      const sav = new Map(lines.map((l) => { const m = l.match(/^(\d+),"[^"]*",(\d+)/); return m ? [Number(m[1]), Number(m[2])] : null; }).filter(Boolean));
      const ours = new Map(); for (let i = 0; i < A.n; i++) if (A.cat[i] && A.take[i]) ours.set(A.cat[i], (ours.get(A.cat[i]) || 0) + 1);
      const P = []; for (const [id, n] of sav) if (ours.has(id)) P.push([n, ours.get(id)]);
      const c = corr(P); S.frame_check = { catchers: P.length, of_savant: sav.size, r_takes_vs_savant_called: c ? sig(c.r) : null, ratio: sig(P.reduce((t, p) => t + p[1], 0) / P.reduce((t, p) => t + p[0], 0)) };
    } catch (e) { S.frame_check = 'no frame file'; }
    res.seasons[y] = S;
    say(y + ': ' + A.n + ' pitches, ' + ngames + ' games, catcher kept ' + (100 * keptShare).toFixed(1) + ' %, ' + Math.round((Date.now() - t0) / 1000) + ' s');
  }
  // stability tables
  const stat = (M, key) => {
    const half = [], y2y = [];
    for (const y of years) for (const [, v] of M[y]) if (Number.isFinite(v.h0[key]) && Number.isFinite(v.h1[key])) half.push([v.h0[key], v.h1[key]]);
    for (const y of years) if (M[y + 1]) for (const [u, v] of M[y]) { const w = M[y + 1].get(u); if (w && Number.isFinite(v.all[key]) && Number.isFinite(w.all[key])) y2y.push([v.all[key], w.all[key]]); }
    return { split_half: stab(half, rg), year_to_year: stab(y2y, rg) };
  };
  const per10 = 10 / 12.2;
  res.pitcher = {}; res.catcher_pairing = {};
  for (const k of ['ch', 'wh', 'rv', 'V', 'share']) { res.pitcher[k] = stat(Ps, k); res.catcher_pairing[k] = stat(Cs, k); }
  // catcher called-pitch mix (runs per 100 pitches)
  const half = [], y2y = []; let ppgM = 0;
  for (const y of years) { const { fe0, fe1, ppg } = CF[y]; ppgM += ppg / years.length; for (const [u, a] of fe0) { const b = fe1.get(u); if (b && a.n >= F.cHalf && b.n >= F.cHalf) half.push([a.eff, b.eff]); } }
  for (const y of years) if (CF[y + 1]) for (const [u, a] of CF[y].feA) { const b = CF[y + 1].feA.get(u); if (b && a.n >= F.cSeason && b.n >= F.cSeason) y2y.push([a.eff, b.eff]); }
  res.catcher_calling = { split_half: stab(half, rg), year_to_year: stab(y2y, rg), unit: 'runs per 100 pitches (count and pitcher-season taken out; takes cell-valued)' };
  // sizes
  const verdict = (s, toTeamGame) => {
    if (!s.split_half || !s.year_to_year) return { stable: false, why: 'too few units' };
    const stable = s.split_half.sb_ci[0] > 0 && s.year_to_year.r_ci[0] > 0;
    const size = s.split_half.true_sd * toTeamGame * per10, sizeY = Math.sqrt(Math.max(0, s.year_to_year.r)) * s.year_to_year.obs_sd * toTeamGame * per10;
    return { stable, per10_split: sig(size), per10_y2y: sig(sizeY), use: stable ? sig(Math.max(0.05, size)) : 0.05, rule: stable ? 'stable: the true SD, at least the floor' : 'noise: the floor (spec 6.4)' };
  };
  res.pitcher.choice_excess = stat(PX, 'ex'); res.catcher_pairing.choice_excess = stat(CX, 'ex');
  const conv = years.reduce((t, y) => t + res.seasons[y].choice.matched_minus_rest_rv_per100 / 100 * res.seasons[y].ppg * res.seasons[y].choice.pairs_per_pitch / 100, 0) / years.length; // runs a team-game per point of excess
  res.choice_conv_runs_per_point = sig(conv);
  res.sizes = { craftiness_choice: verdict(res.pitcher.choice_excess, conv), game_calling_choice: verdict(res.catcher_pairing.choice_excess, conv), craftiness_pairing_V: verdict(res.pitcher.V, 1), game_calling_pairing_V: verdict(res.catcher_pairing.V, 1), game_calling_mix: verdict(res.catcher_calling, ppgM / 100) };
  res.runtime_s = Math.round((Date.now() - t0) / 1000);
  if (out) fs.writeFileSync(out, JSON.stringify(res, null, 1));
  console.log(JSON.stringify({ cuts: res.cuts, seasons: res.seasons, sizes: res.sizes }, null, 1));
  const line = (name, s) => { const a = s.split_half, b = s.year_to_year; console.log('  ' + name.padEnd(30) + (a ? 'half r ' + a.r + ' [' + a.r_ci + '] SB ' + a.sb + ' trueSD ' + a.true_sd + ' [' + a.true_sd_ci + '] obsSD ' + a.obs_sd + ' n ' + a.n : '-') + ' | ' + (b ? 'y2y r ' + b.r + ' [' + b.r_ci + '] n ' + b.n : '-')); };
  for (const k of ['ch', 'wh', 'rv', 'V', 'share']) line('pitcher ' + k, res.pitcher[k]);
  for (const k of ['ch', 'wh', 'rv', 'V', 'share']) line('catcher pairing ' + k, res.catcher_pairing[k]);
  line('catcher called-pitch mix', res.catcher_calling);
  line('pitcher choice excess (pts)', res.pitcher.choice_excess); line('catcher choice excess (pts)', res.catcher_pairing.choice_excess);
  console.log('runs a team-game per point of excess (descriptive matched lift): ' + res.choice_conv_runs_per_point + '; sizes ' + JSON.stringify(res.sizes));
}

// R2.3v reuses the early path, the pairs' strata and the stability helpers (Claude's default: exported; run as before from the shell).
module.exports = { TY, TI, FOLD, ZN, path20, residuals, corr, stab, rng, hashHalf, sig };
if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
