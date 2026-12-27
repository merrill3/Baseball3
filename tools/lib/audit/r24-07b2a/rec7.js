// 7b2a: what resolve knew of every ball our bats touched (a copy of the engine with one line added, made by rec7.sh). One f32 row a ball.   B3_TWEAK=rec7.js OUT=file.f32 LEVERS=.. node tools/audit.js engine-cache .. (in the copy)
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), W = 20;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.rec7) return; B3.rec7 = 1; let n = 0, last = null; const fd = fs.openSync(process.env.OUT, 'w'), buf = new Float32Array(W * 8192), flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', () => { put(); flush(); });
  const put = () => { if (last) { buf.set(last, W * n); if (++n === 8192) flush(); last = null; } };
  // R type bat ins z climb la ev bs mph kept spot end haa | pull off the bat | r: 0 glanced, 1 foul by ball.js, 2 fair | pull where fielded | hit | x off center, in | front
  B3.dbg = (w, p, o, x, e) => { put(); last = [w.bats === 'R' ? 1 : 0, T.indexOf(p.type), e.bat, e.ins, p.z, e.climb, e.la, e.ev, o.bat, p.speed, e.kept, e.spot, e.end, p.haa * (w.bats === 'R' ? -1 : 1), o.contact ? o.contact.pull : NaN, o.contact && o.r === 'X' ? 1 : 0, NaN, 0, x, e.front]; };
  const was = B3.ball.inPlay; B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (last) { last[15] = o.foul ? 1 : 2; if (!o.foul) last[16] = o.sp * (c.L ? 1 : -1); last[17] = ['1B', '2B', '3B', 'HR'].indexOf(o.code) + 1; } return o; };
};
