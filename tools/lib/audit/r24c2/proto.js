// R2.4c2 (fork.md 2): js/core/pitch.js re-evaluated in the sandbox from a patched copy held in memory (the file on disk is never
// changed), as c1b's proto.js. The patch only records: evOf stores the parts of the exit speed it worked out (top, the five
// multiplicative factors, the off-center loss without its location part, the additive noise, u, fair, tm, outside) in C2LAST, which
// B3.pitch.c2last() returns. No random draw is added and no value the game reads is changed, so the head plays exactly as the engine.
'use strict';
const fs = require('fs');
const path = require('path');
const SRC = path.join(__dirname, '..', '..', '..', '..', 'js', 'core', 'pitch.js');

function once(src, from, to) {
  const i = src.indexOf(from);
  if (i < 0 || src.indexOf(from, i + 1) >= 0) throw new Error('r24c2 proto: the patch anchor is not found exactly once: ' + from.slice(0, 70));
  return src.slice(0, i) + to + src.slice(i + from.length);
}
const EVOF_OLD = `      return top * (1 - lossOff) * (1 - lossBar) * (1 - sq * S.timeLoss * v * v * (v > 0 ? 1 + S.lateLoss : 1)) * (1 - S.locLoss * away) * dLoss + nEv;`;
const EVOF_NEW = `      const fTime = (1 - sq * S.timeLoss * v * v * (v > 0 ? 1 + S.lateLoss : 1)), fLoc = (1 - S.locLoss * away);
      const lossOff0 = Math.min(0.9, (foul ? S.foulLoss : 1) * cl * sq * S.offLoss * Math.pow(Math.abs(u), S.offPow) * (u < 0 ? S.offUnder : 1));
      C2LAST = { top, along, fOff: 1 - lossOff, fOff0: 1 - lossOff0, fBar: 1 - lossBar, fTime, fLoc, dLoss, nEv, u, fair, tm, outside };
      return top * (1 - lossOff) * (1 - lossBar) * fTime * fLoc * dLoss + nEv;`;
function patched() {
  let s = fs.readFileSync(SRC, 'utf8');
  s = once(s, '  function resolve(g, pitch, swing) {', '  let C2LAST = null;\n  function resolve(g, pitch, swing) {\n    C2LAST = null;');
  s = once(s, EVOF_OLD, EVOF_NEW);
  s = once(s, '    who: who\n  };', '    who: who,\n    c2last: () => C2LAST\n  };');
  return s;
}
let SRC_PATCHED = null;
function install(B3) {
  if (!SRC_PATCHED) SRC_PATCHED = patched();
  const F = B3.pitch.resolve.constructor; // the sandbox's own Function: the patched file runs in the sandbox's realm
  F(SRC_PATCHED)();
}
module.exports = { patched, install };
