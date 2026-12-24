// The charter's noise check (5.6) on 4b8's rule: today's engine against itself, on disjoint sets of its own stored seasons. The step's own gates (t1 to t3) are left out: today's engine is meant to miss them.
//   node selfcheck.js RULE.json WORK_DIR PIT_DIR N TRIALS [--s8]     from the repo's root; --s8: only the seasons that hold 4b8's own sums, so every line is read (else 4b5's lines, on all of today's engine's seasons)
'use strict';
const fs = require('fs'), path = require('path'), { spawnSync } = require('child_process'), L = require('../../rule/lib.js'), rule = require('../../rule/rule.js').load(process.argv[2]);
const [, , , W, PIT, n_, T_] = process.argv, N = +n_, T = +T_, s8 = process.argv.includes('--s8'), D = 'tools/lib/audit/';
const SRC = [[D + 'r24-04b8/out/seasons', 'today', 104, 109], [D + 'r24-04b8/out/seasons', 'jhead', 269, 280], [PIT, 'today', 122, 127]].concat(s8 ? [] : [[D + 'r24-04b5/out/seasons', 'jbuild', 233, 268]]);
fs.rmSync(W, { recursive: true, force: true }); fs.mkdirSync(W, { recursive: true }); let k = 0;
for (const [d, a, lo, hi] of SRC) for (let s = lo; s <= hi; s++) { if (!fs.existsSync(`${d}/${a}-${s}.json`)) continue; k++; const j = JSON.parse(fs.readFileSync(`${d}/${a}-${s}.json`)); j.seed = k; fs.writeFileSync(`${W}/T-${k}.json`, JSON.stringify(j)); for (const e of ['sum', 'cells', 's8']) if (fs.existsSync(`${d}/${a}-${s}.${e}.json`)) fs.copyFileSync(`${d}/${a}-${s}.${e}.json`, `${W}/T-${k}.${e}.json`); }
const list = Array.from({ length: k }, (_, i) => i + 1), J = L.loadSeasons(W, 'T', list), rand = L.rng(5), sets = [];
if (2 * N > k) throw new Error('too few seasons: ' + k);
for (let t = 0; t < T; t++) { const p = list.map((x) => x - 1); for (let i = k - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; } for (const q of [p.slice(0, N), p.slice(N, 2 * N)]) { const w = new Array(k).fill(0); q.forEach((i) => { w[i] = 1; }); sets.push(w); } }
const r = spawnSync(s8 ? rule.reader : 'python3 ' + D + 'r24-04b5/reader.py', { shell: true, encoding: 'utf8', maxBuffer: 1 << 30, input: JSON.stringify({ dir: W, head: 'T', build: 'T', seeds: list, sets }) }); if (r.status) throw new Error(r.stderr);
const X = JSON.parse(r.stdout); if (!s8) { X['3 mean'] = X['r 3 mean, points']; X['4 mean'] = X['r 4 mean, points']; }
const out = [], all = new Array(T).fill(true);
for (const l of L.seasonLines(rule)) {
  if (l.kind === 'read' || /^t\d (mean|sinkers)/.test(l.id) || (!s8 && !X[l.id] && l.read === 'reader')) continue;
  let v = l.id === 'w Discipline' ? X['r Discipline'] : X[l.id]; v = v ? v.build : sets.map((w) => { let a = 0, c = 0; w.forEach((x, i) => { if (x) { a += L.value(J[i], l.read); c++; } }); return a / c; });
  const w = L.widthOf(l, null, N); let ok = 0; const d = [];
  for (let t = 0; t < T; t++) { const b = v[2 * t], h = v[2 * t + 1], y = l.id === 'w Discipline' ? h - b >= l.band[0] : L.check(l, b, h, h, w).ok; d.push(b - h); if (y) ok++; else all[t] = false; }
  const s = d.map(Math.abs).sort((a, b) => a - b), se = Math.sqrt(d.reduce((a, x) => a + x * x, 0) / T); out.push([l.id, 100 * ok / T, se, s[Math.floor(.95 * T)], w, v.reduce((a, b) => a + b, 0) / v.length]);
}
out.sort((a, b) => a[1] - b[1]); console.log(`${k} seasons of today's engine, ${T} draws of ${N} against ${N} others; ${out.length} lines read. Every line passes ${(100 * all.filter(Boolean).length / T).toFixed(1)} %`);
for (const x of out.filter((x) => x[1] < 99.5 || /ground mean|walk spread|SL$/.test(x[0]))) console.log(x[0].padEnd(20), 'passes', x[1].toFixed(1).padStart(5), ' its level', x[5].toFixed(3).padStart(7), ' one standard error of the difference', x[2].toFixed(3), ' 95 % within', x[3].toFixed(3), ' room now', x[4]);
