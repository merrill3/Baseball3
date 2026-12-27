// 7b2f2: MLB's own low balls through a copy's field, average fielders, each batter at his own sprint speed (from 7b2f's toss.js).   node toss.js COPY ARM.json|{levers} LOW.f32 OUT.f32 PART PARTS [DRAWS]
//   LOW rows of 8 (prep.py): ev la direction+right aa L bases feet sprint. The ball leaves so that the plain ball lies on MLB's written direction at MLB's written distance (110 ft at least); then it gets the game's own draws.
//   OUT rows of 20: index, ball.js's code, who, seconds and x y where the ball was had, direction written, his start x y, feet from there, seconds the ball is back at second (tag in), seconds the batter is there, wall touched at (0: no),
//   seconds the ball passes 125 and 200 ft, its direction at 130 ft, caught, bases taken, where the runner on first ended (-1 none), feet the ball would go
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out, part, parts, draws] = process.argv.slice(2), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.existsSync(arm) ? fs.readFileSync(arm, 'utf8') : arm);
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 8, K = +(draws || 1), W = 20, D = 180 / Math.PI, P = B3.teams.list.filter((t) => t.city !== 'Montreal' && !(t.park.elevation > 5000)).map((t) => t.park), rows = [], B = B3.tune.BALL, T = B3.tune;
if (P.length !== 28) throw new Error('parks ' + P.length);
const runT2 = (d, v) => v / B.accel + (d - v * v / (2 * B.accel)) / v;
const V = T.RUN.speed * T.FLD.route, runT = (d) => { if (d <= 0) return 0; const da = V * V / (2 * B.accel); return d <= da ? Math.sqrt(2 * d / B.accel) : V / B.accel + (d - da) / V; }, at = (pts, r) => { for (let k = 1; k < pts.length; k++) if (pts[k][4] >= r) return pts[k]; return pts[pts.length - 1]; };
for (let i = +part; i < n; i += +parts) {
  const [ev, la, p, aa, L, bs, far, sprint] = X.subarray(8 * i, 8 * i + 8), g = G[L]; let s = L ? p : -p; const c0 = { ev, la, sp: 0, pull: 0, L: !!L, aa, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }, want = L ? p : -p;
  for (let k = 0; k < 4; k++) { c0.pull = s; c0.sp = L ? s : -s; const q = at(B3.ball.flight(c0).pts, Math.max(110, far)); s += 0.8 * (want - Math.atan2(q[1], q[2]) * D * (L ? 1 : -1)); }
  for (let d = 0; d < K; d++) {
    const run = g.teams[g.half].lineup, me = run[g.teams[g.half].spot], N = g.teams[g.half].inp; N[me] = Object.assign({}, N[me], { run: Object.assign({}, N[me].run, { speed: sprint }) }); g.park = P[(i + 7 * d) % 28]; g.bases = [0, 1, 2].map((k) => (bs >> k) & 1 ? { id: run[(g.teams[g.half].spot + 8 - k) % 9] } : null); g.outs = bs ? (i + d) % 3 : 0; const r = g.rng = B3.rng.create('t' + i + ':' + d), z = (q) => B3.rng.create(q + i + ':' + d).normal(0, 1);
    const c = { ev, la, sp: L ? s : -s, pull: s, L: !!L, aa, spinZ: r.normal(0, 1), airZ: r.normal(0, 1), dragZ: z('d'), cutZ: z('c') }, f = B3.ball.flight(c, g.park), q = B3.ball.inPlay(g, c, null); if (q.foul) { rows.push([i, -1, ...Array(18).fill(0)]); continue; }
    const F = q.script.fielders, e = q.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), t = e ? e.t : 0; let h = f.pts[f.pts.length - 1]; for (const v of f.pts) if (v[0] >= t - 1e-6) { h = v; break; }
    const had = PO.indexOf(q.fielder), a = had >= 0 ? F[q.fielder][0].slice(1) : [0, 0], pt = [h[1], h[2]], w = Math.hypot(pt[0] - a[0], pt[1] - a[1]), wl = q.script.events.find((x) => x.e === 'wall'), pass = (r) => { for (const v of f.pts) if (v[4] >= r) return v[0]; return 99; }, dirAt = (r) => { for (const v of f.pts) if (v[4] >= r) return Math.atan2(v[1], v[2]) * D; const v = f.pts[f.pts.length - 1]; return Math.atan2(v[1], v[2]) * D; };
    // the clock: when the ball is back at second (with the tag), and when the batter is there
    const O = had >= 6, d2 = Math.hypot(pt[0], pt[1] - 90 * Math.SQRT2), ps = O ? T.POS[PO[had]] : [0, 80, .7], ch = O && Math.hypot(...pt) < Math.hypot(...a) - B.chargeFt, u = Math.min(1, Math.max(0, (d2 - 100) / (B.throwFar - 100)));
    const back = t + B.gather + ps[2] - (ch ? B.chargeGain : 0) + .05 + d2 / (ps[1] * 1.4666667 * (1 - (1 - B.ofEffort) * Math.max(0, 1 - d2 / B.throwFar)) * (B.throwShort + (B.throwLong - B.throwShort) * u)) + B.tag, bat = B.batterBox - B.boxPer * (sprint - T.RUN.speed) - (L ? B.lefty : 0) + runT2(180, sprint) + B.turn;
    rows.push([i, CODE.indexOf(q.code), had, t, h[1], h[2], q.sp, a[0], a[1], w, back, bat, wl && wl.t < t ? wl.t : 0, pass(125), pass(200), dirAt(130), q.caught ? 1 : 0, ['1B', '2B', '3B', 'HR'].indexOf(q.code) + 1, q.runners && q.runners[0] !== null && q.runners[0] !== undefined ? q.runners[0] : -1, f.pts[f.pts.length - 1][4]]);
  }
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows.flat()).buffer));
