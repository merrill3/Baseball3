// 7b2f17 (681): rec16.js's rows, and OUT.z: 2 floats for every row of OUT.y (fair, no bunt, the two high parks out): exit speed, the seconds a misplay cost (0: none). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f16/rec16.js')(B3); if (!process.env.OUT || B3.rec17) return; B3.rec17 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park)) R.push(c.ev, (B3.L15 || [0])[0]); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.z', Buffer.from(Float32Array.from(R).buffer)));
};
