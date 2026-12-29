// 7b2q6: rec640.js with eight more: file.nf, one f32 row (36 wide) a man not forced on an infielder's grounder, under two out (build640.py's hook). Draws nothing.
//   play outs occ i pos x y T0 ev la sp L v vb | F F8 seen go choice m1 s0 carry judge dive near | end code park | est open up ran xfer thr cov run
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS'], CO = ['GO', 'FC', 'DP', '1B', 'E'];
module.exports = function (B3) { if (B3.rec640) { require('../r24-07b2r2/rec50.js')(B3); return; } B3.rec640 = 1; require('../r24-07b2r2/rec50.js')(B3); // the levers are put in down that chain
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'nf'), 'w'), F = B3.ball, was = F.inPlay; let n = 0, all = [], hold = []; const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; }; process.on('exit', flush);
  B3.hook640 = (r) => { hold.push(r); };
  F.inPlay = function (g, c, st) { n++; hold = []; const T = g.teams[g.half], outs = g.outs, vb = T.inp[T.lineup[T.spot]].run.speed, occ = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), park = g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1, o = was(g, c, st); if (o.foul) return o;
    for (const h of hold) all.push(n, outs, occ, h.i, PO.indexOf(h.pos) + 1, h.p[0], h.p[1], h.T0, c.ev, c.la, o.sp, c.L ? 1 : 0, h.v, vb, h.F, h.F8, h.seen, h.go, h.choice, h.m1, h.s0, h.carry, h.judge, h.dive, h.near, o.runners[h.i] === null || o.runners[h.i] === undefined ? -1 : o.runners[h.i], CO.indexOf(o.code), park, h.est === undefined ? NaN : h.est, h.open === undefined ? -1 : h.open, h.up, h.ran, h.xfer, h.thr, h.cov, h.run);
    if (all.length > 40000) flush(); return o; }; };
