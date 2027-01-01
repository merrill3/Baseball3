// 7b2f41 (710): rec37's recorders, and two files of our own. OUT.p, 2 floats a row in rec26's order: caught in the air, runners doubled off. OUT.q, 13 floats for every ball caught in the air with a man on under two out (any launch; no bunts, high parks out): launch, exit speed, who (0 P .. 8 RF), outs before, bases (1, 2, 4), then the man on first, second, third: out at his base, and whether he was going; seconds to the catch; who made the last out of it. Read from the play's own result, before any tag-up. Draws nothing.
const fs = require('fs'), PO = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];
module.exports = function (B3) {
  require('../r24-07b2f37/rec37.js')(B3); if (!process.env.OUT || B3.rec41) return; B3.rec41 = 1; const P = [], Q = [], was = B3.ball.inPlay, high = new Set(B3.teams.list.filter((t) => t.city === 'Montreal' || t.park.elevation > 5000).map((t) => t.park));
  B3.ball.inPlay = function (g, c, st) {
    const on = [0, 1, 2].map((i) => !!g.bases[i]), n = g.outs, go = [0, 1, 2].map((i) => ((st || []).some((s) => s.from === i) ? 1 : 0)), o = was(g, c, st); if (o.foul || c.bunt || high.has(g.park)) return o;
    const out = [0, 1, 2].map((i) => (o.caught && on[i] && o.runners[i] === 0 ? 1 : 0)), m = o.meta || {};
    if (c.la < 9.5) P.push(o.caught ? 1 : 0, out[0] + out[1] + out[2]);
    if (o.caught && n < 2 && (on[0] || on[1] || on[2])) Q.push(c.la, c.ev, PO.indexOf(o.fielder), n, on[0] + 2 * on[1] + 4 * on[2], out[0], out[1], out[2], go[0], go[1], go[2], m.catchT || 0, m.free ? PO.indexOf(m.free.pos) : -1);
    return o;
  };
  process.on('exit', () => { for (const [k, v] of [['.p', P], ['.q', Q]]) fs.writeFileSync(process.env.OUT + k, Buffer.from(Float32Array.from(v).buffer)); });
};
