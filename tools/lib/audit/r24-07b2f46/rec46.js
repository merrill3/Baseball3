// 7b2f46 (715): rec44's recorders and OUT.s46, 18 floats a row in rec41's .q order: S46 (copy46.sh) for the man on first, second, third; nan with no man. Draws nothing.
const fs = require('fs'), NO = new Array(6).fill(NaN);
module.exports = function (B3) {
  if (B3.rec46) return; B3.rec46 = 1; require('../r24-07b2f44/rec44.js')(B3); if (!process.env.OUT) return;
  const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const on = g.bases.some((b) => !!b), n = g.outs; B3.S46 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && o.caught && n < 2 && on) for (let i = 0; i < 3; i++) R.push(...((B3.S46 && B3.S46[i]) || NO)); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.s46', Buffer.from(Float32Array.from(R).buffer)));
};
