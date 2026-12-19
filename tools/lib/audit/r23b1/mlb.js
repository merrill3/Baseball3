'use strict';
// R2.3b1 (state.md 328; report 327), the MLB side. Usage:
//   node tools/lib/audit/r23b1/mlb.js CACHE [--json=tools/lib/audit/r23b1/out/mlb.json]
// Reads audit-cache-v2 (2024-2026 regular seasons, pitch level; docs/overhaul/runbook.md "Getting the cache") and builds the same
// appearance list engine.js builds, then measures.js's tables: pooled, and per season (for the seasons' spread).
//
// METHOD (written before any number was read; Claude's defaults):
// - A game's pitches sorted by at_bat_number, pitch_number; each half-inning by inning and inning_topbot. The fielding team is
//   home_team in the top half; in the bottom half it is the away team, which the cache doesn't name: it is read off the top
//   half's batters, each batter's team being the home_team of his own nearest home game (bottom-half pitches) that season, by
//   majority (ties: the first batter's). Games where no batter can be placed are dropped and counted.
// - Appearances: one per pitcher a game and side; start = the side's first pitcher. day = days since 1970 of game_date; gi =
//   game_pk (a doubleheader's order). entryInn / exitInn = the innings of the pitcher's first and last pitch.
// - Outs recorded: within a half, each step from one pitch to the next adds outs_when_up(next) - outs_when_up(this) to the pitcher
//   of this pitch; a half's last pitch adds 3 - outs_when_up, except the game's last half when it is a bottom half whose last
//   event is not an out (a walk-off; sac flies count as not an out there), which adds 0. Rain-shortened games are not found.
// - Runs (for the margin only): persons are kept within a half: runs on a step = (runners + outs + 1 if the plate appearance
//   ended on this pitch) - (runners + outs at the next pitch). Steals, pickoffs and wild pitches between pitches fall out right;
//   a run scored on a half's last play can't be seen (the runners left on are unknown), so it is lost (a walk-off's winning runs
//   too). A negative step (a data slip) counts 0 and is counted. margin = the fielding team's runs minus the batting team's before
//   the pitcher's first pitch.
// - Leagues: AL = BAL BOS NYY TB TOR CWS CLE DET KC MIN HOU LAA OAK ATH SEA TEX; NL the other fifteen (the real split).
// - A check printed beside: the share of relief appearances whose rest + 1 equals the cache's pitcher_days_since_prev_game (Savant's
//   own count, which also sees a traded pitcher's games for his old team).
const fs = require('fs');
const path = require('path');
const cache = require(path.join(__dirname, '..', 'cache'));
const M = require(path.join(__dirname, 'measures'));

const AL = new Set('BAL BOS NYY TB TOR CWS CLE DET KC MIN HOU LAA OAK ATH SEA TEX'.split(' '));
const OUTS = new Set(['field_out', 'strikeout', 'grounded_into_double_play', 'double_play', 'force_out', 'fielders_choice_out',
  'strikeout_double_play', 'triple_play', 'sac_bunt', 'caught_stealing_2b', 'caught_stealing_3b', 'caught_stealing_home',
  'pickoff_caught_stealing_2b', 'pickoff_caught_stealing_3b', 'pickoff_caught_stealing_home', 'other_out', 'sac_bunt_double_play']);
const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'batter', 'pitcher', 'outs_when_up',
  'on_1b', 'on_2b', 'on_3b', 'events', 'home_team', 'pitcher_days_since_prev_game'];

async function load(dir) {
  const games = {};
  await cache.each(dir, (r) => { (games[r.game_pk] = games[r.game_pk] || []).push(r); }, { years: [2024, 2025, 2026], cols: COLS });
  return games;
}

function dayOf(s) { return Math.round(Date.parse(String(s).slice(0, 10) + 'T00:00:00Z') / 864e5); }

function build(games) {
  // Each batter's home games: season -> batter -> [[day, team]].
  const home = {};
  for (const pk in games) for (const r of games[pk]) {
    if (r.inning_topbot !== 'Bot') continue;
    const y = String(r.game_date).slice(0, 4), d = dayOf(r.game_date), h = (home[y] = home[y] || {});
    const a = h[r.batter] = h[r.batter] || [];
    if (!a.length || a[a.length - 1][0] !== d) a.push([d, r.home_team]);
  }
  const teamNear = (y, b, d) => { const a = home[y] && home[y][b]; if (!a) return null; let best = null, bd = Infinity; for (const x of a) { const k = Math.abs(x[0] - d); if (k < bd) { bd = k; best = x[1]; } } return best; };
  const apps = [], check = { games: 0, dropped: 0, negSteps: 0, restAgree: 0, restN: 0 };
  for (const pk in games) {
    const P = games[pk].sort((a, b) => a.at_bat_number - b.at_bat_number || a.pitch_number - b.pitch_number);
    const y = String(P[0].game_date).slice(0, 4), d = dayOf(P[0].game_date), hm = P[0].home_team;
    const votes = {}, seen = {};
    for (const r of P) if (r.inning_topbot === 'Top' && !seen[r.batter]) { seen[r.batter] = 1; const t = teamNear(y, r.batter, d); if (t && t !== hm) votes[t] = (votes[t] || 0) + 1; }
    const away = Object.keys(votes).sort((a, b) => votes[b] - votes[a])[0];
    if (!away) { check.dropped++; continue; }
    check.games++;
    const team = [away, hm]; // side 0 away (fields in the bottom), 1 home (fields in the top)
    const score = [0, 0], A = {}, order = [[], []];
    for (let i = 0; i < P.length; i++) {
      const r = P[i], n = P[i + 1], fs0 = r.inning_topbot === 'Top' ? 1 : 0, bs = 1 - fs0;
      if (!A[r.pitcher + ':' + fs0]) {
        A[r.pitcher + ':' + fs0] = { lg: y + '-' + (AL.has(team[fs0]) ? 'AL' : 'NL'), team: team[fs0], id: String(r.pitcher), day: d, gi: Number(pk),
          start: order[fs0].length === 0, outs: 0, pitches: 0, entryInn: r.inning, exitInn: r.inning, entryOuts: r.outs_when_up,
          margin: score[fs0] - score[bs], dsp: r.pitcher_days_since_prev_game };
        order[fs0].push(r.pitcher);
      }
      const a = A[r.pitcher + ':' + fs0];
      a.pitches++; a.exitInn = r.inning;
      const sameHalf = n && n.inning === r.inning && n.inning_topbot === r.inning_topbot;
      const runners = (x) => (x.on_1b ? 1 : 0) + (x.on_2b ? 1 : 0) + (x.on_3b ? 1 : 0);
      if (sameHalf) {
        a.outs += Math.max(0, n.outs_when_up - r.outs_when_up);
        const paEnd = n.at_bat_number !== r.at_bat_number ? 1 : 0;
        const runs = runners(r) + r.outs_when_up + paEnd - runners(n) - n.outs_when_up;
        if (runs < 0) check.negSteps++; else score[bs] += runs;
      } else {
        const lastHalf = !n, walkoff = lastHalf && r.inning_topbot === 'Bot' && !(r.events && OUTS.has(r.events));
        if (!walkoff) a.outs += 3 - r.outs_when_up;
      }
    }
    for (const k in A) apps.push(A[k]);
  }
  return { apps, check };
}

async function main() {
  const dir = process.argv[2];
  if (!dir) throw new Error('usage: mlb.js CACHE [--json=FILE]');
  const jarg = process.argv.find((s) => s.startsWith('--json='));
  const t0 = Date.now();
  const { apps, check } = build(await load(dir));
  const T = M.teams(apps);
  const all = { ranks: M.ranks(T), rest: M.rest(T), role: M.role(T), profile: M.profile(T) };
  for (const a of apps) if (!a.start && a.rest !== null && a.rest !== undefined && a.dsp !== null && a.dsp !== undefined) { check.restN++; if (a.rest + 1 === a.dsp || (a.rest === 0 && a.dsp === 0)) check.restAgree++; }
  const bySeason = {};
  for (const y of ['2024', '2025', '2026']) bySeason[y] = M.all(apps.filter((a) => a.lg.startsWith(y)));
  const out = { source: 'audit-cache-v2, 2024-2026 regular seasons', manifest: cache.manifestHash(dir), check, runtime_s: Math.round((Date.now() - t0) / 1000), pooled: all, bySeason };
  if (jarg) fs.writeFileSync(jarg.slice(7), JSON.stringify(out, null, 1));
  console.log(JSON.stringify({ check, busiest: all.ranks.busiest, ranks_ip: all.ranks.rows.map((x) => +x.ip.toFixed(1)) }));
}

if (require.main === module) main().catch((e) => { console.error(e); process.exit(1); });
module.exports = { build, load };
