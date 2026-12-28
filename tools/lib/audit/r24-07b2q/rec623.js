// 7b2q (623): beside rec50.js's files, file.gb: one f32 row (42 wide) for every low ball an infielder, the pitcher or the catcher has with a man on first and under two out. Needs build98.py's hook. Nothing is drawn.
//   COLS: play outs occ pos x y T0 ev la sp L inning diff | m1 m2 m3 m4 (seconds to spare at each base, nan if none there to be had) | two2 two3 two4 (the relay's over the batter, the turn at its middle) | choice(base) firstOut nOuts code(0 GO 1 FC 2 DP 3 1B 4 E 5 else) end1 end2 end3(-1 none) | vb v1 v2 v3 | ran dive carry2 carry3 carry4 carry1 | park t1ready tb armSeen spare
const fs = require('fs'), W = 42, PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'], CO = ['GO', 'FC', 'DP', '1B', 'E'];
module.exports = function (B3) {
  if (B3.rec623) { require('../r24-07b2r2/rec50.js')(B3); return; } B3.rec623 = 1; require('../r24-07b2r2/rec50.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'gb'), 'w'), F = B3.ball, was = F.inPlay; let n = 0, all = [], hold = null; const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; }; process.on('exit', flush);
  B3.hook623 = (r) => { hold = r; };
  F.inPlay = function (g, c, st) {
    n++; hold = null; const T = g.teams[g.half], outs = g.outs, v = (i) => g.bases[i] ? T.inp[g.bases[i].id].run.speed : NaN, sp = [T.inp[T.lineup[T.spot]].run.speed, v(0), v(1), v(2)], occ = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), diff = g.score ? g.score[g.half] - g.score[1 - g.half] : NaN, inn = g.inning, park = g.park ? B3.teams.list.findIndex((t) => t.park === g.park) : -1, o = was(g, c, st), h = hold;
    if (o.foul || !h || outs > 1 || !(occ & 1)) return o; const ev = o.script.events, no = ev.filter((e) => e.e === 'out').length, r = o.runners, k = CO.indexOf(o.code);
    const row = [n, outs, occ, PO.indexOf(h.pos) + 1, h.p[0], h.p[1], h.T0, c.ev, c.la, o.sp, c.L ? 1 : 0, inn, diff, ...h.m, ...h.two, h.choice, r.some((e, i) => e === 0 && i + 2 === h.choice) || (h.choice === 1 && o.code === 'GO') ? 1 : 0, no, k < 0 ? 5 : k, ...[0, 1, 2].map((i) => (r[i] === null || r[i] === undefined ? -1 : r[i])), ...sp, h.ran, h.dive, ...h.carry, park, h.ready, h.tb, h.arm, 0];
    if (row.length !== W) throw new Error('width ' + row.length); all.push(...row); if (all.length > 40000) flush(); return o; };
};
