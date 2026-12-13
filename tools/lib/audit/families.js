// The Vision and Discipline ladder families (ratings overhaul R2.3b; docs/overhaul/phase2-r23.md section 2): per batter-season
// rates read off any audit cache (MLB's, cache v1, or the engine's from tools/batladder.js), on B1's population and definitions:
// batter-seasons with 250+ PA or 300+ competitive swings (tables.js's sums, B1's filter), bunts out, in zone = heart + shadowIn and out
// of zone = shadowOut, chase and waste (zones.attack), pitch classes from tables.js. One pass over the cache gathers every count;
// each family is one function that turns a batter-season's counts into its rows' values, so MLB's side and the engine's side are
// the same code. Claude's defaults (R2.3b), each named in the ladder's row text:
//   classes      fastball FF SI FC (tables.FB), breaking SL ST SV CU KC CS (tables.BRK), off-speed CH FS FO SC (tables.OFF less
//                breaking); other types (KN, EP, PO, blanks) count in no class
//   counts       ahead = more balls than strikes, even = equal, behind = more strikes than balls, two strikes = any 2-strike count
//                (it overlaps the other three); platoon: same hand (stand = p_throws) and opposite
//   read against movement  the pitch's total break sqrt(ivb^2 + hb^2), inches, against its own type's league distribution that season:
//                the type's terciles (low / middle / high break for the type); types with fewer than 500 pitches in a season count
//                in no tercile
//   take value   delta_run_exp per 100 takes (pitches not swung at, bunts out), the batter's view as B1's swing_take; MLB: the pitch's
//                own delta_run_exp; the engine: MLB 2025's run value by count and result (batladder.js's hook), as swing_take
//   minimums     whiff per swing: 30 swings in the cell (B1's off_whiff); chase and zone swing: 30 pitches in the cell (B1's gap uses 20,
//                its chase 50; 30 between); take value: 100 takes (B1's swing_take)
'use strict';
const fs = require('fs');
const path = require('path');
const S = require('../stats');
const cache = require('./cache');
const T = require('./tables');

const COLS = ['game_date', 'batter', 'stand', 'p_throws', 'pitch_type', 'balls', 'strikes', 'zone', 'swing', 'whiff', 'bunt', 'ivb', 'hb', 'delta_run_exp'];
const CLASSES = ['fb', 'brk', 'off'], COUNTS = ['ahead', 'even', 'behind', 'two'], PLATOON = ['same', 'opp'], TERC = ['low', 'mid', 'high'];
const MIN_SW = 30, MIN_P = 30, MIN_TAKE = 100, MIN_TYPE = 500, BIN = 0.1;
const fin = Number.isFinite;
const classOf = (t) => (T.FB.has(t) ? 'fb' : T.BRK.has(t) ? 'brk' : T.OFF.has(t) ? 'off' : null);
const countsOf = (b, s) => { const o = [b > s ? 'ahead' : b === s ? 'even' : 'behind']; if (s === 2) o.push('two'); return o; };
const add = (a, k) => { a[k] = (a[k] || 0) + 1; };
const mag = (r) => (fin(r.ivb) && fin(r.hb) ? Math.hypot(r.ivb, r.hb) : NaN);

// Pass 1: each season's break histogram per pitch type, then its tercile cuts { season: { type: [p33, p67] } }.
async function cuts(dir) {
  const H = {};
  await cache.each(dir, (r) => {
    if (r.bunt || !r.pitch_type) return; const m = mag(r); if (!fin(m)) return;
    const y = r.game_date.slice(0, 4), h = ((H[y] = H[y] || {})[r.pitch_type] = H[y][r.pitch_type] || {}), b = Math.round(m / BIN); h[b] = (h[b] || 0) + 1;
  }, { cols: ['game_date', 'pitch_type', 'bunt', 'ivb', 'hb'] });
  const out = {};
  for (const y in H) { out[y] = {}; for (const t in H[y]) { const n = Object.values(H[y][t]).reduce((s, x) => s + x, 0); if (n >= MIN_TYPE) out[y][t] = [T.quantHist(H[y][t], BIN, 1 / 3), T.quantHist(H[y][t], BIN, 2 / 3)]; } }
  return out;
}

// Pass 2: every batter-season's counts. { 'season:batter': { key: count } } with keys sw.c / wh.c (swings, whiffs), oP.c / oSw.c (out of
// zone), zP.c / zSw.c (in zone), for c each class, count and platoon cell and m.<tercile> (swings and whiffs only); tkN, tkS (takes).
async function gather(dir) {
  const C = await cuts(dir), acc = {};
  await cache.each(dir, (r) => {
    if (r.bunt) return;
    const a = (acc[r.game_date.slice(0, 4) + ':' + r.batter] = acc[r.game_date.slice(0, 4) + ':' + r.batter] || {});
    const sw = r.swing === 1, wh = sw && r.whiff === 1;
    if (!sw && fin(r.delta_run_exp)) { add(a, 'tkN'); a.tkS = (a.tkS || 0) + r.delta_run_exp; }
    const cells = [], cl = classOf(r.pitch_type);
    if (cl) cells.push(cl);
    if (fin(r.balls) && fin(r.strikes) && r.balls <= 3 && r.strikes <= 2) for (const k of countsOf(r.balls, r.strikes)) cells.push(k);
    if ((r.stand === 'L' || r.stand === 'R') && (r.p_throws === 'L' || r.p_throws === 'R')) cells.push(r.stand === r.p_throws ? 'same' : 'opp');
    const y = r.game_date.slice(0, 4), cut = C[y] && C[y][r.pitch_type], m = mag(r);
    if (cut && fin(m)) cells.push('m.' + (m < cut[0] ? 'low' : m < cut[1] ? 'mid' : 'high'));
    const inz = r.zone === 'heart' || r.zone === 'shadowIn', out = r.zone && !inz;
    for (const c of cells) {
      if (sw) { add(a, 'sw.' + c); if (wh) add(a, 'wh.' + c); }
      if (c.startsWith('m.')) continue;
      if (inz) { add(a, 'zP.' + c); if (sw) add(a, 'zSw.' + c); } else if (out) { add(a, 'oP.' + c); if (sw) add(a, 'oSw.' + c); }
    }
  }, { cols: COLS });
  return { acc, cuts: C };
}

const pct = (a, k, n, min) => ((a[n] || 0) >= min ? 100 * (a[k] || 0) / a[n] : NaN);
// The Vision family: whiff per swing and chase by class; whiff per swing by count and by platoon; whiff per swing by break tercile,
// and its read spread (high-break whiff less low-break whiff, points).
function vision(a) {
  const o = {};
  for (const c of CLASSES) { o['whiff.' + c] = pct(a, 'wh.' + c, 'sw.' + c, MIN_SW); o['chase.' + c] = pct(a, 'oSw.' + c, 'oP.' + c, MIN_P); }
  for (const c of COUNTS.concat(PLATOON)) o['whiff.' + c] = pct(a, 'wh.' + c, 'sw.' + c, MIN_SW);
  for (const t of TERC) o['whiff.m.' + t] = pct(a, 'wh.m.' + t, 'sw.m.' + t, MIN_SW);
  o['read.spread'] = o['whiff.m.high'] - o['whiff.m.low'];
  return o;
}
// The Discipline family: zone swing and chase by count and by platoon; take value, runs per 100 takes.
function discipline(a) {
  const o = {};
  for (const c of COUNTS.concat(PLATOON)) { o['zone_swing.' + c] = pct(a, 'zSw.' + c, 'zP.' + c, MIN_P); o['chase.' + c] = pct(a, 'oSw.' + c, 'oP.' + c, MIN_P); }
  o.take_value = (a.tkN || 0) >= MIN_TAKE ? 100 * a.tkS / a.tkN : NaN;
  return o;
}
const FAMILIES = { vision, discipline };

// Every qualified batter-season's values: [{ y, id, vision: {...}, discipline: {...} }]. tab: tables.load(dir) (B1's filter on its sums).
async function values(dir, tab) {
  const G = await gather(dir), out = [];
  for (const y of Object.keys(tab.seasons).sort()) {
    for (const [id, e] of Object.entries(tab.seasons[y].batter)) {
      if (!((e.all.pa || 0) >= 250 || (e.all.cSw || 0) >= 300)) continue;
      const a = G.acc[y + ':' + id] || {}, row = { y, id };
      for (const f in FAMILIES) row[f] = FAMILIES[f](a);
      out.push(row);
    }
  }
  return { rows: out, cuts: G.cuts };
}

// Each row's key, family and words, in the ladder's order.
const ROWS = [
  ...CLASSES.map((c) => ['vision', 'whiff.' + c, 'whiffs per swing at ' + { fb: 'fastballs (FF SI FC)', brk: 'breaking balls (SL ST SV CU KC CS)', off: 'off-speed (CH FS FO SC)' }[c] + ', %']),
  ...CLASSES.map((c) => ['vision', 'chase.' + c, 'chase (swings per out-of-zone pitch) at ' + { fb: 'fastballs', brk: 'breaking balls', off: 'off-speed' }[c] + ', %']),
  ...COUNTS.map((c) => ['vision', 'whiff.' + c, 'whiffs per swing, ' + cWord(c) + ', %']),
  ...PLATOON.map((c) => ['vision', 'whiff.' + c, 'whiffs per swing, ' + pWord(c) + ', %']),
  ...TERC.map((t) => ['vision', 'whiff.m.' + t, 'whiffs per swing at pitches in their type\'s ' + { low: 'lowest', mid: 'middle', high: 'highest' }[t] + ' third of total break (the season\'s terciles), %']),
  ['vision', 'read.spread', 'the read against movement: high-break whiff per swing less low-break, points'],
  ...COUNTS.map((c) => ['discipline', 'zone_swing.' + c, 'zone swing, ' + cWord(c) + ', %']),
  ...PLATOON.map((c) => ['discipline', 'zone_swing.' + c, 'zone swing, ' + pWord(c) + ', %']),
  ...COUNTS.map((c) => ['discipline', 'chase.' + c, 'chase, ' + cWord(c) + ', %']),
  ...PLATOON.map((c) => ['discipline', 'chase.' + c, 'chase, ' + pWord(c) + ', %']),
  ['discipline', 'take_value', 'take value, runs per 100 takes (delta_run_exp, the batter\'s view)'],
];
function cWord(c) { return { ahead: 'batter ahead in the count', even: 'even count', behind: 'batter behind in the count', two: 'two strikes' }[c]; }
function pWord(c) { return c === 'same' ? 'same hand as the pitcher' : 'opposite hand'; }
const idOf = (fam, k) => 'R2.3b ' + fam + '.' + k;

// MLB's side: the pooled ladder (5/25/50/75/95) of each row over every qualified batter-season of the cache, written once to
// tools/lib/audit/r23b-targets.json (Claude's default: committed beside r21f-targets.json, so the ladder needs no cache to run).
const TARGETS = path.join(__dirname, 'r23b-targets.json');
async function targets(dir, say) {
  const tab = T.load(dir), V = await values(dir, tab), rows = {}, r2 = (x) => Math.round(x * 100) / 100;
  for (const [fam, k] of ROWS) {
    const xs = V.rows.map((e) => e[fam][k]).filter(fin);
    const q = S.quantiles(xs); rows[idOf(fam, k)] = { p: Object.fromEntries(Object.entries(q).map(([p, v]) => [p, r2(v)])), n: xs.length };
  }
  const ys = Object.keys(tab.seasons).sort();
  const j = { schema: 'b3-r23b/1', built: new Date().toISOString().slice(0, 10), source: 'audit cache v1, seasons ' + ys.join(', ') + ' (node tools/batladder.js --mlb=CACHE)',
    manifest: cache.manifestHash(dir), batter_seasons: V.rows.length,
    cuts: Object.fromEntries(Object.entries(V.cuts).map(([y, c]) => [y, Object.fromEntries(Object.entries(c).map(([t, q]) => [t, q.map(r2)]))])), rows };
  fs.writeFileSync(TARGETS, JSON.stringify(j, null, 1) + '\n');
  if (say) say('wrote ' + TARGETS + ': ' + V.rows.length + ' batter-seasons, ' + ROWS.length + ' rows');
  return j;
}

module.exports = { cuts, gather, values, vision, discipline, targets, ROWS, idOf, TARGETS, classOf, countsOf, CLASSES, COUNTS, PLATOON, TERC };
