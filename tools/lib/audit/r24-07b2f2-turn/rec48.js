// 7b2f2 (548): 7b2f's records (r24-07b2f-reach/rec43.js) and beside them file.hit, one f32 row (30 wide) for each hit an outfielder picks up, read from the play itself: what became of the batter and every runner, and the angle between the fielder's run and each base.
//   COLS: code(1 2 3 bases) ev la sp(+ right field) L park(-1 none) who(7 8 9) t x y sx sy outs | r1 r2 r3 (0 nobody, else his sprint speed) | t1 t2 t3 (where each ends: 0 out, 1 to 4; -1 nobody) | bTo vb | a2 a3 a4 | err | outBase(0 none) | thrown(base thrown at, 0 none) | going | ready(the throw's start, as the script has it)  spare
const fs = require('fs'), W = 30, OF = { LF: 7, CF: 8, RF: 9 }, D = 180 / Math.PI;
module.exports = function (B3) {
  if (B3.rec48) { require('../r24-07b2f-reach/rec43.js')(B3); return; } B3.rec48 = 1; require('../r24-07b2f-reach/rec43.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'hit'), 'w'), buf = new Float32Array(W * 4096), was = B3.ball.inPlay, bs = B3.data.FIELD.bases; let n = 0; const flush = () => { fs.writeSync(fd, Buffer.from(buf.buffer, 0, n * W * 4)); n = 0; }; process.on('exit', flush);
  B3.ball.inPlay = function (g, c, st) {
    const T = g.teams[g.half], R = g.bases.map((r) => (r ? T.inp[r.id].run.speed : 0)), outs = g.outs, vb = T.inp[T.lineup[T.spot]].run.speed, o = was(g, c, st), k = { '1B': 1, '2B': 2, '3B': 3 }[o.code];
    if (o.foul || !k || !OF[o.fielder] || !o.script) return o;
    const e = o.script.events.find((x) => x.e === 'field'), th = o.script.events.find((x) => x.e === 'throw'), ou = o.script.events.find((x) => x.e === 'out'); if (!e) return o;
    // the ball where he had it: the script's ball at that instant; his start: the first point of his track
    const s = o.script.fielders[o.fielder][0].slice(1, 3); let p = null; for (const q of o.script.ball) { if (q[0] <= e.t + 1e-6) p = q; else break; }
    const go = [p[1] - s[0], p[2] - s[1]], an = (b) => { const h = [bs[b][0] - p[1], bs[b][1] - p[2]], m = Math.hypot(...go) * Math.hypot(...h); return m < 1e-6 ? 0 : Math.acos(Math.max(-1, Math.min(1, (go[0] * h[0] + go[1] * h[1]) / m))) * D; };
    const run = o.runners || [null, null, null];
    buf.set([k, c.ev, c.la, o.sp, c.L ? 1 : 0, g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1, OF[o.fielder], e.t, p[1], p[2], s[0], s[1], outs, ...R, ...run.map((x) => (x === null || x === undefined ? -1 : x)), o.batter, vb, an(2), an(3), an(0), o.err ? 1 : 0, ou ? ou.base : 0, th ? th.base : 0, st && st.length ? 1 : 0, th ? th.t : -1, 0].slice(0, W), W * n); if (++n === 4096) flush(); return o; };
};
