// Packet B3: the Raw Power trade-off, LOUD FLAG #2 (docs/overhaul/phase1-packets.md; plan sections 4.1, 4.3, 4.4).
// node tools/audit.js run B3 --cache=CACHE [--engine=ECACHE]   (run tables first, on both caches)
// What a faster bat costs: across batters (B1's tables), swing to swing within a batter (the effort slope) and with two strikes,
// on MLB 2024-26 and the engine (A5's cache, the same code). Writes tools/lib/audit/out/B3.json and docs/overhaul/briefs/B3.md.
// The restraint (Part 2): nothing here relates bat speed to launch angle, pull, HR per fly ball, or squared-up outside the
// collision formula; swing length is described only. Nameless: slopes, distributions and counts.
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const T = require('./tables');
const cache = require('./cache');
const B1 = require('./B1');

const SEED = 20261212, REPS = 1000, MLB = ['2024', '2025', '2026'];
const ZONES = ['heart', 'shadowIn', 'shadowOut', 'chase', 'waste'];
const COLS = ['game_pk', 'game_date', 'batter', 'strikes', 'pitch_type', 'release_speed', 'zone', 'swing', 'whiff', 'bunt',
  'inplay', 'bat_speed', 'miss_distance', 'launch_speed', 'events', 'intercept_ball_minus_batter_pos_y_inches'];
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const NOT_AB = /walk|hit_by_pitch|^sac_|catcher_interf/;
const TB = { single: 1, double: 2, triple: 3, home_run: 4 };
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const r2 = (x) => (Number.isFinite(x) ? Math.round(x * 100) / 100 : null);
const mapP = (q) => Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r2(v)]));
const nan = NaN;

// One season's swings and PAs, then each batter's competitive swings (tables.js's rule), bat-speed mean and SD, and halves.
async function season(dir, y) {
  const sw = [], pas = [], games = {};
  await cache.each(dir, (r) => {
    const b = r.batter; (games[b] = games[b] || {})[r.game_pk] = r.game_date;
    if (r.events && !NOT_PA.test(r.events)) {
      const ab = !NOT_AB.test(r.events), h = TB[r.events] || 0;
      pas.push({ b, g: r.game_pk, two: r.strikes === 2 ? 1 : 0, k: /^strikeout/.test(r.events) ? 1 : 0, ab: ab ? 1 : 0, h: h ? 1 : 0, tb: h });
    }
    if (r.swing !== 1 || r.bunt) return;
    const z = ZONES.indexOf(r.zone); if (z < 0) return;
    const t = r.pitch_type, cls = T.FB.has(t) ? 0 : T.BRK.has(t) ? 1 : 2, bs = Number.isFinite(r.bat_speed) ? r.bat_speed : nan;
    const wh = r.whiff === 1 ? 1 : 0, ev = r.launch_speed;
    const f = !wh && Number.isFinite(ev) && Number.isFinite(bs) && Number.isFinite(r.release_speed) ? ev / (1.23 * bs + 0.23 * r.release_speed) : nan;
    sw.push({ b, g: r.game_pk, cell: z * 3 + cls, two: r.strikes === 2 ? 1 : 0, bs, wh, miss: wh && Number.isFinite(r.miss_distance) ? r.miss_distance : nan,
      sq: Number.isFinite(f) ? (f >= 0.8 ? 1 : 0) : nan, ev: !wh && r.inplay === 1 && Number.isFinite(ev) ? ev : nan,
      dep: !wh && Number.isFinite(r.intercept_ball_minus_batter_pos_y_inches) ? r.intercept_ball_minus_batter_pos_y_inches : nan });
  }, { cols: COLS, years: [+y] });
  const half = {}; for (const b in games) { const g = games[b]; Object.keys(g).sort((p, q) => (g[p] < g[q] ? -1 : g[p] > g[q] ? 1 : p - q)).forEach((pk, i) => { half[b + ':' + pk] = i % 2; }); }
  const by = {}; for (const s of sw) if (Number.isFinite(s.bs)) (by[s.b] = by[s.b] || []).push(s.bs);
  const bat = {};
  for (const b in by) {
    const a = by[b].slice().sort((p, q) => p - q), p10 = a[Math.min(a.length - 1, Math.ceil(0.1 * a.length) - 1)];
    bat[b] = { p10, comp: [] };
  }
  for (const s of sw) { s.hf = half[s.b + ':' + s.g]; const e = bat[s.b]; s.comp = !!e && Number.isFinite(s.bs) && (s.bs >= e.p10 || (s.ev >= 90 && s.bs >= 60)); if (s.comp) e.comp.push(s.bs); }
  for (const b in bat) { const e = bat[b]; e.n = e.comp.length; e.mean = e.n ? S.mean(e.comp) : nan; e.sd = e.n > 2 ? S.sd(e.comp) : nan; delete e.comp; }
  const dm = {}; for (const s of sw) if (Number.isFinite(s.dep)) { const d = (dm[s.b] = dm[s.b] || [0, 0]); d[0] += s.dep; d[1]++; }
  for (const s of sw) { const e = bat[s.b]; s.z = e && e.sd > 0 ? (s.bs - e.mean) / e.sd : nan; s.dbin = Number.isFinite(s.dep) ? Math.max(0, Math.min(5, Math.floor((s.dep - dm[s.b][0] / dm[s.b][1]) / 3) + 3)) : -1; }
  for (const p of pas) p.hf = half[p.b + ':' + p.g];
  return { y, sw, pas, bat, q: (b) => bat[b] && bat[b].n >= 300 };
}

// Within-group slope of y on x, summed per batter: Map batter -> { sxy, sxx, n }. Groups: the batter alone (raw), or the batter
// x attack zone x pitch class x two strikes (adjusted: the same pitch situation, so only the swing's own bat speed varies).
function within(rows, x, y, grp) {
  const G = new Map(), B = new Map();
  for (const r of rows) { const k = grp(r); let s = G.get(k); if (!s) G.set(k, (s = { n: 0, x: 0, y: 0 })); s.n++; s.x += x(r); s.y += y(r); }
  for (const r of rows) {
    const s = G.get(grp(r)); if (s.n < 2) continue; const dx = x(r) - s.x / s.n, dy = y(r) - s.y / s.n;
    let e = B.get(r.b); if (!e) B.set(r.b, (e = { sxy: 0, sxx: 0, n: 0 })); e.sxy += dx * dy; e.sxx += dx * dx; e.n++;
  }
  return B;
}
function pooled(B, rng) { // the pooled slope and its 95% interval, resampling batters
  const L = [...B.values()].filter((e) => e.sxx > 0), f = (ix) => { let a = 0, c = 0; for (const i of ix) { a += L[i].sxy; c += L[i].sxx; } return a / c; };
  const bt = S.bootstrap(L.length, f, rng, { reps: REPS });
  return { b: r3(bt.est), ci: bt.ci.map(r3), n: L.length, swings: L.reduce((t, e) => t + e.n, 0) };
}
const G_RAW = (r) => r.b, G_ADJ = (r) => r.b * 32 + r.cell * 2 + r.two, G_TWO = (r) => r.b * 16 + r.cell, G_DEP = (r) => G_ADJ(r) * 8 + r.dbin;
const OUT = [ // the effort outcomes: [id, label, unit, row filter, value]
  ['whiff', 'P(whiff | swing)', 'pts of %', () => true, (r) => 100 * r.wh],
  ['miss', 'miss distance on whiffs', 'in', (r) => Number.isFinite(r.miss), (r) => r.miss],
  ['sq', 'P(squared up | contact), B1 definition (provisional)', 'pts of %', (r) => Number.isFinite(r.sq), (r) => 100 * r.sq],
  ['ev', 'exit speed, balls in play', 'mph', (r) => Number.isFinite(r.ev), (r) => r.ev],
];
const ZE = [-4, -2, -1.5, -1, -0.5, 0, 0.5, 1, 1.5, 2, 4];

// The effort slope (per SD of the batter's own bat speed, and per mph), raw and adjusted, plus fastballs in the heart only.
function effort(D, rng) {
  const rows = D.sw.filter((s) => s.comp && D.q(s.b) && Number.isFinite(s.z)), out = {};
  for (const [id, , , ok, val] of OUT) {
    const R = rows.filter(ok), z = (r) => r.z, mph = (r) => r.bs;
    out[id] = { raw: pooled(within(R, z, val, G_RAW), rng), adj: pooled(within(R, z, val, G_ADJ), rng), mph: pooled(within(R, mph, val, G_ADJ), rng),
      fbHeart: pooled(within(R.filter((r) => r.cell === 0), z, val, G_ADJ), rng) };
    if (id === 'sq' || id === 'ev') out[id].timed = pooled(within(R.filter((r) => r.dbin >= 0), z, val, G_DEP), rng); // contact depth held fixed too
  }
  const cb = {}; for (const r of rows) { const c = (cb[r.cell] = cb[r.cell] || { n: 0, s: 0 }); c.n++; c.s += r.bs - D.bat[r.b].mean; } // bat speed by situation
  const zs = rows.map((r) => r.z), bin = (v) => { let i = 0; while (i < ZE.length - 2 && v >= ZE[i + 1]) i++; return v < ZE[0] || v > ZE[ZE.length - 1] ? -1 : i; };
  const cells = ZE.slice(1).map(() => OUT.map(() => ({ n: 0, s: 0 })));
  for (const r of rows) { const i = bin(r.z); if (i < 0) continue; OUT.forEach(([, , , ok, val], j) => { if (ok(r)) { cells[i][j].n++; cells[i][j].s += val(r); } }); }
  const sds = Object.values(D.bat).filter((e) => e.n >= 300).map((e) => e.sd);
  return { out, n: new Set(rows.map((r) => r.b)).size, swings: rows.length, zq: mapP(S.quantiles(zs, [1, 5, 50, 95, 99])), zmax: r2(zs.reduce((m, v) => Math.max(m, v), -Infinity)),
    sdq: mapP(S.quantiles(sds, [5, 25, 50, 75, 95])), sdn: sds.length, cellBs: ZONES.map((_, z) => [0, 1, 2].map((c) => (cb[z * 3 + c] ? r2(cb[z * 3 + c].s / cb[z * 3 + c].n) : null))),
    cellN: ZONES.map((_, z) => [0, 1, 2].map((c) => (cb[z * 3 + c] ? cb[z * 3 + c].n : 0))), bins: { values: cells.map((c) => c.map((x) => (x.n ? r2(x.s / x.n) : null))), n: cells.map((c) => c.map((x) => x.n)) } };
}

// Two strikes: the adjusted difference (two strikes minus fewer, same batter, zone and pitch class), league and per hitter.
function twoStrike(D, rng) {
  const rows = D.sw.filter((s) => D.q(s.b)), out = {};
  const outs = [['bs', 'bat speed, every swing', 'mph', (r) => Number.isFinite(r.bs), (r) => r.bs],
    ['bsComp', 'bat speed, competitive swings', 'mph', (r) => r.comp, (r) => r.bs]].concat(OUT);
  for (const [id, , , ok, val] of outs) out[id] = pooled(within(rows.filter(ok), (r) => r.two, val, G_TWO), rng);
  const lg = (two) => { const R = rows.filter((r) => r.two === two); const B = R.filter((r) => Number.isFinite(r.bs));
    return { swings: R.length, bs: r2(S.mean(B.map((r) => r.bs))), whiff: r2(100 * S.mean(R.map((r) => r.wh))) }; };
  // per hitter, each half and the season: the adjusted bat-speed drop and whiff change, two-strike K % and ISO
  const per = (sel) => {
    const R = rows.filter(sel), v = {};
    for (const [k, ok, val] of [['drop', (r) => Number.isFinite(r.bs), (r) => r.bs], ['gain', () => true, (r) => 100 * r.wh]]) {
      const n2 = {}; for (const r of R) if (r.two && ok(r)) n2[r.b] = (n2[r.b] || 0) + 1;
      for (const [b, e] of within(R.filter(ok), (r) => r.two, val, G_TWO)) if (n2[b] >= 30 && e.sxx > 0) (v[b] = v[b] || {})[k] = e.sxy / e.sxx;
    }
    return v;
  };
  const pa = (sel) => { const a = {}; for (const p of D.pas) { if (!sel(p)) continue; const e = (a[p.b] = a[p.b] || [{ pa: 0, k: 0, ab: 0, h: 0, tb: 0 }, { pa: 0, k: 0, ab: 0, h: 0, tb: 0 }])[p.two];
    e.pa++; e.k += p.k; e.ab += p.ab; e.h += p.h; e.tb += p.tb; } return a; };
  const rates = (a, min) => { const v = {}; for (const b in a) { const [o, t] = a[b]; if (o.pa + t.pa < min || t.ab < 20 || o.ab < 20) continue;
    v[b] = { k2: 100 * t.k / t.pa, iso2: (t.tb - t.h) / t.ab, iso0: (o.tb - o.h) / o.ab }; v[b].isoDrop = v[b].iso2 - v[b].iso0; } return v; };
  const all = pa(() => true), L = [0, 1].map((t) => Object.values(all).reduce((s, e) => { for (const k in s) s[k] += e[t][k]; return s; }, { pa: 0, k: 0, ab: 0, h: 0, tb: 0 }));
  const league = L.map((e) => ({ pa: e.pa, k: r2(100 * e.k / e.pa), iso: r3((e.tb - e.h) / e.ab), avg: r3(e.h / e.ab) }));
  const merge = (a, b) => { for (const k in b) a[k] = Object.assign(a[k] || {}, b[k]); return a; };
  const hit = merge(per(() => true), rates(all, 250)), halves = [0, 1].map((h) => merge(per((r) => r.hf === h), rates(pa((p) => p.hf === h), 100)));
  return { out, lg: [lg(0), lg(1)], league, hit, halves, n: new Set(rows.map((r) => r.b)).size };
}

// Across batters (B1's tables and definitions): each cost per mph of mean bat speed, alone and with attack angle held fixed.
const ACROSS = ['whiff', 'zone_contact', 'miss_dist', 'sq_contact', 'la_sd', 'ev', 'ev_p90'];
function across(tab, ys, rng) { // ys: one season, or several pooled (the engine's)
  const need = ['bat_speed', 'attack_angle', 'swing_length', ...ACROSS], M = B1.M.filter((m) => need.includes(m[0])), rows = [];
  for (const y of [].concat(ys)) for (const id in tab.seasons[y].batter) { const a = tab.seasons[y].batter[id].all; if (!((a.pa || 0) >= 250 || (a.cSw || 0) >= 300)) continue;
    const v = Object.fromEntries(M.map((m) => [m[0], m[4](a, { half: false })])); if (Number.isFinite(v.bat_speed)) rows.push(v); }
  const res = { n: rows.length, len: null, m: {} }, ok = (ks) => rows.filter((v) => ks.every((k) => Number.isFinite(v[k])));
  const L = ok(['swing_length']); if (L.length >= 30) res.len = { r: r3(S.corr(L.map((v) => v.bat_speed), L.map((v) => v.swing_length))), n: L.length };
  for (const k of ACROSS) {
    const R = ok([k]); if (R.length < 30) continue; const Y = R.map((v) => v[k]), X = R.map((v) => v.bat_speed);
    const fit = (ix) => S.olsFit(ix.map((i) => Y[i]), ix.map((i) => [X[i]])).b[1], bt = S.bootstrap(R.length, fit, rng, { reps: REPS });
    const e = { b: r3(bt.est), ci: bt.ci.map(r3), r: r3(S.corr(X, Y)), n: R.length, sdY: r3(S.sd(Y)), sdX: r3(S.sd(X)) };
    const A = ok([k, 'attack_angle']);
    if (A.length >= 30) {
      const Ya = A.map((v) => v[k]), Xa = A.map((v) => [v.bat_speed, v.attack_angle]);
      const f2 = (ix) => S.olsFit(ix.map((i) => Ya[i]), ix.map((i) => Xa[i])).b[1], b2 = S.bootstrap(A.length, f2, rng, { reps: REPS });
      e.aaFixed = { b: r3(b2.est), ci: b2.ci.map(r3), partial: r3(S.partial(A.map((v) => v.bat_speed), Ya, A.map((v) => [v.attack_angle]))), n: A.length };
    }
    res.m[k] = e;
  }
  return res;
}

// Per-hitter reliability (split-half SB within a season, year to year) and the trade-off's relations, from twoStrike()'s rows.
function reliab(TS, rng) {
  const ks = ['drop', 'gain', 'k2', 'iso2', 'isoDrop'], out = {};
  const pair = (a, b, k) => { const ids = Object.keys(a).filter((id) => b[id] && Number.isFinite(a[id][k]) && Number.isFinite(b[id][k])); return [ids.map((id) => a[id][k]), ids.map((id) => b[id][k])]; };
  const boot = (a, b, sb) => { if (a.length < 30) return null; const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
    const bt = S.bootstrap(a.length, f, rng, { reps: REPS }); return { r: r3(bt.est), ci: bt.ci.map(r3), n: a.length }; };
  for (const k of ks) {
    out[k] = { half: {}, y2y: [] };
    for (const y in TS) { const [a, b] = pair(TS[y].halves[0], TS[y].halves[1], k); out[k].half[y] = boot(a, b, true); }
    for (let i = 0; i + 1 < MLB.length; i++) { if (!TS[MLB[i]] || !TS[MLB[i + 1]]) continue; const [a, b] = pair(TS[MLB[i]].hit, TS[MLB[i + 1]].hit, k); const e = boot(a, b, false); if (e) out[k].y2y.push(Object.assign({ from: +MLB[i], to: +MLB[i + 1] }, e)); }
  }
  return out;
}
function relate(TS, tab, y, rng) { // 2025: the drop against mean bat speed, the whiff change, two-strike K % and the ISO change
  const side = tab.seasons[y].batter, H = TS[y].hit, bsMean = (id) => (side[id] ? side[id].all.bsS / side[id].all.bsN : nan);
  const P = [['drop', 'bat_speed'], ['drop', 'gain'], ['drop', 'k2'], ['drop', 'isoDrop'], ['gain', 'k2'], ['bat_speed', 'k2'], ['bat_speed', 'isoDrop']];
  return P.map(([a, b]) => { const v = (id, k) => (k === 'bat_speed' ? bsMean(id) : H[id][k]);
    const ids = Object.keys(H).filter((id) => Number.isFinite(v(id, a)) && Number.isFinite(v(id, b)));
    const A = ids.map((id) => v(id, a)), B = ids.map((id) => v(id, b)), bt = S.bootstrap(ids.length, (ix) => S.corr(ix.map((i) => A[i]), ix.map((i) => B[i])), rng, { reps: REPS });
    return { x: a, y: b, r: r3(bt.est), ci: bt.ci.map(r3), n: ids.length }; });
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), tab = T.load(o.cache), R = { eff: {}, ts: {}, acr: {} };
  for (const y of MLB) { const D = await season(o.cache, y); R.eff[y] = effort(D, rng); R.ts[y] = twoStrike(D, rng); R.acr[y] = across(tab, y, rng); }
  R.rel = reliab(R.ts, rng); R.relate = relate(R.ts, tab, '2025', rng);
  if (o.engine) {
    const etab = T.load(o.engine), ys = Object.keys(etab.seasons).sort(), D = { y: ys.join('+'), sw: [], pas: [], bat: {} };
    for (const y of ys) { const d = await season(o.engine, y), off = (+y - 2000) * 1e6; // batter IDs re-keyed per season (new leagues)
      for (const s of d.sw) { s.b += off; D.sw.push(s); } for (const p of d.pas) { p.b += off; D.pas.push(p); } for (const b in d.bat) D.bat[+b + off] = d.bat[b]; }
    D.q = (b) => D.bat[b] && D.bat[b].n >= 300;
    R.E = { seasons: ys, eff: effort(D, rng), ts: twoStrike(D, rng), acr: across(etab, ys, rng) };
    R.E.rel = reliab({ E: R.E.ts }, rng);
  }
  return write(o, R);
}

// ---- the JSON and the brief ----
const inside = (v, ci) => Number.isFinite(v) && ci && v >= ci[0] && v <= ci[1];
const f2 = (x) => (x === null || x === undefined || !Number.isFinite(x) ? '—' : x.toFixed(2));
const sg = (x) => (Number.isFinite(x) ? (x >= 0 ? '+' : '−') + Math.abs(x).toFixed(2) : '—');
const est = (e) => (e ? `${sg(e.b)} [${sg(e.ci[0])}, ${sg(e.ci[1])}]` : '—');
function gates(R) {
  const E = R.E, mk = (id, question, rule, pick, eng, consequence) => {
    const m = (y) => pick(y), ok = (y) => m(y).every((e, i) => inside(eng[i], e.ci));
    const v25 = ok('2025'), v26 = ok('2026');
    return { id, question, rule, value: eng.length === 1 ? eng[0] : eng, n: m('2025')[0].n, mlb: { 2025: m('2025'), 2026: m('2026') }, season: 2025,
      verdict: v25 ? 'pass' : 'fail', replicated: v25 === v26, verdict2026: v26 ? 'pass' : 'fail', consequence };
  };
  const G = [
    mk('G-RP-effort', 'SWING.effort: is the engine\'s swing-to-swing cost of a harder swing MLB\'s size?',
      'the engine\'s within-batter slope of P(whiff | swing) per SD of the swing\'s own bat speed (adjusted: same batter, attack zone, pitch class, two strikes or not) inside MLB 2025\'s 95% interval (batters, 300+ competitive swings)',
      (y) => [R.eff[y].out.whiff.adj], [E.eff.out.whiff.adj.b], 'fail: refit SWING.effort to the MLB slope (Phase 2, Layer 1); pass: keep 0.5'),
    mk('G-RP-speedCost', 'SWING.speedCost: does a faster average bat cost MLB\'s whiffs across hitters?',
      'the engine\'s across-batter slope of whiffs per swing on mean bat speed (points of % per mph) inside MLB 2025\'s 95% interval (batter-seasons, B1\'s filter)',
      (y) => [R.acr[y].m.whiff], [E.acr.m.whiff.b], 'fail: refit speedCost together with players.js GEN.hitLinks contact,rawPower (both set this slope); pass: keep'),
    mk('G-RP-barrelCost', 'SWING.barrelCost: does a faster average bat add MLB\'s exit speed across hitters?',
      'the engine\'s across-batter slope of mean exit speed (balls in play) on mean bat speed (mph per mph) inside MLB 2025\'s 95% interval',
      (y) => [R.acr[y].m.ev], [E.acr.m.ev.b], 'fail: refit barrelCost to the slope (with speedCost); pass: keep 0.0035'),
    mk('G-RP-twoStrike', 'SWING.twoStrike: are the two-strike bat-speed drop and accuracy gain MLB\'s size?',
      'both the engine\'s adjusted two-strike bat-speed change (mph, every swing) and whiff change (points of %) inside MLB 2025\'s 95% intervals (same batter, attack zone and pitch class)',
      (y) => [R.ts[y].out.bs, R.ts[y].out.whiff], [E.ts.out.bs.b, E.ts.out.whiff.b], 'fail: refit twoStrike [spread share, mph] to the adjusted drop and gain; pass: keep [0.80, 2]'),
  ];
  const all = G.every((g) => g.verdict === 'pass');
  G.unshift({ id: 'G-RP', question: 'Raw Power\'s costs: are the effort, accuracy and barrel costs MLB\'s size?', rule: 'all four of G-RP-effort, -speedCost, -barrelCost, -twoStrike pass',
    value: G.filter((g) => g.verdict === 'pass').length, n: 4, season: 2025, verdict: all ? 'pass' : 'fail', replicated: all === G.every((g) => g.verdict2026 === 'pass'),
    consequence: 'which knobs Phase 2 refits: ' + (G.filter((g) => g.verdict === 'fail').map((g) => g.id.slice(5)).join(', ') || 'none') });
  return G;
}

function write(o, R) {
  const E = R.E, ms = Date.now() - o.t0, G = gates(R), yy = (y) => y.slice(2), built = new Date().toISOString().slice(0, 10);
  const pops = [];
  for (const y of MLB) pops.push({ id: 'eff' + yy(y), unit: 'batter-season', filter: y + ', 300+ competitive swings (within-batter slopes, two strikes)', n: R.eff[y].n },
    { id: 'acr' + yy(y), unit: 'batter-season', filter: y + ', 250+ PA or 300+ competitive swings, bat speed known (B1\'s)', n: R.acr[y].n });
  if (E) pops.push({ id: 'effE', unit: 'batter-season', filter: 'engine seasons ' + E.seasons.join(', ') + ' (seeds 7, 8) pooled, 300+ competitive swings', n: E.eff.n },
    { id: 'acrE', unit: 'batter-season', filter: 'engine seasons pooled, B1\'s filter', n: E.acr.n });
  const H = R.ts['2025'].hit, dq = (k) => { const v = Object.values(H).map((e) => e[k]).filter(Number.isFinite); return { n: v.length, p: mapP(S.quantiles(v, [5, 25, 50, 75, 95])) }; };
  const SKILL = (k) => { const r = R.rel[k], h = r.half['2025']; return h && r.y2y.length === 2 && h.r >= 0.4 && h.ci[0] > 0.15 && h.n >= 150 && r.y2y.every((x) => x.r >= 0.3 && x.ci[0] > 0.15 && x.n >= 150) ? 'pass' : 'fail'; };
  const HIT = [['drop', 'a hitter\'s two-strike bat-speed change, adjusted (mph; negative = shortens)', 'mph'], ['gain', 'a hitter\'s two-strike whiff change, adjusted (points of %)', 'pts'],
    ['k2', 'strikeouts per PA that reached two strikes', '%'], ['iso2', 'ISO on PAs that reached two strikes', 'ISO'], ['isoDrop', 'ISO with two strikes minus ISO before (per hitter)', 'ISO']];
  const metrics = {
    bat_sd_within: { def: 'SD of a batter\'s competitive-swing bat speed within the season (the engine\'s SWING.batSd, here after the competitive filter)', unit: 'mph', rating: 'Raw Power', pop: 'eff25',
      dist: { n: R.eff['2025'].sdn, p: R.eff['2025'].sdq }, ladder: Object.fromEntries(MLB.map((y) => [y, { n: R.eff[y].sdn, p: R.eff[y].sdq }])), engine: E ? { n: E.eff.sdn, p: E.eff.sdq } : null },
    bat_z: { def: 'a competitive swing\'s bat speed as a z-score against the batter\'s own season mean and SD (the engine caps it at SWING.batCap)', unit: 'SD', rating: 'Raw Power', pop: 'eff25',
      dist: { n: R.eff['2025'].swings, p: R.eff['2025'].zq, max: R.eff['2025'].zmax }, engine: E ? { n: E.eff.swings, p: E.eff.zq, max: E.eff.zmax } : null },
  };
  for (const [k, def, unit] of HIT) metrics['two_' + k] = { def, unit, rating: k === 'drop' || k === 'gain' ? 'two-strike approach (Session 68 C5, nothing decided)' : 'none', pop: 'eff25', dist: dq(k),
    rel: R.rel[k], skill: { rule: 'split-half SB >= 0.40 and every year-to-year r >= 0.30, n >= 150, interval lower ends > 0.15', verdict: SKILL(k) }, engine: E ? { half: E.rel[k].half.E } : null };
  const relations = [];
  for (const [id, label, unit] of OUT) relations.push({ id: 'effort_' + id, y: label, x: 'the swing\'s bat-speed z (per SD) and bat speed (mph), within batter', unit: unit + ' per SD (mph: per mph)',
    method: 'pooled within-group OLS slope; raw: groups = batter; adj: batter x attack zone x pitch class x two strikes; timed: adj x contact-depth bin (3 in, around the batter\'s mean); fbHeart: FF SI FC in the heart only; 95% interval resampling batters',
    seasons: Object.fromEntries(MLB.map((y) => [y, R.eff[y].out[id]])), engine: E ? E.eff.out[id] : null });
  for (const k of ACROSS) relations.push({ id: 'across_' + k, y: k + ' (B1\'s definition)', x: 'mean bat speed, competitive swings (mph)', method: 'OLS slope per mph and r; aaFixed: with mean attack angle as a second predictor (slope and partial r); 95% interval resampling batter-seasons',
    seasons: Object.fromEntries(MLB.map((y) => [y, R.acr[y].m[k] || null])), engine: E && E.acr.m[k] ? E.acr.m[k] : null });
  const TWO = [['bs', 'bat speed, every swing', 'mph'], ['bsComp', 'bat speed, competitive swings', 'mph']].concat(OUT.map((x) => [x[0], x[1], x[2]]));
  for (const [k, label, unit] of TWO) relations.push({ id: 'two_' + k, y: label, x: 'two strikes (1) against fewer (0)', unit, method: 'pooled within-group difference; groups = batter x attack zone x pitch class; 95% interval resampling batters',
    seasons: Object.fromEntries(MLB.map((y) => [y, R.ts[y].out[k]])), engine: E ? E.ts.out[k] : null });
  relations.push({ id: 'two_league', method: 'PAs by the count on their last pitch: [0] ended before two strikes, [1] reached two strikes; K % of PAs, ISO and AVG per AB (unadjusted)',
    seasons: Object.fromEntries(MLB.map((y) => [y, R.ts[y].league.map((e) => Object.assign({ n: e.pa }, e))])), engine: E ? E.ts.league.map((e) => Object.assign({ n: e.pa }, e)) : null },
  { id: 'two_swings_league', method: 'mean bat speed and whiff % of swings, fewer than two strikes [0] and two strikes [1], unadjusted', seasons: Object.fromEntries(MLB.map((y) => [y, R.ts[y].lg.map((e) => Object.assign({ n: e.swings }, e))])),
    engine: E ? E.ts.lg.map((e) => Object.assign({ n: e.swings }, e)) : null },
  { id: 'two_hitter_pairs', pop: 'eff25', method: 'Pearson r across hitters, 2025, 95% interval resampling hitters (bat_speed = mean competitive bat speed)', rows: R.relate },
  { id: 'swing_length', method: 'described only (the restraint): r of mean swing length with mean bat speed', seasons: Object.fromEntries(MLB.map((y) => [y, R.acr[y].len])) });
  const zt = (e, id) => ({ id, cell: 'competitive swings binned by bat-speed z: P(whiff | swing) %, miss distance on whiffs (in), P(squared up | contact) % (provisional), exit speed in play (mph); raw rates',
    rows: { label: 'bat-speed z (batter\'s own SD)', edges: ZE }, cols: { label: 'outcome', keys: OUT.map((x) => x[0]) }, values: e.bins.values, n: e.bins.n });
  const ct = (e, id) => ({ id, cell: 'mean bat speed minus the batter\'s own mean (mph), competitive swings', rows: { label: 'attack zone', keys: ZONES }, cols: { label: 'pitch class', keys: ['fastball', 'breaking', 'other off-speed'] }, values: e.cellBs, n: e.cellN });
  const tables = [zt(R.eff['2025'], 'effort_bins_2025'), ct(R.eff['2025'], 'bat_speed_by_situation_2025')].concat(E ? [zt(E.eff, 'effort_bins_engine'), ct(E.eff, 'bat_speed_by_situation_engine')] : []);
  const e25 = R.eff['2025'].out, a25 = R.acr['2025'].m, t25 = R.ts['2025'].out;
  const sl = (id, rating, stat, per, e, pop) => ({ id, layer: 1, rating, kind: 'slope', stat, pop, slope: { per, value: e.b, ci: e.ci, n: e.n } });
  const targets = [
    { id: 'L1.raw_power.batSd', layer: 1, rating: 'Raw Power', kind: 'ladder', stat: 'within-batter SD of competitive-swing bat speed, mph', pop: 'eff25', n: R.eff['2025'].sdn, p: R.eff['2025'].sdq },
    { id: 'L1.raw_power.batCap', layer: 1, rating: 'Raw Power', kind: 'ladder', stat: 'competitive swing bat-speed z (own SD): its upper tail', pop: 'eff25', n: R.eff['2025'].swings, p: R.eff['2025'].zq },
    sl('L1.raw_power.effort.whiff', 'Raw Power', 'within-batter P(whiff | swing), adjusted', 'SD of the swing\'s bat speed', e25.whiff.adj, 'eff25'),
    sl('L1.raw_power.effort.sq_timed', 'Raw Power', 'within-batter P(squared up | contact), adjusted and contact depth held fixed (provisional: B1\'s squared-up)', 'SD', e25.sq.timed, 'eff25'),
    sl('L1.raw_power.effort.ev', 'Raw Power', 'within-batter exit speed on balls in play, adjusted (collision: how much of a harder swing reaches the ball)', 'mph of the swing\'s bat speed', e25.ev.mph, 'eff25'),
    sl('L1.raw_power.speedCost.whiff', 'Raw Power', 'across batters, whiffs per swing (%)', 'mph of mean bat speed', a25.whiff, 'acr25'),
    sl('L1.raw_power.speedCost.zone_contact', 'Raw Power', 'across batters, zone contact (%)', 'mph', a25.zone_contact, 'acr25'),
    sl('L1.raw_power.speedCost.miss_dist', 'Raw Power', 'across batters, miss distance on whiffs (in)', 'mph', a25.miss_dist, 'acr25'),
    sl('L1.raw_power.speedCost.sq_contact', 'Raw Power', 'across batters, squared-up per contact (%; provisional)', 'mph', a25.sq_contact, 'acr25'),
    sl('L1.raw_power.speedCost.la_sd', 'Raw Power', 'across batters, launch-angle SD (deg), attack angle held fixed', 'mph', a25.la_sd.aaFixed, 'acr25'),
    sl('L1.raw_power.barrelCost.ev', 'Raw Power', 'across batters, mean exit speed in play (mph)', 'mph', a25.ev, 'acr25'),
    sl('L1.raw_power.barrelCost.ev_p90', 'Raw Power', 'across batters, 90th-percentile exit speed (mph)', 'mph', a25.ev_p90, 'acr25'),
    sl('L1.raw_power.twoStrike.bat', 'Raw Power', 'two-strike bat-speed change, adjusted, every swing', 'two strikes', t25.bs, 'eff25'),
    sl('L1.raw_power.twoStrike.whiff', 'Raw Power', 'two-strike whiff change (points of %), adjusted', 'two strikes', t25.whiff, 'eff25'),
    sl('L1.raw_power.twoStrike.ev', 'Raw Power', 'two-strike exit-speed change in play, adjusted', 'two strikes', t25.ev, 'eff25'),
    { id: 'L1.two_strike.league', layer: 1, rating: 'two strikes', kind: 'table', stat: 'K % of PAs reaching two strikes, ISO before / after reaching two strikes', pop: 'eff25',
      n: R.ts['2025'].league[1].pa, value: R.ts['2025'].league[1].k, iso: [R.ts['2025'].league[0].iso, R.ts['2025'].league[1].iso] },
  ];
  const obj = { schema: 'b3-audit/1', packet: 'B3', title: 'The Raw Power trade-off (LOUD FLAG #2)', built,
    code: { commit: o.commit, command: 'node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run tables --cache=$ECACHE; node tools/audit.js run B3 --cache=$CACHE --engine=$ECACHE' },
    inputs: { sets: ['sc2024', 'sc2025', 'sc2026'], manifest: cache.manifestHash(o.cache), engine: o.engine ? cache.manifestHash(o.engine) : null, seed: SEED, reps: REPS },
    populations: pops, metrics, relations, tables, targets, gates: G,
    notes: ['n counts batters (or batter-seasons) unless a field says swings or PAs; slopes carry both where both apply.',
      'Squared-up is B1\'s definition (EV >= 0.8 x (1.23 bat speed + 0.23 pitch speed)), which matches Savant\'s leaderboard only at r 0.83: every squared-up number here is provisional until B2 settles the definition.',
      'The restraint (Part 2, LOUD FLAG #2): nothing here relates bat speed to launch angle, pull or HR per fly ball; squared-up and launch spread appear only as costs; swing length is described only.',
      'Engine values: measured on A5\'s cache (seeds 7, 8) with this same code, not from tools/lib/value.js sweeps.'] };
  const brief = BRIEF(o, R, G, obj, ms);
  const w = require('./report').write('B3', obj, brief);
  console.log('wrote ' + path.relative(path.join(__dirname, '..', '..', '..'), w.json) + ' and the brief; G-RP ' + G[0].verdict);
}

function BRIEF(o, R, G, obj, ms) {
  const E = R.E, e = (y) => R.eff[y].out, a = (y) => R.acr[y].m, t = (y) => R.ts[y].out, ys = ['2025', '2026'];
  const both = (f) => ys.map((y) => est(f(y))).join(' / ');
  const ratio = (x, y) => (Number.isFinite(x) && Number.isFinite(y) && y !== 0 ? Math.round(x / y) : '—');
  const gRow = (g) => `| ${g.id} | ${g.rule.replace(/\|/g, '\\|')} | ${g.id === 'G-RP' ? g.value + ' of 4 pass' : 'MLB ' + g.mlb[2025].map(est).join('; ') + ' (n ' + g.n + '); engine ' + [].concat(g.value).map(sg).join('; ')} | ${g.id === 'G-RP' ? '—' : 'MLB ' + g.mlb[2026].map(est).join('; ') + '; ' + g.verdict2026} | **${g.verdict}**${g.replicated ? '' : ' (not replicated in 2026)'} |`;
  const k = (label, m, en, note) => `| ${label} | ${m} | ${en} | ${note || ''} |`;
  const lg = (y) => R.ts[y].league, sw = (y) => R.ts[y].lg, cb = (x) => x.cellBs, eE = E.eff.out, tE = E.ts.out, aE = E.acr.m;
  const hitRow = ([kk, label]) => { const m = obj.metrics['two_' + kk], h = m.rel.half['2025'];
    return `| ${label} | ${f2(m.dist.p[5])} / ${f2(m.dist.p[50])} / ${f2(m.dist.p[95])} (n ${m.dist.n}) | ${f2(h && h.r)} [${h ? f2(h.ci[0]) + ', ' + f2(h.ci[1]) : '—'}] | ${m.rel.y2y.map((x) => f2(x.r) + ' (n ' + x.n + ')').join(' / ')} | ${m.skill.verdict} | ${f2(m.engine && m.engine.half && m.engine.half.r)} |`; };
  return `# B3 · The Raw Power trade-off (LOUD FLAG #2)
Packet B3 · built ${obj.built} · commit ${o.commit} · manifest ${obj.inputs.manifest.slice(0, 19)}… · engine ${obj.inputs.engine ? obj.inputs.engine.slice(0, 19) + '…' : 'none'} · seed ${SEED} · runtime ${Math.round(ms / 1000)} s (plus about 50 s + 20 s for \`run tables\` on the two caches)

**Answer.** **G-RP fails: ${G.filter((g) => g.id !== 'G-RP' && g.verdict === 'fail').length} of the engine's 4 Raw Power cost knobs are off MLB's size, and the worst is \`SWING.effort\`.** Within a batter, a harder swing than the batter's own usual costs almost nothing in MLB: whiffs rise ${sg(e('2025').whiff.adj.b)} points per SD of the swing's own bat speed (same batter, zone, pitch class and count; n ${e('2025').whiff.adj.n} batters, ${e('2025').whiff.adj.swings.toLocaleString('en-US')} swings), the engine's ${sg(eE.whiff.adj.b)}: about ${ratio(eE.whiff.adj.b, e('2025').whiff.adj.b)} times too big. Across hitters, a faster average bat costs ${sg(a('2025').whiff.b)} points of whiffs per mph (n ${a('2025').whiff.n}), the engine ${sg(aE.whiff.b)} (too steep), and adds ${sg(a('2025').ev.b)} mph of mean exit speed per mph, the engine ${sg(aE.ev.b)} (just above the 2025 interval, inside 2024's and 2026's). With two strikes MLB hitters give up ${sg(t('2025').bs.b)} mph at the same pitch (engine ${sg(tE.bs.b)}, twice too much) and gain ${sg(t('2025').whiff.b)} points of whiffs (engine ${sg(tE.whiff.b)}, inside). The squared-up results are provisional (B1's definition, r 0.83 with Savant's).

| Gate | Rule | 2025 | 2026 | Verdict |
|---|---|---|---|---|
${G.map(gRow).join('\n')}

| Key number | MLB 2025 (2026) | Engine now | Note |
|---|---|---|---|
${[
  k('Within-batter SD of competitive-swing bat speed, p5 / p50 / p95 (mph)', `${f2(R.eff['2025'].sdq[5])} / ${f2(R.eff['2025'].sdq[50])} / ${f2(R.eff['2025'].sdq[95])} (n ${R.eff['2025'].sdn})`, `${f2(E.eff.sdq[5])} / ${f2(E.eff.sdq[50])} / ${f2(E.eff.sdq[95])} (n ${E.eff.sdn})`, '`batSd` 3.8 is on every swing; on the same competitive filter the engine is narrower'),
  k('Swing bat-speed z: p5 / p95 / p99 / max', `${f2(R.eff['2025'].zq[5])} / ${f2(R.eff['2025'].zq[95])} / ${f2(R.eff['2025'].zq[99])} / ${f2(R.eff['2025'].zmax)}`, `${f2(E.eff.zq[5])} / ${f2(E.eff.zq[95])} / ${f2(E.eff.zq[99])} / ${f2(E.eff.zmax)}`, '`batCap` 1.3 cuts the engine near MLB\'s p95'),
  k('Effort: P(whiff) per SD, raw / adjusted / FB in the heart', `${est(e('2025').whiff.raw)} / ${est(e('2025').whiff.adj)} / ${est(e('2025').whiff.fbHeart)}`, `${sg(eE.whiff.raw.b)} / ${sg(eE.whiff.adj.b)} / ${sg(eE.whiff.fbHeart.b)}`, 'points of %; 2026 adjusted ' + est(e('2026').whiff.adj)),
  k('Effort: P(whiff) per mph of the swing, adjusted', est(e('2025').whiff.mph), sg(eE.whiff.mph.b), ''),
  k('Effort: miss distance on whiffs per SD, adjusted (in)', est(e('2025').miss.adj), '—', 'the engine logs no miss distance'),
  k('Effort: P(squared up \\| contact) per SD, adjusted / contact depth held too', `${est(e('2025').sq.adj)} / ${est(e('2025').sq.timed)}`, `${sg(eE.sq.adj.b)} / —`, 'provisional; well-timed swings read faster, so the depth control flips the sign; 2026 ' + est(e('2026').sq.timed)),
  k('Effort: exit speed in play per mph of the swing, adjusted', est(e('2025').ev.mph), sg(eE.ev.mph.b), 'the collision formula says 1.23; contact depth held: ' + est(e('2025').ev.timed) + ' per SD'),
  ...ACROSS.map((kk) => k(`Across: ${kk} per mph of mean bat speed (r)`, `${est(a('2025')[kk])} (${f2(a('2025')[kk].r)}); AA fixed ${est(a('2025')[kk].aaFixed)}`, aE[kk] ? `${sg(aE[kk].b)} (${f2(aE[kk].r)})` : '—', '2026 ' + est(a('2026')[kk]))),
  k('Two strikes: bat speed, every swing / competitive (mph)', `${est(t('2025').bs)} / ${est(t('2025').bsComp)}`, `${sg(tE.bs.b)} / ${sg(tE.bsComp.b)}`, 'adjusted; unadjusted MLB ' + sg(sw('2025')[1].bs - sw('2025')[0].bs) + ', engine ' + sg(E.ts.lg[1].bs - E.ts.lg[0].bs)),
  k('Two strikes: whiff / squared-up / exit speed in play', `${est(t('2025').whiff)} / ${est(t('2025').sq)} / ${est(t('2025').ev)}`, `${sg(tE.whiff.b)} / ${sg(tE.sq.b)} / ${sg(tE.ev.b)}`, 'adjusted; unadjusted whiff MLB ' + sg(sw('2025')[1].whiff - sw('2025')[0].whiff) + ', engine ' + sg(E.ts.lg[1].whiff - E.ts.lg[0].whiff)),
  k('PAs reaching two strikes: K % / ISO / AVG', `${f2(lg('2025')[1].k)} / ${lg('2025')[1].iso} / ${lg('2025')[1].avg} (n ${lg('2025')[1].pa} PA)`, `${f2(E.ts.league[1].k)} / ${E.ts.league[1].iso} / ${E.ts.league[1].avg}`, 'ended before two strikes: ISO ' + lg('2025')[0].iso + ' (engine ' + E.ts.league[0].iso + ')'),
  k('Bat speed by situation vs the batter\'s mean: heart FB / chase FB / chase breaking / waste breaking (mph)', `${sg(cb(R.eff['2025'])[0][0])} / ${sg(cb(R.eff['2025'])[3][0])} / ${sg(cb(R.eff['2025'])[3][1])} / ${sg(cb(R.eff['2025'])[4][1])}`, `${sg(cb(E.eff)[0][0])} / ${sg(cb(E.eff)[3][0])} / ${sg(cb(E.eff)[3][1])} / ${sg(cb(E.eff)[4][1])}`, 'MLB swings slower at pitches off the plate; the engine’s bat speed ignores the pitch'),
  k('Swing length × bat speed, r (described only)', `${f2(R.acr['2025'].len.r)} (n ${R.acr['2025'].len.n})`, '—', 'the restraint: no rating'),
].join('\n')}

**Per hitter with two strikes** (2025, adjusted within batter, zone and pitch class; 30+ two-strike swings in each half, PA stats 250+ PA and 20+ AB each side; SB = split-half, Spearman–Brown; the engine's split-half on seeds 7, 8):

| Measure | p5 / p50 / p95 | SB 2025 [95%] | y2y 24→25 / 25→26 | Skill | Engine SB |
|---|---|---|---|---|---|
${HIT_ROWS.map(hitRow).join('\n')}

| Pair (2025) | r [95%] | n |
|---|---|---|
${R.relate.map((x) => `| ${x.x} × ${x.y} | ${f2(x.r)} [${f2(x.ci[0])}, ${f2(x.ci[1])}] | ${x.n} |`).join('\n')}

${TEXT(R)}

**Reproduce.**
\`\`\`
CACHE=~/b3-audit/cache; mkdir -p $CACHE   # the Release, as runbook.md "Getting the cache"; then verify the hashes there
gh api repos/merrill3/baseball3/releases/tags/audit-cache-v1 --jq '.assets[].browser_download_url' | (cd $CACHE && xargs -n1 -P4 curl -sS -fL -O)
ECACHE=~/b3-audit/engine; node tools/audit.js engine-cache --seasons=2 --seed=7 --out=$ECACHE
node tools/audit.js run tables --cache=$CACHE; node tools/audit.js run tables --cache=$ECACHE
node tools/audit.js run B3 --cache=$CACHE --engine=$ECACHE
node tools/audit.js check
\`\`\`
`;
}
const HIT_ROWS = [['drop', 'bat-speed change (mph)'], ['gain', 'whiff change (pts)'], ['k2', 'K % of PAs reaching two strikes'], ['iso2', 'ISO, PAs reaching two strikes'], ['isoDrop', 'ISO change (two strikes minus before)']];
const TEXT = (R) => { const e = R.eff['2025'].out, a = R.acr['2025'].m, t = R.ts['2025'].out, E = R.E, eE = E.eff.out, aE = E.acr.m, tE = E.ts.out, sd = R.eff['2025'].sdq;
  return `**What it changes in Phase 2.**
- **\`SWING.effort\` (0.5) should shrink by about 20 times.** MLB's same-pitch slope is ${sg(e.whiff.adj.b)} points of whiffs per SD of the swing's own bat speed (2026 ${sg(R.eff['2026'].out.whiff.adj.b)}); the engine's is ${sg(eE.whiff.adj.b)}. If the engine's slope stays about proportional to \`effort\` near zero, about 0.02–0.04 (Phase 2 fits it, Layer 1, target \`L1.raw_power.effort.whiff\`). Squared-up says the same (provisional): ${sg(e.sq.timed.b)} per SD with contact depth held, the engine ${sg(eE.sq.adj.b)}. In MLB a hitter's harder swings cost almost nothing at the same pitch; nearly all of bat speed's cost is between hitters.
- **\`batSd\` and \`batCap\`:** on the same competitive filter, MLB hitters' own swing-to-swing SD is ${f2(sd[50])} mph (p5–p95 ${f2(sd[5])}–${f2(sd[95])}: it differs between hitters; its reliability was not measured) against the engine's ${f2(E.eff.sdq[50])} for everyone; MLB's swings reach z ${f2(R.eff['2025'].zq[99])} at p99, while the cap (1.3 × \`batSd\`) stops the engine near MLB's p95. Ladders in \`targets\` (\`L1.raw_power.batSd\`, \`batCap\`). Whether \`batSd\` varies per hitter is a design question for Phase 2, not decided here.
- **\`speedCost\` with \`players.js\` \`GEN.hitLinks\` contact,rawPower (−0.5):** the engine's cross-section is too steep on whiffs (${sg(aE.whiff.b)} against ${sg(a.whiff.b)} per mph) and zone contact (${sg(aE.zone_contact.b)} against ${sg(a.zone_contact.b)}), too shallow on squared-up (${sg(aE.sq_contact.b)} against ${sg(a.sq_contact.b)}, provisional), and its launch-angle spread grows ${sg(aE.la_sd.b)}° per mph against MLB's ${sg(a.la_sd.aaFixed.b)} with attack angle held fixed (the *where* cost reaches the vertical far too much). Both knobs set these slopes, so refit them together; the per-mph targets are in \`targets\` (\`L1.raw_power.speedCost.*\`).
- **\`barrelCost\` (0.0035):** close. Mean exit speed rises ${sg(aE.ev.b)} mph per mph in the engine (its own interval ${est(aE.ev).slice(6)}), MLB ${est(a.ev)} in 2025 and ${est(R.acr['2026'].m.ev)} in 2026; the top (90th percentile) ${sg(aE.ev_p90.b)} against ${sg(a.ev_p90.b)}. A light touch with \`speedCost\`; \`tune.js\`'s comment (0.57 on average, 0.83 at the top) reads ${f2(a.ev.b)} and ${f2(a.ev_p90.b)} on 2025.
- **\`twoStrike\` [0.80, 2]: keep the spread share, halve the mph.** At the same pitch MLB hitters give up ${sg(t.bs.b)} mph with two strikes (the engine ${sg(tE.bs.b)}) and their whiffs change ${sg(t.whiff.b)} points (the engine ${sg(tE.whiff.b)}, inside 2025's interval, just outside 2026's). The rest of MLB's raw two-strike drop (${sg(R.ts['2025'].lg[1].bs - R.ts['2025'].lg[0].bs)} mph) comes from the pitches: MLB hitters swing 1.3–3 mph slower at pitches off the plate, and the engine's bat speed ignores the pitch (table \`bat_speed_by_situation\`). So either a pitch-dependent bat speed (a new mechanism: the architect's and owner's call) or the lumped 2 mph stays (then the league's raw gap stays right and the same-pitch gap is twice MLB's). Two-strike exit speed at the same pitch: MLB ${sg(t.ev.b)} mph, the engine ${sg(tE.ev.b)}. The league's two-strike K % (${f2(R.ts['2025'].league[1].k)} against ${f2(E.ts.league[1].k)}) and ISO (${R.ts['2025'].league[1].iso} against ${E.ts.league[1].iso}) are already close.
- **Session 68's two-strike flag (C5, nothing decided):** MLB hitters differ, stably, in how much they shorten up (split-half 0.67, year to year 0.68 / 0.64; p5–p95 −2.9 to +0.6 mph); shortening more buys fewer whiffs (r 0.37) and costs no two-strike ISO (r 0.05), and it has nothing to do with mean bat speed (r −0.03). The engine has no such per-hitter difference (split-half 0.16). Evidence for a two-strike tendency if the owner revives C5; the ISO change itself misses the skill rule (split-half 0.39).
- **The restraint holds:** Raw Power stays bat speed and its costs; nothing here feeds launch angle, pull or HR per fly ball; swing length (r ${f2(R.acr['2025'].len.r)} with bat speed) is described only.

**Claude's defaults (B3).**
- **The effort slope:** each competitive swing's bat speed (B1's rule: the batter's 10th percentile up, or 90+ mph exit speed with 60+ bat speed) as a z-score against the batter-season's own mean and SD; batters with 300+ competitive swings. **Adjusted** = a pooled within-group slope, the group being batter × attack zone (5) × pitch class (fastball, breaking, other off-speed) × two strikes or not, so only the swing's own speed varies at the same pitch. The gate uses it; raw (batter only) and fastballs in the heart are shown beside it. Intervals resample batters (1,000 times, seed ${SEED}).
- **Timing held fixed** (the contact rows): the contact-depth bin (3 in, around the batter's mean) joins the group, because a well-timed swing meets the ball nearer its top speed; without it squared-up rises with bat speed, with it it falls.
- **Across batters:** B1's tables and definitions, slopes per mph of mean bat speed, alone and with mean attack angle as a second predictor (the plan's "attack angle held fixed"); the gates use the simple slope because the engine has no attack angle.
- **Two strikes:** two strikes minus fewer within batter × zone × pitch class; the bat-speed gate uses every swing (the competitive filter removes the shortened swings it is meant to see); a PA "reached two strikes" when its last pitch came with two strikes.
- **One gate per knob, plus G-RP** (all four). Each knob's gated number: effort — whiffs per SD; speedCost — whiffs per mph across hitters; barrelCost — mean exit speed per mph; twoStrike — the bat-speed drop and the whiff change. The rest is reported, not gated. The verdict is 2025's; "replicated" means 2026 gives the same verdict.
- **Engine values** come from A5's cache (seeds 7 and 8 pooled, batter IDs kept apart by season) through this same code, not from \`tools/lib/value.js\` sweeps.

**Caveats.**
- **Squared-up is provisional** everywhere: B1's definition matches Savant's leaderboard only at r 0.83 (B2 is on it). No gate rests on it.
- **What a swing's bat speed measures.** Savant measures it at contact, or at the closest approach on a whiff; fooled and checked swings are slower, which is why the raw within-batter whiff slope is negative (${sg(e.whiff.raw.b)}). The adjusted slope holds the pitch fixed, not the hitter's read of it, so part of a cost could hide; but a cost of the engine's size (whiffs up by half at +1 SD) would show in every version, and none comes close (fastballs in the heart ${sg(e.whiff.fbHeart.b)}; table \`effort_bins_2025\` stays flat to +1.5 SD).
- **Measurement noise** in one swing's bat speed shrinks the within-batter slopes; even 2 mph of noise (of a 3.8 mph spread) would make the true slope about 1.4 times the measured one: still far below the engine's.
- **Across hitters** the slopes mix physics with who plays in the majors (a slugger who misses still plays); the engine's mix \`speedCost\` with generation's contact–rawPower link. Neither side separates them, so the targets are the cross-section itself.
- **barrelCost's miss is marginal:** outside 2025's interval, inside 2024's (${est(R.acr['2024'].m.ev)}) and 2026's, and the engine's own interval overlaps MLB's.
- The engine logs no miss distance or contact depth, so those rows are MLB only.
- The engine cache's manifest hash differs from B1's (683d… against 0f01…) only because the export records the commit; its league totals equal A5's (20,857 runs for seed 7).
- Size: \`B3.js\` about 400 lines, about 120 of them this brief; past the packets' 300 lines by the prose, as B1. No hook in \`tools/audit.js\` was needed (its \`run\` already loads \`tools/lib/audit/B3.js\`).`; };
module.exports = { run, within, pooled, season, effort, twoStrike, across }; // the last four: tools/batladder.js (R2.2a)
