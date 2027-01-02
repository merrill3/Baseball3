// one season, as tools/lib/audit/engine.js exportSeasons plays it (no pitch files): node run.js SEED   (cwd: the copy; OUT, LEVERS, B3_TWEAK set)
const path = require('path'); const { loadCore } = require(path.join(process.cwd(), 'tools/lib/load.js'));
const t0 = Date.now(), B3 = loadCore(), seed = String(Number(process.argv[2]));
const L = B3.league.create(seed), S = B3.season.create(L, { user: null });
B3.season.sim(L, S); if (S.phase !== 'done') throw new Error('not done');
console.log('season', seed, 'done', ((Date.now() - t0) / 1000).toFixed(0), 's');
