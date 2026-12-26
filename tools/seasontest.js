// A full season's checks (M2 step 2.2, Session 38; CLAUDE.md "Test after changes": from M2). Plays one season of a new
// league with B3.season and checks that everything adds up, then prints its realism against DESIGN.md sections 7 and 8.
// Prints "all checks passed" or the problems (exit 1).
// Usage: node tools/seasontest.js [--seed=1] [--user=NYB] [--save=file.json] (writes { league seed, season } for tools)
//        [--json=FILE] (R2.3x: writes the league line, tools/lib/leagueline.js, for tools/driftcheck.js)
//        [--mine] (step 3.3: your team, the first if no --user, has all three Auto-manage parts yours from Opening Day, with
//        its card against left-handers in another order)
//
// Checks: every scheduled game played once, 162 a team plus tiebreakers; wins equal losses and runs scored equal runs
// allowed; the players' season lines add up to the teams' records (runs, hits, home runs, walks, strikeouts and hit
// batters both ways, one win and one loss a game, saves only on winning teams' pitchers); putouts equal outs; the
// diagnostics' pitches equal pitches thrown; the six postseason teams a league (division winners lead their divisions,
// the wild cards are the best of the rest, ties only through tiebreaker games); the season survives a copy through JSON;
// a season's sim under 1 minute (the owner's cap, Session 31). From step 2.3 (Session 39): every day's rosters (at most 13
// hitters and 13 pitchers on hand, the organization 40), nobody plays while hurt, no reliever 3 days in a row and section
// 8's rest after long outings (short rest only in the noted emergencies), starters on 4 days' rest (short only in the noted
// emergencies), nobody past the pitching limit while an arm is left (R2.4 step 4e), the injured lists' least days, MLB's option clock, WAR's totals (570 / 430 wins a 2,430 games).
'use strict';
const fs = require('fs');
const { loadCore } = require('./lib/load');
const { limitCheck } = require('./lib/gamecheck');

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  return { seed: opt('seed', '1'), user: opt('user', null), save: opt('save', null), json: opt('json', null), mine: a.indexOf('--mine') >= 0 };
}

function main() {
  const o = args();
  const B3 = loadCore();
  const t0 = Date.now();
  const L = B3.league.create(o.seed);
  const tBuild = Date.now() - t0;
  const S = B3.season.create(L, { user: o.user });
  if (o.mine) {
    const tid = o.user || L.teams[0].id;
    for (const part of B3.staff.PARTS) B3.staff.setMine(L, S, tid, part, true);
    const c = S.org[tid].cards.R.slice(), k = c.splice(0, 3);
    B3.staff.setCard(L, S, tid, 'L', c.concat(k)); // the top three bat 7th-9th against left-handers
    console.log('All three parts yours for ' + tid);
  }
  const problems = [];
  const bad = (m) => problems.push(m);
  // Step 2.3's daily checks: watch each game's players and each morning's rosters.
  const games = [], startDay = B3.staff.startDay, afterGame = B3.staff.afterGame;
  B3.staff.afterGame = function (L0, S0, g, day) {
    for (const side of g.teams) games.push({ day: day, team: side.id, lineup: side.lineup.slice(), used: side.used.map((id) => [id, side.live[id].pitches]) });
    for (const p of limitCheck(g, B3)) bad('day ' + day + ': ' + p); // step 4e: nobody past the limit while an arm is left
    return afterGame(L0, S0, g, day);
  };
  B3.staff.startDay = function (L0, S0, day) {
    const r = startDay(L0, S0, day);
    for (const t of L0.teams) {
      const og = S0.org[t.id], here = og.active.filter((id) => og.il.indexOf(id) < 0);
      const np = here.filter((id) => !!B3.staff.player(L0, id).pitches).length;
      if (np > 13 || here.length - np > 13) bad(t.id + ' day ' + day + ': ' + (here.length - np) + ' hitters, ' + np + ' pitchers on hand');
      // The 40-man roster (Session 44: those on the 60-day list don't count, and emergency signings fill their places).
      const n = og.active.length + og.reserves.length, n60 = og.il.filter((id) => S0.inj[id] && S0.inj[id].list === 'IL60').length;
      if (new Set(og.active.concat(og.reserves)).size !== n || n < 40 || n - n60 > 40) bad(t.id + ' day ' + day + ': the 40-man roster is not 40');
    }
    return r;
  };
  const LL = o.json ? require('./lib/leagueline') : null, watch = LL ? LL.watch(B3) : null;
  const t1 = Date.now();
  B3.season.sim(L, S);
  const ms = Date.now() - t1;
  if (watch) watch.stop();
  B3.staff.afterGame = afterGame; B3.staff.startDay = startDay;
  staffChecks(B3, L, S, games, bad);
  const K = B3.season.KEYS;

  // Games.
  for (const gm of L.schedule.games) if (!S.results[gm.id]) bad('game ' + gm.id + ' not played');
  const played = Object.keys(S.results).length;
  if (played !== L.schedule.games.length + S.extra.length) bad('played ' + played + ' games');
  const extraBy = {};
  for (const x of S.extra) { extraBy[x.home] = (extraBy[x.home] || 0) + 1; extraBy[x.away] = (extraBy[x.away] || 0) + 1; }
  let W = 0, Lo = 0, RS = 0, RA = 0;
  for (const id in S.teams) {
    const t = S.teams[id];
    if (t.W + t.L !== 162 + (extraBy[id] || 0)) bad(id + ' played ' + (t.W + t.L));
    if (t.home[0] + t.home[1] + t.away[0] + t.away[1] !== t.W + t.L) bad(id + ': home and away');
    W += t.W; Lo += t.L; RS += t.RS; RA += t.RA;
  }
  if (W !== played || Lo !== played) bad('wins ' + W + ', losses ' + Lo + ' for ' + played + ' games');
  if (RS !== RA) bad('runs scored ' + RS + ' against allowed ' + RA);

  // Lines against records.
  const bat = {}, pit = {};
  for (const id in S.teams) { bat[id] = {}; pit[id] = {}; for (const k of K.bat) bat[id][k] = 0; for (const k of K.pit) pit[id][k] = 0; }
  for (const id in S.bat) for (const k of K.bat) bat[S.bat[id].team][k] += S.bat[id][k];
  for (const id in S.pit) for (const k of K.pit) pit[S.pit[id].team][k] += S.pit[id][k];
  let sumW = 0, sumL = 0, sumSV = 0, pitches = 0, outs = 0;
  for (const id in S.teams) {
    const t = S.teams[id];
    if (bat[id].R !== t.RS) bad(id + ': batters\' runs ' + bat[id].R + ' against ' + t.RS);
    if (pit[id].R !== t.RA) bad(id + ': runs charged ' + pit[id].R + ' against ' + t.RA);
    if (pit[id].W !== t.W || pit[id].L !== t.L) bad(id + ': pitchers\' W-L ' + pit[id].W + '-' + pit[id].L + ' against ' + t.W + '-' + t.L);
    if (pit[id].SV > t.W) bad(id + ': more saves than wins');
    sumW += pit[id].W; sumL += pit[id].L; sumSV += pit[id].SV; pitches += pit[id].P; outs += pit[id].outs;
  }
  const tot = (m, k) => { let s = 0; for (const id in m) s += m[id][k]; return s; };
  for (const [b, p] of [['H', 'H'], ['HR', 'HR'], ['BB', 'BB'], ['K', 'K'], ['HBP', 'HBP'], ['PA', 'BF']]) {
    if (tot(bat, b) !== tot(pit, p)) bad('batters\' ' + b + ' ' + tot(bat, b) + ' against pitchers\' ' + p + ' ' + tot(pit, p));
  }
  let po = 0;
  for (const id in S.fld) for (const pos in S.fld[id]) po += S.fld[id][pos].PO;
  if (po !== outs) bad('putouts ' + po + ' against outs ' + outs);
  let dn = 0, dp = 0;
  for (const id in S.diag.bat) dn += S.diag.bat[id].n;
  for (const id in S.diag.pit) dp += S.diag.pit[id].n;
  if (dn !== pitches || dp !== pitches) bad('diagnostics\' pitches ' + dn + ' / ' + dp + ' against ' + pitches);

  // The postseason teams.
  if (S.phase !== 'done' || !S.post) bad('the season did not finish');
  else {
    for (const lg of B3.teams.LEAGUES) {
      const P = S.post.leagues[lg.id];
      if (P.division.length !== 3 || P.wild.length !== 3) bad(lg.id + ': ' + P.division.length + ' division winners, ' + P.wild.length + ' wild cards');
      const reg = (id) => { const v = S.teams[id].vs; let w = 0, l = 0; for (const x in v) { w += v[x][0]; l += v[x][1]; } return w / (w + l); };
      lg.divisions.forEach((d, i) => {
        const best = Math.max.apply(null, d.teams.map(reg));
        if (reg(P.division[i]) !== best) bad(lg.id + ' ' + d.name + ': the winner is not a leader');
        const tied = d.teams.filter((id) => reg(id) === best);
        if (tied.length > 1 && !S.extra.some((x) => x.for === 'division' && tied.indexOf(x.home) >= 0)) bad(lg.id + ' ' + d.name + ': a tie with no game');
      });
      const rest = lg.divisions.reduce((a, d) => a.concat(d.teams), []).filter((id) => P.division.indexOf(id) < 0);
      const cut = Math.min.apply(null, P.wild.map(reg));
      for (const id of rest) if (P.wild.indexOf(id) < 0 && reg(id) > cut) bad(lg.id + ': ' + id + ' left out of the wild cards');
    }
  }
  // Plain data.
  const json = JSON.stringify(S);
  if (JSON.stringify(JSON.parse(json)) !== json) bad('the season is not plain data');
  if (ms > 90000) bad('a season took ' + (ms / 1000).toFixed(1) + ' s (the cap is 90 s, owner\'s choice, Dec 12)');

  report(B3, L, S, ms, tBuild, json.length, played);
  if (o.save) fs.writeFileSync(o.save, JSON.stringify({ seed: o.seed, season: S }));
  if (LL) fs.writeFileSync(o.json, JSON.stringify({ tool: 'seasontest', seed: o.seed, line: LL.line(B3, L, S, watch, ms, json.length) }, null, 1) + '\n');
  if (problems.length) {
    console.log('\n' + problems.length + ' problem(s):');
    for (const p of problems.slice(0, 40)) console.log('  ' + p);
    process.exit(1);
  }
  console.log('all checks passed');
}

// Step 2.3's rules over the season's games (see the header).
function staffChecks(B3, L, S, games, bad) {
  const hurt = {};
  for (const x of S.injLog) (hurt[x.id] = hurt[x.id] || []).push(x);
  const R = B3.staff.REST, LI = B3.injury.LIST, clock = B3.staff.MOVES.clock;
  const outings = {}, starts = {};
  let shortRest = 0, shortStart = 0;
  for (const gm of games) {
    for (const id of gm.lineup.concat(gm.used.map((u) => u[0]))) {
      for (const x of hurt[id] || []) if (gm.day > x.day && gm.day < x.back) bad(id + ' played on day ' + gm.day + ' while hurt (' + x.name + ')');
    }
    gm.used.forEach((u, i) => {
      if (i === 0) (starts[u[0]] = starts[u[0]] || []).push(gm.day);
      (outings[u[0]] = outings[u[0]] || []).push([gm.day, u[1], i === 0]);
    });
  }
  for (const id in outings) {
    const o = outings[id];
    for (let i = 0; i < o.length; i++) {
      if (o[i][2]) continue; // rest before a start is the start's rule
      if (i >= 2 && o[i][0] === o[i - 1][0] + 1 && o[i - 1][0] === o[i - 2][0] + 1) bad(id + ' pitched 3 days in a row (day ' + o[i][0] + ')');
      for (let j = i - 1; j >= 0 && o[j][0] >= o[i][0] - R.keep; j--) {
        let need = 0;
        for (const r of R.pen) if (o[j][1] > r[0]) { need = r[1]; break; }
        if (o[i][0] <= o[j][0] + need) { shortRest++; break; }
      }
    }
  }
  for (const id in starts) for (let i = 1; i < starts[id].length; i++) if (starts[id][i] - starts[id][i - 1] < R.starter) shortStart++;
  if (shortRest > S.notes.shortRest) bad('relievers on short rest ' + shortRest + ', noted emergencies ' + S.notes.shortRest);
  if (shortStart > S.notes.shortStart + S.notes.spot) bad('starts on short rest ' + shortStart + ', noted ' + S.notes.shortStart);
  for (const x of S.injLog) {
    const least = x.list === 'DTD' ? 1 : x.list === 'IL60' ? LI.long : x.list === 'IL15' ? LI.pit : LI.hit;
    if (x.back - x.day - 1 < least) bad(x.id + ': ' + x.list + ' for ' + (x.back - x.day - 1) + ' days');
    if (x.list === 'DTD' && x.days > LI.knockMax) bad(x.id + ': a day-to-day knock of ' + x.days + ' days');
  }
  const down = {};
  for (const m of S.moves) {
    const key = m.team + ':' + m.id;
    if (m.kind === 'option') down[key] = m.day;
    if (m.kind === 'recall' && !m.for && !m.emergency && down[key] !== undefined) {
      const need = B3.staff.player(L, m.id).pitches ? clock.pit : clock.hit;
      if (m.day - down[key] < need) bad(m.id + ' recalled ' + (m.day - down[key]) + ' days after he was sent down');
    }
  }
  const W = B3.war.season(L, S), f = Object.keys(S.results).length / B3.war.K.games;
  if (Math.abs(W.total.bat - B3.war.K.hitWins * f) > 0.01 || Math.abs(W.total.pit - B3.war.K.pitWins * f) > 0.01) bad('WAR totals ' + W.total.bat.toFixed(1) + ' / ' + W.total.pit.toFixed(1));
}

// The season's realism (prints; checks nothing). DESIGN.md section 7's per-league targets and section 8's workloads;
// the MLB leader ranges are Claude's rough reading of 2021-2025 seasons (general knowledge, not research).
function report(B3, L, S, ms, tBuild, bytes, played) {
  const C = B3.stats.constants(L, S);
  const f3 = (x) => x.toFixed(3).replace(/^0/, ''), f2 = (x) => x.toFixed(2), f1 = (x) => x.toFixed(1);
  console.log('Season of league ' + S.seed + ': ' + played + ' games (' + S.extra.length + ' tiebreaker' + (S.extra.length === 1 ? '' : 's') + '), ' +
    (ms / 1000).toFixed(1) + ' s in one process (the league built in ' + tBuild + ' ms); the season as JSON ' + (bytes / 1e6).toFixed(2) + ' MB');
  const g = played * 2;
  console.log('League: runs ' + f2(C.bat.R / g) + ' a team-game, ' + f3(C.bat.H / C.bat.AB) + ' / ' + f3(C.OBP) + ' / ' + f3(C.SLG) +
    ', HR ' + f2(C.bat.HR / g) + ', ERA ' + f2(C.ERA) + ', FIP constant ' + f2(C.FIP) + ', wOBA scale ' + C.scale.toFixed(3));
  const st = B3.season.standings(L, S);
  for (const lg of st.leagues) {
    for (const d of lg.divisions) console.log('  ' + lg.id + ' ' + d.name.padEnd(8) + d.teams.map((r) => r.id + ' ' + r.W + '-' + r.L).join('  '));
  }
  const wins = [];
  for (const id in S.teams) wins.push(S.teams[id].W);
  const mean = wins.reduce((a, b) => a + b, 0) / wins.length;
  console.log('  wins: most ' + Math.max.apply(null, wins) + ', fewest ' + Math.min.apply(null, wins) + ', sd ' +
    f1(Math.sqrt(wins.reduce((a, b) => a + (b - mean) * (b - mean), 0) / wins.length)) + ' [MLB about 12]; postseason ' + JSON.stringify(S.post && S.post.leagues));
  console.log('Realism (DESIGN.md sections 7 and 8; MLB leader ranges are Claude\'s rough reading of 2021-2025; checks nothing):');
  let last = '';
  for (const r of require('./lib/seasonreal').rows(B3, L, S)) {
    const head = r.league === 'both' ? 'League' : r.league + ' ' + r.group;
    if (head !== last) { console.log('  ' + head + ':'); last = head; }
    console.log('    ' + r.measure.padEnd(46) + r.text.padStart(7) + '  [' + r.target + ']' + (r.status === 'in' ? '' : r.status === 'info' ? '' : '  ' + r.status));
  }
}

main();
