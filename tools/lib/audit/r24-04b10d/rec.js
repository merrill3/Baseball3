// B3_TWEAK for a played season: the levers (tweak.js), and every swing written to $REC as 16 float32: strikes, balls, type, feet inside, height, mph, timing ms, where-error mean, its spread (before the strikes' share), bat's reach at perfect timing, result (0 miss 1 foul 2 fair), exit speed, launch, degrees pulled, bat speed, batter.
// Draws nothing from the game: the season is the same as without it. The reach is found by bisection on B3.pitch.resolve itself.
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' ');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); const f = process.env.REC; if (!f || B3.rec10d) return; B3.rec10d = 1; const fd = fs.openSync(f, 'a'), res = B3.pitch.resolve, buf = new Float32Array(16 * 4096); let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * 64)); n = 0; };
  process.on('exit', flush);
  B3.pitch.resolve = function (g, p, sw) {
    const o = res(g, p, sw); if (!sw.swing || T.indexOf(p.type) < 0 || !g.teams) return o;
    const w = B3.pitch.who(g), e = B3.pitch.expect(g, p), q = Object.create(g); let k, v; q.rng = { normal: () => (k++ === 1 ? v : 0), chance: () => false, next: () => 0.5, range: (a) => a }; let a = 0, b = 12; for (let i = 0; i < 14; i++) { v = (a + b) / 2; k = 0; if (res(q, p, { swing: true, timing: 0 }).r === 'S') b = v; else a = v; }
    const c = o.contact || {}, x = [Math.min(g.strikes, 2), g.balls, T.indexOf(p.type), w.bats === 'R' ? -p.x : p.x, p.z, p.speed, sw.timing, e.mean, e.sd, a, o.r === 'S' ? 0 : o.r === 'F' ? 1 : 2, c.ev === undefined ? NaN : c.ev, c.la === undefined ? NaN : c.la, c.pull === undefined ? NaN : -c.pull, o.bat, 0]; buf.set(x, 16 * n); if (++n === 4096) flush(); return o;
  };
};
