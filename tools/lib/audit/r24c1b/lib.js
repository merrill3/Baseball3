// R2.4c1b: shared reads for the steps (fork.md 3): an arm's measures per seed (c1's measure.js read, c1's ledger groups, c1b's
// balls.js read, the league line, the Speed job), the bands, the head's SEs, the paired differences and the pooled SE. Reads out/.
'use strict';
const fs = require('fs'), path = require('path'), zlib = require('zlib');
const c1m = require('../r24c1/measure');
const c1lib = require('../r24c1/lib');
const bl = require('./balls');
const OUT = path.join(__dirname, 'out');
const C1BANDS = JSON.parse(fs.readFileSync(path.join(__dirname, '..', 'r24c1', 'out', 'bands.json'), 'utf8'));
const CUT = 102.6; // c1's fixed low-tercile cut (the head's p90, c1 fork.md 2)
const safe = (arm) => arm.replace(/[^A-Za-z0-9@.,+_-]/g, '_');
const fin = Number.isFinite;
const mean = (xs) => xs.reduce((a, b) => a + b, 0) / xs.length;
const sd = (xs) => { if (xs.length < 2) return NaN; const m = mean(xs); return Math.sqrt(xs.reduce((a, b) => a + (b - m) ** 2, 0) / (xs.length - 1)); };
const gz = (f) => JSON.parse(zlib.gunzipSync(fs.readFileSync(f)));
const has = (arm, seed) => fs.existsSync(path.join(OUT, 'arms', safe(arm), 's' + seed + '.balls.json.gz'));
const hasSpeed = (arm, seed) => fs.existsSync(path.join(OUT, 'arms', safe(arm), 'speed-s' + seed + '.json'));
// every measure of one arm on one seed, flat: c1's targets / held / read, c1b's flat measures, and the denominators (n_*)
const memo = {};
function armSeed(arm, seed) {
  const key = arm + '|' + seed; if (memo[key]) return memo[key];
  const base = path.join(OUT, 'arms', safe(arm), 's' + seed);
  const R = gz(base + '.raw.json.gz'), S = c1m.summarize(R, { cut: CUT, boot: 0 }), m = Object.assign({}, S.seasons[S.labels[0]]);
  const L = JSON.parse(fs.readFileSync(base + '.line.json', 'utf8'));
  m.errors = L.line['league.errors']; m.earned_share = L.line['league.earned_share']; m.seconds = L.line['league.seconds'];
  m.sb = L.line['league.sb']; m.cs = L.line['league.cs'];
  Object.assign(m, c1lib.ledgerVals(JSON.parse(fs.readFileSync(base + '.ledger.json', 'utf8'))));
  const B = gz(base + '.balls.json.gz').m;
  Object.assign(m, bl.flat(B));
  m._B = B;
  if (hasSpeed(arm, seed)) Object.assign(m, c1lib.speedVals(JSON.parse(fs.readFileSync(path.join(OUT, 'arms', safe(arm), 'speed-s' + seed + '.json'), 'utf8'))));
  return (memo[key] = m);
}
// binomial denominators for a flat key (for "SE at this N")
function denom(B, k) {
  let mm;
  if ((mm = k.match(/^evh_(\d+)$/)) || ['ev_95_105', 'ev_110p', 'hard_pct', 'barrel_pct'].indexOf(k) >= 0) return B.bip;
  if ((mm = k.match(/^gb[PCO]_(\d+)$/))) return B.gbN[+mm[1]];
  if ((mm = k.match(/^ldR_(\d+)$/))) return B.ldN[+mm[1]];
  return null;
}
// the bands: c1's for c1's ids; the new measures' from mlb-balls.json (the three seasons' range, widened to pooled +- bootstrap SE)
let MLB = null;
function mlb() { if (!MLB) MLB = JSON.parse(fs.readFileSync(path.join(OUT, 'mlb-balls.json'), 'utf8')); return MLB; }
function band(k) {
  if (k === 'earned_share') return { lo: 0.905, hi: 0.925, centre: 0.915, half: 0.01, src: 'DESIGN.md 7 (errors row)' };
  if (C1BANDS[k]) return C1BANDS[k];
  const M = mlb(), ss = M.labels.map((l) => bl.flat(M.seasons[l])[k]), p = bl.flat(M.pooled)[k], se = M.se[k];
  if (!fin(p)) return null;
  let lo = Math.min(...ss), hi = Math.max(...ss);
  if (fin(se)) { lo = Math.min(lo, p - se); hi = Math.max(hi, p + se); }
  return { lo, hi, centre: (lo + hi) / 2, half: (hi - lo) / 2, pooled: p, seasons: ss, se, src: 'cache v2 2024-26 range, widened to pooled +- bootstrap SE' };
}
// an arm's three-seed mean (and per-seed values) of every flat measure
function armMean(arm, seeds) {
  const per = seeds.map((s) => armSeed(arm, s)), o = {}, by = {};
  for (const k in per[0]) { if (k[0] === '_') continue; const xs = per.map((m) => m[k]); if (xs.every((x) => typeof x === 'number')) { o[k] = mean(xs); by[k] = xs; } }
  return { mean: o, per: by, B: per.map((m) => m._B) };
}
// the head's SE at this N for a key: the larger of SD/sqrt(3) and the binomial SE of the pooled value (shares in %)
function headSE(H, k) {
  const xs = H.per[k]; if (!xs) return NaN;
  let se = sd(xs) / Math.sqrt(xs.length);
  const n = H.B.reduce((a, B) => { const d = denom(B, k); return d === null ? NaN : a + d; }, 0);
  if (fin(n) && n > 0) { const p = H.mean[k]; const isRate = /^ldR_/.test(k); const q = isRate ? p : p / 100; const b = Math.sqrt(Math.max(q * (1 - q), 0) / n) * (isRate ? 1 : 100); se = Math.max(se, b); }
  return se;
}
// paired differences d = arm - base per seed; the pooled variance over a set of single arms (df = sum(n - 1))
function paired(arm, base, seeds, k) { return seeds.map((s) => armSeed(arm, s)[k] - armSeed(base, s)[k]); }
function pooledSE(arms, base, seeds, k) {
  let ss = 0, df = 0;
  for (const a of arms) { const d = paired(a, base, seeds, k); if (d.some((x) => !fin(x))) continue; const m = mean(d); ss += d.reduce((s, x) => s + (x - m) ** 2, 0); df += d.length - 1; }
  return df ? { se: Math.sqrt(ss / df / seeds.length), df } : { se: NaN, df: 0 };
}
const ld = (k) => k; // placeholder for symmetry
module.exports = { OUT, C1BANDS, CUT, safe, fin, mean, sd, has, hasSpeed, armSeed, armMean, band, headSE, paired, pooledSE, mlb, denom, ld };
