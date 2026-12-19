// R2.3r4 (b): when MLB's errors happen, from cache v2 (state.md 314; phase2-r23.md 6.3 item 1k).
// METHOD (written before any number): every pitch row with a non-empty `events` that is a plate appearance's end (not a caught-stealing,
// pickoff, stolen-base, wild-pitch, passed-ball, balk or other-advance event, which end no plate appearance) is one plate appearance, put in its
// state before the pitch: outs_when_up (0/1/2) and the occupied bases (on_1b / on_2b / on_3b non-empty), written "outs bases" like "2 1-3",
// the engine's key. Regular season only: games dated up to each season's last regular day (2024-09-30, 2025-09-28, 2026-09-27); a
// team-game is 2 x the games counted, so a rate "a team-game" is the count / (2 x games). Counted: plate appearances, `field_error` (a batter
// who reached on an error: the twin of the engine's res 'E'), `catcher_interf`, by state; and the extra-inning measures: the share of games that
// reached the 10th, the extra half-innings a team-game. Written to out/b_cache.json. The engine's twin is c_engine.js's `roe`/`pa` tables.
'use strict';
const fs = require('fs'), path = require('path');
const cache = require('../cache');
const dir = process.argv[2] || process.env.HOME + '/b3-audit/cache';
const LAST = { 2024: '2024-09-30', 2025: '2025-09-28', 2026: '2026-09-27' };
const NOPA = /^(caught_stealing|pickoff|stolen_base|wild_pitch|passed_ball|balk|other_advance|runner_double_play|cs_double_play)/;
const acc = { games: {}, maxInn: {}, halves: {}, pa: {}, fe: {}, ci: {}, paN: 0, feN: 0, ciN: 0, byYear: {} };
(async () => {
  await cache.each(dir, (r) => {
    const y = +r.game_date.slice(0, 4);
    if (r.game_date > LAST[y]) return;
    const g = r.game_pk;
    if (!(g in acc.games)) { acc.games[g] = y; acc.maxInn[g] = 0; }
    if (r.inning > acc.maxInn[g]) acc.maxInn[g] = r.inning;
    if (r.inning >= 10) acc.halves[g + '.' + r.inning + '.' + r.inning_topbot] = y;
    if (!r.events || NOPA.test(r.events)) return;
    const k = r.outs_when_up + ' ' + [r.on_1b, r.on_2b, r.on_3b].map((x, i) => (x ? i + 1 : '-')).join('');
    const Y = acc.byYear[y] = acc.byYear[y] || { pa: 0, fe: 0, ci: 0 };
    acc.pa[k] = (acc.pa[k] || 0) + 1; acc.paN++; Y.pa++;
    if (r.events === 'field_error') { acc.fe[k] = (acc.fe[k] || 0) + 1; acc.feN++; Y.fe++; }
    if (r.events === 'catcher_interf') { acc.ci[k] = (acc.ci[k] || 0) + 1; acc.ciN++; Y.ci++; }
  }, { cols: ['game_pk', 'game_date', 'inning', 'inning_topbot', 'outs_when_up', 'on_1b', 'on_2b', 'on_3b', 'events'] });
  const games = Object.keys(acc.games).length, tg = 2 * games;
  const extraGames = Object.keys(acc.maxInn).filter((g) => acc.maxInn[g] >= 10).length, extraHalves = Object.keys(acc.halves).length;
  const res = { games, team_games: tg, pa: acc.pa, field_error: acc.fe, catcher_interf: acc.ci, paN: acc.paN, feN: acc.feN, ciN: acc.ciN, byYear: acc.byYear,
    fe_tg: acc.feN / tg, ci_tg: acc.ciN / tg, extra_game_share: extraGames / games, extra_halves_tg: extraHalves / tg, pa_tg: acc.paN / tg,
    gamesByYear: Object.values(acc.games).reduce((o, y) => { o[y] = (o[y] || 0) + 1; return o; }, {}) };
  fs.mkdirSync(path.join(__dirname, 'out'), { recursive: true });
  fs.writeFileSync(path.join(__dirname, 'out', 'b_cache.json'), JSON.stringify(res, null, 1) + '\n');
  console.log(JSON.stringify({ games, gamesByYear: res.gamesByYear, paN: acc.paN, pa_tg: res.pa_tg, feN: acc.feN, fe_tg: res.fe_tg, ciN: acc.ciN, extra_game_share: res.extra_game_share, extra_halves_tg: res.extra_halves_tg }));
})();
