const rows = require(process.argv[2] || './mastery.json');
const fold = { ST: 'SL', KC: 'CU' }; // keep ST separate? report both
const SIZE = { FF: (r) => [r.ivb, r.hb], SI: (r) => [r.hb, -r.ivb], SL: (r) => [-r.hb, -r.ivb], ST: (r) => [-r.hb, -r.ivb], CU: (r) => [-r.ivb, -r.hb], KC: (r) => [-r.ivb, -r.hb], CH: (r) => [-r.ivb, r.hb], FS: (r) => [-r.ivb, r.hb], FC: (r) => [-r.hb, r.ivb] };
const LAB = { FF: ['rise', 'run'], SI: ['run', 'sink'], SL: ['sweep', 'drop'], ST: ['sweep', 'drop'], CU: ['drop', 'sweep'], KC: ['drop', 'sweep'], CH: ['drop', 'fade'], FS: ['drop', 'fade'], FC: ['cut', 'rise'] };
// OLS: standardized betas of y on X (columns), returns betas
function ols(X, y) {
  const n = y.length, k = X[0].length;
  const mu = Array(k).fill(0), sdv = Array(k).fill(0); let my = 0, sy = 0;
  for (let i = 0; i < n; i++) { for (let j = 0; j < k; j++) mu[j] += X[i][j] / n; my += y[i] / n; }
  for (let i = 0; i < n; i++) { for (let j = 0; j < k; j++) sdv[j] += (X[i][j] - mu[j]) ** 2 / n; sy += (y[i] - my) ** 2 / n; }
  const Z = X.map((r) => r.map((v, j) => (v - mu[j]) / Math.sqrt(sdv[j]))), zy = y.map((v) => (v - my) / Math.sqrt(sy));
  const A = Array.from({ length: k }, () => Array(k).fill(0)), b = Array(k).fill(0);
  for (let i = 0; i < n; i++) for (let a = 0; a < k; a++) { b[a] += Z[i][a] * zy[i]; for (let c = 0; c < k; c++) A[a][c] += Z[i][a] * Z[i][c]; }
  // solve
  for (let a = 0; a < k; a++) { let p = a; for (let r = a + 1; r < k; r++) if (Math.abs(A[r][a]) > Math.abs(A[p][a])) p = r; [A[a], A[p]] = [A[p], A[a]]; [b[a], b[p]] = [b[p], b[a]];
    for (let r = 0; r < k; r++) if (r !== a) { const f = A[r][a] / A[a][a]; for (let c = a; c < k; c++) A[r][c] -= f * A[a][c]; b[r] -= f * b[a]; } }
  const beta = b.map((v, a) => v / A[a][a]);
  // R2
  let ss = 0; for (let i = 0; i < n; i++) { let p = 0; for (let j = 0; j < k; j++) p += beta[j] * Z[i][j]; ss += (zy[i] - p) ** 2; }
  return { beta, r2: 1 - ss / n, sy: Math.sqrt(sy) };
}
const corr = (a, b) => { const n = a.length, ma = a.reduce((s, v) => s + v, 0) / n, mb = b.reduce((s, v) => s + v, 0) / n; let c = 0, va = 0, vb = 0; for (let i = 0; i < n; i++) { c += (a[i] - ma) * (b[i] - mb); va += (a[i] - ma) ** 2; vb += (b[i] - mb) ** 2; } return c / Math.sqrt(va * vb); };
const f2 = (x) => (x >= 0 ? '+' : '') + x.toFixed(2);
console.log('type  n    | whiff/swing: beta  velo  size1 size2 moveSD relSD locSD  R2 | RV/100: velo size1 size2 moveSD relSD locSD  R2');
for (const t of ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS']) {
  const R = rows.filter((r) => r.t === t);
  const X = R.map((r) => [r.v, ...SIZE[t](r), Math.hypot(r.ivbSd, r.hbSd), r.relSd, r.locSd]);
  const w = ols(X, R.map((r) => r.whiff)), v = ols(X, R.map((r) => r.rv100));
  console.log(t.padEnd(4) + String(R.length).padStart(5) + ' | ' + LAB[t].join('/').padEnd(11) + w.beta.map(f2).join(' ') + '  ' + w.r2.toFixed(2) + ' | ' + v.beta.map(f2).join(' ') + '  ' + v.r2.toFixed(2));
}
// year to year repeatability
console.log('\nyear-to-year r (same pitcher, same type, consecutive seasons):');
const by = new Map(); for (const r of rows) by.set(r.key + '|' + r.y, r);
for (const t of ['FF', 'SL', 'CU', 'CH', 'SI']) {
  const pairs = []; for (const r of rows) if (r.t === t) { const nx = by.get(r.key + '|' + (+r.y + 1)); if (nx) pairs.push([r, nx]); }
  const m = { velo: (r) => r.v, size1: (r) => SIZE[t](r)[0], size2: (r) => SIZE[t](r)[1], moveSD: (r) => Math.hypot(r.ivbSd, r.hbSd), relSD: (r) => r.relSd, locSD: (r) => r.locSd, whiff: (r) => r.whiff, rv100: (r) => r.rv100 };
  console.log(t + ' (' + pairs.length + ' pairs): ' + Object.entries(m).map(([k, f]) => k + ' ' + corr(pairs.map((p) => f(p[0])), pairs.map((p) => f(p[1]))).toFixed(2)).join(', '));
}
// spread of moveSD across pitchers, and raw size of effects in natural units for FF and SL
for (const t of ['FF', 'SL', 'CH']) {
  const R = rows.filter((r) => r.t === t), ms = R.map((r) => Math.hypot(r.ivbSd, r.hbSd)), s1 = R.map((r) => SIZE[t](r)[0]);
  const q = (a, p) => a.slice().sort((x, y) => x - y)[Math.floor(p * a.length)];
  console.log(t + ': moveSD p10/p50/p90 ' + [0.1, 0.5, 0.9].map((p) => q(ms, p).toFixed(2)).join('/') + ' in; ' + LAB[t][0] + ' p10/p50/p90 ' + [0.1, 0.5, 0.9].map((p) => q(s1, p).toFixed(1)).join('/') + ' in');
}
console.log('\nraw r with whiff / rv100:');
for (const t of ['FF', 'SI', 'SL', 'ST', 'CU', 'CH']) {
  const R = rows.filter((r) => r.t === t), w = R.map((r) => r.whiff), v = R.map((r) => r.rv100);
  const m = { velo: (r) => r.v, [LAB[t][0]]: (r) => SIZE[t](r)[0], [LAB[t][1]]: (r) => SIZE[t](r)[1], moveSD: (r) => Math.hypot(r.ivbSd, r.hbSd), relSD: (r) => r.relSd, locSD: (r) => r.locSd };
  console.log(t + ': ' + Object.entries(m).map(([k, f]) => k + ' ' + corr(R.map(f), w).toFixed(2) + '/' + corr(R.map(f), v).toFixed(2)).join(', '));
}
