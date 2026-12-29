// 7b2u (658): on the copy (copy658.sh): rec614.js's files, and file.st, a line for every pitch with a runner on: the state, who goes, what became of it. And how often BALL.second's rule looks at a man already going. Draws nothing.
//   game inning half outs balls strikes lead(batting) plateapp | id1 id2 id3 (0: empty) | speed1..3 | jump1..3 | hand(L 1) pitcher club | going(bits) | the chance he saw, the true one, for the lead man who could go | result | sb cs adv (bits by base left) | wp/pb 1, sbe 2, bk/poe 4 | pa
const fs = require('fs');
module.exports = function (B3) {
  if (B3.rec658) return; B3.rec658 = 1; require('../r24-07b2r8/rec614.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'st'), 'w'); let buf = [], rows = [], G = 0, saw = null; const flush = () => { if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n'); buf = []; };
  const cpu = B3.manager.cpu, pit = cpu.pitch, steal = cpu.steal, odds = B3.ball.stealOdds, sim = B3.game.sim, look = { asked: 0, going: 0, by: {} };
  B3.hook658 = (rn, pos) => { look.asked++; if (rn.going) { look.going++; look.by[pos] = (look.by[pos] || 0) + 1; } };
  B3.ball.stealOdds = function (g, from, err) { const p = odds(g, from, err); saw = [p, odds(g, from, 0)]; return p; };
  cpu.steal = function (d, g) { saw = null; return steal(d, g); };
  cpu.pitch = function (d, g) {
    if (g.bases.some((b) => b)) {
      const T = g.teams[g.half], F = g.teams[1 - g.half], P = F.players[F.pitcher] || {}, run = g.bases.map((b) => (b ? T.inp[b.id].run : null));
      rows.push([g.log.length, [G, g.inning, g.half, g.outs, g.balls, g.strikes, g.score[g.half] - g.score[1 - g.half], T.lineup[T.spot], ...g.bases.map((b) => (b ? b.id : 0)), ...run.map((r) => (r ? r.speed.toFixed(2) : 0)), ...run.map((r) => (r ? r.jump.toFixed(3) : 0)), P.throws === 'L' ? 1 : 0, F.pitcher, T.id, (g.steal || []).reduce((s, x) => s | (1 << x.from), 0), saw ? saw[0].toFixed(3) : -1, saw ? saw[1].toFixed(3) : -1]]);
    } else rows.push([g.log.length, null]);
    saw = null; return pit.apply(this, arguments);
  };
  B3.game.sim = function (opts) {
    rows = []; G++; const g = sim.apply(this, arguments); if (opts.type !== 'regular') return g;
    rows.forEach(([at, r], i) => { if (!r) return; const E = g.log.slice(at, i + 1 < rows.length ? rows[i + 1][0] : undefined), q = E.find((e) => e.e === 'pitch'), b = (k) => E.filter((e) => e.e === k).reduce((s, e) => s | (1 << (e.from - 1)), 0), w = (k) => E.some((e) => k.includes(e.e));
      buf.push([...r, q ? q.r : '?', b('sb'), b('cs'), b('adv'), (w(['wp', 'pb']) ? 1 : 0) + (w(['sbe']) ? 2 : 0) + (w(['bk', 'poe']) ? 4 : 0), (E.find((e) => e.e === 'pa') || {}).res || '-'].join('\t')); });
    if (buf.length > 20000) flush(); return g; };
  process.on('exit', () => { flush(); fs.writeFileSync(process.env.OUT.replace(/f32$/, 'look'), JSON.stringify(look)); });
};
