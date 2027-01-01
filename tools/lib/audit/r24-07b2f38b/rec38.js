// 7b2f38b (707b): rec37's recorders and OUT.q, 10 floats a row in rec26's order: did the flat failure act, who was charged (S38: see copy38.sh), play.err's man (1 P .. 6 SS, 7 outfield, 0 none),
// where the runner from first ends (-1 none, 0 out, 4 home), the batter, outs made, the man who had it, the code is an error's, outs before, the runner from second. Draws nothing.
// OUT.b: games, errors and runs by the box score (every distinct game once).
const fs = require('fs'), POS = ['P', 'C', '1B', '2B', '3B', 'SS'], n = (p) => (p ? (POS.indexOf(p) + 1 || 7) : 0);
module.exports = function (B3) {
  require('../r24-07b2f37/rec37.js')(B3); if (!process.env.OUT || B3.rec38) return; B3.rec38 = 1; const R = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) { B3.S38 = null; const u = g.outs, o = was(g, c, st); if (!o.foul && !c.bunt && !high.has(g.park) && c.la < 9.5) { const s = B3.S38 || [0, 0], r = (o.runners || [null, null, null]), z = (x) => (x === null || x === undefined ? -1 : x);
    R.push(s[0], s[1], n(o.err && o.err.pos), z(r[0]), z(o.batter), r.filter((x) => x === 0).length + (o.batter === 0 ? 1 : 0), n(o.fielder), o.code === 'E' ? 1 : 0, u, z(r[1])); } return o; };
  const seen = new WeakSet(), T = [0, 0, 0], bld = B3.box.build; B3.box.build = function (g) { const b = bld.apply(this, arguments); if (!seen.has(g)) { seen.add(g); T[0]++; for (const t of b.teams) { T[1] += t.E; T[2] += t.R; } } return b; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.b', T.join(' ')));
  process.on('exit', () => fs.writeFileSync(process.env.OUT + '.q', Buffer.from(Float32Array.from(R).buffer)));
};
