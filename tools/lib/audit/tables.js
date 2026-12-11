// The audit's player tables (ratings overhaul packet B1; docs/overhaul/phase1-plan.md section 7, "run tables").
// build(cache, opts) streams the cache twice and writes CACHE/tables/players.json.gz: for each season, role (batter,
// pitcher) and numeric ID, raw sums for the whole season ("all") and for each half ("h": [odd, even] games, the
// player's games alternated by date). Sums, not rates, so later packets derive what they need. Pass 1 finds each
// player's games and each batter's 10th-percentile bat speed (for Savant's competitive-swing rule); pass 2 sums.
// The same code runs on the engine cache (A5); columns the engine leaves blank just stay at zero counts.
// Kept in the cache folder, never committed (numeric IDs). Claude's defaults are listed in docs/overhaul/briefs/B1.md.
'use strict';
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');
const cache = require('./cache');

const OFF = new Set(['SL', 'ST', 'SV', 'CU', 'KC', 'CS', 'CH', 'FS', 'FO', 'SC']); // realdata.js's off-speed search
const BRK = new Set(['SL', 'ST', 'SV', 'CU', 'KC', 'CS']);
const FB = new Set(['FF', 'SI', 'FC']);
const NOT_PA = /caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|other_advance|runner_double_play|^game_advisory$/;
const COLS = ['game_pk', 'game_date', 'batter', 'pitcher', 'stand', 'pitch_type', 'release_speed', 'plate_x', 'plate_z',
  'sz_top', 'sz_bot', 'bb_type', 'events', 'launch_speed', 'launch_angle', 'hc_x', 'hc_y', 'delta_run_exp', 'bat_speed',
  'swing_length', 'miss_distance', 'attack_angle', 'attack_direction', 'swing_path_tilt', 'zone', 'swing', 'whiff',
  'contact', 'inplay', 'bunt', 'intercept_ball_minus_batter_pos_x_inches', 'intercept_ball_minus_batter_pos_y_inches', 'spray'];
// Spray from hc_x, hc_y with the origin at (128, 215) and pull beyond 15 deg: the choice (of 100 tried) that best matches
// Savant's own pull % on 2025 (r 0.963; the usual (125.42, 198.27) gives 0.922). The engine writes its own spray.
const K = 6; // timing model: depth ~ 1 + inside + height + speed + breaking + off-speed

const hb = (h, v, w) => { const b = Math.round(v / w); h[b] = (h[b] || 0) + 1; };
function quantHist(h, w, q) { // the q-quantile of a histogram of bin width w
  const ks = Object.keys(h).map(Number).sort((a, b) => a - b); const n = ks.reduce((s, k) => s + h[k], 0); let c = 0;
  for (const k of ks) { c += h[k]; if (c >= q * n) return k * w; }
  return NaN;
}
const add = (a, k, v) => { a[k] = (a[k] || 0) + (v === undefined ? 1 : v); };
const mom = (a, k, v) => { add(a, k + 'N'); add(a, k + 'S', v); add(a, k + 'Q', v * v); };

// Adds one pitch to an accumulator a (seen from either side). Every key is a count or a sum; see the brief for the list.
function addPitch(a, r, p10) {
  add(a, 'pit'); if (r.events && !NOT_PA.test(r.events)) add(a, 'pa');
  if (Number.isFinite(r.delta_run_exp)) { add(a, 'rvN'); add(a, 'rvS', r.delta_run_exp); }
  if (r.bunt) return;
  const t = r.pitch_type, off = OFF.has(t), inz = r.zone === 'heart' || r.zone === 'shadowIn', out = r.zone && !inz;
  const sw = r.swing === 1, wh = r.whiff === 1;
  if (r.zone) { add(a, inz ? 'zP' : 'oP'); if (sw) add(a, inz ? 'zSw' : 'oSw'); if (sw && wh && inz) add(a, 'zWh'); }
  if (out && (off || FB.has(t))) { add(a, off ? 'ooP' : 'ofP'); if (sw) add(a, off ? 'ooSw' : 'ofSw'); }
  if (!sw) return;
  add(a, 'sw'); if (wh) add(a, 'wh');
  add(a, off ? 'offSw' : 'nonSw'); if (wh) add(a, off ? 'offWh' : 'nonWh');
  if (BRK.has(t)) { add(a, 'brkSw'); if (wh) add(a, 'brkWh'); }
  if (r.release_speed >= 95) { add(a, 'v95Sw'); if (wh) add(a, 'v95Wh'); }
  if (wh && Number.isFinite(r.miss_distance)) mom(a, 'miss', r.miss_distance);
  const bs = r.bat_speed, ev = r.launch_speed;
  const comp = Number.isFinite(bs) && (bs >= p10 || (ev >= 90 && bs >= 60));
  if (comp) {
    add(a, 'cSw'); a.bsH = a.bsH || {}; hb(a.bsH, bs, 0.5); mom(a, 'bs', bs);
    if (Number.isFinite(r.swing_length)) mom(a, 'len', r.swing_length);
    if (Number.isFinite(r.attack_angle)) { mom(a, 'aa', r.attack_angle); if (r.attack_angle >= 5 && r.attack_angle <= 20) add(a, 'aaIdeal'); }
    if (Number.isFinite(r.swing_path_tilt)) mom(a, 'tilt', r.swing_path_tilt);
    if (Number.isFinite(r.attack_direction)) mom(a, 'adir', -r.attack_direction); // positive = pull side (B1 checks)
  }
  if (wh) return;
  const ix = r.intercept_ball_minus_batter_pos_x_inches, iy = r.intercept_ball_minus_batter_pos_y_inches;
  if (Number.isFinite(ix)) mom(a, 'lat', ix);
  if (Number.isFinite(iy) && Number.isFinite(r.plate_x) && Number.isFinite(r.plate_z) && Number.isFinite(r.release_speed) && r.sz_top) {
    const x = [1, r.stand === 'L' ? r.plate_x : -r.plate_x, r.plate_z - (r.sz_top + r.sz_bot) / 2, r.release_speed, BRK.has(t) ? 1 : 0, off && !BRK.has(t) ? 1 : 0];
    a.xtx = a.xtx || new Array(K * K).fill(0); a.xty = a.xty || new Array(K).fill(0);
    for (let i = 0; i < K; i++) { a.xty[i] += x[i] * iy; for (let j = 0; j < K; j++) a.xtx[i * K + j] += x[i] * x[j]; }
    add(a, 'yty', iy * iy); mom(a, 'dep', iy);
  }
  if (Number.isFinite(ev) && Number.isFinite(bs) && Number.isFinite(r.release_speed)) {
    const f = ev / (1.23 * bs + 0.23 * r.release_speed); add(a, 'sqN');
    if (f >= 0.8) { add(a, 'sq'); if (comp) add(a, 'sqComp'); if (100 * f + bs >= 164) add(a, 'blast'); }
  }
  if (r.inplay && Number.isFinite(ev) && Number.isFinite(r.launch_angle)) {
    const la = r.launch_angle; mom(a, 'ev', ev); add(a, 'hyper', Math.max(ev, 88)); a.evH = a.evH || {}; hb(a.evH, ev, 1);
    mom(a, 'la', la); if (la >= 8 && la <= 32) add(a, 'sweet');
    if (r.bb_type === 'ground_ball') add(a, 'gb'); if (r.bb_type === 'popup') add(a, 'pu');
    let spray = Number.isFinite(r.spray) ? r.spray : Number.isFinite(r.hc_x) && Number.isFinite(r.hc_y) ? Math.atan2(r.hc_x - 128, 215 - r.hc_y) * 180 / Math.PI : NaN;
    if (Number.isFinite(spray)) { add(a, 'dirN'); if ((r.stand === 'L' ? spray : -spray) > 15) add(a, 'pull'); }
    if (Number.isFinite(r.attack_angle)) mom(a, 'vwe', la - r.attack_angle);
  }
}

async function build(dir, opts) {
  opts = opts || {}; const say = opts.say || (() => {});
  const games = {}, bsH = {}; // pass 1: "season:role:id" -> { pk: date }; batters' bat speed histograms
  const key = (r, role) => r.game_date.slice(0, 4) + ':' + role + ':' + r[role];
  await cache.each(dir, (r) => {
    for (const role of ['batter', 'pitcher']) { const k = key(r, role); (games[k] = games[k] || {})[r.game_pk] = r.game_date; }
    if (r.swing === 1 && !r.bunt && Number.isFinite(r.bat_speed)) hb(bsH[key(r, 'batter')] = bsH[key(r, 'batter')] || {}, r.bat_speed, 0.5);
  }, { cols: ['game_pk', 'game_date', 'batter', 'pitcher', 'swing', 'bunt', 'bat_speed'] });
  const half = {}, p10 = {};
  for (const k in games) {
    const pks = Object.keys(games[k]).sort((a, b) => (games[k][a] < games[k][b] ? -1 : games[k][a] > games[k][b] ? 1 : a - b));
    half[k] = {}; pks.forEach((pk, i) => { half[k][pk] = i % 2; });
  }
  for (const k in bsH) p10[k] = quantHist(bsH[k], 0.5, 0.10);
  say('pass 1: ' + Object.keys(games).length + ' player-seasons');
  const out = {}; // season -> role -> id -> { all, h: [ , ], g }
  const n = await cache.each(dir, (r) => {
    const y = r.game_date.slice(0, 4), p = p10[key(r, 'batter')];
    for (const role of ['batter', 'pitcher']) {
      const s = ((out[y] = out[y] || {})[role] = out[y][role] || {}); const k = key(r, role);
      const e = (s[r[role]] = s[r[role]] || { all: {}, h: [{}, {}], g: Object.keys(games[k]).length });
      addPitch(e.all, r, p); addPitch(e.h[half[k][r.game_pk]], r, p);
    }
  }, { cols: COLS });
  const file = path.join(dir, 'tables', 'players.json.gz');
  fs.mkdirSync(path.dirname(file), { recursive: true });
  fs.writeFileSync(file, zlib.gzipSync(JSON.stringify({ schema: 'b3-tables/1', built: new Date().toISOString().slice(0, 10),
    manifest: cache.manifestHash(dir), k: K, seasons: out })));
  say('pass 2: ' + n + ' pitches -> ' + file);
  return file;
}
const load = (dir) => JSON.parse(zlib.gunzipSync(fs.readFileSync(path.join(dir, 'tables', 'players.json.gz'))));

module.exports = { build, load, quantHist, addPitch, OFF, BRK, FB, K };
