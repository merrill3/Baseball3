// 7b2f36 (705): rec34's recorders and OUT.n, 10 floats a row in rec26's order: is there a row, S36 (9: see copy36.sh). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f34/rec34.js')(B3); if (!process.env.OUT || B3.rec36) return; B3.rec36 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S36 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) { const s = B3.S36 || []; for (let i = -1; i < 9; i++) R.push(i < 0 ? (s.length ? 1 : 0) : s[i] || 0); } return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.n', Buffer.from(Float32Array.from(R).buffer)));
};
