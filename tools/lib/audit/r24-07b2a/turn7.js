// 7b2a: where a ball sent off the bat at each direction ends (picked up at 130 ft, or down), through our own flight, for the steering rule's `turn`.   node turn7.js  -> launch, then the end for -50..50 by 5
const B3 = require('../../load').loadCore(); const S = { low: process.argv[2] ? JSON.parse(process.argv[2]) : null }; B3.tune.BALL.low = S.low;
for (const la of [-30, -10, -4, 0, 4, 8, 12, 16, 24, 40, 60]) {
  const row = []; const ev = la < 8 ? 90 : la < 40 ? 93 : 85;
  for (let p = -60; p <= 60; p += 5) { const f = B3.ball.flight({ ev, la, sp: p, pull: p, L: true, aa: la < 10 ? 6.5 : la < 25 ? 8.5 : 10.6, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }, null); let q = f.pts[f.pts.length - 1]; for (const x of f.pts) if (la < 10 ? x[4] >= 130 : f.land && x[0] >= (f.land.t || f.land[0])) { q = x; break; } row.push((Math.atan2(q[1], q[2]) * 57.29578).toFixed(1)); }
  console.log(la + '\t' + row.join(' '));
}
