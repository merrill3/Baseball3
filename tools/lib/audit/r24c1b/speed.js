// R2.4c1b: c1's Speed job (r24c1/speed.js, Session 20's form) on one c1b arm, with c1b's game strings 'c1b-s<SEED>-L<L>:<n>' (fork.md
// section 1): the away lineup's batters at Speed L (30 / 50 / 70), everyone else average (testteams averagePair), GAMES games a Speed.
// ifh = 1B fielded by P C 1B 2B 3B SS; bip = speed.js's yardstick (K, BB, HR, HBP, CI out; SF in); dp; the ft/s of each Speed.
//   node speed.js ARM SEED GAMES OUTFILE
'use strict';
const fs = require('fs');
const { loadCore } = require('../../load');
const { averagePair } = require('../../testteams');
const { applyArm } = require('./run');
const [arm, seed, games, outFile] = process.argv.slice(2);
const B3 = loadCore();
applyArm(B3, arm);
const out = { arm, seed: +seed, games: +games, L: {} };
for (const L of [30, 50, 70]) {
  const c = { ft: B3.ratings.inputs({ id: 'x', ratings: { speed: L } }).run.speed, g: 0, bip: 0, ifh: 0, dp: 0, h: 0 };
  for (let n = 0; n < +games; n++) {
    const t = averagePair();
    for (const id in t.away.players) { const p = t.away.players[id]; if (!p.pitches) p.ratings.speed = L; }
    const g = B3.game.sim(Object.assign(t, { type: 'regular', rng: B3.rng.create('c1b-s' + seed + '-L' + L + ':' + n) }));
    c.g++;
    for (const e of g.log) {
      if (e.h !== 0 || e.e !== 'pa') continue;
      if (['BB', 'K', 'HR', 'HBP', 'CI'].indexOf(e.res) >= 0) continue;
      c.bip++;
      if (['1B', '2B', '3B'].indexOf(e.res) >= 0) c.h++;
      if (e.res === '1B' && ['P', 'C', '1B', '2B', '3B', 'SS'].indexOf(e.fl) >= 0) c.ifh++;
      if (e.res === 'DP') c.dp++;
    }
  }
  out.L[L] = c;
}
fs.writeFileSync(outFile, JSON.stringify(out) + '\n');
console.log(arm, seed, 'speed done');
