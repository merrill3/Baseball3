// Builds tools/lib/real.js from the downloads that tools/realdata.js lists (step 1.5). Node only.
// Each stat gets its spread over the 2024-2026 player-seasons that pass the minimums (hitters 250+ plate
// appearances, pitchers 250+ batters faced; other minimums as noted), pooled: min, p1, p5, p25, p50, p75,
// p95, p99, max, mean. Per-unit slopes are least-squares fits across player-seasons (y per unit of x),
// with the year-to-year version where it is cleaner (a pitcher's change in velocity against his change in
// strikeouts). No player names are kept.
'use strict';
const fs = require('fs');
const path = require('path');

function parseCSV(text) {
  text = text.replace(/^﻿/, '');
  const rows = [];
  let row = [], cell = '', q = false;
  for (let i = 0; i < text.length; i++) {
    const c = text[i];
    if (q) {
      if (c === '"' && text[i + 1] === '"') { cell += '"'; i++; } else if (c === '"') q = false; else cell += c;
    } else if (c === '"') q = true;
    else if (c === ',') { row.push(cell); cell = ''; }
    else if (c === '\n' || c === '\r') {
      if (c === '\r' && text[i + 1] === '\n') i++;
      row.push(cell); cell = '';
      if (row.length > 1 || row[0] !== '') rows.push(row);
      row = [];
    } else cell += c;
  }
  if (cell !== '' || row.length) { row.push(cell); rows.push(row); }
  const head = rows.shift() || [];
  return rows.map((r) => { const o = {}; head.forEach((h, i) => { o[h] = r[i]; }); return o; });
}

// One Baseball-Reference table (by its id) as rows of { data-stat: text }; tables hidden in comments count.
function brefTable(html, id) {
  html = html.replace(/<!--|-->/g, '');
  const i = html.indexOf('id="' + id + '"');
  if (i < 0) return [];
  const j = html.indexOf('</table>', i);
  const body = html.slice(i, j);
  const rows = [];
  const re = /<tr[^>]*>([\s\S]*?)<\/tr>/g;
  let m;
  while ((m = re.exec(body))) {
    const o = {};
    const cre = /<t[hd][^>]*data-stat="([^"]+)"[^>]*>([\s\S]*?)<\/t[hd]>/g;
    let c;
    while ((c = cre.exec(m[1]))) o[c[1]] = c[2].replace(/<[^>]+>/g, '').replace(/&nbsp;/g, ' ').trim();
    if (Object.keys(o).length > 2) rows.push(o);
  }
  return rows;
}

function num(v) {
  if (v === undefined || v === null) return NaN;
  const s = String(v).trim().replace('%', '').replace(/,/g, '');
  return s === '' ? NaN : Number(s);
}

function quant(sorted, p) {
  if (!sorted.length) return NaN;
  const x = p * (sorted.length - 1), i = Math.floor(x), f = x - i;
  return i + 1 < sorted.length ? sorted[i] + f * (sorted[i + 1] - sorted[i]) : sorted[i];
}

function r3(x) { return Number.isFinite(x) ? Math.round(x * 1000) / 1000 : null; }

function spread(xs) {
  const v = xs.filter(Number.isFinite).sort((a, b) => a - b);
  if (!v.length) return null;
  const mean = v.reduce((a, b) => a + b, 0) / v.length;
  const out = { n: v.length, mean: r3(mean) };
  for (const [k, p] of [['min', 0], ['p1', 0.01], ['p5', 0.05], ['p25', 0.25], ['p50', 0.5], ['p75', 0.75], ['p95', 0.95], ['p99', 0.99], ['max', 1]]) out[k] = r3(quant(v, p));
  return out;
}

// y = a + b x by least squares, with b's standard error and r.
function fit(pairs) {
  const p = pairs.filter(([x, y]) => Number.isFinite(x) && Number.isFinite(y));
  const n = p.length;
  if (n < 10) return null;
  let sx = 0, sy = 0;
  for (const [x, y] of p) { sx += x; sy += y; }
  const mx = sx / n, my = sy / n;
  let sxx = 0, sxy = 0, syy = 0;
  for (const [x, y] of p) { sxx += (x - mx) * (x - mx); sxy += (x - mx) * (y - my); syy += (y - my) * (y - my); }
  const b = sxy / sxx, a = my - b * mx;
  const res = Math.max(0, syy - b * sxy) / Math.max(1, n - 2);
  return { n: n, per: r3(b), se: r3(Math.sqrt(res / sxx)), r: r3(sxy / Math.sqrt(sxx * syy)), at: r3(mx), mean: r3(my) };
}

module.exports = function build(dir, sources) {
  const YEARS = [2024, 2025, 2026];
  const read = (f) => {
    const p = path.join(dir, f);
    if (!fs.existsSync(p) || fs.statSync(p).size < 100) return null;
    return parseCSV(fs.readFileSync(p, 'utf8'));
  };
  const missing = [];
  const rowsOf = (prefix) => {
    const all = [];
    for (const y of YEARS) {
      const r = read(prefix + '_' + y + '.csv');
      if (!r) { missing.push(prefix + '_' + y); continue; }
      for (const row of r) { row.__year = y; all.push(row); }
    }
    return all;
  };
  const pct = {}, slope = {}, notes = {};
  const put = (name, rows, col, keep, scale) => {
    const xs = rows.filter(keep || (() => true)).map((r) => num(typeof col === 'function' ? col(r) : r[col]) * (scale || 1));
    const s = spread(xs);
    if (s) pct[name] = s; else missing.push(name);
  };

  // Hitters (custom leaderboard, 250+ PA).
  const bat = rowsOf('bat');
  const B = (k, col, scale) => put('bat.' + k, bat, col || k, null, scale);
  for (const k of ['k_percent', 'bb_percent', 'batting_avg', 'on_base_percent', 'slg_percent', 'isolated_power', 'babip',
    'exit_velocity_avg', 'launch_angle_avg', 'sweet_spot_percent', 'barrel_batted_rate', 'hard_hit_percent', 'z_swing_percent',
    'oz_swing_percent', 'iz_contact_percent', 'oz_contact_percent', 'whiff_percent', 'swing_percent', 'pull_percent',
    'straightaway_percent', 'opposite_percent', 'groundballs_percent', 'flyballs_percent', 'linedrives_percent', 'popups_percent',
    'f_strike_percent', 'avg_best_speed', 'avg_hyper_speed', 'xwoba', 'woba']) B(k);
  put('bat.zswing_minus_chase', bat, (r) => num(r.z_swing_percent) - num(r.oz_swing_percent));
  put('bat.hr_per_pa', bat, (r) => 100 * num(r.b_home_run) / num(r.pa));

  // Hitters' exit-speed leaderboard (100+ batted balls): max and the hardest half.
  const evb = rowsOf('ev_bat');
  for (const k of ['max_hit_speed', 'avg_hit_speed', 'ev50', 'ev95percent', 'brl_percent', 'avg_distance', 'max_distance', 'fbld', 'gb']) put('evbat.' + k, evb, k);

  // Bat tracking (300+ competitive swings).
  const bt = rowsOf('battrack');
  for (const k of ['avg_bat_speed', 'swing_length']) put('track.' + k, bt, k);
  for (const k of ['hard_swing_rate', 'squared_up_per_bat_contact', 'squared_up_per_swing', 'blast_per_bat_contact', 'blast_per_swing', 'whiff_per_swing']) put('track.' + k, bt, k, null, 100);

  // Grouped searches: per batter, swings and whiffs against 95+ mph, breaking and off-speed, chases.
  const rate = (prefix, a, b, min, scale) => {
    const rows = rowsOf(prefix).filter((r) => num(r[b]) >= min);
    return rows.map((r) => (scale || 100) * num(r[a]) / num(r[b]));
  };
  const s95 = rowsOf('s_95').filter((r) => num(r.swings) >= 60);
  put('vs95.whiff_per_swing', s95, (r) => 100 * num(r.whiffs) / num(r.swings));
  put('vs95.launch_speed', s95, 'launch_speed');
  put('vs95.xwoba', s95, 'xwoba');
  const sall = rowsOf('s_all').filter((r) => num(r.pa) >= 250);
  put('all.whiff_per_swing', sall, (r) => 100 * num(r.whiffs) / num(r.swings));
  put('all.bat_speed', sall, 'bat_speed');
  const soff = rowsOf('s_off').filter((r) => num(r.swings) >= 100);
  put('off.whiff_per_swing', soff, (r) => 100 * num(r.whiffs) / num(r.swings));
  const soffo = rowsOf('s_offout').filter((r) => num(r.pitches) >= 150);
  put('off.chase', soffo, (r) => 100 * num(r.swings) / num(r.pitches));
  const sfbo = rowsOf('s_fbout').filter((r) => num(r.pitches) >= 150);
  put('fb.chase', sfbo, (r) => 100 * num(r.swings) / num(r.pitches));
  // Recognition's own stat against the hitter's fastball chase: off-speed chase minus fastball chase.
  {
    const fb = {};
    for (const r of sfbo) fb[r.player_id + ':' + r.__year] = 100 * num(r.swings) / num(r.pitches);
    put('off.chase_minus_fb', soffo, (r) => 100 * num(r.swings) / num(r.pitches) - fb[r.player_id + ':' + r.__year]);
  }

  // Swing/take run value (qualified hitters), per 100 pitches seen.
  const st = rowsOf('swingtake');
  put('swingtake.runs_all', st, 'runs_all');
  put('swingtake.runs_per100', st, (r) => 100 * num(r.runs_all) / num(r.pitches));

  // Pitchers (custom leaderboard, 250+ batters faced).
  const pit = rowsOf('pit').filter((r) => num(r.pa) >= 250);
  for (const k of ['k_percent', 'bb_percent', 'p_era', 'batting_avg', 'slg_percent', 'on_base_percent', 'exit_velocity_avg',
    'hard_hit_percent', 'barrel_batted_rate', 'groundballs_percent', 'flyballs_percent', 'oz_swing_percent', 'z_swing_percent',
    'whiff_percent', 'iz_contact_percent', 'edge_percent', 'meatball_percent', 'in_zone_percent', 'ff_avg_speed',
    'fastball_avg_speed', 'xwoba', 'woba']) put('pit.' + k, pit, k);
  put('pit.hr_per_pa', pit, (r) => 100 * num(r.p_home_run) / num(r.pa));
  // (Session 24, the review: sp.ip_per_start is gone; it divided every inning, relief included, by every game. Innings per start
  // are Baseball-Reference's, sp.innings_per_start.)
  const evp = rowsOf('ev_pit');
  for (const k of ['max_hit_speed', 'avg_hit_speed', 'ev95percent', 'brl_percent']) put('evpit.' + k, evp, k);

  // Pitch types: whiff %, run value per 100, hard-hit % (arsenal, 50+ PA ending on the pitch), and
  // movement against the type's average at its speed (inches; movement leaderboard, 50+ pitches).
  const ars = rowsOf('arsenal');
  const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'KC', 'SV', 'CH', 'FS'];
  const move = {};
  for (const t of TYPES) {
    const m = rowsOf('move_' + t);
    if (!m.length) continue;
    for (const r of m) move[t + ':' + r.pitcher_id + ':' + r.__year] = r;
    put('move.' + t + '.speed', m, 'avg_speed');
    put('move.' + t + '.diff_z', m, 'diff_z');
    put('move.' + t + '.diff_x', m, 'diff_x');
    put('move.' + t + '.pitches', m, 'pitches_thrown');
    const a = ars.filter((r) => r.pitch_type === t);
    put('type.' + t + '.whiff', a, 'whiff_percent');
    put('type.' + t + '.rv100', a, 'run_value_per_100');
    put('type.' + t + '.hard_hit', a, 'hard_hit_percent');
    put('type.' + t + '.usage', a, 'pitch_usage');
    // Per inch of movement beyond the type's average (both directions together, as total extra break).
    const joined = a.map((r) => [r, move[t + ':' + r.player_id + ':' + r.__year]]).filter(([, m2]) => m2);
    const extra = (m2) => Math.hypot(num(m2.diff_z), num(m2.diff_x));
    slope['whiff.per_inch.' + t] = fit(joined.map(([r, m2]) => [extra(m2), num(r.whiff_percent)]));
    slope['rv100.per_inch.' + t] = fit(joined.map(([r, m2]) => [extra(m2), num(r.run_value_per_100)]));
    slope['whiff.per_mph.' + t] = fit(joined.map(([r, m2]) => [num(m2.avg_speed), num(r.whiff_percent)]));
    slope['rv100.per_mph.' + t] = fit(joined.map(([r, m2]) => [num(m2.avg_speed), num(r.run_value_per_100)]));
  }

  // Velocity per mph, across pitchers (250+ BF) and year to year (the same pitcher in back-to-back seasons).
  const fbv = (r) => num(r.ff_avg_speed) || num(r.fastball_avg_speed);
  for (const k of ['k_percent', 'bb_percent', 'whiff_percent', 'exit_velocity_avg', 'hard_hit_percent', 'xwoba', 'p_era', 'oz_swing_percent', 'groundballs_percent']) {
    slope['velo.' + k] = fit(pit.map((r) => [fbv(r), num(r[k])]));
    const by = {};
    for (const r of pit) by[r.player_id + ':' + r.__year] = r;
    const d = [];
    for (const r of pit) {
      const prev = by[r.player_id + ':' + (r.__year - 1)];
      if (prev) d.push([fbv(r) - fbv(prev), num(r[k]) - num(prev[k])]);
    }
    slope['dvelo.' + k] = fit(d);
  }

  // Bat speed per mph, across hitters (bat tracking joined to the exit-speed and custom leaderboards).
  {
    const ev = {}, cu = {};
    for (const r of evb) ev[r.player_id + ':' + r.__year] = r;
    for (const r of bat) cu[r.player_id + ':' + r.__year] = r;
    const j = bt.map((r) => [num(r.avg_bat_speed), ev[r.id + ':' + r.__year], cu[r.id + ':' + r.__year], r]);
    for (const k of ['max_hit_speed', 'avg_hit_speed', 'ev50', 'ev95percent', 'brl_percent']) slope['batspeed.' + k] = fit(j.filter((x) => x[1]).map((x) => [x[0], num(x[1][k])]));
    for (const k of ['k_percent', 'isolated_power', 'iz_contact_percent', 'whiff_percent', 'xwoba', 'hard_hit_percent', 'barrel_batted_rate']) slope['batspeed.' + k] = fit(j.filter((x) => x[2]).map((x) => [x[0], num(x[2][k])]));
    slope['batspeed.squared_up_per_bat_contact'] = fit(j.map((x) => [x[0], 100 * num(x[3].squared_up_per_bat_contact)]));
    // Squared-up rate (Contact and Timing's realized share) against average exit speed, at bat speed.
    slope['squared.avg_hit_speed'] = fit(j.filter((x) => x[1]).map((x) => [100 * num(x[3].squared_up_per_bat_contact), num(x[1].avg_hit_speed)]));
  }

  // Running: sprint speed (10+ competitive runs) and home to first; per ft/s against baserunning runs.
  const spd = rowsOf('sprint');
  put('run.sprint_speed', spd, 'sprint_speed');
  put('run.hp_to_1b', spd.filter((r) => num(r.hp_to_1b) > 0), 'hp_to_1b');
  const brv = rowsOf('brv');
  put('run.runner_runs_tot', brv, 'runner_runs_tot');
  put('run.runner_runs_XB', brv, 'runner_runs_XB');
  put('run.runner_runs_SBX', brv, 'runner_runs_SBX');
  {
    const s = {};
    for (const r of spd) s[r.player_id + ':' + r.__year] = num(r.sprint_speed);
    slope['sprint.runner_runs_XB'] = fit(brv.map((r) => [s[r.player_id + ':' + r.__year], num(r.runner_runs_XB)]));
    slope['sprint.runner_runs_tot'] = fit(brv.map((r) => [s[r.player_id + ':' + r.__year], num(r.runner_runs_tot)]));
    const cu = {};
    for (const r of bat) cu[r.player_id + ':' + r.__year] = r;
    slope['sprint.babip'] = fit(spd.filter((r) => cu[r.player_id + ':' + r.__year]).map((r) => [num(r.sprint_speed), num(cu[r.player_id + ':' + r.__year].babip)]));
  }

  // Fielding: arm strength by position (throws at that position), outs above average, jumps, catchers.
  const arm = rowsOf('arm');
  for (const pos of ['1b', '2b', '3b', 'ss', 'lf', 'cf', 'rf']) put('arm.' + pos, arm.filter((r) => num(r['total_throws_' + pos]) >= 50 && num(r['arm_' + pos]) > 0), 'arm_' + pos);
  const oaa = rowsOf('oaa');
  put('oaa.outs_above_average', oaa, 'outs_above_average');
  for (const pos of ['SS', '2B', '3B', '1B', 'LF', 'CF', 'RF']) {
    put('oaa.' + pos, oaa.filter((r) => r.primary_pos_formatted === pos), 'outs_above_average');
    put('oaa.' + pos + '.success_added', oaa.filter((r) => r.primary_pos_formatted === pos), (r) => num(r.actual_success_rate_formatted) - num(r.adj_estimated_success_rate_formatted));
  }
  const jump = rowsOf('ofjump');
  for (const k of ['rel_league_bootup_distance', 'rel_league_reaction_distance', 'rel_league_burst_distance', 'rel_league_routing_distance', 'f_bootup_distance']) put('jump.' + k, jump, k);
  const fr = rowsOf('frame');
  put('frame.rv_tot', fr, 'rv_tot');
  put('frame.strike_rate', fr, 'pct_tot', null, 100);
  put('frame.rv_per_1000', fr, (r) => 1000 * num(r.rv_tot) / num(r.pitches));
  const pop = rowsOf('pop');
  put('catch.pop_2b', pop.filter((r) => num(r.pop_2b_sba_count) >= 5), 'pop_2b_sba');
  put('catch.exchange', pop, 'exchange_2b_3b_sba');
  put('catch.arm', pop, 'maxeff_arm_2b_3b_sba');

  // Baseball-Reference: players' extra bases taken and steals, starters' pitches, league rates by year.
  const bref = (f, id) => {
    const p = path.join(dir, f);
    return fs.existsSync(p) ? brefTable(fs.readFileSync(p, 'utf8'), id) : (missing.push(f), []);
  };
  const league = {};
  for (const y of YEARS) {
    const br = bref('bref_baserun_' + y + '.html', 'players_baserunning_batting').map((r) => Object.assign(r, { __year: y }));
    (pct.__br = pct.__br || []).push(...br);
    const st = bref('bref_starter_' + y + '.html', 'players_starter_pitching').map((r) => Object.assign(r, { __year: y }));
    (pct.__st = pct.__st || []).push(...st);
    const lg = (rows) => rows.find((r) => /League Average/i.test(r.team_name || '')) || {};
    const tb = lg(bref('bref_baserun_' + y + '.html', 'teams_baserunning_batting'));
    const ts = lg(bref('bref_starter_' + y + '.html', 'teams_starter_pitching'));
    const tp = lg(bref('bref_pitches_' + y + '.html', 'teams_pitches_batting'));
    league[y] = { xbt: num(tb.extra_bases_taken_perc), sbPct: num(tb.stolen_base_perc), ipPerStart: num(ts.innings_per_start),
      pitchesPerStart: num(ts.pitches_per_start), pitchesPerPa: num(tp.pitches_per_pa), contactPct: num(tp.contact_perc),
      firstPitchSwing: num(tp.first_pitch_swings_perc) };
  }
  const opp = (r) => num(r.on_first_single) + num(r.on_second_single) + num(r.on_first_double);
  put('br.xbt', pct.__br.filter((r) => opp(r) >= 25), 'extra_bases_taken_perc');
  put('br.sb_perc', pct.__br.filter((r) => num(r.SB) + num(r.CS) >= 10), 'stolen_base_perc');
  put('br.outs_on_base_per_opp', pct.__br.filter((r) => opp(r) >= 25), (r) => 100 * num(r.outs_on_base) / opp(r));
  put('sp.pitches_per_start', pct.__st.filter((r) => num(r.GS) >= 10), 'pitches_per_start');
  put('sp.innings_per_start', pct.__st.filter((r) => num(r.GS) >= 10), 'innings_per_start');
  delete pct.__br; delete pct.__st;
  {
    const p2 = path.join(dir, 'bref_field.html');
    const rows = fs.existsSync(p2) ? brefTable(fs.readFileSync(p2, 'utf8'), 'teams_standard_fielding') : [];
    for (const y of YEARS) {
      const r = rows.find((x) => x.year_ID === String(y));
      // The first table is per team-game (the second holds totals).
      if (r) Object.assign(league[y], { errorsPerTeamGame: num(r.E_def), dpPerTeamGame: num(r.DP_def), fieldingPct: num(r.fielding_perc) });
    }
    const p3 = path.join(dir, 'bref_bat.html');
    const bat2 = fs.existsSync(p3) ? brefTable(fs.readFileSync(p3, 'utf8'), 'teams_standard_batting') : [];
    for (const y of [2019, 2023].concat(YEARS)) {
      const r = bat2.find((x) => x.year_ID === String(y));
      if (!r) continue;
      const pa = num(r.PA);
      league[y] = Object.assign(league[y] || {}, { runs: num(r.R), hits: num(r.H), doubles: num(r['2B']), triples: num(r['3B']), hr: num(r.HR),
        sb: num(r.SB), cs: num(r.CS), avg: num(r.batting_avg), obp: num(r.onbase_perc), slg: num(r.slugging_perc), pa: pa,
        k: 100 * num(r.SO) / pa, bb: 100 * num(r.BB) / pa });
    }
  }

  const { BB_TYPES, EV_BANDS, SPRAY } = require('../realdata');
  const out = {
    built: new Date().toISOString().slice(0, 10),
    seasons: YEARS,
    minimums: 'hitters 250+ PA; pitchers 250+ batters faced; bat tracking 300+ competitive swings; exit-speed leaderboards 100+ batted balls; sprint 10+ competitive runs; arm 50+ throws at the position; OAA, framing, swing/take, baserunning: Savant qualified; pop time 5+ steal attempts; pitch types 50+ PA (arsenal) and 50+ pitches (movement)',
    sources: 'Baseball Savant (baseballsavant.mlb.com) leaderboards and grouped Statcast searches; Baseball-Reference (www.baseball-reference.com). URLs: node tools/realdata.js --urls DIR',
    note: 'Spreads are over player-seasons pooled across the seasons; slopes are least-squares fits across player-seasons (per = y per unit of x; dvelo = the same pitcher year to year).',
    missing: missing,
    league: league,
    pct: pct,
    slope: slope,
    notes: notes,
    batted: batted(dir, BB_TYPES, EV_BANDS, SPRAY, missing),
    attack: previous().attack || null // Session 30: from its own downloads (--attack), kept through a full build
  };
  write(out);
  console.log('wrote tools/lib/real.js: ' + Object.keys(pct).length + ' spreads, ' + Object.keys(slope).length + ' slopes; missing: ' + (missing.join(', ') || 'none'));
};

function write(out) {
  fs.writeFileSync(path.join(__dirname, 'real.js'), '// Real MLB targets for step 1.5, built by `node tools/realdata.js --build DIR` (tools/lib/realbuild.js).\n' +
    '// Generated: do not edit by hand. No player names.\n\'use strict\';\nmodule.exports = ' + JSON.stringify(out, null, 1) + ';\n');
}

// League batted balls (step 1.5 task 3): the grouped searches by batting team summed into league rows.
//   types[year][type] = { n, share, avg, slg, hr (home runs per batted ball), ev, la }
//   grid[type][band]  = { n, share (of all 2024 batted balls), avg, slg, hr }, bands like '95-100' (mph)
function batted(dir, types, bands, spray, missing) {
  const sum = (f) => {
    const p = path.join(dir, f);
    if (!fs.existsSync(p) || fs.statSync(p).size < 100) { if (missing) missing.push(f); return null; }
    const s = { n: 0, ab: 0, h: 0, tb: 0, hr: 0, ev: 0, la: 0 };
    for (const r of parseCSV(fs.readFileSync(p, 'utf8'))) {
      const n = num(r.bip) || num(r.pitches) || 0;
      s.n += n; s.ab += num(r.abs) || 0; s.h += num(r.hits) || 0; s.hr += num(r.hrs) || 0;
      s.tb += (num(r.singles) || 0) + 2 * (num(r.doubles) || 0) + 3 * (num(r.triples) || 0) + 4 * (num(r.hrs) || 0);
      if (Number.isFinite(num(r.launch_speed))) s.ev += n * num(r.launch_speed);
      if (Number.isFinite(num(r.launch_angle))) s.la += n * num(r.launch_angle);
    }
    return s;
  };
  const row = (s, total) => ({ n: s.n, share: r3(s.n / total), avg: r3(s.h / s.ab), slg: r3(s.tb / s.ab), hr: r3(s.hr / s.n), ev: r3(s.ev / s.n), la: r3(s.la / s.n) });
  const out = { types: {}, grid: {}, note: 'Statcast regular season, batted balls by Savant type (ground ball under 10 degrees, line drive 10-25, fly ball 25-50, pop-up over 50); hr is home runs per batted ball; grid shares are of all 2024 batted balls (bands overlap at their edges by a few balls).' };
  for (const y of [2024, 2025, 2026]) {
    const s = {};
    for (const t of types) s[t] = sum(`bbt_${t}_${y}.csv`);
    if (types.some((t) => !s[t])) continue;
    const total = types.reduce((a, t) => a + s[t].n, 0);
    out.types[y] = {};
    for (const t of types) out.types[y][t] = row(s[t], total);
  }
  const cells = {};
  let total = 0;
  for (const t of types) for (const [lo, hi] of bands) { const c = sum(`grid_${t}_${lo}_${hi}.csv`); if (c) { cells[t + ':' + lo + '-' + hi] = c; total += c.n; } }
  for (const t of types) {
    out.grid[t] = {};
    for (const [lo, hi] of bands) { const c = cells[t + ':' + lo + '-' + hi]; if (c) { const r = row(c, total); delete r.ev; delete r.la; out.grid[t][lo + '-' + hi] = r; } }
  }
  // spray[type][direction] = { n, share (of that type's 2024 batted balls), avg, slg, hr, ev, la }
  out.spray = {};
  for (const t of types) {
    const c = {};
    for (const d of spray || []) c[d] = sum(`spray_${t}_${d}.csv`);
    if ((spray || []).some((d) => !c[d])) continue;
    const n = spray.reduce((a, d) => a + c[d].n, 0);
    out.spray[t] = {};
    for (const d of spray) out.spray[t][d.toLowerCase()] = row(c[d], n);
  }
  return out;
}

// Only the batted-ball tables, kept with the rest of the current real.js (node tools/realdata.js --batted DIR).
function battedOnly(dir, types, bands, spray) {
  const file = path.join(__dirname, 'real.js');
  delete require.cache[require.resolve(file)];
  const out = Object.assign({}, require(file));
  out.batted = batted(dir, types, bands, spray, null);
  write(out);
  console.log('wrote tools/lib/real.js: batted-ball tables for ' + Object.keys(out.batted.types).join(', ') + ' and the 2024 grid');
}

function previous() {
  const file = path.join(__dirname, 'real.js');
  try { delete require.cache[require.resolve(file)]; return require(file); } catch (e) { return {}; }
}

// Contact by Savant's attack zone (Session 30, M2 step 2.1a task 4): every pitch of the given days. Zones as Session 14 read
// them: the strike zone (17 in wide, the batter's own top and bottom) padded by the ball's radius on every side; u, the
// larger of the distances from its middle across and up or down as a share of its half-width and half-height: heart up
// to 0.67, shadow (edge) to 1.33 (shadowIn inside the zone, shadowOut outside), chase to 2, waste beyond. Per zone: pitches,
// swings, whiffs (swinging strikes and foul tips) and fouls; on balls in play exit speed, hard-hit (95+ mph), sweet-spot
// (8-32 degrees) and barrel shares, xwOBA and wOBA on contact (Savant's estimated and actual values). Bunts left out.
function attackOnly(files, days) {
  const R = 1.45 / 12, acc = {}; // the ball's radius, feet
  const row = (k) => acc[k] || (acc[k] = { n: 0, sw: 0, whiff: 0, foul: 0, bip: 0, evN: 0, ev: 0, hard: 0, sweet: 0, barrel: 0, xwN: 0, xw: 0, wN: 0, w: 0 });
  for (const f of files) {
    const rows = parseCSV(fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, ''));
    for (const c of rows) {
      if (c.game_type !== 'R') continue;
      const x = num(c.plate_x), z = num(c.plate_z), top = num(c.sz_top), bot = num(c.sz_bot);
      if (![x, z, top, bot].every(Number.isFinite)) continue;
      const d = c.description || '';
      if (/bunt/.test(d)) continue;
      const hw = 17 / 24 + R, zt = top + R, zb = bot - R, hh = (zt - zb) / 2;
      const u = Math.max(Math.abs(x) / hw, Math.abs(z - (zt + zb) / 2) / hh);
      const zone = u <= 0.67 ? 'heart' : u <= 1.33 ? (u <= 1 ? 'shadowIn' : 'shadowOut') : u <= 2 ? 'chase' : 'waste';
      const swing = /swinging_strike|foul|hit_into_play/.test(d);
      for (const k of [zone, zone.startsWith('shadow') ? 'shadow' : null, 'all']) {
        if (!k) continue;
        const a = row(k);
        a.n++;
        if (!swing) continue;
        a.sw++;
        if (/swinging_strike/.test(d) || d === 'foul_tip') a.whiff++;
        else if (d === 'foul') a.foul++;
        if (d !== 'hit_into_play') continue;
        a.bip++;
        const ev = num(c.launch_speed), la = num(c.launch_angle), xw = num(c.estimated_woba_using_speedangle), w = num(c.woba_value);
        if (Number.isFinite(ev)) { a.evN++; a.ev += ev; if (ev >= 95) a.hard++; if (la >= 8 && la <= 32) a.sweet++; if (c.launch_speed_angle === '6') a.barrel++; }
        if (Number.isFinite(xw)) { a.xwN++; a.xw += xw; }
        if (Number.isFinite(w)) { a.wN++; a.w += w; }
      }
    }
  }
  const pc = (x, y) => (y ? Math.round(1000 * x / y) / 10 : null);
  const zones = {};
  for (const k in acc) {
    const a = acc[k];
    zones[k] = { share: pc(a.n, acc.all.n), swing: pc(a.sw, a.n), whiff: pc(a.whiff, a.sw), foul: pc(a.foul, a.sw), bip: a.bip,
      ev: r3(a.ev / a.evN), hard: pc(a.hard, a.evN), sweet: pc(a.sweet, a.evN), barrel: pc(a.barrel, a.evN), xwobacon: r3(a.xw / a.xwN), wobacon: r3(a.w / a.wN) };
  }
  const out = Object.assign({}, previous());
  out.attack = { days: days, pitches: acc.all.n, zones: zones,
    note: 'Statcast regular season, every pitch of the listed days (bunts left out); Savant attack zones from the zone padded by the ball\'s radius (heart to 0.67 of the half-size, shadow to 1.33, chase to 2, waste beyond; shadowIn / shadowOut inside or outside the zone). whiff and foul are per swing; ev, hard (95+ mph), sweet (8-32 degrees), barrel, xwobacon and wobacon on balls in play.' };
  write(out);
  console.log('wrote tools/lib/real.js: contact by attack zone from ' + acc.all.n + ' pitches (' + days.length + ' days)');
}

// Step 2.1e's tables (Session 34; node tools/realdata.js --pitching DIR), kept with the rest of the current real.js:
//   pct['pit.f_strike_percent']  first-pitch strike % (Savant's custom leaderboard, 250+ batters faced): Command's new job
//   usage     how much more pitchers throw their better off-speed pitches (Savant's pitch-arsenal stats, 50+ PA ending on the
//             pitch): within each pitcher-season with two or more breaking or off-speed pitches, the log of a pitch's usage
//             (less its type's mean) on its whiff % (less its type's mean), both less the pitcher's own means: log usage per
//             whiff point; and the share of those pitches his best one (by whiff against its type) takes
//   changeup  change-up whiff % by its speed gap under his fastball (the faster of his four-seam and sinker; Savant's
//             arsenal speeds, 100+ pitches), and whiff points per mph of gap at the same fastball
//   popups    pop-ups as a share of balls in play by pitch height in the batter's zone (below its lower third, its middle third,
//             its upper third, above it), four-seamers, sinkers and cutters, and off-speed pitches (every pitch of the attack days)
function pitchingOnly(dir, years, files) {
  const rows = (f) => parseCSV(fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, ''));
  const out = Object.assign({}, previous());
  out.pct = Object.assign({}, out.pct);
  const fs1 = [];
  for (const y of years) for (const r of rows(path.join(dir, 'fstrike_' + y + '.csv'))) if (num(r.pa) >= 250) fs1.push(num(r.f_strike_percent));
  out.pct['pit.f_strike_percent'] = spread(fs1);
  // Usage by quality.
  const OFFS = { SL: 'SL', ST: 'SL', SV: 'SL', CU: 'CU', KC: 'CU', CH: 'CH', FS: 'FS' };
  const ars = [];
  for (const y of years) for (const r of rows(path.join(dir, 'arsenal_' + y + '.csv'))) {
    const g = OFFS[r.pitch_type];
    if (g && num(r.pa) >= 50) ars.push({ who: r.player_id + ':' + y, g: g, use: num(r.pitch_usage), whiff: num(r.whiff_percent) });
  }
  const typeMean = (k) => { const m = {}; for (const g in OFFS) { const v = ars.filter((x) => x.g === OFFS[g]).map((x) => x[k]); if (v.length) m[OFFS[g]] = v.reduce((a, b) => a + b, 0) / v.length; } return m; };
  for (const x of ars) x.lu = Math.log(x.use);
  const mw = typeMean('whiff'), ml = typeMean('lu');
  const by = {};
  for (const x of ars) (by[x.who] = by[x.who] || []).push(x);
  let sxy = 0, sxx = 0, groups = 0, bestShare = 0;
  for (const k in by) {
    const l = by[k];
    if (l.length < 2) continue;
    groups++;
    const w = l.map((x) => x.whiff - mw[x.g]), u = l.map((x) => x.lu - ml[x.g]);
    const aw = w.reduce((a, b) => a + b, 0) / w.length, au = u.reduce((a, b) => a + b, 0) / u.length;
    for (let i = 0; i < l.length; i++) { sxy += (w[i] - aw) * (u[i] - au); sxx += (w[i] - aw) * (w[i] - aw); }
    const best = l[w.indexOf(Math.max.apply(null, w))];
    bestShare += best.use / l.reduce((a, x) => a + x.use, 0);
  }
  out.usage = { groups: groups, perWhiff: r3(sxy / sxx), bestShare: r3(bestShare / groups),
    note: 'Pitcher-seasons with two or more breaking or off-speed pitches (SL with ST and SV, CU with KC, CH, FS; 50+ PA ending on each): perWhiff is the log of a pitch\'s usage per whiff point, both against its type\'s league mean and the pitcher\'s own mean; bestShare is the share of those pitches his best one by whiff (against its type) takes.' };
  // Change-ups by speed gap.
  const ch = [];
  for (const y of years) {
    const sp = {};
    for (const r of rows(path.join(dir, 'speed_' + y + '.csv'))) sp[r.pitcher] = r;
    for (const r of rows(path.join(dir, 'arsenal_' + y + '.csv'))) {
      const s = sp[r.player_id];
      if (r.pitch_type !== 'CH' || !s || num(r.pa) < 50) continue;
      const fb = Math.max(num(s.ff_avg_speed) || 0, num(s.si_avg_speed) || 0), c = num(s.ch_avg_speed);
      if (fb > 0 && c > 0) ch.push({ gap: fb - c, fb: fb, whiff: num(r.whiff_percent) });
    }
  }
  const reg = (xs, ys) => { const n = xs.length, mx = xs.reduce((a, b) => a + b, 0) / n, my = ys.reduce((a, b) => a + b, 0) / n; let a = 0, b = 0; for (let i = 0; i < n; i++) { a += (xs[i] - mx) * (ys[i] - my); b += (xs[i] - mx) * (xs[i] - mx); } return a / b; };
  const resid = (k) => { const b = reg(ch.map((x) => x.fb), ch.map((x) => x[k])), mf = ch.reduce((a, x) => a + x.fb, 0) / ch.length, m = ch.reduce((a, x) => a + x[k], 0) / ch.length; return ch.map((x) => x[k] - m - b * (x.fb - mf)); };
  const bins = [[0, 6], [6, 8], [8, 10], [10, 12], [12, 99]];
  out.changeup = { n: ch.length, gap: spread(ch.map((x) => x.gap)), perMph: r3(reg(resid('gap'), resid('whiff'))), gapPerFbMph: r3(reg(ch.map((x) => x.fb), ch.map((x) => x.gap))),
    bins: bins.map(([lo, hi]) => { const l = ch.filter((x) => x.gap >= lo && x.gap < hi); return { lo: lo, hi: hi, n: l.length, whiff: r3(l.reduce((a, x) => a + x.whiff, 0) / l.length) }; }),
    note: 'Change-ups with 50+ PA ending on them (Savant pitch-arsenal stats, 2024-2026) against the pitcher\'s faster fastball (four-seam or sinker; Savant arsenal speeds): whiff % by mph of gap; perMph is whiff points per mph of gap at the same fastball; gapPerFbMph how the gap moves with the fastball.' };
  // Pop-ups by height.
  const pu = {};
  for (const f of files) for (const c of rows(f)) {
    if (c.game_type !== 'R' || !c.bb_type) continue;
    const h = (num(c.plate_z) - num(c.sz_bot)) / (num(c.sz_top) - num(c.sz_bot));
    if (!Number.isFinite(h)) continue;
    const g = c.pitch_type === 'FF' ? 'FF' : (c.pitch_type === 'SI' || c.pitch_type === 'FC') ? 'SIFC' : 'off';
    const band = h < 1 / 3 ? 'low' : h < 2 / 3 ? 'mid' : h < 1 ? 'high' : 'above';
    const a = (pu[g] = pu[g] || {})[band] = pu[g][band] || { bip: 0, pu: 0, laN: 0, la50: 0 };
    a.bip++; if (c.bb_type === 'popup') a.pu++;
    const la = num(c.launch_angle);
    if (c.description === 'hit_into_play' && Number.isFinite(la)) { a.laN++; if (la > 50) a.la50++; }
  }
  for (const g in pu) for (const b in pu[g]) pu[g][b] = { bip: pu[g][b].bip, popup: Math.round(1000 * pu[g][b].pu / pu[g][b].bip) / 10, la50: Math.round(1000 * pu[g][b].la50 / pu[g][b].laN) / 10 };
  out.popups = Object.assign(pu, { note: 'Pop-ups as a % of balls in play by pitch height in the batter\'s zone (low: its lower third or below, mid, high: its upper third, above), every regular-season pitch of the attack days; FF four-seamers, SIFC sinkers and cutters, off the rest. popup: Statcast\'s bb_type; la50: launch angle above 50 degrees (as the engine counts a pop-up).' });
  write(out);
  console.log('wrote tools/lib/real.js: first-pitch strikes (' + fs1.length + ' pitcher-seasons), usage (' + groups + '), change-ups (' + ch.length + '), pop-ups');
}

// Step 2.1g's tables (Session 36; node tools/realdata.js --worth DIR), kept with the rest of the current real.js: (1) more of
// the same pitcher year to year per mph (zone swing, swing, zone %, edge %, zone contact; the custom pitcher leaderboards
// pit_*, 250+ batters faced, as `dvelo` above), and pitches a plate appearance (arsenal_*).
function worthOnly(dir, years) {
  const rows = (f) => parseCSV(fs.readFileSync(f, 'utf8').replace(/^\uFEFF/, ''));
  const out = Object.assign({}, previous());
  out.slope = Object.assign({}, out.slope);
  const pit = [];
  for (const y of years) for (const r of rows(path.join(dir, 'pit_' + y + '.csv'))) if (num(r.pa) >= 250) { r.__year = y; pit.push(r); }
  const fbv = (r) => num(r.ff_avg_speed) || num(r.fastball_avg_speed);
  // Swing % from the zone and chase swing rates and the zone share (the leaderboard has no swing % for pitchers).
  const swing = (r) => (num(r.in_zone_percent) * num(r.z_swing_percent) + (100 - num(r.in_zone_percent)) * num(r.oz_swing_percent)) / 100;
  const by = {};
  for (const r of pit) by[r.player_id + ':' + r.__year] = r;
  const stats = { z_swing_percent: (r) => num(r.z_swing_percent), swing_percent: swing, in_zone_percent: (r) => num(r.in_zone_percent),
    edge_percent: (r) => num(r.edge_percent), iz_contact_percent: (r) => num(r.iz_contact_percent) };
  for (const k in stats) {
    const d = [];
    for (const r of pit) { const prev = by[r.player_id + ':' + (r.__year - 1)]; if (prev) d.push([fbv(r) - fbv(prev), stats[k](r) - stats[k](prev)]); }
    out.slope['dvelo.' + k] = fit(d);
  }
  // Pitches per plate appearance, from the pitch-arsenal leaderboards (arsenal_*: each type's pitches and the PAs ending on
  // it, types with 50+ PA; the rarer types are left out alike in both seasons), the same pitcher year to year per mph.
  const ap = {};
  for (const y of years) for (const r of rows(path.join(dir, 'arsenal_' + y + '.csv'))) { const k = r.player_id + ':' + y; const a = ap[k] || (ap[k] = [0, 0]); a[0] += num(r.pitches); a[1] += num(r.pa); }
  const ppa = (r) => { const a = ap[r.player_id + ':' + r.__year]; return a ? a[0] / a[1] : NaN; };
  stats.pitches_per_pa = ppa;
  {
    const d = [];
    for (const r of pit) { const prev = by[r.player_id + ':' + (r.__year - 1)]; if (prev) d.push([fbv(r) - fbv(prev), ppa(r) - ppa(prev)]); }
    out.slope['dvelo.pitches_per_pa'] = fit(d);
  }
  // (2) The grades' skill ladders (step 2.1g item 4, G2, owner's choice): how much each pitch type's whiff % repeats from one
  // season to the next (the same pitcher's same pitch, 50+ PA ending on it in both seasons: Pearson r over the pairs
  // 2024-2025 and 2025-2026), and each type's ladder shrunk to its repeating part: every anchor's distance from the median
  // x sqrt(r) (Claude's default), as `skill['type.T.whiff']` beside `pct['type.T.whiff']`.
  out.skill = {};
  const arsBy = {};
  for (const y of years) for (const r of rows(path.join(dir, 'arsenal_' + y + '.csv'))) if (num(r.pa) >= 50) arsBy[r.player_id + ':' + r.pitch_type + ':' + y] = num(r.whiff_percent);
  for (const t of ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'KC', 'CH', 'FS']) {
    const pr = [];
    for (const y of years.slice(1)) for (const k in arsBy) {
      const [id, ty, yy] = k.split(':');
      if (ty !== t || +yy !== y) continue;
      const prev = arsBy[id + ':' + t + ':' + (y - 1)];
      if (prev !== undefined) pr.push([prev, arsBy[k]]);
    }
    const f = fit(pr), base = out.pct['type.' + t + '.whiff'];
    if (!f || !base) continue;
    const sk = { n: f.n, r: f.r, shrink: r3(Math.sqrt(Math.max(0, f.r))), mean: base.mean };
    for (const a of ['min', 'p1', 'p5', 'p25', 'p50', 'p75', 'p95', 'p99', 'max']) sk[a] = r3(base.p50 + (base[a] - base.p50) * sk.shrink);
    out.skill['type.' + t + '.whiff'] = sk;
  }
  // (3) Where a pitcher's balls go by his walks (step 2.1g item 5, C2): the waste band's share of his pitches beyond the shadow
  // (Savant's attack zones as attackOnly reads them), all counts and with two strikes, by thirds of his walk rate (each pitcher
  // pooled over the attack days' pitches, 25+ beyond the shadow, 10+ of them with two strikes; his BB% from the custom
  // leaderboards, 250+ batters faced, weighted over 2024-2025), with the slope in waste points per walk point.
  const pf = fs.readdirSync(dir).filter((f) => /^pitches_\d{4}-\d\d-\d\d\.csv$/.test(f));
  if (pf.length) {
    const R = 1.45 / 12, P = {};
    for (const f of pf) for (const c of rows(path.join(dir, f))) {
      if (c.game_type !== 'R') continue;
      const x = num(c.plate_x), z = num(c.plate_z), top = num(c.sz_top), bot = num(c.sz_bot);
      if (![x, z, top, bot].every(Number.isFinite)) continue;
      const hw = 17 / 24 + R, zt = top + R, zb = bot - R, hh = (zt - zb) / 2;
      const u = Math.max(Math.abs(x) / hw, Math.abs(z - (zt + zb) / 2) / hh);
      if (u <= 1.33) continue;
      const a = P[c.pitcher] || (P[c.pitcher] = [0, 0, 0, 0]);
      a[0]++; if (u > 2) a[1]++;
      if (c.strikes === '2') { a[2]++; if (u > 2) a[3]++; }
    }
    const bb = {};
    for (const r of pit) if (r.__year <= 2025) { const b = bb[r.player_id] || (bb[r.player_id] = [0, 0]); b[0] += num(r.bb_percent) * num(r.pa); b[1] += num(r.pa); }
    const thirds = (list) => {
      const v = list.slice().sort((a, b) => a[0] - b[0]), t = Math.floor(v.length / 3), m = (xs, i) => r3(xs.reduce((q, x) => q + x[i], 0) / xs.length);
      return [v.slice(0, t), v.slice(t, 2 * t), v.slice(2 * t)].map((xs) => ({ bb: m(xs, 0), waste: m(xs, 1) }));
    };
    const all = [], two = [];
    let n = 0, w = 0, n2 = 0, w2 = 0;
    for (const id in P) {
      const a = P[id]; n += a[0]; w += a[1]; n2 += a[2]; w2 += a[3];
      if (!bb[id]) continue;
      const b = bb[id][0] / bb[id][1];
      if (a[0] >= 25) all.push([b, 100 * a[1] / a[0]]);
      if (a[2] >= 10) two.push([b, 100 * a[3] / a[2]]);
    }
    out.bury = { days: pf.length, waste: r3(100 * w / n), waste2: r3(100 * w2 / n2), all: Object.assign(fit(all), { thirds: thirds(all) }), two: Object.assign(fit(two), { thirds: thirds(two) }) };
  }
  write(out);
  if (out.bury) console.log('wrote tools/lib/real.js: bury (waste share beyond the shadow by thirds of BB%) all ' + out.bury.all.thirds.map((t) => t.waste).join(' / ') + ', two strikes ' + out.bury.two.thirds.map((t) => t.waste).join(' / ') + '; per walk point ' + out.bury.all.per + ', ' + out.bury.two.per);
  console.log('wrote tools/lib/real.js: skill ladders (whiff year to year r) ' + Object.keys(out.skill).map((k) => k.split('.')[1] + ' ' + out.skill[k].r + ' (' + out.skill[k].n + ')').join(', '));
  console.log('wrote tools/lib/real.js: dvelo ' + Object.keys(stats).map((k) => k + ' ' + out.slope['dvelo.' + k].per + ' +- ' + out.slope['dvelo.' + k].se).join(', '));
}

// Step 2.1h (Session 37): hit batters and wild pitches. Pitchers from Baseball-Reference's standard pitching (2024-2026, the
// first row per pitcher a season, the combined one for a traded pitcher; 250+ batters faced): HBP and WP per batter faced, their
// spreads, links with walks (across pitchers, by thirds of BB%, and year to year for the same pitcher), each skill's sd once the
// sampling noise is taken out, and the league's rates. From the Statcast days (the attack days' files): where hit-by-pitches
// cross (feet inside, toward the batter; a logistic fit by how far inside and how high, on taken pitches), the share of pitches
// in the dirt (under 0.5 ft) and Statcast's blocked balls by height. No names.
function brefPitchers(html) {
  html = html.replace(/<!--|-->/g, '');
  const i = html.indexOf('id="players_standard_pitching"');
  if (i < 0) return [];
  const body = html.slice(i, html.indexOf('</table>', i));
  const out = [], seen = {};
  const re = /<tr[^>]*>([\s\S]*?)<\/tr>/g;
  let m;
  while ((m = re.exec(body))) {
    const id = /data-append-csv="([^"]+)"/.exec(m[1]);
    if (!id || seen[id[1]]) continue;
    seen[id[1]] = 1;
    const o = { id: id[1] };
    const cre = /<t[hd][^>]*data-stat="([^"]+)"[^>]*>([\s\S]*?)<\/t[hd]>/g;
    let c;
    while ((c = cre.exec(m[1]))) o[c[1]] = c[2].replace(/<[^>]+>/g, '').trim();
    out.push(o);
  }
  return out;
}

function hbpOnly(dir, years, files) {
  const out = Object.assign({}, previous());
  out.pct = Object.assign({}, out.pct);
  const seasons = {}, all = [], league = {};
  for (const y of years) {
    const L = league[y] = { bf: 0, hbp: 0, wp: 0, bb: 0, games: 0 };
    seasons[y] = {};
    for (const r of brefPitchers(fs.readFileSync(path.join(dir, 'bref_stdpit_' + y + '.html'), 'utf8'))) {
      const bf = num(r.p_bfp), hbp = num(r.p_hbp), wp = num(r.p_wp), bb = num(r.p_bb), gs = num(r.p_gs) || 0;
      if (!Number.isFinite(bf)) continue;
      L.bf += bf; L.hbp += hbp; L.wp += wp; L.bb += bb; L.games += gs; // a game's two starts: the team-games
      if (bf >= 250) all.push(seasons[y][r.id] = { y: y, bf: bf, hbp: 100 * hbp / bf, wp: 100 * wp / bf, bb: 100 * bb / bf });
    }
  }
  const thirds = (key) => {
    const v = all.slice().sort((a, b) => a.bb - b.bb), t = Math.floor(v.length / 3);
    return [v.slice(0, t), v.slice(t, 2 * t), v.slice(2 * t)].map((xs) => {
      let bf = 0, x = 0, b = 0; for (const s of xs) { bf += s.bf; x += s[key] * s.bf; b += s.bb * s.bf; }
      return { bb: r3(b / bf), rate: r3(x / bf) };
    });
  };
  // The skill's sd: the spread across pitchers less the binomial noise of each one's batters faced.
  const skill = (key) => {
    const m = all.reduce((t, s) => t + s[key], 0) / all.length;
    const obs = all.reduce((t, s) => t + (s[key] - m) * (s[key] - m), 0) / all.length;
    const noise = all.reduce((t, s) => t + 100 * m * (1 - m / 100) / s.bf, 0) / all.length;
    return { sd: r3(Math.sqrt(obs)), noise: r3(Math.sqrt(noise)), skill: r3(Math.sqrt(Math.max(0, obs - noise))), varBB: r3(obs) };
  };
  const pairs = [];
  for (const y of years) if (seasons[y - 1]) for (const id in seasons[y]) if (seasons[y - 1][id]) pairs.push([seasons[y - 1][id], seasons[y][id]]);
  const bbSkill = skill('bb');
  const link = (key) => {
    const f = fit(all.map((s) => [s.bb, s[key]]));
    // per walk point of true walk skill: the slope over the walk rate's variance less its sampling noise
    f.perSkill = r3(f.per * bbSkill.sd * bbSkill.sd / (bbSkill.skill * bbSkill.skill));
    return Object.assign(f, { thirds: thirds(key), spread: skill(key), yy: fit(pairs.map(([a, b]) => [a[key], b[key]])),
      dd: fit(pairs.map(([a, b]) => [b.bb - a.bb, b[key] - a[key]])) });
  };
  const tot = { bf: 0, hbp: 0, wp: 0, bb: 0, games: 0 };
  for (const y in league) for (const k in tot) tot[k] += league[y][k];
  out.pct['pit.hbp_percent'] = spread(all.map((s) => s.hbp));
  out.pct['pit.wp_percent'] = spread(all.map((s) => s.wp));
  out.hbp = Object.assign(link('hbp'), { league: r3(100 * tot.hbp / tot.bf), perTeamGame: r3(tot.hbp / tot.games), seasons: all.length, bb: bbSkill });
  out.wp = Object.assign(link('wp'), { league: r3(100 * tot.wp / tot.bf), perTeamGame: r3(tot.wp / tot.games), seasons: all.length });
  // Where hit batters cross, from the Statcast days: taken pitches 0.83+ ft inside (the zone's half-width with the ball).
  const swing = { swinging_strike: 1, swinging_strike_blocked: 1, foul: 1, foul_tip: 1, hit_into_play: 1, foul_bunt: 1, missed_bunt: 1, bunt_foul_tip: 1 };
  const bins = [0.83, 1.0, 1.2, 1.4, 1.6, 1.8, 2.0, 2.2, 2.5, 3.0];
  const loc = bins.map(() => [0, 0]), all2 = bins.map(() => 0);
  let n = 0, dirt = 0, blockedDirt = 0, hits = 0, pa = 0;
  for (const f of files) {
    if (!fs.existsSync(f)) continue;
    for (const r of parseCSV(fs.readFileSync(f, 'utf8'))) {
      if (r.game_type !== 'R' || r.plate_x === '' || r.plate_z === '') continue;
      n++;
      if (r.events) pa++;
      const d = r.stand === 'R' ? -num(r.plate_x) : num(r.plate_x), z = num(r.plate_z);
      if (z < 0.5) { dirt++; if (/blocked/.test(r.description)) blockedDirt++; }
      let k = -1; for (let j = 0; j < bins.length; j++) if (d >= bins[j]) k = j;
      if (k >= 0) all2[k]++;
      if (k < 0 || swing[r.description]) continue;
      loc[k][0]++;
      if (r.description === 'hit_by_pitch') { loc[k][1]++; hits++; }
    }
  }
  out.hbp.location = { pitches: n, pa: pa, hit: hits, bins: bins, share: all2.map((x) => r3(100 * x / n)), taken: loc.map((x) => x[0]), hbp: loc.map((x) => x[1]),
    dirt: r3(100 * dirt / n), blockedDirt: r3(100 * blockedDirt / Math.max(1, dirt)) };
  write(out);
  const H = out.hbp, W = out.wp;
  console.log('wrote tools/lib/real.js: hbp (league ' + H.league + '% of BF; pitchers p5/p50/p95 ' + out.pct['pit.hbp_percent'].p5 + ' / ' + out.pct['pit.hbp_percent'].p50 + ' / ' + out.pct['pit.hbp_percent'].p95 +
    '; with BB% r ' + H.r + ', per walk point ' + H.per + ' (skill ' + H.perSkill + '); thirds ' + H.thirds.map((t) => t.rate).join(' / ') + '; year to year r ' + H.yy.r + ')');
  console.log('wrote tools/lib/real.js: wp (league ' + W.league + '% of BF, ' + W.perTeamGame + ' a team-game; with BB% r ' + W.r + ', per walk point ' + W.per + ' (skill ' + W.perSkill + '); thirds ' + W.thirds.map((t) => t.rate).join(' / ') + '; year to year r ' + W.yy.r + ')');
  console.log('  hit-by-pitch location: ' + bins.map((b, j) => b + ': ' + H.location.hbp[j] + '/' + H.location.taken[j]).join(', ') + '; dirt ' + H.location.dirt + '% of pitches, ' + H.location.blockedDirt + '% of them blocked');
}

module.exports.hbpOnly = hbpOnly;
module.exports.pitchingOnly = pitchingOnly;
module.exports.worthOnly = worthOnly;
module.exports.parseCSV = parseCSV;
module.exports.attackOnly = attackOnly;
module.exports.battedOnly = battedOnly;
