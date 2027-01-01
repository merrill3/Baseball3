// 7b2y3c2 (740): gametest.js's 1,000 games of an arm, hashed whole and with the assists (pa.a) left out, and the assists counted: the second hash is the same when only assists differ.
//   LEVERS="$(cat ARM.json)" B3_TWEAK=tools/lib/audit/r24arch/tweak.js node same740.js REPO SEED     (from the repository's root; REPO may be a copy of another commit)
'use strict';
const path = require('path'), R = path.resolve(process.argv[2]), seed = +process.argv[3], { loadCore } = require(R + '/tools/lib/load'), { ratedPair } = require(R + '/tools/lib/testteams');
const MIX = [{ type: 'regular' }, { type: 'spring' }, { type: 'postseason' }, { type: 'quick', innings: 9 }, { type: 'quick', innings: 3 }, { type: 'quick', innings: 1 }];
const fnv = (s, h) => { for (let i = 0; i < s.length; i++) h = Math.imul(h ^ s.charCodeAt(i), 0x01000193) >>> 0; return h; };
const B3 = loadCore(); let all = 0x811c9dc5, bare = 0x811c9dc5, a = 0, po = 0, errs = 0, onErr = 0;
for (let n = 0; n < 1000; n++) {
  const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), MIX[n % 6], { rng: B3.rng.create(seed + ':' + n) }));
  all = fnv(JSON.stringify(g.log), all); bare = fnv(JSON.stringify(g.log, (k, v) => (k === 'a' && Array.isArray(v) ? undefined : v)), bare);
  for (const e of g.log) if (e.e === 'pa') { if (e.a) a += e.a.length; if (e.po) po += e.po.length; if (e.res === 'E') { errs++; if (e.a) onErr++; } }
}
const h = (x) => x.toString(16).padStart(8, '0');
console.log('seed ' + seed + ': whole ' + h(all) + ', assists left out ' + h(bare) + '; assists ' + a + ', putouts ' + po + ', reached on an error ' + errs + ', of them with an assist ' + onErr);
