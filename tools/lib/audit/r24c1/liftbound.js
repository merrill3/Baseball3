// R2.4c1 (R1-8): the carry lever's bound, before the sweep. R2.3c's real air balls (flightfit.js readBalls on cache v2: fair, not
// bunts, LA 6-70, EV 70+, |spray| <= 45, distance present, Denver out) through B3.ball.flight itself, no carry draws, as
// flightfit.js's report; the residual = the cell rms (each EV x LA x spray cell with 30+ balls: its mean engine-minus-real
// distance; flightfit-r23c1.json's 'cellRms'). Its own noise (Claude's default, written in fork.md): the gap between the cell rms
// on the held-out fifth (game_pk % 5 == 0) and on the train balls at the head. The bound: the liftFull values on a 0.5-degree grid
// (30-60) whose all-ball cell rms is within that noise of the head's.   node liftbound.js CACHE -> out/liftbound.json
'use strict';
const fs = require('fs'), path = require('path');
const { loadCore } = require('../../load');
const { readBalls } = require('../../../flightfit');
const MIN_N = 30;
(async () => {
  const B3 = loadCore();
  const balls = (await readBalls(process.argv[2], B3, {})).balls;
  const ncell = balls.reduce((m, b) => Math.max(m, b.cell), 0) + 1;
  const run = (lf, pick) => {
    const save = B3.tune.BALL.liftFull; B3.tune.BALL.liftFull = lf;
    const cells = Array.from({ length: ncell }, () => ({ n: 0, d: 0 }));
    let hr = 0, rhr = 0;
    for (const b of balls) {
      if (pick && !pick(b)) continue;
      const f = B3.ball.flight({ ev: b.ev, la: b.la, sp: b.sp, pull: b.pull, spinZ: 0, airZ: 0 });
      if (!f.land) continue;
      const c = cells[b.cell]; c.n++; c.d += f.land.r - b.dist; if (f.hr) hr++; if (b.res === 'home_run') rhr++;
    }
    B3.tune.BALL.liftFull = save;
    let s = 0, n = 0; for (const c of cells) if (c.n >= MIN_N) { s += (c.d / c.n) ** 2; n++; }
    return { liftFull: lf, cellRms: Math.sqrt(s / n), cells: n, hr, rhr };
  };
  const head = B3.tune.BALL.liftFull;
  const all0 = run(head), held = run(head, (b) => b.held), train = run(head, (b) => !b.held);
  const noise = Math.abs(held.cellRms - train.cellRms);
  const grid = [];
  for (let lf = 30; lf <= 60.001; lf += 0.5) grid.push(run(Math.round(lf * 10) / 10));
  const ok = grid.filter((g) => g.cellRms <= all0.cellRms + noise).map((g) => g.liftFull);
  const o = { head, balls: balls.length, all: all0, held, train, noise, bound: [Math.min(...ok), Math.max(...ok)], grid };
  fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'out/liftbound.json'), JSON.stringify(o, null, 1) + '\n');
  console.log('head liftFull', head, 'cell rms', all0.cellRms.toFixed(3), 'held', held.cellRms.toFixed(3), 'train', train.cellRms.toFixed(3), 'noise', noise.toFixed(3), 'bound', o.bound);
  for (const g of grid) console.log(g.liftFull, g.cellRms.toFixed(3), g.hr, g.rhr);
})();
