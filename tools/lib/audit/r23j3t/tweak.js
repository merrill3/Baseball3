// R2.3j3t part (c): the sweeps' only tweak (tools/lib/load.js B3_TWEAK), at the closest point in the scratch worktree. Sets, each only
// when given in the environment: B3_OFC -> BALL.ofDeepCorner (LF and RF depth, ft), B3_OFF -> BALL.ofDeepCF (CF depth, ft),
// B3_WB -> BALL.wallBack, B3_RO -> BALL.rollDecelOF (the roll's deceleration for a ball rolling 150+ ft from home, ft/s^2),
// B3_ROG -> BALL.rollDecel (every rolling ball), B3_DB -> BALL.dareBat (the batter-runner's stretch margin, s), B3_TURN -> BALL.turn,
// B3_JUDGE -> RUN.judge. The keys ofDeepCorner, ofDeepCF, rollDecelOF and dareBat exist only in the scratch hook (scratch-hook.patch).
// Draws nothing.
'use strict';
module.exports = (B3) => {
  const e = process.env, T = B3.tune;
  const set = (v, o, k) => { if (e[v] !== undefined && e[v] !== '') o[k] = parseFloat(e[v]); };
  set('B3_OFC', T.BALL, 'ofDeepCorner'); set('B3_OFF', T.BALL, 'ofDeepCF'); set('B3_WB', T.BALL, 'wallBack');
  set('B3_RO', T.BALL, 'rollDecelOF'); set('B3_ROG', T.BALL, 'rollDecel'); set('B3_DB', T.BALL, 'dareBat');
  set('B3_DB3', T.BALL, 'dareBat3'); set('B3_TURN', T.BALL, 'turn'); set('B3_JUDGE', T.RUN, 'judge');
  return B3;
};
