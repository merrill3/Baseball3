// R2.3j3d (c): a point as a B3_TWEAK module: r23j3c/tweak.js's in-memory pitch.js (s2's reach per type, SWING.depthLA, the launch
// terms on out._t) plus two candidate Lift mechanisms, each off while its key is absent (measuring only; js/core/pitch.js on disk is
// never changed):
//   - SWING.pathDepthLA { at: [depths ascending], mul: [...] }: Swing Path's launch degrees (pathLA x path) scaled by the contact's
//     mapped depth, so a lifter's extra degrees land where MLB's do (deep contact, not out front; attack.js);
//   - SWING.pathDepth: inches of contact depth per SD of Swing Path (out front above 0), for depthLA, depthLoss, depthPull and the
//     recorded depth only (the timing error, so whiffs, fouls and the timing loss, is untouched).
// B3_J3D is a JSON file's path or inline JSON, in r23j3c's form ({ "SWING": {...}, "TYPE": {...}, "drop": [...] }); B3_J3D_ADD (the same
// form) is laid over it, so a sweep point is the base point plus one change. Draws nothing extra.
'use strict';
const J = require('../r23j3c/tweak');

function once(src, from, to) {
  const i = src.indexOf(from);
  if (i < 0 || src.indexOf(from, i + 1) >= 0) throw new Error('r23j3d tweak: the patch anchor is not found exactly once: ' + from.slice(0, 60));
  return src.slice(0, i) + to + src.slice(i + from.length);
}

function patched() {
  let s = J.patched();
  s = once(s, 'const depth = depthOf(tm), dLoss',
    'const _d0 = depthOf(tm), depth = _d0 === null ? null : _d0 + (S.pathDepth || 0) * (w.b.bat.swingPath || 0), dLoss');
  s = once(s, 'const _base = S.attack + S.pathLA * path + T()',
    'const _pdm = depth !== null && S.pathDepthLA ? knots(S.pathDepthLA.at, S.pathDepthLA.mul, depth) : 1;\n' +
    '    const _base = S.attack + S.pathLA * path * _pdm + T()');
  return s;
}

function merge(a, b) {
  const o = JSON.parse(JSON.stringify(a));
  for (const sec of Object.keys(b)) {
    if (sec === 'drop') { o.drop = (o.drop || []).concat(b.drop); continue; }
    o[sec] = o[sec] || {};
    for (const k of Object.keys(b[sec])) o[sec][k] = sec === 'TYPE' ? Object.assign({}, o[sec][k] || {}, b[sec][k]) : b[sec][k];
  }
  return o;
}

module.exports = (B3) => {
  const F = B3.pitch.resolve.constructor;
  F(patched())();
  const p = merge(J.read(process.env.B3_J3D), J.read(process.env.B3_J3D_ADD));
  for (const sec of Object.keys(p)) {
    if (sec === 'drop') { for (const k of p.drop) { const [a, b] = k.split('.'); delete B3.tune[a][b]; } continue; }
    if (sec === 'TYPE') { for (const t of Object.keys(p.TYPE)) Object.assign(B3.tune.TYPE[t], p.TYPE[t]); continue; }
    for (const k of Object.keys(p[sec])) B3.tune[sec][k] = p[sec][k];
  }
  return B3;
};
module.exports.patched = patched;
