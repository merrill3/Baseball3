// R2.3j3f (d): a sweep point as a B3_TWEAK module (tools/lib/load.js). Measuring only: js/ and tune.js on disk are never changed.
//   B3_J3F_BASE=K1  lays j3d's K1 point under it first (r23j3d/tweak.js with r23j3c's C3 + K1-combo); unset = today's head.
//   B3_J3F          a JSON file's path or inline JSON with any of these levers (each off while absent):
//     SWING: { key: value }   plain SWING keys (launchCurveUnder, heightLA, ...), set as given;
//     ofDepth: ft             the three outfielders' standing distance from home moved by this many feet (+ deeper), angles kept;
//     softRead: { ev, laLo, laHi, mul }   the outfielders' first step (POS react) x mul on balls in the air under ev mph between
//                             laLo and laHi degrees (the read on soft fly balls; above 1 is a slower read);
//     softCarry: { ev, laLo, laHi, mul }  the ball's lift (BALL.lift) x mul on the same kind of ball (the soft fly balls' carry).
// The two ball-kind levers wrap B3.ball.inPlay: they set the value for that one play and put it back. Draws nothing extra.
'use strict';
const fs = require('fs');

function read(v) {
  if (!v) return {};
  const s = v.trim();
  return JSON.parse(s.startsWith('{') ? s : fs.readFileSync(s, 'utf8'));
}

module.exports = (B3) => {
  if (process.env.B3_J3F_BASE === 'K1') {
    const A = __dirname + '/..';
    process.env.B3_J3D = process.env.B3_J3D || A + '/r23j3c/out/set/C3.json';
    process.env.B3_J3D_ADD = process.env.B3_J3D_ADD || A + '/r23j3d/out/set/K1-combo.json';
    require('../r23j3d/tweak')(B3);
  }
  const p = read(process.env.B3_J3F);
  if (p.SWING) for (const k of Object.keys(p.SWING)) B3.tune.SWING[k] = p.SWING[k];
  if (p.ofDepth) {
    const F = B3.data.FIELD.pos;
    for (const pos of B3.data.OUTFIELD) {
      const [x, y] = F[pos], r = Math.hypot(x, y), a = Math.atan2(x, y) * 180 / Math.PI;
      F[pos] = B3.data.polar(r + p.ofDepth, a);
    }
  }
  const kinds = [];
  const isKind = (k, c) => c.ev < k.ev && c.la >= k.laLo && c.la < k.laHi;
  if (p.softRead) kinds.push((c) => {
    if (!isKind(p.softRead, c)) return null;
    const P = B3.tune.POS, keep = B3.data.OUTFIELD.map((pos) => P[pos][0]);
    B3.data.OUTFIELD.forEach((pos) => { P[pos] = P[pos].slice(); P[pos][0] *= p.softRead.mul; });
    return () => B3.data.OUTFIELD.forEach((pos, i) => { P[pos] = P[pos].slice(); P[pos][0] = keep[i]; });
  });
  if (p.softCarry) kinds.push((c) => {
    if (!isKind(p.softCarry, c)) return null;
    const B = B3.tune.BALL, keep = B.lift;
    B.lift = keep * p.softCarry.mul;
    return () => { B.lift = keep; };
  });
  if (kinds.length) {
    const inPlay = B3.ball.inPlay;
    B3.ball.inPlay = function (g, contact) {
      const undo = kinds.map((f) => f(contact)).filter(Boolean);
      try { return inPlay.apply(this, arguments); } finally { undo.forEach((u) => u()); }
    };
  }
  return B3;
};
module.exports.read = read;
