// 7b2e: turn7.js with exit speed: where a ball sent off the bat at each direction ends through our own flight (arm g's numbers), by launch and speed.   LEVERS=.. node turnev.js -> launch, mph, then the end for -60..60 by 5
const B3 = require('../../load').loadCore(); require('../r24arch/tweak.js')(B3);
for (const la of [-30, -10, -4, 0, 4, 8, 12, 16, 24, 32, 40, 60]) for (const ev of [70, 80, 90, 100, 110]) {
  const row = []; for (let p = -60; p <= 60; p += 5) { const f = B3.ball.flight({ ev, la, sp: p, pull: p, L: true, aa: la < 10 ? 6.5 : la < 25 ? 8.5 : 10.6, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }, null); let q = f.pts[f.pts.length - 1]; for (const x of f.pts) if (la < 10 ? x[4] >= 130 : f.land && x[0] >= (f.land.t || f.land[0])) { q = x; break; } row.push((Math.atan2(q[1], q[2]) * 57.29578).toFixed(1)); }
  console.log(la + '\t' + ev + '\t' + row.join(' '));
}
