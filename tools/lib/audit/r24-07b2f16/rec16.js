// 7b2f16 (679): rec15.js's rows, and OUT.y: one row of 7 floats for every fair ball in play that isn't a bunt, the two high parks out: launch, the batter's sprint speed (ft/s), his seconds to first, code (rec675's), who had it (P 0 .. RF 8), the first man it got by (-1), lefty. Draws nothing.
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  require('../r24-07b2f15/rec15.js')(B3); if (!process.env.OUT || B3.rec16) return; B3.rec16 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const T = g.teams[g.half], v = T.inp[T.lineup[T.spot]].run.speed; B3.C15 = 0; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park)) R.push(c.la, v, B3.C15, CODE.indexOf(o.code), PO.indexOf(o.fielder), B3.PAST ? PO.indexOf(B3.PAST) : -1, c.L ? 1 : 0); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.y', Buffer.from(Float32Array.from(R).buffer)));
};
