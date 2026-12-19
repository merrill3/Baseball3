// R2.3j3m: the arms (measuring only; nothing here goes into tune.js). Method, written before any number was read:
//   The base is the combined engine (j3s's out/closest/engine.patch applied in a scratch worktree). An arm sets named j3b parts back to
//   their HEAD value (js/ at a8a48c6, not zero) and leaves the rest as the combined engine has it. 'comb' = no change; 'head' = the
//   real head's js/ (a second repo, no tweak); 'alloff' = every part below back (should read as the head up to the patch's other code).
//   A part's head value: a key the head has not got (the depth link's tables, pathDepth) is deleted (the code treats it as off).
//   Parts (the packet's list first, then Claude's defaults for the rest of j3b's contact chain, each labeled):
//     depthLoss  (packet) depthLoss + depthDeep deleted (depthDeep only acts inside depthLoss), the exit speed kept by depth
//     depthLA    (packet) depthLA deleted
//     lcUnder    (packet, C3) launchCurveUnder 0.6082 (head), was 0.166
//     offUnder   (packet, C3) offUnder 0.7922 (head), was 1
//     pathPull   (packet, K1) pathPull 5/1.29 (head), was 1.938
//     pathDepth  (packet, K1) pathDepth deleted (head has none), was 0.5
//     attack     (Claude's default) attack 14.076, was 10.35 (j3a's mean-launch refit that goes with depthLA)
//     depthPull  (Claude's default) depthPull + depthMap deleted and sprayLA 2.25, was 0.66 (the depth link's spray; depthMap also
//                switches depth off for depthLoss, depthLA and pathDepth, so this arm is "the whole depth link off" in that sense)
//     lateLoss   (Claude's default) lateLoss 0.47, was 0 (the depth loss "carries it")
//     reach      (Claude's default) TYPE[t].reach 1 for every type (head code has none; 1 = no change), was 1.01-1.30
//     devRead    (Claude's default) PITCH.devRead deleted (Gate 1's read per pitch)
//     ballkeys   (Claude's default; not the contact chain) rollDecel 9, wallBack 0.2, ofDeep 0, grassOn 0.6? NO: head grassOn is read
//                from the head's tune.js at run time (the key if present, else deleted); the same for the others
//   Arms 'no_X' = part X back alone; 'alloff' = all of them back; 'alloff_ball' = alloff + ballkeys. Pairs 'no_X+Y' (any '+' list).
//   Head values come from the HEAD repo's loaded tune (process.env.B3_HEAD, default /home/user/Baseball3), so none is retyped.
'use strict';
const path = require('path');
const head = require(path.join(path.resolve(process.env.B3_HEAD || '/home/user/Baseball3'), 'tools/lib/load')).loadCore().tune;
const clone = (x) => JSON.parse(JSON.stringify(x));
function back(T, sec, key) { if (head[sec][key] === undefined) delete T[sec][key]; else T[sec][key] = clone(head[sec][key]); }
const PARTS = {
  depthLoss: (T) => { delete T.SWING.depthLoss; delete T.SWING.depthDeep; },
  depthLA: (T) => { delete T.SWING.depthLA; },
  lcUnder: (T) => back(T, 'SWING', 'launchCurveUnder'),
  offUnder: (T) => back(T, 'SWING', 'offUnder'),
  pathPull: (T) => back(T, 'SWING', 'pathPull'),
  pathDepth: (T) => { delete T.SWING.pathDepth; T.SWING.pathDepth = 0; },
  attack: (T) => back(T, 'SWING', 'attack'),
  depthPull: (T) => { delete T.SWING.depthPull; delete T.SWING.depthMap; back(T, 'SWING', 'sprayLA'); },
  lateLoss: (T) => back(T, 'SWING', 'lateLoss'),
  reach: (T) => { for (const t in T.TYPE) T.TYPE[t].reach = 1; },
  devRead: (T) => { delete T.PITCH.devRead; },
  ballkeys: (T) => { for (const k of ['rollDecel', 'wallBack', 'ofDeep', 'grassOn']) back(T, 'BALL', k); }
};
const CHAIN = Object.keys(PARTS).filter((k) => k !== 'ballkeys');
function apply(B3, arm) {
  if (arm === 'comb' || arm === 'head') return;
  const T = B3.tune;
  const names = arm === 'alloff' ? CHAIN : arm === 'alloff_ball' ? Object.keys(PARTS) : arm.replace(/^no_/, '').split('+');
  for (const n of names) { if (!PARTS[n]) throw new Error('unknown part ' + n); PARTS[n](T); }
}
module.exports = { apply, PARTS, CHAIN };
