// The time guard: whole seasons timed in turn, head and build, in processes of their own on league seed 104; the medians and their ratio.
// Run it with nothing else running.   node cost.js HEAD_COPY COPY TIMES   (TIMES 0: ten days of each, once: does it run?). Exit 1 over +5 %.
'use strict';
const path = require('path'), { execFileSync } = require('child_process');
if (process.argv[2] === 'one') {
  const B3 = require(path.resolve(process.argv[3], 'tools/lib/load.js')).loadCore(), L = B3.league.create(104), S = B3.season.create(L, { user: null }), t = process.cpuUsage(); 
  const cap = +process.argv[4]; B3.season.sim(L, S, cap ? { to: cap } : undefined);
  console.log((process.cpuUsage(t).user / 1e6).toFixed(2)); process.exit(0);
}
const [h, b, k] = process.argv.slice(2), one = (d, c) => +execFileSync(process.execPath, [__filename, 'one', d, c], { encoding: 'utf8' }), T = { h: [], b: [] }, med = (v) => v.sort((x, y) => x - y)[v.length >> 1];
for (let i = 0; i < Math.max(1, +k); i++) for (const x of i % 2 ? ['b', 'h'] : ['h', 'b']) T[x].push(one(x === 'h' ? h : b, +k ? 0 : 10));
const r = 100 * (med(T.b) / med(T.h) - 1); console.log('a season, s of processor time: head', T.h.join(' '), '| build', T.b.join(' '), '| medians', med(T.h), med(T.b), (r >= 0 ? '+' : '') + r.toFixed(1) + ' %'); process.exit(+k && r > 5 ? 1 : 0);
