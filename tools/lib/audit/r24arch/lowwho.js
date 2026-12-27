// Who fields our balls at 0 to 7 degrees (beside MLB's hit_location, lowwho.py).   LEVERS=.. node (the season hooks) lowwho.js GAMES SEED OUT
const { loadCore } = require('../../load'), { averagePair } = require('../../testteams'), fs = require('fs'); const [n, seed, out] = process.argv.slice(2), B3 = loadCore(), L = [], was = B3.ball.inPlay;
B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (c.la >= +(process.env.LO || 0) && c.la < +(process.env.HI || 7.5)) L.push([c.la.toFixed(1), c.ev.toFixed(1), (+c.pull || 0).toFixed(1), o.code, o.fielder, g.bases.map((b) => b ? 1 : 0).join('')].join('\t')); return o; };
for (let i = 0; i < +n; i++) B3.game.sim(Object.assign(averagePair(), { type: 'regular', rng: B3.rng.create('low:' + seed + ':' + i) }));
fs.writeFileSync(out, L.join('\n') + '\n'); console.log('balls', L.length, L[0]);
