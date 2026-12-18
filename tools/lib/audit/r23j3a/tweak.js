// R2.3j3a (docs/overhaul/phase2-r23.md 6.3 item 1a): one fit point as a B3_TWEAK module (tools/lib/load.js). Measuring only.
// B3_J3A is a JSON file's path or inline JSON, { "SWING": { "depthMap": ..., "sprayLA": 1.2 }, "PITCH": { "devRead": 0.1 }, ... }:
// each section's keys are set on B3.tune (objects replaced whole). js/core/pitch.js is re-evaluated in the sandbox from a copy held
// in memory (the file on disk is never changed) that only keeps each ball in play's terms on the swing's result (out._t) for the
// offline fits (fit.js). Draws nothing extra, so a point plays exactly as the engine with those keys set.
'use strict';
const fs = require('fs');
const path = require('path');

const SRC = path.join(__dirname, '..', '..', '..', '..', 'js', 'core', 'pitch.js');

function once(src, from, to) {
  const i = src.indexOf(from);
  if (i < 0 || src.indexOf(from, i + 1) >= 0) throw new Error('r23j3a tweak: the patch anchor is not found exactly once: ' + from.slice(0, 60));
  return src.slice(0, i) + to + src.slice(i + from.length);
}

function patched() {
  let s = fs.readFileSync(SRC, 'utf8');
  s = once(s, 'const evOf = (nBar, nEv) => {', 'let _nEv = 0;\n    const evOf = (nBar, nEv) => { _nEv = nEv;');
  const end = 'S.sprayAng * clamp(la - S.sprayMid, -30, 30) + r.normal(0, noise);';
  s = once(s, end, end + '\n    out._t = { tm: tm, depth: depth, byTime: byTime, liftC: clamp(lift, 0, S.sprayCap), pull: pull, nEv: _nEv, ' +
    'tl: sq * S.timeLoss * v * v, late: v > 0 ? 1 : 0, dLoss: dLoss, read: pitch.read ? 1 : 0, type: pitch.type };');
  return s;
}

function read(v) {
  if (!v) return {};
  return JSON.parse(v.trim().startsWith('{') ? v : fs.readFileSync(path.resolve(v), 'utf8'));
}

function apply(B3, p) {
  const F = B3.pitch.resolve.constructor; // the sandbox's own Function, so the patched file runs in the sandbox's realm
  F(patched())();
  for (const sec of Object.keys(p)) for (const k of Object.keys(p[sec])) B3.tune[sec][k] = p[sec][k];
  return B3;
}

module.exports = (B3) => apply(B3, read(process.env.B3_J3A));
module.exports.apply = apply;
module.exports.read = read;
