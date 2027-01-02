'use strict';
const R = '/home/user/Baseball3';
const { loadCore } = require(R + '/tools/lib/load');
const { ratedPair } = require(R + '/tools/lib/testteams');
const B3 = loadCore(); B3.tune.ERR.steal = Object.assign({}, B3.tune.ERR.steal, { p: 1 });
const games = +process.argv[2], seed = process.argv[3];
let ev = 0, mism = 0, norow = 0, subsPos = 0, wk = 0;
for (let n = 0; n < games; n++) {
  const g = B3.game.sim(Object.assign(ratedPair(B3.rng.create('teams:' + seed + ':' + n)), { type: 'regular', rng: B3.rng.create(seed + ':' + n) }));
  const box = B3.box.build(g);
  for (const side of [0, 1]) {
    const t = g.teams[side];
    for (const e of g.log) {
      if (e.e !== 'sbe' || e.h === side) continue;
      ev++;
      const holder = e.pos === 'P' ? null : t.byPos[e.pos];
      if (holder !== null && holder !== e.c) mism++;           // the one charged in the log is not the end-of-game holder the box row charges
      if (!box.teams[side].fielding.some((f) => f.id === e.c)) norow++;
    }
  }
}
console.log(JSON.stringify({ games, ev, mism, norow }));
