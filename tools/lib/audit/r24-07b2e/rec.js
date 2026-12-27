// 7b2e: 7b2d's records (.f32, .fly) and beside them file.dir, one f32 row (10 wide) for each row of .f32: the rule's lean and scatter of the hitter, mph over his usual, the timing, the rule's middle, its draw, where it meant the ball (minus 999: no direction), its bell's width, batter's number, pitcher's.
const fs = require('fs'), W = 10;
module.exports = function (B3) {
  if (B3.rec7e) { require('../r24-07b2d/rec.js')(B3); return; } B3.rec7e = 1; require('../r24-07b2d/rec.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'dir'), 'w'), buf = new Float32Array(W * 4096); let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  const ids = new Map(), id = (x) => { if (!ids.has(x)) ids.set(x, ids.size); return ids.get(x); }, was = B3.dbg;
  B3.dbg = (w, p, o, e) => { was(w, p, o, e); const t = o.contact && B3.st || [NaN, NaN, -999, NaN]; buf.set([e.lean, e.wild, e.dv, e.tm, t[0], t[1], t[2], t[3], id(w.b.id || w.b), id(w.p.id || w.p)], W * n); if (++n === 4096) flush(); };
};
