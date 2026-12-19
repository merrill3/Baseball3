// R2.3j3b2's pre-set rule (docs/overhaul/phase2-r23.md 6.3 item 1l, written by the architect before the data) as code, shared by the
// noise check (noise.js) and the judgement (judge.js). Written before any seed was measured.
// Every season part is judged on each seed (1-3 in the judgement); Lift's slope on the yardstick (the seeds' hitter-seasons pooled, as
// j3b judged it); the ledger on the seeds pooled, against the before (the starting head, the same seeds).
// moved: true for a part this packet's levers move (depthDeep, the outfield offset, grassOn: the runs, HR, the opposite fly balls,
//   the hard fly balls, the extra-base hits, the bloops). The noise check reads a moved part's band centred on the engine's own mean
//   over the noise seeds (only the band's width is tested against the noise: the packet's job is to move it there).
//   false: the part should sit where the unchanged engine has it; the noise check reads it as it is. One that sits outside its band on
//   the unchanged engine (the noise seeds' mean) is a level, not noise (charter 5.6): judged as drift against the before, left out of the
//   common factor. HR is moved here (317: this packet moves it), but 1l asks it be read as a level where it sits outside its band on the
//   unchanged engine; noise.js does that.
// The common factor f widens every band about its centre (MLB's intervals never narrowed), and the ledger's 0.05 bar the same way.
'use strict';
const fs = require('fs'), path = require('path');
const MLB = JSON.parse(fs.readFileSync(path.join(__dirname, 'out/mlb/measure.json'), 'utf8')).pooled; // cache v2, 2024-26 pooled
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const PARTS = [
  { id: 'runs', name: 'runs a team-game', lo: 4.3, hi: 4.6, moved: true, get: (s) => s.runs },
  { id: 'hr', name: 'HR a team-game', lo: 1.07, hi: 1.21, moved: true, get: (s) => s.hr },
  { id: 'meanLA', name: 'mean LA', lo: 12.7, hi: 14.1, get: (s) => s.meanLA },
  { id: 'oppFBHR', name: 'opposite fly balls\' HR %', lo: 2.5, hi: 7.5, moved: true, get: (s) => s.oppFBHR },
  { id: 'kPct', name: 'K %', lo: 22.0, hi: 23.0, get: (s) => s.kPct },
  ...TYPES.map((t) => ({ id: 'whiff' + t, name: t + ' whiffs a swing', lo: +(MLB.whiff[t] - 1).toFixed(2), hi: +(MLB.whiff[t] + 1).toFixed(2), get: (s) => s.whiff[t] })),
  { id: 'gidp', name: 'GIDP a team-game', lo: 0.62, hi: 0.70, get: (s) => s.gidp },
  { id: 'popups', name: 'pop-ups a team-game', lo: 2.26, hi: 3.06, get: (s) => s.popups },
  { id: 'hardFB', name: '95+ mph fly balls a team-game', lo: 2.05, hi: 2.85, moved: true, get: (s) => s.hardFB },
  { id: 'doubles', name: 'doubles a team-game', lo: 1.54, hi: 1.69, moved: true, get: (s) => s.doubles },
  { id: 'triples', name: 'triples a team-game', lo: 0.11, hi: 0.17, moved: true, get: (s) => s.triples },
  { id: 'bloops', name: 'low tercile bloops\' hit rate', lo: 0.639, hi: 0.699, moved: true, hitter: true }
];
// on the yardstick (pooled seeds), not per seed
const POOLED = [{ id: 'bipSlope', name: 'Lift\'s balls-in-play slope', lo: -1.11, hi: 0.90 }];
const LEDGER_BAR = 0.05;
// (iii): the parts allowed to move more than the bar (drift.js ledgerParts ids, row|field): roll.*, class.GB_DP, class.LD_DP, group.*,
// total, class.K, class.FB_out, class.LD_1B, class.FB_1B. class.LD_2B, class.GB_1B and class.LD_3B stay off.
const allowed = (k) => /^(roll\.|group\.|total\|)/.test(k) || /^class\.(GB_DP|LD_DP|K|FB_out|LD_1B|FB_1B)\|/.test(k);
const judged = (k) => /^(roll|class|group)\./.test(k) || k.startsWith('total|');
function ledgerMisses(B, A, f) {
  const bar = LEDGER_BAR * (f || 1), out = [];
  for (const k of new Set(Object.keys(B).concat(Object.keys(A)))) {
    if (!judged(k)) continue;
    const d = (A[k] || 0) - (B[k] || 0);
    if (Math.abs(d) > bar) out.push({ k, before: B[k] || 0, after: A[k] || 0, d, allowed: allowed(k) });
  }
  return out.sort((a, b) => Math.abs(b.d) - Math.abs(a.d));
}
const meanParts = (list) => { const o = {}; for (const p of list) for (const k in p) o[k] = (o[k] || 0) + p[k] / list.length; return o; };
function band(p, f) { const c = (p.lo + p.hi) / 2, h = (p.hi - p.lo) / 2 * (f || 1); return [c - h, c + h]; }
function pass(p, x, f, centre) {
  const [lo, hi] = band(p, f), sh = centre === undefined ? 0 : centre - (p.lo + p.hi) / 2;
  return Number.isFinite(x) && x >= lo + sh - 1e-9 && x <= hi + sh + 1e-9;
}
module.exports = { MLB, TYPES, PARTS, POOLED, LEDGER_BAR, allowed, judged, ledgerMisses, meanParts, band, pass };
