// R2.3j3t (docs/overhaul/phase2-r23.md 6.3 item 1n; state.md 324): shared readers for the triples' measuring tools. Measuring only.
//
// METHOD (written before any number of this packet was read):
//   The real balls: audit-cache-v2, 2024-2026, every ball in play that is not a bunt, with launch speed, launch angle, hit
//   coordinates and Statcast's hit_distance_sc; the result is the pitch's `events` (single, double, triple, home_run, outs).
//   The spray angle is replay.js's own (atan((hc_x - 125.42) / (198.27 - hc_y)), minus toward left field); the landing distance is
//   hit_distance_sc where Statcast gives one, else the engine's flight of the same ball. The "pull side" sign is replay.js's field():
//   a right-handed batter's pull is toward left field.
//   Sprint speed: Savant's leaderboard rows in the lb files (sprint_2024-2026.csv: player_id, sprint_speed in ft/s), joined on the
//   batter's id and the season; a batter with no row has none (those balls are left out of the speed cuts, counted).
//   The engine side runs in a scratch worktree (never in js/): the closest point's patch plus scratch-hook.patch (a read-only hook in
//   hit(), and two scratch keys, BALL.dareBat and BALL.rollDecelOF, that change nothing when absent: gametest.js 1000 7 gives the
//   closest point's checksum 6316f244 with the hook in). The tools sit in tools/lib/audit/r23j3t/ and are copied into the worktree to
//   run (load.js reads the js/ beside it).
'use strict';
const fs = require('fs');
const path = require('path');
const cache = require('../cache');

const COLS = ['game_pk', 'game_date', 'batter', 'stand', 'home_team', 'description', 'bunt', 'events', 'bb_type', 'launch_speed',
  'launch_angle', 'hc_x', 'hc_y', 'hit_distance_sc'];

// Every ball in play of the cache (not a bunt, with a speed, an angle and coordinates): { game, year, date, home, batter, stand,
// ev, la, sp, dist, res }.
async function readBalls(dir, years) {
  const out = [];
  await cache.each(dir, (r) => {
    if (r.description !== 'hit_into_play' || r.bunt || /bunt/.test(r.events || '')) return;
    if (r.launch_speed === null || r.launch_angle === null || r.hc_x === null || r.hc_y === null || !r.events) return;
    out.push({ game: r.game_pk, year: Number(String(r.game_date).slice(0, 4)), date: r.game_date, home: r.home_team, batter: r.batter,
      stand: r.stand, ev: r.launch_speed, la: r.launch_angle,
      sp: Math.atan2(r.hc_x - 125.42, 198.27 - r.hc_y) * 180 / Math.PI * (r.launch_angle < 10 ? 0.95 : 1),
      dist: r.hit_distance_sc, res: r.events });
  }, { years: years, cols: COLS });
  return out;
}

// Savant's sprint speed (ft/s) by 'year|player_id'.
function readSprint(dir) {
  const m = new Map();
  for (const y of [2024, 2025, 2026]) {
    const f = path.join(dir, 'sprint_' + y + '.csv');
    if (!fs.existsSync(f)) continue;
    const lines = fs.readFileSync(f, 'utf8').replace(/^﻿/, '').split(/\r?\n/);
    const hdr = lines[0].split('","').map((x) => x.replace(/"/g, ''));
    const ip = hdr.indexOf('player_id'), isp = hdr.indexOf('sprint_speed');
    for (const ln of lines.slice(1)) {
      if (!ln) continue;
      const c = ln.split(',').map((x) => x.replace(/"/g, ''));
      // the name field holds a comma: the last 9 fields are fixed
      const k = c.length - 9;
      const id = Number(c[k + ip - 1]), v = Number(c[k + isp - 1]);
      if (id && v) m.set(y + '|' + id, v);
    }
  }
  return m;
}

const quantile = (xs, q) => { const a = xs.slice().sort((x, y) => x - y); return a[Math.min(a.length - 1, Math.floor(q * a.length))]; };
const mean = (xs) => (xs.length ? xs.reduce((s, x) => s + x, 0) / xs.length : NaN);
const f = (x, d) => (Number.isFinite(x) ? x.toFixed(d === undefined ? 3 : d) : '  -  ');
const TB = { single: 1, double: 2, triple: 3, home_run: 4 };

// The side-aware spray the engine uses: toward the pull side positive.
const pullSp = (b) => (b.stand === 'L' ? b.sp : -b.sp);

module.exports = { readBalls, readSprint, quantile, mean, f, TB, pullSp, COLS };
