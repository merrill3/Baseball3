// 7b2f10 (654): rec651.js's row, and beside each season OUT.past: one byte a row, 0, or 1 + the first man (P 0 .. SS 5) a low ball "got by" in BALL.quick (the engine's hot() gave 2). Needs a scratch copy patched by past.sh, which writes B3.PAST. And OUT.v: the batter's top speed, ft/s, one float a row (rec651.js's own column 9 is always -1). Draws nothing: the .f32 must be rec651.js's to the byte.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS'];
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec654) return; B3.rec654 = 1; const R = [], V = [], was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) { B3.PAST = null; const T = g.teams[g.half], v = T.inp[T.lineup[T.spot]].run.speed; const o = was(g, c, st), p = B3.PAST; B3.PAST = null; if (!o.foul && c.la < 10 && o.script && o.script.fielders) { R.push(p ? 1 + PO.indexOf(p) : 0); V.push(v); } return o; };
  process.on('exit', () => { fs.writeFileSync(process.env.OUT + '.past', Buffer.from(R)); if (process.env.OUT) fs.writeFileSync(process.env.OUT + '.v', Buffer.from(Float32Array.from(V).buffer)); });
  require('../r24-07b2f9b/rec651.js')(B3);
};
