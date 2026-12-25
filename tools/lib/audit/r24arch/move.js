// The pitch's break as thrown into an engine-cache season (pfx_x, pfx_z, so ivb and hb follow; they are blank otherwise: state.md 505b). It only reads.   node -r .../r24arch/move.js tools/audit.js engine-cache ..
'use strict';
const M = require('module'), load = M._load;
M._load = function (q) {
  const m = load.apply(this, arguments);
  if (!/lib\/audit\/engine$/.test(q) || m.x5) return m;
  const f = m.exportSeasons; m.x5 = 1;
  m.exportSeasons = (o) => f(Object.assign({}, o, { hook: (B3) => {
    let buf = [], at = 0, bad = 0; const res = B3.pitch.resolve, sim = B3.game.sim;
    B3.pitch.resolve = function (g, p) { const s = g.teams[g.half]; buf.push([s.lineup[s.spot], p.hx, p.vz]); return res.apply(this, arguments); };
    B3.game.sim = function () { buf = []; at = 0; return sim.apply(this, arguments); };
    process.on('exit', () => { if (bad) console.log('move.js: ' + bad + ' pitches unmatched'); });
    return (e) => { const r = buf[at++]; if (!r || r[0] !== e.b) { bad++; return {}; } return { pfx_x: r[1] / 12, pfx_z: r[2] / 12 }; };
  } }));
  return m;
};
