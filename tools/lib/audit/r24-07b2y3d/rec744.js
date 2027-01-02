// 7b2y3d (744): rec730.js, plus a file beside it (OUT's name + .st): every made steal (the base, did it have a throw) and every steal throw that got away. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  require('../r24-07b2y3b/rec730.js')(B3);
  if (!process.env.OUT) return;
  const fd = fs.openSync(process.env.OUT.replace(/f32$/, 'st'), 'w'), sim = B3.game.sim, F = B3.ball, steal = F.steal;
  let buf = [], cur = [];
  process.on('exit', () => { if (buf.length) fs.writeSync(fd, buf.join('\n') + '\n'); });
  F.steal = function (g, b) { // b: the base the runner leaves
     const s = steal.apply(this, arguments); if (s) cur.push({ k: 'sb', b: b + 1, th: g.handed && g.handed.early && b === 1 ? 0 : 1, on3: b === 1 && g.bases[2] ? 1 : 0 }); return s; };
  B3.game.sim = function (opts) {
    cur = []; const g = sim.apply(this, arguments);
    if (opts.type !== 'regular') return g;
    for (const x of cur) buf.push(JSON.stringify(x));
    for (const e of g.log) if (e.e === 'sbe') buf.push(JSON.stringify({ k: 'sbe', pos: e.pos || 'C', b: e.bs.indexOf(e.r) + 1, on3: e.bs[2] && e.bs[2] !== e.r ? 1 : 0, n: e.n === undefined ? 1 : e.n, sc: e.sc.length }));
    return g; };
};
