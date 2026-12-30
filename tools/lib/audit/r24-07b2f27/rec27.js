// 7b2f27 (696): rec26.js's rows, and OUT.s, 25 floats a row in the same order: who (-1: not an infield play), S27 (20: see copy27.sh), C27 (base chosen, its margin, the ball at first), 1 spare. Draws nothing.
const fs = require('fs'), Z = Array(20).fill(0);
module.exports = function (B3) {
  require('../r24-07b2f26/rec26.js')(B3); if (!process.env.OUT || B3.rec27) return; B3.rec27 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S27 = B3.C27 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) R.push(B3.C27 ? 1 : 0, ...(B3.S27 || Z), ...(B3.C27 || [0, 0, 0]), 0); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.s', Buffer.from(Float32Array.from(R).buffer)));
};
