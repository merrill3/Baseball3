// Packet P1: the pitcher census (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4).
// node tools/audit.js run P1 --cache=CACHE [--engine=ECACHE]   (B1's `run tables` is not needed: P1 streams the cache itself,
// because the pitcher measures need columns tables.js does not sum: extension, arm angle, spin, break, approach angles).
// Reads CACHE (and the lb leaderboards pit_, armangle_ in CACHE, to check definitions); writes tools/lib/audit/out/P1.json and
// docs/overhaul/briefs/P1.md. Nameless: distributions, correlations and counts only. Claude's defaults are in the brief.
'use strict';
const path = require('path');
const fs = require('fs');
const S = require('../stats');
const csv = require('../csv');
const T = require('./tables');
const cache = require('./cache');

const SEED = 20261211, REPS = 1000, nan = NaN;
const FBS = ['FF', 'SI', 'FC'], TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], NB = 8; // pitch-count bins of 15 (the last is 106+)
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const COLS = ['game_pk', 'game_date', 'inning', 'pc', 'pitcher', 'p_throws', 'balls', 'strikes', 'pitch_type', 'release_speed', 'release_extension',
  'release_pos_x', 'release_pos_z', 'arm_angle', 'release_spin_rate', 'ivb', 'hb', 'vaa', 'haa', 'zone', 'description', 'events', 'bb_type',
  'launch_speed', 'estimated_woba_using_speedangle', 'swing', 'whiff', 'inplay', 'bunt', 'plate_x', 'plate_z', 'sz_top', 'sz_bot'];
const add = (a, k, v) => { a[k] = (a[k] || 0) + (v === undefined ? 1 : v); };
const mn = (a, k, v) => { if (Number.isFinite(v)) { add(a, k + 'N'); add(a, k + 'S', v); } };

// One pitch into an accumulator (the pitcher's sums; every key is a count or a sum, types under a.t).
function addP(a, r) {
  add(a, 'pit'); const ev = r.events;
  if (ev && !NOT_PA.test(ev)) { add(a, 'pa'); if (ev === 'walk' || ev === 'intent_walk') add(a, 'bb'); else if (/^strikeout/.test(ev)) add(a, 'k'); }
  const t = r.pitch_type, z = r.zone, inz = z === 'heart' || z === 'shadowIn', off = T.OFF.has(t), fb = T.FB.has(t), R = r.p_throws === 'R';
  const q = t ? (a.t[t] = a.t[t] || {}) : null;
  if (q) {
    add(q, 'n'); mn(q, 'spd', r.release_speed); mn(q, 'spin', r.release_spin_rate); mn(q, 'ivb', r.ivb); mn(q, 'hb', r.hb); mn(q, 'vaa', r.vaa);
    mn(q, 'haa', r.haa === null ? nan : R ? r.haa : -r.haa); mn(q, 'ext', r.release_extension); mn(q, 'rx', r.release_pos_x === null ? nan : R ? -r.release_pos_x : r.release_pos_x); mn(q, 'rz', r.release_pos_z); mn(q, 'arm', r.arm_angle);
    if (z) { add(q, 'zN'); if (inz) add(q, 'zIn'); }
  }
  if (Number.isFinite(r.balls)) { const c = r.balls * 3 + r.strikes; add(a, 'c' + c); if (fb) add(a, 'f' + c); }
  if (z) { add(a, 'zN'); add(a, 'z_' + z); if (inz) add(a, 'zIn'); else { add(a, 'oP'); if (off) add(a, 'ooP'); else if (fb) add(a, 'ofP'); } }
  if (Number.isFinite(r.plate_x) && Number.isFinite(r.plate_z) && r.sz_top) { // meatball: a box 0.4 of the plate's half-width and 0.4 of the zone's half-height around its middle
    add(a, 'mN'); if (Math.abs(r.plate_x) <= 0.4 * 17 / 24 && Math.abs(r.plate_z - (r.sz_top + r.sz_bot) / 2) <= 0.4 * (r.sz_top - r.sz_bot) / 2) add(a, 'meat');
  }
  if (r.description === 'called_strike') add(a, 'cs');
  if (r.swing === 1 && !r.bunt) {
    add(a, 'sw'); if (r.whiff === 1) add(a, 'wh');
    if (q) { add(q, 'sw'); if (r.whiff === 1) add(q, 'wh'); }
    if (z && !inz) { add(a, 'oSw'); if (off) add(a, 'ooSw'); else if (fb) add(a, 'ofSw'); }
    if (fb) { add(a, 'fbSw'); if (r.whiff === 1) add(a, 'fbWh'); }
  }
  if (r.inplay === 1) {
    mn(a, 'ev', r.launch_speed); mn(a, 'xw', r.estimated_woba_using_speedangle);
    if (r.bb_type) { add(a, 'bbN'); if (r.bb_type === 'ground_ball') add(a, 'gb'); }
  }
}
const fresh = () => ({ t: {} });

// Streams the cache; returns season -> pitcher -> { all, h: [odd, even games], g: games, starts: [ [NB x 4 numbers] ... ] }.
async function gather(dir, say) {
  const games = {};
  await cache.each(dir, (r) => { const k = r.game_date.slice(0, 4) + ':' + r.pitcher; (games[k] = games[k] || {})[r.game_pk] = r.game_date; }, { cols: ['game_pk', 'game_date', 'pitcher'] });
  const half = {};
  for (const k in games) {
    const pks = Object.keys(games[k]).sort((a, b) => (games[k][a] < games[k][b] ? -1 : games[k][a] > games[k][b] ? 1 : a - b));
    half[k] = {}; pks.forEach((pk, i) => { half[k][pk] = i % 2; });
  }
  say('pass 1: ' + Object.keys(games).length + ' pitcher-seasons');
  const out = {}, cur = {}; // cur: "season:pitcher:game" -> the start's bins
  const n = await cache.each(dir, (r) => {
    const y = r.game_date.slice(0, 4), k = y + ':' + r.pitcher, s = (out[y] = out[y] || {});
    const e = (s[r.pitcher] = s[r.pitcher] || { all: fresh(), h: [fresh(), fresh()], g: Object.keys(games[k]).length, starts: [] });
    addP(e.all, r); addP(e.h[half[k][r.game_pk]], r);
    const gk = k + ':' + r.game_pk;
    if (r.pc === 0 && r.inning === 1) { add(e.all, 'gs'); cur[gk] = Array.from({ length: NB }, () => [0, 0, 0, 0]); e.starts.push(cur[gk]); }
    const b = cur[gk]; if (b) {
      const c = b[Math.min(NB - 1, Math.floor(r.pc / 15))]; c[0]++;
      if (T.FB.has(r.pitch_type)) { c[1]++; if (Number.isFinite(r.release_speed)) { c[2] += r.release_speed; c[3]++; } }
    }
  }, { cols: COLS });
  say('pass 2: ' + n + ' pitches');
  return out;
}

const pct = (a, b, min) => ((b || 0) >= (min || 1) ? 100 * (a || 0) / b : nan);
const TY = (a, ts, k) => ts.reduce((s, t) => s + ((a.t[t] || {})[k] || 0), 0);
const tm = (a, ts, k, min) => { const n = TY(a, ts, k + 'N'); return n >= min ? TY(a, ts, k + 'S') / n : nan; };
const mean = (a, k, min) => ((a[k + 'N'] || 0) >= min ? a[k + 'S'] / a[k + 'N'] : nan);
const allT = (a) => Object.keys(a.t);
// Session 11's off-speed whiff: each non-fastball type's whiff % (types with 25+ pitches), weighted by its pitches; more than 200 such pitches.
function offW(a, c) {
  let w = 0, u = 0;
  for (const t of allT(a)) { const q = a.t[t]; if (FBS.includes(t) || q.n < 100 * c.m || !q.sw) continue; w += 100 * q.wh / q.sw * q.n; u += q.n; }
  return u > 200 * c.m ? w / u : nan;
}
// [id, definition, unit, rating, value(acc, ctx), residual predictors]. ctx.m is 1 for a season, 0.5 for a half (minimum samples).
const M = [
  ['fb_velo', 'mean release speed of fastballs (FF, SI, FC); Session 11 "fastball speed"', 'mph', 'Velocity', (a, c) => tm(a, FBS, 'spd', 100 * c.m), ['off_whiff', 'bb']],
  ['ff_velo', 'mean release speed of four-seamers', 'mph', 'Velocity', (a, c) => tm(a, ['FF'], 'spd', 100 * c.m), ['arm_angle', 'extension']],
  ['extension', 'mean release extension of fastballs', 'ft', 'Extension', (a, c) => tm(a, FBS, 'ext', 100 * c.m), ['arm_angle', 'fb_velo']],
  ['arm_angle', 'mean arm angle, every pitch', 'deg', 'Arm Slot', (a, c) => tm(a, allT(a), 'arm', 150 * c.m), ['fb_velo']],
  ['release_z', 'mean release height of fastballs', 'ft', 'Arm Slot', (a, c) => tm(a, FBS, 'rz', 100 * c.m), ['arm_angle']],
  ['release_x', 'mean release side of fastballs (sign: positive = toward the pitcher\'s throwing side)', 'ft', 'Arm Slot', (a, c) => tm(a, FBS, 'rx', 100 * c.m), ['arm_angle']],
  ['fb_share', 'fastballs (FF, SI, FC) per pitch', '%', 'Arsenal', (a, c) => pct(TY(a, FBS, 'n'), a.pit, 150 * c.m), ['fb_velo']],
  ['meat', 'meatball %: share of pitches in a box 0.4 of the plate half-width and 0.4 of the zone half-height around its middle (matches Savant\'s meatball % at r 0.98)', '%', 'Command', (a, c) => pct(a.meat, a.mN, 150 * c.m), ['bb', 'zone']],
  ['heart', 'share of pitches in the attack zone \'heart\' (realbuild\'s)', '%', 'Command', (a, c) => pct(a.z_heart, a.zN, 150 * c.m), ['bb', 'zone']],
  ['edge', 'share of pitches in the shadow, in and out (edge %)', '%', 'Command', (a, c) => pct((a.z_shadowIn || 0) + (a.z_shadowOut || 0), a.zN, 150 * c.m), ['zone']],
  ['chase_z', 'share of pitches in the chase zone', '%', 'Command', (a, c) => pct(a.z_chase, a.zN, 150 * c.m), ['zone', 'heart']],
  ['waste_z', 'share of pitches in the waste zone', '%', 'Command', (a, c) => pct(a.z_waste, a.zN, 150 * c.m), ['zone', 'heart']],
  ['zone', 'share of pitches in the zone (heart + shadowIn; zone %)', '%', 'Aim', (a, c) => pct(a.zIn, a.zN, 150 * c.m), ['fb_velo', 'off_whiff']],
  ['bb', 'walks (and intentional) per plate appearance', '%', 'Command', (a, c) => pct(a.bb, a.pa, 100 * c.m), ['zone', 'chase']],
  ['k', 'strikeouts per plate appearance', '%', 'Stuff', (a, c) => pct(a.k, a.pa, 100 * c.m), ['whiff', 'chase', 'bb']],
  ['whiff', 'whiffs per swing', '%', 'Stuff', (a, c) => pct(a.wh, a.sw, 150 * c.m), ['fb_velo', 'chase']],
  ['csw', 'called strikes plus whiffs per pitch', '%', 'Stuff', (a, c) => pct((a.cs || 0) + (a.wh || 0), a.pit, 250 * c.m), ['whiff', 'zone', 'chase']],
  ['fb_whiff', 'whiffs per swing at fastballs (FF, SI, FC)', '%', 'Velocity', (a, c) => pct(a.fbWh, a.fbSw, 80 * c.m), ['fb_velo', 'chase']],
  ['off_whiff', 'whiff % of the non-fastball types, weighted by pitches (Session 11\'s arsenal version)', '%', 'Movement', offW, ['fb_velo', 'chase']],
  ['chase', 'swings per out-of-zone pitch against (chase against)', '%', 'Deception (retired)', (a, c) => pct(a.oSw, a.oP, 150 * c.m), ['fb_velo', 'whiff', 'zone']],
  ['gap', 'off-speed chase minus fastball chase against, out of zone (G-READ)', 'pts', 'Deception (retired)', (a, c) => pct(a.ooSw, a.ooP, 50 * c.m) - pct(a.ofSw, a.ofP, 50 * c.m), ['chase', 'fb_whiff']],
  ['ev', 'mean exit speed against, balls in play', 'mph', 'Contact suppression', (a, c) => mean(a, 'ev', 60 * c.m), ['fb_velo', 'off_whiff', 'gb']],
  ['xwoba_con', 'mean expected wOBA on contact against', 'wOBA', 'Contact suppression', (a, c) => mean(a, 'xw', 60 * c.m), ['ev', 'gb']],
  ['gb', 'ground balls per batted ball against (GB %)', '%', 'shape', (a, c) => pct(a.gb, a.bbN, 60 * c.m), ['fb_velo']],
];
const STAT = [['spd', 'speed', 'mph'], ['spin', 'spin rate', 'rpm'], ['ivb', 'induced vertical break', 'in'], ['hb', 'arm-side horizontal break', 'in'], ['vaa', 'vertical approach angle', 'deg'], ['haa', 'horizontal approach angle (sign flipped for left-handers)', 'deg']];
for (const t of TYPES) {
  M.push(['use_' + t, t + ' per pitch', '%', 'Arsenal', (a, c) => pct((a.t[t] || {}).n, a.pit, 150 * c.m), ['fb_velo']]);
  for (const [k, nm, unit] of STAT) {
    const xs = k === 'spd' ? ['arm_angle'] : k === 'spin' || k === 'ivb' || k === 'hb' ? ['spd_' + t, 'arm_angle'] : ['spd_' + t, 'release_z'];
    M.push([k + '_' + t, 'mean ' + nm + ' of ' + t + ' (100+ pitches of the type)', unit, 'Movement', (a, c) => tm(a, [t], k, 100 * c.m), xs]);
  }
}
const ID = M.map((m) => m[0]), CORE = M.slice(0, 24).map((m) => m[0]);
const S11 = [['fb_velo', 0.88], ['off_whiff', 0.54], ['chase', 0.50], ['bb', 0.50], ['zone', 0.72], ['meat', 0.29], ['ev', 0.51]]; // + edge, gb (no target in DESIGN.md)
const S11_KEYS = ['fb_velo', 'off_whiff', 'whiff', 'chase', 'zone', 'bb', 'edge', 'meat', 'ev', 'gb'];
const qual = (e) => (e.all.pa || 0) >= 250;
const isSP = (e) => (e.all.gs || 0) >= 0.5 * e.g; // starter: games started at least half of appearances

function values(raw) {
  const out = {};
  for (const y in raw) {
    const o = (out[y] = {});
    for (const id in raw[y]) {
      const e = raw[y][id]; if (!qual(e)) continue;
      const f = (a, half) => Object.fromEntries(M.map((m) => [m[0], m[4](a, { m: half ? 0.5 : 1 })]));
      o[id] = { all: f(e.all, false), h: [f(e.h[0], true), f(e.h[1], true)], raw: e.all, sp: isSP(e), starts: e.starts, g: e.g };
    }
  }
  return out;
}
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const r2 = (x) => (Number.isFinite(x) ? Math.round(x * 100) / 100 : null);
const mapP = (q) => Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r2(v)]));
function boot(a, b, rng, sb) {
  const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
  const bt = S.bootstrap(a.length, f, rng, { reps: REPS }); return { r: r3(bt.est), n: a.length, ci: bt.ci.map(r3) };
}
function resid(rows, ids, k, xs) {
  const ok = ids.filter((id) => [k, ...xs].every((x) => Number.isFinite(rows[id][x])));
  if (ok.length < 30) return { ids: [], res: [] };
  return { ids: ok, res: S.olsFit(ok.map((id) => rows[id][k]), ok.map((id) => xs.map((x) => rows[id][x]))).resid };
}
const pairBy = (A, B) => { const m = new Map(B.ids.map((id, i) => [id, B.res[i]])); const ids = A.ids.filter((id) => m.has(id)); const ia = new Map(A.ids.map((id, i) => [id, i])); return [ids.map((id) => A.res[ia.get(id)]), ids.map((id) => m.get(id))]; };

// The skill rule of plan 4.4: three-state (pass, fail, inconclusive when only the n >= 150 floor fails).
function skill(hf, y2) {
  const ok = hf && y2.length === 2 && hf.r >= 0.4 && hf.ci[0] > 0.15 && y2.every((x) => x.r >= 0.3 && x.ci[0] > 0.15);
  const big = hf && hf.n >= 150 && y2.length === 2 && y2.every((x) => x.n >= 150);
  return { rule: 'split-half SB >= 0.40 and every year-to-year r >= 0.30, n >= 150, interval lower ends > 0.15 (inconclusive: the values pass but an n is under 150)', verdict: ok ? (big ? 'pass' : 'inconclusive') : 'fail' };
}
function census(V, rng, last = '2025') { // last: the split-half season (H4 passes '2026')
  const ys = Object.keys(V).sort(), out = {};
  const rowsOf = (y, sel) => Object.fromEntries(Object.entries(V[y]).map(([id, e]) => [id, sel(e)]));
  for (const [k, , , , , xs] of M) {
    const all = ys.flatMap((y) => Object.values(V[y]).map((e) => e.all[k])).filter(Number.isFinite);
    const m = { dist: null, rel: {}, resid: { x: xs } };
    const d25 = Object.values(V[last]).map((e) => e.all[k]).filter(Number.isFinite);
    if (all.length < 30 || d25.length < 30) { out[k] = m; continue; }
    m.dist = { pop: 'pit25', n: d25.length, mean: r3(S.mean(d25)), sd: r3(S.sd(d25)), p: mapP(S.quantiles(d25, [5, 25, 50, 75, 95])) };
    m.ladder = { n: all.length, p: mapP(S.quantiles(all, [5, 25, 50, 75, 95])) };
    const h = Object.values(V[last]).filter((e) => Number.isFinite(e.h[0][k]) && Number.isFinite(e.h[1][k]));
    m.rel.half = h.length >= 30 ? Object.assign({ season: +last }, boot(h.map((e) => e.h[0][k]), h.map((e) => e.h[1][k]), rng, true)) : null;
    m.rel.y2y = [];
    for (let i = 0; i + 1 < ys.length; i++) {
      const j = S.join(rowsOf(ys[i], (e) => e.all[k]), rowsOf(ys[i + 1], (e) => e.all[k]));
      if (j.ids.length >= 30) m.rel.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, boot(j.a, j.b, rng)));
    }
    const h0 = resid(rowsOf(last, (e) => e.h[0]), Object.keys(V[last]), k, xs), h1 = resid(rowsOf(last, (e) => e.h[1]), Object.keys(V[last]), k, xs);
    const [ra, rb] = pairBy(h0, h1); m.resid.half = ra.length >= 30 ? Object.assign({ season: +last }, boot(ra, rb, rng, true)) : null;
    m.resid.y2y = [];
    for (let i = 0; i + 1 < ys.length; i++) {
      const [a, b] = pairBy(resid(rowsOf(ys[i], (e) => e.all), Object.keys(V[ys[i]]), k, xs), resid(rowsOf(ys[i + 1], (e) => e.all), Object.keys(V[ys[i + 1]]), k, xs));
      if (a.length >= 30) m.resid.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, boot(a, b, rng)));
    }
    m.skill = skill(m.rel.half, m.rel.y2y);
    out[k] = m;
  }
  return out;
}
function corrMatrix(V, C) {
  const rows = Object.values(V['2025']).map((e) => e.all), ks = [...CORE, 'ivb_FF', 'spin_FF', 'vaa_FF', 'spd_SL', 'spd_CH', 'hb_SL'].filter((k) => C[k].dist && C[k].rel.half);
  const val = [], dis = [], n = [];
  for (const a of ks) {
    const rv = [], dv = [], nv = [];
    for (const b of ks) {
      const ok = rows.filter((e) => Number.isFinite(e[a]) && Number.isFinite(e[b]));
      const r = ok.length >= 30 ? S.corr(ok.map((e) => e[a]), ok.map((e) => e[b])) : nan, ra = C[a].rel.half.r, rb = C[b].rel.half.r;
      rv.push(r2(r)); dv.push(ra > 0 && rb > 0 ? r2(S.disattenuate(r, ra, rb)) : null); nv.push(ok.length);
    }
    val.push(rv); dis.push(dv); n.push(nv);
  }
  return { ks, val, dis, n };
}
// Session 11's own sample: its leaderboard filter (pit_ with 250+ PA and arsenal_ non-fastball pitches > 200, both seasons, every stat present).
function s11Ids(dir) {
  const n = (x) => (x === '' || x == null ? NaN : +x), sets = [];
  for (const y of [2024, 2025]) {
    const ars = {}; for (const r of csv.rows(path.join(dir, `arsenal_${y}.csv`))) (ars[r.player_id] = ars[r.player_id] || []).push(r);
    const ok = new Set();
    for (const p of csv.rows(path.join(dir, `pit_${y}.csv`))) {
      if (n(p.pa) < 250) continue; let u = 0; for (const r of ars[p.player_id] || []) if (!T.FB.has(r.pitch_type)) u += n(r.pitches);
      if (u > 200 && ['fastball_avg_speed', 'whiff_percent', 'oz_swing_percent', 'in_zone_percent', 'bb_percent', 'edge_percent', 'meatball_percent', 'exit_velocity_avg', 'groundballs_percent'].every((k) => Number.isFinite(n(p[k])))) ok.add(p.player_id);
    }
    sets.push(ok);
  }
  return [...sets[0]].filter((id) => sets[1].has(id));
}
// Session 11's pitcher parity: 2024 -> 2025; own = the cache's own filter (250+ batters faced, every stat present); s11 = Session 11's sample.
function parity(V, dir) {
  const out = {};
  for (const [nm, only] of [['s11', new Set(s11Ids(dir))], ['own', null]]) {
    const sel = (y) => Object.fromEntries(Object.entries(V[y]).filter(([id, e]) => (!only || only.has(id)) && S11_KEYS.every((k) => Number.isFinite(e.all[k]))).map(([id, e]) => [id, e.all]));
    const a = sel('2024'), b = sel('2025'), ids = Object.keys(a).filter((id) => b[id]);
    const res = (s, k, xs) => S.olsFit(ids.map((id) => s[id][k]), ids.map((id) => xs.map((x) => s[id][x]))).resid;
    const rows = [...S11, ['edge', null], ['gb', null]].map(([k, target]) => {
      const xs = M.find((m) => m[0] === k)[5], r = S.corr(res(a, k, xs), res(b, k, xs));
      return { metric: k, x: xs, target, r: r3(r), diff: target === null ? null : r3(r - target), raw: r3(S.corr(ids.map((id) => a[id][k]), ids.map((id) => b[id][k]))) };
    });
    out[nm] = { n: ids.length, rows, max: Math.max(...rows.filter((x) => x.target !== null).map((x) => Math.abs(x.diff))) };
  }
  return out;
}
// The cache's measures against Savant's leaderboards (2025): r and n.
function validate(V, dir) {
  const rd = (f) => (fs.existsSync(path.join(dir, f)) ? csv.rows(path.join(dir, f)) : []);
  const pit = Object.fromEntries(rd('pit_2025.csv').map((r) => [r.player_id, r])), ang = Object.fromEntries(rd('armangle_2025.csv').map((r) => [r.pitcher, r]));
  const L = { fb_velo: [pit, 'fastball_avg_speed'], ff_velo: [pit, 'ff_avg_speed'], k: [pit, 'k_percent'], bb: [pit, 'bb_percent'], ev: [pit, 'exit_velocity_avg'],
    gb: [pit, 'groundballs_percent'], chase: [pit, 'oz_swing_percent'], whiff: [pit, 'whiff_percent'], edge: [pit, 'edge_percent'], meat: [pit, 'meatball_percent'],
    zone: [pit, 'in_zone_percent'], arm_angle: [ang, 'ball_angle'] };
  const out = {};
  for (const k in L) {
    const [src, col] = L[k], a = [], b = [];
    for (const id in V['2025']) { const o = src[id]; if (!o || o[col] === '' || o[col] === undefined) continue; const x = +o[col], v = V['2025'][id].all[k]; if (Number.isFinite(x) && Number.isFinite(v)) { a.push(v); b.push(x); } }
    if (a.length >= 30) out[k] = { r: r3(S.corr(a, b)), n: a.length };
  }
  const gs = [], gv = [], pas = [], pv = [];
  for (const id in V['2025']) { const o = pit[id]; if (!o) continue; gs.push(+o.p_starting_p); gv.push(V['2025'][id].raw.gs || 0); pas.push(+o.pa); pv.push(V['2025'][id].raw.pa); }
  out.gs = { r: r3(S.corr(gs, gv)), n: gs.length, exact: r3(gs.filter((x, i) => x === gv[i]).length / gs.length) };
  out.pa = { r: r3(S.corr(pas, pv)), n: pas.length, exact: r3(pas.filter((x, i) => x === pv[i]).length / pas.length) };
  return out;
}

// ---- starters: arsenal, fastball share by count, against velocity and ride, by pitch count ----
const cluster = (items, fn, rng) => { const bt = S.bootstrap(items.length, (ix) => fn(ix.map((i) => items[i])), rng, { reps: REPS }); return { est: bt.est, ci: bt.ci.map(r3) }; };
function starters(V, rng) {
  const out = { n: {}, arsenal: {}, count: {}, slope: {}, bins: {}, drop: {} };
  for (const y of Object.keys(V).sort()) {
    const sp = Object.values(V[y]).filter((e) => e.sp); out.n[y] = sp.length;
    const sh = sp.map((e) => { const ns = allT(e.raw).map((t) => [t, e.raw.t[t].n]); const tot = ns.reduce((s, x) => s + x[1], 0), top = ns.reduce((m, x) => (x[1] > m[1] ? x : m), ['', 0]);
      return { size: ns.filter((x) => x[1] >= 0.05 * tot).length, top: 100 * top[1] / tot, topFb: FBS.includes(top[0]), fb: 100 * TY(e.raw, FBS, 'n') / tot }; });
    const hist = {}; sh.forEach((s) => { const k = Math.min(7, s.size); hist[k] = (hist[k] || 0) + 1; });
    out.arsenal[y] = { n: sp.length, size_mean: r3(S.mean(sh.map((s) => s.size))), size_ci: cluster(sh, (s) => S.mean(s.map((x) => x.size)), rng).ci,
      size_dist: Object.fromEntries(Object.entries(hist).map(([k, v]) => [k, r3(v / sp.length)])), top: mapP(S.quantiles(sh.map((s) => s.top), [5, 25, 50, 75, 95])),
      fb: mapP(S.quantiles(sh.map((s) => s.fb), [5, 25, 50, 75, 95])), top_not_fb: r3(sh.filter((s) => !s.topFb).length / sp.length),
      top_not_fb_ci: cluster(sh, (s) => s.filter((x) => !x.topFb).length / s.length, rng).ci };
    // fastball share by count: pooled over the starters' pitches, cluster bootstrap over starters
    const cells = [];
    for (let b = 0; b <= 3; b++) for (let s = 0; s <= 2; s++) {
      const c = b * 3 + s, tot = sp.reduce((t, e) => t + (e.raw['c' + c] || 0), 0), f = sp.reduce((t, e) => t + (e.raw['f' + c] || 0), 0);
      cells.push({ count: b + '-' + s, n: tot, value: r3(100 * f / tot), ci: y === '2025' ? cluster(sp, (z) => 100 * z.reduce((t, e) => t + (e.raw['f' + c] || 0), 0) / z.reduce((t, e) => t + (e.raw['c' + c] || 0), 0), rng).ci.map(r2) : null });
    }
    out.count[y] = cells;
    // slopes of each starter's fastball share on fastball velocity and on the four-seamer's induced vertical break
    const ffN = (e) => (e.raw.t.FF || {}).n || 0;
    const fit = (rowsY, xk) => { const R = sp.filter((e) => xk.every((k) => Number.isFinite(e.all[k]))); if (R.length < 30) return null;
      const b = (ix, j) => S.olsFit(ix.map((i) => rowsY(R[i])), ix.map((i) => xk.map((k) => R[i].all[k]))).b[j + 1];
      return xk.map((k, j) => { const bt = S.bootstrap(R.length, (ix) => b(ix, j), rng, { reps: REPS }); return { x: k, per: k === 'fb_velo' ? 'mph' : 'in', b: r3(bt.est), ci: bt.ci.map(r3), n: R.length }; }); };
    const fbY = (e) => 100 * TY(e.raw, FBS, 'n') / allT(e.raw).reduce((s, t) => s + e.raw.t[t].n, 0), ffY = (e) => 100 * ffN(e) / allT(e.raw).reduce((s, t) => s + e.raw.t[t].n, 0);
    out.slope[y] = { fb_on_velo: fit(fbY, ['fb_velo']), fb_on_ride: fit(fbY, ['ivb_FF']), fb_on_both: fit(fbY, ['fb_velo', 'ivb_FF']), ff_on_velo: fit(ffY, ['fb_velo']), ff_on_ride: fit(ffY, ['ivb_FF']), ff_on_both: fit(ffY, ['fb_velo', 'ivb_FF']),
      r_velo_ride: sp.filter((e) => Number.isFinite(e.all.fb_velo) && Number.isFinite(e.all.ivb_FF)).length >= 30 ? r3(S.corr(sp.filter((e) => Number.isFinite(e.all.fb_velo) && Number.isFinite(e.all.ivb_FF)).map((e) => e.all.fb_velo), sp.filter((e) => Number.isFinite(e.all.fb_velo) && Number.isFinite(e.all.ivb_FF)).map((e) => e.all.ivb_FF))) : null,
      n_velo_ride: sp.filter((e) => Number.isFinite(e.all.fb_velo) && Number.isFinite(e.all.ivb_FF)).length };
    // by the game's pitch count: starts' bins
    const bins = [];
    for (let b = 0; b < NB; b++) {
      const f = (z) => 100 * z.reduce((t, e) => t + e.starts.reduce((u, s) => u + s[b][1], 0), 0) / z.reduce((t, e) => t + e.starts.reduce((u, s) => u + s[b][0], 0), 0);
      const n = sp.reduce((t, e) => t + e.starts.reduce((u, s) => u + s[b][0], 0), 0);
      bins.push({ bin: b === NB - 1 ? '106+' : b * 15 + 1 + '-' + (b + 1) * 15, n, starts: sp.reduce((t, e) => t + e.starts.filter((s) => s[b][0] > 0).length, 0), value: n ? r3(f(sp)) : null, ci: y === '2025' && n >= 500 ? cluster(sp, f, rng).ci.map(r2) : null });
    }
    out.bins[y] = bins;
    // paired inside each starter-season: a bin's fastball-share change against the same start's first 15 pitches, on the same bin's fastball speed drop
    const per = sp.map((e) => { const xs = [], ys2 = [];
      for (const st of e.starts) { const b0 = st[0]; if (b0[0] < 10 || b0[3] < 5) continue;
        for (let b = 1; b < NB; b++) { const c = st[b]; if (c[0] < 10 || c[3] < 5) continue; xs.push(b0[2] / b0[3] - c[2] / c[3]); ys2.push(100 * c[1] / c[0] - 100 * b0[1] / b0[0]); } }
      if (xs.length < 3) return null; const mx = S.mean(xs), my = S.mean(ys2);
      return { v: e.all.fb_velo, k: xs.length, sxy: xs.reduce((t, x, i) => t + (x - mx) * (ys2[i] - my), 0), sxx: xs.reduce((t, x) => t + (x - mx) ** 2, 0), dx: S.mean(xs), dy: S.mean(ys2) }; }).filter(Boolean);
    const vs = per.map((p) => p.v).filter(Number.isFinite).sort((a, b) => a - b), lo = vs[Math.floor(vs.length / 3)], hi = vs[Math.floor(2 * vs.length / 3)];
    const sl = (z) => { const sxx = z.reduce((t, p) => t + p.sxx, 0); return sxx ? z.reduce((t, p) => t + p.sxy, 0) / sxx : nan; };
    out.drop[y] = Object.fromEntries([['all', per], ['hard', per.filter((p) => p.v >= hi)], ['soft', per.filter((p) => p.v <= lo)]].map(([nm, z]) =>
      [nm, z.length >= 20 ? { n: z.length, bins_n: z.reduce((t, p) => t + p.k, 0), b: r3(sl(z)), ci: cluster(z, sl, rng).ci, drop_mph: r3(S.mean(z.map((p) => p.dx))), share_change: r3(S.mean(z.map((p) => p.dy))) } : null]));
  }
  return out;
}
// Knuckleballs per season (G-KN): pitches, pitcher-seasons with any, with 10%+ of 100+ pitches; their swing and whiff rates.
function knuckle(raw) {
  const out = {};
  for (const y in raw) {
    let n = 0, sw = 0, wh = 0, zN = 0, zIn = 0, spd = 0, spdN = 0, any = 0, ten = 0, tenQ = 0;
    for (const id in raw[y]) { const a = raw[y][id].all, q = a.t.KN; if (!q) continue; any++; n += q.n; sw += q.sw || 0; wh += q.wh || 0; zN += q.zN || 0; zIn += q.zIn || 0; spd += q.spdS || 0; spdN += q.spdN || 0;
      if (a.pit >= 100 && q.n >= 0.10 * a.pit) { ten++; if (a.pa >= 250) tenQ++; } }
    out[y] = { pitches: n, pitchers_any: any, pitchers_10pct: ten, pitchers_10pct_250bf: tenQ, swing: r3(100 * sw / n), whiff: r3(100 * wh / Math.max(1, sw)), zone: r3(100 * zIn / Math.max(1, zN)), speed: r3(spd / Math.max(1, spdN)), n: n };
  }
  return out;
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = (s) => console.log('  ' + s);
  const raw = await gather(o.cache, say), V = values(raw), C = census(V, rng), X = corrMatrix(V, C), P = parity(V, o.cache), VAL = validate(V, o.cache), ST = starters(V, rng), KN = knuckle(raw);
  let E = null;
  if (o.engine) {
    const ER = await gather(o.engine, say), EV = values(ER), ys = Object.keys(EV).sort();
    E = { seasons: ys.map(Number), metrics: {}, starters: starters(EV, rng), pop: Math.max(...ys.map((y) => Object.keys(EV[y]).length)) };
    for (const [k] of M) {
      const all = ys.flatMap((y) => Object.values(EV[y]).map((e) => e.all[k])).filter(Number.isFinite);
      if (all.length < 50) continue;
      const h = Object.values(EV[ys[0]]).filter((e) => Number.isFinite(e.h[0][k]) && Number.isFinite(e.h[1][k]));
      E.metrics[k] = { n: all.length, mean: r3(S.mean(all)), sd: r3(S.sd(all)), p: mapP(S.quantiles(all, [5, 25, 50, 75, 95])), half: h.length >= 30 ? boot(h.map((e) => e.h[0][k]), h.map((e) => e.h[1][k]), rng, true) : null };
    }
  }
  if (process.env.P1_DUMP) { fs.writeFileSync(process.env.P1_DUMP, JSON.stringify({ C, X, P, VAL, ST, KN, E, n: Object.fromEntries(Object.keys(V).map((y) => [y, Object.keys(V[y]).length])) })); return; }
  return write({ o, C, X, P, VAL, ST, KN, E, V });
}

const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const rating = (k) => M.find((m) => m[0] === k)[3];
function write({ o, C, X, P, VAL, ST, KN, E, V }) {
  const ms = Date.now() - o.t0, ys = Object.keys(V).sort(), n25 = Object.keys(V['2025']).length, nAll = ys.reduce((t, y) => t + Object.keys(V[y]).length, 0);
  const par = P.s11, own = P.own;
  const gp = { id: 'P1-parity', question: 'Does the cache pipeline reproduce the pitcher half of Session 11\'s residual year-to-year table (DESIGN.md 10.3)?',
    rule: 'each of the seven residual r (2024 -> 2025, Session 11\'s sample: pit_ 250+ PA and arsenal non-fastball pitches > 200 in both seasons) within +-0.03 of 0.88, 0.54, 0.50, 0.50, 0.72, 0.29, 0.51 (fastball speed, off-speed whiff, chase, walk %, zone %, meatball %, exit speed)',
    value: r3(par.max), n: par.n, season: 2025, verdict: par.max <= 0.03 ? 'pass' : 'fail', replicated: null,
    consequence: 'pass: later packets may trust the cache for pitchers; fail: STOP (stop rule 7): meatball % misses, see the brief' };
  const gap = C.gap, gk = KN, kn = Object.values(gk), knP = kn.reduce((t, x) => t + x.pitches, 0), knT = kn.reduce((t, x) => t + x.pitchers_10pct, 0);
  const gkn = { id: 'G-KN', question: 'Is there a knuckleball sample to calibrate on?',
    rule: 'Claude\'s default (set after seeing the counts; the plan gives no number): pass if 2024-26 together hold at least 3 pitcher-seasons with 10%+ knuckleballs on 100+ pitches AND at least 2,000 knuckleballs',
    value: knP, n: knP, season: 2025, verdict: knT >= 3 && knP >= 2000 ? 'pass' : 'fail', replicated: null, consequence: 'fail: no calibration target for a knuckleball type; leave it out of generation, or hand-set it' };
  const gread = { id: 'G-READ', question: 'Is the pitcher-to-pitcher spread of off-speed chase minus fastball chase against a real spread (the target Gate 1 must reproduce)?',
    rule: 'Claude\'s default: pass if its split-half SB >= 0.25 with the interval\'s lower end > 0.10 (more than chance); the target is its ladder',
    value: gap.rel.half.r, ci: gap.rel.half.ci, n: gap.rel.half.n, season: 2025, verdict: gap.rel.half.r >= 0.25 && gap.rel.half.ci[0] > 0.10 ? 'pass' : 'fail', replicated: null,
    consequence: 'pass: Gate 1 must reproduce SD ' + gap.dist.sd + ' pts (p5 / p50 / p95 ' + gap.dist.p[5] + ' / ' + gap.dist.p[50] + ' / ' + gap.dist.p[95] + ') without Deception' };
  const sel = [['fb_velo', 'off_whiff'], ['fb_velo', 'whiff'], ['fb_velo', 'chase'], ['chase', 'gap'], ['zone', 'bb'], ['whiff', 'k'], ['ev', 'gb'], ['ivb_FF', 'fb_velo'], ['arm_angle', 'ivb_FF'], ['extension', 'fb_velo']];
  const ix = (k) => X.ks.indexOf(k), pairs = sel.filter(([a, b]) => ix(a) >= 0 && ix(b) >= 0).map(([a, b]) => ({ x: a, y: b, r: X.val[ix(a)][ix(b)], dis: X.dis[ix(a)][ix(b)], n: X.n[ix(a)][ix(b)] }));
  const ok = (k) => C[k].ladder && C[k].skill && C[k].skill.verdict !== 'fail' && C[k].resid.half && C[k].resid.half.ci[0] > 0.10 && C[k].resid.half.r >= 0.25;
  const sp25 = ST.arsenal['2025'];
  const obj = {
    schema: 'b3-audit/1', packet: 'P1', title: 'The pitcher census', built: new Date().toISOString().slice(0, 10),
    code: { commit: o.commit, command: 'node tools/audit.js run P1 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026', 'lb'], manifest: cache.manifestHash(o.cache), engine: o.engine ? cache.manifestHash(o.engine) : null, seed: SEED, reps: REPS },
    populations: [
      { id: 'pit25', unit: 'pitcher-season', filter: '2025, 250+ batters faced', n: n25 },
      { id: 'pit_all', unit: 'pitcher-season', filter: ys.join(', ') + ' pooled, 250+ batters faced', n: nAll },
      { id: 'parity', unit: 'pitcher (in both seasons)', filter: 'Session 11\'s sample: 2024 and 2025, pit_ 250+ PA, arsenal non-fastball pitches > 200', n: par.n },
      { id: 'parity_own', unit: 'pitcher (in both seasons)', filter: 'the cache\'s own filter: 250+ batters faced in both seasons, every Session 11 stat present', n: own.n },
      ...ys.map((y) => ({ id: 'sp' + y, unit: 'starter-season', filter: y + ', 250+ batters faced and games started >= half of appearances', n: ST.n[y] })),
      ...(E ? [{ id: 'engine', unit: 'pitcher-season', filter: 'engine seasons ' + E.seasons.join(', ') + ' (seeds 7, 8), 250+ batters faced', n: E.pop }] : []),
    ],
    metrics: Object.fromEntries(M.map(([k, def, unit]) => [k, Object.assign({ def, unit, rating: rating(k), pop: 'pit25' }, C[k], { engine: E && E.metrics[k] ? E.metrics[k] : null, leaderboard: VAL[k] || null })])),
    relations: [
      { id: 'parity', method: 'Session 11: residual of each own stat on its predictors (OLS within season), r 2024 -> 2025, on Session 11\'s sample', n: par.n, rows: par.rows },
      { id: 'parity_own', method: 'the same on the cache\'s own filter', n: own.n, rows: own.rows },
      { id: 'selected_pairs', method: 'Pearson r, 2025, and disattenuated by the split-half (Spearman-Brown) reliabilities', pop: 'pit25', n: n25, rows: pairs },
      ...ys.map((y) => ({ id: 'fb_share_slope_' + y, pop: 'sp' + y, n: ST.n[y], method: 'starters: fastball share (FF+SI+FC, and FF alone) in points on fastball speed (mph) and four-seam induced vertical break (in); OLS slope, 95% bootstrap interval over starters', rows: ST.slope[y] })),
      ...ys.map((y) => ({ id: 'fb_share_drop_' + y, pop: 'sp' + y, n: ST.n[y], method: 'starters, paired inside each starter-season: a bin\'s fastball-share change (points) from the same start\'s first 15 pitches on the same bin\'s fastball-speed drop (mph); slope within pitcher, interval by bootstrap over starter-seasons', rows: ST.drop[y] })),
    ],
    tables: [
      { id: 'corr_2025', cell: 'Pearson r, 2025 pitcher-seasons (pairwise complete)', rows: { label: 'measure', keys: X.ks }, cols: { label: 'measure', keys: X.ks }, values: X.val, n: X.n },
      { id: 'corr_2025_disattenuated', cell: 'r / sqrt(SB1 x SB2); not clipped at 1', rows: { label: 'measure', keys: X.ks }, cols: { label: 'measure', keys: X.ks }, values: X.dis, n: X.n },
      ...ys.map((y) => ({ id: 'starter_arsenal_' + y, pop: 'sp' + y, n: ST.n[y], cell: 'types thrown 5%+ (size), top pitch share, fastball share, top pitch not a fastball', mean: ST.arsenal[y].size_mean, rows: ST.arsenal[y] })),
      ...ys.map((y) => ({ id: 'fb_share_by_count_' + y, pop: 'sp' + y, n: ST.n[y], cell: 'starters\' fastball share (%) by count; n = pitches', rows: ST.count[y] })),
      ...ys.map((y) => ({ id: 'fb_share_by_pitch_count_' + y, pop: 'sp' + y, n: ST.n[y], cell: 'starters\' fastball share (%) by the game\'s pitch count (bins of 15); n = pitches', rows: ST.bins[y] })),
      { id: 'knuckleballs', pop: 'pit_all', n: nAll, cell: 'knuckleballs per season: pitches, pitcher-seasons with any, with 10%+ of 100+ pitches, and those with 250+ batters faced', rows: KN },
    ],
    targets: [
      ...M.filter(([k]) => ok(k) && !/^use_/.test(k)).map(([k, def, unit]) => ({ id: 'L1.' + rating(k).toLowerCase().replace(/[^a-z]+/g, '_') + '.' + k, layer: 1, rating: rating(k), kind: 'ladder', stat: def + ', ' + unit, pop: 'pit_all', n: C[k].ladder.n, p: C[k].ladder.p })),
      { id: 'L1.arsenal.size', layer: 1, rating: 'Arsenal', kind: 'mean', stat: 'starters\' types thrown 5%+, 2025', pop: 'sp2025', n: sp25.n, mean: sp25.size_mean, ci: sp25.size_ci },
      { id: 'L1.arsenal.top_share', layer: 1, rating: 'Arsenal', kind: 'ladder', stat: 'starters\' top pitch share, %, 2025', pop: 'sp2025', n: sp25.n, p: sp25.top },
      { id: 'L1.arsenal.fb_share', layer: 1, rating: 'Arsenal', kind: 'ladder', stat: 'starters\' fastball share (FF+SI+FC), %, 2025', pop: 'sp2025', n: sp25.n, p: sp25.fb },
      { id: 'L1.arsenal.top_not_fb', layer: 1, rating: 'Arsenal', kind: 'share', stat: 'share of starters whose top pitch is not a fastball, 2025', pop: 'sp2025', n: sp25.n, value: sp25.top_not_fb, ci: sp25.top_not_fb_ci },
      ...(ST.slope['2025'].ff_on_both || []).map((b) => ({ id: 'L1.arsenal.ff_share_per_' + b.x, layer: 1, rating: 'Arsenal', kind: 'slope', stat: 'four-seam share (points) per ' + b.per + ', starters 2025, both on', pop: 'sp2025', n: b.n, per: b.per, value: b.b, ci: b.ci })),
      { id: 'G-READ.gap_sd', layer: 1, rating: 'Deception (retired)', kind: 'ladder', stat: 'off-speed chase minus fastball chase against, pts, 2025 (SD ' + gap.dist.sd + ')', pop: 'pit25', n: gap.dist.n, p: gap.dist.p },
    ],
    gates: [gp, gkn, gread],
    notes: ['Every r carries n; units: pitchers (pitcher-seasons or pairs) unless the population says otherwise.', 'Meatball % uses a box 0.4 of the plate half-width by 0.4 of the zone half-height (chosen of 49 for agreement with Savant\'s meatball %, r 0.98); see the brief.'],
  };
  const row = (k) => { const c = C[k], e = E && E.metrics[k], d = c.dist; if (!d) return null; const y = c.rel.y2y, ry = c.resid.y2y;
    return `| ${k} | ${rating(k)} | ${f2(d.p[5])} / ${f2(d.p[50])} / ${f2(d.p[95])} | ${f2(c.rel.half && c.rel.half.r)} | ${y.map((x) => f2(x.r)).join(' / ')} (${y.map((x) => x.n).join(' / ')}) | ${f2(c.resid.half && c.resid.half.r)}; ${ry.map((x) => f2(x.r)).join(' / ')} | ${c.skill ? c.skill.verdict : '—'} | ${e ? f2(e.p[5]) + ' / ' + f2(e.p[50]) + ' / ' + f2(e.p[95]) + '; ' + f2(e.half && e.half.r) : '—'} |`; };
  const hdr = '| Measure | Rating | p5 / p50 / p95 | SB | y2y 24→25 / 25→26 (n) | Residual SB; y2y | Skill | Engine p5 / p50 / p95; SB |\n|---|---|---|---|---|---|---|---|';
  const parT = (Q) => Q.rows.map((r) => `| ${r.metric} (${r.x.join(', ')}) | ${r.target === null ? '—' : f2(r.target)} | ${f2(r.r)} | ${r.diff === null ? '—' : (r.diff >= 0 ? '+' : '') + r.diff.toFixed(3)} | ${f2(r.raw)} |`).join('\n');
  const cnt = ST.count['2025'], bins = ST.bins['2025'], sl = ST.slope['2025'], dr = (y, k) => ST.drop[y][k];
  const sdr = (y, k) => { const d = dr(y, k); return d ? `${f2(d.b)} [${d.ci.map(f2).join(', ')}] (n ${d.n} starter-seasons, ${d.bins_n} bins)` : '—'; };
  const Es = E && E.starters, ec = Es && Es.count[E.seasons[0]], eb = Es && Es.bins[E.seasons[0]];
  const brief = `# P1 · The pitcher census
Packet P1 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine ? obj.inputs.engine.slice(0, 19) + '…' : 'none'} · seed ${SEED} · runtime ${Math.round(ms / 1000)} s

${TEXT.answer(P, par, own, KN, gap, ST, E)}

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
| P1-parity | ${gp.rule} | largest miss ${f2(par.max)} (n ${par.n} pitchers) | — | ${gp.verdict} |
| G-KN | ${gkn.rule} | ${knP} knuckleballs in 2024–26, ${knT} pitcher-seasons at 10%+ (n ${nAll} pitcher-seasons) | — | ${gkn.verdict} |
| G-READ (first target) | ${gread.rule} | SB ${f2(gap.rel.half.r)} [${gap.rel.half.ci.map(f2).join(', ')}] (n ${gap.rel.half.n}); SD ${gap.dist.sd} pts | y2y 25→26 ${f2(gap.rel.y2y[1].r)} (n ${gap.rel.y2y[1].n}) | ${gread.verdict} |

| Session 11 own stat (residual on) | DESIGN 10.3 | Cache now (Session 11's n ${par.n}) | Diff | Raw y2y now |
|---|---|---|---|---|
${parT(par)}

The cache's own filter (n ${own.n} pitchers): ${own.rows.map((r) => r.metric + ' ' + f2(r.r)).join(', ')}.

**The census** (MLB 2025 pitcher-seasons, n ${n25}, 250+ batters faced; year to year on pitchers qualified in both seasons; SB = split-half within 2025, Spearman–Brown, games alternated by date; residual = the part the listed predictors don't explain; engine = seeds 7 and 8, ${E ? E.pop : 0} pitcher-seasons; 95% intervals in the JSON).

${hdr}
${M.map((m) => row(m[0])).filter(Boolean).join('\n')}

| Pair (2025, n ${n25}) | r | Disattenuated |
|---|---|---|
${pairs.map((s) => `| ${s.x} × ${s.y} | ${f2(s.r)} | ${f2(s.dis)} |`).join('\n')}

**Knuckleballs** (pitches; pitchers with any; pitchers at 10%+ of 100+ pitches; at 250+ BF): ${Object.entries(KN).map(([y, x]) => `${y}: ${x.pitches}; ${x.pitchers_any}; ${x.pitchers_10pct}; ${x.pitchers_10pct_250bf}`).join(' | ')}.

**Starters** (250+ BF and games started ≥ half of appearances; n ${ys.map((y) => y + ' ' + ST.n[y]).join(' / ')}${E ? '; engine ' + E.seasons.map((y) => y + ' ' + Es.n[y]).join(' / ') : ''}).

| 2025 starters (n ${sp25.n}) | MLB | Engine now |
|---|---|---|
| types thrown 5%+, mean [95%] | ${f2(sp25.size_mean)} [${sp25.size_ci.map(f2).join(', ')}] | ${E ? f2(Es.arsenal[E.seasons[0]].size_mean) : '—'} |
| size distribution (2 / 3 / 4 / 5 / 6 / 7+ types) | ${[2, 3, 4, 5, 6, 7].map((k) => f2(sp25.size_dist[k] || 0)).join(' / ')} | ${E ? [2, 3, 4, 5, 6, 7].map((k) => f2(Es.arsenal[E.seasons[0]].size_dist[k] || 0)).join(' / ') : '—'} |
| top pitch share, p5 / p50 / p95 | ${f2(sp25.top[5])} / ${f2(sp25.top[50])} / ${f2(sp25.top[95])} | ${E ? ['5', '50', '95'].map((p) => f2(Es.arsenal[E.seasons[0]].top[p])).join(' / ') : '—'} |
| fastball share (FF+SI+FC), p5 / p50 / p95 | ${f2(sp25.fb[5])} / ${f2(sp25.fb[50])} / ${f2(sp25.fb[95])} | ${E ? ['5', '50', '95'].map((p) => f2(Es.arsenal[E.seasons[0]].fb[p])).join(' / ') : '—'} |
| top pitch not a fastball | ${f2(sp25.top_not_fb)} [${sp25.top_not_fb_ci.map(f2).join(', ')}] (2024 ${f2(ST.arsenal['2024'].top_not_fb)}, 2026 ${f2(ST.arsenal['2026'].top_not_fb)}) | ${E ? f2(Es.arsenal[E.seasons[0]].top_not_fb) : '—'} |

| Fastball share by count (2025 starters, % of pitches; n pitches) | MLB [95%] | Engine now |
|---|---|---|
${cnt.map((c, i) => `| ${c.count} | ${f2(c.value)} [${c.ci.map(f2).join(', ')}] (n ${c.n}) | ${ec ? f2(ec[i].value) + ' (n ' + ec[i].n + ')' : '—'} |`).join('\n')}

Fastball share against fastball speed and ride (2025 starters; points per mph and per inch of the four-seam's induced vertical break; both on together; n ${sl.ff_on_both ? sl.ff_on_both[0].n : 0}; velocity and ride correlate r ${f2(sl.r_velo_ride)}, n ${sl.n_velo_ride}): four-seams alone ${sl.ff_on_both.map((b) => f2(b.b) + ' [' + b.ci.map(f2).join(', ') + '] per ' + b.per).join('; ')}; all fastballs (FF+SI+FC) ${sl.fb_on_both.map((b) => f2(b.b) + ' [' + b.ci.map(f2).join(', ') + '] per ' + b.per).join('; ')}. 2024 and 2026 (four-seams, both on): ${['2024', '2026'].map((y) => y + ' ' + (ST.slope[y].ff_on_both || []).map((b) => f2(b.b) + ' [' + b.ci.map(f2).join(', ') + '] (n ' + b.n + ')').join(', ')).join('; ')}. Engine now (velocity only; the engine cache has no break): ${E ? (Es.slope[E.seasons[0]].fb_on_velo || [{ b: nan, ci: [nan, nan], n: 0 }]).map((b) => f2(b.b) + ' [' + b.ci.map(f2).join(', ') + '] points per mph for all fastballs (n ' + b.n + ')').join('') : '—'}.

| Fastball share by the game's pitch count (2025 starters; n pitches) | MLB [95%] | Engine now |
|---|---|---|
${bins.map((c, i) => `| ${c.bin} | ${f2(c.value)}${c.ci ? ' [' + c.ci.map(f2).join(', ') + ']' : ''} (n ${c.n}) | ${eb && eb[i].n ? f2(eb[i].value) + ' (n ' + eb[i].n + ')' : '—'} |`).join('\n')}

Paired inside each starter-season (fastball-share change from the start's first 15 pitches, in points, per mph of fastball-speed drop; positive = leans on fastballs more when the velocity falls; 2025 | 2026): all starters ${sdr('2025', 'all')} | ${sdr('2026', 'all')}; top third by fastball speed ${sdr('2025', 'hard')} | ${sdr('2026', 'hard')}; bottom third ${sdr('2025', 'soft')} | ${sdr('2026', 'soft')}. Engine now (${E ? E.seasons[0] : ''}): all ${E ? sdrE(Es, E.seasons[0], 'all') : '—'}. Mean drop across the bins: ${dr('2025', 'all') ? f2(dr('2025', 'all').drop_mph) : '—'} mph, mean share change ${dr('2025', 'all') ? f2(dr('2025', 'all').share_change) : '—'} points.

**Definitions checked against Savant's own leaderboards** (2025, r over pitchers in both): ${Object.entries(VAL).map(([k, v]) => k + ' ' + f2(v.r) + ' (n ' + v.n + (v.exact !== undefined ? ', exact ' + f2(v.exact) : '') + ')').join(', ')}.

${TEXT.rest(gap)}

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache" (the lb files pit_, arsenal_, armangle_ too); then verify the hashes there
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run P1 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\`
`;
  const w = require('./report').write('P1', obj, brief);
  console.log('wrote ' + path.relative(path.join(__dirname, '..', '..', '..'), w.json) + ' and the brief; parity ' + gp.verdict + ' (largest miss ' + f2(par.max) + ', n ' + par.n + ')');
}
const sdrE = (Es, y, k) => { const d = Es.drop[y][k]; return d ? `${f2(d.b)} [${d.ci.map(f2).join(', ')}] (n ${d.n} starter-seasons)` : '—'; };
const TEXT = {
  answer: (P, par, own, KN, gap, ST, E) => `**Answer.** **Parity FAILS for one measure, so by stop rule 7 this is a stop** (the census below is still written, for the architect to read; trust the pipeline for pitchers only after the call on meatball %). On Session 11's own 144 pitchers six of the seven residual year-to-year r are within ±0.03 (fastball speed 0.88, off-speed whiff 0.57, chase 0.47, walk % 0.50, zone % 0.71, exit speed 0.48) but **meatball % is 0.20 against 0.29 (−0.09)**. It is not the cache: Session 11's own script (\`tools/realskills.js\` logic) run today on the same leaderboards, with no cache involved, gives 0.23 for meatball % (and 0.47 for chase), so Savant's meatball data has moved since Nov 21; and the cache's meatball % matches Savant's leaderboard at r 0.98 (after one flagged definition choice). G-KN **fails**: ${Object.values(KN).reduce((t, x) => t + x.pitches, 0)} knuckleballs in three seasons, 5 pitcher-seasons at 10%+. G-READ's first target **passes**: the off-speed chase minus fastball chase against spread is real (SD ${gap.dist.sd} pts, SB ${f2(gap.rel.half.r)}), against the engine's flatter ${E ? f2(E.metrics.gap.p[95] - E.metrics.gap.p[5]) + ' pts p5–p95 (MLB ' + f2(gap.dist.p[95] - gap.dist.p[5]) + ')' : ''}. Most pitcher measures are stable skills; the stable physical ones are near-perfect (SB ≥ 0.98); the skill rule's n ≥ 150 floor is met by the core measures (163 / 172 pairs) but not by most per-type measures (45–150 pairs; marked inconclusive).`,
  rest: (gap) => `**What it changes in Phase 2.**
- **The stop:** the architect decides whether the meatball miss is a data revision (Session 11's own script moves from 0.29 to 0.23 on today's file) and accepts parity with that noted, or not. Nothing else in the table misses.
- **Layer 1 ladders** (\`targets\` in \`P1.json\`, 2024–26 pooled pitcher-seasons, p5–p95 with n): every measure that is not a fail by the skill rule and keeps a residual split-half ≥ 0.25 (lower end > 0.10); the zone-mix shares (heart, chase, waste) and the physical measures by type are in it. Not a skill: expected wOBA on contact (SB 0.19, residual 0.08); exit speed against is (SB 0.60, residual 0.60) and walk % is a skill only through zone % and chase (residual SB 0.39).
- **Velocity, extension, arm angle, release height and side** are the most stable things a pitcher has (year to year 0.90–0.98); movement by type is just as stable (0.80–0.95) but only the four-seamer has 150+ pairs.
- **Gate 1's target (G-READ):** off-speed chase minus fastball chase against has p5 / p50 / p95 of ${gap.dist.p[5]} / ${gap.dist.p[50]} / ${gap.dist.p[95]} pts (n ${gap.dist.n} pitchers) and stays at 0.68 / 0.61 year to year; the engine's median is near 0.6 (MLB 7.7) and its p5–p95 width is 16.7 pts against MLB's 21.6, so it is centred too low and a little narrow. Gate 1 has to reproduce this spread without Deception.
- **Knuckleballs (G-KN):** too few to calibrate on (2024: one pitcher at 10%+, 1,056 pitches; 2025 and 2026: a few hundred at most); no calibration target.
- **Starters' arsenals:** 4.7 types thrown 5%+ on average (about 40 % of starters throw five, 32 % four, 16 % six); the top pitch is a fastball for about 90 % of starters (83 % in 2026, a rising share of sweeper and slider leads); fastballs are 39 / 55 / 71 % of starters' pitches (p5 / p50 / p95). The engine's starters have fewer types (4.1) and a top-not-fastball share of 19 %.
- **Why a starter throws more or fewer fastballs:** by count, MLB's fastball share is 60.7 % at 0-0, 93 % at 3-0 and 63 % at 3-2, and 42–48 % with two strikes (0-2 42.5 %); the engine is flat at 55–58 % in most counts (57 % at 0-2; 69 % at 3-0). Across starters, **fastball speed and ride do not change the total fastball share** (all fastballs: −0.13 points per mph, interval −0.74 to 0.48; −0.18 per inch of ride), but they change the mix: four-seam share rises about 1.7 points per mph and 1.9 per inch of ride with both on (n 161, intervals above 0; 2024 and 2026 agree), the sinker and cutter taking the rest. The engine's fastball share is also flat against speed (−0.04 per mph).
- **By the game's pitch count (for the owner's later talk):** MLB starters' fastball share falls from 61.6 % in pitches 1–15 to 56.7 % (16–30) and about 52–54 % after the 45th pitch; the engine stays at 57–58 % throughout. Paired inside the start, the fastball-share change per mph of velocity drop is 0.11 in 2025 (interval −0.29 to 0.46) and 0.42 in 2026 (0.06 to 0.74): a pitcher who loses speed leans toward fastballs a little, not away from them; hard throwers and soft throwers do not differ clearly (2025: 0.04 and 0.20, wide intervals). The mean drop is only 0.3 mph, so the within-start velocity signal is small.

**Claude's defaults (P1).**
- P1 streams the cache itself (two passes; the pitcher measures need extension, arm angle, spin, break and approach, which B1's \`tables.js\` does not sum); \`run tables\` is not needed. Halves alternate games by date as in B1. Nameless: only distributions and counts are kept.
- **Plate appearances** exclude truncated PAs (the third out on the bases ends the half-inning) beside B1's list: with that, PA matches Savant's leaderboard exactly for every pitcher (n 289). Walks include intentional walks.
- **Starters:** MLB's usual split, games started ≥ half of appearances, with 250+ batters faced; a start is a game whose first pitch by the pitcher came in the 1st inning with the pitcher's count at 0 (matches the leaderboard's games started at r 1.00, exact for 96 % of pitchers).
- **Meatball %: one definition choice, flagged.** The attack zone's heart matched Savant's meatball % only at r 0.79. The box 0.4 of the plate's half-width by 0.4 of the zone's half-height around its middle matched at r 0.98 (best of 49 boxes, 0.2–0.5 in steps of 0.05; chosen on agreement with Savant, not on parity, but the first parity run, which missed, was seen first). The first run with the heart box gave parity 0.17–0.20 too. The heart itself stays in the table as \`heart\`.
- **Off-speed whiff** is Session 11's arsenal version: the whiff % of each non-fastball type (100+ pitches) weighted by its pitches, needing over 200 such pitches; fastball = FF, SI, FC. Fastball speed = the mean of those three. Per-type measures need 100+ pitches of the type (50 in a half).
- **Parity sample:** Session 11's 144 pitchers are selected from the leaderboards' own filter (\`pit_\` 250+ PA, \`arsenal_\` non-fastball pitches > 200, both seasons); the cache's own filter gives 156 and about the same numbers (misses: chase −0.045, walk % +0.040, meatball −0.119). The gate uses Session 11's sample.
- **Skill verdict** has three states: pass, fail, and inconclusive when the values pass but an n is under 150 (the frozen rule's floor); the targets keep inconclusive ones. Residual predictors for measures Session 11 didn't have are in the JSON (\`resid.x\`). Hand-normalized: release side (positive = throwing side) and horizontal approach angle (sign flipped for left-handers); arm-side break is the cache's.
- **G-KN's rule** (the plan gives no number) was set after seeing the counts: at least 3 pitcher-seasons at 10%+ of 100+ pitches and at least 2,000 knuckleballs; it fails at 5 and 1,506. Another rule could pass; the counts are in the table.
- **G-READ's rule** (also Claude's default): split-half SB ≥ 0.25 with the interval's lower end above 0.10. Its value is a target, not a test of the engine.
- **Fastball share by count** pools starters' pitches, interval by bootstrap over starter-seasons; the paired pitch-count analysis uses start-bins with 10+ pitches and 5+ fastballs in both the bin and the start's first 15 pitches, bins of 15 (the last 106+), slope within pitcher, interval over starter-seasons. Seed ${SEED}, 1,000 resamples.

**Caveats.**
- The engine cache has no break, spin, extension, arm angle or approach columns, so the engine column covers velocity, zone mix, whiffs, chase, exit speed, ground balls, arsenal and counts only (265 pitcher-seasons, two engine leagues; split-half only). Engine fastball speed runs about 2 mph under MLB (median 91.9 against 93.8; four-seam 93.2 against 94.3).
- The 2026 season is whole; its y2y is 2025→26. Pairs: core measures 163 / 172 pitchers; four-seam measures 147 / 153; sinker 99 / 108; slider 88 / 98; changeup 89 / 98; cutter, sweeper, curve, splitter 45–70 or fewer (inconclusive or fail by n).
- Spin, break and approach by type are SB 0.98–1.00 because every pitch of a type carries them; these are near-physics measures, not noisy outcomes.
- xwOBA on contact is Savant's per-ball estimate averaged; no bat-side adjustment.
- Knuckleball samples are from a handful of pitchers each season; their swing, whiff and zone numbers are in the JSON (\`knuckleballs\`) with their n and should not be read as a distribution.
- Size: this file is about 400 lines (about 80 of them this brief's text and table writer), past the packets' 300 by prose and the writer, as B1; run time about 75 s for MLB plus the engine.`
};

module.exports = { run, M, S11, addP, gather, values, census, SEED };
