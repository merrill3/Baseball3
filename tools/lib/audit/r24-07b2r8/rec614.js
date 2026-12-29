// 7b2r8 (614): the recorders the gates' readers need, together: rec623.js (.run .hit .gb, with rec50.js under it) and rec637.js (.ev, the games' logs); and, with past614.py's hook, file.past: low balls (under 9.5 degrees, no bunts, every park), those that got by an infielder's glove, and what came of them. Draws nothing.
const fs = require('fs');
module.exports = function (B3) {
  if (B3.rec614) return; B3.rec614 = 1; require('../r24-07b2q/rec623.js')(B3); require('../r24-07b2o/rec637.js')(B3);
  const F = B3.ball, was = F.inPlay, C = { low: 0, past: 0, by: {} }, OF = { LF: 1, CF: 1, RF: 1 }; let got = null;
  B3.hot614 = (x, pos) => { if (x === 2 && !OF[pos]) got = pos; return x; };
  F.inPlay = function (g, c, st) { got = null; const o = was(g, c, st), h = got; if (o.foul || c.la >= 9.5 || o.bb === 'bunt') return o; C.low++; if (h) { C.past++; const k = h + ' ' + o.code + ' ' + (OF[o.fielder] ? 'outfielder' : 'infielder'); C.by[k] = (C.by[k] || 0) + 1; } return o; };
  process.on('exit', () => fs.writeFileSync(process.env.OUT.replace(/f32$/, 'past'), JSON.stringify(C)));
};
