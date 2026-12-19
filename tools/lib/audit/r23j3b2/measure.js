// R2.3j3b2 (docs/overhaul/phase2-r23.md 6.3 item 1l): the pre-set rule's cache measures, by season and pooled, on one yardstick:
// a list of one-season engine caches (node tools/audit.js engine-cache --seasons=1 --seed=K: season 2027, the same games as
// node tools/seasontest.js --seed=K) or MLB's cache v2 (by year).
//   node measure.js CACHE... [--json=FILE] [--label=NAME]
// Per season (the label is the seed for an engine cache, the year for MLB's):
//   team-games, runs, HR, doubles and triples a team-game; mean LA (balls in play, no bunts); K % (strikeouts a PA); GIDP;
//   pop-ups (LA 50+) and 95+ mph fly balls (LA 25-50) a team-game; the opposite-field fly balls' HR rate (LA 25-50, 15+ deg toward the
//   opposite field: j3b's measure.js, the gate); the opposite fly balls' 100+ mph share (LA 25-50 inclusive, j3a's depthtab.js, the
//   target of depthDeep, MLB 8.0 %); the 95+ fly balls' pull share; whiffs a swing by type (ktype.js's fold).
//   The low power tercile's bloops (60-80 mph, 15-35 deg) and weak fly balls (25-50 deg, under 80 mph): hit rate (j3f's lib.js cuts,
//   terciles by EV p90 within the yardstick's pooled hitter-seasons).
// Pooled over the yardstick (one number, as j3b judged it): Lift's balls-in-play slope, its whole slope and the low tercile's in-play
//   slope (j3g's split.js unit, runs a 600 PA per SD of mean LA, hitter-seasons 150+ BIP and 300+ PA), the bloops and weak fly balls
//   pooled.
// Every season's raw sums are kept in the JSON (sums), so any set of seasons can be pooled again (noise.js). Reads only.
'use strict';
const fs = require('fs');
const cache = require('../cache');
const FOLD = { KC: 'CU', SV: 'CU', CS: 'CU', FO: 'FS', SC: 'FS', ST: 'SL' };
const TYPES = ['FF', 'SI', 'FC', 'SL', 'CU', 'CH', 'FS'];
const W = { walk: 0.69, hit_by_pitch: 0.72, single: 0.88, double: 1.25, triple: 1.59, home_run: 2.03 };
const HIT = { single: 1, double: 1, triple: 1, home_run: 1 };
const toRuns = (b) => b / 1.25 * 600;
const fin = Number.isFinite;

function blank() {
  return { games: 0, runs: 0, hr: 0, d2: 0, d3: 0, la: 0, nla: 0, pa: 0, k: 0, gidp: 0, pu: 0, hfb: 0, opp: 0, oppHR: 0, oppD: 0, opp100: 0,
    hfbPull: 0, hfbDir: 0, sw: {}, wh: {} };
}
// One cache: per season (year) sums, and per hitter-season records (split.js's and lib.js's read in one pass).
async function readCache(dir) {
  const man = cache.manifest(dir), has = (c) => man.columns.some((x) => x.name === c);
  const COLS = ['game_pk', 'game_date', 'batter', 'bat_score', 'post_bat_score', 'events', 'inplay', 'bunt', 'launch_angle', 'launch_speed',
    'hc_x', 'hc_y', 'stand', 'pitch_type', 'swing', 'whiff', 'spray'].filter(has);
  const S = {}, G = {}, H = new Map();
  await cache.each(dir, (r) => {
    const y = String(r.game_date || 'all').slice(0, 4);
    const s = S[y] = S[y] || blank();
    (G[y] = G[y] || new Set()).add(r.game_pk);
    if (fin(r.post_bat_score) && fin(r.bat_score)) s.runs += r.post_bat_score - r.bat_score;
    const t = FOLD[r.pitch_type] || r.pitch_type;
    if (r.swing) { s.sw[t] = (s.sw[t] || 0) + 1; if (r.whiff) s.wh[t] = (s.wh[t] || 0) + 1; }
    if (r.events) {
      s.pa++;
      if (r.events === 'strikeout' || r.events === 'strikeout_double_play') s.k++;
      if (r.events === 'home_run') s.hr++;
      if (r.events === 'double') s.d2++;
      if (r.events === 'triple') s.d3++;
      if (r.events === 'grounded_into_double_play') s.gidp++;
    }
    // hitter-season (split.js's read: wb = balls in play's weights, bunts included; lib.js's balls for the bloop cells)
    const hk = r.batter + '|' + y; let m = H.get(hk);
    if (!m) H.set(hk, m = { year: y, la: 0, n: 0, wb: 0, wr: 0, pa: 0, ev: [], balls: [] });
    if (r.inplay && !r.bunt && r.launch_angle !== null) {
      m.la += r.launch_angle; m.n++;
      if (r.launch_speed !== null) { m.ev.push(r.launch_speed); m.balls.push([r.launch_speed, r.launch_angle, HIT[r.events] ? 1 : 0]); }
    }
    if (r.events && !/sac_bunt|intent_walk|catcher_interf|truncated/.test(r.events)) {
      m.pa++;
      if (r.events === 'walk') m.wr += W.walk;
      else if (r.events === 'hit_by_pitch') m.wr += W.hit_by_pitch;
      else if (/^strikeout/.test(r.events)) { /* weighs 0 */ } else if (r.inplay) m.wb += W[r.events] || 0;
    }
    if (!r.inplay || r.bunt || r.launch_angle === null) return;
    s.la += r.launch_angle; s.nla++;
    if (r.launch_speed === null) return;
    const la = r.launch_angle, ev = r.launch_speed;
    if (la >= 50) s.pu++;
    if (la < 25 || la > 50) return;
    const sp = fin(r.hc_x) && fin(r.hc_y) ? Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI : has('spray') && fin(r.spray) ? r.spray : null;
    const p = sp === null ? null : r.stand === 'L' ? sp : -sp; // degrees toward the pull side
    if (p !== null && p < -15) { s.oppD++; if (ev >= 100) s.opp100++; } // depthtab.js: 25-50 inclusive
    if (la >= 50) return; // j3b's measure.js: 25 <= LA < 50
    if (ev >= 95) s.hfb++;
    if (p === null) return;
    if (p < -15) { s.opp++; if (r.events === 'home_run') s.oppHR++; }
    if (ev >= 95) { s.hfbDir++; if (p > 15) s.hfbPull++; }
  }, { cols: COLS });
  for (const y in S) S[y].games = G[y].size;
  const hs = [...H.values()].filter((m) => m.n >= 150 && m.pa >= 300).map((m) => {
    const ev = m.ev.sort((a, b) => a - b);
    let bl = 0, blh = 0, wf = 0, wfh = 0;
    for (const [e, la, h] of m.balls) {
      if (e >= 60 && e < 80 && la >= 15 && la < 35) { bl++; blh += h; }
      if (la >= 25 && la < 50 && e < 80) { wf++; wfh += h; }
    }
    return { year: m.year, la: m.la / m.n, ev90: ev[Math.floor(0.9 * (ev.length - 1))], pa: m.pa, wb: m.wb / m.pa, wr: m.wr / m.pa, w: (m.wb + m.wr) / m.pa,
      bl, blh, wf, wfh };
  });
  return { S, hs };
}
// hitter-season level, from a pooled list (terciles cut within it): slopes and the low tercile's bloops / weak fly balls by season
function hitterSide(hs) {
  const q = hs.map((h) => h.ev90).sort((a, b) => a - b), t1 = q[Math.floor(q.length / 3)], t2 = q[Math.floor(2 * q.length / 3)];
  for (const h of hs) h.t = h.ev90 < t1 ? 0 : h.ev90 < t2 ? 1 : 2;
  const mean = (g, f) => g.reduce((x, h) => x + f(h), 0) / g.length;
  const slope = (g, y) => {
    const mx = mean(g, (h) => h.la), my = mean(g, y); let sxx = 0, sxy = 0;
    for (const h of g) { const a = h.la - mx; sxx += a * a; sxy += a * (y(h) - my); }
    return toRuns(sxy / sxx * Math.sqrt(sxx / g.length));
  };
  const low = hs.filter((h) => h.t === 0);
  const o = { n: hs.length, nLow: low.length, cuts: [t1, t2], bipSlope: slope(hs, (h) => h.wb), wholeSlope: slope(hs, (h) => h.w),
    lowBipSlope: slope(low, (h) => h.wb), bloops: {}, weakFB: {} };
  const by = {};
  for (const h of low) { const b = by[h.year] = by[h.year] || [0, 0, 0, 0]; b[0] += h.bl; b[1] += h.blh; b[2] += h.wf; b[3] += h.wfh; }
  let a = [0, 0, 0, 0];
  for (const y in by) { o.bloops[y] = by[y][1] / by[y][0]; o.weakFB[y] = by[y][3] / by[y][2]; a = a.map((v, i) => v + by[y][i]); o['bloopN' + y] = by[y][0]; }
  o.bloops.all = a[1] / a[0]; o.weakFB.all = a[3] / a[2];
  return o;
}
function row(s) {
  const tg = 2 * s.games;
  const o = { teamGames: tg, runs: s.runs / tg, hr: s.hr / tg, doubles: s.d2 / tg, triples: s.d3 / tg, meanLA: s.la / s.nla, kPct: 100 * s.k / s.pa,
    gidp: s.gidp / tg, popups: s.pu / tg, hardFB: s.hfb / tg, oppFBHR: 100 * s.oppHR / s.opp, opp100: 100 * s.opp100 / s.oppD,
    hardFBPull: 100 * s.hfbPull / s.hfbDir, whiff: {} };
  for (const t of TYPES) if (s.sw[t]) o.whiff[t] = 100 * (s.wh[t] || 0) / s.sw[t];
  return o;
}
function pool(list) {
  const a = blank();
  for (const s of list) {
    for (const k of Object.keys(a)) if (typeof a[k] === 'number') a[k] += s[k];
    for (const t in s.sw) { a.sw[t] = (a.sw[t] || 0) + s.sw[t]; a.wh[t] = (a.wh[t] || 0) + (s.wh[t] || 0); }
  }
  return a;
}
async function measure(dirs) {
  const sums = {}, hs = [], label = {};
  for (const dir of dirs) {
    const r = await readCache(dir);
    let seed = null;
    try { const man = cache.manifest(dir); if (man.seasons) for (const y in man.seasons) label[y] = 's' + man.seasons[y].seed; } catch (e) { seed = null; }
    for (const y in r.S) sums[label[y] || y] = r.S[y];
    for (const h of r.hs) { h.year = label[h.year] || h.year; hs.push(h); }
  }
  const seasons = {};
  for (const k in sums) seasons[k] = row(sums[k]);
  return { seasons, pooled: row(pool(Object.values(sums))), hitters: hitterSide(hs), sums, hs: hs.map((h) => [h.year, +h.la.toFixed(4), h.ev90, h.pa, +h.wb.toFixed(6), +h.wr.toFixed(6), h.bl, h.blh, h.wf, h.wfh]) };
}
module.exports = { measure, hitterSide, row, pool };

if (require.main === module) {
  (async () => {
    const dirs = process.argv.slice(2).filter((s) => !s.startsWith('--'));
    const js = (process.argv.find((s) => s.startsWith('--json=')) || '').slice(7);
    const R = await measure(dirs);
    const f = (x, d) => (fin(x) ? x.toFixed(d) : '-');
    const keys = Object.keys(R.seasons).sort();
    const line = (nm, g, d) => console.log(nm.padEnd(26) + keys.map((k) => f(g(R.seasons[k]), d).padStart(8)).join('') + f(g(R.pooled), d).padStart(9));
    console.log(''.padEnd(26) + keys.map((k) => k.padStart(8)).join('') + 'pooled'.padStart(9));
    line('runs a team-game', (o) => o.runs, 3); line('HR', (o) => o.hr, 3); line('doubles', (o) => o.doubles, 3); line('triples', (o) => o.triples, 3);
    line('mean LA', (o) => o.meanLA, 2); line('K %', (o) => o.kPct, 2); line('GIDP', (o) => o.gidp, 3); line('pop-ups', (o) => o.popups, 3);
    line('95+ fly balls', (o) => o.hardFB, 3); line('opposite FB HR %', (o) => o.oppFBHR, 2); line('opposite FB 100+ %', (o) => o.opp100, 2);
    line('95+ FB pull %', (o) => o.hardFBPull, 1);
    for (const t of TYPES) line('whiff ' + t, (o) => o.whiff[t], 1);
    const H = R.hitters;
    console.log('hitter-seasons ' + H.n + ' (low tercile ' + H.nLow + '): in-play slope ' + f(H.bipSlope, 2) + ', whole ' + f(H.wholeSlope, 2) + ', low in-play ' + f(H.lowBipSlope, 2));
    console.log('low tercile bloops hit: ' + Object.keys(H.bloops).map((k) => k + ' ' + f(H.bloops[k], 3)).join(', '));
    console.log('low tercile weak FB hit: ' + Object.keys(H.weakFB).map((k) => k + ' ' + f(H.weakFB[k], 3)).join(', '));
    if (js) fs.writeFileSync(js, JSON.stringify(R) + '\n');
  })();
}
