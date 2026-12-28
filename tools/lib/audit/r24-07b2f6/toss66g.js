// 7b2f (543): r24-07b2f/toss.js, with how far to aim taken as given and each ball given by prep43.py; and the pitcher among those asked.   GEN=40 (env): generated teams in the field in turn, not the average pair.   node toss43.js COPY ARM.json|{levers} IN.f32 OUT.f32 PART PARTS [DRAWS]
//   LOW rows of 7 (prep.py): ev la direction+right aa L bases feet. The ball leaves so that the plain ball lies on MLB's written direction at MLB's written distance (the first 110 ft at least); then it gets the game's own draws.
//   OUT rows of 20: index, ball.js's code, who, seconds and x y where the ball was had, direction written, who is asked (Savant's way: whoever had it or came nearest, an infielder), his start x y, feet he had to go, seconds he had, that point x y, his seconds to spare, foul, dive, went through the air (1), bases taken, which draw of the ball (0 up; it's played with (index + draw) % 3 out if a runner is on; before 7b2h4 always written 0)
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out, part, parts, draws] = process.argv.slice(2), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.existsSync(arm) ? fs.readFileSync(arm, 'utf8') : arm);
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
const NG = +(process.env.GEN || 0), genAt = (bats, seed) => { const TT = require(path.resolve(copy, 'tools/lib/testteams.js')), g = B3.game.create(Object.assign(TT.generatedPair(B3, B3.rng.create(seed)), { type: 'regular', rng: B3.rng.create(seed) })); let d = g.pending, k = 0; while (!(d.kind === 'swing' && B3.pitch.who(g).bats === bats)) { if (++k > 400) throw new Error('no batter'); d = B3.game.answer(g, d.kind === 'swing' ? { swing: false } : B3.manager.cpu[d.kind](d, g)); } return g; };
const GG = NG ? ['R', 'L'].map((h) => Array.from({ length: NG }, (_, k) => genAt(h, 'gen' + h + k))) : null, G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 7, K = +(draws || 1), W = 28, D = 180 / Math.PI, P = B3.teams.list.filter((t) => t.city !== 'Montreal' && !(t.park.elevation > 5000)).map((t) => t.park), rows = [], B = B3.tune.BALL, T = B3.tune;
if (P.length !== 28) throw new Error('parks ' + P.length);
const V = T.RUN.speed * T.FLD.route, runT = (d) => { if (d <= 0) return 0; const da = V * V / (2 * B.accel); return d <= da ? Math.sqrt(2 * d / B.accel) : V / B.accel + (d - da) / V; }, at = (pts, r) => { for (let k = 1; k < pts.length; k++) if (pts[k][4] >= r) return pts[k]; return pts[pts.length - 1]; };
for (let i = +part; i < n; i += +parts) {
  const [ev, la, p, aa, L, bs, far] = X.subarray(7 * i, 7 * i + 7), g = GG ? GG[L][(i >> 2) % NG] : G[L]; let s = L ? p : -p; const c0 = { ev, la, sp: 0, pull: 0, L: !!L, aa, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }, want = L ? p : -p;
  for (let k = 0; k < 4; k++) { c0.pull = s; c0.sp = L ? s : -s; const q = at(B3.ball.flight(c0).pts, far); s += 0.8 * (want - Math.atan2(q[1], q[2]) * D * (L ? 1 : -1)); }
  for (let d = 0; d < K; d++) {
    B3.see66 = {}; const run = g.teams[g.half].lineup; g.park = P[(i + 7 * d) % 28]; g.bases = [0, 1, 2].map((k) => (bs >> k) & 1 ? { id: run[(g.teams[g.half].spot + 8 - k) % 9] } : null); g.outs = bs ? (i + d) % 3 : 0; const r = g.rng = B3.rng.create('t' + i + ':' + d), z = (q) => B3.rng.create(q + i + ':' + d).normal(0, 1);
    const c = { ev, la, sp: L ? s : -s, pull: s, L: !!L, aa, spinZ: r.normal(0, 1), airZ: r.normal(0, 1), dragZ: z('d'), cutZ: z('c') }, f = B3.ball.flight(c, g.park), q = B3.ball.inPlay(g, c, null); if (q.foul) { rows.push([i, ...Array(13).fill(0), 0, 1, 0, 0, 0, 0, ...Array(8).fill(0)]); continue; }
    const F = q.script.fielders, e = q.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), t = e ? e.t : 0; let h = f.pts[f.pts.length - 1]; for (const v of f.pts) if (v[0] >= t - 1e-6) { h = v; break; }
    let best = null, had = PO.indexOf(q.fielder);
    for (const pos of ['1B', '2B', '3B', 'SS']) {
      const a = F[pos][0].slice(1), rc = T.POS[pos][0];
      if (PO[had] === pos) { const w = Math.hypot(h[1] - a[0], h[2] - a[1]); best = [had, a, w, h[0], h[1], h[2], h[0] - rc - runT(w - B.glove)]; break; }
      for (const v of f.pts) { if (v[4] > 185) break; if (v[3] > 8 || v[4] < 45) continue; const w = Math.hypot(v[1] - a[0], v[2] - a[1]), m = v[0] - rc - runT(w - B.glove); if (!best || m > best[6]) best = [PO.indexOf(pos), a, w, v[0], v[1], v[2], m]; }
    }
    best = best || [-1, [0, 0], 99, 0, 0, 0, -9];
    rows.push([i, CODE.indexOf(q.code), had, t, h[1], h[2], (B3.see66 || {}).tb || 0, best[0], ...best[1], best[2], best[3], best[4], best[5], (B3.see66.go || 0), 0, e && e.dive ? 1 : 0, (B3.see66.how || 0), ['1B', '2B', '3B', 'HR'].indexOf(q.code) + 1, d, ...['1B', '2B', '3B', 'SS'].flatMap((z) => F[z][0].slice(1, 3))]);
  }
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows.flat()).buffer));
