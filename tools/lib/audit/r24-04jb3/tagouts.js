// Runners thrown out tagging up after a catch, a team-game: MLB counts them as double plays, our exporter doesn't.   node tagouts.js COPY ARM.json GAMES SEED
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, N, seed] = process.argv.slice(2), B3 = require(path.resolve(copy, 'tools/lib/load.js')).loadCore(), { averagePair } = require(path.resolve(copy, 'tools/replay.js')), J = JSON.parse(fs.readFileSync(arm));
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
let n = 0, out = 0; const f = B3.ball.tagup; B3.ball.tagup = function (g, play, from) { const s = f.apply(this, arguments); n++; if (!s) out++; return s; };
for (let i = 0; i < +N; i++) { const g = B3.game.create(Object.assign(averagePair ? averagePair() : {}, { type: 'regular', rng: B3.rng.create(seed + ':' + i) })); let d = g.pending; while (d) d = B3.game.answer(g, B3.manager.cpu[d.kind](d, g)); }
console.log(N, 'games: tag-ups a team-game', (n / N / 2).toFixed(4), 'thrown out', (out / N / 2).toFixed(4));
