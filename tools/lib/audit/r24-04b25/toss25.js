// MLB's own balls through a copy's flight and field, in its 28 parks (not Montreal, not New Mexico), bases empty, average players (state.md 521).
//   node toss25.js COPY ARM.json BALLS.f32 (ev la direction-to-come-down pull+ aa L) OUT.f32 PART PARTS [DRAWS]   OUT rows of 20: index, ball.js's code, who (0 to 8), seconds when caught or picked up, its x y, landing feet seconds direction,
//   wall seconds and height (0: not reached), the fence's feet there, over the fence, who caught it (1), the outfielders' spots (6: LF CF RF)
//   The direction off the bat is solved so that the average ball comes down where MLB's was fielded (mballs.js); then the ball gets the game's own draws.
'use strict'; const fs = require('fs'), path = require('path'), [copy, arm, inn, out, part, parts, draws] = process.argv.slice(2), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
const { loadCore } = require(path.resolve(copy, 'tools/lib/load.js')), { gameAt } = require(path.resolve(copy, 'tools/replay.js')), B3 = loadCore(), J = JSON.parse(fs.existsSync(arm) ? fs.readFileSync(arm, 'utf8') : arm);
for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; if (o === undefined || (!(l in o) && !process.env.ANY)) throw new Error('no lever ' + k); o[l] = J[k]; }
const G = [gameAt(B3, 'R', 'toss'), gameAt(B3, 'L', 'toss-L')], b = fs.readFileSync(inn), X = new Float32Array(b.buffer, b.byteOffset, b.length / 4), n = X.length / 5, K = +(draws || 1), W = 20, D = 180 / Math.PI, P = B3.teams.list.filter((t) => t.city !== 'Montreal' && !(t.park.elevation > 5000)).map((t) => t.park), rows = [], LJ = +(process.env.LAJIT || 0); // LAJIT: degrees one SD the ball's real launch differs from the recorded one
if (P.length !== 28) throw new Error('parks ' + P.length);
for (let i = +part; i < n; i += +parts) {
  const [ev, la, p, aa, L] = X.subarray(5 * i, 5 * i + 5), g = G[L]; let s = p; const c0 = { ev, la, sp: 0, pull: 0, L: !!L, aa, spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 };
  if (la > 4) for (let k = 0; k < 4; k++) { c0.pull = s; c0.sp = L ? s : -s; const q = B3.ball.flight(c0), e = q.land || q.hr; if (!e) break; s += 0.7 * (p - Math.atan2(e.x, e.y) * D * (L ? 1 : -1)); }
  for (let d = 0; d < K; d++) {
    g.park = P[(i + 7 * d) % 28]; g.bases = [null, null, null]; g.outs = 0; const r = g.rng = B3.rng.create('t' + i + ':' + d), z = (q) => B3.rng.create(q + i + ':' + d).normal(0, 1);
    const la1 = LJ && la > 4 ? la + LJ * z('l') : la, c = { ev, la: la1, sp: L ? s : -s, pull: s, L: !!L, aa, spinZ: r.normal(0, 1), airZ: r.normal(0, 1), dragZ: z('d'), cutZ: z('c') }; if (process.env.WINDSD) { c.windZ = z('w'); c.crossZ = z('x'); }
    const f = B3.ball.flight(c, g.park), q = B3.ball.inPlay(g, c, null); if (q.foul) { rows.push([i, 0, ...Array(W - 2).fill(0)]); continue; }
    const E = q.script.events, F = q.script.fielders, e = E.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), t = e ? e.t : 0, w = q.fielder && F[q.fielder], ln = f.land || f.hr || { x: 0, y: 0, t: 0, r: 0 };
    let at = [0, 0]; if (w) for (const v of w) if (v[0] <= t + 1e-6) at = [v[1], v[2]];
    const dg = Math.atan2(ln.x, ln.y) * D, sp = (k) => F[k][0].slice(1);
    rows.push([i, CODE.indexOf(q.code), PO.indexOf(q.fielder), t, at[0], at[1], Math.hypot(ln.x, ln.y), ln.t, dg, f.wall ? f.wall.t : 0, f.wall ? f.wall.h : 0, B3.data.fenceAt(dg, g.park), f.hr ? 1 : 0, q.caught ? 1 : 0, ...sp('LF'), ...sp('CF'), ...sp('RF')]);
  }
}
fs.writeFileSync(out, Buffer.from(Float32Array.from(rows.flat()).buffer));
