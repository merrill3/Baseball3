// Packet P4: command, location and Aim (docs/overhaul/phase1-packets.md; plan sections 2 item 5-6, 4.1, 4.3, 4.4).
// node tools/audit.js run P4 --cache=CACHE [--engine=ECACHE]
// Streams the cache twice (pass 1: each pitcher's games for the halves, the league's zone rate by pitch type x count, each
// batter's chase; pass 2: the sums). Writes tools/lib/audit/out/P4.json and docs/overhaul/briefs/P4.md. Nameless: tables,
// distributions, ratios and counts only. Gate rules are fixed in GATES below (written before the numbers were read).
// Claude's defaults are listed in the brief (tools/lib/audit/P4brief.js).
'use strict';
const S = require('../stats');
const cache = require('./cache');

const SEED = 20261212, REPS = 1000, MINDOF = 20, nan = NaN;
const CLS = { FF: 'fb', SI: 'fb', FC: 'fb', SL: 'brk', ST: 'brk', SV: 'brk', CU: 'brk', KC: 'brk', CS: 'brk', CH: 'off', FS: 'off', FO: 'off', SC: 'off' };
const CLASSES = ['fb', 'brk', 'off'], ZONES = ['heart', 'shadow', 'chase', 'waste'];
const ZMAP = { heart: 'heart', shadowIn: 'shadow', shadowOut: 'shadow', chase: 'chase', waste: 'waste' };
const INTENT = new Set(['2-0', '3-0', '3-1', '2-1']);
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$|truncated_pa/;
const vbin = (v) => (v < 92 ? '<92' : v < 94 ? '92-94' : v < 96 ? '94-96' : v < 98 ? '96-98' : '98+');
const VBINS = ['<92', '92-94', '94-96', '96-98', '98+'];
const COLS = ['game_pk', 'game_date', 'pitcher', 'batter', 'stand', 'balls', 'strikes', 'count', 'on_1b', 'on_2b', 'on_3b', 'pitch_type', 'release_speed',
  'plate_x', 'plate_z', 'sz_top', 'sz_bot', 'ivb', 'zone', 'events', 'swing', 'whiff', 'inplay', 'bunt', 'launch_speed', 'estimated_woba_using_speedangle', 'delta_run_exp'];
// The sums kept per pitcher and cell: pitches, swings, whiffs, xwOBA-on-contact n and sum, run value n and sum, in-zone, the league's
// expected in-zone (type x count), n x the pitcher's season offset (filled after the pass), exit speed on contact n and sum.
const [N, SW, WH, XN, XS, RN, RS, IN, EX, NO, EN, ES] = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11], K = 12;
const inZ = (z) => z === 'heart' || z === 'shadowIn';
const acc = () => ({ pit: 0, pa: 0, bb: 0, sw: 0, wh: 0, fbN: 0, fbS: 0, zN: 0, zIn: 0, zEx: 0 });

async function gather(dir, say) {
  const games = {}, lg = {}, bat = {};
  await cache.each(dir, (r) => {
    const y = r.game_date.slice(0, 4), k = y + ':' + r.pitcher; (games[k] = games[k] || {})[r.game_pk] = r.game_date;
    if (r.zone && r.pitch_type && r.count) { const t = (lg[y] = lg[y] || {}), c = (t[r.pitch_type + '|' + r.count] = t[r.pitch_type + '|' + r.count] || [0, 0]); c[0]++; if (inZ(r.zone)) c[1]++; }
    if (r.zone && !inZ(r.zone)) { const b = ((bat[y] = bat[y] || {})[r.batter] = (bat[y] || {})[r.batter] || [0, 0]); b[0]++; if (r.swing === 1 && !r.bunt) b[1]++; }
  }, { cols: ['game_pk', 'game_date', 'pitcher', 'batter', 'pitch_type', 'count', 'zone', 'swing', 'bunt'] });
  const half = {};
  for (const k in games) { const pks = Object.keys(games[k]).sort((a, b) => (games[k][a] < games[k][b] ? -1 : games[k][a] > games[k][b] ? 1 : a - b)); half[k] = {}; pks.forEach((pk, i) => { half[k][pk] = i % 2; }); }
  const terc = {}, cuts = {}; // batter chase terciles: batters with 250+ out-of-zone pitches seen
  for (const y in bat) {
    const q = Object.entries(bat[y]).filter(([, b]) => b[0] >= 250).map(([id, b]) => [id, b[1] / b[0]]), v = q.map((x) => x[1]);
    const c = [S.quantile(v, 1 / 3), S.quantile(v, 2 / 3)]; cuts[y] = { n: q.length, cuts: c.map((x) => Math.round(1000 * x) / 10) };
    terc[y] = Object.fromEntries(q.map(([id, x]) => [id, x < c[0] ? 'low' : x < c[1] ? 'mid' : 'high']));
  }
  say('pass 1: ' + Object.keys(games).length + ' pitcher-seasons');
  const out = {}, keys = new Map(); let gk = null, walks = {};
  const cid = (k) => { if (!keys.has(k)) keys.set(k, keys.size); return keys.get(k); };
  await cache.each(dir, (r) => {
    const y = r.game_date.slice(0, 4), pk = y + ':' + r.pitcher, h = half[pk][r.game_pk], s = (out[y] = out[y] || {});
    const e = (s[r.pitcher] = s[r.pitcher] || { all: acc(), h: [acc(), acc()], cells: {}, sp: [], mo: {}, ff: [0, 0, 0, 0] });
    if (r.game_pk !== gk) { gk = r.game_pk; walks = {}; }
    const t = r.pitch_type, cls = CLS[t], z = r.zone, sw = r.swing === 1 && !r.bunt, ev = r.events, cnt = r.count;
    const lt = z && t && cnt ? lg[y][t + '|' + cnt] : null, ex = lt ? lt[1] / lt[0] : nan;
    for (const a of [e.all, e.h[h]]) {
      a.pit++; if (ev && !NOT_PA.test(ev)) { a.pa++; if (ev === 'walk' || ev === 'intent_walk') a.bb++; }
      if (sw) { a.sw++; if (r.whiff === 1) a.wh++; }
      if (cls === 'fb' && Number.isFinite(r.release_speed)) { a.fbN++; a.fbS += r.release_speed; }
      if (Number.isFinite(ex)) { a.zN++; a.zIn += inZ(z) ? 1 : 0; a.zEx += ex; }
    }
    if (Number.isFinite(ex)) {
      const zz = ZMAP[z], cl = [];
      if (cls) cl.push('z|' + cls + '|' + zz, 'z|' + cls + '|all');
      cl.push('z|all|' + zz, 'z|all|all', 'c|' + cnt, 'r|' + (r.on_1b || r.on_2b || r.on_3b ? 'on' : 'empty'), 'w|' + Math.min(2, walks[r.pitcher] || 0));
      if (terc[y] && terc[y][r.batter]) cl.push('b|' + terc[y][r.batter]);
      if (t === 'FF' && Number.isFinite(r.release_speed) && (zz === 'heart' || zz === 'shadow')) cl.push('v|' + zz + '|' + vbin(r.release_speed));
      for (const k of cl) {
        const c = (e.cells[cid(k)] = e.cells[cid(k)] || new Float64Array(K));
        c[N]++; c[IN] += inZ(z) ? 1 : 0; c[EX] += ex;
        if (sw) { c[SW]++; if (r.whiff === 1) c[WH]++; }
        if (r.inplay === 1 && !r.bunt) {
          if (Number.isFinite(r.estimated_woba_using_speedangle)) { c[XN]++; c[XS] += r.estimated_woba_using_speedangle; }
          if (Number.isFinite(r.launch_speed)) { c[EN]++; c[ES] += r.launch_speed; }
        }
        if (Number.isFinite(r.delta_run_exp)) { c[RN]++; c[RS] += r.delta_run_exp; }
      }
    }
    if (cls && r.stand && Number.isFinite(r.plate_x) && Number.isFinite(r.plate_z) && r.sz_top) {
      const zr = r.plate_z - (r.sz_top + r.sz_bot) / 2, ck = t + '|' + r.stand;
      if (INTENT.has(cnt)) e.sp.push([ck, cls, r.plate_x, zr, h]);
      const m = (e.mo[ck] = e.mo[ck] || [0, 0, 0, 0, 0]); m[0]++; m[1] += r.plate_x; m[2] += r.plate_x ** 2; m[3] += zr; m[4] += zr * zr;
      if (t === 'FF' && Number.isFinite(r.ivb)) { e.ff[0]++; e.ff[1] += 100 * (r.plate_z - r.sz_bot) / (r.sz_top - r.sz_bot); e.ff[2] += r.ivb; e.ff[3] += r.release_speed || 0; }
    }
    if (ev === 'walk' || ev === 'intent_walk') walks[r.pitcher] = (walks[r.pitcher] || 0) + 1;
  }, { cols: COLS });
  for (const y in out) for (const id in out[y]) { // the pitcher's own season offset (in-zone minus expected, per pitch), for within-pitcher splits
    const e = out[y][id], o = e.all.zN ? (e.all.zIn - e.all.zEx) / e.all.zN : 0;
    for (const c of Object.values(e.cells)) c[NO] = c[N] * o;
  }
  say('pass 2 done');
  return { out, keys: [...keys.keys()], cuts };
}

// Pooled within-cell location spread (cells: pitch type x batter side), feet per axis: SD (n - cells), robust (IQR / 1.349), x, z.
function spread(list, f) {
  const g = {}; for (const q of list) if (f(q)) (g[q[0]] = g[q[0]] || []).push(q);
  let n = 0, k = 0, ssx = 0, ssz = 0; const rx = [], rz = [];
  for (const c in g) {
    const a = g[c]; if (a.length < 2) continue; n += a.length; k++;
    const mx = S.mean(a.map((q) => q[2])), mz = S.mean(a.map((q) => q[3]));
    for (const q of a) { ssx += (q[2] - mx) ** 2; ssz += (q[3] - mz) ** 2; rx.push(q[2] - mx); rz.push(q[3] - mz); }
  }
  if (n - k < MINDOF) return null;
  const iq = (r) => (S.quantile(r, 0.75) - S.quantile(r, 0.25)) / 1.349, sx = Math.sqrt(ssx / (n - k)), sz = Math.sqrt(ssz / (n - k));
  return { dof: n - k, sd: Math.sqrt((sx * sx + sz * sz) / 2), sx, sz, rob: Math.sqrt((iq(rx) ** 2 + iq(rz) ** 2) / 2) };
}
function spreadAll(mo, cls) { // every count, from the moments (descriptive: intent varies by count)
  let n = 0, k = 0, ss = 0;
  for (const ck in mo) { if (CLS[ck.split('|')[0]] !== cls) continue; const m = mo[ck]; if (m[0] < 2) continue; n += m[0]; k++; ss += m[2] - m[1] ** 2 / m[0] + m[4] - m[3] ** 2 / m[0]; }
  return n - k >= MINDOF ? { dof: n - k, sd: Math.sqrt(ss / (2 * (n - k))) } : null;
}
const r3 = (x) => (Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null);
const mapP = (q) => Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r3(v)]));
const gmean = (a) => Math.exp(S.mean(a.map(Math.log)));

// The paired ratios (each pitcher's spread of class a over class b): geometric mean, median, bootstrap interval over pitchers.
function ratios(sp, rng, m) {
  const out = {};
  for (const [a, b] of [['brk', 'fb'], ['off', 'fb'], ['brk', 'off']]) {
    const v = sp.filter((s) => s[a] && s[b] && s[a][m] > 0 && s[b][m] > 0).map((s) => s[a][m] / s[b][m]);
    if (v.length < 20) { out[a + '/' + b] = null; continue; }
    const bt = S.bootstrap(v.length, (ix) => gmean(ix.map((i) => v[i])), rng, { reps: REPS });
    out[a + '/' + b] = { value: r3(bt.est), ci: bt.ci.map(r3), median: r3(S.quantile(v, 0.5)), n: v.length };
  }
  return out;
}
function scatter(P, rng) { // P: pitcher entries of one season
  const sp = P.map((e) => Object.assign({ all: spread(e.sp, () => true) }, ...CLASSES.map((c) => ({ [c]: spread(e.sp, (q) => q[1] === c) }))));
  const every = P.map((e) => Object.fromEntries(CLASSES.map((c) => [c, spreadAll(e.mo, c)])));
  const byType = {};
  for (const t of TYPES) {
    const v = P.map((e, i) => [spread(e.sp, (q) => q[0].startsWith(t + '|')), sp[i].fb]).filter(([a, b]) => a && b).map(([a, b]) => a.sd / b.sd);
    byType[t] = v.length >= 20 ? { value: r3(gmean(v)), median: r3(S.quantile(v, 0.5)), n: v.length } : null;
  }
  const lvl = Object.fromEntries(CLASSES.map((c) => { const v = sp.map((s) => s[c] && s[c].sd).filter(Boolean); return [c, v.length >= 20 ? { n: v.length, p: mapP(S.quantiles(v, [5, 25, 50, 75, 95])) } : null]; }));
  return { sp, sd: ratios(sp, rng, 'sd'), rob: ratios(sp, rng, 'rob'), sx: ratios(sp, rng, 'sx'), sz: ratios(sp, rng, 'sz'), every: ratios(every, rng, 'sd'), byType, lvl };
}

// Cell tables: totals and, when boot, a cluster bootstrap over pitchers.
function metrics(T, idx) {
  const c = (k) => (idx.has(k) ? T.subarray(idx.get(k) * K, idx.get(k) * K + K) : null), out = {};
  for (const [k, i] of idx) {
    const s = T.subarray(i * K, i * K + K); if (!s[N]) continue;
    const [kind, a] = k.split('|'), tot = kind === 'z' ? c('z|' + a + '|all') : kind === 'v' ? null : c('z|all|all');
    out[k] = { share: tot ? 100 * s[N] / tot[N] : nan, swing: 100 * s[SW] / s[N], whiff: s[SW] ? 100 * s[WH] / s[SW] : nan, xwcon: s[XN] ? s[XS] / s[XN] : nan,
      rv100: s[RN] ? 100 * s[RS] / s[RN] : nan, ev: s[EN] ? s[ES] / s[EN] : nan, zone: 100 * s[IN] / s[N], adj: 100 * (s[IN] - s[EX]) / s[N], within: 100 * (s[IN] - s[EX] - s[NO]) / s[N] };
  }
  return out;
}
function cellTable(P, keys, rng, boot) {
  const idx = new Map(keys.map((k, i) => [k, i])), L = keys.length * K;
  const arr = P.map((e) => { const a = new Float64Array(L); for (const i in e.cells) a.set(e.cells[i], +i * K); return a; });
  const sumOf = (ix) => { const T = new Float64Array(L); for (const i of ix) { const a = arr[i]; for (let j = 0; j < L; j++) T[j] += a[j]; } return T; };
  const T = sumOf(arr.map((x, i) => i)), est = metrics(T, idx), out = {};
  const reps = []; if (boot) for (let b = 0; b < REPS; b++) { const ix = new Array(P.length); for (let i = 0; i < P.length; i++) ix[i] = rng.int(P.length); reps.push(metrics(sumOf(ix), idx)); }
  for (const k in est) {
    const s = T.subarray(idx.get(k) * K, idx.get(k) * K + K), o = { n: s[N], swings: s[SW], bip: s[XN] || s[EN] };
    for (const m in est[k]) {
      if (!Number.isFinite(est[k][m])) continue; o[m] = r3(est[k][m]);
      if (boot) { const v = reps.map((x) => x[k] && x[k][m]).filter(Number.isFinite); if (v.length > 100) o[m + '_ci'] = [r3(S.quantile(v, 0.025)), r3(S.quantile(v, 0.975))]; }
    }
    out[k] = o;
  }
  return out;
}

// G-AIM: per pitcher-season (250+ batters faced), zone % adjusted for mix and count on walk %, location spread and the stuff fallback.
const AIMX = ['bb', 'spread', 'fb_velo', 'whiff'];
function aimVals(e, a, sp, m) {
  return { adjz: a.zN >= 150 * m ? 100 * (a.zIn - a.zEx) / a.zN : nan, zone: a.zN >= 150 * m ? 100 * a.zIn / a.zN : nan, bb: a.pa >= 100 * m ? 100 * a.bb / a.pa : nan,
    spread: sp ? sp.sd : nan, fb_velo: a.fbN >= 100 * m ? a.fbS / a.fbN : nan, whiff: a.sw >= 150 * m ? 100 * a.wh / a.sw : nan };
}
function aimRows(D) {
  const V = {};
  for (const y in D) {
    V[y] = {};
    for (const id in D[y]) {
      const e = D[y][id]; if (e.all.pa < 250) continue;
      V[y][id] = { all: aimVals(e, e.all, spread(e.sp, () => true), 1), h: [0, 1].map((h) => aimVals(e, e.h[h], spread(e.sp, (q) => q[4] === h), 0.5)) };
    }
  }
  return V;
}
function fitResid(rows) { // rows: { id: vals } -> { ids, res, fit }
  const ids = Object.keys(rows).filter((id) => ['adjz', ...AIMX].every((k) => Number.isFinite(rows[id][k])));
  if (ids.length < 30) return { ids: [], res: [], fit: null };
  const sd = AIMX.map((k) => S.sd(ids.map((id) => rows[id][k]))), my = S.sd(ids.map((id) => rows[id].adjz));
  const fit = S.olsFit(ids.map((id) => rows[id].adjz), ids.map((id) => AIMX.map((k) => rows[id][k])));
  return { ids, res: fit.resid, fit: { r2: fit.r2, n: ids.length, beta: AIMX.map((k, j) => ({ x: k, b: r3(fit.b[j + 1]), se: r3(fit.se[j + 1]), std: r3(fit.b[j + 1] * sd[j] / my) })) } };
}
const pairBy = (A, B) => { const m = new Map(B.ids.map((id, i) => [id, B.res[i]])), ia = new Map(A.ids.map((id, i) => [id, i])), ids = A.ids.filter((id) => m.has(id)); return [ids.map((id) => A.res[ia.get(id)]), ids.map((id) => m.get(id))]; };
function boot2(a, b, rng, sb) {
  if (a.length < 30) return null;
  const f = (ix) => { const r = S.corr(ix.map((i) => a[i]), ix.map((i) => b[i])); return sb ? S.spearmanBrown(r) : r; };
  const bt = S.bootstrap(a.length, f, rng, { reps: REPS }); return { r: r3(bt.est), n: a.length, ci: bt.ci.map(r3) };
}
function aim(V, rng, main) {
  const ys = Object.keys(V).sort(), sel = (y, s) => Object.fromEntries(Object.entries(V[y]).map(([id, v]) => [id, s(v)]));
  const out = { fits: {}, raw: {}, resid: {} };
  for (const y of ys) {
    const f = fitResid(sel(y, (v) => v.all)); out.fits[y] = f.fit;
    const a = Object.values(V[y]).map((v) => v.all.adjz).filter(Number.isFinite), z = Object.values(V[y]).map((v) => v.all.zone).filter(Number.isFinite);
    out.raw[y] = { n: a.length, sd_adj: r3(S.sd(a)), sd_zone: r3(S.sd(z)), p_adj: mapP(S.quantiles(a, [5, 50, 95])), resid_sd: f.ids.length ? r3(S.sd(f.res)) : null };
  }
  const y0 = main, hv = (k, h) => sel(y0, (v) => v.h[h]);
  const halfPair = (k) => { const ids = Object.keys(V[y0]).filter((id) => Number.isFinite(V[y0][id].h[0][k]) && Number.isFinite(V[y0][id].h[1][k])); return boot2(ids.map((id) => V[y0][id].h[0][k]), ids.map((id) => V[y0][id].h[1][k]), rng, true); };
  out.raw.half = halfPair('adjz'); out.raw.zone_half = halfPair('zone');
  out.resid.half = (() => { const [a, b] = pairBy(fitResid(hv('adjz', 0)), fitResid(hv('adjz', 1))); return boot2(a, b, rng, true); })();
  out.raw.y2y = []; out.resid.y2y = [];
  for (let i = 0; i + 1 < ys.length; i++) {
    const A = V[ys[i]], B = V[ys[i + 1]], ids = Object.keys(A).filter((id) => B[id] && Number.isFinite(A[id].all.adjz) && Number.isFinite(B[id].all.adjz));
    const r = boot2(ids.map((id) => A[id].all.adjz), ids.map((id) => B[id].all.adjz), rng); if (r) out.raw.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, r));
    const [a, b] = pairBy(fitResid(sel(ys[i], (v) => v.all)), fitResid(sel(ys[i + 1], (v) => v.all))), q = boot2(a, b, rng);
    if (q) out.resid.y2y.push(Object.assign({ from: +ys[i], to: +ys[i + 1] }, q));
  }
  return out;
}
// Four-seam height (% of the zone's height from its bottom) against ride (induced vertical break) and speed, pitchers with 200+ four-seams.
function ffHeight(P, rng) {
  const R = P.filter((e) => e.ff[0] >= 200).map((e) => [e.ff[1] / e.ff[0], e.ff[2] / e.ff[0], e.ff[3] / e.ff[0]]);
  if (R.length < 30) return null;
  const b = (ix, xs, j) => S.olsFit(ix.map((i) => R[i][0]), ix.map((i) => xs.map((x) => R[i][x]))).b[j + 1];
  const one = (xs, j) => { const bt = S.bootstrap(R.length, (ix) => b(ix, xs, j), rng, { reps: REPS }); return { b: r3(bt.est), ci: bt.ci.map(r3), n: R.length }; };
  return { n: R.length, r: r3(S.corr(R.map((x) => x[0]), R.map((x) => x[1]))), ride: one([1], 0), ride_both: one([1, 2], 0), velo_both: one([1, 2], 1), height: mapP(S.quantiles(R.map((x) => x[0]), [5, 50, 95])) };
}

// The pre-registered gates (fixed before any number was read; Claude's defaults where the packet leaves room).
const GATES = {
  scat: { id: 'G-SCAT', question: 'Is location scatter ordered breaking > off-speed > fastball (Part 2\'s brk > off > fb)?',
    rule: 'location spread = pooled within-cell SD per axis (cells: pitch type x batter side; plate_x, and plate_z from the zone middle; feet) in the strike-intent counts 2-0, 3-0, 3-1, 2-1, each pitcher-class with 20+ degrees of freedom; ratio = geometric mean over pitchers of each pitcher\'s paired ratio; pass if brk/off and off/fb each have a 95% bootstrap interval (over pitchers) with lower end > 1 and n >= 150 pitchers (inconclusive: the intervals pass but an n is under 150; fail otherwise); 2025 decides, 2026 replicates by the same rule',
    consequence: 'pass: Command scatter scales by class in the order brk > off > fb with the measured ratios as upper bounds (intent is not removed); fail: the order is not supported as stated; Phase 2 uses the measured ratios (bounds) for whatever order they show' },
  aim: { id: 'G-AIM', question: 'Does a repeatable per-pitcher zone tendency remain after mix, count, walks, location spread and stuff (is a hidden zone-intent scalar needed)?',
    rule: 'zone % adjusted for mix and count (observed minus the league\'s rate by pitch type x count, points) per pitcher-season (250+ batters faced), OLS on walk %, location spread (strike-intent counts, all classes), fastball speed and whiff % per swing (the stuff fallback while X2 runs); pass if the residual passes "a repeatable skill" (split-half SB >= 0.40 with lower end > 0.15; year-to-year r >= 0.30 with lower end > 0.15 for 2024->25 and 2025->26; n >= 150) AND the residual is >= 25% of adjusted zone % variance in 2025 (1 - R^2 >= 0.25); inconclusive: the values pass but an n is under 150',
    consequence: 'pass: the adaptive locating layer needs a hidden per-pitcher zone-intent scalar (not a shown tendency) to reproduce MLB\'s zone % spread; fail: zone % can come from Command, stuff and the situational rules alone' },
};
function scatGate(sc) {
  const ok = (r) => r && r.ci[0] > 1, big = (r) => r && r.n >= 150, a = sc.sd['brk/off'], b = sc.sd['off/fb'];
  return ok(a) && ok(b) ? (big(a) && big(b) ? 'pass' : 'inconclusive') : 'fail';
}
function aimGate(A, main) {
  const h = A.resid.half, y = A.resid.y2y, fit = A.fits[main], share = fit ? 1 - fit.r2 : nan;
  const vals = h && h.r >= 0.4 && h.ci[0] > 0.15 && y.length === 2 && y.every((x) => x.r >= 0.3 && x.ci[0] > 0.15) && share >= 0.25;
  const big = h && h.n >= 150 && y.length === 2 && y.every((x) => x.n >= 150);
  return { verdict: vals ? (big ? 'pass' : 'inconclusive') : 'fail', share };
}

async function analyse(dir, say, rng, mlb, season) { // season: the split-half season for MLB (H4 passes '2026')
  const G = await gather(dir, say), ys = Object.keys(G.out).sort(), main = mlb ? season || '2025' : ys[0], res = { ys, main, cuts: G.cuts, tab: {}, scat: {}, ff: {} };
  for (const y of ys) {
    const P = Object.values(G.out[y]);
    res.tab[y] = cellTable(P, G.keys, rng, y === main); res.scat[y] = scatter(P, rng); res.ff[y] = mlb ? ffHeight(P, rng) : null;
    res.scat[y].n = P.length;
  }
  res.aim = aim(aimRows(G.out), rng, main);
  return res;
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(SEED), say = (s) => console.log('  ' + s);
  const M = await analyse(o.cache, say, rng, true), E = o.engine ? await analyse(o.engine, say, rng, false) : null;
  const sc = M.scat['2025'], g1 = scatGate(sc), g1r = M.scat['2026'] ? scatGate(M.scat['2026']) : null, g2 = aimGate(M.aim, '2025');
  const out = require('./P4brief').build({ o, M, E, GATES, g1, g1r, g2, SEED, REPS, ZONES, CLASSES, VBINS, TYPES, AIMX, cache });
  const w = require('./report').write('P4', out.obj, out.brief);
  console.log('G-SCAT ' + g1 + ' (2026 ' + g1r + '), G-AIM ' + g2.verdict + '; wrote ' + w.json + ' and ' + w.brief);
}

module.exports = { run, analyse, GATES, scatGate, aimGate, SEED, gather, aimRows, fitResid }; // R2.3m: gather, aimRows, fitResid for tools/lib/audit/r23m
