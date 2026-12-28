// 7b2g2: every ball in the air (launch 10 up) of a season: speed, launch, where it comes down (deg from center, + right), pull, how far it would fly with no wall (ft), homer or not, the fence's distance and height there, the park, the bat's climb, spin and drag draws.   OUT=f LEVERS=.. B3_TWEAK=dist.js node tools/audit.js engine-cache ..
const fs = require('fs'), W = 16;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (B3.dst) return; B3.dst = 1; const fd = fs.openSync(process.env.OUT, 'w'), buf = new Float32Array(W * 4096); let n = 0, parks = [], far = {}; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', () => { flush(); fs.writeFileSync(process.env.OUT.replace(/f32$/, 'pk'), JSON.stringify(parks)); });
  const was = B3.ball.inPlay; B3.ball.inPlay = function (g, c, st) {
    if (c.la >= 10 && c.ev >= 85) {
      const pk = g.park || null, id = JSON.stringify(pk && (pk.id || pk.name)); let i = parks.indexOf(id); if (i < 0) i = parks.push(id) - 1; far[id] = far[id] || (pk ? Object.assign({}, pk, { fence: Array.isArray(pk.fence) ? pk.fence.map((q) => Array.isArray(q) ? q : 700) : pk.fence }) : null);
      const f0 = B3.data.fenceAt, w0 = B3.data.fenceNearest; const real = B3.ball.flight(c, pk); B3.data.fenceAt = () => 700; B3.data.fenceNearest = () => 690; const p = B3.ball.flight(c, pk); B3.data.fenceAt = f0; B3.data.fenceNearest = w0;
      if (p.land) { const d = Math.atan2(p.land.x, p.land.y) * 180 / Math.PI, u = Math.abs(d) <= 45 ? f0(d, pk) : 0; buf.set([c.ev, c.la, d, c.L ? d : -d, p.land.r, real.hr ? 1 : 0, u, Math.abs(d) <= 45 ? B3.data.wallAt(d, pk) : 0, i, c.aa, c.spinZ, c.dragZ, c.L ? 1 : 0, p.land.t, c.airZ, 0], W * n); if (++n === 4096) flush(); }
    }
    return was(g, c, st); };
};
