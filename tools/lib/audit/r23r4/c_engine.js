// R2.3r4 (b), (c), (d) on the engine: plays seeded regular seasons on the engine checked out in --root (the scratch worktree with
// tools/lib/audit/r23r3/candidate.patch applied) and reads every game's log (state.md 314; phase2-r23.md 6.3 item 1k).
// METHOD (written before any number):
//  (b) errors by outs and bases: each plate appearance is put in its state BEFORE it (outs 0/1/2 and the occupied bases, 8 states), tracked
//      from the log (a half starts empty, 0 out; the placed runner is put on second; a pa/steal/caught stealing/wild pitch etc. changes
//      them). Counts: plate appearances, ROE (res 'E', the engine's twin of Statcast's field_error), advance-only errors (pa.err) and
//      pickoff-throw errors (poe, in the state at the event), per team-game (2 x games) and per plate appearance.
//  (c) the 9.16(a) re-scoring: rescore.js on each half-inning's events; the engine's own flags are read only here, after it has run.
//      Agreement matrix of runs (mine earned/unearned x the engine's), the share that disagree, over all half-innings and over half-innings
//      with one pitcher (the reliever clause 9.16(i) isn't re-scored), for the primary and two variants (strict ROE, k3 as a passed ball).
//      Examples: the first disagreements of the primary, as a plain transcript of the half-inning.
//  (d) the engine's unearned runs per error: unearned a team-game / errors a team-game (errors = ROE + advance-only + pickoff-throw errors,
//      the engine's twin of B-Ref's E), by the engine's flags, with the sources by the re-scoring; the extra-inning share (games reaching
//      the 10th, extra half-innings a team-game, the placed runner's runs).
// Usage: node c_engine.js --root=SCRATCH_WORKTREE --seed=1 --seasons=3 --out=FILE   (season k of seed S: league seed S for k = 0, "S:k" after)
'use strict';
const fs = require('fs'), path = require('path');
const { rescore } = require('./rescore');
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const root = arg('root', path.resolve(__dirname, '../../../..')), seed = arg('seed', '1'), nSeasons = +arg('seasons', 3), out = arg('out', null);
const { loadCore } = require(path.join(root, 'tools/lib/load'));
const stKey = (bs, outs) => outs + ' ' + (bs.map((x, k) => (x ? k + 1 : '-')).join(''));
const VARIANTS = { primary: {}, strictROE: { strictROE: true }, k3AsPB: { k3AsPB: true }, lenient: { lenient: true } };

function newAcc() {
  return { games: 0, extraGames: 0, extraHalves: 0, halves: 0, pa: {}, roe: {}, adv: {}, poe: {}, runs: 0, unearned: 0, er: {},
    var: {}, examples: [], unearnedByWhy: {}, engUnearnedByMyWhy: {}, placedRuns: 0, sbHome: 0, errors: 0, roeN: 0, advN: 0, poeN: 0, pitcherChange: 0 };
}
for (const v of Object.keys(VARIANTS)) { /* filled below */ }
const accs = [];
for (let k = 0; k < nSeasons; k++) {
  const lseed = k === 0 ? String(seed) : seed + ':' + k;
  const B3 = loadCore();
  const L = B3.league.create(lseed), S = B3.season.create(L, { user: null });
  const A = newAcc(); A.seed = lseed;
  for (const v of Object.keys(VARIANTS)) A.var[v] = { runs: 0, mineE_engU: 0, mineU_engE: 0, both: 0, runs1p: 0, d1p: 0, mineE_engU_1p: 0, mineU_engE_1p: 0 };
  const sim = B3.game.sim;
  B3.game.sim = function (o) {
    const g = sim.apply(this, arguments);
    if (o.type !== 'regular') return g;
    A.games++;
    const log = g.log;
    let bs = [null, null, null], outs = 0, half = null, evs = [], pit = new Set(), maxInn = 0;
    const flush = () => {
      if (!evs.length) return;
      A.halves++;
      const one = pit.size <= 1; if (!one) A.pitcherChange++;
      // the engine's flags, read after the re-scoring
      const engRuns = [];
      evs.forEach((e, idx) => { for (const s of e.sc || []) engRuns.push({ i: idx, r: s.r, er: !!s.er }); });
      for (const vn of Object.keys(VARIANTS)) {
        const mine = rescore(evs, VARIANTS[vn]);
        const V = A.var[vn];
        if (mine.length !== engRuns.length) { V.countMismatch = (V.countMismatch || 0) + 1; continue; }
        mine.forEach((m, n) => {
          const en = engRuns[n]; V.runs++; if (one) V.runs1p++;
          const dis = m.earned !== en.er;
          if (dis) { V.d1p += one ? 1 : 0; if (m.earned) { V.mineE_engU++; if (one) V.mineE_engU_1p++; } else { V.mineU_engE++; if (one) V.mineU_engE_1p++; } }
          if (vn === 'primary') {
            if (!en.er) A.engUnearnedByMyWhy[m.earned ? 'mine earned' : m.why] = (A.engUnearnedByMyWhy[m.earned ? 'mine earned' : m.why] || 0) + 1;
            if (!m.earned) A.unearnedByWhy[m.why] = (A.unearnedByWhy[m.why] || 0) + 1;
            if (dis) {
              const play = evs[m.i];
              const halfErr = evs.some((x) => x.res === 'E' || x.err || x.e === 'pb' || x.e === 'poe' || x.e === 'placed');
              const k = m.earned ? (!halfErr ? 'mine earned, engine unearned: no error or placed runner in the half' : play.res === 'E' ? 'mine earned, engine unearned: scored on a ROE play' : 'mine earned, engine unearned: other (an error in the half)') : 'mine unearned (' + m.why + '), engine earned';
              A.disBy = A.disBy || {}; A.disBy[k] = (A.disBy[k] || 0) + 1;
            }
            if (dis && A.examples.length < 8 && one) A.examples.push({ game: A.games, inning: evs[0].i, half: evs[0].h, mine: m, engine: en,
              story: evs.map((e) => e.e === 'pa' ? e.res + (e.err ? '+err(' + e.err.bases + ')' : '') + ' ' + e.b + ' o' + e.o + ' ' + JSON.stringify(e.bs.map((x) => x ? x.slice(1) : '-')) + (e.sc.length ? ' sc:' + e.sc.map((s) => s.r.slice(1) + (s.er ? 'E' : 'u')).join(',') : '')
                : e.e + ' ' + (e.r || '') + (e.sc && e.sc.length ? ' sc:' + e.sc.map((s) => s.r.slice(1) + (s.er ? 'E' : 'u')).join(',') : '')) });
          }
        });
      }
      for (const e of evs) for (const s of e.sc || []) { A.runs++; if (!s.er) A.unearned++; }
      evs = []; pit = new Set();
    };
    for (let i = 0; i < log.length; i++) {
      const e = log[i];
      if (e.e === 'pitch' || e.e === 'sub' || e.e === 'half' || e.e === 'end') { if (e.e === 'half') flush(); continue; }
      const key = e.i + '.' + e.h;
      if (key !== half) { flush(); half = key; bs = [null, null, null]; outs = 0; if (e.i >= 10) { A.extraHalves++; } }
      if (e.i > maxInn) maxInn = e.i;
      evs.push(e); if (e.p) pit.add(e.p);
      if (e.e === 'placed') { bs[e.base - 1] = e.r; A.placedRuns += 0; continue; }
      if (e.e === 'sb') { if (e.from < 3) bs[e.from] = e.r; else A.sbHome++; bs[e.from - 1] = null; continue; }
      if (e.e === 'cs') { bs[e.from - 1] = null; outs = e.o; continue; }
      if (e.e === 'wp' || e.e === 'pb' || e.e === 'bk') { bs = e.to.slice(); continue; }
      if (e.e === 'poe') { const k = stKey(bs, outs); A.poe[k] = (A.poe[k] || 0) + 1; A.poeN++; bs = e.to.slice(); continue; }
      if (e.e === 'pa') {
        const k = stKey(bs, outs);
        A.pa[k] = (A.pa[k] || 0) + 1;
        if (e.res === 'E') { A.roe[k] = (A.roe[k] || 0) + 1; A.roeN++; }
        if (e.err) { A.adv[k] = (A.adv[k] || 0) + 1; A.advN++; }
        bs = e.bs.slice(); outs = e.o;
      }
    }
    flush();
    if (maxInn >= 10) A.extraGames++;
    return g;
  };
  const t0 = Date.now();
  B3.season.sim(L, S);
  A.ms = Date.now() - t0; A.team_games = 2 * A.games; A.errors = A.roeN + A.advN + A.poeN;
  accs.push(A);
  console.log('seed ' + lseed + ': ' + A.games + ' games, runs ' + (A.runs / A.team_games).toFixed(3) + ', unearned ' + (A.unearned / A.team_games).toFixed(3) + ', errors ' + (A.errors / A.team_games).toFixed(3) +
    ', primary disagree ' + (A.var.primary.mineE_engU + A.var.primary.mineU_engE) + ' of ' + A.var.primary.runs + ' (' + Math.round(A.ms / 1000) + ' s)');
}
if (out) { fs.mkdirSync(path.dirname(out), { recursive: true }); fs.writeFileSync(out, JSON.stringify({ seed, seasons: accs }, null, 1) + '\n'); }
