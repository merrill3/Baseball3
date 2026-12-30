// 7b2f30 (699): rec29's rows, and beside them OUT.k, 8 floats a row, in the same order: copy30.sh's A30 (0s when the ball wasn't one `air` knocked down). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f29/rec29.js')(B3); if (!process.env.OUT || B3.rec30) return; B3.rec30 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.A30 = null; const o = was(g, c, st); if (!(o.foul || c.bunt || high.has(g.park) || !(c.la < 9.5))) R.push(...(B3.A30 || [0, 0, 0, 0, 0, 0, 0, 0])); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.k', Buffer.from(Float32Array.from(R).buffer)));
};
