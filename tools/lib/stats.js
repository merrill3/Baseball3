// The shared statistics for the analysis tools (ratings overhaul packet A1; mean, sd, corr and ols moved out of
// tools/realskills.js unchanged). Plain arrays in, plain numbers and objects out. Every random draw comes from a
// B3.rng object the caller passes in (B3.rng.create(seed)), so a resample repeated with the same seed gives the same answer.
// Node only (tools/), no packages.
'use strict';

const sum = (a) => a.reduce((s, x) => s + x, 0);
const mean = (a) => sum(a) / a.length;
// Sample standard deviation (n - 1).
const sd = (a) => { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); };
const wmean = (a, w) => { let s = 0; let t = 0; for (let i = 0; i < a.length; i++) { s += a[i] * w[i]; t += w[i]; } return s / t; };
// Quantile q in [0, 1] by linear interpolation between order statistics (R's type 7).
function quantile(a, q) {
  const s = a.slice().sort((x, y) => x - y); const h = (s.length - 1) * q; const lo = Math.floor(h);
  return lo + 1 < s.length ? s[lo] + (h - lo) * (s[lo + 1] - s[lo]) : s[lo];
}
// { '5': ..., '50': ... } for the given percents (the b3-audit/1 "p" shape).
const quantiles = (a, ps) => { const o = {}; for (const p of ps || [5, 25, 50, 75, 95]) o[p] = quantile(a, p / 100); return o; };

// Pearson r (realskills.js's corr).
function corr(a, b) {
  const ma = mean(a); const mb = mean(b); let s = 0; let sa = 0; let sb = 0;
  for (let i = 0; i < a.length; i++) { s += (a[i] - ma) * (b[i] - mb); sa += (a[i] - ma) ** 2; sb += (b[i] - mb) ** 2; }
  return s / Math.sqrt(sa * sb);
}
// Ranks from 1, ties sharing their average rank.
function rank(a) {
  const ix = a.map((x, i) => i).sort((i, j) => a[i] - a[j]); const r = new Array(a.length);
  for (let i = 0; i < ix.length;) {
    let j = i; while (j + 1 < ix.length && a[ix[j + 1]] === a[ix[i]]) j++;
    for (let k = i; k <= j; k++) r[ix[k]] = (i + j) / 2 + 1;
    i = j + 1;
  }
  return r;
}
const spearman = (a, b) => corr(rank(a), rank(b));

// Least squares y ~ 1 + X (normal equations, Gauss-Jordan with pivoting): the coefficients, intercept first.
// (realskills.js's ols, unchanged.)
function ols(y, X) {
  const p = X[0].length + 1; const A = Array.from({ length: p }, () => new Array(p).fill(0)); const v = new Array(p).fill(0);
  for (let i = 0; i < y.length; i++) {
    const r = [1, ...X[i]];
    for (let a = 0; a < p; a++) { v[a] += r[a] * y[i]; for (let b = 0; b < p; b++) A[a][b] += r[a] * r[b]; }
  }
  for (let c = 0; c < p; c++) {
    let m = c; for (let r = c + 1; r < p; r++) if (Math.abs(A[r][c]) > Math.abs(A[m][c])) m = r;
    [A[c], A[m]] = [A[m], A[c]]; [v[c], v[m]] = [v[m], v[c]];
    for (let r = 0; r < p; r++) {
      if (r === c) continue;
      const f = A[r][c] / A[c][c]; for (let b = c; b < p; b++) A[r][b] -= f * A[c][b]; v[r] -= f * v[c];
    }
  }
  return v.map((x, i) => x / A[i][i]);
}
// The inverse of a square matrix (Gauss-Jordan with pivoting).
function inverse(M) {
  const p = M.length; const A = M.map((r, i) => [...r, ...r.map((x, j) => (i === j ? 1 : 0))]);
  for (let c = 0; c < p; c++) {
    let m = c; for (let r = c + 1; r < p; r++) if (Math.abs(A[r][c]) > Math.abs(A[m][c])) m = r;
    [A[c], A[m]] = [A[m], A[c]];
    const d = A[c][c]; for (let b = 0; b < 2 * p; b++) A[c][b] /= d;
    for (let r = 0; r < p; r++) {
      if (r === c) continue;
      const f = A[r][c]; for (let b = 0; b < 2 * p; b++) A[r][b] -= f * A[c][b];
    }
  }
  return A.map((r) => r.slice(p));
}
// X'WX (+ lambda on every diagonal but the intercept's) and X'Wz, with the intercept column added.
function normal(z, X, w, lambda) {
  const p = X[0].length + 1; const A = Array.from({ length: p }, () => new Array(p).fill(0)); const v = new Array(p).fill(0);
  for (let i = 0; i < z.length; i++) {
    const r = [1, ...X[i]]; const wi = w ? w[i] : 1;
    for (let a = 0; a < p; a++) { v[a] += wi * r[a] * z[i]; for (let b = 0; b < p; b++) A[a][b] += wi * r[a] * r[b]; }
  }
  for (let a = 1; a < p; a++) A[a][a] += lambda || 0;
  return { A, v };
}
const dot = (b, x) => x.reduce((t, xj, j) => t + b[j + 1] * xj, b[0]);
const mulv = (M, v) => M.map((r) => r.reduce((t, x, j) => t + x * v[j], 0));
// Least squares with standard errors, R² and residuals: { b, se, r2, n, resid }.
function olsFit(y, X) {
  const b = ols(y, X); const n = y.length; const p = b.length;
  const resid = y.map((v, i) => v - dot(b, X[i])); const rss = sum(resid.map((e) => e * e));
  const my = mean(y); const tss = sum(y.map((v) => (v - my) ** 2));
  const C = inverse(normal(y, X).A); const s2 = rss / (n - p);
  return { b, se: C.map((r, i) => Math.sqrt(s2 * r[i])), r2: 1 - rss / tss, n, resid };
}
// Ridge least squares: lambda shrinks every slope (not the intercept). Standardize X first for an even penalty.
function ridge(y, X, lambda) { const { A, v } = normal(y, X, null, lambda); return mulv(inverse(A), v); }
// Ridge logistic regression for 0/1 y by iteratively reweighted least squares: { b, se, iters, converged }.
function logistic(y, X, lambda, maxIter) {
  let b = new Array(X[0].length + 1).fill(0); let A = null;
  for (let it = 1; it <= (maxIter || 50); it++) {
    const eta = X.map((x) => dot(b, x)); const mu = eta.map((e) => 1 / (1 + Math.exp(-e)));
    const w = mu.map((m) => Math.max(m * (1 - m), 1e-10)); const z = eta.map((e, i) => e + (y[i] - mu[i]) / w[i]);
    const ne = normal(z, X, w, lambda); A = ne.A;
    const nb = mulv(inverse(A), ne.v); const step = Math.max(...nb.map((x, i) => Math.abs(x - b[i]))); b = nb;
    if (step < 1e-8) return { b, se: inverse(A).map((r, i) => Math.sqrt(r[i])), iters: it, converged: true };
  }
  return { b, se: inverse(A).map((r, i) => Math.sqrt(r[i])), iters: maxIter || 50, converged: false };
}
// Partial r of x and y controlling for the columns of Z (rows of Z are the observations).
function partial(x, y, Z) { const rx = olsFit(x, Z).resid; const ry = olsFit(y, Z).resid; return corr(rx, ry); }

// Reliability. Spearman-Brown: the reliability of k times the sample from the reliability r of one part.
const spearmanBrown = (r, k) => ((k || 2) * r) / (1 + ((k || 2) - 1) * r);
// Split-half: the r between the two halves (e.g. alternate games) and its Spearman-Brown full-sample value.
const splitHalf = (a, b) => { const r = corr(a, b); return { r, sb: spearmanBrown(r, 2), n: a.length }; };
// The year-to-year join: two { id: value } maps (or { id: object } with key) to paired arrays over the ids in both.
function join(t1, t2, key) {
  const get = (o) => (key == null ? o : o[key]);
  const ids = Object.keys(t1).filter((id) => id in t2 && isFinite(get(t1[id])) && isFinite(get(t2[id])));
  return { ids, a: ids.map((id) => get(t1[id])), b: ids.map((id) => get(t2[id])) };
}
const yearToYear = (t1, t2, key) => { const j = join(t1, t2, key); return { r: corr(j.a, j.b), n: j.ids.length }; };
// A correlation corrected for the unreliability of both measures.
const disattenuate = (r, rel1, rel2) => r / Math.sqrt(rel1 * rel2);
// Log5 in odds-ratio form: the expected rate when a batter's rate pb meets a pitcher's rate pp in a league at lg.
function log5(pb, pp, lg) { const o = (pb / (1 - pb)) * (pp / (1 - pp)) / (lg / (1 - lg)); return o / (1 + o); }

// Resampling. Fisher-Yates on a copy.
function shuffle(a, rng) { const s = a.slice(); for (let i = s.length - 1; i > 0; i--) { const j = rng.int(i + 1); [s[i], s[j]] = [s[j], s[i]]; } return s; }
// Percentile bootstrap: fn(indices) computes the statistic on rows drawn with replacement from 0..n-1.
// Returns { est, ci, se, reps }; opts: { reps: 1000, level: 0.95 }.
function bootstrap(n, fn, rng, opts) {
  const reps = (opts && opts.reps) || 1000; const level = (opts && opts.level) || 0.95; const out = [];
  const all = Array.from({ length: n }, (x, i) => i);
  for (let k = 0; k < reps; k++) { const ix = new Array(n); for (let i = 0; i < n; i++) ix[i] = rng.int(n); const v = fn(ix); if (isFinite(v)) out.push(v); }
  return { est: fn(all), ci: [quantile(out, (1 - level) / 2), quantile(out, (1 + level) / 2)], se: sd(out), reps: out.length };
}
// Two-sided permutation p-value: fn(a, b) against fn(a, shuffled b). (count of |null| >= |observed| + 1) / (reps + 1).
function permutationP(a, b, fn, rng, reps) {
  const obs = fn(a, b); let c = 0; const R = reps || 1000;
  for (let k = 0; k < R; k++) if (Math.abs(fn(a, shuffle(b, rng))) >= Math.abs(obs)) c++;
  return { obs, p: (c + 1) / (R + 1), reps: R };
}
// Autocorrelation by lag pooled over one or more series (each series centred on its own mean; e.g. one per player).
function acf(series, maxLag) {
  const S = Array.isArray(series[0]) ? series : [series]; const out = [];
  const cs = S.map((s) => { const m = mean(s); return s.map((x) => x - m); });
  const den = sum(cs.map((s) => sum(s.map((x) => x * x))));
  for (let L = 1; L <= maxLag; L++) { let num = 0; for (const s of cs) for (let i = L; i < s.length; i++) num += s[i] * s[i - L]; out.push(num / den); }
  return out;
}
// acf with a shuffle null (each series shuffled within itself): [{ lag, r, nullMean, nullSd, p }], p one-sided (r above the null).
function autocorr(series, maxLag, rng, reps) {
  const S = Array.isArray(series[0]) ? series : [series]; const obs = acf(S, maxLag); const R = reps || 1000;
  const nul = obs.map(() => []);
  for (let k = 0; k < R; k++) acf(S.map((s) => shuffle(s, rng)), maxLag).forEach((r, i) => nul[i].push(r));
  return obs.map((r, i) => ({ lag: i + 1, r, nullMean: mean(nul[i]), nullSd: sd(nul[i]), p: (nul[i].filter((x) => x >= r).length + 1) / (R + 1) }));
}

// A binned 2-D table: the mean of v in each cell of x by y, with counts and a normal-approximation interval
// (mean ± z × sd / √n; for 0/1 values the Wilson interval). Bins are [edge, next edge); the top edge is included; values outside are dropped.
function bin2d(x, y, v, xEdges, yEdges, z) {
  const Z = z || 1.96; const nr = xEdges.length - 1; const nc = yEdges.length - 1;
  const cells = Array.from({ length: nr }, () => Array.from({ length: nc }, () => []));
  const bin = (e, t) => { if (!(t >= e[0] && t <= e[e.length - 1])) return -1; let i = 0; while (i < e.length - 2 && t >= e[i + 1]) i++; return i; };
  for (let i = 0; i < x.length; i++) { const r = bin(xEdges, x[i]); const c = bin(yEdges, y[i]); if (r >= 0 && c >= 0 && isFinite(v[i])) cells[r][c].push(v[i]); }
  const ci = (a) => {
    if (a.length < 2) return null; const m = mean(a); const n = a.length;
    if (a.every((t) => t === 0 || t === 1)) { const d = 1 + Z * Z / n; const c = (m + Z * Z / (2 * n)) / d; const h = Z * Math.sqrt(m * (1 - m) / n + Z * Z / (4 * n * n)) / d; return [c - h, c + h]; }
    const h = Z * sd(a) / Math.sqrt(n); return [m - h, m + h];
  };
  return {
    rows: { edges: xEdges }, cols: { edges: yEdges },
    values: cells.map((r) => r.map((a) => (a.length ? mean(a) : null))),
    n: cells.map((r) => r.map((a) => a.length)), ci: cells.map((r) => r.map(ci))
  };
}

module.exports = {
  sum, mean, sd, wmean, quantile, quantiles, corr, pearson: corr, rank, spearman, partial,
  ols, olsFit, inverse, ridge, logistic, spearmanBrown, splitHalf, join, yearToYear, disattenuate, log5,
  shuffle, bootstrap, permutationP, acf, autocorr, bin2d
};
