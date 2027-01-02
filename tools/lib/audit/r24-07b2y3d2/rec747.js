// 7b2y3d2 (747): rec744.js, plus the guard: the CHANCE at every error draw summed by kind in regular games, beside what was drawn (the copy's marks, guard747.py). Draws nothing. Writes OUT's name + .gd
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2y3d/rec744.js')(B3);
  if (!process.env.OUT) return;
  const all = {}, sim = B3.game.sim;
  process.on('exit', () => fs.writeFileSync(process.env.OUT.replace(/f32$/, 'gd'), JSON.stringify(all)));
  B3.game.sim = function (opts) { const was = B3.GD; B3.GD = {}; const g = sim.apply(this, arguments), mine = B3.GD; B3.GD = was;
    if (opts.type === 'regular') for (const k in mine) { const z = all[k] || (all[k] = [0, 0, 0]); mine[k].forEach((v, i) => { z[i] += v; }); }
    return g; };
};
