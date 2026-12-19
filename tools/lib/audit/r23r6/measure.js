// R2.3r6 (state.md 337; phase2-r23.md 6.3 item 1p): r5's measure.js with the answer key v2 (tools/lib/audit/r23r6/rescore2.js,
// a team-level count, walk-offs passed in) compared run by run with the engine's TEAM-LEVEL flags (te, the gate per fix (h))
// and, beside it, with the pitchers' flags (er; differs by 9.16(i)'s reliever clause); the earned share both ways; catcher's
// interference (pa.res 'CI') and steal-throw errors ('sbe') counted, total errors = ROE + advance-only + pickoff + CI + steal
// throw; SB, CS and SB %; unearned runs by source with CI and sbe added. When the engine has no te flag (the before's head),
// the team-level reads fall back to er.
// --- r5's header:
// R2.3r5 (state.md 321; phase2-r23.md 6.3 item 1m): r3's measure.js (below, unchanged) plus the answer key: every half-inning's
// events go through r4's re-scorer (tools/lib/audit/r23r4/rescore.js, primary variant) and its earned flags are compared with
// the engine's, run by run in log order, as r4's c_engine.js does. Disagreements are counted by kind (oracle_*), with the
// half's features (an 'adv' event, a walk-off, more than one pitcher, a runner outside R the oracle flags earned) and the
// first examples as transcripts. Unearned runs by the re-scorer's sources are given too (unearned_by_rescore_tg).
// --- r3's header:
// R2.3r3, the pre-set rule's measures on seeded seasons (phase2-r23.md 6.3 item 1j; state.md 304). Built on r2's measure.js:
// plays the regular season of each seed in the sandbox (loadCore, the same league and season seasontest.js plays) and reads
// every game's log:
// - ROE (pa.res 'E'), advance-only errors (pa.err, r2), pickoff-throw errors (e 'poe'), total errors = the three;
// - wild pitches ('wp'), passed balls ('pb'), balks ('bk'), dropped third strikes the batter reached on (pa.k3);
// - runs, earned runs, the earned share, unearned runs by source (ROE, advance-only, PB, POE, the placed runner, other),
//   HR, and runs scored on the between-pitch events;
// - WP + PB by base-out state (bases occupied before) and by the pitch's location cell (r1's grid), and how far runners move.
// Usage: node tools/lib/audit/r23r3/measure.js [--seeds=1,2,3] [--out=FILE]   (B3_TWEAK applies, as in every tool)
'use strict';
const fs = require('fs');
const { loadCore } = require('../../load');
const { rescore } = require('./rescore2');

function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }
const seeds = arg('seeds', '1,2,3').split(',');
const out = arg('out', null);
const HIT = { '1B': 1, '2B': 1, '3B': 1, HR: 1 };
const BETWEEN = { wp: 1, pb: 1, bk: 1, poe: 1, sbe: 1 };
const DEPTH = (z) => { const d = z - 1.7208; return d < -1.5 ? '<-1.5' : d < -1 ? '-1.5..-1' : d < -0.5 ? '-1..-0.5' : d < 0 ? '-0.5..0' : '>=0'; };
const WIDE = (x) => { const w = Math.abs(x) - 0.83; return w < 0 ? 'over' : w < 0.5 ? '0-0.5' : w < 1 ? '0.5-1' : w < 1.5 ? '1-1.5' : '>=1.5'; };
const res = { seeds: seeds, tweak: process.env.B3_TWEAK || null, seasons: [] };
const teOf = (s) => (s.te === undefined ? s.er : s.te);
for (const seed of seeds) {
  const B3 = loadCore();
  const L = B3.league.create(seed), S = B3.season.create(L, { user: null });
  const t = { games: 0, roe: 0, advHit: 0, advRelay: 0, runs: 0, er: 0, te: 0, hr: 0, byPos: {}, wp: 0, pb: 0, bk: 0, poe: 0, sbe: 0, k3: 0, ci: 0, sb: 0, cs: 0,
    pDis: 0, pKinds: {},
    betweenRuns: 0, moved: 0, unearned: {}, byState: {}, byCell: {}, steps: {}, stepsAll: 0,
    oRuns: 0, oDis: 0, oMineE: 0, oMineU: 0, oKinds: {}, oEx: [], oCount: 0, oWhy: {}, oAbsentE: 0, onePitRuns: 0, onePitDis: 0, oStrictRuns: 0, oStrictE: 0, oPrimE: 0 };
  const line = (e) => e.e === 'pa' ? e.res + (e.k3 ? '(k3)' : '') + (e.err ? '+err' + e.err.bases : '') + ' ' + e.b + ' (out ' + e.o + ') bases ' + e.bs.map((x) => x ? x.slice(1) : '-').join(',') + (e.sc.length ? '  RUNS ' + e.sc.map((s) => s.r.slice(1) + ' [' + s.p.slice(1) + ']' + (s.er ? ' earned' : ' unearned')).join(', ') : '')
    : e.e + ' ' + (e.r || '') + (e.sc && e.sc.length ? '  RUNS ' + e.sc.map((s) => s.r.slice(1) + (s.er ? ' earned' : ' unearned')).join(', ') : '');
  const oracle = (evs, gameNo, walkoff) => {
    if (!evs.length) return;
    const mine = rescore(evs, { walkoff: walkoff }), eng = [];
    for (const v of rescore(evs, { walkoff: walkoff, primaryROE: true })) { t.oStrictRuns++; if (v.earned) t.oStrictE++; } // r4's primary reading, for comparison
    for (const v of mine) if (v.earned) t.oPrimE++;
    evs.forEach((e, idx) => (e.sc || []).forEach((s) => eng.push({ i: idx, r: s.r, er: !!teOf(s), pe: !!s.er })));
    if (mine.length !== eng.length) { t.oCount++; return; }
    const pits = new Set(evs.map((e) => e.p).filter((x) => x)), one = pits.size <= 1;
    // a runner outside R when the run scores: the runner's last time on (a plate appearance or the placed runner) before the run was an error or placed
    const outsideAt = (r, i) => { for (let j = i; j >= 0; j--) { const e = evs[j]; if (e.e === 'placed' && e.r === r) return true; if (e.e === 'pa' && e.b === r) return e.res === 'E' && j < i ? true : e.res === 'E'; } return false; };
    const absent = { has: (r, i) => outsideAt(r, i) };
    const hasAdv = evs.some((e) => e.e === 'adv'), last = evs[evs.length - 1];
    mine.forEach((m, n) => {
      if (m.earned !== eng[n].pe) { t.pDis++; const kp = (m.earned ? 'key earned, pitchers unearned' : 'key unearned, pitchers earned') + (!one ? ': more than one pitcher' : ''); t.pKinds[kp] = (t.pKinds[kp] || 0) + 1; }
      t.oRuns++; if (one) t.onePitRuns++;
      if (!m.earned) t.oWhy[m.why] = (t.oWhy[m.why] || 0) + 1;
      if (m.earned && absent.has(m.r, m.i)) t.oAbsentE++;
      if (m.earned === eng[n].er) return;
      t.oDis++; if (one) t.onePitDis++;
      if (m.earned) t.oMineE++; else t.oMineU++;
      const kind = (m.earned ? 'key earned, engine (team) unearned' : 'key unearned (' + m.why + '), engine (team) earned') +
        (m.earned && absent.has(m.r, m.i) ? ': a runner outside R' : walkoff && m.i === evs.length - 1 ? ': the walk-off play' : hasAdv ? ': an adv event in the half' : !one ? ': more than one pitcher' : '');
      t.oKinds[kind] = (t.oKinds[kind] || 0) + 1;
      if (t.oEx.filter((x) => x.kind === kind).length < 3) t.oEx.push({ kind, game: gameNo, inning: evs[0].i, half: evs[0].h, scorer: m.r, story: evs.map(line) });
    });
  };
  const sim = B3.game.sim;
  B3.game.sim = function (o) {
    const g = sim.apply(this, arguments);
    if (o.type !== 'regular') return g;
    t.games++;
    // who reached how: an unearned run's source is the reason its runner's run lost its earned mark
    const how = {};
    let lastPitch = null, bases = [null, null, null], outs = 0, half = null;
    { let h = null, evs = []; const L = g.log;
      for (let j = 0; j < L.length; j++) { const e = L[j]; if (e.e === 'pitch' || e.e === 'sub' || e.e === 'end') continue;
        if (e.e === 'half') { oracle(evs, t.games, !!(L[j + 1] && L[j + 1].e === 'end' && L[j + 1].reason === 'walkoff')); evs = []; h = null; continue; }
        const k = e.i + '.' + e.h; if (k !== h) { oracle(evs, t.games, false); evs = []; h = k; } evs.push(e); }
      oracle(evs, t.games, false); }
    const occ = () => bases.map((x, k) => (x ? k + 1 : '-')).join('') + ' ' + outs;
    for (let i = 0; i < g.log.length; i++) {
      const e = g.log[i];
      if (e.i + '.' + e.h !== half) { half = e.i + '.' + e.h; bases = [null, null, null]; outs = 0; }
      if (e.e === 'pitch') {
        lastPitch = e;
        const nx = g.log[i + 1];
        // a step: a ball or strike with runners on that doesn't end the plate appearance (where a WP / PB can happen)
        if ((e.r === 'B' || e.r === 'C' || e.r === 'S') && bases.some((x) => x) && !(nx && nx.e === 'pa')) {
          const c = DEPTH(e.z) + ' | ' + WIDE(e.x); t.steps[c] = (t.steps[c] || 0) + 1; t.stepsAll++;
        }
        continue;
      }
      if (e.e === 'placed') { how[e.r] = 'placed'; bases[e.base - 1] = e.r; continue; }
      if (e.e === 'sb') { t.sb++; if (e.from < 3) bases[e.from] = e.r; bases[e.from - 1] = null; continue; }
      if (e.e === 'cs') { t.cs++; bases[e.from - 1] = null; outs = e.o; continue; }
      if (e.e === 'adv') { bases[e.to - 1] = bases[e.from - 1]; bases[e.from - 1] = null; continue; }
      if (BETWEEN[e.e]) {
        t[e.e]++;
        if (e.e === 'poe') t.byPos.P = (t.byPos.P || 0) + 1;
        if (e.e === 'sbe') t.byPos.C = (t.byPos.C || 0) + 1;
        t.moved += (e.bs || []).filter((x) => x).length;
        if (e.e === 'wp' || e.e === 'pb') {
          const k = occ();
          t.byState[k] = (t.byState[k] || 0) + 1;
          if (lastPitch) { const c = DEPTH(lastPitch.z) + ' | ' + WIDE(lastPitch.x); t.byCell[c] = (t.byCell[c] || 0) + 1; }
        }
        for (const s of e.sc || []) {
          t.runs++; t.betweenRuns++;
          if (teOf(s)) t.te++;
          if (s.er) t.er++; else { const k = e.e === 'pb' ? 'PB' : e.e === 'poe' ? 'POE' : e.e === 'sbe' ? 'SBE' : how[s.r] || 'other'; t.unearned[k] = (t.unearned[k] || 0) + 1; }
        }
        bases = e.to.slice();
        continue;
      }
      if (e.e !== 'pa') continue;
      bases = e.bs.slice(); outs = e.o;
      if (e.res === 'E') { t.roe++; t.byPos[e.fl] = (t.byPos[e.fl] || 0) + 1; how[e.b] = 'ROE'; }
      else if (e.res === 'CI') { t.ci++; t.byPos.C = (t.byPos.C || 0) + 1; how[e.b] = 'CI'; } else delete how[e.b];
      if (e.k3) t.k3++;
      if (e.res === 'HR') t.hr++;
      if (e.err) {
        if (HIT[e.res]) t.advHit++; else t.advRelay++;
        t.byPos[e.err.pos] = (t.byPos[e.err.pos] || 0) + 1;
      }
      for (const s of e.sc) {
        t.runs++;
        if (teOf(s)) t.te++;
        if (s.er) t.er++;
        else { const k = how[s.r] || (e.err ? 'adv' : 'other'); t.unearned[k] = (t.unearned[k] || 0) + 1; }
      }
    }
    return g;
  };
  B3.season.sim(L, S);
  const tg = 2 * t.games;
  const per = (x) => +(x / tg).toFixed(4);
  const adv = t.advHit + t.advRelay;
  const perObj = (o) => { const r = {}; for (const k of Object.keys(o).sort()) r[k] = per(o[k]); return r; };
  const errs = t.roe + adv + t.poe + t.ci + t.sbe;
  const r = { seed: seed, games: t.games, team_games: tg, roe_tg: per(t.roe), adv_tg: per(adv), adv_hit_tg: per(t.advHit),
    adv_relay_tg: per(t.advRelay), poe_tg: per(t.poe), ci_tg: per(t.ci), sbe_tg: per(t.sbe), errors_tg: per(errs),
    errors_r5def_tg: per(t.roe + adv + t.poe), sb_tg: per(t.sb), cs_tg: per(t.cs), sb_pct: +(t.sb / (t.sb + t.cs)).toFixed(4),
    sbe_per_sb: t.sb ? +(t.sbe / t.sb).toFixed(4) : null,
    earned_share_team: +(t.te / t.runs).toFixed(4), earned_share_pitchers: +(t.er / t.runs).toFixed(4),
    counts: { runs: t.runs, earned_team: t.te, earned_pitchers: t.er, ci: t.ci, sbe: t.sbe, roe: t.roe, adv: adv, poe: t.poe, sb: t.sb, cs: t.cs }, earned_share_team_exact: t.te / t.runs,
    wp_tg: per(t.wp), pb_tg: per(t.pb), wppb_tg: per(t.wp + t.pb), bk_tg: per(t.bk), bkpoe_tg: per(t.bk + t.poe), k3_tg: per(t.k3),
    runs_tg: per(t.runs), hr_tg: per(t.hr), earned_share: +(t.er / t.runs).toFixed(4), unearned_tg: per(t.runs - t.te), unearned_pitchers_tg: per(t.runs - t.er),
    unearned_by_source_tg: perObj(t.unearned), between_runs_tg: per(t.betweenRuns),
    runners_moved_per_event: (t.wp + t.pb + t.bk + t.poe) ? +(t.moved / (t.wp + t.pb + t.bk + t.poe)).toFixed(3) : null,
    errors_by_pos_tg: perObj(t.byPos),
    oracle: { runs: t.oRuns, disagree: t.oDis, disagree_pct: +(100 * t.oDis / t.oRuns).toFixed(3), key_earned_engine_unearned: t.oMineE, key_unearned_engine_earned: t.oMineU,
      one_pitcher_runs: t.onePitRuns, one_pitcher_disagree_pct: +(100 * t.onePitDis / t.onePitRuns).toFixed(3), count_mismatch_halves: t.oCount,
      key_earned_runner_outside_R: t.oAbsentE, key_earned_share: +(t.oPrimE / t.oRuns).toFixed(4),
      key_primaryROE_earned_share: +(t.oStrictE / t.oStrictRuns).toFixed(4), by_kind: t.oKinds, examples: t.oEx,
      pitchers: { disagree: t.pDis, disagree_pct: +(100 * t.pDis / t.oRuns).toFixed(3), by_kind: t.pKinds } },
    unearned_by_rescore_tg: perObj(t.oWhy), unearned_per_error: +((t.runs - t.te) / errs).toFixed(4), wppb_by_bases_tg: perObj(t.byState), wppb_by_cell_tg: perObj(t.byCell), steps_by_cell_tg: perObj(t.steps), steps_tg: per(t.stepsAll) };
  res.seasons.push(r);
  console.log('seed ' + seed + ': WP ' + r.wp_tg + ', PB ' + r.pb_tg + ', BK ' + r.bk_tg + ', POE ' + r.poe_tg + ', K3 ' + r.k3_tg +
    ', ROE ' + r.roe_tg + ', adv ' + r.adv_tg + ', CI ' + r.ci_tg + ', SBE ' + r.sbe_tg + ', errors ' + r.errors_tg + ', runs ' + r.runs_tg + ', HR ' + r.hr_tg +
    ', earned (team) ' + r.earned_share_team + ' (pitchers ' + r.earned_share_pitchers + '), SB ' + r.sb_tg + ' CS ' + r.cs_tg + ' SB% ' + r.sb_pct +
    ', key v2 vs team ' + r.oracle.disagree + ' of ' + r.oracle.runs + ' (' + r.oracle.disagree_pct + ' %), vs pitchers ' + r.oracle.pitchers.disagree_pct + ' %');
}
if (out) {
  fs.mkdirSync(require('path').dirname(out), { recursive: true });
  fs.writeFileSync(out, JSON.stringify(res, null, 1) + '\n');
}
