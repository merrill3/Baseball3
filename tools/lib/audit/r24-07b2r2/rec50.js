// 7b2r2 (550): beside rec49.js's files, file.lead: one f32 row (12 wide) for every runner on base at a ball in play, and file.steal: this season's steals and pickoffs, and how often the steal's odds were read with the new lead on and off and came out different (must be 0); ask, go, fast, two by base (0 unused, 1 first, 2 second): times the lead runner's odds were read, the chances of going summed (manager.js's own rule), his sprint speed summed, how many with two out.
//   COLS: play(as in file.run) from | release contact: feet off the base (release: contact less his walk) | going(he left with the pitch) forced balls strikes outs speed extra(his Baserunning's feet) spare
const fs = require('fs'), W = 12;
module.exports = function (B3) {
  if (B3.rec50) { require('../r24-07b2r/rec49.js')(B3); return; } B3.rec50 = 1; require('../r24-07b2r/rec49.js')(B3);
  const base = process.env.OUT.replace(/f32$/, ''), fd = fs.openSync(base + 'lead', 'w'), F = B3.ball, was = F.inPlay, B = () => B3.tune.BALL; let n = 0, all = [];
  const C = { tries: [0, 0, 0, 0], safe: [0, 0, 0, 0], read: 0, differ: 0, goersRead: 0, goersDiffer: 0, ask: [0, 0, 0], go: [0, 0, 0], fast: [0, 0, 0], two: [0, 0, 0] };
  const flush = () => { if (all.length) fs.writeSync(fd, Buffer.from(Float32Array.from(all).buffer)); all = []; };
  process.on('exit', () => { flush(); fs.writeFileSync(base + 'steal', JSON.stringify(C)); });
  F.inPlay = function (g, c, st) {
    n++; const b = g.bases, f = [!!b[0], !!(b[0] && b[1]), !!(b[0] && b[1] && b[2])];
    if (b[0] || b[1] || b[2]) { const R = F.offense(g, null, g.pitch, null).runners, CL = B().contactLead, bt = g.teams[g.half];
      for (let i = 0; i < 3; i++) if (b[i]) { const walk = CL && CL.walk[i] !== undefined ? CL.walk[i] : B().shuffleV * 0.4, go = !!(st && st.some((s) => s.from === i));
        all.push(n, i + 1, R[i].s0 - walk, R[i].s0, go ? 1 : 0, f[i] ? 1 : 0, g.balls, g.strikes, g.outs, R[i].run.speed, bt.inp[b[i].id].run.lead || 0, 0); }
      if (st && st.length) { const x = F.offense(g, st, g.pitch, null).runners.map((r) => r && r.going ? r.s0 : 0), was2 = B().contactLead; B().contactLead = was2 ? null : TEST; const y = F.offense(g, st, g.pitch, null).runners.map((r) => r && r.going ? r.s0 : 0); B().contactLead = was2; C.goersRead++; if (x.join() !== y.join()) C.goersDiffer++; }
      if (all.length > 60000) flush(); }
    return was(g, c, st); };
  const TEST = { at: [13.5, 17.2], per: [1, 1], walk: [2.5, 2.3] }, wasO = F.stealOdds, wasS = F.steal;
  F.stealOdds = function (g, from, err) { const p = wasO(g, from, err), Q = B3.tune.CPU.steal, sp = g.teams[g.half].inp[g.bases[from - 1].id].run.speed; C.ask[from]++; C.fast[from] += sp; if (g.outs === 2) C.two[from]++; if (p >= Q.min[from - 1]) C.go[from] += Q.rate[from - 1] * Math.min(1, (p - Q.min[from - 1]) / (Q.full[from - 1] - Q.min[from - 1])) * (g.outs === 2 ? Q.twoOut : 1) * Math.exp(Q.green * (sp - B3.tune.RUN.speed)); if (C.read++ % 20 === 0) { const k = B().contactLead; B().contactLead = k ? null : TEST; if (wasO(g, from, err) !== p) C.differ++; B().contactLead = k; } return p; };
  F.steal = function (g, from, pitch) { const ok = wasS(g, from, pitch); C.tries[from]++; if (ok) C.safe[from]++; return ok; };
};
