// 4b10d's rec.js without its shadow, plus who the hitter is: B3_TWEAK for a played season (the levers, tweak.js); every swing goes to $REC as 24 float32:
// strikes, balls, type, feet inside, height, mph, timing ms, where-error mean, its spread (before the strikes' share), bat's reach at perfect timing, result (0 miss 1 foul 2 fair), exit speed, launch, degrees pulled, bat speed, batter,
// his Contact's spread over the usual, his mph over the usual, Swing Path (sd), high-ball lean, track (Vision), breakRead (Vision), game number, own (his spread over an average hitter's). Draws nothing from the game.
const fs = require('fs'), T = 'FF SI FC SL ST CU CH FS'.split(' '), W = 24;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); const f = process.env.REC; if (!f || B3.rec10d) return; B3.rec10d = 1; const fd = fs.openSync(f, 'w'), res = B3.pitch.resolve, buf = new Float32Array(W * 4096); let n = 0, games = new WeakMap(), gn = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; };
  process.on('exit', flush);
  B3.pitch.resolve = function (g, p, sw) {
    const o = res(g, p, sw); if (!sw.swing || T.indexOf(p.type) < 0 || !g.teams) return o; if (!games.has(g.teams)) games.set(g.teams, ++gn);
    const S = B3.tune.SWING, w = B3.pitch.who(g), h = w.b.bat, e = B3.pitch.expect(g, p), i = T.indexOf(p.type) < 3 ? 0 : 1, L = S.mistime, was = S.mistime, tr = S.timeRadius; const q = Object.create(g); let k, v; q.rng = { normal: () => (k++ === 1 ? v : 0), chance: () => false, next: () => 0.5, range: (a) => a };
    S.mistime = null; S.timeRadius = 0; let a = 0, b = 12; for (let j = 0; j < 14; j++) { v = (a + b) / 2; k = 0; if (res(q, p, { swing: true, timing: 0 }).r === 'S') b = v; else a = v; } S.mistime = was; S.timeRadius = tr;
    const c = o.contact || {}, t = g.teams[g.half], id = +String(t.lineup[t.spot]).replace(/\D/g, ''), u = (y) => (y === undefined ? NaN : y);
    buf.set([Math.min(g.strikes, 2), g.balls, T.indexOf(p.type), w.bats === 'R' ? -p.x : p.x, p.z, p.speed, sw.timing, e.mean, e.sd, a, o.r === 'S' ? 0 : o.r === 'F' ? 1 : 2, u(c.ev), u(c.la), c.pull === undefined ? NaN : -c.pull, o.bat, id, h.contactSd / B3.tune.BAT.contactSd, h.batSpeed - B3.tune.BAT.batSpeed, h.swingPath || 0, h.highLow || 0, h.track, h.breakRead, games.get(g.teams), e.own], W * n); if (++n === 4096) flush(); return o;
  };
};
