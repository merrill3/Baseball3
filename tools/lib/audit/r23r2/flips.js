// R2.3r2: every ladder row whose verdict changed between two ladder JSON files (batladder or pitchladder --json).
// Usage: node tools/lib/audit/r23r2/flips.js BEFORE.json AFTER.json
'use strict';
const fs = require('fs');
const [a, b] = process.argv.slice(2).map((f) => JSON.parse(fs.readFileSync(f, 'utf8')));
const rows = (j) => { const o = {}; const walk = (x) => { if (Array.isArray(x)) x.forEach(walk); else if (x && typeof x === 'object') { if (x.id && x.verdict !== undefined) o[x.id] = x; for (const k in x) walk(x[k]); } }; walk(j); return o; };
const A = rows(a), B = rows(b);
let n = 0;
for (const id in A) {
  if (!B[id] || A[id].verdict === B[id].verdict) continue;
  n++;
  console.log(id + ': ' + A[id].verdict + ' -> ' + B[id].verdict + '  (' + (A[id].stat || '') + ')\n    MLB ' + A[id].mlb + '\n    before ' + A[id].engine + '\n    after  ' + B[id].engine);
}
console.log(n + ' flips of ' + Object.keys(A).length + ' rows');
