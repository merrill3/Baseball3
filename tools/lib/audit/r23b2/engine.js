'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s; state.md 349, 353; report 350), the engine side. Usage:
//   node tools/lib/audit/r23b2/engine.js [--seed=25] [--json=FILE]       (B3_TWEAK=file.js plays a point, tools/lib/load.js)
// One seeded season exactly as tools/seasontest.js plays it (and r23b1/engine.js: B3.league.create(seed), B3.season.create with no
// user team, B3.season.sim), with two read-only wraps: B3.staff.afterGame (the game's pitchers, b1's) and B3.manager.cpu.change
// (reads the state at every pitching change, calls the real function with the same arguments, returns its answer untouched, draws
// no random number of its own). Checked as b1 did: its season's runs, starters' innings and pitches equal the unwrapped season's.
//
// METHOD (written before any number was read; Claude's defaults unless marked):
// - APPEARANCES as r23b1/engine.js: one per pitcher a game; start = the side's first pitcher; outs and pitches are B3.game's own live
//   counters; entryInn / exitInn from the log's pitches; margin = the pitcher's team's lead (runs) before his first pitch (the log's
//   pa.sc); role = the day's label from B3.staff (team.roles: CL / SU / MR / LR); reserve = not on the opening-day active roster.
// - ENTRY STATE, exact: the wrap on cpu.change records, at the decision that brings a pitcher in, the inning, half (0 top), outs, the
//   bases (bit 1 first, 2 second, 4 third), the home team's lead (side 1 is the home team: it fields in the top), the leverage index
//   there (we.js on out/we.json, the MLB table), and which of pickReliever's three branches picked him: CL (the 9th or later, a lead
//   of 0-3, a CL in the pen), SU (the 7th or later, a lead of 0-3, an SU in the pen), else (the first MR / LR in the pen's order).
//   `firstMR` = he is the first MR / LR in the pen; `after` = the relievers still unused: the day's CL and SU labels left in the pen.
//   A change that cpu.change did not make (a forced substitution) has no record; it is counted (`noEntry`) and left out of leverage.
// - Leverage is read at the pitching change (the first batter faced, with the count 0-0), as MLB's is.
const fs = require('fs');
const path = require('path');
const { loadCore } = require(path.join(__dirname, '..', '..', 'load'));
const W = require(path.join(__dirname, 'we'));
const M = require(path.join(__dirname, 'measures'));
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const TABLE = JSON.parse(fs.readFileSync(path.join(__dirname, 'out', 'we.json'), 'utf8'));

function run(seed) {
  const B3 = loadCore();
  const L = B3.league.create(String(seed));
  const S = B3.season.create(L, { user: null });
  const lgOf = {};
  for (const lg of B3.teams.LEAGUES) for (const d of lg.divisions) for (const id of d.teams) lgOf[id] = lg.id;
  const opening = {};
  for (const tid in S.org) for (const id of S.org[tid].active) opening[tid + ':' + id] = true;
  const role = (team, id) => (team.roles && team.roles[id]) || team.players[id].role || '';
  const rec = new WeakMap(); // g -> { id -> entry }
  const change = B3.manager.cpu.change;
  B3.manager.cpu.change = function (d, g) {
    const r = change.call(this, d, g);
    if (r && r.pitcher) {
      const team = g.teams[d.side], pen = team.bullpen;
      const lead = g.score[d.side] - g.score[1 - d.side];
      const bases = (g.bases[0] ? 1 : 0) | (g.bases[1] ? 2 : 0) | (g.bases[2] ? 4 : 0);
      const mh = g.score[1] - g.score[0];
      const hasCL = pen.some((x) => role(team, x) === 'CL'), hasSU = pen.some((x) => role(team, x) === 'SU');
      const branch = g.inning >= 9 && lead >= 0 && lead <= 3 && hasCL ? 'CL' : g.inning >= 7 && lead >= 0 && lead <= 3 && hasSU ? 'SU' : 'else';
      const firstMR = pen.find((x) => role(team, x) === 'MR' || role(team, x) === 'LR');
      const m = rec.get(g) || {}; rec.set(g, m);
      m[r.pitcher] = { inn: g.inning, half: g.half, outs: g.outs, bases, mh, li: W.LI(TABLE, g.inning, g.half, g.outs, bases, mh), branch,
        firstMR: r.pitcher === firstMR, k: team.used.length, idleCL: pen.some((x) => x !== r.pitcher && role(team, x) === 'CL'),
        idleSU: pen.some((x) => x !== r.pitcher && role(team, x) === 'SU'), pitcherRole: role(team, d.pitcher) };
    }
    return r;
  };
  const apps = [];
  const sum = { games: 0, runs: 0, scMiss: 0, sOuts: 0, sP: 0, starts: 0, rOuts: 0, rER: 0, sER: 0, noEntry: 0, entries: 0 };
  const after = B3.staff.afterGame;
  let gi = 0;
  B3.staff.afterGame = function (L0, S0, g, day) {
    gi++;
    const first = {}, last = {}, score = [0, 0], entry = {};
    for (const e of g.log) {
      if (e.e === 'pitch') {
        if (!(e.p in first)) { first[e.p] = e.i; entry[e.p] = { score: score.slice() }; }
        last[e.p] = e.i;
      } else if (e.e === 'pa') {
        const sc = e.sc || [];
        score[e.h] += sc.length;
        for (const s of sc) { const side = 1 - e.h, tm = g.teams[side], k = tm.used[0] === s.p ? 'sER' : 'rER'; sum[k] += s.er || 0; }
      }
    }
    if (score[0] !== g.score[0] || score[1] !== g.score[1]) sum.scMiss++;
    sum.games++; sum.runs += g.score[0] + g.score[1];
    const rg = rec.get(g) || {};
    g.teams.forEach((side, s) => {
      side.used.forEach((id, k) => {
        const lv = side.live[id], en = entry[id] || { score: [0, 0] };
        const margin = k === 0 ? 0 : en.score[s] - en.score[1 - s];
        const x = rg[id];
        const a = { lg: 's' + seed + '-' + lgOf[side.id], team: side.id, id, day, gi, start: k === 0, ord: k, outs: lv.outs, pitches: lv.pitches,
          entryInn: first[id] || g.inning, exitInn: last[id] || first[id] || g.inning, margin,
          role: side.roles ? side.roles[id] || null : null, reserve: !opening[side.id + ':' + id], pos: false };
        if (k > 0) { if (x) { a.e = { inn: x.inn, half: x.half, outs: x.outs, bases: x.bases, mh: x.mh }; a.li = x.li; a.branch = x.branch; a.firstMR = x.firstMR; a.k = x.k; a.idleCL = x.idleCL; a.idleSU = x.idleSU; a.prevRole = x.pitcherRole; sum.entries++; } else sum.noEntry++; }
        apps.push(a);
        if (k === 0) { sum.starts++; sum.sOuts += lv.outs; sum.sP += lv.pitches; } else sum.rOuts += lv.outs;
      });
    });
    return after(L0, S0, g, day);
  };
  const t0 = Date.now();
  B3.season.sim(L, S);
  B3.staff.afterGame = after; B3.manager.cpu.change = change;
  const relief = apps.filter((a) => !a.start);
  const resOuts = relief.filter((a) => a.reserve).reduce((s, a) => s + a.outs, 0);
  const line = {
    seed: String(seed), tweak: process.env.B3_TWEAK || null, sim_s: Math.round((Date.now() - t0) / 1000),
    runs_per_team_game: sum.runs / sum.games / 2, sc_misses: sum.scMiss, no_entry_record: sum.noEntry, entry_records: sum.entries,
    starter_ip_per_start: sum.sOuts / 3 / sum.starts, starter_pitches_per_start: sum.sP / sum.starts,
    starter_era: 27 * sum.sER / sum.sOuts, reliever_era: 27 * sum.rER / sum.rOuts, reserve_relief_ip_share_pct: 100 * resOuts / sum.rOuts
  };
  return { line, apps };
}

if (require.main === module) {
  const seed = arg('seed', '25');
  const R = run(seed);
  if (arg('json')) fs.writeFileSync(arg('json'), JSON.stringify(R));
  const T = M.b1.teams(R.apps), r = M.b1.ranks(T);
  console.log(JSON.stringify(Object.assign({}, R.line, { busiest: r.busiest.map((x) => x.ip + '/' + x.g), ranks_ip: r.rows.map((x) => +x.ip.toFixed(1)) })));
}
module.exports = { run };
