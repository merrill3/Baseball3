// A full season's checks (M2 step 2.2, Session 38; CLAUDE.md "Test after changes": from M2). Plays one season of a new
// league with B3.season and checks that everything adds up, then prints its realism against DESIGN.md sections 7 and 8.
// Prints "all checks passed" or the problems (exit 1).
// Usage: node tools/seasontest.js [--seed=1] [--user=NYB] [--save=file.json] (writes { league seed, season } for tools)
//
// Checks: every scheduled game played once, 162 a team plus tiebreakers; wins equal losses and runs scored equal runs
// allowed; the players' season lines add up to the teams' records (runs, hits, home runs, walks, strikeouts and hit
// batters both ways, one win and one loss a game, saves only on winning teams' pitchers); putouts equal outs; the
// diagnostics' pitches equal pitches thrown; the six postseason teams a league (division winners lead their divisions,
// the wild cards are the best of the rest, ties only through tiebreaker games); the season survives a copy through JSON;
// a season's sim under 1 minute (the owner's cap, Session 31).
'use strict';
const fs = require('fs');
const { loadCore } = require('./lib/load');

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  return { seed: opt('seed', '1'), user: opt('user', null), save: opt('save', null) };
}

function main() {
  const o = args();
  const B3 = loadCore();
  const t0 = Date.now();
  const L = B3.league.create(o.seed);
  const tBuild = Date.now() - t0;
  const S = B3.season.create(L, { user: o.user });
  const t1 = Date.now();
  B3.season.sim(L, S);
  const ms = Date.now() - t1;
  const problems = [];
  const bad = (m) => problems.push(m);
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
  if (ms > 60000) bad('a season took ' + (ms / 1000).toFixed(1) + ' s (the cap is 60 s)');

  report(B3, L, S, ms, tBuild, json.length, played);
  if (o.save) fs.writeFileSync(o.save, JSON.stringify({ seed: o.seed, season: S }));
  if (problems.length) {
    console.log('\n' + problems.length + ' problem(s):');
    for (const p of problems.slice(0, 40)) console.log('  ' + p);
    process.exit(1);
  }
  console.log('all checks passed');
}

// The season's realism (prints; checks nothing). DESIGN.md section 7's per-league targets and section 8's workloads;
// the MLB leader ranges are Claude's rough reading of 2021-2025 seasons (general knowledge, not research).
function report(B3, L, S, ms, tBuild, bytes, played) {
  const C = B3.stats.constants(L, S);
  const hit = B3.stats.players(L, S, 'bat', C), pit = B3.stats.players(L, S, 'pit', C);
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
  console.log('Per league (DESIGN.md section 7, the older targets; MLB 2021-2025 leaders, Claude\'s rough reading):');
  for (const lg of ['UL', 'DL']) {
    const q = hit.filter((r) => r.league === lg && r.qualified), qp = pit.filter((r) => r.league === lg && r.qualified);
    const all = hit.filter((r) => r.league === lg), allp = pit.filter((r) => r.league === lg);
    const top = (rows, f, low) => rows.slice().sort((a, b) => (low ? f(a) - f(b) : f(b) - f(a)))[0];
    const champ = top(q, (r) => r.rate.AVG);
    console.log('  ' + lg + ': qualified hitters ' + q.length + ' [MLB about 65 a league], starters ' + qp.length + ' [about 20-25]');
    console.log('    batting champion ' + f3(champ.rate.AVG) + ' [.330-.350; MLB .310-.350]; .300 hitters ' + q.filter((r) => r.rate.AVG >= 0.2995).length +
      ' [5-10]; under .240 ' + q.filter((r) => r.rate.AVG < 0.2395).length + ' (more than at .300); .600 SLG ' + q.filter((r) => r.rate.SLG >= 0.5995).length + ' [1-2, maybe 3-4]');
    console.log('    starters with K% 28+ ' + qp.filter((r) => r.rate.Kp >= 28).length + ' [1-2, maybe 3-4]; ERA leader ' + f2(top(qp, (r) => r.rate.ERA, true).rate.ERA) +
      ' [MLB 2.0-2.8]; FIP leader ' + f2(top(qp, (r) => r.rate.FIP, true).rate.FIP) + '; K-BB% leader ' + f1(top(qp, (r) => r.rate.KBBp).rate.KBBp) + ' [about 22-28]');
    const best = (rows, k) => Math.max.apply(null, rows.map((r) => r.line[k]));
    console.log('    leaders: HR ' + best(all, 'HR') + ' [45-60], RBI ' + best(all, 'RBI') + ' [120-145], R ' + best(all, 'R') + ' [115-135], H ' + best(all, 'H') +
      ' [190-215], SB ' + best(all, 'SB') + ' [45-70]; W ' + best(allp, 'W') + ' [16-20], K ' + best(allp, 'K') + ' [230-290], SV ' + best(allp, 'SV') +
      ' [38-50], HLD ' + best(allp, 'HLD') + ' [30-40], QS ' + best(allp, 'QS') + ' [20-25]');
    const sp = allp.filter((r) => r.line.GS > 0), rp = allp.filter((r) => r.line.GS === 0);
    const maxIp = Math.max.apply(null, sp.map((r) => r.rate.ip)), relIp = Math.max.apply(null, rp.map((r) => r.rate.ip)), relG = Math.max.apply(null, rp.map((r) => r.line.G));
    console.log('    workload (DESIGN.md section 8): top starter ' + f1(maxIp) + ' innings [under about 210]; busiest reliever ' + f1(relIp) + ' innings [60-80], most games ' + relG + ' [at most about 75]');
  }
}

main();
