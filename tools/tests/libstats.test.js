// The analysis tools' shared statistics and CSV reader (ratings overhaul packet A1): tools/lib/stats.js and tools/lib/csv.js
// against known answers. (Named libstats so it doesn't collide with stats.test.js, which tests the game's B3.stats.)
'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const zlib = require('zlib');
const { loadCore } = require('../lib/load');
const S = require('../lib/stats');
const csv = require('../lib/csv');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const near = (a, b, msg, tol) => assert.ok(Math.abs(a - b) < (tol || 1e-9), (msg || '') + ': ' + a + ' vs ' + b);

  t('means, spread and quantiles', () => {
    near(S.mean([1, 2, 3, 4]), 2.5, 'mean');
    near(S.sd([2, 4, 4, 4, 5, 5, 7, 9]), Math.sqrt(32 / 7), 'sd (n - 1)');
    near(S.wmean([1, 3], [3, 1]), 1.5, 'weighted mean');
    near(S.quantile([1, 2, 3, 4, 5], 0.5), 3, 'median');
    near(S.quantile([1, 2, 3, 4], 0.25), 1.75, 'type-7 quantile');
    assert.deepStrictEqual(S.quantiles([0, 10, 20, 30, 40], [5, 50, 95]), { 5: 2, 50: 20, 95: 38 });
  });

  t('Pearson, Spearman and partial r on fixed vectors', () => {
    const x = [1, 2, 3, 4, 5]; const y = [2, 4, 5, 4, 5];
    near(S.corr(x, y), 0.7745966692414834, 'Pearson', 1e-12);
    near(S.corr(x, x.map((v) => 3 - 2 * v)), -1, 'a perfect negative line');
    assert.deepStrictEqual(S.rank([10, 20, 20, 5]), [2, 3.5, 3.5, 1]);
    near(S.spearman([1, 2, 3, 4, 5], [1, 8, 27, 64, 125]), 1, 'Spearman of a monotone curve');
    near(S.spearman(x, y), 0.7378647873726218, 'Spearman with ties', 1e-12);
    // One control: partial r against the textbook formula (r_ab - r_az r_bz) / sqrt((1 - r_az²)(1 - r_bz²)).
    const z = [1, 2, 3, 4, 5, 6]; const a = [2, 1, 4, 3, 7, 5]; const b = [1, 3, 2, 5, 4, 8];
    const [ab, az, bz] = [S.corr(a, b), S.corr(a, z), S.corr(b, z)];
    near(S.partial(a, b, z.map((v) => [v])), (ab - az * bz) / Math.sqrt((1 - az * az) * (1 - bz * bz)), 'partial r', 1e-12);
  });

  t('OLS on an exact line, then with noise (standard errors and R²)', () => {
    const X = [[0, 1], [1, 0], [2, 3], [3, 1], [4, 4], [5, 2]];
    const y = X.map(([a, b]) => 1 + 2 * a - 3 * b);
    const f = S.olsFit(y, X);
    [1, 2, -3].forEach((v, i) => near(f.b[i], v, 'coef ' + i, 1e-9));
    near(f.r2, 1, 'R² of an exact line');
    // y = 2x + noise: slope SE against the textbook formula s / sqrt(Sxx).
    const xs = [1, 2, 3, 4, 5, 6, 7, 8]; const ys = xs.map((v, i) => 2 * v + [0.3, -0.2, 0.1, -0.4, 0.2, 0.0, -0.1, 0.3][i]);
    const g = S.olsFit(ys, xs.map((v) => [v]));
    const s2 = g.resid.reduce((s, e) => s + e * e, 0) / (xs.length - 2); const Sxx = xs.reduce((s, v) => s + (v - 4.5) ** 2, 0);
    near(g.se[1], Math.sqrt(s2 / Sxx), 'slope SE', 1e-12);
    near(g.r2, S.corr(xs, ys) ** 2, 'R² = r² for one predictor', 1e-12);
    // Ridge: no penalty is OLS; a big penalty shrinks the slope toward 0.
    near(S.ridge(ys, xs.map((v) => [v]), 0)[1], g.b[1], 'ridge at 0', 1e-9);
    assert.ok(Math.abs(S.ridge(ys, xs.map((v) => [v]), 1000)[1]) < 0.5 * g.b[1]);
  });

  t('a logistic fit on B3.rng-made data recovers its slope within 10%', () => {
    const rng = B3.rng.create('libstats-logit'); const X = []; const y = [];
    for (let i = 0; i < 5000; i++) { const x = rng.normal(0, 1); X.push([x]); y.push(rng.chance(1 / (1 + Math.exp(-(-0.5 + 1.2 * x)))) ? 1 : 0); }
    const f = S.logistic(y, X, 0);
    assert.ok(f.converged, 'IRLS converged');
    assert.ok(Math.abs(f.b[1] / 1.2 - 1) < 0.10, 'slope ' + f.b[1]);
    assert.ok(Math.abs(f.b[0] + 0.5) < 0.15, 'intercept ' + f.b[0]);
    assert.ok(f.se[1] > 0.01 && f.se[1] < 0.1, 'slope SE ' + f.se[1]);
    assert.ok(S.logistic(y, X, 2000).b[1] < f.b[1], 'ridge shrinks the slope');
  });

  t('reliability, the year-to-year join, disattenuation and log5', () => {
    near(S.spearmanBrown(0.5), 2 / 3, 'Spearman-Brown of 0.5', 1e-12);
    near(S.spearmanBrown(0.5, 3), 0.75, 'k = 3');
    const h = S.splitHalf([1, 2, 3, 4], [2, 3, 4, 5]); near(h.r, 1, 'halves'); near(h.sb, 1, 'sb'); assert.strictEqual(h.n, 4);
    const j = S.join({ a: 1, b: 2, c: 3, d: NaN }, { b: 20, c: 30, d: 40, e: 50 });
    assert.deepStrictEqual(j, { ids: ['b', 'c'], a: [2, 3], b: [20, 30] });
    assert.deepStrictEqual(S.join({ a: { v: 1 } }, { a: { v: 2 } }, 'v').b, [2]);
    near(S.yearToYear({ a: 1, b: 2, c: 3 }, { a: 2, b: 4, c: 7 }).r, S.corr([1, 2, 3], [2, 4, 7]), 'y2y');
    near(S.disattenuate(0.3, 0.5, 0.8), 0.3 / Math.sqrt(0.4), 'disattenuated');
    near(S.log5(0.25, 0.25, 0.25), 0.25, 'league meets league');
    near(S.log5(0.3, 0.2, 0.25), (6 / 14 * 0.25 / (1 / 3)) / (1 + 6 / 14 * 0.25 / (1 / 3)), 'odds ratio', 1e-12);
  });

  t('bootstrap and permutation are seeded (same seed, same answer)', () => {
    const r0 = B3.rng.create(1); const a = []; const b = [];
    for (let i = 0; i < 200; i++) { const x = r0.normal(0, 1); a.push(x); b.push(0.5 * x + r0.normal(0, 1)); }
    const fn = (ix) => S.corr(ix.map((i) => a[i]), ix.map((i) => b[i]));
    const b1 = S.bootstrap(a.length, fn, B3.rng.create(20261210)); const b2 = S.bootstrap(a.length, fn, B3.rng.create(20261210));
    assert.deepStrictEqual(b1, b2);
    assert.ok(b1.ci[0] < b1.est && b1.est < b1.ci[1] && b1.ci[0] > 0.2 && b1.ci[1] < 0.7, JSON.stringify(b1));
    assert.strictEqual(b1.reps, 1000);
    const p1 = S.permutationP(a, b, S.corr, B3.rng.create(5), 500);
    assert.deepStrictEqual(p1, S.permutationP(a, b, S.corr, B3.rng.create(5), 500));
    assert.ok(p1.p < 0.01, 'a real correlation');
    assert.ok(S.permutationP(a, a.map(() => r0.normal(0, 1)), S.corr, B3.rng.create(5), 500).p > 0.01, 'noise');
  });

  t('autocorrelation by lag beats the shuffle null only when it is there', () => {
    const rng = B3.rng.create('acf'); const ar = []; const noise = [];
    for (let s = 0; s < 20; s++) {
      const x = []; const w = []; let v = 0;
      for (let i = 0; i < 100; i++) { v = 0.6 * v + rng.normal(0, 1); x.push(v); w.push(rng.normal(0, 1)); }
      ar.push(x); noise.push(w);
    }
    near(S.acf([1, -1, 1, -1, 1, -1], 1)[0], -5 / 6, 'alternating series');
    const A = S.autocorr(ar, 2, B3.rng.create(9), 200); const N = S.autocorr(noise, 2, B3.rng.create(9), 200);
    assert.ok(A[0].r > 0.45 && A[0].r < 0.7 && A[0].p < 0.01, JSON.stringify(A[0]));
    assert.ok(A[1].r > A[0].r * 0.4 && A[1].r < A[0].r, 'lag 2 decays');
    assert.ok(Math.abs(N[0].r) < 0.1 && N[0].p > 0.01, JSON.stringify(N[0]));
    assert.deepStrictEqual(A, S.autocorr(ar, 2, B3.rng.create(9), 200));
  });

  t('a binned 2-D table with counts and intervals', () => {
    const x = [0.5, 0.5, 1.5, 1.5, 1.5, 2, 3]; const y = [0, 1, 0, 0, 1, 1, 0]; const v = [1, 0, 1, 1, 0, 1, 1];
    const T = S.bin2d(x, y, v, [0, 1, 2], [0, 1, 2]);
    assert.deepStrictEqual(T.n, [[1, 1], [2, 2]]); // 2 lands in the top bin; 3 is outside
    assert.deepStrictEqual(T.values, [[1, 0], [1, 0.5]]);
    assert.strictEqual(T.ci[0][0], null);
    const w = T.ci[1][1]; assert.ok(w[0] > 0 && w[1] < 1 && w[0] < 0.5 && w[1] > 0.5, 'Wilson interval inside 0..1');
    const U = S.bin2d([0.1, 0.2, 0.3], [0, 0, 0], [2, 4, 6], [0, 1], [0, 1]);
    near(U.ci[0][0][1] - 4, 1.96 * 2 / Math.sqrt(3), 'normal interval');
  });

  t('csv reads whole files and streams plain and gzipped ones', async () => {
    const d = fs.mkdtempSync(path.join(os.tmpdir(), 'b3csv-'));
    try {
      const f = path.join(d, 'a.csv');
      fs.writeFileSync(f, '﻿id,"last_name, first_name",x\n1,"Doe, Jo",2.5\n2,"Roe, Al",\n');
      assert.deepStrictEqual(csv.rows(f), [{ id: '1', 'last_name, first_name': 'Doe, Jo', x: '2.5' }, { id: '2', 'last_name, first_name': 'Roe, Al', x: '' }]);
      const g = path.join(d, 'b.tsv.gz');
      fs.writeFileSync(g, zlib.gzipSync('a\tb\n1\t2\n\n3\t4\n'));
      assert.deepStrictEqual(csv.rows(g), [{ a: '1', b: '2' }, { a: '', b: undefined }, { a: '3', b: '4' }]); // rows() keeps a blank line; each() skips it
      const got = []; const n = await csv.each(g, (r, h, i) => got.push([h.join(), r.join('|'), i]));
      assert.strictEqual(n, 2);
      assert.deepStrictEqual(got, [['a,b', '1|2', 0], ['a,b', '3|4', 1]]);
      const seen = []; assert.strictEqual(await csv.lines(f, (l) => seen.push(l)), 3);
      assert.strictEqual(seen[0], 'id,"last_name, first_name",x');
      const parsed = []; await csv.each(f, (r) => parsed.push(r[1])); assert.deepStrictEqual(parsed, ['Doe, Jo', 'Roe, Al']);
    } finally { fs.rmSync(d, { recursive: true, force: true }); }
  });
};
