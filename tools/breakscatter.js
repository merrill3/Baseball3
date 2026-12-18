// Pitch-to-pitch break scatter and each pitcher's own spin efficiency: MLB's targets from the Phase 1 Statcast cache (ratings
// overhaul R2.1f; docs/overhaul/phase2-r21.md section 2). Reads the cache (docs/overhaul/runbook.md "Getting the cache") and
// Savant's active-spin leaderboards (activespin_YYYY.csv, in the same folder), and writes tools/lib/audit/r21f-targets.json, which
// tools/pitchladder.js reads for its scatter, hanger and efficiency rows (so the ladder needs no cache).
// Usage: node tools/breakscatter.js --cache=DIR [--years=2024,2025,2026]
// What it measures (every choice Claude's default, R2.1f):
//   scatter   by type, the pooled within pitcher-season covariance of induced vertical and arm-side break (inches) over every
//             pitcher-season with 50+ of the type: SD of each axis, their correlation, the SD along the type's quality line
//             (B3.tune.moveType: dv, dh) and across it; the same split into game-to-game (a game's mean less the season's) and
//             within a game. Types as the engine's (KC counts as CU; ST has no engine type and is reported alone).
//   halves    do pitchers differ in their scatter consistently? Per pitcher-season with 200+ of the type: the scatter (2-D SD,
//             each half about its own mean) in odd and even games; the correlation of their logs across pitchers by type, raw and
//             with the pitcher's break size, arm-angle SD and speed SD partialled out (his release's repeatability).
//   hanger    run value by break decile within the pitcher: per pitcher-season and type with 200+ pitches, each pitch's break
//             along the quality line less his own mean, ranked within his pitches; runs per 100 pitches (batting side's, Statcast's
//             delta_run_exp; and a count-and-result value, `rv`, the engine can be scored with) of the bottom tenth (least break:
//             the hanger) less the top tenth; raw, and held at the pitch's location and count (strata: Savant's zone x count,
//             each stratum's gap weighted by its pitches) since the engine's break scatter does not move the pitch's location.
//             95% intervals by bootstrap over pitcher-seasons.
//   rv        the count-and-result value table: mean delta_run_exp by count and result (B ball, C called strike, S swinging
//             strike or foul tip, F foul, H hit by pitch, O out in play, 1B, 2B, 3B, HR, E error).
//   eff       per type, the leaderboard's active spin (%) across pitchers (5/25/50/75/95, mean, SD, n) and how it moves the break:
//             each pitcher-season's mean break less the engine's model at his speed, arm angle and extension, regressed on his
//             active spin and his rpm residual (inches a point, R2 of the efficiency part), against physics' prediction (the
//             model's break x 1 / median efficiency a point).
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('./lib/audit/cache');
const csv = require('./lib/csv');
const S = require('./lib/stats');
const { loadCore } = require('./lib/load');

const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS', 'ST'], ENGINE = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'], ALIAS = { KC: 'CU' };
const AS = { fourseam: 'FF', sinker: 'SI', cutter: 'FC', changeup: 'CH', splitter: 'FS', curve: 'CU', slider: 'SL', sweeper: 'ST' };
const MIN_SC = 50, MIN_H = 200, REPS = 400, SEED = 20261212;
const COLS = ['game_pk', 'game_date', 'pitcher', 'pitch_type', 'release_speed', 'release_extension', 'arm_angle', 'release_spin_rate',
  'ivb', 'hb', 'delta_run_exp', 'description', 'events', 'zone', 'balls', 'strikes'];
const fin = Number.isFinite;

function args() {
  const a = process.argv.slice(2), opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  return { cache: opt('cache', path.join(process.env.HOME || '.', 'b3-audit', 'cache')), years: opt('years', '2024,2025,2026').split(',') };
}

// The result of a pitch, as the engine's log can say it too (tools/pitchladder.js maps the engine's the same way).
function resultOf(d, ev) {
  if (!d) return null;
  if (d === 'hit_into_play') {
    if (ev === 'single') return '1B'; if (ev === 'double') return '2B'; if (ev === 'triple') return '3B'; if (ev === 'home_run') return 'HR';
    if (ev === 'field_error') return 'E';
    return 'O';
  }
  if (d === 'hit_by_pitch') return 'H';
  if (/swinging_strike|foul_tip|missed_bunt/.test(d)) return 'S';
  if (/foul/.test(d)) return 'F';
  if (d === 'called_strike') return 'C';
  if (/ball|pitchout/.test(d)) return 'B';
  return null;
}

async function gather(o) {
  const G = new Map(); // year:pitcher:type -> arrays
  let n = 0;
  await cache.each(o.cache, (r) => {
    const t = ALIAS[r.pitch_type] || r.pitch_type;
    if (!TYPES.includes(t) || !fin(r.ivb) || !fin(r.hb)) return;
    const k = r.game_date.slice(0, 4) + ':' + r.pitcher + ':' + t;
    let g = G.get(k);
    if (!g) G.set(k, (g = { y: r.game_date.slice(0, 4), pid: r.pitcher, t, gm: [], v: [], h: [], spd: [], arm: [], ext: [], rpm: [], dre: [], res: [], zone: [], cnt: [] }));
    g.gm.push(r.game_pk); g.v.push(r.ivb); g.h.push(r.hb); g.spd.push(r.release_speed); g.arm.push(r.arm_angle); g.ext.push(r.release_extension);
    g.rpm.push(r.release_spin_rate); g.dre.push(r.delta_run_exp); g.res.push(resultOf(r.description, r.events)); g.zone.push(r.zone);
    g.cnt.push(fin(r.balls) && fin(r.strikes) ? r.balls + '-' + r.strikes : null);
    n++;
  }, { cols: COLS, years: o.years.map(Number) });
  return { G, n };
}

const mean = (a) => { let s = 0, k = 0; for (const x of a) if (fin(x)) { s += x; k++; } return k ? s / k : NaN; };
const sdOf = (a) => { const m = mean(a); let s = 0, k = 0; for (const x of a) if (fin(x)) { s += (x - m) * (x - m); k++; } return k > 1 ? Math.sqrt(s / (k - 1)) : NaN; };

// ---- the count-and-result value table ----
function rvTable(G, year) {
  const acc = {};
  for (const g of G.values()) {
    if (g.y !== year) continue;
    for (let i = 0; i < g.v.length; i++) {
      if (!g.res[i] || !g.cnt[i] || !fin(g.dre[i])) continue;
      const k = g.cnt[i] + ' ' + g.res[i], a = (acc[k] = acc[k] || [0, 0]);
      a[0] += g.dre[i]; a[1]++;
    }
  }
  const out = {};
  for (const k of Object.keys(acc).sort()) if (acc[k][1] >= 20) { const [c, r] = k.split(' '); (out[c] = out[c] || {})[r] = Math.round(acc[k][0] / acc[k][1] * 10000) / 10000; }
  return out;
}
const rvOf = (T, c, r) => (T[c] && T[c][r] !== undefined ? T[c][r] : NaN);

// ---- scatter ----
function scatter(G, K, year) {
  const out = {};
  for (const t of TYPES) {
    const k = K[t] || K.SL; // ST along the slider's line
    let n = 0, df = 0, svv = 0, shh = 0, svh = 0, gvv = 0, ghh = 0, gdf = 0, wvv = 0, whh = 0, wdf = 0, np = 0;
    for (const g of G.values()) {
      if (g.y !== year || g.t !== t || g.v.length < MIN_SC) continue;
      np++;
      const mv = mean(g.v), mh = mean(g.h);
      for (let i = 0; i < g.v.length; i++) { const a = g.v[i] - mv, b = g.h[i] - mh; svv += a * a; shh += b * b; svh += a * b; }
      n += g.v.length; df += g.v.length - 1;
      const by = new Map();
      g.gm.forEach((pk, i) => { let e = by.get(pk); if (!e) by.set(pk, (e = [])); e.push(i); });
      for (const ix of by.values()) {
        if (ix.length < 2) continue;
        const gv = mean(ix.map((i) => g.v[i])), gh = mean(ix.map((i) => g.h[i]));
        for (const i of ix) { wvv += (g.v[i] - gv) ** 2; whh += (g.h[i] - gh) ** 2; }
        wdf += ix.length - 1;
        gvv += ix.length * (gv - mv) ** 2; ghh += ix.length * (gh - mh) ** 2; gdf += ix.length;
      }
    }
    if (!df) continue;
    const vv = svv / df, hh = shh / df, vh = svh / df;
    const along = k.dv * k.dv * vv + 2 * k.dv * k.dh * vh + k.dh * k.dh * hh, across = k.dh * k.dh * vv - 2 * k.dv * k.dh * vh + k.dv * k.dv * hh;
    out[t] = {
      pitchers: np, n, sdV: r3(Math.sqrt(vv)), sdH: r3(Math.sqrt(hh)), r: r3(vh / Math.sqrt(vv * hh)), sdAlong: r3(Math.sqrt(along)), sdAcross: r3(Math.sqrt(across)),
      withinGame: { sdV: r3(Math.sqrt(wvv / wdf)), sdH: r3(Math.sqrt(whh / wdf)) },
      gameToGame: { sdV: r3(Math.sqrt(Math.max(0, vv - wvv / wdf))), sdH: r3(Math.sqrt(Math.max(0, hh - whh / wdf))) }
    };
  }
  return out;
}

// ---- split halves: do pitchers differ in scatter consistently? ----
function halves(G, K, year) {
  const out = {};
  for (const t of ENGINE) {
    const rows = [];
    for (const g of G.values()) {
      if (g.y !== year || g.t !== t || g.v.length < MIN_H) continue;
      const order = [...new Set(g.gm)].sort((a, b) => a - b), half = new Map(order.map((pk, i) => [pk, i % 2]));
      const sc = [0, 1].map((hh) => {
        const ix = g.gm.map((pk, i) => (half.get(pk) === hh ? i : -1)).filter((i) => i >= 0);
        if (ix.length < MIN_H / 4) return NaN;
        const v = ix.map((i) => g.v[i]), h = ix.map((i) => g.h[i]);
        return Math.log(Math.sqrt(sdOf(v) ** 2 + sdOf(h) ** 2));
      });
      if (!sc.every(fin)) continue;
      rows.push({ a: sc[0], b: sc[1], size: Math.hypot(mean(g.v), mean(g.h)), armSd: sdOf(g.arm), spdSd: sdOf(g.spd) });
    }
    if (rows.length < 30) continue;
    const a = rows.map((x) => x.a), b = rows.map((x) => x.b);
    const r = S.corr(a, b);
    const Z = rows.map((x) => [x.size, x.armSd, x.spdSd]);
    const okz = Z.every((z) => z.every(fin));
    let rp = NaN;
    if (okz) {
      const res = (y) => { const c = S.ols(y, Z); return y.map((v, i) => v - (c[0] + Z[i].reduce((s, z, j) => s + c[j + 1] * z, 0))); };
      rp = S.corr(res(a), res(b));
    }
    out[t] = { n: rows.length, r: r3(r), rel: r3(2 * r / (1 + r)), rPartial: r3(rp), relPartial: r3(2 * rp / (1 + rp)), sdLog: r3(sdOf(a.concat(b))) };
  }
  return out;
}

// ---- the hanger: run value by break decile within the pitcher ----
function hanger(G, K, year, T, rng) {
  // Per pitcher-season and type: each pitch's decile (0 least break along the line, 9 most), its stratum, its values.
  const units = [];
  for (const g of G.values()) {
    if (g.y !== year || !ENGINE.includes(g.t) || g.v.length < MIN_H) continue;
    const k = K[g.t], mv = mean(g.v), mh = mean(g.h);
    const d = g.v.map((v, i) => (v - mv) * k.dv + (g.h[i] - mh) * k.dh);
    const ix = d.map((x, i) => i).sort((i, j) => d[i] - d[j]), dec = new Array(d.length);
    ix.forEach((i, r) => { dec[i] = Math.min(9, Math.floor(10 * r / d.length)); });
    const u = { t: g.t, lo: [], hi: [] };
    for (let i = 0; i < d.length; i++) {
      if (dec[i] !== 0 && dec[i] !== 9) continue;
      const rv = g.res[i] && g.cnt[i] ? rvOf(T, g.cnt[i], g.res[i]) : NaN;
      (dec[i] === 0 ? u.lo : u.hi).push({ dre: g.dre[i], rv, st: (g.zone[i] || '?') + '|' + (g.cnt[i] || '?') });
    }
    units.push(u);
  }
  const gap = (us, f) => {
    let lo = 0, nl = 0, hi = 0, nh = 0;
    for (const u of us) { for (const p of u.lo) if (fin(p[f])) { lo += p[f]; nl++; } for (const p of u.hi) if (fin(p[f])) { hi += p[f]; nh++; } }
    return 100 * (lo / nl - hi / nh);
  };
  const held = (us, f) => { // within strata (zone x count), weighted by the stratum's pitches
    const st = new Map();
    for (const u of us) for (const [side, ps] of [[0, u.lo], [1, u.hi]]) for (const p of ps) {
      if (!fin(p[f])) continue; let s = st.get(p.st); if (!s) st.set(p.st, (s = [0, 0, 0, 0])); s[2 * side] += p[f]; s[2 * side + 1]++;
    }
    let w = 0, sum = 0;
    for (const s of st.values()) if (s[1] && s[3]) { const n = s[1] + s[3]; sum += n * (s[0] / s[1] - s[2] / s[3]); w += n; }
    return 100 * sum / w;
  };
  const boot = (us, fn) => {
    const xs = [];
    for (let b = 0; b < REPS; b++) { const s = []; for (let i = 0; i < us.length; i++) s.push(us[Math.floor(rng() * us.length)]); xs.push(fn(s)); }
    xs.sort((a, b) => a - b);
    return [r3(xs[Math.floor(0.025 * REPS)]), r3(xs[Math.floor(0.975 * REPS)])];
  };
  const one = (us) => ({
    units: us.length, pitches: us.reduce((s, u) => s + u.lo.length + u.hi.length, 0),
    dre: r3(gap(us, 'dre')), dreCi: boot(us, (s) => gap(s, 'dre')), rv: r3(gap(us, 'rv')), rvCi: boot(us, (s) => gap(s, 'rv')),
    dreHeld: r3(held(us, 'dre')), dreHeldCi: boot(us, (s) => held(s, 'dre')), rvHeld: r3(held(us, 'rv')), rvHeldCi: boot(us, (s) => held(s, 'rv'))
  });
  const out = { all: one(units) };
  for (const t of ENGINE) { const us = units.filter((u) => u.t === t); if (us.length >= 30) out[t] = one(us); }
  return out;
}

// ---- each pitcher's own spin efficiency ----
function efficiency(G, B3, dir, year) {
  const f = path.join(dir, 'activespin_' + year + '.csv');
  if (!fs.existsSync(f)) return null;
  const L = Object.fromEntries(csv.rows(f).map((r) => [String(r.entity_id), r]));
  const M = B3.tune.MOVE, out = {};
  for (const col in AS) {
    const t = AS[col], key = 'active_spin_' + col;
    const all = Object.values(L).map((r) => +r[key]).filter((x) => r_ok(x));
    if (all.length < 30) continue;
    const o = (out[t] = { n: all.length, mean: r2(S.mean(all)), sd: r2(S.sd(all)), p: Object.fromEntries([5, 25, 50, 75, 95].map((q) => [q, r2(S.quantile(all, q / 100))])) });
    if (!M.model[t]) continue;
    // His season's means joined to his active spin; residuals against the engine's model.
    const X = [], yv = [], yh = [], bb = [];
    for (const g of G.values()) {
      if (g.y !== year || g.t !== t || g.v.length < 100) continue;
      const l = L[String(g.pid)]; if (!l || !r_ok(+l[key])) continue;
      const spd = mean(g.spd), arm = mean(g.arm), ext = mean(g.ext), rpm = mean(g.rpm);
      if (![spd, arm, ext, rpm].every(fin)) continue;
      const b = B3.tune.moveModel(t, spd, arm, ext);
      X.push([+l[key] - o.p[50], rpm - b[2]]); yv.push(mean(g.v) - b[0]); yh.push(mean(g.h) - b[1]); bb.push(b);
    }
    if (X.length < 30) continue;
    const cv = S.ols(yv, X), ch = S.ols(yh, X);
    const r2of = (y, c, j) => { const pred = X.map((x) => c[j + 1] * x[j]); const vy = S.sd(y) ** 2; return S.sd(pred) ** 2 / vy; };
    const mb = [S.mean(bb.map((b) => b[0])), S.mean(bb.map((b) => b[1]))];
    o.link = {
      n: X.length, vPerPoint: r3(cv[1]), hPerPoint: r3(ch[1]), vPerRpm: r4(cv[2]), hPerRpm: r4(ch[2]),
      shareV: r3(r2of(yv, cv, 0)), shareH: r3(r2of(yh, ch, 0)), residSdV: r3(S.sd(yv)), residSdH: r3(S.sd(yh)),
      physicsV: r3(mb[0] / o.p[50]), physicsH: r3(mb[1] / o.p[50]),
      rEffRpm: r3(S.corr(X.map((x) => x[0]), X.map((x) => x[1])))
    };
  }
  return out;
}
const r_ok = (x) => fin(x) && x > 0 && x <= 100;
const r2 = (x) => (fin(x) ? Math.round(x * 100) / 100 : null), r3 = (x) => (fin(x) ? Math.round(x * 1000) / 1000 : null), r4 = (x) => (fin(x) ? Math.round(x * 10000) / 10000 : null);

function mulberry(a) { return function () { a |= 0; a = (a + 0x6D2B79F5) | 0; let t = Math.imul(a ^ (a >>> 15), 1 | a); t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t; return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }

async function main() {
  const o = args(), t0 = Date.now(), B3 = loadCore();
  const K = {}; for (const t of ENGINE) { const m = B3.tune.moveType(t); K[t] = { dv: m.dv, dh: m.dh }; }
  const { G, n } = await gather(o);
  console.log('read ' + n + ' pitches, ' + G.size + ' pitcher-season-types (' + ((Date.now() - t0) / 1000).toFixed(0) + ' s)');
  const out = { built: 'tools/breakscatter.js (R2.1f)', years: o.years, minScatter: MIN_SC, minHanger: MIN_H, line: K, rv: {}, scatter: {}, halves: {}, hanger: {}, eff: {} };
  const rng = mulberry(SEED);
  for (const y of o.years) {
    out.rv[y] = rvTable(G, y);
    out.scatter[y] = scatter(G, K, y);
    out.halves[y] = halves(G, K, y);
    out.hanger[y] = hanger(G, K, y, out.rv[y], rng);
    out.eff[y] = efficiency(G, B3, o.cache, y);
    console.log(y + ' done (' + ((Date.now() - t0) / 1000).toFixed(0) + ' s)');
  }
  const file = path.join(__dirname, 'lib', 'audit', 'r21f-targets.json');
  fs.writeFileSync(file, JSON.stringify(out, null, 1) + '\n');
  console.log('wrote ' + path.relative(process.cwd(), file));
}
main().catch((e) => { console.error(e); process.exit(1); });
