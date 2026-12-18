// R2.3r3's pre-set rule (phase2-r23.md 6.3 item 1j, written before the data) as code, shared by the noise check (noise.js)
// and the judgement (judge.js). Each season part has its MLB band [lo, hi]; the noise check's factor f widens every band
// about its centre by the same factor (charter 5.6), and the ledger's bar (0.05) the same way.
// kind 'level': the unchanged engine already has the measure, so the noise check reads the band as written.
// kind 'new': the unchanged engine lacks the mechanism (WP, PB, the balk bucket, r2's errors), so the noise check reads the
//   band centred on the engine's own mean over the noise seeds (only the band's width is tested against the noise).
'use strict';
const PARTS = [
  { id: 'wp_tg', name: 'WP a team-game', lo: 0.27, hi: 0.32, kind: 'new' },
  { id: 'pb_tg', name: 'PB a team-game', lo: 0.03, hi: 0.07, kind: 'new' },
  { id: 'bkpoe_tg', name: 'balks + pickoff errors', lo: 0.05, hi: 0.09, kind: 'new' },
  { id: 'roe_tg', name: 'ROE', lo: 0.20, hi: 0.24, kind: 'new' },
  { id: 'adv_tg', name: 'advance-only errors', lo: 0.11, hi: 0.19, kind: 'new' },
  { id: 'errors_tg', name: 'total errors', lo: 0.41, hi: 0.46, kind: 'new' },
  { id: 'earned_share', name: 'earned share', lo: 0.905, hi: 0.925, kind: 'level' },
  { id: 'runs_tg', name: 'runs a team-game', lo: 4.3, hi: 4.6, kind: 'level' },
  // HR: the architect's correction (state.md 308, charter 5.6 "Level, not noise"): judged as drift against the before on
  // seeds 1-3 (the drift guard's band), not against 1.07-1.21, and left out of the common factor.
  { id: 'hr_tg', name: 'HR a team-game', lo: 1.07, hi: 1.21, kind: 'level', drift: true },
];
const LEDGER_BAR = 0.05;
// The ledger clause's exempt parts: the error classes, the rollups and groups that contain them (roll.*, group.* conversion),
// the hit classes' advancement, the running part and the totals.
const exempt = (id) => /^class\.[A-Z]+_E\./.test(id) || /^roll\./.test(id) || /^group\..*\.conversion$/.test(id) ||
  /^class\.[A-Z]+_(1B|2B|3B|HR)\.advance$/.test(id) || id === 'running' || /^total\./.test(id);
// The ledger parts judged as drift instead (state.md 308): the fly-ball home run class.
const driftId = (id) => /^class\.FB_HR\./.test(id);
// Flattens a runledger JSON into part id -> runs a team-game (r2's ledgerdiff.js's ids).
function parts(L) {
  const o = {};
  for (const c of L.classes) for (const k of ['rate', 'context', 'advance']) o['class.' + c.cls.replace(/ /g, '_') + '.' + k] = c[k];
  for (const g of L.groups) for (const k of ['count', 'quality', 'conversion']) o['group.' + g.group + '.' + k] = g[k];
  for (const r in L.rolled) for (const k in L.rolled[r]) o['roll.' + r + '.' + k] = L.rolled[r][k];
  o.innings = L.innings.part;
  o.running = L.running.part;
  for (const k in L.totals) o['total.' + k] = L.totals[k];
  return o;
}
// The mean of several ledgers' parts (a pooled triple of one-season ledgers: every part is a sum over PAs divided by the
// team-games, and each season has the same team-games, so the pooled part is the mean).
function meanParts(list) {
  const o = {};
  for (const p of list) for (const k in p) o[k] = (o[k] || 0) + p[k] / list.length;
  return o;
}
// The ledger clause: the non-exempt parts moving more than f x 0.05 between before and after.
function ledgerMisses(before, after, f) {
  const bar = LEDGER_BAR * (f || 1), out = [];
  for (const id of new Set(Object.keys(before).concat(Object.keys(after)))) {
    const d = (after[id] || 0) - (before[id] || 0);
    if (Math.abs(d) > bar && !exempt(id) && !driftId(id)) out.push({ id, before: before[id] || 0, after: after[id] || 0, move: d });
  }
  return out.sort((a, b) => Math.abs(b.move) - Math.abs(a.move));
}
// One season part on one seed: pass if inside the band widened by f. centre (optional) re-centres a 'new' part's band.
function partPass(p, x, f, centre) {
  const c = (p.lo + p.hi) / 2, h = (p.hi - p.lo) / 2 * f, at = centre === undefined ? c : centre;
  return x >= at - h - 1e-9 && x <= at + h + 1e-9;
}
function band(p, f) { const c = (p.lo + p.hi) / 2, h = (p.hi - p.lo) / 2 * f; return [+(c - h).toFixed(4), +(c + h).toFixed(4)]; }
module.exports = { PARTS, LEDGER_BAR, exempt, driftId, parts, meanParts, ledgerMisses, partPass, band };
