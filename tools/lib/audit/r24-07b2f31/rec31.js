// 7b2f31 (700): rec30's recorders and OUT.s, 26 floats a row in rec26's order: is there a row, S31 (25: see copy31.sh; a wild throw leaves the last three 0). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f30/recall.js')(B3); if (!process.env.OUT || B3.rec31) return; B3.rec31 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S31 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) { const s = B3.S31 || []; for (let i = -1; i < 25; i++) R.push(i < 0 ? (s.length ? 1 : 0) : s[i] || 0); } return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.s', Buffer.from(Float32Array.from(R).buffer)));
};
