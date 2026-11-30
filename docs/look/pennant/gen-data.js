// Session 42c (the pennant and the jersey): writes docs/look/pennant/data.js and docs/look/jersey/data.js: the real content both looks' mockups show.
// It only reads the game's code (js/core/ through tools/lib/load.js); it changes nothing in the game.
// Usage: node docs/look/pennant/gen-data.js [--seeds=1,2,3,4]
// Each seed plays one whole season and keeps its schedule, results, injuries and the batting leaders at the snapshot
// (the Bodegas' game 96, Session 41's sample day) and at the end. Seed 1 (the Bodegas 87-75) is the main one; seed 12 (66-96) gives the
// "losing season" moment the same team in a season where it lost. (Seed 4 stops on day 169, "CHE has no pitcher":
// the known pitching-depth gap from M2's review, reported in 42b's notes.md and state.md.)
'use strict';
const fs = require('fs');
const path = require('path');
const { loadCore } = require('../../../tools/lib/load');

const arg = (k, d) => { const x = process.argv.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
const seeds = arg('seeds', '1,12').split(',');
const ME = 'NYB', SNAP_GAMES = 95;
const r3 = (x) => Math.round(x * 1000) / 1000, r1 = (x) => Math.round(x * 10) / 10;

function batRows(B3, L, S) {
  const C = B3.stats.constants(L, S), W = B3.war.season(L, S);
  return B3.stats.players(L, S, 'bat', C).filter((r) => r.qualified).map((r) => {
    const l = r.line, x = r.rate, w = W.bat[r.id];
    return { id: r.id, name: r.name, team: r.team, pos: r.pos, G: l.G, PA: l.PA, H: l.H, HR: l.HR, RBI: l.RBI, SB: l.SB,
      AVG: r3(x.AVG), OBP: r3(x.OBP), SLG: r3(x.SLG), OPS: r3(x.OPS), wRCp: Math.round(x.wRCplus), WAR: w ? r1(w.war) : 0 };
  }).sort((a, b) => b.WAR - a.WAR).slice(0, 40);
}

function seasonOf(B3, seed, full) {
  const t0 = Date.now();
  const L = B3.league.create(seed);
  const S = B3.season.create(L, { user: ME });
  const games = L.schedule.games;
  let snap = null;
  while (S.phase !== 'done') {
    if (full && !snap && S.teams[ME].games >= SNAP_GAMES) snap = { day: S.day, bat: batRows(B3, L, S) };
    B3.season.playDay(L, S);
  }
  const res = games.map((g) => { const r = S.results[g.id]; return r ? [r[0], r[1]] : null; });
  const out = { seed: seed, results: res, W: S.teams[ME].W, L: S.teams[ME].L };
  if (full) {
    out.teams = L.teams.map((t) => ({ id: t.id, city: t.city, name: t.name, league: t.league, division: t.division,
      colors: t.colors, park: B3.teams.park(t.id).name }));
    out.days = S.days;
    out.games = games.map((g) => [g.day, g.away, g.home]);
    out.snap = snap;
    out.endBat = batRows(B3, L, S);
    const by = {};
    for (const t of L.teams) for (const k of ['regulars', 'bench', 'starters', 'relievers', 'reserves']) for (const p of t.org[k]) by[p.id] = p;
    out.inj = S.injLog.filter((x) => x.list !== 'DTD').map((x) => ({ day: x.day, team: x.team, who: by[x.id] ? by[x.id].name : x.id,
      pos: by[x.id] ? (by[x.id].pitches ? (by[x.id].role === 'SP' || by[x.id].role === 'starter' ? 'SP' : 'RP') : by[x.id].pos) : '',
      list: x.list, what: x.name, days: x.days, season: !!x.season }));
    out.extra = S.extra.map((e) => [e.day, e.away, e.home, S.results[e.id] ? S.results[e.id].slice(0, 2) : null]);
  }
  console.log('seed ' + seed + ': NYB ' + out.W + '-' + out.L + ' (' + Math.round((Date.now() - t0) / 1000) + ' s)');
  return out;
}

// Every seed is kept whole (its own schedule, results, injuries and leaders: the schedule and the players depend on
// the seed), so a moment never mixes two seasons. The teams are the same in every seed.
const out = { teams: null, seasons: {} };
for (const s of seeds) {
  const o = seasonOf(loadCore(), s, true);
  out.teams = o.teams; delete o.teams;
  out.seasons[s] = o;
}
const main = out;
// The same data serves both looks (one file in each folder, so each folder opens on its own).
const text = '// Written by docs/look/pennant/gen-data.js (Session 42c) from the game\'s own season sim; real teams, invented players.\n' +
  'window.LOOK_DATA = ' + JSON.stringify(main) + ';\n';
for (const dir of [__dirname, path.join(__dirname, '..', 'jersey')]) {
  const file = path.join(dir, 'data.js');
  fs.writeFileSync(file, text);
  console.log('wrote ' + file + ' (' + Math.round(fs.statSync(file).size / 1024) + ' KB)');
}
