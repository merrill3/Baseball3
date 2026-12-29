// 7b2w (638): with the levers (tweak.js), every finished regular game's whole log, its catchers, pitchers' innings, runs and
// earned runs, one JSON line a game to OUT's name + .ev. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24arch/tweak.js')(B3);
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'ev'), 'w');
  const sim = B3.game.sim;
  B3.game.sim = function (opts) {
    const g = sim.apply(this, arguments);
    if (opts.type !== 'regular') return g;
    const box = B3.box.build(g);
    const P = box.teams.map((t) => t.pitching.map((p) => [p.id, p.outs, p.R, p.ER, p.WP]));
    fs.writeSync(fd, JSON.stringify({ c: g.teams.map((t) => t.byPos.C), P, log: g.log }) + '\n');
    return g;
  };
};
