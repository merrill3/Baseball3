// 7b2f40 (709): rec38's recorders and OUT.r, 22 floats a row in rec26's order: S40 (copy40.sh), nan where he isn't the first baseman with a man forced and under two outs. Draws nothing.
const fs = require('fs'), NO = new Array(22).fill(NaN);
module.exports = function (B3) {
  require('../r24-07b2f38b/rec38.js')(B3); if (!process.env.OUT || B3.rec40) return; B3.rec40 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S40 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) for (const v of B3.S40 || NO) R.push(v); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.r', Buffer.from(Float32Array.from(R).buffer)));
};
