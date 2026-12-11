// Packet P6, part 2 (called by P6.js run): the multivariate cross-section, the engine's slopes, the gates, the JSON and the brief.
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const cache = require('./cache');
const report = require('./report');
const X = require('./X2');
const P6 = require('./P6');
const { r3, r4, YRS, REPS, MIN_N } = P6;

// Velocity's coefficient in the cross-section: actual run value per 100 pitches on the primary fastball's speed (mph), X2's movement term
// (Stuff with the pitch's speed and its speed gap set to the group's center: movement, extension, release, arm angle and spin only) and X2's Location term.
function multivariate(D, M, A, years, rng) {
  const f = new Float64Array(X.NB), agg = D.P.map(() => ({ n: 0, act: 0, st: 0, ns: 0, loc: 0 }));
  for (let i = 0; i < D.n; i++) {
    const g = D.G[i]; for (let j = 0; j < X.NB; j++) f[j] = D.F[i * X.NB + j];
    const sc = X.scoreRaw(M, g, f, D.XR[i], D.ZN[i], D.Q[i]), c = M.groups[g].center; f[0] = c[0]; f[7] = c[7];
    const ns = X.scoreRaw(M, g, f, D.XR[i], D.ZN[i], D.Q[i]).stuff, a = agg[D.PS[i]];
    a.n++; a.act += D.RV[i]; a.st += sc.stuff; a.ns += ns; a.loc += sc.location;
  }
  const key = new Map(A.season.filter((s) => s.ok).map((s) => [s.y + ':' + s.pid, s])), row = {};
  for (const [k, ix] of D.psKeys) { const s = key.get(k), a = agg[ix]; if (!s || !a.n) continue; const [y, pid] = k.split(':').map(Number);
    (row[y] = row[y] || new Map()).set(pid, { vel: s.vel, sp: s.sp ? 1 : 0, act: 100 * a.act / a.n, st: 100 * a.st / a.n, ns: 100 * a.ns / a.n, loc: 100 * a.loc / a.n }); }
  const MODELS = [['M1', ['vel']], ['M2', ['vel', 'ns']], ['M3', ['vel', 'ns', 'loc']], ['M4', ['vel', 'ns', 'loc', 'sp']]];
  const fit = (rows, ys, vars) => { const X_ = rows.map((r) => vars.map((v) => r[v])), est = S.ols(ys, X_);
    const bt = S.bootstrap(rows.length, (ix) => S.ols(ix.map((i) => ys[i]), ix.map((i) => X_[i]))[1], rng, { reps: REPS }); return { b_vel: r4(est[1]), ci: bt.ci.map(r4), n: rows.length, coef: Object.fromEntries(vars.slice(1).map((v, j) => [v, r4(est[j + 2])])), sd_vel: r3(S.sd(rows.map((r) => r.vel))) }; };
  const out = { same: {}, next: {}, implied: {} };
  for (const y of years) {
    const rs = [...row[y].values()]; out.same[y] = {}; for (const [m, vars] of MODELS) out.same[y][m] = fit(rs, rs.map((r) => r.act), vars);
    const sp = S.mean(rs.map((r) => r.st - r.ns)), sl = rs.map((r) => r.st - r.ns);
    const bt = S.bootstrap(rs.length, (ix) => { const x = ix.map((i) => rs[i].vel), z = ix.map((i) => sl[i]); return S.corr(x, z) * S.sd(z) / S.sd(x); }, rng, { reps: REPS });
    out.implied[y] = { b: r4(bt.est), ci: bt.ci.map(r4), n: rs.length, mean_speed_part: r4(sp) };
    if (row[y + 1]) { const pr = [...row[y]].filter(([pid]) => row[y + 1].has(pid)); out.next[y] = {};
      for (const [m, vars] of MODELS) out.next[y][m] = fit(pr.map(([, r]) => r), pr.map(([pid]) => row[y + 1].get(pid).act), vars); }
  }
  return out;
}

async function run(o) {
  const B3 = require('../load').loadCore(), rng = B3.rng.create(P6.SEED), say = (s) => console.log('  ' + s), man = cache.manifestHash(o.cache);
  const t0 = Date.now(), A = P6.aggregate(await P6.gather(o.cache, YRS, 2400000, say));
  const V = P6.views(A, YRS, rng, true), PV = YRS.map((y) => [y, P6.perceived(A, y, rng)]);
  say('season and game views done (' + Math.round((Date.now() - t0) / 1000) + ' s)');
  let E = null, ENG = null;
  if (o.engine) { const EY = cache.manifest(o.engine); const ys = [...new Set(Object.keys(EY.months).map((m) => +m.slice(0, 4)))].sort();
    const AE = P6.aggregate(await P6.gather(o.engine, ys, 1700000, say)); E = { years: ys, v: P6.views(AE, ys, rng, false) }; }
  const D = await X.gather(o.cache, say), model = JSON.parse(fs.readFileSync(path.join(report.OUT, 'X2-model.json'), 'utf8')).model;
  const MV = multivariate(D, model, A, YRS, rng); say('multivariate done');
  const Pq = new Set(); D.P.forEach((e, k) => { if (e.pa >= 250) Pq.add(k); });
  const delta = V.sd[2025].sd, SEP = P6.sepFit(D, Pq, YRS, rng, delta); say('G-SEP done (' + Math.round((Date.now() - t0) / 1000) + ' s)');
  const res = { A, V, PV, E, MV, SEP, delta, man, runtime: Math.round((Date.now() - t0) / 1000), D: { n: D.n, pitches: D.rows } };
  return require('./P6brief').write(o, res);
}
module.exports = { run };
