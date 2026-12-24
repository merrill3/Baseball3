// Hit batters, wild pitches and dropped third strikes in short games (gametest's teams and mix), at a set of levers. No season; nothing gated is printed.
//   node hbp.js ROOT LEVERS.json SEED GAMES
'use strict';
const fs = require('fs'), path = require('path'), [root, lf, seed, games] = process.argv.slice(2), R = path.resolve(root), B3 = require(R + '/tools/lib/load.js').loadCore(), { ratedPair } = require(R + '/tools/lib/testteams.js'), { check } = require(R + '/tools/lib/gamecheck.js'), { MIX } = require(R + '/tools/gametest.js');
const lev = JSON.parse(fs.readFileSync(lf)); for (const k in lev) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = lev[k]; }
const c = { pitches: 0, pa: 0, hbp: 0, wp: 0, pb: 0, k3: 0, broken: 0 };
for (let n = 0; n < +games; n++) { const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), MIX[n % 4], { rng: B3.rng.create(seed + ':' + n) })); c.broken += check(g, B3).problems.length; for (const e of g.log) { if (e.e === 'pitch') c.pitches++; else if (e.e === 'pa') { c.pa++; if (e.res === 'HBP') c.hbp++; if (e.k3) c.k3++; } else if (e.e === 'wp') c.wp++; else if (e.e === 'pb') c.pb++; } }
console.log(JSON.stringify(c));
