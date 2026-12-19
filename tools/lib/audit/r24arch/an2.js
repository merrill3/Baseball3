const rows = require(process.argv[2] || './mastery.json');
const corr = (a, b) => { const n = a.length, ma = a.reduce((s, v) => s + v, 0) / n, mb = b.reduce((s, v) => s + v, 0) / n; let c = 0, va = 0, vb = 0; for (let i = 0; i < n; i++) { c += (a[i] - ma) * (b[i] - mb); va += (a[i] - ma) ** 2; vb += (b[i] - mb) ** 2; } return c / Math.sqrt(va * vb); };
const resid = (y, xs) => { // residual of y on xs (OLS with intercept), simple normal equations
  const n = y.length, k = xs.length + 1, X = y.map((_, i) => [1, ...xs.map((x) => x[i])]);
  const A = Array.from({ length: k }, () => Array(k).fill(0)), b = Array(k).fill(0);
  for (let i = 0; i < n; i++) for (let a = 0; a < k; a++) { b[a] += X[i][a] * y[i]; for (let c = 0; c < k; c++) A[a][c] += X[i][a] * X[i][c]; }
  for (let a = 0; a < k; a++) for (let r = 0; r < k; r++) if (r !== a) { const f = A[r][a] / A[a][a]; for (let c = 0; c < k; c++) A[r][c] -= f * A[a][c]; b[r] -= f * b[a]; }
  const be = b.map((v, a) => v / A[a][a]); return y.map((v, i) => v - X[i].reduce((s, x, j) => s + x * be[j], 0)); };
const FF = rows.filter((r) => r.t === 'FF' && r.aa !== null);
const w = FF.map((r) => r.whiff), v = FF.map((r) => r.v), aa = FF.map((r) => r.aa), ivb = FF.map((r) => r.ivb), pz = FF.map((r) => r.pfxz), vaa = FF.map((r) => r.vaa);
console.log('FF n', FF.length, 'r(ivb, pfx_z*12)', corr(ivb, pz).toFixed(2), 'mean ivb', (ivb.reduce((a, b) => a + b) / ivb.length).toFixed(1), 'r(ivb, arm angle)', corr(ivb, aa).toFixed(2));
console.log('r(whiff, ivb) raw', corr(w, ivb).toFixed(2), '| velo held', corr(resid(w, [v]), resid(ivb, [v])).toFixed(2), '| velo + arm angle held', corr(resid(w, [v, aa]), resid(ivb, [v, aa])).toFixed(2), '| r(whiff, vaa) velo held', corr(resid(w, [v]), resid(vaa, [v])).toFixed(2));
for (const t of ['SL', 'CU', 'CH', 'FF']) {
  const R = rows.filter((r) => r.t === t && r.aa !== null), ms = R.map((r) => Math.hypot(r.ivbSd, r.hbSd)), W = R.map((r) => r.whiff), RV = R.map((r) => r.rv100);
  const ctl = [R.map((r) => r.v), R.map((r) => r.ivb), R.map((r) => r.hb), R.map((r) => r.aa)];
  console.log(t + ': consistency (moveSD) vs whiff, shape+velo+slot held: ' + corr(resid(W, ctl), resid(ms, ctl)).toFixed(2) + '; vs RV/100: ' + corr(resid(RV, ctl), resid(ms, ctl)).toFixed(2));
}
