// 7b2r4 (561): MLB's own hits that an outfielder had, through our outfield (nobody in the infield): who has it, where and when, and all a runner reads of the ball. No clock of a throw or a runner is worked out here (clock.py does that, so one toss serves every clock).
//   node field61.js COPY ARM.json IN.f32 OUT.f32 PART PARTS DRAWS     IN rows of 7: ev la direction+right L bases feet sprint.   PLAIN=1: no draws, average spots, average park
//   OUT rows of 24: i draw who t x y sx sy wall landt landr airm(best fielder's seconds to spare on a catch) pc(chance ours catches it) pass(ball 125 ft out) c2 c3 c4(cover man there) stop hr(1: out of the park or foul: no row otherwise) charged vball ddir
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out, part, parts, draws] = process.argv.slice(2), W = 24;
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.readFileSync(arm, 'utf8')); delete J.X;
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 7, K = +draws, D = 180 / Math.PI, P = B3.teams.list.filter((t) => t.city !== 'Montreal' && !(t.park.elevation > 5000)).map((t) => t.park), B = B3.tune.BALL, F = B3.ball, OF = ['LF', 'CF', 'RF'], rows = [], PLAIN = !!process.env.PLAIN;
if (P.length !== 28) throw new Error('parks'); const at = (pts, r) => { for (let k = 1; k < pts.length; k++) if (pts[k][4] >= r) return pts[k]; return pts[pts.length - 1]; }, ds = (a, c) => Math.hypot(a[0] - c[0], a[1] - c[1]);
const base = (k) => B3.data.FIELD.bases[k % 4]; const cov = (A, k, no) => F.cover(A, k, [no]).t;
for (let i = +part; i < n; i += +parts) {
  const [ev, la, p, L, bs, far, sprint] = X.subarray(7 * i, 7 * i + 7), g = G[L]; let s = L ? p : -p; const want = s, c0 = { ev, la, sp: 0, pull: 0, L: !!L, aa: 9, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 };
  for (let k = 0; k < 4; k++) { c0.pull = s; c0.sp = L ? s : -s; const q = at(F.flight(c0).pts, Math.max(110, far)); s += 0.8 * (want - Math.atan2(q[1], q[2]) * D * (L ? 1 : -1)); }
  for (let d = 0; d < K; d++) {
    const run = g.teams[g.half].lineup, spot = g.teams[g.half].spot; g.park = PLAIN ? null : P[(i + 7 * d) % 28]; g.outs = 0; g.bases = [1, 2, 3].map((k) => (bs & (1 << (k - 1)) ? { id: run[(spot + 9 - k) % 9] } : null)); const r = g.rng = B3.rng.create('t' + i + ':' + d), z = (q) => B3.rng.create(q + i + ':' + d).normal(0, 1);
    const c = PLAIN ? Object.assign({}, c0, { pull: s, sp: L ? s : -s }) : { ev, la, sp: L ? s : -s, pull: s, L: !!L, aa: 9, spinZ: r.normal(0, 1), airZ: r.normal(0, 1), dragZ: z('d'), cutZ: z('c') }, f = F.flight(c, g.park); if (!f.fair || f.hr) { rows.push([i, d, -1, ...Array(W - 3).fill(NaN)]); continue; }
<<<<<<< HEAD
    const A = F.defense(g, L ? 'L' : 'R'), Q = {}; for (const o of OF) { const w = B.spot.of, r0 = Math.hypot(...A[o].at), u = [A[o].at[0] / r0, A[o].at[1] / r0], a1 = PLAIN ? 0 : w[0] * F.spread(g), a2 = PLAIN ? 0 : w[1] * F.spread(g); A[o].at = [A[o].at[0] + a1 * u[0] + a2 * u[1], A[o].at[1] + a1 * u[1] - a2 * u[0]]; Q[o] = A[o]; }
=======
    const A = F.defense(g, L ? 'L' : 'R'), Q = {}; for (const o of OF) { const w = B.spot.of[o] || B.spot.of, r0 = Math.hypot(...A[o].at), u = [A[o].at[0] / r0, A[o].at[1] / r0], a1 = PLAIN ? 0 : w[0] * F.spread(g), a2 = PLAIN ? 0 : w[1] * F.spread(g); A[o].at = [A[o].at[0] + a1 * u[0] + a2 * u[1], A[o].at[1] + a1 * u[1] - a2 * u[0]]; Q[o] = A[o]; }
>>>>>>> origin/claude/r24-07b2r4
    const inAir = !f.land || f.land.r > 40 || la >= 10, bc = inAir ? F.bestCatch(f, Q) : null, ground = !f.land || f.land.r < 110 || la < 10, pen = {}; let pc = 0, am = bc ? bc.margin : -9; if (bc && bc.margin > -0.4) { pc = (bc.margin >= 0.35 ? 1 : 1 / (1 + Math.exp(-(bc.margin - B.catchAt) / B.catchSd))) * (1 - F.unsure(bc, f)); pen[bc.fd.pos] = bc.margin < 0 ? B.getUp : 0.3; } if (ground && !inAir) am = -9;
    const got = F.firstToBall(f, Q, pen, ground ? B.infield : 0), fd = got.fd, pp = got.p, k = Math.max(1, got.k), a = f.pts[k - 1]; let pass = 0; for (const q of f.pts) if (q[4] >= B.infield) { pass = q[0]; break; }
    rows.push([i, d, OF.indexOf(fd.pos) + 7, got.t, pp[0], pp[1], fd.at[0], fd.at[1], f.wall && f.wall.t < got.t ? f.wall.t : 0, f.land ? f.land.t : 0, f.land ? f.land.r : 0, Math.max(-9, am), pc, pass, cov(A, 2, fd.pos), cov(A, 3, fd.pos), cov(A, 4, fd.pos), f.pts[f.pts.length - 1][4], 0, ds(pp, base(0)) < ds(fd.at, base(0)) - B.chargeFt ? 1 : 0, Math.hypot(f.pts[k][1] - a[1], f.pts[k][2] - a[2]) / Math.max(1e-3, f.pts[k][0] - a[0]), Math.atan2(pp[0], pp[1]) * D, inAir && !ground ? 1 : 0, 0]);
  }
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows.flat()).buffer));
