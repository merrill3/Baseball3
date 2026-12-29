// 7b2u6: 7b2u4's recorder (rec662.js) and two files. file.ch: every chance the CPU weighs (a pitch); file.tr: every try thrown on. Draws nothing. Ids are the game's own invented players.
//  ch: game inning half outs balls strikes ahead base occ runner | speed jump lead judge habit | pitcher left catcher | flight(average) xfer throw(seen) cover pa
//  tr: base runner pitcher catcher left out ngoing | speed lead start flight xfer throw cover | margin (without level) | outs occ
const fs = require('fs'), path = require('path');
module.exports = function (B3) {
  if (B3.rec668) return; B3.rec668 = 1; require(path.join(process.cwd(), 'tools/lib/audit/r24-07b2u4/rec662.js'))(B3);
  let last = null, reg = false, G = 0, C = [], R = []; const O = process.env.OUT, fc = fs.openSync(O.replace(/f32$/, 'ch'), 'w'), f = (x, n) => x.toFixed(n === undefined ? 4 : n);
  B3.hook668 = (x) => { last = x; };
  const cpu = B3.manager.cpu, st = cpu.steal, steal = B3.ball.steal, sim = B3.game.sim, occ = (g) => g.bases.reduce((s, b, i) => s | (b ? 1 << i : 0), 0);
  cpu.steal = function (d, g) {
    last = null; const r = st(d, g), l = last; if (!reg || !l) return r;
    const F = g.teams[1 - g.half], T = g.teams[g.half], u = l.run;
    C.push([G, g.inning, g.half, g.outs, g.balls, g.strikes, g.score[g.half] - g.score[1 - g.half], d.runners.indexOf(2) >= 0 ? 2 : 1, occ(g), l.runner, f(u.speed, 3), f(u.jump), f(u.lead || 0, 3), f(u.judge), f(u.stealHabit || 0, 3), F.pitcher, F.players[F.pitcher].throws === 'L' ? 1 : 0, l.catcher, f(l.flight), f(l.xfer), f(l.thrown), f(l.cov), T.spot].join('\t'));
    if (C.length > 20000) { fs.writeSync(fc, C.join('\n') + '\n'); C = []; } return r;
  };
  B3.ball.steal = function (g, from, pitch) {
    last = null; const safe = steal.apply(this, arguments), l = last, F = g.teams[1 - g.half];
    if (reg && l) R.push([from, l.runner, F.pitcher, l.catcher, F.players[F.pitcher].throws === 'L' ? 1 : 0, safe ? 0 : 1, (g.steal || []).length, f(l.run.speed, 3), f(l.lead, 3), f(l.start), f(l.flight), f(l.xfer), f(l.thrown), f(l.cov), f(l.margin), g.outs, occ(g)].join('\t'));
    return safe;
  };
  B3.game.sim = function (o) { reg = o.type === 'regular'; G++; return sim.apply(this, arguments); };
  process.on('exit', () => { if (C.length) fs.writeSync(fc, C.join('\n') + '\n'); fs.writeFileSync(O.replace(/f32$/, 'tr'), R.join('\n') + '\n'); });
};
