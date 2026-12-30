// 7b2f29 (698): rec28's rows, and beside them OUT.h, 4 floats a row, in the same order: the ball at the stop: height in feet, 1 before any bounce, degrees coming down / 10, mph along the ground (0s when nobody had a ground ball). Draws nothing.
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  require('../r24-07b2f28/rec28.js')(B3); if (!process.env.OUT || B3.rec29) return; B3.rec29 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.H29 = null; const o = was(g, c, st); if (!(o.foul || c.bunt || high.has(g.park) || !(c.la < 9.5))) R.push(...(B3.H29 || [0, 0, 0, 0])); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.h', Buffer.from(Float32Array.from(R).buffer)));
};
