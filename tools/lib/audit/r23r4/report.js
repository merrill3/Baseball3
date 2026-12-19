// R2.3r4 report tables: reads out/a_bref.json, out/b_cache.json and out/c_engine_s{1,2,3}.json and prints the tables of state.md 314.
// METHOD (written before any number): (b) per outs 0/1/2 and per base state: MLB's field_error and plate appearances (cache v2) beside the
// engine's ROE (res 'E') and plate appearances, a team-game rate each (count / team-games), the share of the errors by outs, and the chance
// per plate appearance; the engine is the pooled nine seasons (seeds 1-3 x 3 seasons). Also the engine's advance-only errors and pickoff-throw
// errors by outs (no twin in the cache's field_error). (c) the agreement counts per variant, all half-innings and one-pitcher half-innings,
// and the disagreements by kind. (d) unearned runs a team-game, errors a team-game, unearned per error, MLB's beside the engine's, and the
// engine's unearned by the re-scoring's source; plus the extra-inning share. No judgement is made here: the fork's branch is read in 314.
'use strict';
const fs = require('fs'), path = require('path');
const o = (f) => JSON.parse(fs.readFileSync(path.join(__dirname, 'out', f)));
const M = o('b_cache.json'), BR = o('a_bref.json').res;
const seasons = [].concat(...[1, 2, 3].map((s) => o('c_engine_s' + s + '.json').seasons));
const E = { team_games: 0, games: 0, pa: {}, roe: {}, adv: {}, poe: {}, roeN: 0, advN: 0, poeN: 0, runs: 0, unearned: 0, extraGames: 0, extraHalves: 0, halves: 0, why: {}, engWhy: {}, dis: {}, var: {} };
const add = (a, b) => { for (const k in b) a[k] = (a[k] || 0) + b[k]; };
for (const A of seasons) {
  E.team_games += A.team_games; E.games += A.games; for (const t of ['pa', 'roe', 'adv', 'poe', 'unearnedByWhy', 'engUnearnedByMyWhy']) { const dst = t === 'unearnedByWhy' ? E.why : t === 'engUnearnedByMyWhy' ? E.engWhy : E[t]; add(dst, A[t]); }
  for (const k of ['roeN', 'advN', 'poeN', 'runs', 'unearned', 'extraGames', 'extraHalves']) E[k] += A[k];
  add(E.dis, A.disBy || {});
  for (const v in A.var) { const V = E.var[v] = E.var[v] || { runs: 0, eU: 0, uE: 0, r1: 0, e1: 0, u1: 0 }; V.runs += A.var[v].runs; V.eU += A.var[v].mineE_engU; V.uE += A.var[v].mineU_engE; V.r1 += A.var[v].runs1p; V.e1 += A.var[v].mineE_engU_1p; V.u1 += A.var[v].mineU_engE_1p; }
}
const f = (x, d = 3) => x.toFixed(d), pc = (x) => (100 * x).toFixed(1) + '%';
const outsOf = (tab, n) => Object.keys(tab).filter((k) => k[0] === String(n)).reduce((s, k) => s + tab[k], 0);
console.log('# (b) errors by outs: ROE (engine) / field_error (MLB), a team-game');
console.log('outs | MLB PA/TG | MLB field_error/TG | share | per 1000 PA | engine PA/TG | engine ROE/TG | share | per 1000 PA | engine advance-only/TG | engine pickoff errors/TG');
for (const n of [0, 1, 2]) {
  const mp = outsOf(M.pa, n) / M.team_games, mf = outsOf(M.field_error, n) / M.team_games, ep = outsOf(E.pa, n) / E.team_games, er = outsOf(E.roe, n) / E.team_games;
  console.log([n, f(mp, 2), f(mf, 4), pc(mf / M.fe_tg), f(1000 * mf / mp, 2), f(ep, 2), f(er, 4), pc(er / (E.roeN / E.team_games)), f(1000 * er / ep, 2), f(outsOf(E.adv, n) / E.team_games, 4), f(outsOf(E.poe, n) / E.team_games, 4)].join(' | '));
}
console.log(['all', f(M.pa_tg, 2), f(M.fe_tg, 4), '', f(1000 * M.fe_tg / M.pa_tg, 2), f(E.pa ? Object.values(E.pa).reduce((s, x) => s + x, 0) / E.team_games : 0, 2), f(E.roeN / E.team_games, 4), '', '', f(E.advN / E.team_games, 4), f(E.poeN / E.team_games, 4)].join(' | '));
console.log('\n# (b) by base state (occupied bases) within outs: per 1000 PA, MLB / engine, and team-game rates');
console.log('outs bases | MLB PA/TG | MLB fe/TG | MLB per 1000 PA | engine PA/TG | engine ROE/TG | engine per 1000 PA');
for (const k of Object.keys(M.pa).sort()) {
  const mp = M.pa[k] / M.team_games, mf = (M.field_error[k] || 0) / M.team_games, ep = (E.pa[k] || 0) / E.team_games, er = (E.roe[k] || 0) / E.team_games;
  console.log([k, f(mp, 3), f(mf, 4), f(1000 * mf / mp, 2), f(ep, 3), f(er, 4), ep ? f(1000 * er / ep, 2) : ''].join(' | '));
}
console.log('\n# MLB catcher_interf a team-game: ' + f(M.ci_tg, 4) + ' (' + M.ciN + ' in ' + M.games + ' games); extra innings: MLB games reaching the 10th ' + pc(M.extra_game_share) + ', extra half-innings ' + f(M.extra_halves_tg, 4) + ' a team-game; engine ' + pc(E.extraGames / E.games) + ', ' + f(E.extraHalves / E.team_games, 4));
console.log('\n# (c) the re-scoring against the engine\'s earned flags (9 seasons: ' + E.runs + ' runs)');
console.log('variant | runs | mine earned, engine unearned | mine unearned, engine earned | disagree % (all halves) | disagree % (one-pitcher halves)');
for (const v in E.var) { const V = E.var[v]; console.log([v, V.runs, V.eU, V.uE, f(100 * (V.eU + V.uE) / V.runs, 2), f(100 * (V.e1 + V.u1) / V.r1, 2)].join(' | ')); }
console.log('\ndisagreements of the primary, by kind (runs; a team-game):');
for (const k of Object.keys(E.dis).sort((a, b) => E.dis[b] - E.dis[a])) console.log('  ' + k + ': ' + E.dis[k] + ' (' + f(E.dis[k] / E.team_games, 4) + ')');
console.log('\n# (d) unearned runs per error');
const eT = (E.roeN + E.advN + E.poeN) / E.team_games, uT = E.unearned / E.team_games;
console.log('MLB (B-Ref 2024-26): unearned ' + f(BR.all.unearnedPerTG) + ' a team-game, errors ' + f(BR.all.errorsPerTG) + ', (R-ER)/E ' + f(BR.all.perError) + ' (team-season SD ' + f(BR.all.spread.sd) + ', p10-p90 ' + f(BR.all.spread.p10) + '-' + f(BR.all.spread.p90) + ')');
console.log('engine (candidate, 9 seasons): unearned ' + f(uT) + ' a team-game, errors ' + f(eT) + ' (ROE ' + f(E.roeN / E.team_games) + ', advance-only ' + f(E.advN / E.team_games) + ', pickoff ' + f(E.poeN / E.team_games) + '), unearned per error ' + f(uT / eT) + ', runs ' + f(E.runs / E.team_games));
console.log('engine earned share ' + f(1 - E.unearned / E.runs, 4) + '; MLB ' + f(1 - BR.all.unearnedPerTG / (BR[2024].runsPerTG * 0.5 + BR[2025].runsPerTG * 0.5 + 0 * BR[2026].runsPerTG), 4) + ' (approx)');
console.log('engine\'s own unearned runs by the re-scoring\'s source, a team-game and per error:');
for (const k of Object.keys(E.engWhy).sort((a, b) => E.engWhy[b] - E.engWhy[a])) console.log('  ' + k + ': ' + f(E.engWhy[k] / E.team_games, 4) + '  (' + f(E.engWhy[k] / E.team_games / eT, 3) + ' per error)');
console.log('the re-scoring\'s own unearned runs by source (primary), a team-game: total ' + f(Object.values(E.why).reduce((s, x) => s + x, 0) / E.team_games, 4));
for (const k of Object.keys(E.why).sort((a, b) => E.why[b] - E.why[a])) console.log('  ' + k + ': ' + f(E.why[k] / E.team_games, 4));
console.log('\n# (b) by outs and first base occupied (per 1000 PA; MLB field_error / engine ROE; team-game rates in brackets)');
for (const n of [0, 1, 2]) for (const on of [false, true]) {
  const sel = (tab) => Object.keys(tab).filter((k) => k[0] === String(n) && (k[2] === '1') === on).reduce((s, k) => s + tab[k], 0);
  const mp = sel(M.pa), mf = sel(M.field_error), ep = sel(E.pa), er = sel(E.roe);
  console.log('outs ' + n + ', first ' + (on ? 'occupied' : 'empty   ') + ': MLB ' + f(1000 * mf / mp, 2) + ' [' + f(mf / M.team_games, 4) + '], engine ' + f(1000 * er / ep, 2) + ' [' + f(er / E.team_games, 4) + ']');
}
const sel2 = (tab, on) => Object.keys(tab).filter((k) => (k[2] === '1') === on).reduce((s, k) => s + tab[k], 0);
console.log('first occupied, all outs: MLB ' + f(sel2(M.field_error, true) / M.team_games, 4) + ' a team-game (' + f(1000 * sel2(M.field_error, true) / sel2(M.pa, true), 2) + ' per 1000 PA); engine ' + f(sel2(E.roe, true) / E.team_games, 4) + ' (' + f(1000 * sel2(E.roe, true) / sel2(E.pa, true), 2) + ')');
console.log('first empty, all outs:    MLB ' + f(sel2(M.field_error, false) / M.team_games, 4) + ' a team-game (' + f(1000 * sel2(M.field_error, false) / sel2(M.pa, false), 2) + ' per 1000 PA); engine ' + f(sel2(E.roe, false) / E.team_games, 4) + ' (' + f(1000 * sel2(E.roe, false) / sel2(E.pa, false), 2) + ')');
