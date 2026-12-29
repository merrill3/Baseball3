// 7b2u5: 7b2u4's recorder (rec662.js) and file.rc: a line for every steal tried and thrown on: base, runner, pitcher, catcher, pitcher's hand (L 1), out, runners going, the pieces of the race in seconds. Draws nothing.
//   delivery flight xfer throw tag cover tFlat tRun | arm lead jump speed | pitcher's fastball, extension
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  if (B3.rec663) return; B3.rec663 = 1; require(path.join(process.cwd(), 'tools/lib/audit/r24-07b2u4/rec662.js'))(B3);
  const steal = B3.ball.steal, sim = B3.game.sim; let last = null, buf = [], G = [], reg = false;
  B3.hook663 = (r, c, x) => { last = [r, x, c]; };
  B3.ball.steal = function (g, from, pitch) {
    last = null; const safe = steal.apply(this, arguments), l = last, F = g.teams[1 - g.half], P = F.players[F.pitcher] || {}, pit = F.inp[F.pitcher].pit;
    if (reg && l) G.push([from, l[0], F.pitcher, l[2], P.throws === 'L' ? 1 : 0, safe ? 0 : 1, (g.steal || []).length, ...l[1].map((v) => v.toFixed(4)), pit.velo.toFixed(2), pit.ext.toFixed(3)].join('\t'));
    return safe;
  };
  B3.game.sim = function (o) { reg = o.type === 'regular'; G = []; const g = sim.apply(this, arguments); if (reg) buf.push(...G); return g; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT.replace(/f32$/, 'rc'), buf.join('\n') + '\n'));
};
