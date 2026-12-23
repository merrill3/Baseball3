// Gates 1 to 5 on 30 generated leagues (101-130, no games).  node gates.js COPY [--quiet] [--smoke] [--levers=JSON] [--half=HEAD_COPY]
// "Owns": an expected share of 3 % or more, from the mix the computer throws (manager.js's weights over the kinds of count). Exit 1 on a miss (--smoke: 0).
// --half: every second pitcher comes from HEAD_COPY's leagues instead (the build half-way there). COPY may be unsalted (then every league repeats the own draws).
'use strict';
const fs = require('fs'), path = require('path'), a = process.argv.slice(2), root = a.find((x) => !x.startsWith('--')), op = (k) => (a.find((x) => x.startsWith('--' + k + '=')) || '').slice(k.length + 3), quiet = a.includes('--quiet');
const T = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'], P1 = JSON.parse(fs.readFileSync(path.join(__dirname, '../r24-02/out/part1.json')));
function people(copy, levers, skip) {
  const B3 = require(path.resolve(copy, 'tools/lib/load.js')).loadCore(), out = [], R = B3.ratings, C = B3.tune.CPU.pitch, K = B3.overall.ARSENAL.kinds;
  for (const k in levers) { const p = k.split('.'), l = p.pop(); p.reduce((o, x) => o[x], B3.tune)[l] = levers[k]; }
  let n = 0;
  for (let s = 101; s <= 130; s++) { B3.SALT = s + '-';
    for (const t of B3.league.create(s).teams) for (const p of [...t.org.starters, ...t.org.relievers, ...t.org.reserves]) if (p.pitches && (skip === undefined || n++ % 2 === skip)) {
      const pit = R.hooks(p).pit, base = p.pitches.map((c) => (C.use[c] || 1) * R.usePull(c, B3.tune.moveExpect(c, pit.q[c], pit.spin, pit.resid[c]), pit.resid[c].u)), sh = {};
      p.pitches.forEach((c) => { sh[c] = 0; });
      for (let k = 0; k < 3; k++) { const w = p.pitches.map((c, i) => base[i] * (k === 1 && /^(FF|SI|FC)$/.test(c) ? C.behind : 1) * (k === 2 && c === pit.putAway ? C.putAway : 1)), m = w.reduce((x, y) => x + y); p.pitches.forEach((c, i) => { sh[c] += K[k] * w[i] / m; }); }
      const v = pit.velo, ff = p.arsenal.FF, b = ff ? B3.pitch.breakOf({ park: null }, { p: { pit } }, 'FF', v, pit.q.FF, 0, pit.resid.FF) : null, pc = b ? b.rpm : NaN;
      const e = R.effective(p), rank = p.pitches.slice().sort((x, y) => sh[y] - sh[x]);
      out.push({ s, r: p.role === 'SP' ? 'SP' : 'RP', h: p.throws, own: T.map((c) => (sh[c] >= 0.03 ? 1 : 0)), plain: p.pitches.length, sh: rank.map((c) => sh[c]), mas: rank.map((c) => p.arsenal[c].mastery), v, arm: pit.armAngle, ride: b ? b.ivb : NaN, rpm: pc, spin: pit.spin, o: B3.overall.of(p), ars: B3.overall.arsenal(p).arsenal, res: t.org.reserves.includes(p) });
    } }
  return out;
}
const lev = op('levers') ? JSON.parse(op('levers')) : {}, H = op('half'), P = H ? [...people(root, lev, 0), ...people(H, {}, 1)] : people(root, lev);
const mean = (v) => v.reduce((x, y) => x + y, 0) / v.length, miss = [], rows = [];
const say = (gate, name, v, lo, hi, mlb, d) => { const ok = v >= lo && v <= hi; if (!ok) miss.push(name); rows.push([gate, name, v.toFixed(d), '[' + lo.toFixed(d) + ', ' + hi.toFixed(d) + ']', 'MLB ' + mlb.toFixed(d), ok ? 'in' : 'OUT'].join(' | ')); };
const band = { SP: [4.81, 5.01, 4.91], RP: [3.73, 3.93, 3.83] };
// front.txt's seasons: a star there (a steady row) means all six; sizes and ownership pooled over the hands
const mlb = (k, o) => { const c = P1[o][k]; return c[c.sort.class === 'steady' ? '2021-26' : '2024-26']; };
const by = {}; for (const r of ['SP', 'RP']) by[r] = P.filter((p) => p.r === r);
const size = (p) => p.own.reduce((x, y) => x + y);
for (const r of ['SP', 'RP']) say(1, 'size ' + r, mean(by[r].map(size)), ...band[r], 2);
for (const r of ['SP', 'RP']) for (let k = 2; k <= 7; k++) { const m = mlb(r + '|3|' + k, 'sizes').est; say(2, r + ' with ' + k, 100 * mean(by[r].map((p) => (size(p) === k ? 1 : 0))), m - 4, m + 4, m, 1); }
for (const r of ['SP', 'RP']) T.forEach((t, i) => { const m = mlb(r + '|all|' + t + '|3', 'own').est; say(3, r + ' ' + t, 100 * mean(by[r].map((p) => p.own[i])), m - 5, m + 5, m, 1); });
const lift = (r, i, j) => mean(by[r].map((p) => p.own[i] * p.own[j])) / mean(by[r].map((p) => p.own[i])) / mean(by[r].map((p) => p.own[j]));
for (const r of ['SP', 'RP']) for (const [i, j] of [[6, 7], [3, 4], [2, 3], [1, 4], [2, 4]]) { const c = P1.pairs[r + '|' + T[i] + '+' + T[j] + '|3'], l = c[c.sort.class === 'steady' ? '2021-26' : '2024-26'].lift; say(4, r + ' ' + T[i] + '+' + T[j], lift(r, i, j), Math.min(l.lo, l.est - 0.1), Math.max(l.hi, l.est + 0.1), l.est, 2); }
// Gate 5: part2.py's regression (role, hand, both, speed, arm, spin, ride for the arm angle, 0 without a four-seamer), a pitcher of an arsenal of six and one of two alike
const ffs = P.filter((p) => p.own[0] && Number.isFinite(p.ride)), ma = mean(ffs.map((p) => p.arm)), mr = mean(ffs.map((p) => p.ride)), sl = ffs.reduce((x, p) => x + (p.arm - ma) * (p.ride - mr), 0) / ffs.reduce((x, p) => x + (p.arm - ma) ** 2, 0);
const X = P.map((p) => [1, p.r === 'RP' ? 1 : 0, p.h === 'L' ? 1 : 0, p.r === 'RP' && p.h === 'L' ? 1 : 0, (p.v - 94.1) / 2.46, (p.arm - 38.1) / 13.1, p.spin * 0.66, p.own[0] && Number.isFinite(p.ride) ? (p.ride - mr - sl * (p.arm - ma)) / 1.66 : 0]);
function logit(y) { const k = X[0].length, b = Array(k).fill(0); for (let it = 0; it < 9; it++) { const A = Array.from({ length: k }, () => Array(k + 1).fill(0)); X.forEach((x, n) => { const q = 1 / (1 + Math.exp(-x.reduce((s, c, i) => s + c * b[i], 0))), w = q * (1 - q); for (let i = 0; i < k; i++) { A[i][k] += x[i] * (y[n] - q); for (let j = 0; j < k; j++) A[i][j] += w * x[i] * x[j]; } });
  for (let i = 0; i < k; i++) for (let r = 0; r < k; r++) if (r !== i) { const f = A[r][i] / A[i][i]; for (let j = i; j <= k; j++) A[r][j] -= f * A[i][j]; } for (let i = 0; i < k; i++) b[i] += A[i][k] / A[i][i]; } return b; }
const S = {}; for (const [t, i] of [['SI', 1], ['SL', 3], ['ST', 4], ['FS', 7]]) S[t] = logit(P.map((p) => p.own[i])).slice(4);
for (const [t, f, i, m] of [['SI', 'arm', 1, -1.00], ['SI', 'ride', 3, -0.77], ['ST', 'arm', 1, -0.53]]) say(5, t + ' on ' + f, S[t][i], 1.5 * m, 0.5 * m, m, 2);
if (!quiet) {
  console.log(rows.join('\n'));
  for (const r of ['SP', 'RP']) { const q = by[r], pad = (k) => mean(q.map((p) => p.sh[k] || 0)) * 100; console.log('read | ' + r + ' n ' + q.length + ', in the arsenal ' + mean(q.map((p) => p.plain)).toFixed(2) + '; expected shares ' + [0, 1, 2, 3, 4, 5].map((k) => pad(k).toFixed(1)).join(' ') + '; Mastery by rank ' + [0, 1, 2, 3, 4].map((k) => mean(q.filter((p) => p.mas.length > k).map((p) => p.mas[k])).toFixed(1)).join(' ') + '; Overall ' + mean(q.filter((p) => !p.res).map((p) => p.o)).toFixed(1) + ', Arsenal ' + mean(q.filter((p) => !p.res).map((p) => p.ars)).toFixed(1)); 
    for (let n = 3; n <= 6; n++) { const z = q.filter((p) => p.plain === n); if (z.length > 50) console.log('read |   ' + n + ' pitches: ' + [0, 1, 2, 3, 4, 5].slice(0, n).map((k) => (100 * mean(z.map((p) => p.sh[k]))).toFixed(1)).join(' ')); } }
  for (const r of ['SP', 'RP']) console.log('read | other pairs ' + r + ' ' + [[0, 1], [1, 2], [1, 3], [4, 5], [1, 6], [3, 5], [0, 2]].map(([i, j]) => T[i] + '+' + T[j] + ' ' + lift(r, i, j).toFixed(2) + ' (MLB ' + P1.pairs[r + '|' + T[i] + '+' + T[j] + '|3']['2024-26'].lift.est + ')').join(', '));
  for (const t in S) console.log('read | slopes ' + t + ': speed, arm, spin, ride ' + S[t].map((x) => x.toFixed(2)).join(' '));
  for (const [h, l] of [['R', 'right'], ['L', 'left']]) for (const r of ['SP', 'RP']) { const q = by[r].filter((p) => p.h === h); console.log('read | ' + r + ' ' + l + '-handed own: ' + T.map((t, i) => t + ' ' + (100 * mean(q.map((p) => p.own[i]))).toFixed(0) + ' (' + mlb(r + '|' + h + '|' + t + '|3', 'own').est.toFixed(0) + ')').join(' ')); }
}
if (a.includes('--smoke')) miss.never = true;
console.log('gates 1 to 5: ' + rows.length + ' numbers, ' + (miss.length ? 'MISSED ' + miss.length + ': ' + miss.join('; ') : 'all in'));
process.exit(miss.length && !miss.never ? 1 : 0);
