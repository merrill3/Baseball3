// A season's arsenals as MLB's are read (R2.4 step 3; step 2's definitions, r24-02/fork.md): pitcher-seasons of 300+ pitches, a pitch
// owned at 3 % or more, the role by where most of the pitches were thrown. season.js stores it as "arsenal" in every season's file:
//   SP, RP: { n, size, sizes: { 2: % ... }, own: { FF: % ... }, rank: [the 1st to 6th pitch's mean share, %],
//             k_pct, k_sd (the spread of K % between pitchers of 100+ batters, the draw's own noise taken out),
//             byrank: [whiffs a swing of the 1st to 5th pitch less the same type, batter's side, count and role, points], byrank_n }
//   k_sd: the same over both roles together;  busiest: mean innings of the ten busiest relievers
'use strict';
const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
const mean = (v) => (v.length ? v.reduce((a, b) => a + b, 0) / v.length : null);
function spread(list) { // [[K, batters faced]]: the SD of true rates, points
  const l = list.filter((x) => x[1] >= 100); if (l.length < 10) return null;
  const p = l.map((x) => x[0] / x[1]), m = mean(p), v = p.reduce((a, x) => a + (x - m) ** 2, 0) / (l.length - 1);
  return 100 * Math.sqrt(Math.max(0, v - mean(l.map((x, i) => p[i] * (1 - p[i]) / x[1]))));
}
function read(rows, starter, B3, S) {
  const P = {}, C = {}, out = {};
  for (const r of rows) {
    const p = P[r.pid] || (P[r.pid] = { n: 0, st: 0, t: {}, k: 0, bf: 0 });
    p.n++; if (starter[r.g + '|' + r.pid]) p.st++; p.t[r.type] = (p.t[r.type] || 0) + 1;
    if (r.pa) { p.bf++; p.k += r.k; }
  }
  for (const id in P) { const p = P[id]; p.role = 2 * p.st >= p.n ? 'SP' : 'RP'; p.own = TYPES.filter((t) => (p.t[t] || 0) >= 0.03 * p.n).sort((a, b) => p.t[b] - p.t[a]); p.at = {}; p.own.forEach((t, i) => { p.at[t] = i; }); }
  const key = (r) => r.type + r.stand + r.c + P[r.pid].role;
  for (const r of rows) if (r.swing && P[r.pid].n >= 300) { const c = C[key(r)] || (C[key(r)] = [0, 0]); c[0]++; c[1] += r.whiff; }
  const W = { SP: [], RP: [] };
  for (const r of rows) if (r.swing && P[r.pid].n >= 300) {
    const p = P[r.pid], i = p.at[r.type], c = C[key(r)]; if (i === undefined) continue;
    const w = W[p.role][i] || (W[p.role][i] = [0, 0]); w[0]++; w[1] += r.whiff - c[1] / c[0];
  }
  const all = Object.values(P);
  for (const role of ['SP', 'RP']) {
    const q = all.filter((p) => p.role === role && p.n >= 300), o = out[role] = { n: q.length, size: mean(q.map((p) => p.own.length)), sizes: {}, own: {}, rank: [] };
    for (let k = 2; k <= 7; k++) o.sizes[k] = 100 * q.filter((p) => p.own.length === k).length / q.length;
    for (const t of TYPES) o.own[t] = 100 * q.filter((p) => p.at[t] !== undefined).length / q.length;
    const sh = q.map((p) => TYPES.map((t) => (p.t[t] || 0) / p.n).sort((a, b) => b - a));
    for (let k = 0; k < 6; k++) o.rank.push(100 * mean(sh.map((s) => s[k])));
    const m = all.filter((p) => p.role === role); o.k_pct = 100 * m.reduce((a, p) => a + p.k, 0) / m.reduce((a, p) => a + p.bf, 0);
    o.k_sd = spread(m.map((p) => [p.k, p.bf]));
    o.byrank = [0, 1, 2, 3, 4].map((i) => (W[role][i] ? 100 * W[role][i][1] / W[role][i][0] : null)); o.byrank_n = [0, 1, 2, 3, 4].map((i) => (W[role][i] ? W[role][i][0] : 0));
  }
  out.k_sd = spread(all.map((p) => [p.k, p.bf]));
  out.busiest = mean(B3.stats.players(globalThis.__b3rule.L, S, 'pit', B3.stats.constants(globalThis.__b3rule.L, S)).filter((r) => 2 * r.line.GS < r.line.G).map((r) => r.line.outs / 3).sort((a, b) => b - a).slice(0, 10));
  return out;
}
module.exports = { read, spread, TYPES };
