const { loadCore } = require(process.cwd() + '/tools/lib/load');
const { ratedPair } = require(process.cwd() + '/tools/lib/testteams');
const B3 = loadCore();
const keys = {}; let n = 0;
for (let i = 0; i < 60; i++) {
  const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:7:' + i)), { type: 'regular', rng: B3.rng.create('7:' + i) }));
  for (const e of g.log) if (e.e === 'pa' && e.res === 'E') { n++; for (const k in e) keys[k + ':' + typeof e[k]] = (keys[k + ':' + typeof e[k]] || 0) + 1; }
}
console.log(n, JSON.stringify(keys));
