// R2.3j3c (docs/overhaul/phase2-r23.md 6.3 item 1b): one point of the batted-ball mix as a B3_TWEAK module (tools/lib/load.js).
// Measuring only: js/core/pitch.js is re-evaluated in the sandbox from a copy held in memory (the file on disk is never changed), with
//   - s2's reach per type (state.md 257; base has no read): SWING.radius x TYPE[t].reach (absent = 1), the fair core growing with it;
//   - j3c's depth-to-launch term, built off like j3a's keys: SWING.depthLA { at: [depths ascending], deg: [...] } adds degrees to the
//     launch angle by the contact's mapped depth (absent, or no depth table: 0);
//   - each ball in play's launch terms kept on the swing's result (out._t) for poptab.js: base (attack, the path, the type's lift, the
//     shape), lin (launchK x the where error), curve (launchCurve / launchCurveUnder's part), h (heightLA), dla (depthLA), n (noise).
// Draws nothing extra (the launch noise is the same one draw, taken in the same order), so with depthLA absent and no reach a point
// plays exactly as the engine with those keys set.
// B3_J3C is a JSON file's path or inline JSON: { "SWING": {...}, "PITCH": {...}, "BALL": {...}, "BAT": {...}, "TYPE": { "SI": { "reach": 1.3 } } }.
// SWING / PITCH / BALL / BAT keys are set on B3.tune (objects replaced whole); TYPE's are merged into each type. "drop": ["BALL.ldLean"]
// deletes keys.
'use strict';
const fs = require('fs');
const path = require('path');

const SRC = path.join(__dirname, '..', '..', '..', '..', 'js', 'core', 'pitch.js');

function once(src, from, to) {
  const i = src.indexOf(from);
  if (i < 0 || src.indexOf(from, i + 1) >= 0) throw new Error('r23j3c tweak: the patch anchor is not found exactly once: ' + from.slice(0, 60));
  return src.slice(0, i) + to + src.slice(i + from.length);
}

function patched() {
  let s = fs.readFileSync(SRC, 'utf8');
  s = once(s, 'const radius = S.radius * Math.max(0, 1 - S.timeRadius * v * v);',
    'const radius = S.radius * (T().TYPE[pitch.type].reach || 1) * Math.max(0, 1 - S.timeRadius * v * v);');
  const LA = 'const la = S.attack + S.pathLA * path + T().TYPE[pitch.type].lift - (pitch.shape || 0) + lift + S.heightLA * (pitch.z - 2.55) + r.normal(0, w.b.bat.launchSd * lq);';
  s = once(s, LA,
    'const _base = S.attack + S.pathLA * path + T().TYPE[pitch.type].lift - (pitch.shape || 0), _h = S.heightLA * (pitch.z - 2.55);\n' +
    '    const _dla = depth !== null && S.depthLA ? knots(S.depthLA.at, S.depthLA.deg, depth) : 0;\n' +
    '    const _n = r.normal(0, w.b.bat.launchSd * lq);\n' +
    '    const la = _base + lift + _h + _dla + _n;');
  const end = 'S.sprayAng * clamp(la - S.sprayMid, -30, 30) + r.normal(0, noise);';
  s = once(s, end, end + '\n    const _lin = -w.b.bat.launchK * offLA;\n    out._t = { type: pitch.type, read: pitch.read ? 1 : 0, depth: depth, tm: tm, offLA: offLA, base: _base, lin: _lin, ' +
    'curve: lift - _lin, h: _h, dla: _dla, n: _n, under: offLA < 0 ? 1 : 0, liftC: clamp(lift, 0, S.sprayCap), z: pitch.z };');
  return s;
}

function read(v) {
  if (!v) return {};
  return JSON.parse(v.trim().startsWith('{') ? v : fs.readFileSync(path.resolve(v), 'utf8'));
}

function apply(B3, p) {
  const F = B3.pitch.resolve.constructor; // the sandbox's own Function, so the patched file runs in the sandbox's realm
  F(patched())();
  for (const sec of Object.keys(p)) {
    if (sec === 'drop') { for (const k of p.drop) { const [a, b] = k.split('.'); delete B3.tune[a][b]; } continue; }
    if (sec === 'TYPE') { for (const t of Object.keys(p.TYPE)) Object.assign(B3.tune.TYPE[t], p.TYPE[t]); continue; }
    for (const k of Object.keys(p[sec])) B3.tune[sec][k] = p[sec][k];
  }
  return B3;
}

module.exports = (B3) => apply(B3, read(process.env.B3_J3C));
module.exports.apply = apply;
module.exports.read = read;
module.exports.patched = patched;
