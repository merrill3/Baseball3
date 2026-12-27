// 7b2c: everything the collision knew of every ball our bats touched (a copy of the engine, made by rec.sh). One f32 row a ball, W wide; names in lib.py.
//   OUT=file.f32 LEVERS=.. B3_TWEAK=rec.js node tools/audit.js engine-cache .. (in the copy)
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), W = 34;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.rec7) return; B3.rec7 = 1; let n = 0, last = null; const fd = fs.openSync(process.env.OUT, 'w'), buf = new Float32Array(W * 8192), flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', () => { put(); flush(); });
  const put = () => { if (last) { buf.set(last, W * n); if (++n === 8192) flush(); last = null; } };
  B3.dbg = (w, p, o, e) => { put(); const c = o.contact; last = [w.bats === 'R' ? 1 : 0, T.indexOf(p.type), e.ad, e.ins, p.z, e.climb, e.met.la, c ? c.ev : o.ev, e.bat, p.speed, e.glanced ? 1 : 0, e.spot, e.end, e.x, c && o.r === 'X' ? 1 : 0, NaN, 0, e.front, e.fall, e.spin, e.sq, e.paid, e.along, w.b.bat.batSpeed, B3.pl[0], B3.pl[1], B3.pl[2], B3.pl[3], e.met.ev, e.square.ev, c ? c.la : o.la, e.top, w.p.throws === 'R' ? 1 : 0, c ? c.pull : NaN]; };
  const was = B3.ball.inPlay; B3.ball.inPlay = function (g, c, st) { const o = was(g, c, st); if (last) { last[14] = o.foul ? 1 : 2; if (!o.foul) last[15] = o.sp * (c.L ? 1 : -1); last[16] = ['1B', '2B', '3B', 'HR'].indexOf(o.code) + 1; } return o; };
};
