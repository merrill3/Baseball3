// 7b2f55 (724): every piece of the clock at first, one row of 35 floats a low ball in play (launch under 9.5, no bunt, high parks out). Draws nothing. Scratch copy c49.
// 0 ev 1 la 2 code 3 who(P0..RF8) 4 bases 5 outs 6 sprint 7 lefty 8 K666[0] 9 late 10 box 11 stop's man 12,13 pick-up x,y 14,15 his start 16 dive 17 groundBall chose(1) 18 T0 19 up 20 ran s 21 xfer 22 hurry 23 throw ft 24 throw s 25 first covered 26 tb 27 ball at first 28 carries 29 base chosen 30 margin there 31 arm mph 32 feet run 33 fumble s 34 free-run tb (no throw made: see66 is unset there)
const fs = require('fs'), CODE = ['x', 'GO', 'FO', 'LO', 'PO', 'DP', 'FC', 'E', '1B', '2B', '3B', 'HR'], PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], N = 35;
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3); if (!process.env.OUT || B3.rec55) return; B3.rec55 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const T = g.teams[g.half], v = T.inp[T.lineup[T.spot]].run.speed, bs = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), ou = g.outs; B3.K666 = B3.G675 = B3.S664 = B3.M26 = null;
    const o = was(g, c, st); if (o.foul || c.la >= 9.5 || c.bunt || high.has(g.park)) return o;
    const B = B3.tune.BALL, L = c.L ? 1 : 0, mis = c.mis !== undefined ? c.mis : Math.min(1, Math.max(0, 1 - c.ev / B.mishitTop)), late = B.mishitBox ? B.mishitBox * (mis - B.mishitMid) : 0, box = B.batterBox - B.boxPer * (v - B3.tune.RUN.speed) - (L ? B.lefty : 0);
    const s = B3.S664, r = [c.ev, c.la, CODE.indexOf(o.code), PO.indexOf(o.fielder), bs, ou, v, L, (B3.K666 || [0])[0], late, box];
    if (s) r.push(PO.indexOf(s.fd.pos), s.p[0], s.p[1], s.fd.at[0], s.fd.at[1], s.dive ? 1 : 0); else r.push(-1, 0, 0, 0, 0, 0);
    if (B3.G675) r.push(1, ...B3.G675, B3.M26 ? B3.M26[2] : 0); while (r.length < N) r.push(0);
    if (r.length !== N || r.some((x) => typeof x !== 'number' || isNaN(x))) throw new Error('row ' + r.length); R.push(...r); return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.c55', Buffer.from(Float32Array.from(R).buffer)));
};
