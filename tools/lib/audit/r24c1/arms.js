// R2.4c1 (docs/overhaul/phase2-r24.md 2.2 and 2.2a): the contact levers, measuring only; nothing here goes into tune.js. Each
// lever is set in the caller's own sandbox (B3 from loadCore()), after loading and before the league is made, so js/ and tune.js
// stay as they are. The head's values are read from the sandbox's own tune at run time (none is retyped).
// An arm is a list of lever settings, written 'lever@value' joined by '+' (e.g. 'attack@15.525', 'depthPull@1.5+sprayTop@0.205');
// 'head' sets nothing. A table lever's value is its factor s on the table's deviation from neutral (fork.md, R1-7).
// The lever list, bounds and reasons: tools/lib/audit/r24c1/fork.md (written before any sweep number).
'use strict';
const INF = ['1B', '2B', '3B', 'SS'];
// each lever: { get(T) -> head value in the lever's unit, set(T, v, H) } (H: the head's tune, a deep copy taken before any set)
const LEVERS = {
  attack: { unit: 'deg', get: (T) => T.SWING.attack, set: (T, v) => { T.SWING.attack = v; } },
  depthPull: { unit: 's', get: () => 1, set: (T, s, H) => { T.SWING.depthPull.deg = H.SWING.depthPull.deg.map((d) => d * s); } },
  sprayLA: { unit: 'deg/deg', get: (T) => T.SWING.sprayLA, set: (T, v) => { T.SWING.sprayLA = v; } },
  sprayTop: { unit: 'deg/deg', get: (T) => T.SWING.sprayTop, set: (T, v) => { T.SWING.sprayTop = v; } },
  pullAt0: { unit: 'deg', get: (T) => T.SWING.pullAt0, set: (T, v) => { T.SWING.pullAt0 = v; } },
  pathPull: { unit: 'deg/SD', get: (T) => T.SWING.pathPull, set: (T, v) => { T.SWING.pathPull = v; } },
  sprayAng: { unit: 'deg/deg', get: (T) => T.SWING.sprayAng, set: (T, v) => { T.SWING.sprayAng = v; } },
  reach: { unit: 's', get: () => 1, set: (T, s, H) => { for (const t in T.TYPE) if (H.TYPE[t].reach !== undefined) T.TYPE[t].reach = 1 + s * (H.TYPE[t].reach - 1); } },
  depthLoss: { unit: 's', get: () => 1, set: (T, s, H) => {
    T.SWING.depthLoss.mul = H.SWING.depthLoss.mul.map((m) => 1 + s * (m - 1));
    if (H.SWING.depthDeep !== undefined) T.SWING.depthDeep = 1 + s * (H.SWING.depthDeep - 1);
  } },
  depthLA: { unit: 's', get: () => 1, set: (T, s, H) => { T.SWING.depthLA.deg = H.SWING.depthLA.deg.map((d) => d * s); } },
  launchCurve: { unit: '1/deg2', get: (T) => T.SWING.launchCurve, set: (T, v) => { T.SWING.launchCurve = v; } },
  launchCurveUnder: { unit: '1/deg2', get: (T) => T.SWING.launchCurveUnder, set: (T, v) => { T.SWING.launchCurveUnder = v; } },
  launchSd: { unit: 'deg', get: (T) => T.BAT.launchSd, set: (T, v) => { T.BAT.launchSd = v; } },
  liftFull: { unit: 'deg', get: (T) => T.BALL.liftFull, set: (T, v) => { T.BALL.liftFull = v; } },
  infReact: { unit: 'x', get: () => 1, set: (T, f, H) => { for (const p of INF) T.POS[p][0] = H.POS[p][0] * f; } },
  infXfer: { unit: 'x', get: () => 1, set: (T, f, H) => { for (const p of INF) T.POS[p][2] = H.POS[p][2] * f; } },
  wallBack: { unit: 'share', get: (T) => T.BALL.wallBack, set: (T, v) => { T.BALL.wallBack = v; } },
  // ofDeep + grassOn (j3b2's offset, R1-13): s on each one's deviation from neutral (ofDeep 0; grassOn absent = bounceOn),
  // grassOn capped at 1 (a bounce never adds speed)
  ofDeep: { unit: 's', get: () => 1, set: (T, s, H) => {
    T.BALL.ofDeep = s * H.BALL.ofDeep;
    T.BALL.grassOn = Math.min(1, H.BALL.bounceOn + s * (H.BALL.grassOn - H.BALL.bounceOn));
  } }
};
const clone = (x) => JSON.parse(JSON.stringify(x));
function parse(arm) {
  if (!arm || arm === 'head') return [];
  return arm.split('+').map((p) => { const m = p.match(/^([A-Za-z0-9]+)@(-?[0-9.]+(?:e-?\d+)?)$/); if (!m || !LEVERS[m[1]]) throw new Error('bad arm part ' + p); return [m[1], +m[2]]; });
}
function apply(B3, arm) {
  const T = B3.tune, H = clone({ SWING: T.SWING, BAT: T.BAT, BALL: T.BALL, POS: T.POS, TYPE: T.TYPE });
  for (const [k, v] of parse(arm)) LEVERS[k].set(T, v, H);
}
function heads(B3) { const o = {}; for (const k in LEVERS) o[k] = LEVERS[k].get(B3.tune); return o; }
module.exports = { LEVERS, apply, parse, heads };
