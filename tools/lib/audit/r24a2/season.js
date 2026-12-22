// R2.4a, the re-run: r24a/season.js with each unit's mean rpm (fork.md section 2): one season of a copy of the repo, as units, the hanger rows and the league line.
// LEVERS='{"f":0.25,...}' node season.js REPO_ROOT SEED OUT.json   (REPO_ROOT: any copy of js/, tools/ and index.html; LEVERS: see tweak.js)
'use strict';
const fs = require('fs'), path = require('path');
const [root, seed, out] = [path.resolve(process.argv[2]), process.argv[3], process.argv[4]];
process.env.B3_TWEAK = path.join(__dirname, 'tweak.js');
const P = require(path.join(root, 'tools/pitchladder.js')), LL = require(path.join(root, 'tools/lib/leagueline.js'));
const J = JSON.parse(fs.readFileSync(path.join(root, 'tools/lib/audit/r21f-targets.json'), 'utf8')), RV = J.rv['2025'];
const t0 = Date.now(), { rows, bad } = P.play({ games: 2430, seed }), ms = Date.now() - t0;
const { B3, L, S, mz } = globalThis.__r24a, U = {}, F = {}, mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
for (const r of rows) {
  const k = r.pid + '|' + r.type, u = U[k] || (U[k] = { n: 0, ivb: 0, hb: 0, v: 0, vaa: 0, eff: 0, rpm: 0, sw: 0, wh: 0, aa: r.ang, la: 0, bip: 0, p: [] });
  u.n++; u.ivb += r.ivb; u.hb += r.hb; u.v += r.v; u.vaa += r.vaa; u.eff += r.eff; u.rpm += r.rpm; u.sw += r.swing; u.wh += r.whiff;
  if (r.inplay && Number.isFinite(r.la)) { u.la += r.la; u.bip++; }
  u.p.push(r);
  const f = F[r.pid] || (F[r.pid] = { pa: 0, k: 0 }); f.pa += r.pa; f.k += r.k;
}
// The hanger, as pitchladder's scatterRows (its estimate, no bootstrap).
const H = {}, add = (t, u) => { const h = H[t] || (H[t] = [0, 0, 0, 0]); for (let i = 0; i < 4; i++) h[i] += u[i]; };
// The seam draw is read from the id on any copy (residOf's m is idZ's 'TYPE|m'), so the head's seam slope is a placebo with the same noise.
// SALT: a diagnostic copy whose residOf puts this before every id (another set of own draws).
const SEAM = { FF: 0.96, SI: 1.59, FC: 1.32, SL: 2.45, CU: 2.28, CH: 2.28, FS: 1.88 }, units = [];
for (const k in U) {
  const u = U[k], [id, t] = k.split('|'), g = u.p, K = J.line[t], o = mz[id] || { m: {} };
  if (g.length >= J.minHanger && K) {
    const mv = mean(g.map((r) => r.ivb)), mh = mean(g.map((r) => r.hb)), d = g.map((r) => (r.ivb - mv) * K.dv + (r.hb - mh) * K.dh), a = [0, 0, 0, 0];
    d.map((x, i) => i).sort((i, j) => d[i] - d[j]).forEach((i, rk) => {
      const dec = Math.min(9, Math.floor(10 * rk / d.length)), v = (dec === 0 || dec === 9) && RV[g[i].c] ? RV[g[i].c][g[i].res] : NaN;
      if (Number.isFinite(v)) { a[dec ? 2 : 0] += v; a[dec ? 3 : 1]++; }
    });
    add(t, a); add('all', a);
  }
  units.push({ y: seed, id: seed + ':' + id, t, n: u.n, ivb: u.ivb / u.n, hb: u.hb / u.n, v: u.v / u.n, vaa: u.vaa / u.n, eff: u.eff / u.n, rpm: u.rpm / u.n, aa: u.aa, sw: u.sw, wh: u.wh,
    seam: SEAM[t] * B3.ratings.idZ({ id: (process.env.SALT || '') + id }, t + '|m'), mz: o.m[t], spin: o.spin, la: u.bip ? u.la / u.bip : null, bip: u.bip });
}
const line = LL.line(B3, L, S, Object.assign({ sOuts: 1, rOuts: 1, starts: 1, sP: 1 }), ms, 0), b = B3.stats.constants(L, S).bat;
const sw = rows.reduce((s, r) => s + r.swing, 0);
line.whiff = 100 * rows.reduce((s, r) => s + r.whiff, 0) / sw;
line.babip = (b.H - b.HR) / (b.AB - b.K - b.HR + (b.SF || 0));
const sp = {}; for (const r of rows) if (r.start) sp[r.g + r.pid] = 1;
line.sp_pitches = rows.filter((r) => sp[r.g + r.pid]).length / Object.keys(sp).length;
const kp = Object.values(F).filter((f) => f.pa >= 200).map((f) => 100 * f.k / f.pa), km = mean(kp);
line.k_sd = Math.sqrt(mean(kp.map((x) => (x - km) ** 2)) - mean(kp.map((x) => x * (100 - x))) / mean(Object.values(F).filter((f) => f.pa >= 200).map((f) => f.pa)));
line.mix = {}; for (const r of rows) line.mix[r.type] = (line.mix[r.type] || 0) + 100 / rows.length;
fs.writeFileSync(out, JSON.stringify({ seed, ms, align: bad.align, levers: process.env.LEVERS || null, line, hanger: Object.fromEntries(Object.entries(H).map(([t, h]) => [t, 100 * (h[0] / h[1] - h[2] / h[3])])), units }));
console.log(out, (ms / 1000).toFixed(0) + ' s', 'align', bad.align, 'runs', line['league.runs'].toFixed(2));
