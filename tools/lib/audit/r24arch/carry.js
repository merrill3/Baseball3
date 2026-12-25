// Our ball's carry beside MLB's (carry.py's cells): distance in the air with no walls, mean and spread over the spin and air draws.   node carry.js CARRY.json [ROOT]
const fs = require('fs'), path = require('path'), root = path.resolve(process.argv[3] || path.join(__dirname, '../../../..'));
const vm = require('vm'), html = fs.readFileSync(root + '/index.html', 'utf8'); global.window = global;
for (const m of html.matchAll(/src="(js\/core\/[^"]+)"/g)) vm.runInThisContext(fs.readFileSync(root + '/' + m[1], 'utf8'), m[1]);
const B3 = global.B3; B3.data.fenceAt = () => 1e6; B3.data.wallAt = () => 0;
const z = [-1.75, -1.15, -.67, -.32, 0, .32, .67, 1.15, 1.75], ours = (ev, la, p) => { let s = 0, q = 0, n = 0; for (const a of z) for (const b of z) { const r = B3.ball.flight({ ev, la, sp: 0, pull: p, spinZ: a, airZ: b }).land.r; s += r; q += r * r; n++; } s /= n; return [s, Math.sqrt(q / n - s * s)]; };
console.log('100 mph at 28 to center:', ours(100, 28, 0).map((x) => x.toFixed(1)).join(' spread '), '| 101 mph', ours(101, 28, 0)[0].toFixed(1), '| 38 degrees', ours(100, 38, 0)[0].toFixed(1));
const c = JSON.parse(fs.readFileSync(process.argv[2])), G = {}, H = {}; let n = 0, s = 0, t = 0;
for (const [a, l, k, m, ev, la, p, d, sd] of c) { const [o, os] = ours(ev, la, p), e = o - d; n += m; s += m * e; t += m * Math.abs(e); (G[l + ' ' + k] = G[l + ' ' + k] || []).push(`${a}: ${e.toFixed(0)}`); H[a] = H[a] || [0, 0]; H[a][0] += m; H[a][1] += m * e; }
console.log('ours less MLB, ft, by launch and side, then by exit speed; all balls', (s / n).toFixed(1), 'average size', (t / n).toFixed(1)); for (const k in G) console.log('  ' + k.padEnd(10), G[k].join('  ')); console.log('  by mph', Object.entries(H).map(([a, x]) => `${a}: ${(x[1] / x[0]).toFixed(1)}`).join('  '));
