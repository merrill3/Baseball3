// 7b2q13: rec738.js and file.l3, one f32 row (18 wide) for every low ball (launch 9.5 or under) with a runner on third under two out, whoever had it. Draws nothing.
//  outs occ inn diff | ev la spray | depths 1B 2B 3B SS | hit(1) park | angles 1B 2B 3B SS, a fielder named
// file.w3: the bases full, not home, by the plan: outs, fielder (1 P 2 C 3 1B 4 2B 5 3B 6 SS), plan, the base drawn, the base taken.
const fs = require('fs'), HIT = ['1B', '2B', '3B', 'HR'];
module.exports = function (B3) {
  require('../r24-07b2q11/rec738.js')(B3); if (!process.env.OUT) return;
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'l3'), 'w'), F = B3.ball, was = F.inPlay, sim = B3.game.sim; let all = [], hold = [], D = null; B3.hook759 = (d) => { D = d; }; let want = [], wh = []; B3.want759 = (r) => { wh.push(...r); };
  process.on('exit', () => { fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); fs.writeFileSync(process.env.OUT.replace(/f32$/, 'w3'), Buffer.from(Float32Array.from(want).buffer)); });
  F.inPlay = function (g, c, st) { const outs = g.outs, b = g.bases, occ = (b[0] ? 1 : 0) + (b[1] ? 2 : 0) + (b[2] ? 4 : 0), df = g.score[1 - g.half] - g.score[g.half], inn = g.inning, park = g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1; D = null;
    const o = was(g, c, st); if (o.foul || outs > 1 || occ < 4 || c.la >= 9.5 || !D) return o; const P = ['1B', '2B', '3B', 'SS'].map((p) => D[p].at);
    hold.push(outs, occ, inn, df, c.ev, c.la, c.pull === undefined ? NaN : (c.L ? c.pull : -c.pull), ...P.map((a) => Math.hypot(a[0], a[1])), HIT.indexOf(o.code) >= 0 ? 1 : 0, park, ...P.map((a) => Math.atan2(a[0], a[1]) * 180 / Math.PI), o.fielder && o.fielder.pos ? 1 : 0); return o; };
  B3.game.sim = function (opts) { hold = []; wh = []; const g = sim.apply(this, arguments); if (opts.type === 'regular') { for (const v of hold) all.push(v); for (const v of wh) want.push(v); } return g; };
};
