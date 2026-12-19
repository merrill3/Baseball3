'use strict';
// R2.3b1 (state.md 328; report 327), the engine side. Usage:
//   node tools/lib/audit/r23b1/engine.js [--seed=1] [--json=FILE]      (B3_TWEAK=file.js plays a sweep point, tools/lib/load.js)
// One seeded season, as tools/seasontest.js plays it (B3.league.create(seed), B3.season.create with no user team, B3.season.sim),
// with B3.staff.afterGame wrapped to read each game's pitchers. The wrap reads only: it calls the real afterGame with the same
// arguments and draws no random number, so the season is the one seasontest plays (checked: the runs and the starters' line match
// seasontest's on the same seed).
//
// METHOD (written before any number was read; Claude's defaults):
// - One appearance per pitcher a game (measures.js's unit). lg = 's' + seed + '-' + the team's league id; day = the season's calendar
//   day (S.day, off days counted, as B3.staff's rest counts them); start = the side's first pitcher; outs, pitches = B3.game's own
//   live counters for that pitcher; role = the day's role from B3.staff.gameTeam (team.roles); entryInn and exitInn = the innings of
//   the pitcher's first and last pitch in the log; margin = the pitcher's team's runs minus the other's before that first pitch,
//   summed from the log's pa.sc (every run in B3.game scores through a pa's sc list; checked per game against g.score, misses
//   counted and printed); entryOuts = the outs then (the last pa's o in that half; outs made off a pa, as caught stealing, are not
//   seen, so it is approximate and not used by any table).
// - reserve: true when the pitcher was not on the team's active roster on opening day (S.org[t].active after B3.season.create):
//   the shuttle's and the fill-ins' arms. The summary adds the shuttle's moves (S.moves with shuttle: true).
// - The summary line beside the tables: runs a team-game, starters' innings and pitches a start, relievers' ERA (earned runs from
//   pa.sc's er charged to relief appearances, x 27 / relief outs) and the starters' ERA the same way.
const fs = require('fs');
const path = require('path');
const { loadCore } = require(path.join(__dirname, '..', '..', 'load'));
const M = require(path.join(__dirname, 'measures'));
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function run(seed) {
  const B3 = loadCore();
  const L = B3.league.create(String(seed));
  const S = B3.season.create(L, { user: null });
  const lgOf = {};
  for (const lg of B3.teams.LEAGUES) for (const d of lg.divisions) for (const id of d.teams) lgOf[id] = lg.id;
  const opening = {};
  for (const tid in S.org) for (const id of S.org[tid].active) opening[tid + ':' + id] = true;
  const apps = [];
  const sum = { games: 0, runs: 0, scMiss: 0, sOuts: 0, sP: 0, starts: 0, rOuts: 0, rER: 0, sER: 0 };
  const after = B3.staff.afterGame;
  let gi = 0;
  B3.staff.afterGame = function (L0, S0, g, day) {
    gi++;
    const first = {}, last = {}, score = [0, 0], entry = {};
    let outs = 0, half = '';
    for (const e of g.log) {
      const hk = e.i + ':' + e.h;
      if (hk !== half) { half = hk; outs = 0; }
      if (e.e === 'pitch') {
        if (!(e.p in first)) { first[e.p] = e.i; entry[e.p] = { outs, margin: null, bat: e.h }; entry[e.p].score = score.slice(); }
        last[e.p] = e.i;
      } else if (e.e === 'pa') {
        if (typeof e.o === 'number') outs = e.o;
        const sc = e.sc || [];
        score[e.h] += sc.length;
        for (const s of sc) {
          const side = 1 - e.h, tm = g.teams[side], k = tm.used[0] === s.p ? 'sER' : 'rER';
          sum[k] += s.er || 0;
        }
      }
    }
    if (score[0] !== g.score[0] || score[1] !== g.score[1]) sum.scMiss++;
    sum.games++; sum.runs += g.score[0] + g.score[1];
    g.teams.forEach((side, s) => {
      side.used.forEach((id, k) => {
        const lv = side.live[id], en = entry[id] || { outs: 0, score: [0, 0] };
        const margin = k === 0 ? 0 : en.score[s] - en.score[1 - s];
        apps.push({ lg: 's' + seed + '-' + lgOf[side.id], team: side.id, id, day, gi, start: k === 0, outs: lv.outs, pitches: lv.pitches,
          entryInn: first[id] || g.inning, exitInn: last[id] || first[id] || g.inning, entryOuts: en.outs, margin,
          role: side.roles ? side.roles[id] || null : null, reserve: !opening[side.id + ':' + id] });
        if (k === 0) { sum.starts++; sum.sOuts += lv.outs; sum.sP += lv.pitches; } else sum.rOuts += lv.outs;
      });
    });
    return after(L0, S0, g, day);
  };
  const t0 = Date.now();
  B3.season.sim(L, S);
  B3.staff.afterGame = after;
  const relief = apps.filter((a) => !a.start);
  const resOuts = relief.filter((a) => a.reserve).reduce((s, a) => s + a.outs, 0);
  const line = {
    seed: String(seed), tweak: process.env.B3_TWEAK || null, sim_s: Math.round((Date.now() - t0) / 1000),
    runs_per_team_game: sum.runs / sum.games / 2, sc_misses: sum.scMiss,
    starter_ip_per_start: sum.sOuts / 3 / sum.starts, starter_pitches_per_start: sum.sP / sum.starts,
    starter_era: 27 * sum.sER / sum.sOuts, reliever_era: 27 * sum.rER / sum.rOuts,
    reserve_relief_ip_share_pct: 100 * resOuts / sum.rOuts,
    shuttles_per_team: S.moves.filter((m) => m.shuttle && m.kind === 'recall').length / L.teams.length
  };
  return { line, apps };
}

if (require.main === module) {
  const seed = arg('seed', '1');
  const R = run(seed);
  const tables = M.all(R.apps);
  const out = { line: R.line, tables };
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(out, null, 1));
  if (arg('apps')) fs.writeFileSync(arg('apps'), JSON.stringify(R.apps));
  const r = tables.ranks;
  console.log(JSON.stringify(Object.assign({}, R.line, { busiest: r.busiest, ranks_ip: r.rows.map((x) => +x.ip.toFixed(1)) })));
}

module.exports = { run };
