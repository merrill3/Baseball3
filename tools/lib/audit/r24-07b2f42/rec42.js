// 7b2f42 (711): the levers (r24arch/tweak.js), and OUT.q, 6 floats for every ball caught in the air with a man on under two out (no bunts, high parks out): launch, who (0 P .. 8 RF), bases (1, 2, 4), then the man on first, second, third out at his base. OUT.n: games, balls in play. Reads the result only; draws nothing.
const fs = require('fs'), path = require('path'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  require(path.join(__dirname, '../r24arch/tweak.js'))(B3); if (!process.env.OUT || B3.rec42) return; B3.rec42 = 1; const Q = [], games = new WeakSet(), high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park)), was = B3.ball.inPlay;
  let n = 0, bip = 0;
  B3.ball.inPlay = function (g, c, st) {
    const on = [0, 1, 2].map((i) => !!g.bases[i]), outs = g.outs, o = was.apply(this, arguments); if (!games.has(g)) { games.add(g); n++; } if (o.foul) return o; bip++;
    if (!c.bunt && !high.has(g.park) && o.caught && outs < 2 && (on[0] || on[1] || on[2])) Q.push(c.la, PO.indexOf(o.fielder), on[0] + 2 * on[1] + 4 * on[2], ...[0, 1, 2].map((i) => (on[i] && o.runners[i] === 0 ? 1 : 0)));
    return o;
  };
  process.on('exit', () => { fs.writeFileSync(process.env.OUT + '.q', Buffer.from(Float32Array.from(Q).buffer)); fs.writeFileSync(process.env.OUT + '.n', n + ' ' + bip); });
};
