// R2.3j3b: the fit's only tweak (tools/lib/load.js B3_TWEAK). Every part is built into js/ and tune.js; this sets only the fitted
// lever, SWING.depthLoss at strength B3_J3B_T (blend.js), so a sweep point needs no edit of tune.js. The shipped point is written into
// tune.js and re-run with no tweak. Draws nothing.
'use strict';
const { table } = require('./blend');
module.exports = (B3) => { B3.tune.SWING.depthLoss = table(parseFloat(process.env.B3_J3B_T)); return B3; };
