// R2.3j3b3's pre-set rule (docs/overhaul/phase2-r23.md 6.3 item 1q with "j3b3's fixes from the second reader" (a)-(h), and the owner's
// run-level addendum, state.md 346) as code, shared by step 0 (noise.js) and the judgement (judge.js). Written before any judged seed
// (19-30) was measured.
// - Per-seed parts: j3b2's rule (1l) as written, each of seeds 19-21 (then 22-24, R5): HR, mean LA, the opposite fly balls' HR, K %,
//   GIDP, pop-ups, 95+ mph fly balls, doubles, triples, the low tercile's bloops (terciles cut per season, fix (c)).
// - Pooled: Lift's balls-in-play slope on the triple's hitter-seasons pooled.
// - Runs: 4.3-4.6, an absolute band on the mean of seeds 25-30 (owner's addendum; replaces runs on 19-21). Not widened.
// - Levels (fix (f)): whiffs a swing by type, judged as drift against the start (j3b2's closest point) on the same seeds:
//   |after mean - start mean| <= 3.5 x SD across the noise seeds x sqrt(2 / 3) (the drift guard's league rule).
// - The ledger: the judged triple pooled against the head before (the merged head on the same seeds; 1l (iii)'s comparison): a part off
//   the list moving more than the bar fails; on the list: 1l (iii) plus the doubles and triples classes (gated directly); the four classes
//   j3b2's point already moved (fix (e)) may move past the bar only toward MLB (|after| < |before|: the ledger's parts are engine minus
//   MLB), else a stop.
// The common factor f (step 0) widens every per-seed and pooled band about its centre and the ledger's bar; runs and the levels aren't.
'use strict';
const fs = require('fs'), path = require('path');
const MLB = JSON.parse(fs.readFileSync(path.join(__dirname, 'out/mlb/measure.json'), 'utf8')).pooled; // cache v2, 2024-26 pooled
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const PARTS = [
  { id: 'hr', name: 'HR a team-game', lo: 1.07, hi: 1.21, get: (s) => s.hr },
  { id: 'meanLA', name: 'mean LA', lo: 12.7, hi: 14.1, get: (s) => s.meanLA },
  { id: 'oppFBHR', name: 'opposite fly balls\' HR %', lo: 2.5, hi: 7.5, get: (s) => s.oppFBHR },
  { id: 'kPct', name: 'K %', lo: 22.0, hi: 23.0, get: (s) => s.kPct },
  { id: 'gidp', name: 'GIDP a team-game', lo: 0.62, hi: 0.70, get: (s) => s.gidp },
  { id: 'popups', name: 'pop-ups a team-game', lo: 2.26, hi: 3.06, get: (s) => s.popups },
  { id: 'hardFB', name: '95+ mph fly balls a team-game', lo: 2.05, hi: 2.85, get: (s) => s.hardFB },
  { id: 'doubles', name: 'doubles a team-game', lo: 1.54, hi: 1.69, get: (s) => s.doubles },
  { id: 'triples', name: 'triples a team-game', lo: 0.11, hi: 0.17, get: (s) => s.triples },
  { id: 'bloops', name: 'low tercile bloops\' hit rate', lo: 0.639, hi: 0.699, hitter: true }
];
const POOLED = [{ id: 'bipSlope', name: 'Lift\'s balls-in-play slope', lo: -1.11, hi: 0.90 }];
const RUNS = { id: 'runs', name: 'runs a team-game, mean of seeds 25-30', lo: 4.3, hi: 4.6 };
const LEVELS = TYPES.map((t) => ({ id: 'whiff' + t, name: t + ' whiffs a swing (drift against the start)', get: (s) => s.whiff[t], mlb: MLB.whiff[t] }));
const DRIFT_X = 3.5;
const LEDGER_BAR = 0.05;
const allowed = (k) => /^(roll\.|group\.|total\|)/.test(k) || /^class\.(GB_DP|LD_DP|K|FB_out|LD_1B|FB_1B)\|/.test(k) || /^class\.[A-Z]+_(2B|3B)\|/.test(k);
const NAMED = /^class\.(GB_out|FB_HR|GB_1B|LD_out)\|/; // fix (e): predicted, past the bar only toward MLB
const judged = (k) => /^(roll|class|group)\./.test(k) || k.startsWith('total|');
function ledgerMisses(B, A, f) {
  const bar = LEDGER_BAR * (f || 1), out = [];
  for (const k of new Set(Object.keys(B).concat(Object.keys(A)))) {
    if (!judged(k)) continue;
    const b = B[k] || 0, a = A[k] || 0, d = a - b;
    if (Math.abs(d) <= bar) continue;
    const named = NAMED.test(k), toward = Math.abs(a) < Math.abs(b);
    out.push({ k, before: b, after: a, d, allowed: allowed(k) || (named && toward), named, toward });
  }
  return out.sort((x, y) => Math.abs(y.d) - Math.abs(x.d));
}
// fix (e) as written (word for word): each of the four named classes must move toward MLB's value against the head (their rate, the field
// j3b2 reported them by), else a stop, whatever the size of the move. Corrected here from step 0's softer reading (past the bar only),
// before any number of the fitted point on a judged seed was read: a stricter rule, never a looser one.
function namedToward(B, A) {
  return ['GB_out', 'FB_HR', 'GB_1B', 'LD_out'].map((c) => { const k = 'class.' + c + '|rate', b = B[k] || 0, a = A[k] || 0; return { k, before: b, after: a, d: a - b, toward: Math.abs(a) < Math.abs(b) }; });
}
const meanParts = (list) => { const o = {}; for (const p of list) for (const k in p) o[k] = (o[k] || 0) + p[k] / list.length; return o; };
function band(p, f) { const c = (p.lo + p.hi) / 2, h = (p.hi - p.lo) / 2 * (f || 1); return [c - h, c + h]; }
function pass(p, x, f) { const [lo, hi] = band(p, f); return Number.isFinite(x) && x >= lo - 1e-9 && x <= hi + 1e-9; }
const sd = (xs) => { const m = xs.reduce((a, x) => a + x, 0) / xs.length; return Math.sqrt(xs.reduce((a, x) => a + (x - m) * (x - m), 0) / (xs.length - 1)); };
module.exports = { namedToward, MLB, TYPES, PARTS, POOLED, RUNS, LEVELS, DRIFT_X, LEDGER_BAR, allowed, NAMED, judged, ledgerMisses, meanParts, band, pass, sd };
