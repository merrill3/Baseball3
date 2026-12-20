// R2.4c1b (phase2-r24.md 2.3 with 2.3a; fork.md sections 2, 4.3, 5.2, 6.2): the sandbox prototypes, measuring only. js/core/pitch.js
// is re-evaluated in the sandbox from a patched copy held in memory (the file on disk is never changed), as R2.3j3c's tweak.js:
//   - part A: ev2 = A(ev, la) after the launch angle; the contact's ev and mis read ev2; a foul's out.ev reads A(evOf(0, 0), null);
//   - part B: a grounder's (la < 10) pull side shift by its exit speed (ev2), before sp and so before the fair test;
// both read B3.tune._c1b and are off (A returns its input, B returns 0) when it is absent, so the head plays exactly as the engine.
// Part C's templates are hooks on B3.ball.inPlay: for a contact with 10 <= LA < 25 only, a fielder value is scaled for that play
// and restored after it (no random draw).
//   C templates: reachLD (BALL.reach + v on a liner's play), infLD / ofLD (those fielders' first step x v), backLD (outfielders' route x v
//   on a liner landing behind their mean start distance).
//   B3.tune._c1b = { A: { k, m: [m_lt10, m_10_25, m_25_50, m_50p], mAll } | { cap }, B: { s: [s60, s85, s110] }, C: { t, v } }
'use strict';
const fs = require('fs');
const path = require('path');
const SRC = path.join(__dirname, '..', '..', '..', '..', 'js', 'core', 'pitch.js');

function once(src, from, to) {
  const i = src.indexOf(from);
  if (i < 0 || src.indexOf(from, i + 1) >= 0) throw new Error('r24c1b proto: the patch anchor is not found exactly once: ' + from.slice(0, 70));
  return src.slice(0, i) + to + src.slice(i + from.length);
}

// The two terms, as source (they run inside pitch.js's closure, reading T() at call time).
const TERMS = `
  function c1bA(ev, la) {
    const P = T()._c1b && T()._c1b.A; if (!P) return ev;
    if (P.cap !== undefined) return ev <= P.cap ? ev : P.cap + 0.5 * (ev - P.cap);
    const m = la === null ? P.mAll : la < 10 ? P.m[0] : la < 25 ? P.m[1] : la < 50 ? P.m[2] : P.m[3];
    return m + P.k * (ev - m);
  }
  function c1bB(ev, la) {
    const P = T()._c1b && T()._c1b.B; if (!P || la >= 10) return 0;
    const s = P.s, x = ev;
    if (x <= 60) return s[0];
    if (x <= 85) return s[0] + (s[1] - s[0]) * (x - 60) / 25;
    if (x <= 110) return s[1] + (s[2] - s[1]) * (x - 85) / 25;
    return s[2];
  }
`;

function patched() {
  let s = fs.readFileSync(SRC, 'utf8');
  s = once(s, '  function resolve(g, pitch, swing) {', TERMS + '  function resolve(g, pitch, swing) {');
  s = once(s, "if (foul) { out.r = 'F'; out.ev = Math.round(Math.max(20, evOf(0, 0)) * 10) / 10; return out; }",
    "if (foul) { out.r = 'F'; out.ev = Math.round(Math.max(20, c1bA(evOf(0, 0), null)) * 10) / 10; return out; }");
  const LA = 'const la = S.attack + S.pathLA * path + T().TYPE[pitch.type].lift - (pitch.shape || 0) + lift + S.heightLA * (pitch.z - 2.55) + dLA + r.normal(0, w.b.bat.launchSd * lq);';
  s = once(s, LA, LA + '\n    const ev2 = c1bA(ev, la);');
  // pull: degrees with the pull side minus (pullAt0 -17 pulls); a shift toward the pull side subtracts.
  s = once(s, "const sp = w.bats === 'R' ? pull : -pull;", "const pull2 = pull - c1bB(ev2, la);\n    const sp = w.bats === 'R' ? pull2 : -pull2;");
  s = once(s, 'pull: Math.round(-pull * 10) / 10,', 'pull: Math.round(-pull2 * 10) / 10,');
  s = once(s, 'out.contact = { ev: Math.round(Math.max(20, ev) * 10) / 10,', 'out.contact = { ev: Math.round(Math.max(20, ev2) * 10) / 10,');
  s = once(s, 'mis: Math.round(clamp(1 - ev / top, 0, 1) * 1000) / 1000,', 'mis: Math.round(clamp(1 - ev2 / top, 0, 1) * 1000) / 1000,');
  return s;
}
let SRC_PATCHED = null;
function install(B3) {
  if (!SRC_PATCHED) SRC_PATCHED = patched();
  const F = B3.pitch.resolve.constructor; // the sandbox's own Function: the patched file runs in the sandbox's realm
  F(SRC_PATCHED)();
}

// Part C templates (fork.md 6.2): on a liner's play (10 <= LA < 25) only.
const INF = ['1B', '2B', '3B', 'SS'], OF = ['LF', 'CF', 'RF'];
function installC(B3) {
  const ip = B3.ball.inPlay;
  B3.ball.inPlay = function (g, c) {
    const P = B3.tune._c1b && B3.tune._c1b.C;
    if (!P || !c || !(c.la >= 10 && c.la < 25)) return ip.apply(this, arguments);
    const T = B3.tune, saved = [];
    const set = (obj, key, v) => { saved.push([obj, key, obj[key]]); obj[key] = v; };
    if (P.t === 'reachLD') set(T.BALL, 'reach', T.BALL.reach + P.v);
    else if (P.t === 'infLD') for (const p of INF) set(T.POS[p], 0, T.POS[p][0] * P.v);
    else if (P.t === 'ofLD') for (const p of OF) set(T.POS[p], 0, T.POS[p][0] * P.v);
    else if (P.t === 'backLD') { // a liner landing behind the outfielders' mean start distance: their route speed x f for this play
      const fp = B3.ball.flight(c, g.park), F = B3.data.FIELD.pos;
      const r0 = OF.reduce((a, p) => a + Math.hypot(F[p][0], F[p][1]), 0) / 3 + (T.BALL.ofDeep || 0);
      if (fp && fp.land && fp.land.r > r0) { const t = g.teams[1 - g.half]; for (const p of OF) { const id = t.byPos[p], fld = t.inp[id] && t.inp[id].fld; if (fld) set(fld, 'route', fld.route * P.v); } }
    }
    else throw new Error('r24c1b proto: unknown template ' + P.t);
    try { return ip.apply(this, arguments); } finally { for (let i = saved.length - 1; i >= 0; i--) saved[i][0][saved[i][1]] = saved[i][2]; }
  };
}
module.exports = { patched, install, installC };
