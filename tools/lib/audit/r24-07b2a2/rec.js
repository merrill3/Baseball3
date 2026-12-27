// 7b2a2: 7b2e's records (.f32, .fly, .dir) and beside them file.who, one f32 row (8 wide) for each row of .fly: who had the ball (0 P .. 8 RF, -1 nobody), seconds, x and y where it was had, ball.js's code, degrees fielded (+ right field), foul, launch.
const fs = require('fs'), W = 8, CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  if (B3.rec72) { require('../r24-07b2e/rec.js')(B3); return; } B3.rec72 = 1; require('../r24-07b2e/rec.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'who'), 'w'), buf = new Float32Array(W * 4096), was = B3.ball.inPlay; let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  B3.ball.inPlay = function (g, c, st) {
    const o = was(g, c, st), e = !o.foul && o.script && o.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'); let h = [0, NaN, NaN];
    if (e) { const f = B3.ball.flight(c, g.park); h = f.pts[f.pts.length - 1]; for (const v of f.pts) if (v[0] >= e.t - 1e-6) { h = v; break; } }
    buf.set([o.foul ? -1 : PO.indexOf(o.fielder), e ? e.t : NaN, h[1], h[2], CODE.indexOf(o.code), o.foul ? NaN : o.sp, o.foul ? 1 : 0, c.la], W * n); if (++n === 4096) flush(); return o; };
};
