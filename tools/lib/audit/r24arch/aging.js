// The architect's aging test (state.md 390, written before the data): the delta method on cache v2, pitcher x type, consecutive seasons.
// node aging.js CACHE [CACHE ...] [--adj]   (--adj, state.md 395: each transition's all-pairs weighted mean change is removed first,
// so a league-wide year shift isn't read as aging; written before v3's numbers were seen)
'use strict';
const cache = require('../cache');
const SIZE = { FF: (r) => [r.ivb, r.hb], SI: (r) => [r.hb, -r.ivb], FC: (r) => [-r.hb, r.ivb], SL: (r) => [-r.hb, -r.ivb], ST: (r) => [-r.hb, -r.ivb], CU: (r) => [-r.ivb, -r.hb], KC: (r) => [-r.ivb, -r.hb], CH: (r) => [-r.ivb, r.hb], FS: (r) => [-r.ivb, r.hb] };
const G = new Map(), P = new Map();
const mk = () => ({ n: 0, v: 0, aa: 0, naa: 0, iv: 0, iv2: 0, hb: 0, hb2: 0, rx: 0, rx2: 0, rz: 0, rz2: 0, nr: 0, inz: 0, heart: 0, nz: 0, chase: 0, out: 0, osw: 0, sw: 0, wh: 0, xw: 0, nxw: 0, re: 0, nre: 0, age: 0, nage: 0 });
(async () => {
  const DIRS = process.argv.slice(2).filter((a) => !a.startsWith('--')), ADJ = process.argv.includes('--adj');
  for (const DIR of DIRS) await cache.each(DIR, (r) => {
    if (!SIZE[r.pitch_type] || r.ivb === null || r.hb === null || r.release_speed === null) return;
    const y = +r.game_date.slice(0, 4), k = r.pitcher + '|' + y + '|' + r.pitch_type;
    let g = G.get(k); if (!g) G.set(k, g = Object.assign(mk(), { p: r.pitcher, y, t: r.pitch_type }));
    const pk = r.pitcher + '|' + y; let p = P.get(pk); if (!p) P.set(pk, p = { n: 0, types: {} }); p.n++; p.types[r.pitch_type] = (p.types[r.pitch_type] || 0) + 1;
    const hb = r.p_throws === 'R' ? r.hb : -r.hb;
    g.n++; g.v += r.release_speed; g.iv += r.ivb; g.iv2 += r.ivb ** 2; g.hb += hb; g.hb2 += hb * hb;
    if (r.arm_angle !== null) { g.aa += r.arm_angle; g.naa++; }
    if (r.age_pit !== null) { g.age += r.age_pit; g.nage++; }
    if (r.release_pos_x !== null) { const x = r.p_throws === 'R' ? r.release_pos_x : -r.release_pos_x; g.rx += x; g.rx2 += x * x; g.rz += r.release_pos_z; g.rz2 += r.release_pos_z ** 2; g.nr++; }
    if (r.zone) { g.nz++; if (r.zone === 'heart' || r.zone === 'shadowIn') g.inz++; if (r.zone === 'heart') g.heart++;
      if (r.zone === 'chase' || r.zone === 'waste') { g.out++; if (r.zone === 'chase') g.chase++; if (r.swing) g.osw++; } }
    if (r.swing) { g.sw++; g.wh += r.whiff; }
    if (r.estimated_woba_using_speedangle !== null && r.inplay) { g.xw += r.estimated_woba_using_speedangle; g.nxw++; }
    if (r.delta_run_exp !== null) { g.re += r.delta_run_exp; g.nre++; }
  }, { cols: ['game_date', 'pitcher', 'pitch_type', 'p_throws', 'ivb', 'hb', 'release_speed', 'arm_angle', 'age_pit', 'release_pos_x', 'release_pos_z', 'zone', 'swing', 'whiff', 'inplay', 'estimated_woba_using_speedangle', 'delta_run_exp'] });
  const sd = (s, s2, n) => Math.sqrt(Math.max(0, s2 / n - (s / n) ** 2));
  const rows = [];
  for (const g of G.values()) {
    if (g.n < 200 || !g.naa || !g.nage) continue;
    const n = g.n, p = P.get(g.p + '|' + g.y);
    const r = { p: g.p, y: g.y, t: g.t, n, age: g.age / g.nage, velo: g.v / n, slot: g.aa / g.naa, ivb: g.iv / n, hb: g.hb / n,
      moveSD: Math.hypot(sd(g.iv, g.iv2, n), sd(g.hb, g.hb2, n)), relSD: 12 * Math.hypot(sd(g.rx, g.rx2, g.nr), sd(g.rz, g.rz2, g.nr)),
      inZone: 100 * g.inz / g.nz, heart: 100 * g.heart / g.nz, chaseBand: 100 * g.chase / Math.max(1, g.out),
      usage: 100 * n / p.n, types: Object.values(p.types).filter((c) => c >= 50).length,
      whiff: g.sw ? 100 * g.wh / g.sw : null, chaseRate: g.out ? 100 * g.osw / g.out : null, xwOBAcon: g.nxw ? g.xw / g.nxw : null, rv100: -100 * g.re / g.nre };
    [r.s1, r.s2] = SIZE[g.t](r); rows.push(r);
  }
  // shape for the slot: residual of s1, s2 on slot within season x type
  const groups = {}; for (const r of rows) (groups[r.y + r.t] = groups[r.y + r.t] || []).push(r);
  for (const R of Object.values(groups)) for (const k of ['s1', 's2']) {
    const n = R.length, mx = R.reduce((a, r) => a + r.slot, 0) / n, my = R.reduce((a, r) => a + r[k], 0) / n;
    let c = 0, v = 0; for (const r of R) { c += (r.slot - mx) * (r[k] - my); v += (r.slot - mx) ** 2; }
    const b = c / v; for (const r of R) r[k + 'slot'] = r[k] - my - b * (r.slot - mx);
  }
  const by = new Map(); for (const r of rows) by.set(r.p + '|' + r.t + '|' + r.y, r);
  const pairs = []; for (const r of rows) { const nx = by.get(r.p + '|' + r.t + '|' + (r.y + 1)); if (nx) pairs.push({ a: r, b: nx, w: Math.min(r.n, nx.n) }); }
  const M0 = ['velo', 'slot', 's1slot', 's2slot', 'moveSD', 'relSD', 'inZone', 'heart', 'chaseBand', 'usage', 'types', 'whiff', 'chaseRate', 'xwOBAcon', 'rv100'];
  if (ADJ) { const ys = [...new Set(pairs.map((q) => q.a.y))]; for (const y of ys) for (const m of M0) { let s = 0, w = 0; for (const q of pairs) if (q.a.y === y) { const d = q.b[m] - q.a[m]; if (Number.isFinite(d)) { s += q.w * d; w += q.w; } } const mu = s / w; for (const q of pairs) if (q.a.y === y && Number.isFinite(q.b[m])) { q.b = Object.assign({}, q.b); q.b[m] -= mu; } } }
  const M = ['velo', 'slot', 's1slot', 's2slot', 'moveSD', 'relSD', 'inZone', 'heart', 'chaseBand', 'usage', 'types', 'whiff', 'chaseRate', 'xwOBAcon', 'rv100'];
  const BINS = [[0, 24.99, '<=24'], [25, 26.99, '25-26'], [27, 28.99, '27-28'], [29, 30.99, '29-30'], [31, 32.99, '31-32'], [33, 99, '33+']];
  // bootstrap by pitcher
  let seed = 7; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
  const stat = (ps, m) => { let s = 0, w = 0; for (const q of ps) { const d = q.b[m] - q.a[m]; if (Number.isFinite(d)) { s += q.w * d; w += q.w; } } return s / w; };
  const boot = (ps, m) => { const byP = {}; for (const q of ps) (byP[q.a.p] = byP[q.a.p] || []).push(q); const ids = Object.keys(byP), out = [];
    for (let i = 0; i < 400; i++) { const s = []; for (let j = 0; j < ids.length; j++) s.push(...byP[ids[Math.floor(rnd() * ids.length)]]); out.push(stat(s, m)); }
    out.sort((x, y) => x - y); return [out[10], out[389]]; };
  console.log(pairs.length + ' pairs (pitcher x type x consecutive seasons)\n');
  const head = 'measure'.padEnd(10) + BINS.map((b) => b[2].padStart(16)).join('');
  for (const tset of [['FF', 'SI', 'FC'], ['SL', 'ST', 'CU', 'KC', 'CH', 'FS']]) {
    const PS = pairs.filter((q) => tset.includes(q.a.t));
    console.log((tset[0] === 'FF' ? 'FASTBALLS (FF SI FC)' : 'SECONDARIES (SL ST CU KC CH FS)') + ', pairs by bin: ' + BINS.map((b) => PS.filter((q) => q.a.age >= b[0] && q.a.age <= b[1]).length).join(' / '));
    console.log(head);
    for (const m of M) {
      let line = m.padEnd(10);
      for (const b of BINS) { const ps = PS.filter((q) => q.a.age >= b[0] && q.a.age <= b[1]); const d = stat(ps, m), ci = boot(ps, m);
        line += ((d >= 0 ? '+' : '') + d.toFixed(m === 'xwOBAcon' ? 3 : 2) + (ci[0] > 0 || ci[1] < 0 ? '*' : ' ')).padStart(16); }
      console.log(line);
    }
    console.log('');
  }
  // step 2: which changes carry the result changes (all ages, and age <= 26), standardised betas
  const ols = (X, y) => { const k = X[0].length; const A = Array.from({ length: k }, () => Array(k).fill(0)), b = Array(k).fill(0);
    for (let i = 0; i < y.length; i++) for (let a = 0; a < k; a++) { b[a] += X[i][a] * y[i]; for (let c = 0; c < k; c++) A[a][c] += X[i][a] * X[i][c]; }
    for (let a = 0; a < k; a++) for (let r = 0; r < k; r++) if (r !== a) { const f = A[r][a] / A[a][a]; for (let c = 0; c < k; c++) A[r][c] -= f * A[a][c]; b[r] -= f * b[a]; }
    return b.map((v, a) => v / A[a][a]); };
  const X = ['velo', 's1slot', 's2slot', 'moveSD', 'heart', 'chaseBand'];
  for (const [lab, f] of [['all ages', () => true], ['age <= 26', (q) => q.a.age < 27]]) for (const yv of ['whiff', 'rv100']) {
    const ps = pairs.filter((q) => f(q) && Number.isFinite(q.b[yv] - q.a[yv]));
    const D = ps.map((q) => X.map((m) => q.b[m] - q.a[m])), Y = ps.map((q) => q.b[yv] - q.a[yv]);
    const mu = X.map((_, j) => D.reduce((s, r) => s + r[j], 0) / D.length), sdv = X.map((_, j) => Math.sqrt(D.reduce((s, r) => s + (r[j] - mu[j]) ** 2, 0) / D.length));
    const my = Y.reduce((a, b) => a + b, 0) / Y.length, sy = Math.sqrt(Y.reduce((s, v) => s + (v - my) ** 2, 0) / Y.length);
    const be = ols(D.map((r) => [1, ...r.map((v, j) => (v - mu[j]) / sdv[j])]), Y.map((v) => (v - my) / sy));
    console.log(`change in ${yv} (${lab}, n ${ps.length}) on standardised changes: ` + X.map((m, j) => m + ' ' + (be[j + 1] >= 0 ? '+' : '') + be[j + 1].toFixed(2)).join(', '));
  }
})();
