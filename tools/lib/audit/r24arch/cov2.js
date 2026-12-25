// How many outs covering first late costs (state.md 506h).
const { loadCore } = require('./tools/lib/load'); const { ratedPair } = require('./tools/lib/testteams'); const B3 = loadCore(); const N = 900, sd = B3.tune.BALL.playSd, lg = (x) => 1 / (1 + Math.exp(-x)); let base = 0, alt = 0, n = 0;
for (let k = 0; k < N; k++) B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:9002:' + k)), { type: 'regular' }, { rng: B3.rng.create('9002:' + k) }));
for (const r of B3.cov) if (r[1] === 1 && r[2] !== 'self') { const save = Math.max(0, r[3]) - Math.max(0, Math.min(r[3], r[4])); if (r[0] === '1B') { n++; base += lg(r[5] / sd); alt += lg((r[5] + save) / sd); } }
console.log('first baseman to a cover, a team-game', (n / N / 2).toFixed(3), 'out', (base / n).toFixed(3), 'whoever is first', (alt / n).toFixed(3), 'more outs a team-game', ((alt - base) / N / 2).toFixed(4));
