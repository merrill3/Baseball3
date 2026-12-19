// R2.3j3b3: the fit's only tweak (tools/lib/load.js B3_TWEAK). Sets the fitted levers from the environment, each only when given:
// B3_DD -> SWING.depthDeep, B3_OF -> BALL.ofDeep (ft), B3_RD -> BALL.rollDecel, B3_D3 -> RUN.dareBat3, B3_PV -> BALL.pivot,
// and, for checks only, B3_WB -> BALL.wallBack, B3_GO -> BALL.grassOn. The shipped point is written into tune.js and re-run with
// no tweak. Draws nothing.
'use strict';
module.exports = (B3) => {
  const e = process.env, T = B3.tune, f = (k) => parseFloat(e[k]);
  if (e.B3_DD) T.SWING.depthDeep = f('B3_DD');
  if (e.B3_OF) T.BALL.ofDeep = f('B3_OF');
  if (e.B3_RD) T.BALL.rollDecel = f('B3_RD');
  if (e.B3_D3) T.RUN.dareBat3 = f('B3_D3');
  if (e.B3_PV) T.BALL.pivot = f('B3_PV');
  if (e.B3_WB) T.BALL.wallBack = f('B3_WB');
  if (e.B3_GO) T.BALL.grassOn = f('B3_GO');
  return B3;
};
