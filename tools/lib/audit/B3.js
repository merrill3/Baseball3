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
  if (o.dump) { fs.writeFileSync(o.dump, JSON.stringify(R, null, 1)); return; }
  return write(o, R);
}

module.exports = { run, within, pooled };
