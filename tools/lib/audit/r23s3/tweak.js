'use strict';
// R2.3s3 sweep point (B3_TWEAK, tools/lib/load.js): MOVE.scType and MOVE.spinType set from the environment, so the fit can play
// points around the shipped values without editing tune.js. R23S3_SC='SL:0.2', R23S3_SPIN='FC:1,FS:1' (types left out keep
// tune.js's value). Claude's default.
const parse = (s) => Object.fromEntries(s.split(',').filter(Boolean).map((p) => { const [k, v] = p.split(':'); return [k, Number(v)]; }));
module.exports = (B3) => {
  const M = B3.tune.MOVE;
  if (process.env.R23S3_SC) M.scType = Object.assign({}, M.scType, parse(process.env.R23S3_SC));
  if (process.env.R23S3_SPIN) M.spinType = Object.assign({}, M.spinType, parse(process.env.R23S3_SPIN));
  B3.tune.moveClear();
};
