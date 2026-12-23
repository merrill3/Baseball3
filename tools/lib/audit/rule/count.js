// A season's strikes by count (R2.4 step 4b). season.js stores it as "count" in a season's file, from pitchladder.js's rows:
//   n, zone, swing, chase, zswing, cstake: [balls x 3 + strikes]   pitches; % in the zone, swung at, swung at outside and inside it, taken pitches called strikes
//   fps      first-pitch strikes: % of 0-0 pitches that are neither a ball nor a hit batter
//   bb_sd, fps_sd, zone_sd   the spread between pitchers of 100+ batters of BB %, first-pitch strikes and zone %, chance taken out (arsenal.js's spread)
'use strict';
const spread = (list) => { if (list.length < 10) return null; const p = list.map((x) => x[0] / x[1]), m = p.reduce((a, x) => a + x, 0) / p.length, v = p.reduce((a, x) => a + (x - m) ** 2, 0) / (p.length - 1); return 100 * Math.sqrt(Math.max(0, v - p.reduce((a, x, i) => a + x * (1 - x) / list[i][1], 0) / p.length)); };
function read(rows) {
  const c = Array.from({ length: 12 }, () => ({ n: 0, z: 0, sw: 0, ozsw: 0, take: 0, cs: 0 })), P = {}; let first = 0;
  for (const r of rows) {
    const x = c[3 * +r.c[0] + +r.c[2]], z = r.zone === 1 ? 1 : 0, p = P[r.pid] || (P[r.pid] = { n: 0, z: 0, bf: 0, bb: 0, f: 0, fs: 0 });
    x.n++; x.z += z; x.sw += r.swing; if (!z) x.ozsw += r.swing; if (!r.swing) { x.take++; if (r.res === 'C') x.cs++; }
    p.n++; p.z += z; if (r.pa) { p.bf++; p.bb += r.bb; } if (r.c === '0-0') { p.f++; if (r.res !== 'B' && r.res !== 'H') { p.fs++; first++; } }
  }
  const of = (a, b) => c.map((x) => 100 * a(x) / b(x)), q = Object.values(P).filter((p) => p.bf >= 100);
  return { n: c.map((x) => x.n), zone: of((x) => x.z, (x) => x.n), swing: of((x) => x.sw, (x) => x.n), chase: of((x) => x.ozsw, (x) => x.n - x.z), zswing: of((x) => x.sw - x.ozsw, (x) => x.z), cstake: of((x) => x.cs, (x) => x.take),
    fps: 100 * first / c[0].n, bb_sd: spread(q.map((p) => [p.bb, p.bf])), fps_sd: spread(q.map((p) => [p.fs, p.f])), zone_sd: spread(q.map((p) => [p.z, p.n])) };
}
module.exports = { read };
