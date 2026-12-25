// move.js with where and when each ball in play was picked up (hc_x, hc_y; hit_distance_sc = where it landed), for roll.py (state.md 505d). In the scratch copy, js/core/ball.js needs this after "const got = firstToBall(..);" in inPlay:
//   if (B3.gotLog) B3.gotLog({ x: got.p[0], y: got.p[1], t: got.t, land: path.land ? path.land.r : 0, tl: path.land ? path.land.t : 0, wall: path.wall ? 1 : 0 });
'use strict';
const M = require('module'), load = M._load;
M._load = function (q) {
  const m = load.apply(this, arguments);
  if (!/lib\/audit\/engine$/.test(q) || m.x5) return m;
  const f = m.exportSeasons; m.x5 = 1;
  m.exportSeasons = (o) => f(Object.assign({}, o, { hook: (B3) => {
    let buf = [], at = 0, bad = 0; const res = B3.pitch.resolve, sim = B3.game.sim;
    B3.pitch.resolve = function (g, p) { const s = g.teams[g.half]; buf.push([s.lineup[s.spot], p.hx, p.vz]); return res.apply(this, arguments); };
    B3.gotLog = (q) => { buf[buf.length - 1].q = q; }; B3.game.sim = function () { buf = []; at = 0; return sim.apply(this, arguments); };
    process.on('exit', () => { if (bad) console.log('move.js: ' + bad + ' pitches unmatched'); });
    return (e) => { const r = buf[at++]; if (!r || r[0] !== e.b) { bad++; return {}; } const q = r.q; return Object.assign({ pfx_x: r[1] / 12, pfx_z: r[2] / 12 }, q ? { hc_x: 125.42 + q.x / 2.495, hc_y: 198.27 - q.y / 2.495, hit_distance_sc: q.land, attack_direction: q.t - q.tl, swing_length: q.wall } : {}); };
  } }));
  return m;
};
