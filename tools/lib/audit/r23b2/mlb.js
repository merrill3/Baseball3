'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s; state.md 349, 353; report 350), the MLB side. Usage:
//   node tools/lib/audit/r23b2/mlb.js CACHE        (writes out/we.json, out/mlb-apps.json, out/mlb-checks.json)
// Reads audit-cache-v2 (2024-2026 regular seasons, pitch level), rebuilds each game's score (b1's way: tools/lib/audit/r23b1/mlb.js,
// its header says how), builds the win expectancy and leverage table (we.js), and writes every pitcher appearance with the state
// he entered in and the leverage index there.
//
// METHOD (written before any number was read; Claude's defaults unless marked):
// - Games, sides, the home team's vote, appearances, outs and runs are b1's (r23b1/mlb.js), copied here with these additions: each
//   appearance keeps its entry state (inning, half, outs, bases, the home team's lead) at its first pitch, and each game keeps its
//   plate appearances and halves (we.js's input). The winner is the rebuilt score's; a game that ended in a walk-off is the home
//   team's; a game whose rebuilt score ties without a walk-off is left out of the WE fit (counted).
// - POSITION PLAYERS PITCHING (fix (b)): a pitcher-season with 100+ plate appearances as a batter and 30 or fewer outs pitched all
//   season is a position player; his appearances are flagged `pos` and left out of every b2 measure (counted and printed). Two-way
//   players who start (more than 30 outs) stay.
// - THE MARGIN CHECK (fix (a)): the cache's delta_run_exp summed over a half-inning that ended on a third out equals the runs
//   scored in it minus the start's run expectancy (RE of 0 outs, bases empty, or with the extra-inning runner on second). The
//   half's runs by delta_run_exp = the rounded sum + that RE; mlb-checks.json reports, by inning, the share of halves where it
//   equals the rebuilt runs, and the same for walk-off halves (whose last-play runs the rebuild loses; by delta_run_exp the walk-off
//   half's winning runs are counted, so the difference is the margin error there). The RE constants are the cache's own: the mean
//   of (sum of delta_run_exp + 0) over regular halves that start empty with no runs-by-rebuild error is not used; they are the mean
//   runs of the rebuild's halves starting 0 outs, bases empty (0.5-ish), checked equal to the mean sum.
// - The entry's leverage uses we.js. Margin: `margin` is the fielding team's lead (b1's), `mh` the home team's.
const fs = require('fs');
const path = require('path');
const cache = require(path.join(__dirname, '..', 'cache'));
const W = require(path.join(__dirname, 'we'));
const OUTS = new Set(['field_out', 'strikeout', 'grounded_into_double_play', 'double_play', 'force_out', 'fielders_choice_out',
  'strikeout_double_play', 'triple_play', 'sac_bunt', 'caught_stealing_2b', 'caught_stealing_3b', 'caught_stealing_home',
  'pickoff_caught_stealing_2b', 'pickoff_caught_stealing_3b', 'pickoff_caught_stealing_home', 'other_out', 'sac_bunt_double_play']);
const AL = new Set('BAL BOS NYY TB TOR CWS CLE DET KC MIN HOU LAA OAK ATH SEA TEX'.split(' '));
const COLS = ['game_pk', 'game_date', 'at_bat_number', 'pitch_number', 'inning', 'inning_topbot', 'batter', 'pitcher', 'outs_when_up',
  'on_1b', 'on_2b', 'on_3b', 'events', 'home_team', 'delta_run_exp'];
const OUT = path.join(__dirname, 'out');
const dayOf = (s) => Math.round(Date.parse(String(s).slice(0, 10) + 'T00:00:00Z') / 864e5);

async function load(dir) {
  const games = {};
  await cache.each(dir, (r) => { (games[r.game_pk] = games[r.game_pk] || []).push(r); }, { years: [2024, 2025, 2026], cols: COLS });
  return games;
}

function build(raw) {
  const home = {};
  for (const pk in raw) for (const r of raw[pk]) {
    if (r.inning_topbot !== 'Bot') continue;
    const y = String(r.game_date).slice(0, 4), d = dayOf(r.game_date), h = (home[y] = home[y] || {});
    const a = h[r.batter] = h[r.batter] || [];
    if (!a.length || a[a.length - 1][0] !== d) a.push([d, r.home_team]);
  }
  const teamNear = (y, b, d) => { const a = home[y] && home[y][b]; if (!a) return null; let best = null, bd = Infinity; for (const x of a) { const k = Math.abs(x[0] - d); if (k < bd) { bd = k; best = x[1]; } } return best; };
  const apps = [], games = [], bat = {};
  const check = { games: 0, dropped: 0, negSteps: 0, tiedNoWalkoff: 0, walkoffGames: 0, homeWins: 0 };
  const half_chk = []; // { inn, kind, rebuilt, dre }
  for (const pk in raw) {
    const P = raw[pk].sort((a, b) => a.at_bat_number - b.at_bat_number || a.pitch_number - b.pitch_number);
    const y = String(P[0].game_date).slice(0, 4), d = dayOf(P[0].game_date), hm = P[0].home_team;
    const votes = {}, seen = {};
    for (const r of P) if (r.inning_topbot === 'Top' && !seen[r.batter]) { seen[r.batter] = 1; const t = teamNear(y, r.batter, d); if (t && t !== hm) votes[t] = (votes[t] || 0) + 1; }
    const away = Object.keys(votes).sort((a, b) => votes[b] - votes[a])[0];
    if (!away) { check.dropped++; continue; }
    check.games++;
    const team = [away, hm];
    const score = [0, 0], A = {}, order = [[], []], halves = [];
    let cur = null, lastAB = -1;
    const runners = (x) => (x.on_1b ? 1 : 0) + (x.on_2b ? 1 : 0) + (x.on_3b ? 1 : 0);
    for (let i = 0; i < P.length; i++) {
      const r = P[i], n = P[i + 1], fs0 = r.inning_topbot === 'Top' ? 1 : 0, bs = 1 - fs0;
      const bases = (r.on_1b ? 1 : 0) | (r.on_2b ? 2 : 0) | (r.on_3b ? 4 : 0);
      if (!cur || cur.inn !== r.inning || cur.half !== bs) { cur = { inn: r.inning, half: bs, pa: [], runs: 0, dre: 0, full: false, final: false }; halves.push(cur); }
      if (r.at_bat_number !== lastAB) {
        lastAB = r.at_bat_number;
        cur.pa.push({ inn: r.inning, half: bs, outs: r.outs_when_up, bases, m: score[1] - score[0], runsBefore: cur.runs });
        bat[y + ':' + r.batter] = (bat[y + ':' + r.batter] || 0) + 1;
      }
      cur.dre += r.delta_run_exp || 0;
      if (!A[r.pitcher + ':' + fs0]) {
        A[r.pitcher + ':' + fs0] = { lg: y + '-' + (AL.has(team[fs0]) ? 'AL' : 'NL'), team: team[fs0], id: String(r.pitcher), y, day: d, gi: Number(pk),
          start: order[fs0].length === 0, ord: order[fs0].length, outs: 0, pitches: 0, entryInn: r.inning, exitInn: r.inning, margin: score[fs0] - score[bs],
          e: { inn: r.inning, half: bs, outs: r.outs_when_up, bases, mh: score[1] - score[0] } };
        order[fs0].push(r.pitcher);
      }
      const a = A[r.pitcher + ':' + fs0];
      a.pitches++; a.exitInn = r.inning;
      const sameHalf = n && n.inning === r.inning && n.inning_topbot === r.inning_topbot;
      if (sameHalf) {
        a.outs += Math.max(0, n.outs_when_up - r.outs_when_up);
        const paEnd = n.at_bat_number !== r.at_bat_number ? 1 : 0;
        const runs = runners(r) + r.outs_when_up + paEnd - runners(n) - n.outs_when_up;
        if (runs < 0) check.negSteps++; else { score[bs] += runs; cur.runs += runs; }
      } else {
        const lastHalf = !n, walkoff = lastHalf && r.inning_topbot === 'Bot' && !(r.events && OUTS.has(r.events));
        if (!walkoff) { a.outs += 3 - r.outs_when_up; cur.full = true; }
        else { cur.walkoff = true; check.walkoffGames++; }
        if (lastHalf) cur.final = true;
      }
    }
    const last = halves[halves.length - 1];
    let homeWin = score[1] > score[0] ? true : score[1] < score[0] ? false : null;
    if (last.walkoff) homeWin = true;
    if (homeWin === null) check.tiedNoWalkoff++; else if (homeWin) check.homeWins++;
    for (const h of halves) if (h.full || h.walkoff) half_chk.push({ inn: Math.min(h.inn, 10), walk: !!h.walkoff, rebuilt: h.runs, dre: h.dre, start: h.pa[0].outs * 8 + h.pa[0].bases, ghost: h.inn >= 10 });
    games.push({ halves, homeWin, walkoff: !!last.walkoff });
    for (const k in A) apps.push(A[k]);
  }
  return { apps, games, check, half_chk, bat };
}

function main() {
  const dir = process.argv[2];
  if (!dir) throw new Error('usage: mlb.js CACHE');
  load(dir).then((raw) => {
    const t0 = Date.now();
    const R = build(raw);
    const table = W.build(R.games);
    // position players pitching
    const outsBy = {};
    for (const a of R.apps) outsBy[a.y + ':' + a.id] = (outsBy[a.y + ':' + a.id] || 0) + a.outs;
    let posN = 0, posOuts = 0;
    for (const a of R.apps) {
      const k = a.y + ':' + a.id;
      a.pos = (R.bat[k] || 0) >= 100 && outsBy[k] <= 30;
      if (a.pos && !a.start) { posN++; posOuts += a.outs; }
    }
    for (const a of R.apps) a.li = a.start ? null : W.LI(table, a.e.inn, a.e.half, a.e.outs, a.e.bases, a.e.mh);
    // the margin check
    const reRegular = table.RE[0], reGhost = table.RE[2 * 1 + 0 * 8]; // 0 outs empty; 0 outs runner on second
    const byInn = {};
    for (const h of R.half_chk) {
      const o = byInn[h.inn + (h.walk ? 'w' : '')] = byInn[h.inn + (h.walk ? 'w' : '')] || { n: 0, agree: 0, off1: 0, diff: 0 };
      const dreRuns = Math.round(h.dre + (h.ghost ? table.RE[2 * 1] : reRegular));
      o.n++; if (dreRuns === h.rebuilt) o.agree++; else if (Math.abs(dreRuns - h.rebuilt) === 1) o.off1++; o.diff += dreRuns - h.rebuilt;
    }
    const sumRuns = R.half_chk.filter((h) => !h.walk).reduce((s, h) => s + h.rebuilt, 0), nTeamGames = R.check.games * 2;
    // calibration: the fit against the raw cells (outs 0, bases empty), innings 7-9, home lead -3..+3
    const cal = {};
    for (const g of R.games) { if (g.homeWin === null) continue; for (const h of g.halves) for (const p of h.pa) {
      if (p.inn < 7 || p.inn > 9 || p.outs !== 0 || p.bases !== 0 || Math.abs(p.m) > 3) continue;
      const k = p.inn + ':' + p.half + ':' + p.m, o = cal[k] = cal[k] || { n: 0, w: 0 };
      o.n++; if (g.homeWin) o.w++;
    } }
    const calOut = Object.keys(cal).sort().filter((k) => cal[k].n >= 100).map((k) => { const [i, h, m] = k.split(':').map(Number); return { inn: i, half: h, lead: m, n: cal[k].n, observed: +(cal[k].w / cal[k].n).toFixed(3), fitted: +W.we(table, i, h, 0, 0, m).toFixed(3) }; });
    const checks = { source: 'audit-cache-v2, 2024-2026 regular seasons', manifest: cache.manifestHash(dir), check: R.check,
      posPlayerRelief: { appearances: posN, outs: posOuts },
      rebuiltRunsPerTeamGame_regularHalves: +(sumRuns / nTeamGames).toFixed(3), homeWinPct: +(100 * R.check.homeWins / R.check.games).toFixed(1),
      halvesVsDeltaRunExp: Object.keys(byInn).sort().map((k) => ({ inn: k, n: byInn[k].n, agree_pct: +(100 * byInn[k].agree / byInn[k].n).toFixed(1), off_by_one_pct: +(100 * byInn[k].off1 / byInn[k].n).toFixed(1), mean_dre_minus_rebuilt: +(byInn[k].diff / byInn[k].n).toFixed(3) })),
      calibration: calOut, lbar: table.lbar, fit: table.fit, runtime_s: Math.round((Date.now() - t0) / 1000) };
    fs.mkdirSync(OUT, { recursive: true });
    fs.writeFileSync(path.join(OUT, 'we.json'), JSON.stringify(table));
    fs.writeFileSync(path.join(OUT, 'mlb-checks.json'), JSON.stringify(checks, null, 1));
    fs.writeFileSync(path.join(OUT, 'mlb-apps.json'), JSON.stringify(R.apps));
    console.log(JSON.stringify({ games: R.check.games, apps: R.apps.length, posN, rpg: checks.rebuiltRunsPerTeamGame_regularHalves, homeWinPct: checks.homeWinPct, lbar: table.lbar }));
  });
}
if (require.main === module) main();
module.exports = { build, load };
