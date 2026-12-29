// 7b2q10: rec642.js's file.nf (its first lines name the 40 columns) with two more, his Daring and the build's own chance, from hook656.py's hook, and the levers (tweak.js). Draws nothing.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS'], CO = ['GO', 'FC', 'DP', '1B', 'E'];
module.exports = function (B3) { require('../r24arch/tweak.js')(B3); if (B3.hook656) return;
  const fd = fs.openSync(process.env.OUT, 'w'), F = B3.ball, was = F.inPlay; let n = 0, all = [], hold = []; const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; }; process.on('exit', flush);
  B3.hook656 = { row: (r) => hold.push(r) };
  F.inPlay = function (g, c, st) { n++; hold = []; const T = g.teams[g.half], outs = g.outs, vb = T.inp[T.lineup[T.spot]].run.speed, occ = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), park = g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1, o = was(g, c, st); if (o.foul) return o;
    const no = o.script.events.filter((e) => e.e === 'out').length;
    for (const h of hold) all.push(n, outs, occ, h.i, PO.indexOf(h.pos) + 1, h.p[0], h.p[1], h.T0, c.ev, c.la, o.sp, c.L ? 1 : 0, h.v, vb, h.F, h.F8, h.seen, h.go, h.choice, h.m1, h.s0, h.carry, h.judge, h.dive, h.near, o.runners[h.i] === null || o.runners[h.i] === undefined ? -1 : o.runners[h.i], CO.indexOf(o.code), park, h.est, h.open, h.up, h.ran, h.xfer, h.thr, h.cov, h.run, +String(h.id).replace(/\D/g, ''), h.sdir, h.br, no, h.daring, h.p3);
    if (all.length > 40000) flush(); return o; }; };
