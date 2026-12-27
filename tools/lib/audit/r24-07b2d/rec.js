// 7b2d: 7b2c's record of every touched ball, and beside it (file.f32 -> file.fly) every ball in play with all its flight needs, so any flight or fence can be told on our own balls. One f32 row, 24 wide; names in lib7d.py.
const fs = require('fs'), W = 24;
module.exports = function (B3) {
  require('../r24-07b2c/rec.js')(B3); if (B3.rec7d) return; B3.rec7d = 1; const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'fly'), 'w'), buf = new Float32Array(W * 4096), id = B3.teams.list ? null : null; let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  const parks = new Map(), was = B3.ball.inPlay, D = 180 / Math.PI, all = (B3.teams.TEAMS || B3.teams.all || B3.teams.list || Object.values(B3.teams).find(Array.isArray)); all.forEach((t, i) => parks.set(JSON.stringify(t.park), i));
  B3.ball.inPlay = function (g, c, st) {
    const o = was(g, c, st), f = B3.ball.flight(c, g.park), s = c.L ? 1 : -1, l = f.land || f.hr || { r: NaN, x: NaN, y: NaN, t: NaN };
    buf.set([c.ev, c.la, c.sp, c.pull, c.L ? 1 : 0, c.aa === undefined ? NaN : c.aa, c.spinZ || 0, c.cutZ || 0, c.dragZ || 0, c.airZ || 0, g.park ? (parks.has(JSON.stringify(g.park)) ? parks.get(JSON.stringify(g.park)) : -2) : -1, ['1B', '2B', '3B', 'HR'].indexOf(o.code) + 1, o.foul ? 1 : 0, o.foul ? NaN : o.sp * s, f.hr ? 1 : 0, f.hr ? f.hr.h : NaN, Math.hypot(l.x, l.y), Math.atan2(l.x, l.y) * D * s, l.t, f.wall ? 1 : 0, f.wall ? f.wall.h : NaN, f.fair ? 1 : 0, g.half, 0], W * n); if (++n === 4096) flush(); return o; };
};
