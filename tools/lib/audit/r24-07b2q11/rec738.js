// 7b2q11: file.h3, one f32 row (30 wide) for every grounder an infielder, pitcher or catcher had with a runner on third, under two out (build: the hook put in the scratch copy by hook738.py); file.bip: balls in play and games. Draws nothing.
//  outs occ inn diff(fielding less batting) pos x y T0 up lost | dive force vRun rt rdy fl cover carried tBall went | choice vBat ev la dir endRun(0 out,4,3) endBat code park minDepth
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS'], CO = ['GO', 'FC', 'DP', '1B', 'E'];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT) return;
  const base = process.env.OUT.replace(/f32$/, ''), fd = fs.openSync(base + 'h3', 'w'), F = B3.ball, was = F.inPlay, sim = B3.game.sim; let bip = 0, games = 0, all = [], h = null, cnt = 0, reg = false;
  process.on('exit', () => { fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); fs.writeFileSync(base + 'bip', JSON.stringify({ bip, games })); });
  B3.hook738 = (r) => { h = r; };
  let hold = [];
  F.inPlay = function (g, c, st) { h = null; const outs = g.outs, occ = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), df = g.score[1 - g.half] - g.score[g.half], inn = g.inning, park = g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1, o = was(g, c, st); if (o.foul) return o; cnt++;
    if (h && outs < 2) hold.push(outs, occ, inn, df, PO.indexOf(h.pos) + 1, h.at[0], h.at[1], h.T0, h.up, h.lost, h.dive, h.f ? 1 : 0, h.rn.run.speed, h.rt, h.rdy, h.fl, h.cv, h.car, h.tB, h.go, h.ch, h.fbt, c.ev, c.la, Math.atan2(h.at[0], h.at[1]) * 180 / Math.PI, o.runners[2] === null || o.runners[2] === undefined ? -1 : o.runners[2], o.batter, CO.indexOf(o.code), park, Math.min(...h.h2));
    return o; };
  B3.game.sim = function (opts) { hold = []; cnt = 0; const g = sim.apply(this, arguments); if (opts.type === 'regular') { for (const v of hold) all.push(v); bip += cnt; games++; } return g; };
};
