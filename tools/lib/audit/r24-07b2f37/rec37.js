// 7b2f37 (706): rec36's recorders and OUT.o, 18 floats a row in rec26's order: is there a row, S37 (17: see copy37.sh). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f36/rec36.js')(B3); if (!process.env.OUT || B3.rec37) return; B3.rec37 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S37 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) { const s = B3.S37 || []; for (let i = -1; i < 17; i++) R.push(i < 0 ? (s.length ? 1 : 0) : s[i] || 0); } return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.o', Buffer.from(Float32Array.from(R).buffer)));
};
