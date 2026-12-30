// 7b2f24 (693): OUT.dp, 24 floats, every low ball with first only taken, under two outs, no bunt, high parks out: ev, launch, lefty, who had it, code (0 other, 5 DP, 6 FC as the engine codes), then copy24.sh's 19 (all 0 if there was no relay). Draws nothing.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec24) return; B3.rec24 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const b = g.bases.slice(), n = g.outs; B3.R24 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5 && b[0] && !b[1] && !b[2] && n < 2) R.push(c.ev, c.la, c.L ? 1 : 0, PO.indexOf(o.fielder), o.code === 'DP' ? 5 : o.code === 'FC' ? 6 : 0, ...(B3.R24 || Array(19).fill(0))); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.dp', Buffer.from(Float32Array.from(R).buffer)));
};
