// Loose games (not seasons) between rated test teams, the same teams and seeds for every setting: what a setting does to a team-game before any season is spent.
//   BIP=OUT.bip node games13.js COPY LEVERS.json[,MORE.json] GAMES START      prints one line of totals as JSON (read by sum13.py)
'use strict'; const fs = require('fs'), path = require('path'), [copy, lev, N, st] = process.argv.slice(2), { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { ratedPair } = require(path.resolve(copy, 'tools/lib/testteams.js')), B3 = loadCore();
for (const f of lev.split(',')) { const L = JSON.parse(fs.readFileSync(f, 'utf8')); for (const k in L) { const p = k.split('.'), last = p.pop(); let o = k.startsWith('FIELD.') ? B3.data : B3.tune; for (const x of p) o = o[x]; o[last] = L[k]; } } if (B3.tune.moveClear) B3.tune.moveClear();
const o = { g: 0, runs: 0, pa: 0, pitches: 0, res: {} }, t0 = process.cpuUsage().user;
for (let n = +st; n < +st + +N; n++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:13:' + n)), { type: 'regular', rng: B3.rng.create('13:' + n) })); o.g++; o.runs += g.score[0] + g.score[1]; for (const e of g.log) if (e.e === 'pitch') o.pitches++; else if (e.e === 'pa') { o.pa++; const r = e.r || e.res || e.result; o.res[r] = (o.res[r] || 0) + 1; } }
o.sec = (process.cpuUsage().user - t0) / 1e6; console.log(JSON.stringify(o));
