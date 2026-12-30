// 7b2f26 (695): OUT.m, 34 floats, one row for every row of rec19's (fair, no bunt, high parks out, launch under 9.5): ev, launch, who, code (CODE), bases, outs, batter's seconds, then M26 (his Hands and dive, dropped liner, seconds lost, could be scored an error), B26 (feet turned back, the pivot's release), then copy24.sh's 19 of the relay; 2 spare. Draws nothing.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], Z = Array(19).fill(0);
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec26) return; B3.rec26 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const b = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), n = g.outs; B3.M26 = B3.B26 = B3.R24 = null; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) R.push(c.ev, c.la, PO.indexOf(o.fielder), CODE.indexOf(o.code), b, n, 0, ...(B3.M26 || [0, 0, 0, 0]), ...(B3.B26 || [0, 0]), ...(B3.R24 || Z), 0, 0); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.m', Buffer.from(Float32Array.from(R).buffer)));
};
