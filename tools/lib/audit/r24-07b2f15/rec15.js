// 7b2f15 (677): rec675.js's rows (31 floats) and beside each season OUT.x, 3 floats a ball: the batter's own seconds to first (no ball's mishit loss in them), the seconds a misplay cost (0: none), his margin at first had it been clean. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec15) return; B3.rec15 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (!o.foul && c.la < 9.5 && !c.bunt && !high.has(g.park) && o.script && o.script.fielders) R.push(B3.C15, ...(B3.L15 || [0, 0])); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.x', Buffer.from(Float32Array.from(R).buffer)));
  require('../r24-07b2f14/rec675.js')(B3);
};
