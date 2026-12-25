// Milliseconds a whole CPU game, several engines in turn in fresh processes (the fastest round counts).   node time18b.js ROUNDS GAMES NAME=COPY[,ARM.json[,CELL.json]] ..     run it alone on the machine; from the repo's root
'use strict'; const path = require('path'), fs = require('fs'), cp = require('child_process'), a = process.argv.slice(2);
if (a[0] === 'one') {
  const [, n, copy, arm, cell] = a, { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), B3 = loadCore(), L = Object.assign({}, arm ? JSON.parse(fs.readFileSync(arm, 'utf8')) : {}, cell ? JSON.parse(cell) : {});
  for (const k in L) { const p = k.split('.'), z = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[z] = L[k]; } if (B3.tune.moveClear) B3.tune.moveClear();
  const { averagePair } = require(path.resolve(copy, 'tools', './lib/testteams')); const play = (i) => B3.game.sim(Object.assign(averagePair(), { type: 'regular', rng: B3.rng.create('time' + i) })); let balls = 0; const f = B3.ball.inPlay; let inMs = 0;
  for (let i = 0; i < 15; i++) play('w' + i); if (process.env.SPLIT) B3.ball.inPlay = function () { const t = process.hrtime.bigint(), r = f.apply(this, arguments); inMs += Number(process.hrtime.bigint() - t) / 1e6; balls++; return r; };
  const t0 = process.hrtime.bigint(); for (let i = 0; i < +n; i++) play(i); console.log(JSON.stringify([Number(process.hrtime.bigint() - t0) / 1e6 / n, inMs / n, balls / n]));
} else {
  const A = a.slice(2).map((s) => { const i = s.indexOf('='); const [c, arm, ...r] = s.slice(i + 1).split(','); return { n: s.slice(0, i), v: [c, arm || '', r.join(',')], t: [] }; });
  for (let r = 0; r < +a[0]; r++) for (const x of A) x.t.push(JSON.parse(cp.execFileSync('node', [__filename, 'one', a[1], ...x.v], { env: process.env })));
  const b = Math.min(...A[0].t.map((t) => t[0])); for (const x of A) { const m = Math.min(...x.t.map((t) => t[0])), s = Math.min(...x.t.map((t) => t[1])); console.log(x.n.padEnd(12), m.toFixed(2), 'ms a game', (100 * (m / b - 1)).toFixed(1).padStart(6) + ' %', process.env.SPLIT ? ' balls in play ' + s.toFixed(2) + ' ms, ' + x.t[0][2].toFixed(1) + ' balls' : '', ' rounds ' + x.t.map((t) => t[0].toFixed(1)).join(' ')); }
}
