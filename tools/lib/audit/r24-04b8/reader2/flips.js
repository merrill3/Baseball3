// Pass and miss on the ladders: how many turn between two seeds of one engine, and which turn from today to the point.   node flips.js
'use strict'; const fs = require('fs'), A = __dirname + '/../../', K = A + 'drift/kit-265673ac/', R = (f) => Object.fromEntries(JSON.parse(fs.readFileSync(f, 'utf8')).rows.filter((r) => r.id).map((r) => [r.id, r]));
const d = (a, b) => { let pm = [], mp = []; for (const k in a) if (b[k] && a[k].verdict !== b[k].verdict) (a[k].verdict === 'pass' ? pm : mp).push(k); return [pm, mp]; };
for (const l of ['bat', 'pitch']) {
  const fs_ = fs.readdirSync(K).filter((f) => new RegExp('^' + l + '.*\\.json$').test(f)), S = fs_.map((f) => R(K + f)); let n = 0, t = 0; for (let i = 0; i < S.length; i++) for (let j = i + 1; j < S.length; j++) { const [p, m] = d(S[i], S[j]); n += p.length + m.length; t++; }
  console.log(l + ': one engine, ' + fs_.length + ' seeds: ' + (n / t).toFixed(1) + ' verdicts turn between two seeds, on average');
  const T = R(A + 'r24-04b5/architect/' + l + '.json'), P = R(A + 'r24-04b8/trial4/out/guards/' + l + '.json'), [pm, mp] = d(T, P); console.log('  today to the point: pass to miss ' + pm.length + ', miss to pass ' + mp.length);
  for (const k of pm) console.log('   pass to miss  ' + k + '\n      today ' + T[k].engine + ' | point ' + P[k].engine + ' | MLB ' + T[k].mlb + '\n      the seeds of the old base: ' + S.map((s) => s[k] ? String(s[k].engine).slice(0, 34) + ' ' + s[k].verdict : '-').join(' ; '));
}
