// 7b2f48 (717): rec40's recorders and OUT.z, one float a row in rec26's order: the batter's top speed, ft/s (rec654.js's own, whose file rec33.js now writes over). Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f40/rec40.js')(B3); if (!process.env.OUT || B3.rec48) return; B3.rec48 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const T = g.teams[g.half], v = T.inp[T.lineup[T.spot]].run.speed, o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) R.push(v); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.z', Buffer.from(Float32Array.from(R).buffer)));
};
