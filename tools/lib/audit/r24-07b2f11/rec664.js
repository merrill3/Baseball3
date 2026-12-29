// 7b2f11 (664): rec654.js's row, and beside each season OUT.legs, one row of 52 floats a ball: for 1B 2B 3B SS: seconds to the first step, speed ft/s, seconds of the hands, arm mph (16 values); the first man found able to stop it on the ground (P 0 C 1 .. SS 5, -1 none), feet from home there, seconds, diving 1 (whatever came of it);
// then the ball's height at 40, 50 .. 180 ft from home (15), and the seconds and feet of its first landing (2), the rest 0. Draws nothing: the .f32 must be rec654.js's to the byte.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS'], N = 52;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec664) return; B3.rec664 = 1; const fd = fs.openSync(process.env.OUT + '.legs', 'w'); let R = []; const flush = () => { fs.writeSync(fd, Buffer.from(Float32Array.from(R).buffer)); R = []; }; process.on('exit', flush);
  const was = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c, st) { B3.D664 = B3.S664 = B3.P664 = null; const o = was(g, c, st), D = B3.D664, s = B3.S664, p = B3.P664;
    if (!o.foul && c.la < 10 && o.script && o.script.fielders) { const r = []; for (const z of PO.slice(2)) D ? r.push(D[z].react, D[z].speed, D[z].xfer, D[z].arm) : r.push(0, 0, 0, 0);
      if (s) r.push(PO.indexOf(s.fd.pos), p.pts[s.k][4], s.t, s.dive ? 1 : 0); else r.push(-1, 0, 0, 0);
      if (p) { let k = 0; for (let q = 40; q <= 180; q += 10) { while (k < p.pts.length && p.pts[k][4] < q) k++; r.push(k < p.pts.length ? p.pts[k][3] : -1); } r.push(p.land ? p.land.t : -1, p.land ? p.land.r : -1); }
      while (r.length < N) r.push(0); R.push(...r); if (R.length > 4e5) flush(); }
    return o; };
  require('../r24-07b2f10/rec654.js')(B3);
};
