// 636b: beside rec636.js's files, file.ldr: one f32 row (18 wide) for every lead asked to tag up. Draws nothing that lasts: the generator is put back after the second asking.
//   COLS: play from occ outs pos dist speed | p (the exact chance that he goes: his seconds as he sees them, his ask, his error's spread) sees ask sd clean | go goOther (the same asking, same draws, with the runner-behind rule the other way) | how he came to this base (0 new to our eyes there, 1 went up behind a lead, 2 tagged up as the lead, 3 any other way since the last ball in play) | park inn diff
const fs = require('fs'), W = 18, PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
const cdf = (z) => { const t = 1 / (1 + 0.2316419 * Math.abs(z)), q = Math.exp(-z * z / 2) / 2.5066282746 * t * (0.31938153 + t * (-0.356563782 + t * (1.781477937 + t * (-1.821255978 + t * 1.330274429)))); return z > 0 ? 1 - q : q; };
module.exports = function (B3) {
  if (B3.rec636b) { require('./rec636.js')(B3); return; } B3.rec636b = 1; require('./rec636.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'ldr'), 'w'), F = B3.ball, was = F.inPlay, wasT = F.tagup, C = B3.manager.cpu, ask = C.tagup, seen = new WeakMap(), how = new WeakMap(); let n = 0, all = [];
  const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; }; process.on('exit', flush);
  F.inPlay = function (g, c, st) { n++; g.bases.forEach((r, i) => { if (!r) return; const s = seen.get(r); if (!s) how.set(r, [i, 0]); else if (s !== i + 1 && (how.get(r) || [])[0] !== i) how.set(r, [i, 3]); seen.set(r, i + 1); }); return was(g, c, st); };
  F.tagup = function (g, play, from) { const b = g.bases.slice(), ok = wasT(g, play, from); if (ok) how.set(b[from - 1], [from, 2]); if (play.trail) play.trail.forEach((d, i) => { if (d) how.set(b[i], [d - 1, 1]); }); return ok; };
  C.tagup = function (d, g) {
    const T = B3.tune.BALL, K = T.clock, r0 = g.rng.save(), a = ask(d, g), r1 = g.rng.save(), t0 = K.trail; K.trail = t0 ? undefined : { on: 'turn' }; g.rng.load(r0); const b = ask(d, g); if (g.rng.save().join() !== r1.join()) throw new Error('636b: the draws differ'); K.trail = t0; g.rng.load(r1);
    const q = F.tagupAsk(g, d.from, g.teams[d.side].inp[d.runner].run), t = F.tagTimes(g, g.play, d.from, true), m = t.tBall + T.tag - t.tRun, occ = (g.bases[0] ? 1 : 0) + (g.bases[1] ? 2 : 0) + (g.bases[2] ? 4 : 0), h = how.get(g.bases[d.from - 1]);
    all.push(n, d.from, occ, g.outs, PO.indexOf(d.fielder) + 1, d.dist, t.run.speed, cdf((m - q.ask) / q.sd), m, q.ask, q.sd, g.play.meta.clean || 0, a.go ? 1 : 0, b.go ? 1 : 0, h && h[0] === d.from - 1 ? h[1] : 3, g.park ? B3.teams.list.findIndex((x) => x.park === g.park) : -1, g.inning, g.score[g.half] - g.score[1 - g.half]); if (all.length > 20000) flush(); return a; };
};
