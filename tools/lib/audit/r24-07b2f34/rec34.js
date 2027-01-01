// 7b2f34 (703): rec33's recorders and OUT.w, 10 floats a row in rec26's order: is there a row, S34 (9: see copy34.sh). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f33/rec33.js')(B3); if (!process.env.OUT || B3.rec34) return; B3.rec34 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S34 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) { const s = B3.S34 || []; for (let i = -1; i < 9; i++) R.push(i < 0 ? (s.length ? 1 : 0) : s[i] || 0); } return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.w', Buffer.from(Float32Array.from(R).buffer)));
};
