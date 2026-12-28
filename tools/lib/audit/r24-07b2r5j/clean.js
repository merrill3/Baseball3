// 7b2r5j proof 2: how cleanly each fly was caught, as the BUILT game draws it (the recorder writes its row before the draw). Draws nothing.   CLEAN=file LEVERS=.. B3_TWEAK=clean.js node tools/audit.js engine-cache --seasons=1 --seed=104 --out=DIR
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  require(path.join(process.cwd(), 'tools/lib/audit/r24arch/tweak.js'))(B3); if (B3.clean5j) return; B3.clean5j = 1; const w = B3.ball.cleanCatch, L = [];
  B3.ball.cleanCatch = function (g, play, from) { w(g, play, from); if (from === 3 && play.meta && play.meta.clean !== undefined) L.push(play.meta.clean); };
  process.on('exit', () => { if (L.length) fs.writeFileSync(process.env.CLEAN + '-' + process.pid, L.join('\n')); });
};
