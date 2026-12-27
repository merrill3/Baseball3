// 7b2f (543): 7b2a2's records (.f32, .fly, .dir, .who) and beside them file.ask, one f32 row (14 wide) for each row of .fly: toss43.js's reading of whose ball it was: who had it or came nearest (an infielder), his start x y, the ball's point x y, runners on (1 first, 2 second, 4 third), and where 1B, 2B, 3B, SS started.
const fs = require('fs'), W = 14, PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], IN = ['1B', '2B', '3B', 'SS'];
module.exports = function (B3) {
  if (B3.rec43) { require('../r24-07b2a2/rec.js')(B3); return; } B3.rec43 = 1; require('../r24-07b2a2/rec.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'ask'), 'w'), buf = new Float32Array(W * 4096), was = B3.ball.inPlay, B = B3.tune.BALL, V = B3.tune.RUN.speed * B3.tune.FLD.route; let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  const runT = (d) => { if (d <= 0) return 0; const da = V * V / (2 * B.accel); return d <= da ? Math.sqrt(2 * d / B.accel) : V / B.accel + (d - da) / V; };
  B3.ball.inPlay = function (g, c, st) {
    const bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), o = was(g, c, st); let r = [-1, 0, 0, 0, 0, bs, ...Array(8).fill(0)];
    if (!o.foul && c.la < 10 && o.script && o.script.fielders) {
      const F = o.script.fielders, f = B3.ball.flight(c, g.park), e = o.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), had = o.fielder, t = e ? e.t : 0; let h = f.pts[f.pts.length - 1], best = null; for (const v of f.pts) if (v[0] >= t - 1e-6) { h = v; break; }
      for (const pos of IN) {
        const a = F[pos][0].slice(1), rc = B3.tune.POS[pos][0]; if (had === pos) { best = [PO.indexOf(pos), a, h[1], h[2], 0]; break; }
        for (const v of f.pts) { if (v[4] > 185) break; if (v[3] > 8 || v[4] < 45) continue; const m = v[0] - rc - runT(Math.hypot(v[1] - a[0], v[2] - a[1]) - B.glove); if (!best || m > best[4]) best = [PO.indexOf(pos), a, v[1], v[2], m]; }
      }
      r = [best ? best[0] : -1, ...(best ? [best[1][0], best[1][1], best[2], best[3]] : [0, 0, 0, 0]), bs, ...IN.flatMap((z) => F[z][0].slice(1, 3))];
    }
    buf.set(r, W * n); if (++n === 4096) flush(); return o; };
};
