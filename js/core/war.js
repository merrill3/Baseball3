// WAR, FanGraphs-style (M2 step 2.3, Session 39; DESIGN.md section 8, the owner's choice: pitchers by FIP, beyond ERA (the
// owner's note 5); hitters by wOBA runs, baserunning, fielding runs measured from the plays, a position adjustment and
// replacement level; one WAR everywhere, about 1,000 a league season, 57% hitters and 43% pitchers). Logic file: no DOM.
//
//   B3.war.balls(g)            a game's balls in play for fielding (home runs left out): [{ bin, out, fl, rv, side, pos }]
//   B3.war.addGame(S, g)       adds a game's fielding and framing counts to S.war (B3.season calls it after every game)
//   B3.war.season(L, S)        { bat: { id: row }, pit: { id: row }, total: { bat, pit }, C }: each row { id, team, league,
//                              war, ... its parts in runs }
//   B3.war.FIELD               the fielding table (tools/fielding.js measures it): bins, and per bin [out share, run value of
//                              a ball not turned into an out against an out, each fielder's share of the outs (B3.data.FIELDERS)]
//   B3.war.POS, B3.war.K       FanGraphs' position adjustments (runs a 162 games) and the numbers below
//
// How (every detail Claude's default, after FanGraphs' published method):
// - Batting runs: wRAA from the season's wOBA (B3.stats: MLB 2024's weights scaled to the league), plus FanGraphs' park
//   term (the league's runs a PA x (1 - the park factor) x PA, the factor half the park's measured effect).
// - Baserunning runs: wSB (a steal +0.2 runs, caught -(2 x the league's runs an out + 0.075), against the league's rate a
//   time on first). Not yet: extra bases taken and double plays (FanGraphs' UBR and wGDP), which the log doesn't keep.
// - Fielding runs (an outs-above-average count): each ball in play falls in a bin (spray sector, batted-ball type, exit-speed
//   tier); each fielder on the field is charged his position's expected share of an out there (the bin's out share x his
//   position's share of its outs) and credited 1 when he makes the play, times the bin's run value of an out against a ball
//   that isn't one. Each position's league total is then centered on zero. Catchers add framing: each taken pitch near the
//   edge (by its distance from the zone's edge, 21 steps of 0.05 ft) called a strike against the league's rate there, x
//   K.strike runs. Not yet: arms (assists, holding runners, catchers' throwing), which FanGraphs counts too.
// - Position: FanGraphs' adjustments by innings at each position (POS; the designated hitter by his games there).
// - League and replacement: each league's batting, baserunning, fielding and position runs are centered on zero by plate
//   appearances (FanGraphs' league adjustment); replacement is 570 wins x (games / 2,430) x runs a win over the season's
//   plate appearances; runs a win 9 x (the league's runs an inning) x 1.5 + 3 (FanGraphs').
// - Pitchers: FIP (B3.stats, its constant from the league's ERA) on the runs scale (+ each league's RA9 - ERA), divided by
//   his park factor; against his league's RA9 a 9 innings; FanGraphs' dynamic runs a win from his own innings a game;
//   replacement 0.12 wins a 9 innings as a starter, 0.03 as a reliever (by his share of starts); then every pitcher's WAR
//   moved by the same amount an inning so the league's pitchers total 430 wins x (games / 2,430). No leverage for relievers
//   yet (FanGraphs multiplies a reliever's by (1 + his entering leverage) / 2), so closers come out lower than theirs.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const K = {
    hitWins: 570, pitWins: 430, games: 2430, // FanGraphs' 1,000 wins a 2,430-game season, 57% / 43%
    sb: 0.2, cs: 0.075, strike: 0.125,
    replSP: 0.12, replRP: 0.03,
    frameSteps: 21, frameStep: 0.05
  };
  const POS = { C: 12.5, '1B': -12.5, '2B': 2.5, '3B': 2.5, SS: 7.5, LF: -7.5, CF: 2.5, RF: -7.5, DH: -17.5 };
  const FIELDERS = ['P', 'C', '1B', '2B', '3B', 'SS', 'LF', 'CF', 'RF'];

  // The fielding table: 12 spray sectors of 7.5 degrees x 4 types (launch under 10, 10-25, 25-50, 50 up) x 3 exit-speed tiers
  // (under 85, 85-100, 100 up mph); each bin [out share, run value, shares of the outs: P C 1B 2B 3B SS LF CF RF]. Measured by
  // tools/fielding.js (Session 66: 1544 games, league 1, 120 days, 25 s, with the corner infielders off the lines and the outfielders'
  // read; Session 64's on BALL.live 1; Session 39's on 0.98); paste its table here after a
  // change to the physics.
  const FIELD = { bins: 144, table: [
    [0.686,0.734,[0.001,0.057,0,0,0.942,0,0,0,0]],[0.427,0.785,[0,0,0,0,1,0,0,0,0]],[0.338,0.864,[0,0,0,0,1,0,0,0,0]],[0.172,0.748,[0,0,0,0,0.805,0,0.195,0,0]],
    [0.148,0.853,[0,0,0,0,0.034,0,0.966,0,0]],[0.039,0.963,[0,0,0,0,0,0,1,0,0]],[0.807,0.78,[0,0,0,0,0.147,0.008,0.845,0,0]],[0.95,0.952,[0,0,0,0,0,0,1,0,0]],
    [0.955,1.03,[0,0,0,0,0,0,1,0,0]],[0.993,0.76,[0,0.498,0.012,0,0.444,0.001,0.046,0,0]],[0.99,0.73,[0,0.002,0.299,0,0.338,0,0.362,0,0]],[0.979,0.73,[0,0,0.239,0,0.065,0,0.696,0,0]],
    [0.81,0.73,[0.028,0.054,0,0,0.918,0,0,0,0]],[0.757,0.73,[0,0,0,0,1,0,0,0,0]],[0.687,0.73,[0,0,0,0,1,0,0,0,0]],[0.388,0.732,[0,0,0,0,0.667,0,0.333,0,0]],
    [0.537,0.744,[0,0,0,0,0.054,0,0.946,0,0]],[0.45,0.83,[0,0,0,0,0,0,1,0,0]],[0.869,0.746,[0.004,0,0,0,0.061,0.037,0.898,0,0]],[0.988,0.816,[0,0,0,0,0,0,1,0,0]],
    [0.981,0.73,[0,0,0,0,0,0,1,0,0]],[0.991,0.73,[0.004,0.332,0.03,0,0.453,0.03,0.151,0,0]],[0.986,0.73,[0,0.019,0.154,0.033,0.136,0,0.659,0,0]],[1,0.75,[0,0,0.148,0.037,0,0,0.815,0,0]],
    [0.819,0.73,[0.067,0.041,0,0,0.743,0.149,0,0,0]],[0.512,0.73,[0,0,0,0,0.468,0.532,0,0,0]],[0.292,0.737,[0,0,0,0,0.475,0.525,0,0,0]],[0.405,0.73,[0.017,0,0,0,0.311,0.328,0.345,0,0]],
    [0.502,0.762,[0,0,0,0,0.002,0.005,0.993,0,0]],[0.344,0.893,[0,0,0,0,0,0,1,0,0]],[0.943,0.73,[0.004,0,0,0,0.068,0.143,0.785,0,0]],[0.949,0.989,[0,0,0,0,0,0,1,0,0]],
    [0.906,0.97,[0,0,0,0,0,0,1,0,0]],[0.991,0.73,[0.014,0.297,0.042,0.005,0.425,0.118,0.099,0,0]],[0.98,0.73,[0,0.072,0.159,0.072,0.077,0,0.621,0,0]],[0.974,0.73,[0,0,0.081,0,0,0,0.919,0,0]],
    [0.856,0.732,[0.115,0.038,0,0,0.334,0.513,0,0,0]],[0.79,0.787,[0.001,0,0,0,0.01,0.989,0,0,0]],[0.738,0.881,[0,0,0,0,0,1,0,0,0]],[0.446,0.741,[0.02,0,0,0,0.111,0.699,0.17,0,0]],
    [0.251,0.916,[0,0,0,0,0,0.33,0.661,0.009,0]],[0.044,0.999,[0,0,0,0,0,0.333,0.667,0,0]],[0.843,0.88,[0.007,0,0,0,0.03,0.269,0.683,0.011,0]],[0.807,1.047,[0,0,0,0,0,0,0.821,0.179,0]],
    [0.775,1.121,[0,0,0,0,0,0,0.696,0.304,0]],[0.995,0.73,[0.016,0.278,0.118,0.086,0.262,0.16,0.08,0,0]],[0.989,0.73,[0,0.082,0.186,0.12,0.016,0.011,0.585,0,0]],[1,0.75,[0,0,0.059,0,0,0,0.941,0,0]],
    [0.815,0.73,[0.156,0.034,0,0,0.063,0.747,0,0,0]],[0.866,0.731,[0,0,0,0,0,1,0,0,0]],[0.787,0.775,[0,0,0,0,0,1,0,0,0]],[0.426,0.738,[0.014,0,0,0,0.056,0.924,0,0.007,0]],
    [0.246,0.839,[0,0,0,0,0,0.248,0.004,0.748,0]],[0.188,0.958,[0,0,0,0,0,0.011,0,0.989,0]],[0.776,0.813,[0.02,0,0,0,0.016,0.392,0.164,0.408,0]],[0.94,1.005,[0,0,0,0,0,0,0.071,0.929,0]],
    [0.938,1.01,[0,0,0,0,0,0,0.097,0.903,0]],[0.982,0.73,[0.006,0.302,0.154,0.179,0.136,0.21,0.012,0,0]],[0.985,0.73,[0,0.072,0.19,0.164,0,0.062,0.303,0.21,0]],[0.984,0.73,[0,0.033,0.098,0.016,0,0,0.689,0.164,0]],
    [0.781,0.731,[0.464,0.023,0,0.053,0.001,0.459,0,0,0]],[0.506,0.733,[0.133,0,0,0.067,0,0.8,0,0,0]],[0.276,0.732,[0.065,0,0,0,0,0.935,0,0,0]],[0.288,0.743,[0.13,0,0,0.076,0,0.598,0,0.196,0]],
    [0.478,0.732,[0,0,0,0,0,0.019,0,0.981,0]],[0.669,0.758,[0,0,0,0,0,0,0,1,0]],[0.85,0.763,[0.016,0,0,0.055,0,0.283,0,0.646,0]],[0.991,0.73,[0,0,0,0,0,0,0,1,0]],
    [0.995,0.73,[0,0,0,0,0,0,0,1,0]],[0.98,0.73,[0.027,0.301,0.185,0.322,0.027,0.137,0,0,0]],[0.971,0.73,[0,0.076,0.247,0.112,0,0.006,0.018,0.541,0]],[1,0.75,[0,0,0.167,0.017,0,0,0.117,0.7,0]],
    [0.82,0.732,[0.456,0.036,0.005,0.453,0,0.05,0,0,0]],[0.508,0.736,[0.118,0,0,0.79,0,0.091,0,0,0]],[0.28,0.733,[0.081,0,0,0.919,0,0,0,0,0]],[0.252,0.738,[0.165,0,0,0.696,0,0.013,0,0.127,0]],
    [0.523,0.736,[0,0,0,0.009,0,0,0,0.991,0]],[0.731,0.757,[0,0,0,0,0,0,0,1,0]],[0.874,0.768,[0.009,0,0,0.263,0,0.07,0,0.657,0]],[0.989,0.73,[0,0,0,0,0,0,0,1,0]],
    [1,0.75,[0,0,0,0,0,0,0,1,0]],[1,0.75,[0.019,0.299,0.279,0.37,0.006,0.013,0,0.013,0]],[0.995,0.73,[0,0.065,0.258,0.113,0,0,0,0.565,0]],[1,0.75,[0,0,0.227,0,0.015,0,0,0.758,0]],
    [0.878,0.73,[0.164,0.038,0.073,0.726,0,0,0,0,0]],[0.859,0.741,[0.004,0,0,0.996,0,0,0,0,0]],[0.673,0.802,[0,0,0,1,0,0,0,0,0]],[0.426,0.752,[0.021,0,0.035,0.944,0,0,0,0,0]],
    [0.302,0.839,[0,0,0,0.137,0,0,0,0.863,0]],[0.239,0.954,[0,0,0,0,0,0,0,1,0]],[0.786,0.815,[0.011,0,0.008,0.349,0,0,0,0.54,0.092]],[0.961,1.073,[0,0,0,0,0,0,0,0.971,0.029]],
    [0.952,1.202,[0,0,0,0,0,0,0,1,0]],[0.976,0.73,[0.03,0.322,0.337,0.282,0,0,0,0.015,0.015]],[0.986,0.73,[0,0.07,0.308,0.079,0.014,0,0,0.43,0.098]],[1,0.75,[0,0.033,0.083,0,0,0,0,0.783,0.1]],
    [0.879,0.73,[0.15,0.029,0.312,0.509,0,0,0,0,0]],[0.81,0.814,[0.003,0,0.01,0.987,0,0,0,0,0]],[0.679,0.955,[0,0,0,1,0,0,0,0,0]],[0.433,0.745,[0.044,0,0.118,0.721,0,0,0,0,0.118]],
    [0.186,0.938,[0,0,0,0.371,0,0,0,0.031,0.597]],[0.01,1.061,[0,0,0,0.25,0,0,0,0,0.75]],[0.836,0.839,[0.003,0,0.031,0.271,0,0,0,0.01,0.685]],[0.796,1.093,[0,0,0,0,0,0,0,0.307,0.693]],
    [0.759,1.166,[0,0,0,0,0,0,0,0.504,0.496]],[0.988,0.73,[0.024,0.332,0.42,0.144,0,0,0,0,0.08]],[0.987,0.73,[0,0.085,0.287,0.009,0.013,0,0,0.081,0.525]],[0.951,0.73,[0,0,0.051,0,0,0,0,0.564,0.385]],
    [0.849,0.73,[0.124,0.046,0.681,0.149,0,0,0,0,0]],[0.609,0.734,[0,0,0.383,0.617,0,0,0,0,0]],[0.314,0.744,[0,0,0.283,0.717,0,0,0,0,0]],[0.383,0.734,[0.021,0,0.351,0.299,0,0,0,0,0.33]],
    [0.494,0.79,[0,0,0,0.003,0,0,0,0,0.997]],[0.319,0.922,[0,0,0,0,0,0,0,0,1]],[0.889,0.73,[0.007,0,0.093,0.149,0,0,0,0,0.751]],[0.96,1.064,[0,0,0,0,0,0,0,0,1]],
    [0.797,1.164,[0,0,0,0,0,0,0,0,1]],[0.975,0.73,[0.007,0.312,0.454,0.086,0.004,0,0,0,0.138]],[0.989,0.73,[0,0.091,0.259,0,0.027,0,0,0,0.624]],[1,0.75,[0,0,0.024,0,0,0,0,0,0.976]],
    [0.882,0.73,[0.078,0.043,0.879,0,0,0,0,0,0]],[0.749,0.731,[0,0,0.987,0.013,0,0,0,0,0]],[0.547,0.732,[0,0,1,0,0,0,0,0,0]],[0.368,0.732,[0.034,0,0.67,0,0,0,0,0,0.295]],
    [0.533,0.742,[0,0,0.03,0,0,0,0,0,0.97]],[0.443,0.837,[0,0,0,0,0,0,0,0,1]],[0.872,0.738,[0.011,0,0.109,0.045,0,0,0,0,0.835]],[0.988,0.805,[0,0,0,0,0,0,0,0,1]],
    [0.915,0.88,[0,0,0,0,0,0,0,0,1]],[0.997,0.73,[0.006,0.344,0.439,0.051,0.011,0,0,0,0.149]],[0.993,0.73,[0,0.018,0.234,0,0.122,0,0,0,0.626]],[0.979,0.73,[0,0,0.085,0,0,0,0,0,0.915]],
    [0.801,0.736,[0.043,0.09,0.866,0,0,0,0,0,0]],[0.513,0.783,[0,0,1,0,0,0,0,0,0]],[0.356,0.871,[0,0,1,0,0,0,0,0,0]],[0.178,0.743,[0,0,0.853,0,0,0,0,0,0.147]],
    [0.226,0.866,[0,0,0.057,0,0,0,0,0,0.943]],[0.079,0.953,[0,0,0,0,0,0,0,0,1]],[0.79,0.792,[0.011,0,0.084,0.007,0,0,0,0,0.898]],[0.96,0.913,[0,0,0,0,0,0,0,0,1]],
    [1,0.75,[0,0,0,0,0,0,0,0,1]],[0.991,0.749,[0.001,0.479,0.425,0.001,0.03,0,0,0,0.063]],[0.993,0.73,[0,0.002,0.586,0,0.05,0,0,0,0.362]],[1,0.75,[0,0,0.265,0,0,0,0,0,0.735]]
  ] };

  function bin(ev, la, sp) {
    const sector = Math.max(0, Math.min(11, Math.floor((sp + 45) / 7.5)));
    const type = la < 10 ? 0 : la < 25 ? 1 : la < 50 ? 2 : 3;
    const tier = ev < 85 ? 0 : ev < 100 ? 1 : 2;
    return (sector * 4 + type) * 3 + tier;
  }
  const HITS = { '1B': 1, '2B': 1, '3B': 1 };

  // The balls in play of a game (the pitch with the ball in play, then its plate appearance's end).
  function balls(g) {
    const out = [], log = g.log, RV = B3.season.RV.end;
    for (let i = 0; i < log.length; i++) {
      const e = log[i];
      if (e.e !== 'pitch' || e.r !== 'X' || e.ev === undefined || e.la === undefined) continue;
      let pa = null;
      for (let j = i + 1; j < log.length; j++) if (log[j].e === 'pa') { pa = log[j]; break; }
      if (!pa || pa.res === 'HR') continue;
      const field = g.teams[1 - e.h], pos = Object.assign({ P: e.p }, field.byPos);
      const made = pa.out > 0 && !HITS[pa.res] && pa.res !== 'E';
      const rv = HITS[pa.res] ? RV[pa.res] : RV.ROE;
      out.push({ bin: bin(e.ev, e.la, e.sp || 0), out: made, fl: pa.fl, rv: rv, side: 1 - e.h, pos: pos });
    }
    return out;
  }

  function line(map, id, pos) {
    const x = map[id] = map[id] || {};
    return x[pos] = x[pos] || [0, 0];
  }

  function addGame(S, g) {
    const W = S.war = S.war || { fld: {}, frame: { lg: [], c: {} } };
    if (FIELD.table) {
      for (const b of balls(g)) {
        const row = FIELD.table[b.bin];
        if (!row) continue;
        for (let k = 0; k < FIELDERS.length; k++) {
          const f = FIELDERS[k], id = b.pos[f];
          if (!id) continue;
          const l = line(W.fld, id, f);
          l[0]++;
          const share = row[2][k];
          if (!share && !(b.out && b.fl === f)) continue;
          l[1] += ((b.out && b.fl === f ? 1 : 0) - row[0] * share) * row[1];
        }
      }
    }
    // Framing: taken pitches near the called edge, by their distance from it (inside is plus): the umpire's own, by corner and count.
    const n = K.frameSteps, half = (n - 1) / 2;
    for (const e of g.log) {
      if (e.e !== 'pitch' || (e.r !== 'C' && e.r !== 'B')) continue;
      const d = -B3.pitch.callEdge(e.x, e.z, +e.c[0], +e.c[2]);
      const k = Math.round(d / K.frameStep + half);
      if (k < 0 || k >= n) continue;
      const c = g.teams[1 - e.h].byPos.C;
      if (!c) continue;
      const lg = W.frame.lg[k] = W.frame.lg[k] || [0, 0];
      const me = (W.frame.c[c] = W.frame.c[c] || [])[k] = (W.frame.c[c][k] || [0, 0]);
      lg[0]++; me[0]++;
      if (e.r === 'C') { lg[1]++; me[1]++; }
    }
  }

  function season(L, S) {
    const C = B3.stats.constants(L, S), W = S.war || { fld: {}, frame: { lg: [], c: {} } };
    const lgOf = (team) => { const t = L.byId(team); return t ? t.league : null; };
    const games = Object.keys(S.results).length;
    const ip = C.pit.outs / 3;
    const rpw = 9 * (C.pit.R / ip) * 1.5 + 3;
    // Baserunning: wSB's league rate.
    const b = C.bat, singles = b.H - b['2B'] - b['3B'] - b.HR;
    const RO = b.R / Math.max(1, b.AB - b.H + b.SF + b.CS + b.GIDP); // runs an out, roughly (batting outs)
    const runCS = -(2 * RO + K.cs);
    const lgSB = (b.SB * K.sb + b.CS * runCS) / Math.max(1, singles + b.BB + b.HBP);
    // Fielding: each position's league total centered on zero.
    const posSum = {};
    for (const id in W.fld) for (const f in W.fld[id]) { const s = posSum[f] = posSum[f] || [0, 0]; s[0] += W.fld[id][f][0]; s[1] += W.fld[id][f][1]; }
    // Framing: the league's called-strike rate by distance.
    const lgK = W.frame.lg.map((x) => (x && x[0] ? x[1] / x[0] : 0));
    const bat = {};
    const lgRuns = {}, lgPA = {};
    for (const id in S.bat) {
      const l = S.bat[id];
      if (!l.PA) continue;
      const team = l.team, lg = lgOf(team), pf = B3.stats.parkFactor(team);
      const r = B3.stats.bat(l, C, pf);
      const batting = (r.wOBA - C.wOBA) / C.scale * l.PA + (C.RperPA - pf * C.RperPA) * l.PA;
      const s1 = l.H - l['2B'] - l['3B'] - l.HR;
      const bsr = l.SB * K.sb + l.CS * runCS - lgSB * (s1 + l.BB + l.HBP);
      let fld = 0, pos = 0, fldG = 0;
      const F = W.fld[id] || {};
      for (const f in F) {
        if (f === 'P') continue;
        const s = posSum[f];
        fld += F[f][1] - (s && s[0] ? s[1] / s[0] : 0) * F[f][0];
      }
      const fl = S.fld[id] || {};
      for (const f in fl) { if (POS[f] !== undefined) pos += POS[f] * (fl[f].outs / 3) / (162 * 9); fldG += fl[f].G; }
      const dhG = Math.max(0, l.G - fldG);
      pos += POS.DH * dhG / 162;
      let frame = 0;
      const fr = W.frame.c[id];
      if (fr) fr.forEach((x, k) => { if (x) frame += (x[1] - x[0] * lgK[k]) * K.strike; });
      const runs = batting + bsr + fld + frame + pos;
      bat[id] = { id: id, team: team, league: lg, PA: l.PA, batting: batting, bsr: bsr, fld: fld, frame: frame, pos: pos, runs: runs };
      lgRuns[lg] = (lgRuns[lg] || 0) + runs; lgPA[lg] = (lgPA[lg] || 0) + l.PA;
    }
    const repl = K.hitWins * (games / K.games) * rpw / Math.max(1, C.PA);
    let totBat = 0;
    for (const id in bat) {
      const x = bat[id];
      x.lg = -(lgRuns[x.league] / lgPA[x.league]) * x.PA;
      x.repl = repl * x.PA;
      x.war = (x.runs + x.lg + x.repl) / rpw;
      totBat += x.war;
    }
    // Pitchers.
    const lgPit = {};
    for (const id in S.pit) {
      const l = S.pit[id], lg = lgOf(l.team), a = lgPit[lg] = lgPit[lg] || { R: 0, ER: 0, outs: 0 };
      a.R += l.R; a.ER += l.ER; a.outs += l.outs;
    }
    const pit = {};
    let totPit = 0, totIP = 0;
    for (const id in S.pit) {
      const l = S.pit[id];
      if (!l.outs) continue;
      const lg = lgOf(l.team), a = lgPit[lg], pf = B3.stats.parkFactor(l.team);
      const lgRA9 = 9 * a.R / (a.outs / 3), lgERA = 9 * a.ER / (a.outs / 3);
      const r = B3.stats.pit(l, C, pf), inn = l.outs / 3;
      const fipr9 = (r.FIP + (lgRA9 - lgERA)) / pf;
      const ipg = inn / Math.max(1, l.G);
      const drpw = (((18 - ipg) * lgRA9 + ipg * fipr9) / 18 + 2) * 1.5;
      const wpgaa = (lgRA9 - fipr9) / drpw;
      const gsShare = l.G ? l.GS / l.G : 0;
      const wpgar = wpgaa + K.replSP * gsShare + K.replRP * (1 - gsShare);
      const war = wpgar * inn / 9;
      pit[id] = { id: id, team: l.team, league: lg, IP: inn, FIP: r.FIP, fipr9: fipr9, war: war };
      totPit += war; totIP += inn;
    }
    const shift = (K.pitWins * (games / K.games) - totPit) / Math.max(1, totIP);
    totPit = 0;
    for (const id in pit) { pit[id].war += shift * pit[id].IP; totPit += pit[id].war; }
    return { bat: bat, pit: pit, total: { bat: totBat, pit: totPit }, rpw: rpw, C: C };
  }

  B3.war = { balls: balls, bin: bin, addGame: addGame, season: season, FIELD: FIELD, POS: POS, K: K };
})(typeof globalThis !== 'undefined' ? globalThis : this);
