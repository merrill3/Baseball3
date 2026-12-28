// 7b2f6j (615): why the bench reads our own balls low: each low ball of a season thrown again on the spot in the same game (own dice, the season itself unchanged), K times each: 0 as it was, new dice; 1 every fielder average; 2 only the infield's first steps average; 3 only their legs; 4 average and the ball's own spin and drag drawn again; 5 as 0 with the point aimed as tossp.js does; 6 as 5, average, new draws.   Row: ev la as-played through, then through of K for each (10 wide, last: park)
const fs = require('fs'), D = 180 / Math.PI, K = 2, OUTS = { LF: 1, CF: 1, RF: 1 };
module.exports = function (B3) {
  const J = JSON.parse(process.env.LEVERS); for (const k in J) { const p = k.split('.'), l = p.pop(); let o = B3.tune; for (const x of p) o = o[x]; o[l] = J[k]; }
  if (B3.rec7) return; B3.rec7 = 1; const R = [], was = B3.ball.inPlay, V = B3.tune.RUN.speed, id = new Map(B3.teams.list.map((t, i) => [t.park, t.city === 'Montreal' || t.park.elevation > 5000 ? -1 : i])); let n = 0;
  const at = (p, r) => { for (let k = 1; k < p.length; k++) if (p[k][4] >= r) return p[k]; return p[p.length - 1]; };
  B3.ball.inPlay = function (g, c, st) {
    const o = was(g, c, st), keep = g.rng, r9 = B3.see66; if (o.foul || c.la >= 9.5 || (n++ % 2)) return o; const f = g.teams[1 - g.half], real = f.inp, thru = (z) => !!OUTS[z.fielder], pk = id.get(g.park); if (pk === undefined || pk < 0) return o; const row = [c.ev, c.la, thru(o) ? 1 : 0];
    const mix = (fn) => { const m = Object.assign({}, real); for (const z of ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF']) { const i = z === 'P' ? f.pitcher : f.byPos[z], q = real[i]; if (q) m[i] = Object.assign({}, q, fn(q)); } return m; };
    const step = (q) => ({ fld: Object.assign({}, q.fld, { react: undefined, first: 1 }) }), leg = (q) => ({ fld: Object.assign({}, q.fld, { route: B3.tune.FLD.route }), run: Object.assign({}, q.run, { speed: V }) }), all = (q) => ({ fld: Object.assign({}, q.fld, { react: undefined, first: 1, route: B3.tune.FLD.route }), run: Object.assign({}, q.run, { speed: V }) });
    const e = o.script && o.script.events.find((x) => x.e === 'field' || x.e === 'catch' || x.e === 'stop'), F = B3.ball.flight(c, g.park).pts, t = e ? e.t : 0; let h = F[F.length - 1]; for (const v of F) if (v[0] >= t - 1e-6) { h = v; break; }
    const want = Math.atan2(h[1], h[2]) * D, far = Math.min(200, Math.max(30, Math.hypot(h[1], h[2]))), c0 = Object.assign({}, c, { spinZ: 0, cutZ: 0, dragZ: 0, airZ: 0 }); let s = c.sp;
    const sg = (() => { const a = Math.atan2(...at(B3.ball.flight(Object.assign({}, c0, { sp: 5, pull: c.L ? 5 : -5 })).pts, 100).slice(1, 3)); return a > 0 ? 1 : -1; })(); for (let k = 0; k < 4; k++) { c0.sp = s; c0.pull = c.L ? s : -s; const q = at(B3.ball.flight(c0).pts, far); s += 0.8 * sg * (want - Math.atan2(q[1], q[2]) * D); }
    const fresh = (x) => Object.assign({}, x, { spinZ: g.rng.normal(0, 1), airZ: g.rng.normal(0, 1), dragZ: g.rng.normal(0, 1), cutZ: g.rng.normal(0, 1) }), aim = Object.assign({}, c, { sp: s, pull: c.L ? s : -s });
    const W = [[null, 0, c], [all, 0, c], [step, 0, c], [leg, 0, c], [all, 1, c], [null, 1, aim], [all, 1, aim]];
    W.forEach((w, m) => { let a = 0; if (w[0]) f.inp = mix(w[0]); for (let k = 0; k < K; k++) { g.rng = B3.rng.create('r7' + n + ':' + m + ':' + k); const z = was(g, w[1] ? fresh(w[2]) : w[2], null); a += z.foul ? 0 : thru(z) ? 1 : 0; } f.inp = real; row.push(a / K); });
    g.rng = keep; B3.see66 = r9; R.push(...row, pk); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT, Buffer.from(Float32Array.from(R).buffer)));
};
