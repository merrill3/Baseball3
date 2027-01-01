// 7b2f35 (704): rec33's recorders and OUT.b, 5 floats a row in rec26's order: the batter's own speed, the mishit's lateness on this ball, left-handed, his lineup slot, his club's half. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2f33/rec33.js')(B3); if (!process.env.OUT || B3.rec35) return; B3.rec35 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { const bt = g.teams[g.half], id = bt.lineup[bt.spot], sp = bt.inp[id].run.speed, L = B3.pitch.who(g).bats === 'L' ? 1 : 0, K = B3.tuning.BALL, m = B3.ball.mishitOf(c), late = m === null || !K.mishitBox ? 0 : K.mishitBox * (m - K.mishitMid), q = [sp, late, L, bt.spot, g.half]; const o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) R.push(...q); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.b', Buffer.from(Float32Array.from(R).buffer)));
};
