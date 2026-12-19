// The ratings overhaul's source registry (Phase 1 packet A2; docs/overhaul/phase1-plan.md sections 5 and 7).
// Each set is a list of { file, url, kind, fmt, required } for the shell's curl loop (tools/audit.js urls) and the
// smoke test (tools/audit.js smoke). Node never fetches: the downloads stay outside the repo.
// Sets: sc2024 / sc2025 / sc2026 (and sc2021-sc2023 for cache v3) (Statcast search, pitch level, one request a day, Mar 15 to Oct 5; empty days are fine),
// lb (realdata.js's leaderboards plus arm angles, active spin and the bat-tracking swing path), fg (FanGraphs pitch
// models), mlbapi (MLB Stats API players with debut dates), smoke (one file of every kind).
'use strict';
const path = require('path');
const realdata = require('../../realdata');

const SAV = 'https://baseballsavant.mlb.com';
const YEARS = realdata.YEARS;

// Required pitch-level columns (packet A2; checked present on Dec 10 for one day of each season). hit_distance_sc added in
// R2.3a (cache v2, for the flight refit; docs/overhaul/phase2-r23.md).
const PITCH_REQUIRED = ('game_pk game_date at_bat_number pitch_number inning inning_topbot batter pitcher stand p_throws ' +
  'balls strikes outs_when_up on_1b on_2b on_3b pitch_type release_speed effective_speed release_extension release_pos_x ' +
  'release_pos_z arm_angle release_spin_rate spin_axis pfx_x pfx_z plate_x plate_z sz_top sz_bot vx0 vy0 vz0 ax ay az ' +
  'description type bb_type events launch_speed launch_angle hc_x hc_y hit_distance_sc estimated_woba_using_speedangle woba_value ' +
  'woba_denom delta_run_exp bat_speed swing_length miss_distance attack_angle attack_direction swing_path_tilt ' +
  'intercept_ball_minus_batter_pos_x_inches intercept_ball_minus_batter_pos_y_inches n_thruorder_pitcher ' +
  'n_priorpa_thisgame_player_at_bat pitcher_days_since_prev_game batter_days_since_prev_game home_team age_pit age_bat').split(' ');

// One pitch-level day (the same search as realdata.js's attackSources).
const dayUrl = (d) => `${SAV}/statcast_search/csv?all=true&hfGT=R%7C&game_date_gt=${d}&game_date_lt=${d}&type=details&player_type=pitcher`;
function days(y) {
  const out = [];
  for (let t = Date.UTC(y, 2, 15); t <= Date.UTC(y, 9, 5); t += 864e5) out.push(new Date(t).toISOString().slice(0, 10));
  return out;
}
function sc(dir, y) {
  return days(y).map((d) => ({ file: path.join(dir, `sc_${d}.csv`), url: dayUrl(d), kind: 'sc', fmt: 'csv', required: PITCH_REQUIRED }));
}

// Leaderboards new in the overhaul. Their exact columns are what the smoke test records (Claude's default URLs; A2 confirms).
const armAngle = (y) => `${SAV}/leaderboard/pitcher-arm-angles?batSide=&dateStart=&dateEnd=&gameType=R&groupBy=&min=q` +
  `&minGroupPitches=1&perspective=back&pitchHand=&pitchType=&season=${y}&size=small&sort=ascending&team=&csv=true`;
const activeSpin = (y) => `${SAV}/leaderboard/active-spin?year=${y}_spin-based&min=50&hand=&csv=true`;
const swingPath = (y) => `${SAV}/leaderboard/bat-tracking/swing-path-attack-angle?dateStart=&dateEnd=&gameType=Regular` +
  `&minSwings=100&minGroupSwings=1&seasonStart=${y}&seasonEnd=${y}&type=batter&csv=true`; // min=q with dates gave a header only
function lbExtra(dir, y) {
  return [
    { file: path.join(dir, `armangle_${y}.csv`), url: armAngle(y), kind: 'armangle', fmt: 'csv', required: ['ball_angle'] },
    { file: path.join(dir, `activespin_${y}.csv`), url: activeSpin(y), kind: 'activespin', fmt: 'csv', required: [] },
    { file: path.join(dir, `swingpath_${y}.csv`), url: swingPath(y), kind: 'swingpath', fmt: 'csv', required: ['attack_angle'] },
  ];
}
// realdata.js's sources (bat-tracking by season is its battrack_Y), tagged by kind: the file name without its year
// and, for the movement boards, without the pitch type.
const kindOf = (f) => path.basename(f).replace(/\.(csv|html)$/, '').replace(/_(\d{4})$/, '').replace(/^move_[A-Z]+$/, 'move')
  .replace(/^(grid|spray|bbt)_.*$/, '$1');
function lb(dir) {
  const old = realdata.sources(dir).map(([file, url]) => ({ file, url, kind: kindOf(file), fmt: /\.html$/.test(file) ? 'html' : 'csv', required: [] }));
  return old.concat(...YEARS.map((y) => lbExtra(dir, y)));
}

// FanGraphs' leaderboard API (the JSON behind its pages; type=36 is the pitch-model board: Stuff+, Location+, Pitching+).
const fgUrl = (y) => 'https://www.fangraphs.com/api/leaders/major-league/data?age=&pos=all&stats=pit&lg=all&qual=0' +
  `&season=${y}&season1=${y}&startdate=&enddate=&month=0&hand=&team=0&pageitems=2000000000&pagenum=1&ind=0&rost=0` +
  '&players=&type=36&postseason=&sortdir=default&sortstat=sp_pitching';
function fg(dir) {
  return YEARS.map((y) => ({ file: path.join(dir, `fg_${y}.json`), url: fgUrl(y), kind: 'fg', fmt: 'json', list: 'data',
    required: ['playerid', 'xMLBAMID', 'sp_stuff', 'sp_location', 'sp_pitching'] }));
}

// MLB Stats API: every player on an MLB roster that season, with the debut date.
function mlbapi(dir) {
  return YEARS.map((y) => ({ file: path.join(dir, `mlbapi_${y}.json`), url: `https://statsapi.mlb.com/api/v1/sports/1/players?season=${y}`,
    kind: 'mlbapi', fmt: 'json', list: 'people', required: ['id', 'mlbDebutDate', 'birthDate'] }));
}

// One file of every kind: a midsummer Wednesday of each season's pitches, then the 2025 file of each other kind.
const SMOKE_DAYS = ['2024-07-10', '2025-07-09', '2026-07-08'];
function smoke(dir) {
  const out = SMOKE_DAYS.map((d) => ({ file: path.join(dir, `sc_${d}.csv`), url: dayUrl(d), kind: 'sc', fmt: 'csv', required: PITCH_REQUIRED }));
  const seen = new Set();
  for (const s of lb(dir).concat(fg(dir), mlbapi(dir))) {
    const y = (path.basename(s.file).match(/_(\d{4})\./) || [])[1];
    if (seen.has(s.kind) || (y && y !== '2025')) continue;
    seen.add(s.kind); out.push(s);
  }
  return out;
}

const SETS = {
  sc2024: (dir) => sc(dir, 2024), sc2025: (dir) => sc(dir, 2025), sc2026: (dir) => sc(dir, 2026),
  // Cache v3 (Dec 19, 2026; state.md 392): earlier seasons for year-to-year reads (aging, repeatability), not calibration targets.
  sc2021: (dir) => sc(dir, 2021), sc2022: (dir) => sc(dir, 2022), sc2023: (dir) => sc(dir, 2023),
  lb, fg, mlbapi, smoke,
};

module.exports = { SETS, PITCH_REQUIRED, SMOKE_DAYS, days, kindOf };
