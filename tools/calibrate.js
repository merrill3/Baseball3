// Calibration (M1 step 1.4): the target table (DESIGN.md section 7, with the extra engine targets), the
// equal-value check, defense and running at their key spots, the tendencies and the pitch shape.
// Usage: node tools/calibrate.js [--part=targets,value,defense,styles,shape,synergy] [--games=3000] [--samples=1500]
//                                [--seed=1] [--jobs=N] [--only=contact,arm,...] [--tweak=file.js] [--json=file]
//                                [--synlevels=30,70]
//
//   targets  plays --games seeded regular-season games between generated teams (B3.players, the league's own
//            players, from Session 27; --teams=rated for the rated test teams of Sessions 4-26, tools/lib/testteams.js)
//            and prints each league-wide target with its band
//   value    the equal-value check: +10 points at 40, 60 and 80 for each rating (everyone else at 60),
//            for a whole lineup or staff, in runs per team-game. Target: about TARGET runs, within +-20%. Mastery (every
//            pitch's) gets a second line per the league's spread (their runs x the league's Arsenal sd / 12.2; Session 35).
//   defense  defense and running at their key spots (DESIGN.md section 10, the value rule), for one player:
//            a point, TARGET / 9 (half for Arm and Baserunning), and less at other spots
//   styles   the tendencies against Balanced: Aggressiveness at Discipline 30, 50, 70 (Aim's rows went with Aim in R2.0b).
//            Target: within about +-0.1 runs at 50, and paying off the owner's way
//   shape    a ground-ball and a fly-ball shape on every pitch: about 0 (owner's choice: value-neutral)
//   synergy  the rating pairs (Session 26, M2 step 2.1a; DESIGN.md section 10, "Synergy between rating pairs"): for
//            each pair, both ratings at each --synlevels level against each alone, for a whole lineup or staff
//            (Speed with Baserunning: the away lineup, running and fielding together). The pair's payoff is
//            together minus the two alone (runs per team-game, and in points of one rating: runs / (TARGET / 10)).
//            From R2.0b the pair synergies are retired (owner's choice, spec 6.2): this measures the physics alone.
//   speed    (not in the default parts) times a season's 2,430 games in this one process, alone
//            (the rated test teams; DESIGN.md's budget is about 10 s, the owner accepted about 13 s)
//   fit      (not in the default parts) measures each rating's run value from 20 to 99 and fits its step
//            table (B3.tune.RATE.steps) so that +10 points are worth TARGET runs everywhere (defense and
//            running: TARGET / 9 for one player at the key spot). Prints the tables for tune.js;
//            --fitout=file.js also writes them as a --tweak module, to check them before pasting.
//
// value, defense, styles and shape use tools/lib/value.js: --samples games of plate appearances between
// average teams, each replayed under every condition with the same random numbers. Work is spread over
// --jobs processes (default: the number of CPUs). --tweak=file.js loads a module function(B3) that changes
// B3.tune first, in every process (for experiments). It prints the report; it checks nothing (exit 0).
'use strict';
const os = require('os');
const path = require('path');
const { fork } = require('child_process');

// Runs per team-game for +10 points for a whole lineup or staff: 0.45 within +-20%, 0.36-0.54 (owner's choice, Session 35,
// step 2.1f; was 0.3, Claude's default from Session 4). Defense and running follow it (owner's choice): a key-spot point is
// TARGET / 9 (0.050), Arm and Baserunning half that (0.025).
const TARGET = 0.45;
const BAND = 0.2;   // +-20%
const POINT = TARGET / 9; // one player's key-spot point (defense and running)
const RATING_SD = 12.2;   // the ratings' standard spread in generation (DESIGN.md section 10)
// R2.0b, the key reset: Barrel (Contact and Timing), Vision (Recognition), Mastery (a pitch's grade); Deception and Aim retired.
const HIT = require('./lib/load').loadCore().ratings.HIT; // R2.2s: the one hitting list (B3.ratings.HIT)
const PIT = ['velocity', 'command', 'mastery'];
// The average rating (B3.ratings.AVG): 50 from R2.0a, the 50 anchor (60 before, with every level here 10 higher; the history
// notes in this file quote the old levels).
const AVG = 50;
const LEVELS = [30, 40, 50, 60, 70, 80];

function args() {
  const a = process.argv.slice(2);
  const opt = (k, d) => { const x = a.find((s) => s.startsWith('--' + k + '=')); return x ? x.slice(k.length + 3) : d; };
  return {
    parts: opt('part', 'targets,value,defense,styles,shape,synergy').split(','),
    synlevels: opt('synlevels', '30,70').split(',').map(Number),
    games: parseInt(opt('games', '3000'), 10),
    samples: parseInt(opt('samples', '1500'), 10),
    seed: opt('seed', '1'),
    jobs: parseInt(opt('jobs', String(os.cpus().length)), 10),
    only: opt('only', null),
    tweak: opt('tweak', null) ? path.resolve(opt('tweak')) : null,
    fitout: opt('fitout', null),
    json: opt('json', null),
    teams: opt('teams', 'gen') // Session 27: the targets' teams, generated (B3.players) or rated (the test teams)
  };
}

// ---- Conditions (plain data, sent to the workers) ----
// { k: rating, L: level, kind: 'hitter' | 'pitcher', pos: lineup position or null (every player),
//   away: true to change only the away team, tend: [name, value], shape: number, mastery: true (every pitch's Mastery) }
function setFrom(c) {
  if (!c) return null;
  return (p, kind, pos) => {
    if (c.kind && kind !== c.kind) return;
    if (c.pos && pos !== c.pos) return;
    if (c.away && !p.id.startsWith('AWY')) return;
    if (c.mastery) for (const t in p.arsenal) p.arsenal[t].mastery = c.L;
    else if (c.k) p.ratings[c.k] = c.L;
    if (c.at) {
      for (const k in c.at) {
        if (k === 'mastery') { for (const t in p.arsenal) p.arsenal[t].mastery = c.at[k]; }
        else if (k === 'putAway') { if (p.arsenal) p.arsenal[putAwayOf(p)].mastery = c.at[k]; } // his put-away pitch alone (Session 26)
        else p.ratings[k] = c.at[k];
      }
    }
    if (c.tend) p.tendencies[c.tend[0]] = c.tend[1];
    if (c.shape !== undefined) for (const t in p.arsenal) p.arsenal[t].shape = c.shape;
    // Session 29 (tools/overall.js): a pitcher's whole arsenal swapped in ({ pitches, arsenal }), or a whole generated
    // player's ratings, tendencies and arsenal (a pitcher keeps the slot's Stamina: the replays keep each pitcher's pitch
    // count, so Stamina's worth isn't measured here).
    if (c.arsenal) { p.pitches = c.arsenal.pitches.slice(); p.arsenal = JSON.parse(JSON.stringify(c.arsenal.arsenal)); }
    if (c.player) {
      const q = c.player;
      if (kind === 'hitter') {
        p.ratings = Object.assign({}, q.ratings);
        if (pos !== 'C') delete p.ratings.framing;
      } else {
        p.ratings = Object.assign({}, q.ratings, { stamina: p.ratings.stamina });
        p.pitches = q.pitches.slice();
        p.arsenal = JSON.parse(JSON.stringify(q.arsenal));
      }
      p.tendencies = Object.assign({}, q.tendencies);
    }
  };
}

// The put-away pitch of a player as he is now (B3.ratings.putAway: his best Mastery, a tie to the type that misses most).
let coreForPutAway = null;
function putAwayOf(p) {
  if (!coreForPutAway) coreForPutAway = require('./lib/load').loadCore();
  const g = {};
  for (const t of p.pitches) g[t] = p.arsenal[t].mastery;
  return coreForPutAway.ratings.putAway(p.pitches, g);
}

// The rating pairs (Session 26): [first, second, kind]. Speed with Baserunning is read as one away lineup's running and fielding.
// R2.0b: the pair synergies are retired (owner's choice, spec 6.2), so --part=synergy measures what the physics alone gives a pair.
const PAIRS = [
  ['barrel', 'rawPower', 'hitter'],
  ['vision', 'discipline', 'hitter'],
  ['velocity', 'putAway', 'pitcher'],
  ['speed', 'baserunning', 'hitter'],
  ['velocity', 'command', 'pitcher'] // Session 34 (step 2.1e item 4)
];
function pairCond(pr, at) {
  const c = { kind: pr[2], at: at };
  if (pr[0] === 'speed') c.away = true;
  return c;
}

// ---- Workers ----
function worker() {
  const { loadCore } = require('./lib/load');
  const V = require('./lib/value');
  const B3 = loadCore();
  const tweak = process.argv[3];
  if (tweak && tweak !== '-') require(tweak)(B3);
  let s = null;
  process.on('message', (m) => {
    if (m.done) process.exit(0);
    if (m.targets) { process.send({ id: m.id, out: targets(B3, m.from, m.to, m.seed, m.teams) }); return; }
    if (!s) s = V.sample(B3, m.samples, m.seed);
    const r = V.measure(B3, s, setFrom(m.cond), { keep: true });
    process.send({ id: m.id, out: { vals: Array.from(r.vals), hs: s.snaps.map((x) => x.h), pa: s.paPerTeamGame, counts: r.counts } });
  });
  process.send({ ready: true });
}

function pool(jobs, n, tweak, onDone) {
  const res = {};
  if (!jobs.length) { onDone(res); return; }
  let next = 0, active = 0;
  for (let w = 0; w < Math.min(n, jobs.length); w++) {
    const c = fork(__filename, ['--worker', tweak || '-']);
    active++;
    const give = () => { if (next < jobs.length) c.send(jobs[next++]); else c.send({ done: true }); };
    c.on('message', (m) => { if (m.ready) return give(); res[m.id] = m.out; give(); });
    c.on('exit', () => { if (--active === 0) onDone(res); });
  }
}

// ---- Targets: league-wide rates from rated teams ----
function targets(B3, from, to, seed, kind) {
  const { ratedPair, generatedPair } = require('./lib/testteams');
  const c = { games: 0, runs: 0, pa: 0, ab: 0, h: 0, tb: 0, bb: 0, hbp: 0, k: 0, sf: 0, d2: 0, d3: 0, hr: 0, e: 0, pitches: 0,
    out: 0, swOut: 0, sw: 0, whiff: 0, sb: 0, cs: 0, spOuts: 0, spPitches: 0, starts: 0, ms: 0,
    plat: { opp: [0, 0, 0, 0], same: [0, 0, 0, 0] } }; // [pa, ab, h + bb, tb] by matchup
  const t0 = Date.now();
  for (let n = from; n < to; n++) {
    const trng = B3.rng.create('teams:' + seed + ':' + n);
    const teams = kind === 'rated' ? ratedPair(trng) : generatedPair(B3, trng);
    const g = B3.game.sim(Object.assign(teams, { type: 'regular', rng: B3.rng.create(seed + ':' + n) }));
    c.games++;
    c.runs += g.score[0] + g.score[1];
    const starter = [g.teams[0].used[0], g.teams[1].used[0]];
    for (const e of g.log) {
      if (e.e === 'pitch') {
        c.pitches++;
        if (e.p === starter[1 - e.h]) c.spPitches++;
        const zone = B3.data.inZone(e.x, e.z);
        const swung = e.r === 'S' || e.r === 'F' || e.r === 'X';
        if (!zone) { c.out++; if (swung) c.swOut++; }
        if (swung) { c.sw++; if (e.r === 'S') c.whiff++; }
        continue;
      }
      if (e.e === 'sb') { c.sb++; continue; }
      if (e.e === 'cs') { c.cs++; if (e.p === starter[1 - e.h]) c.spOuts++; continue; }
      if (e.e !== 'pa') continue;
      if (e.p === starter[1 - e.h]) c.spOuts += e.out;
      c.pa++;
      const bt = g.teams[e.h], pt = g.teams[1 - e.h];
      const bats = bt.inp[e.b].bats, throws = pt.inp[e.p].throws;
      const side = bats === 'S' || bats !== throws ? 'opp' : 'same';
      const pl = c.plat[side];
      pl[0]++;
      if (e.res === 'E') c.e++;
      if (e.res === 'BB') { c.bb++; pl[2]++; continue; }
      if (e.res === 'HBP') { c.hbp++; pl[2]++; continue; } // Session 37
      if (e.res === 'SF') { c.sf++; continue; }
      c.ab++; pl[1]++;
      if (e.res === 'K') { c.k++; continue; }
      const hit = { '1B': 1, '2B': 2, '3B': 3, HR: 4 }[e.res];
      if (hit) { c.h++; c.tb += hit; pl[2]++; pl[3] += hit; }
      if (e.res === '2B') c.d2++;
      if (e.res === '3B') c.d3++;
      if (e.res === 'HR') c.hr++;
    }
    c.starts += 2;
  }
  c.ms = Date.now() - t0;
  return c;
}

function merge(list) {
  const out = JSON.parse(JSON.stringify(list[0]));
  for (const c of list.slice(1)) {
    for (const k in c) {
      if (k === 'plat') { for (const s of ['opp', 'same']) for (let i = 0; i < 4; i++) out.plat[s][i] += c.plat[s][i]; }
      else out[k] += c[k];
    }
  }
  return out;
}

function targetReport(c) {
  const tg = c.games * 2;
  const att = c.sb + c.cs;
  // Session 21 (step 1.5 task 6): the new league baseline (DESIGN.md section 7, the owner's choice of Session 8: in between real
  // 2024-2026 MLB and the older targets). From Session 37 (step 2.1h item 1, owner's choice C-b: hit batters) OBP counts them and
  // is judged against the band itself, .318-.325 (Session 21 compared it without them against .310-.317), and hit batters get a
  // row of their own around MLB's 1.05-1.15% of plate appearances in 2024-2026 (Baseball-Reference; Claude's default). The rows the owner kept and asked to re-check
  // against real 2024-2026 (chase, whiffs, pitches per PA, starters' workloads, errors) now carry bands around the real numbers
  // in tools/lib/real.js (Claude's default): contact 74.7-74.9% of swings, 3.87-3.88 pitches per PA, 5.0-5.2 innings and 83-85
  // pitches a start, 0.50-0.53 errors a team-game; chase 28.5% (Statcast 2024, the zone padded by the ball).
  // Session 64 (owner's choice: MLB 2022-2026's run level, reversing Session 22's livelier ball; the bands Claude's default, from
  // tools/lib/realera.js): runs 4.35-4.55 [MLB's five seasons 4.28-4.62, mean 4.44], AVG, OBP, SLG and home runs the five seasons'
  // range. These games are between generated teams' active players; the league as played (tools/eraspread.js) is the target.
  const rows = [
    ['Runs per team-game', c.runs / tg, 4.35, 4.55, 2],
    ['League AVG', c.h / c.ab, 0.243, 0.248, 3],
    ['League OBP', (c.h + c.bb + c.hbp) / (c.ab + c.bb + c.hbp + c.sf), 0.312, 0.32, 3],
    ['League SLG', c.tb / c.ab, 0.395, 0.414, 3],
    ['Home runs per team-game', c.hr / tg, 1.07, 1.21, 2],
    ['Strikeout rate %', 100 * c.k / c.pa, 21.5, 23, 1],
    ['Walks % of PA', 100 * c.bb / c.pa, 8, 9, 1],
    ['Hit batters % of PA', 100 * c.hbp / c.pa, 1.0, 1.2, 2],
    ['Doubles per team-game', c.d2 / tg, 1.5, 1.8, 2],
    ['Triples per team-game', c.d3 / tg, 0.1, 0.2, 2],
    ['Steal attempts a team-game', att / tg, 0.8, 1.0, 2],
    ['Steals safe %', 100 * c.sb / Math.max(1, att), 75, 81, 0],
    ['Chase rate %', 100 * c.swOut / c.out, 27.5, 30, 1],
    ['Whiffs % of swings', 100 * c.whiff / c.sw, 24.5, 26, 1],
    ['Pitches per PA', c.pitches / c.pa, 3.83, 3.93, 2],
    ['Starter innings', c.spOuts / 3 / c.starts, 5.0, 5.4, 2],
    ['Starter pitches', c.spPitches / c.starts, 82, 88, 1],
    ['Errors per team-game', c.e / tg, 0.45, 0.6, 2]
  ];
  const lines = ['Targets: ' + c.games + ' regular-season games between ' + (c.teams === 'rated' ? 'rated test teams' : 'generated teams (B3.players)') + ' (DESIGN.md section 7)', ''];
  for (const [name, v, lo, hi, d] of rows) {
    const ok = (lo === null || v >= lo) && (hi === null || v <= hi);
    const band = lo === null ? hi + ' or fewer' : hi === null ? lo + ' or more' : lo + '-' + hi;
    lines.push('  ' + name.padEnd(26) + v.toFixed(d).padStart(7) + '   ' + band.padEnd(14) + (ok ? 'ok' : 'MISS'));
  }
  const obp = (a) => a[2] / a[0], slg = (a) => a[3] / a[1];
  lines.push('');
  lines.push('  Platoon edge: OBP ' + obp(c.plat.opp).toFixed(3) + ' / SLG ' + slg(c.plat.opp).toFixed(3) + ' against opposite-handed pitchers, ' +
    obp(c.plat.same).toFixed(3) + ' / ' + slg(c.plat.same).toFixed(3) + ' against same-handed');
  lines.push('  (Per-player targets, such as standouts, .300 hitters and the batting champion, need a league and full seasons: M2.)');
  return lines.join('\n');
}

// ---- Value conditions ----
function ratingCond(k, L) {
  if (k === 'mastery') return { kind: 'pitcher', mastery: true, L: L };
  return { kind: HIT.indexOf(k) >= 0 ? 'hitter' : 'pitcher', k: k, L: L };
}

const DEFENSE = [
  // [label, condition, key spot (share of a point) or false, how to read: 'def' runs saved | 'lineup' runs
  // scored for every hitter, / 9 | 'both' one away player's runs scored minus runs allowed]
  ['Range at SS', { kind: 'hitter', pos: 'SS', k: 'range', L: 60 }, true, 'def'],
  ['Range at CF', { kind: 'hitter', pos: 'CF', k: 'range', L: 60 }, true, 'def'],
  ['Range at 1B', { kind: 'hitter', pos: '1B', k: 'range', L: 60 }, false, 'def'],
  ['Hands at SS', { kind: 'hitter', pos: 'SS', k: 'hands', L: 60 }, true, 'def'],
  ['Hands at 2B', { kind: 'hitter', pos: '2B', k: 'hands', L: 60 }, false, 'def'],
  ['Arm in RF', { kind: 'hitter', pos: 'RF', k: 'arm', L: 60 }, 0.5, 'def'],
  ['Arm at C', { kind: 'hitter', pos: 'C', k: 'arm', L: 60 }, 0.5, 'def'],
  ['Arm in LF', { kind: 'hitter', pos: 'LF', k: 'arm', L: 60 }, false, 'def'],
  ['Framing at C', { kind: 'hitter', pos: 'C', k: 'framing', L: 60 }, true, 'def'],
  ['Speed in CF', { kind: 'hitter', pos: 'CF', k: 'speed', L: 60, away: true }, true, 'both'],
  ['Speed at DH', { kind: 'hitter', pos: 'DH', k: 'speed', L: 60, away: true }, false, 'both'],
  ['Baserunning (lineup / 9)', { kind: 'hitter', k: 'baserunning', L: 60 }, 0.5, 'lineup']
];
// The third field is the share of a hitting point the rating is worth at that key spot (owner's choices:
// a full point, and half a point for Arm and Baserunning, Session 5), or false for a spot that should be
// worth less than its key spot.

// The fit (--part=fit): each table and how its value is read. read: 'hit' runs scored for a whole lineup,
// 'pit' runs saved for a whole staff, 'def' runs saved by one fielder (the mean over its key spots),
// 'both' one away player's runs scored minus runs allowed. slope: runs per 10 points.
const FIT_LEVELS = [20, 30, 40, 60, 70, 80, 89, 99]; // R2.0a: the old 30-99 less 10 (the old 20 is under the floor), and 99
// Tables set to the real ladder in physical units are not fitted (realism wins over equal value, DESIGN.md section 10):
// Raw Power's bat speed (step 1.5) and Velocity's fastball speed (Session 13), one mph a step. Nor are the tables set so the
// test population spreads as MLB's players do (owner's choice, Session 14): Contact's (Session 10) and Command's (Session 14). Nor
// Speed's (sprint speed), Arm's (arm strength) and Range's (outs above average), on their real ladders from Session 20 (owner's
// choices, Session 23): their worth is reported. Nor the grades' and Deception's, set by the pitchers' population (Sessions 13
// and 19; refitted in Session 23 they narrowed the rated starters' K% to 13.6-26.4 [MLB 15.3-30.0], so realism wins). Nor
// Recognition's and Discipline's (Session 24): refitted in Session 23 they narrowed both the ratings' own ladders and the test
// population's spreads (chase % 40->80 9.6 points [MLB 19.2], the population's p5-p95 14.9 [19.2]; off-speed whiff 11.3 [25.2],
// 21.5 [25.2]), so Session 22's tables stay.
const LADDER = { rawPower: true, velocity: true, barrel: true, command: true, speed: true, arm: true, range: true, mastery: true,
  vision: true, discipline: true };
const FIT = [
  ...HIT.map((k) => ({ key: k, read: 'hit', slope: TARGET, conds: (L) => [ratingCond(k, L)] })),
  ...['velocity', 'command'].map((k) => ({ key: k, read: 'pit', slope: TARGET, conds: (L) => [ratingCond(k, L)] })),
  { key: 'mastery', read: 'pit', slope: TARGET, conds: (L) => [ratingCond('mastery', L)] },
  { key: 'range', read: 'def', slope: TARGET / 9, conds: (L) => ['SS', 'CF'].map((pos) => ({ kind: 'hitter', pos: pos, k: 'range', L: L })) },
  { key: 'hands', read: 'def', slope: TARGET / 9, conds: (L) => [{ kind: 'hitter', pos: 'SS', k: 'hands', L: L }] },
  { key: 'arm', read: 'def', slope: TARGET / 18, conds: (L) => ['RF', 'C'].map((pos) => ({ kind: 'hitter', pos: pos, k: 'arm', L: L })) },
  { key: 'framing', read: 'def', slope: TARGET / 9, conds: (L) => [{ kind: 'hitter', pos: 'C', k: 'framing', L: L }] },
  { key: 'speed', read: 'both', slope: TARGET / 9, conds: (L) => [{ kind: 'hitter', pos: 'CF', k: 'speed', L: L, away: true }] },
  { key: 'baserunning', read: 'hit', slope: TARGET / 2, conds: (L) => [{ kind: 'hitter', k: 'baserunning', L: L }] }
];

// Weighted least squares for V(u) = a u + b u^2 + c u^3 (through 0), then the u where V reaches each target.
function fitCubic(pts) {
  const X = pts.map((p) => [p.u, p.u * p.u, p.u * p.u * p.u]);
  const w = pts.map((p) => 1 / Math.max(1e-6, p.se * p.se));
  const A = [[0, 0, 0], [0, 0, 0], [0, 0, 0]], y = [0, 0, 0];
  pts.forEach((p, i) => { for (let r = 0; r < 3; r++) { y[r] += w[i] * X[i][r] * p.v; for (let c = 0; c < 3; c++) A[r][c] += w[i] * X[i][r] * X[i][c]; } });
  // Solve the 3x3 system (Gaussian elimination).
  for (let i = 0; i < 3; i++) {
    let m = i; for (let r = i + 1; r < 3; r++) if (Math.abs(A[r][i]) > Math.abs(A[m][i])) m = r;
    [A[i], A[m]] = [A[m], A[i]]; [y[i], y[m]] = [y[m], y[i]];
    for (let r = i + 1; r < 3; r++) { const f = A[r][i] / A[i][i]; for (let c = i; c < 3; c++) A[r][c] -= f * A[i][c]; y[r] -= f * y[i]; }
  }
  const x = [0, 0, 0];
  for (let i = 2; i >= 0; i--) { let t = y[i]; for (let c = i + 1; c < 3; c++) t -= A[i][c] * x[c]; x[i] = t / A[i][i]; }
  return x;
}

// Monotone values through the points (weighted pool-adjacent-violators), for when the cubic turns back.
function isotonic(pts) {
  const blocks = [];
  for (const p of pts) {
    blocks.push({ w: 1 / Math.max(1e-6, p.se * p.se), v: p.v, n: 1 });
    while (blocks.length > 1 && blocks[blocks.length - 2].v > blocks[blocks.length - 1].v) {
      const b = blocks.pop(), a = blocks.pop();
      blocks.push({ w: a.w + b.w, v: (a.v * a.w + b.v * b.w) / (a.w + b.w), n: a.n + b.n });
    }
  }
  const out = [];
  for (const b of blocks) for (let i = 0; i < b.n; i++) out.push(b.v);
  return pts.map((p, i) => ({ u: p.u, v: out[i] }));
}

function solveTable(pts, slope) {
  const [a, b, c] = fitCubic(pts);
  const lo = Math.min(...pts.map((p) => p.u)), hi = Math.max(...pts.map((p) => p.u));
  const V = (u) => a * u + b * u * u + c * u * u * u;
  const dV = (u) => a + 2 * b * u + 3 * c * u * u;
  let mono = true;
  for (let u = lo; u <= hi + 1e-9; u += (hi - lo) / 50) if (dV(u) <= 0) mono = false;
  let Vx;
  if (mono) {
    // Past the measured range, straight lines with the end slopes (a cubic can turn back).
    Vx = (u) => (u < lo ? V(lo) + dV(lo) * (u - lo) : u > hi ? V(hi) + dV(hi) * (u - hi) : V(u));
  } else {
    // Straight lines between the (monotone) points, and past the ends with the end slopes.
    const q = isotonic(pts.concat([{ u: 0, v: 0, se: 1e-3 }]).sort((x, y) => x.u - y.u));
    Vx = (u) => {
      let i = 1;
      while (i < q.length - 1 && u > q[i].u) i++;
      const p0 = q[i - 1], p1 = q[i];
      const s = Math.max(1e-4, (p1.v - p0.v) / (p1.u - p0.u));
      return p0.v + s * (u - p0.u);
    };
  }
  const rows = [];
  for (let e = AVG - 40; e <= AVG + 50; e += 10) {
    if (e === AVG) { rows.push([AVG, 0]); continue; }
    const want = slope * (e - AVG) / 10;
    let l = -40, h = 40;
    for (let it = 0; it < 80; it++) { const m = (l + h) / 2; if (Vx(m) < want) l = m; else h = m; }
    rows.push([e, Math.round(((l + h) / 2) * 1000) / 1000]);
  }
  // A guard where the value runs out (a fit can ask for huge steps): each 10 points' step is at most 1.6
  // times the one before it, going out from the average.
  // Next to the average, at most 3 steps per 10 points.
  const mid = rows.findIndex((r) => r[0] === AVG);
  rows[mid + 1][1] = Math.min(rows[mid + 1][1], 3);
  rows[mid - 1][1] = Math.max(rows[mid - 1][1], -3);
  for (let i = mid + 2; i < rows.length; i++) rows[i][1] = Math.min(rows[i][1], rows[i - 1][1] + 1.6 * (rows[i - 1][1] - rows[i - 2][1]));
  for (let i = mid - 2; i >= 0; i--) rows[i][1] = Math.max(rows[i][1], rows[i + 1][1] - 1.6 * (rows[i + 2][1] - rows[i + 1][1]));
  for (const r of rows) r[1] = Math.round(r[1] * 1000) / 1000;
  return { rows: rows, coef: [a, b, c], mono: mono, lo: lo, hi: hi };
}

const STYLES = [
  ['discipline', 'aggressiveness', [35, 65], 'hitter'], // R2.0b: continuous; 35 and 65 read Patient and Aggressive
  // (The Aim rows, Nibbler and Attacker against Command, Velocity and the grades, went with Aim in R2.0b.)
];

// Paired difference (b - a) in runs per team-game, with its standard error. side: null for every plate
// appearance, 0 or 1 for those with that side batting.
function diff(a, b, side) {
  let d = 0, d2 = 0, n = 0;
  for (let i = 0; i < a.vals.length; i++) {
    if (side !== null && side !== undefined && a.hs[i] !== side) continue;
    const x = b.vals[i] - a.vals[i];
    d += x; d2 += x * x; n++;
  }
  const m = d / n, sd = Math.sqrt(Math.max(0, d2 / n - m * m));
  return { v: m * a.pa, se: sd / Math.sqrt(n) * a.pa };
}

function fmt(x, d) { return (x >= 0 ? '+' : '') + x.toFixed(d === undefined ? 2 : d); }

// The grades per the league's spread (owner's choice, Session 35, report only): the equal-value check's grades move every
// pitch at once, i.e. the Arsenal number, whose spread in a generated league is narrower than the ratings' 12.2. Read from
// a generated league as tools/overall.js --part=league does (120 organizations, its seed; starters and relievers). Returns
// the Arsenal number's sd, the factor (its sd / 12.2) and, for reference, the pitchers' Velocity, Command and Deception sds.
function arsenalSpread(tweak) {
  const { loadCore } = require('./lib/load');
  const B3 = loadCore();
  if (tweak) require(tweak)(B3);
  const rng = B3.rng.create('league:1'), ctx = B3.players.context();
  const ars = [], r = { velocity: [], command: [] };
  for (let i = 0; i < 120; i++) {
    const sq = B3.players.squad(rng, ctx);
    for (const p of sq.starters.concat(sq.relievers)) { ars.push(B3.overall.arsenal(p).arsenal); for (const k in r) r[k].push(p.ratings[k]); }
  }
  const sd = (xs) => { const m = xs.reduce((a, b) => a + b, 0) / xs.length; return Math.sqrt(xs.reduce((a, x) => a + (x - m) * (x - m), 0) / xs.length); };
  const out = { sd: sd(ars), n: ars.length, others: {} };
  out.factor = out.sd / RATING_SD;
  for (const k in r) out.others[k] = sd(r[k]);
  return out;
}

function main() {
  const o = args();
  const jobs = [];
  let id = 0;
  const want = (k) => !o.only || o.only.split(',').indexOf(k) >= 0;
  const plan = { value: [], defense: [], styles: [], shape: [], targets: [] };
  const add = (cond) => { const j = { id: id++, cond: cond, samples: o.samples, seed: o.seed }; jobs.push(j); return j.id; };
  const needReplays = o.parts.some((p) => ['value', 'defense', 'styles', 'shape', 'synergy', 'fit'].indexOf(p) >= 0);
  const base = needReplays ? add(null) : null;
  if (o.parts.indexOf('value') >= 0) {
    for (const k of HIT.concat(PIT)) {
      if (!want(k)) continue;
      plan.value.push({ k: k, ids: LEVELS.map((L) => (L === AVG ? base : add(ratingCond(k, L)))) });
    }
  }
  if (o.parts.indexOf('defense') >= 0) {
    for (const [label, cond, key, read] of DEFENSE) if (want(cond.k)) plan.defense.push({ label, key, read, id: add(cond) });
  }
  if (o.parts.indexOf('styles') >= 0) {
    for (const [rating, tend, words, kind] of STYLES) {
      if (!want(rating)) continue; // --only also picks the styles rows (Session 15)
      for (const at of [AVG - 20, AVG, AVG + 20]) {
        const a = {}; a[rating] = at;
        const bal = at === AVG ? base : add({ kind: kind, at: a });
        plan.styles.push({ rating, at, cells: words.map((w) => ({ w, bal, id: add({ kind: kind, at: a, tend: [tend, w] }) })) });
      }
    }
  }
  if (o.parts.indexOf('shape') >= 0) for (const sh of [0.5, -0.5, 1, -1]) plan.shape.push({ sh, id: add({ kind: 'pitcher', shape: sh }) });
  plan.synergy = [];
  if (o.parts.indexOf('synergy') >= 0) {
    for (const pr of PAIRS) {
      if (!want(pr[0]) && !want(pr[1])) continue;
      for (const L of o.synlevels) {
        const one = {}, two = {}, both = {};
        one[pr[0]] = L; two[pr[1]] = L; both[pr[0]] = L; both[pr[1]] = L;
        plan.synergy.push({ pr: pr, L: L, a: add(pairCond(pr, one)), b: add(pairCond(pr, two)), ab: add(pairCond(pr, both)) });
      }
    }
  }
  plan.fit = [];
  if (o.parts.indexOf('fit') >= 0) {
    const { loadCore } = require('./lib/load');
    const { averagePair } = require('./lib/testteams');
    const B3 = loadCore();
    if (o.tweak) require(o.tweak)(B3);
    for (const f of FIT.filter((x) => !LADDER[x.key])) {
      if (!want(f.key)) continue;
      const lv = FIT_LEVELS.map((L) => {
        // The steps this level gives now: through the curve (and, for grades, the cap) and the current table.
        const t = averagePair();
        const c0 = Object.assign({}, f.conds(L)[0], { away: false });
        const pitcher = PIT.indexOf(f.key) >= 0;
        const pl = pitcher ? t.home.players['HOM-SP'] : t.home.players['HOM-' + (c0.pos || 'CF')];
        setFrom(c0)(pl, pitcher ? 'pitcher' : 'hitter', pitcher ? 'P' : c0.pos || 'CF');
        const e = B3.ratings.effective(pl);
        const pts = f.key === 'mastery' ? pl.pitches.reduce((s2, ty) => s2 + e.mastery[ty], 0) / pl.pitches.length : e[f.key];
        return { L: L, eff: pts, u: B3.ratings.steps(f.key, pts), ids: f.conds(L).map((c) => add(c)) };
      });
      plan.fit.push({ f: f, lv: lv });
    }
  }
  if (o.parts.indexOf('targets') >= 0) {
    const per = Math.ceil(o.games / o.jobs);
    for (let f = 0; f < o.games; f += per) { const j = { id: id++, targets: true, from: f, to: Math.min(o.games, f + per), seed: o.seed, teams: o.teams }; jobs.push(j); plan.targets.push(j.id); }
  }
  // Long jobs first (the target games), so the pool ends together.
  jobs.sort((a, b) => (b.targets ? 1 : 0) - (a.targets ? 1 : 0));
  const t0 = Date.now();
  pool(jobs, o.jobs, o.tweak, (res) => {
    const out = [], valueRows = [];
    if (plan.targets.length) out.push(targetReport(Object.assign(merge(plan.targets.map((i) => res[i])), { teams: o.teams })), '');
    const B = base !== null ? res[base] : null;
    let lineupValue = null;
    const spread = plan.value.some((r) => r.k === 'mastery') ? arsenalSpread(o.tweak) : null;
    if (plan.value.length) {
      out.push('Equal-value check (Claude\'s default): +10 points at 30, 50 and 70, everyone else at 50, for a whole lineup or staff.');
      out.push('Runs per team-game (pitching rows: runs allowed, shown as runs saved). Target about ' + TARGET + ', within +-' + (100 * BAND) + '% (' +
        (TARGET * (1 - BAND)).toFixed(2) + '-' + (TARGET * (1 + BAND)).toFixed(2) + '). ' + B.vals.length + ' plate appearances replayed per condition.');
      out.push('');
      out.push('  rating        30->40         40->50         50->60         60->70         70->80       check (30, 50, 70)');
      const all = [];
      for (const row of plan.value) {
        const sign = HIT.indexOf(row.k) >= 0 ? 1 : -1;
        const steps = [];
        for (let i = 0; i + 1 < LEVELS.length; i++) {
          const d = diff(res[row.ids[i]], res[row.ids[i + 1]]);
          steps.push({ v: sign * d.v, se: d.se });
        }
        const check = [steps[0], steps[2], steps[4]];
        const ok = check.every((s) => Math.abs(s.v - TARGET) <= BAND * TARGET);
        if (sign > 0) all.push(steps[2].v);
        out.push('  ' + row.k.padEnd(12) + steps.map((s) => (s.v.toFixed(3) + '±' + s.se.toFixed(3)).padStart(15)).join('') + '   ' + (ok ? 'ok' : 'MISS'));
        valueRows.push({ k: row.k, kind: sign > 0 ? 'hitter' : 'pitcher', from: LEVELS.slice(0, -1), steps: steps, ok: ok });
        if (row.k === 'mastery' && spread) {
          // The second line (Session 35's G1, report only): the same runs per a +10 of the ratings' standard spread.
          const st2 = steps.map((x) => ({ v: x.v * spread.factor, se: x.se * spread.factor }));
          const ok2 = [st2[0], st2[2], st2[4]].every((x) => Math.abs(x.v - TARGET) <= BAND * TARGET);
          out.push('  ' + 'per spread'.padEnd(12) + st2.map((x) => (x.v.toFixed(3) + '±' + x.se.toFixed(3)).padStart(15)).join('') + '   ' + (ok2 ? 'ok' : 'MISS'));
          valueRows.push({ k: 'masterySpread', kind: 'pitcher', from: LEVELS.slice(0, -1), steps: st2, ok: ok2, factor: spread.factor });
        }
      }
      if (spread) {
        out.push('  (Mastery per spread: its runs x the league\'s Arsenal sd ' + spread.sd.toFixed(1) + ' / ' + RATING_SD + ' = ' + spread.factor.toFixed(3) +
          '; ' + spread.n + ' generated pitchers; their Velocity and Command sds ' + Object.keys(spread.others).map((k) => spread.others[k].toFixed(1)).join(', ') + ')');
      }
      if (all.length) lineupValue = all.reduce((a, b) => a + b, 0) / all.length;
      // DESIGN.md section 7: Contact moves AVG more than Raw Power does (+10 from 60, hits per at-bat).
      const avgOf = (c) => c.H / (c.pa - c.BB);
      const row = (k) => plan.value.find((r) => r.k === k);
      if (row('contact') && row('rawPower')) { // Contact's own row: it read Barrel's from R2.0b to Dec 26 (state.md 517d)
        const dc = avgOf(res[row('contact').ids[3]].counts) - avgOf(B.counts), dp = avgOf(res[row('rawPower').ids[3]].counts) - avgOf(B.counts);
        out.push('');
        out.push('  Contact against Raw Power in AVG (+10 from 50): Contact ' + fmt(dc, 3) + ', Raw Power ' + fmt(dp, 3) + '   ' + (dc > dp ? 'ok' : 'MISS'));
      }
      out.push('');
    }
    if (plan.defense.length) {
      // From Session 36 (step 2.1g item 1): the yardstick is the band's point, TARGET / 9 (owner's choice, Session 35: defense
      // and running follow the band), not the measured hitting lineup value / 9 (printed beside it for reference).
      const per = POINT;
      out.push('Defense and running, one player at 60 (everyone else 50), runs per team-game. The value rule: at its key spot a point, the');
      out.push('band\'s ' + TARGET + ' / 9 = ' + per.toFixed(3) + ' (+-20%: ' + (per * 0.8).toFixed(3) + '-' + (per * 1.2).toFixed(3) + '), half that for Arm and Baserunning');
      out.push('(owner\'s choices, Sessions 5 and 35), less elsewhere.' + (lineupValue !== null ? ' The measured hitting lineup value / 9 is ' + (lineupValue / 9).toFixed(3) + '.' : ''));
      out.push('');
      for (const d of plan.defense) {
        let txt;
        let v;
        if (d.read === 'def') { const x = diff(B, res[d.id]); v = -x.v; txt = 'saves ' + v.toFixed(3) + '±' + x.se.toFixed(3); }
        else if (d.read === 'lineup') { const x = diff(B, res[d.id]); v = x.v / 9; txt = 'adds ' + v.toFixed(3) + '±' + (x.se / 9).toFixed(3) + ' (lineup ' + x.v.toFixed(3) + ')'; }
        else {
          // Only the away team changed: its offense in the top halves, its defense in the bottom halves.
          const off = diff(B, res[d.id], 0), def = diff(B, res[d.id], 1);
          v = off.v - def.v;
          txt = 'total ' + v.toFixed(3) + ' (running ' + off.v.toFixed(3) + '±' + off.se.toFixed(3) + ', fielding ' + (-def.v).toFixed(3) + '±' + def.se.toFixed(3) + ')';
        }
        const want = per * (d.key || 1);
        const ok = d.key ? Math.abs(v - want) <= 0.2 * want : v < per * 1.2;
        out.push('  ' + d.label.padEnd(26) + txt.padEnd(58) + (d.key ? 'key spot, ' + (d.key === true || d.key === 1 ? 'a point ' : 'half    ') : 'elsewhere       ') + (ok ? 'ok' : 'MISS'));
      }
      out.push('');
    }
    if (plan.styles.length) {
      out.push('Tendencies against Balanced (50) at the same rating (runs per team-game for a whole lineup); Aggressiveness at 35 reads Patient,');
      out.push('at 65 Aggressive (R2.0b). Target: within about +-0.1 at 50; Aggressive better as Discipline rises (owner\'s choice, Session 4).');
      for (const st of plan.styles) {
        out.push('  ' + (st.rating + ' ' + st.at).padEnd(16) + st.cells.map((c) => { const x = diff(res[c.bal], res[c.id]); return ('at ' + c.w).padEnd(11) + fmt(x.v, 3) + '±' + x.se.toFixed(3); }).join('    '));
      }
      out.push('');
    }
    if (plan.shape.length) {
      out.push('Pitch shape on every pitch (owner\'s choice: value-neutral), runs allowed per team-game against shape 0:');
      out.push('  ' + plan.shape.map((p) => 'shape ' + fmt(p.sh, 1) + ' ' + fmt(diff(B, res[p.id]).v, 3) + '±' + diff(B, res[p.id]).se.toFixed(3)).join('    '));
      out.push('');
    }
    if (plan.synergy.length) {
      out.push('Rating pairs (Session 26): both at a level against each alone, everyone else at 50, for a whole lineup or staff, runs per team-game');
      out.push('(pitching: runs saved; Speed with Baserunning: the away lineup, its running minus its runs allowed). Payoff = together - first - second:');
      out.push('what the pair adds over the two alone, also in points of one rating (runs / ' + (TARGET / 10).toFixed(3) + ').');
      out.push('');
      for (const sy of plan.synergy) {
        const sign = sy.pr[2] === 'pitcher' ? -1 : 1;
        const val = (id) => {
          if (sy.pr[0] === 'speed') { const a = diff(B, res[id], 0), b = diff(B, res[id], 1); return { v: a.v - b.v, se: Math.sqrt(a.se * a.se + b.se * b.se) }; }
          const d = diff(B, res[id]); return { v: sign * d.v, se: d.se };
        };
        const a = val(sy.a), b = val(sy.b), ab = val(sy.ab);
        // The payoff's error from the paired differences: ab - a - b, each against the same base replays.
        const pay = ab.v - a.v - b.v;
        const se = Math.sqrt(ab.se * ab.se + a.se * a.se + b.se * b.se);
        out.push('  ' + (sy.pr[0] + ' + ' + sy.pr[1] + ' at ' + sy.L).padEnd(32) + sy.pr[0] + ' ' + fmt(a.v, 3) + '   ' + sy.pr[1] + ' ' + fmt(b.v, 3) + '   both ' + fmt(ab.v, 3) +
          '   payoff ' + fmt(pay, 3) + '±' + se.toFixed(3) + ' (' + fmt(pay / (TARGET / 10), 1) + ' points)');
      }
      out.push('');
    }
    if (plan.fit.length) {
      out.push('Fit (' + B.vals.length + ' plate appearances per condition): each rating\'s run value by level, and its new step table');
      const tables = {};
      for (const { f, lv } of plan.fit) {
        const pts = [];
        for (const l of lv) {
          const ds = l.ids.map((i) => {
            if (f.read === 'both') { const a = diff(B, res[i], 0), b = diff(B, res[i], 1); return { v: a.v - b.v, se: Math.sqrt(a.se * a.se + b.se * b.se) }; }
            const d = diff(B, res[i]);
            return f.read === 'hit' ? d : { v: -d.v, se: d.se };
          });
          const v = ds.reduce((x, d) => x + d.v, 0) / ds.length, se = Math.sqrt(ds.reduce((x, d) => x + d.se * d.se, 0)) / ds.length;
          pts.push({ L: l.L, eff: l.eff, u: l.u, v: v, se: se });
        }
        const sol = solveTable(pts, f.slope);
        tables[f.key] = sol.rows;
        out.push('  ' + f.key.padEnd(12) + pts.map((p) => p.L + ':' + fmt(p.v, 3)).join(' ') + (sol.mono ? '' : '   (fit not monotone: check)'));
        out.push('  ' + ''.padEnd(12) + 'steps ' + sol.rows.map((r) => r[0] + ':' + r[1].toFixed(2)).join(' '));
      }
      out.push('');
      out.push('    steps: {');
      const keys = Object.keys(tables);
      keys.forEach((k, i) => out.push('      ' + k + ': ' + JSON.stringify(tables[k]).replace(/,/g, ', ') + (i < keys.length - 1 ? ',' : '')));
      out.push('    },');
      if (o.fitout) {
        require('fs').writeFileSync(o.fitout, '// Step tables from tools/calibrate.js --part=fit\nmodule.exports = (B3) => { const prev = ' + (o.tweak ? 'require(' + JSON.stringify(o.tweak) + ')' : 'null') +
          '; if (prev) prev(B3); B3.tune.RATE.steps = Object.assign(B3.tune.RATE.steps || {}, ' + JSON.stringify(tables) + '); };\n');
        out.push('(wrote ' + o.fitout + ')');
      }
      out.push('');
    }
    if (o.parts.indexOf('speed') >= 0) {
      // One process, nothing else running: a season's worth of games.
      const { loadCore } = require('./lib/load');
      const { ratedPair } = require('./lib/testteams');
      const B3 = loadCore();
      if (o.tweak) require(o.tweak)(B3);
      const teams = [];
      for (let n = 0; n < 2430; n++) teams.push(ratedPair(B3.rng.create('speed teams:' + n)));
      const s0 = Date.now();
      for (let n = 0; n < 2430; n++) B3.game.sim(Object.assign(teams[n], { type: 'regular', rng: B3.rng.create('speed:' + n) }));
      out.push('Speed: 2,430 games (a season) took ' + ((Date.now() - s0) / 1000).toFixed(1) + ' s in one process (budget about 10 s; the owner accepted about 13 s for now).');
      out.push('');
    }
    out.push('(' + ((Date.now() - t0) / 1000).toFixed(0) + ' s, ' + o.jobs + ' processes' + (o.tweak ? ', tweak ' + o.tweak : '') + ')');
    console.log(out.join('\n'));
    // --json=file: the equal-value rows for the chart page (tools/ratingstats.js --value=file).
    if (o.json) require('fs').writeFileSync(o.json, JSON.stringify({ date: new Date().toISOString().slice(0, 10), target: TARGET, band: BAND, value: valueRows, spread: spread }));
  });
}

if (process.argv[2] === '--worker') worker();
else if (require.main === module) main();

module.exports = { TARGET, BAND, POINT, arsenalSpread, setFrom, targets, targetReport, merge, diff, pool };
