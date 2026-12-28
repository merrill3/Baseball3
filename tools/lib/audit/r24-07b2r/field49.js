// 7b2r (549), Part 2.6 and 2.7: MLB's own singles and doubles that an outfielder had with a runner on (mlb.py, hits49.py), through our outfield and OUR OWN runner's rule: ball.js's hit() itself, with the real outs, bases and sprint speeds, nobody in the infield to stop it (field.js of 7b2f2b, its toss). Needs copy49.sh's copy.
//   node field49.js COPY ARM.json|{levers} IN.f32 OUT.f32 PART PARTS [DRAWS]     IN rows of 12: ev la direction+right L outs far speed1 speed2 speed3 batterspeed hits(1 single 2 double) spare
//   OUT rows of 24, one for each decision (rec49.js's): i draw from nb | est dare true atnb atprev t0 s0 v0 sk airm(his best fielder's seconds to spare on the catch, as it was) ball tp ready px py sx sy pos arm end
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out, part, parts, draws] = process.argv.slice(2), W = 24;
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.existsSync(arm) ? fs.readFileSync(arm, 'utf8') : arm);
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 12, K = +(draws || 1), D = 180 / Math.PI, P = B3.teams.list.filter((t) => t.city !== 'Montreal' && !(t.park.elevation > 5000)).map((t) => t.park), T = B3.tune, B = T.BALL, F = B3.ball, OF = ['LF', 'CF', 'RF'], rows = [];
const BEND = +(process.env.BEND || 0);
const PLAIN = !!process.env.PLAIN; // no draws, everyone on his average spot, the average park: what a ball is by itself, to sort balls by without ours or MLB's luck in it
if (P.length !== 28) throw new Error('parks ' + P.length);
const at = (pts, r) => { for (let k = 1; k < pts.length; k++) if (pts[k][4] >= r) return pts[k]; return pts[pts.length - 1]; }, base = (k) => B3.data.FIELD.bases[k % 4], ds = (a, c) => Math.hypot(a[0] - c[0], a[1] - c[1]), ang = (a, c) => { const m = Math.hypot(...a) * Math.hypot(...c); return m < 1e-6 ? NaN : Math.acos(Math.max(-1, Math.min(1, (a[0] * c[0] + a[1] * c[1]) / m))) * D; };
for (let i = +part; i < n; i += +parts) {
  const [ev, la, p, L, outs, far, v1, v2, v3, vb, nh] = X.subarray(12 * i, 12 * i + 12), g = G[L]; let s = L ? p : -p; const c0 = { ev, la, sp: 0, pull: 0, L: !!L, aa: 9, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }, want = L ? p : -p;
  for (let k = 0; k < 4; k++) { c0.pull = s; c0.sp = L ? s : -s; const q = at(F.flight(c0).pts, Math.max(110, far)); s += 0.8 * (want - Math.atan2(q[1], q[2]) * D * (L ? 1 : -1)); }
  for (let d = 0; d < K; d++) {
    const run = g.teams[g.half].lineup, spot = g.teams[g.half].spot, N = g.teams[g.half].inp, put = (k, v) => { const id = run[(spot + 9 - k) % 9]; N[id] = Object.assign({}, N[id], { run: Object.assign({}, N[id].run, { speed: v }) }); return { id }; };
    put(0, vb); g.park = P[(i + 7 * d) % 28]; g.bases = [v1 > 0 ? put(1, v1) : null, v2 > 0 ? put(2, v2) : null, v3 > 0 ? put(3, v3) : null]; g.outs = outs; const r = g.rng = B3.rng.create('t' + i + ':' + d), z = (q) => B3.rng.create(q + i + ':' + d).normal(0, 1);
    const c = { ev, la, sp: L ? s : -s, pull: s, L: !!L, aa: 9, spinZ: r.normal(0, 1), airZ: r.normal(0, 1), dragZ: z('d'), cutZ: z('c') }, f = F.flight(c, g.park); if (!f.fair || f.hr) continue;
    const A = F.defense(g, L ? 'L' : 'R'), Q = {}; for (const o in A) { if (o !== 'C') { const q = B.spot[OF.includes(o) ? 'of' : 'inf']; A[o].at = [A[o].at[0] + q * F.spread(g), A[o].at[1] + q * F.spread(g)]; } if (OF.includes(o)) Q[o] = A[o]; }
    const inAir = !f.land || f.land.r > 40 || la >= 10, bc = inAir ? F.bestCatch(f, Q) : null, ground = !f.land || f.land.r < 110 || la < 10, pen = {}; let am = bc ? bc.margin : -Infinity; if (bc && bc.margin > -0.4) pen[bc.fd.pos] = bc.margin < 0 ? B.getUp : 0.3;
    // a ball ours would have caught easily fell in MLB: his man wasn't there. It is let through as a miss (the .3 s), as the game does; am is held at 0 then
    const got = F.firstToBall(f, Q, pen, ground ? B.infield : 0), R = []; B3.hook49 = (q) => R.push(q); const o = F.hit(g, c, f, A, F.offense(g, null, null, c), new F.Script(A), got, inAir && !ground, Math.min(am, 0));
    for (const q of R) rows.push([i, d, q.from, q.nb, q.est, q.dare, q.true, q.atnb, q.atprev, q.t0, q.s0, q.v0, q.sk, am, q.ball, q.tp, q.ready, ...q.p, ...q.at, OF.indexOf(q.pos) + 7, q.arm, o.runners[q.from - 1]]);
  }
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows.flat()).buffer));
