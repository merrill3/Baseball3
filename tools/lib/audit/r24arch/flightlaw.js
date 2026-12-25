// Which law of drag and lift carries flies as MLB's: refits level numbers under each law, then reads what a mile an hour is worth (state.md 510b).   node flightlaw.js CELLS.json [ROOT]
const fs = require('fs'), path = require('path'), root = path.resolve(process.argv[3] || path.join(__dirname, '../../../..'));
const vm = require('vm'), html = fs.readFileSync(root + '/index.html', 'utf8'); global.window = global;
for (const m of html.matchAll(/src="(js\/core\/[^"]+)"/g)) { let s = fs.readFileSync(root + '/' + m[1], 'utf8');
  if (m[1].endsWith('ball.js')) { const a = 'const up = land ? 0 : lift;'; if (!s.includes(a)) throw 1; s = s.replace(a, 'const up = land ? 0 : lift * Math.pow(B.dragRef / Math.max(s, 20), B.liftPow || 0);'); } vm.runInThisContext(s, m[1]); }
const B3 = global.B3, B = B3.TUNE ? B3.TUNE.BALL : B3.tune.BALL; B3.data.fenceAt = () => 1e6; B3.data.wallAt = () => 0;
const f = (ev, la, p, z = 0) => B3.ball.flight({ ev, la, sp: 0, pull: p, spinZ: z, airZ: 0 }).land.r, C = JSON.parse(fs.readFileSync(process.argv[2])), K = ['drag', 'lift', 'liftFull', 'sliceLift'], base = K.map((k) => B[k]);
const err = () => { let s = 0, n = 0; for (const [, , , m, ev, la, p, d] of C) { s += m * (f(ev, la, p) - d) ** 2; n += m; } return Math.sqrt(s / n); };
function nm(x0) { const set = (x) => { K.forEach((k, i) => { B[k] = base[i] * Math.exp(x[i]); }); return err(); }; let P = [x0, ...x0.map((_, i) => x0.map((v, j) => v + (i === j ? .15 : 0)))].map((x) => [set(x), x]);
  for (let t = 0; t < 160; t++) { P.sort((a, b) => a[0] - b[0]); const n = x0.length, c = x0.map((_, j) => P.slice(0, n).reduce((s, q) => s + q[1][j], 0) / n), w = P[n], at = (u) => { const x = c.map((v, j) => v + u * (w[1][j] - v)); return [set(x), x]; };
    const r = at(-1); if (r[0] < P[0][0]) { const e = at(-2); P[n] = e[0] < r[0] ? e : r; } else if (r[0] < P[n - 1][0]) P[n] = r; else { const k = at(.5); if (k[0] < w[0]) P[n] = k; else P = P.map((q, i) => i ? (() => { const x = q[1].map((v, j) => (v + P[0][1][j]) / 2); return [set(x), x]; })() : q); } }
  P.sort((a, b) => a[0] - b[0]); set(P[0][1]); return P[0][0]; }
const slope = (p) => ((f(106, 28, p) - f(94, 28, p)) / 12).toFixed(2), sd = (ev, p) => (Math.abs(f(ev, 28, p, 1) - f(ev, 28, p, -1)) / 2).toFixed(1);
const say = (n, e) => console.log(n.padEnd(34), 'miss', e.toFixed(1), 'ft | a mph: other', slope(-22), 'center', slope(0), 'pull', slope(22), '| 100 at 28:', [-37, -22, 0, 22, 37].map((p) => f(100, 28, p).toFixed(0)).join(' '), '| own spin, spread at 91 97 103 109:', [91, 97, 103, 109].map((v) => sd(v, 0)).join(' '), '|', K.map((k) => B[k].toPrecision(3)).join(' '));
say('as in the game', err());
for (const [dp, lp] of [[.542, 0], [.3, 0], [0, 0], [-.2, 0], [.542, .5], [.3, .5], [0, .5], [0, 1]]) { B.dragPow = dp; B.liftPow = lp; const e = nm([0, 0, 0, 0]); say(`drag power ${dp}, lift power ${lp}`, e); }
// the ball's own drag as the source of the spread: 5 % more or less, by exit speed (MLB's ball part 11.3 12.2 13.6 15.5, carryspread.py)
B.dragPow = .4; B.liftPow = .5; say('drag power 0.4, lift power 0.5', nm([0, 0, 0, 0])); const live = B.live; console.log('drag 5 % up or down, ft at 91 97 103 109:', [91, 97, 103, 109].map((v) => { B.live = live * .95; const a = f(v, 28, 0); B.live = live * 1.05; const b = f(v, 28, 0); B.live = live; return ((a - b) / 2).toFixed(1); }).join(' '));
