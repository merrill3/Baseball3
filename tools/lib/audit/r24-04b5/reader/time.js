// Can a time guard hold 5 %? The same engine twice (A, A2) and the build (B), the season's first DAYS days each time, one run at a time, the order turned every round; processor time of the season alone.
//   node time.js A_COPY A2_COPY B_COPY ROUNDS DAYS     prints every run, then for A2/A and B/A: the fastest run, the sum, and the median of the rounds' own ratios, with the median's spread by redrawing rounds
'use strict';
const { execFileSync } = require('child_process'), path = require('path'), one = path.join(__dirname, '../../r24-03/cost.js'), [a, a2, b, n, d] = process.argv.slice(2), C = { A: a, A2: a2, B: b }, T = { A: [], A2: [], B: [] }, O = [['A', 'A2', 'B'], ['B', 'A', 'A2'], ['A2', 'B', 'A'], ['B', 'A2', 'A'], ['A', 'B', 'A2'], ['A2', 'A', 'B']];
for (let i = 0; i < +n; i++) for (const k of O[i % 6]) T[k].push(+execFileSync(process.execPath, [one, 'one', C[k], d], { encoding: 'utf8' }));
for (const k in T) console.log(k.padEnd(3), T[k].map((x) => x.toFixed(2)).join(' '));
const med = (v) => { const s = v.slice().sort((x, y) => x - y), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; }, pc = (x) => (100 * (x - 1)).toFixed(1).padStart(5) + ' %', sum = (v) => v.reduce((x, y) => x + y, 0);
let z = 7; const rnd = () => ((z = (z * 48271) % 2147483647) / 2147483647);
for (const k of ['A2', 'B']) for (const m of [5, 10, +n].filter((x, i, v) => x <= +n && v.indexOf(x) === i)) {
  const q = T[k].map((x, i) => x / T.A[i]), R = { fastest: [], sum: [], median: [] };
  for (let t = 0; t < 4000; t++) { const s = Array.from({ length: m }, () => Math.floor(rnd() * +n)); R.fastest.push(Math.min(...s.map((i) => T[k][i])) / Math.min(...s.map((i) => T.A[i]))); R.sum.push(sum(s.map((i) => T[k][i])) / sum(s.map((i) => T.A[i]))); R.median.push(med(s.map((i) => q[i]))); }
  console.log(k + ' over A, ' + String(m).padStart(2) + ' rounds: ' + Object.keys(R).map((h) => { const v = R[h].sort((x, y) => x - y); return h + pc(med(v)) + ' [' + pc(v[100]) + ',' + pc(v[3899]) + ']  over 5 %: ' + (v.filter((x) => x > 1.05).length / 40).toFixed(0) + ' %'; }).join('   '));
}
