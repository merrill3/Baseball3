// R2.3j3b2: the fit's only tweak (tools/lib/load.js B3_TWEAK). Sets the three fitted levers from the environment, each only when given:
// B3_DD -> SWING.depthDeep, B3_OF -> BALL.ofDeep (ft), B3_GO -> BALL.grassOn. The shipped point is written into tune.js and re-run with
// no tweak. Draws nothing.
'use strict';
module.exports = (B3) => {
  const e = process.env, T = B3.tune;
  if (e.B3_DD) T.SWING.depthDeep = parseFloat(e.B3_DD);
  if (e.B3_OF) T.BALL.ofDeep = parseFloat(e.B3_OF);
  if (e.B3_GO) T.BALL.grassOn = parseFloat(e.B3_GO);
  return B3;
};
