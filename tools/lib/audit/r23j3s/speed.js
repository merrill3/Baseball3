// R2.3j3s: Session 20's Speed job, measured (speed-rule.md, measure 1). runningdefense.js's speed part (the away lineup's Speed at L,
// everyone else 50; infield hits per ball in play, bunts none), with a game-seed prefix and BALL.adapt set, on the engine of a repo.
//   [B3_BALL='{...}'] node speed.js REPO L ADAPT GAMES PREFIX  -> one JSON line { L, adapt, ft, g, bip, ifh, h, ab, k, hr, sf, dp }
'use strict';
const path = require('path');
const [repo, L, adapt, games, prefix] = process.argv.slice(2);
const B3 = require(path.join(path.resolve(repo), 'tools/lib/load')).loadCore();
const { averagePair } = require(path.join(path.resolve(repo), 'tools/lib/testteams'));
if (adapt !== 'def') B3.tune.BALL.adapt = +adapt;
// B3_BALL: a JSON object of BALL keys to set (null deletes a key), for the decomposition (speed-rule.md measure 3).
if (process.env.B3_BALL) { const o = JSON.parse(process.env.B3_BALL); for (const k in o) { if (o[k] === null) delete B3.tune.BALL[k]; else B3.tune.BALL[k] = o[k]; } }
const c = { L: +L, adapt: B3.tune.BALL.adapt, ft: B3.ratings.inputs({ id: 'x', ratings: { speed: +L } }).run.speed, g: 0, bip: 0, ifh: 0, h: 0, ab: 0, k: 0, hr: 0, sf: 0, dp: 0 };
for (let n = 0; n < +games; n++) {
  const t = averagePair();
  for (const id in t.away.players) { const p = t.away.players[id]; if (!p.pitches) p.ratings.speed = +L; }
  const g = B3.game.sim(Object.assign(t, { type: 'regular', rng: B3.rng.create(prefix + ':' + n) }));
  c.g++;
  for (const e of g.log) {
    if (e.h !== 0 || e.e !== 'pa' || e.res === 'BB') continue;
    if (e.res === 'SF') c.sf++; else c.ab++;
    if (e.res === 'K') { c.k++; continue; }
    if (e.res === 'HR') { c.hr++; c.h++; continue; }
    if (e.res === 'HBP' || e.res === 'CI') continue;
    c.bip++;
    if (['1B', '2B', '3B'].indexOf(e.res) >= 0) c.h++;
    if (e.res === '1B' && ['P', 'C', '1B', '2B', '3B', 'SS'].indexOf(e.fl) >= 0) c.ifh++;
    if (e.res === 'DP') c.dp++;
  }
}
console.log(JSON.stringify(c));
