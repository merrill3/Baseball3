// 7b2f12 (666): rec664.js's row, and beside each season OUT.kind, one row of 12 floats a ball: how it was decided (1 knocked down by BALL.quick: a hit; 2 a play made: the race; 3 a fumble or a wild throw; 4 it got by the infield's stop, whoever then had it; 5 caught; 0 none of these), seconds when had, the base played to,
// the margin there (s, + the out), diving; then the batter's seconds to first, the infield's hurry for him, when first base is covered (by anyone; when the first baseman fields it), and the forced runners' seconds to second, third, home (-1 none). Draws nothing: the .f32 must be rec664.js's to the byte.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec666) return; B3.rec666 = 1; const R = [], was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) { B3.K666 = B3.T666 = null; const o = was(g, c, st), k = B3.K666, t = B3.T666; if (!o.foul && c.la < 10 && o.script && o.script.fielders) R.push(...(k || [0, 0, 0, 0, 0]), ...(t || [0, 0, 0, 0, -1, -1, -1])); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.kind', Buffer.from(Float32Array.from(R).buffer)));
  require('../r24-07b2f11/rec664.js')(B3);
};
