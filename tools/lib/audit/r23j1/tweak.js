// R2.3j1 (docs/overhaul/phase2-r23.md 6.2): one grid point as a B3_TWEAK module (tools/lib/load.js). Measuring only: nothing here
// goes into js/ or tune.js. js/core/pitch.js is re-evaluated in the sandbox from a patched copy held in memory (the file on disk is
// never changed), so the point plays like an engine with:
//   - Deception deleted: readOf's "x w.p.pit.deception" removed (pinned 1 for every pitcher, so this alone changes nothing);
//   - the misread-depth term: an unread pitch (pitch.read false) is met misLate ms later (B3.pitch.cpuTiming + misLate; the
//     timing then acts through every term that reads it: the bat's reach, the fair core, the timing and along-the-bat exit-speed
//     losses, and the spray's sprayPerMs);
//   - the pull formula's terms kept on the swing's result (out._t), for the per-ball split (point.js). Draws nothing extra.
// The point comes from B3_J1="misLate=10,sprayLA=1.5" (misLate ms, SWING.sprayLA; each optional) and any Section.key=value.
'use strict';
const fs = require('fs');
const path = require('path');

const SRC = path.join(__dirname, '..', '..', '..', '..', 'js', 'core', 'pitch.js');

function parse(s) {
  const o = {};
  for (const kv of String(s || '').split(',').filter(Boolean)) { const i = kv.indexOf('='); o[kv.slice(0, i).trim()] = Number(kv.slice(i + 1)); }
  return o;
}

function once(src, from, to) {
  const i = src.indexOf(from);
  if (i < 0 || src.indexOf(from, i + 1) >= 0) throw new Error('r23j1 tweak: the patch anchor is not found exactly once: ' + from.slice(0, 60));
  return src.slice(0, i) + to + src.slice(i + from.length);
}

function patched() {
  let s = fs.readFileSync(SRC, 'utf8');
  s = once(s, ' * w.p.pit.deception * familiar(w).unread', ' * familiar(w).unread');
  const end = 'S.sprayAng * clamp(la - S.sprayMid, -30, 30) + r.normal(0, noise);';
  s = once(s, end, end + '\n    out._t = { base: S.pullAt0, path: -S.pathPull * path, tm: S.sprayPerMs * tm, inside: -S.insidePull * inside, ' +
    'lift: S.sprayLA * clamp(lift, 0, S.sprayCap), top: S.sprayTop * clamp(lift, -S.sprayCap, 0), ang: S.sprayAng * clamp(la - S.sprayMid, -30, 30), ' +
    'pull: pull, liftDeg: lift, u: u, lossOff: lossOff, read: pitch.read, timing: tm, topEv: top };');
  return s;
}

function apply(B3, p) {
  const F = B3.pitch.resolve.constructor; // the sandbox's own Function, so the patched file runs in the sandbox's realm
  F(patched())();
  const T = B3.tune;
  if (p.sprayLA !== undefined) T.SWING.sprayLA = p.sprayLA;
  for (const k of Object.keys(p)) { const i = k.indexOf('.'); if (i > 0) T[k.slice(0, i)][k.slice(i + 1)] = p[k]; }
  const late = p.misLate || 0;
  if (late) {
    const ct = B3.pitch.cpuTiming;
    B3.pitch.cpuTiming = function (g, pitch) { const t = ct.apply(this, arguments); return pitch.read === false ? t + late : t; };
  }
  return B3;
}

module.exports = (B3) => apply(B3, parse(process.env.B3_J1));
module.exports.apply = apply;
module.exports.parse = parse;
