// The overall and the Arsenal numbers (M2 step 2.1a task 3, Session 29). Logic file: no DOM. The owner's choices it
// follows (DESIGN.md sections 5 and 10): the overall tracks value (WAR) by position, on the 20-99 scale (about 50 an
// average regular, 70 and up an all-star, 80 and up an MVP type), weighting each rating by its measured worth, so a
// player's strengths drive it; one Arsenal number on the 20-99 scale (his grades combined by worth, weighted toward his
// best, the put-away pitch counting most) plus numbers for his fastballs, breaking balls and off-speed pitches. Every
// number below and the way they combine are Claude's defaults (DESIGN.md section 10, "The overall").
//
//   B3.overall.of(player, opts)          his overall, 20-99 (a whole number). opts (optional): pos (a hitter's position;
//                                        default player.pos), role ('SP' or 'RP' for a pitcher; default from player.role)
//   B3.overall.detail(player, opts)      { overall, war, runs, parts, perGame | staffRuns, ... }: runs above an average
//                                        player at his position over a full season, wins above replacement, and each
//                                        rating's share of the runs (see below)
//   B3.overall.arsenal(player)           { arsenal, fastball, breaking, offspeed }: 20-99, null for a group he doesn't throw;
//                                        the league's average pitcher reads 60 (Session 31)
//   B3.overall.arsenalRuns(player)      his arsenal's worth for the overall, runs a team-game for a whole staff of him
//                                        (his grades' runs and his pitch types' values); gradeRuns(player) the grades' part,
//                                        weights(player) each pitch's weight (tools/overall.js fits and checks them)
//   B3.overall.potential(player, which)  the overall his potential leads to: every rating moved by his potential points
//                                        (which: 'shown', the default, or 'hidden')
//   B3.overall.pace(player, e)           { ppa, opa }: a pitcher's pitches and outs a batter (Session 36, C3; needs PACE)
//   B3.overall.WORTH, BASE, SEASON, ARSENAL, PACE   the tables and numbers below
//
// How: each rating's worth is measured in the game's own replays (tools/overall.js --part=worth, as the equal-value check:
// one rating moved from 20 to 99, everyone else at 60) and read here at his rating after the top-end curve, the pair
// synergies and the combination cap (B3.ratings.effective), so those count too. A hitter's runs a team-game are his
// hitting, running and (by position) fielding; a pitcher's are a whole staff of him, per batter faced, times a season's
// batters (a starter's from his Stamina). Runs above his position's average over a season, plus an average regular's
// 2 wins above replacement, become the overall at 6 points a win: 2 wins is 50, about 5.3 is 70, 7 is 80.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // Each rating's run value against 60, measured by tools/overall.js --part=worth: [points after the curve, runs a
  // team-game]. hit: one hitter (a lineup's / 9; speed is his running); pit: a whole staff of him (runs saved; grade is
  // every pitch at that grade); fld: every fielder of a team (runs saved; pos gives each position's share of it);
  // framing: one catcher. pa: plate appearances a team-game in the replays. Measured in Session 29, and again in Session 30
  // after the pitching balance, in Session 31 after Velocity's change, and in Session 33 after step 2.1d's hitting changes (1,500 games of plate appearances, 115,829 replayed per condition, seed 1; standard errors
  // about 0.005 a hitter, 0.04-0.07 a staff, 0.01-0.05 every fielder; the catcher's Hands and Arm shares are noisy, 0.17 +- 0.09
  // and 0.25 +- 0.07). Rerun it after a change to the physics or B3.tune and paste the new table here. Session 34, after step 2.1e's
  // pitching changes (the same 1,500 games, 115,794 replayed per condition): Command -0.89 / +1.26 a staff at 20 / 99 (was -0.62 /
  // +0.94), the grades -1.59 / +3.86 (were -1.62 / +3.24), Velocity -1.52 / +2.05 (-1.78 / +2.06); the rest within noise.
  // Session 36, after step 2.1g (the same 1,500 games, 115,769 replayed per condition): Velocity -2.01 / +2.15 a staff at 20 / 99
  // (was -1.52 / +2.05: the rushed hitter), Command -0.95 / +1.42 (-0.89 / +1.26), the grades -1.62 / +3.08 (-1.59 / +3.86: the skill
  // ladders), Deception -1.99 / +2.34; the rest within noise.
  const WORTH = {
    pa: 38.543,
    hit: {
      contact: [[20, -0.2946], [30, -0.1975], [40, -0.1052], [50, -0.0498], [60, 0], [70, 0.0526], [80, 0.0983], [91.25, 0.1743], [108.8, 0.3391]],
      timing: [[20, -0.1451], [30, -0.1068], [40, -0.0687], [50, -0.0351], [60, 0], [70, 0.0346], [80, 0.0706], [91.25, 0.1102], [108.8, 0.1724]],
      launch: [[20, -0.1294], [30, -0.0949], [40, -0.065], [50, -0.0338], [60, 0], [70, 0.032], [80, 0.0615], [91.25, 0.0927], [108.8, 0.1567]],
      rawPower: [[20, -0.2409], [30, -0.1968], [40, -0.1269], [50, -0.0491], [60, 0], [70, 0.0514], [80, 0.1167], [91.25, 0.154], [108.8, 0.2001]],
      recognition: [[20, -0.3097], [30, -0.2216], [40, -0.1432], [50, -0.0699], [60, 0], [70, 0.0583], [80, 0.1027], [91.25, 0.1295], [108.8, 0.1525]],
      discipline: [[20, -0.1948], [30, -0.1466], [40, -0.0937], [50, -0.0452], [60, 0], [70, 0.0359], [80, 0.0772], [91.25, 0.124], [108.8, 0.1821]],
      baserunning: [[20, -0.0806], [30, -0.0557], [40, -0.0375], [50, -0.0201], [60, 0], [70, 0.0266], [80, 0.0387], [91.25, 0.0558], [108.8, 0.0741]],
      speed: [[20, -0.1295], [30, -0.0926], [40, -0.0611], [50, -0.0243], [60, 0], [70, 0.0219], [80, 0.0603], [91.25, 0.0756], [108.8, 0.0934]]
    },
    pit: {
      velocity: [[20, -2.0095], [30, -1.2911], [40, -0.7418], [50, -0.3774], [60, 0], [70, 0.4357], [80, 1.0347], [91.25, 1.4505], [108.8, 2.147]],
      command: [[20, -0.947], [30, -0.6183], [40, -0.3247], [50, -0.1692], [60, 0], [70, 0.4147], [80, 0.6201], [91.25, 0.8989], [108.8, 1.4242]],
      deception: [[20, -1.9861], [30, -1.5857], [40, -1.0819], [50, -0.5128], [60, 0], [70, 0.4994], [80, 0.9695], [91.25, 1.4734], [108.8, 2.3347]],
      grade: [[20, -1.6195], [30, -1.4472], [40, -1.0215], [50, -0.4873], [60, 0], [70, 0.6406], [80, 1.544], [90.75, 2.2176], [101.4, 3.08]]
    },
    fld: {
      speed: [[20, -0.48], [30, -0.2988], [40, -0.2075], [50, -0.0754], [60, 0], [70, 0.056], [80, 0.1338], [91.25, 0.1793], [108.8, 0.2157]],
      range: [[20, -0.7463], [30, -0.5534], [40, -0.3688], [50, -0.1889], [60, 0], [70, 0.2026], [80, 0.3875], [91.25, 0.5893], [108.8, 0.8808]],
      hands: [[20, -0.617], [30, -0.475], [40, -0.3313], [50, -0.1707], [60, 0], [70, 0.144], [80, 0.2993], [91.25, 0.4499], [108.8, 0.7306]],
      arm: [[20, -0.617], [30, -0.4652], [40, -0.3382], [50, -0.1426], [60, 0], [70, 0.1518], [80, 0.3289], [91.25, 0.4458], [108.8, 0.5285]]
    },
    pos: {
      range: { C: 0.001, '1B': 0.074, '2B': 0.172, '3B': 0.104, SS: 0.148, LF: 0.163, CF: 0.184, RF: 0.161 },
      hands: { C: 0.28, '1B': 0.053, '2B': 0.143, '3B': 0.141, SS: 0.226, LF: 0.044, CF: 0.056, RF: 0.04 },
      arm: { C: 0.335, '1B': 0.015, '2B': 0.064, '3B': 0.076, SS: 0.135, LF: 0.112, CF: 0.152, RF: 0.111 },
      speed: { C: 0.001, '1B': 0.004, '2B': 0.11, '3B': 0.025, SS: 0.042, LF: 0.225, CF: 0.33, RF: 0.268 }
    },
    framing: [[20, -0.1249], [30, -0.0966], [40, -0.0618], [50, -0.0258], [60, 0], [70, 0.0313], [80, 0.0665], [91.25, 0.1145], [108.8, 0.1677]]
  };

  const SEASON = {
    games: 155,             // a regular's games (about 650 plate appearances)
    starts: 32,             // a starter's starts
    reliefInnings: 65,      // a reliever's innings (MLB's regular relievers about 60-70)
    bfPerInning: 4.3,       // batters faced an inning (the league's 38.5 plate appearances a team-game over 8.9 innings)
    // A starter's innings a start by Stamina (after the curve), measured by tools/overall.js --part=stamina (Session 29:
    // 500 games a level; 63 / 75 / 87 / 95 / 100 pitches at 30 / 40 / 60 / 80 / 99, Session 16's ladder).
    inningsPerStart: [[20, 1.371], [25, 2.555], [30, 3.727], [40, 4.432], [50, 4.927], [60, 5.185], [70, 5.369], [80, 5.618], [91.25, 5.833], [108.8, 5.917]],
    runsPerWin: 10,         // FanGraphs' rule at the league's 4.7 runs a game
    points: 6,              // overall points a win
    regularWins: 2,         // an average regular's (or starter's) wins above replacement: the overall's 50
    reliefShare: 0.25       // a reliever's replacement level a inning, as a share of a starter's (FanGraphs: .470 against .380)
  };

  // A starter's pace (Session 36, M2 step 2.1g item 6, C3, owner's choice: Command pays in innings; every number Claude's
  // default): his innings are his Stamina's pitches a start over his own pitches an inning, not 4.3 batters an inning for
  // everyone. pitchesPerStart by Stamina (after the curve) from tools/overall.js --part=stamina (average teams); his pitches a
  // batter (ppa) and outs a batter (opa) are the league's at 60 plus each rating's change, read at his ratings as WORTH is
  // (the grades: each pitch's by the Arsenal's weights), from the same replays (tools/overall.js --part=worth, a whole staff
  // at each level). So a sharp pitcher (fewer pitches a batter, fewer baserunners) goes deeper on the same pitch count, a
  // strikeout pitcher's longer at-bats cost him some. null: the old way (inningsPerStart and bfPerInning).
  // Measured in Session 36 (tools/overall.js --part=worth --only=pit, 1,500 games of plate appearances, seed 1; --part=stamina, 500
  // games a level): an average starter 86.9 pitches a start, 3.907 pitches and 0.686 outs a batter (5.69 pitches an out); at Command
  // 80 / 99 5.31 / 4.92 pitches an out, Velocity 80 5.75, Deception 80 5.52, every grade 80 5.38.
  const PACE = {
    pitchesPerStart: [[20, 22.71], [25, 43.388], [30, 62.896], [40, 75.422], [50, 82.882], [60, 86.888], [70, 90.37], [80, 94.114], [91.25, 97.078], [108.8, 99.158]],
    ppa: 3.9072, opa: 0.6864,
    dppa: {velocity: [[20,-0.4621], [30,-0.2848], [40,-0.1668], [50,-0.0672], [60,0], [70,0.074], [80,0.1778], [91.25,0.249], [108.8,0.3469]], command: [[20,0.1656], [30,0.1131], [40,0.0657], [50,0.03], [60,0], [70,-0.0591], [80,-0.1248], [91.25,-0.186], [108.8,-0.2668]], deception: [[20,-0.0287], [30,-0.0251], [40,-0.0172], [50,-0.0097], [60,0], [70,0.0071], [80,0.0146], [91.25,0.0241], [108.8,0.0372]], grade: [[20,-0.1905], [30,-0.163], [40,-0.1001], [50,-0.0399], [60,0], [70,0.0137], [80,0.0281], [90.75,0.034], [101.4,0.0532]]},
    dopa: {velocity: [[20,-0.0542], [30,-0.034], [40,-0.0197], [50,-0.0095], [60,0], [70,0.0095], [80,0.0246], [91.25,0.0359], [108.8,0.0531]], command: [[20,-0.0503], [30,-0.0317], [40,-0.0173], [50,-0.0081], [60,0], [70,0.0149], [80,0.0254], [91.25,0.0365], [108.8,0.0539]], deception: [[20,-0.05], [30,-0.0403], [40,-0.0274], [50,-0.0129], [60,0], [70,0.0124], [80,0.0246], [91.25,0.038], [108.8,0.0596]], grade: [[20,-0.0435], [30,-0.0392], [40,-0.0282], [50,-0.0136], [60,0], [70,0.0189], [80,0.0461], [90.75,0.0663], [101.4,0.0907]]}
  };

  // The Arsenal: each pitch weighted by how often he throws it, as the CPU picks pitches (B3.tune.CPU.pitch: its type's
  // usual share, more for a better grade, fastballs two balls behind, the put-away pitch with two strikes), with two-strike
  // pitches counting twoStrike times as much (a grade's whiffs there are strikeouts; the replays can't tell 1 from 3, so it
  // is a light lean toward the put-away pitch). kinds: the share of pitches thrown in a normal count, two balls ahead of the
  // strikes and with two strikes (tools/overall.js --part=arsenal, average teams). For the overall (not the Arsenal number,
  // which is grades only), his grades' runs are scaled by `scale` and each pitch adds its type's value (`types`, runs a
  // team-game for a whole staff throwing only that type, against the generated arsenals' mean): both fitted on replays of
  // generated arsenals (tools/overall.js --part=arsenal), since the pitch type stays the main driver (DESIGN.md section 10).
  const ARSENAL = {
    twoStrike: 1.5,
    kinds: [0.631, 0.070, 0.299],
    // Session 29's fit (60 generated arsenals, 121 replayed conditions): whole arsenals r 0.991, rms 0.105 runs (grades alone
    // r 0.79: the types alone spread 0.34 runs, the grades 0.72); was scale 0.937, types FF -1.136, SI -0.141, FC 0.028,
    // SL 0.967, CU 1.445, CH 0.71, FS 1.155. Session 30's, after the pitching balance (the same 60 arsenals): r 0.981, rms
    // 0.145 (grades alone r 0.80; the grades spread 0.63 runs, the types 0.35).
    // Session 31, after Velocity's change and the grades' lean against it (the same 60 arsenals): r 0.985, rms 0.128 (grades
    // alone r 0.83; the grades spread 0.68 runs, the types 0.32); was scale 0.882, types FF -1.164, SI -0.293, FC 0.177, SL 0.907,
    // CU 1.411, CH 0.802, FS 1.06.
    // Session 34, after step 2.1e (40 generated arsenals, 81 replayed conditions; the pitches by count kind 63.4 / 7.2 / 29.4%): whole
    // arsenals r 0.978, rms 0.135 (the old formula r 0.972; grades alone r 0.81); was scale 0.975, types FF -1.126, SI -0.337, FC
    // 0.249, SL 0.853, CU 1.383, CH 0.863, FS 1.043 (the curve's and the change-up's lower now: MLB's mix and the change-up's gap).
    // Session 36, after step 2.1g (the same 40 arsenals, 81 conditions; 63.5 / 7.1 / 29.4%): whole arsenals r 0.968, rms 0.137 (the
    // old formula r 0.962; grades alone r 0.74, the grades' spread narrower on the skill ladders); was scale 1.017, types FF -1.209,
    // SI -0.107, FC 0.117, SL 0.941, CU 0.834, CH 0.725, FS 0.819.
    scale: 0.884,
    types: { FF: -1.261, SI: -0.02, FC: 0.318, SL: 0.901, CU: 0.671, CH: 0.632, FS: 1.013 },
    groups: { fastball: ['FF', 'SI', 'FC'], breaking: ['SL', 'CU'], offspeed: ['CH', 'FS'] }
  };

  // The league's average players (tools/overall.js --part=base: the mean of a large generated league, B3.players): a
  // regular's runs a team-game at each position, and a starter's runs for a whole staff of him, both against an all-60
  // player. Each is the overall's 50, so an average regular at his position and an average starter are 50. Session 29: 4,000
  // organizations (standard errors about 0.002 runs a hitter, 0.006 a staff: a fifth of an overall point or less). A
  // position's mean carries its leans (a center fielder's Speed 74 is worth +0.04 runs a game, a catcher's Speed 50 and Raw
  // Power 57 cost about as much): that is the positional adjustment. The starter's +0.57 is the average generated arsenal's
  // worth (a pitcher throws his better pitches more, and the grades' table is steeper above 60 than below). Session 30, after the
  // pitching balance (the same 4,000 organizations): the starter's +0.42 (was +0.57: the grades' table is less steep above 60
  // and the fit's scale smaller); the regulars' within about 0.01 runs of Session 29's.
  // Session 31 (owner's choices: relievers on a scale of their own, the Arsenal re-centered to 60): rel, the league's average
  // reliever (the squads' eight bullpen arms) for a whole staff of him; arsenal, the league's mean raw Arsenal numbers (every
  // starter and reliever; a group among those who throw it) minus 60, taken off so the average pitcher reads 60.
  // Session 31, after Velocity's change and the generator's new links (the same 4,000 organizations): the starter's +0.40, the
  // average reliever's +0.40 (he throws harder, and his arsenal is smaller); the raw Arsenal averages 63.6.
  // Session 33, after step 2.1d's hitting changes and the new WORTH table (the same 4,000 organizations): the starter's +0.47, the
  // average reliever's +0.48 (both +0.07: the hitters' level and the pitchers' re-measured worth); the regulars within 0.02 runs.
  // Session 34, after step 2.1e's pitching changes, the level and the new WORTH and ARSENAL (the same 4,000 organizations): the
  // starter's +0.42, the average reliever's +0.47 (were +0.47 and +0.48 in Session 33; +0.36 / +0.40 in this session's interim run
  // after item 5); the regulars within 0.01 runs.
  // Session 36, after step 2.1g and the new WORTH and ARSENAL (the same 4,000 organizations): the starter's +0.33, the average
  // reliever's +0.42 (were +0.42 / +0.47: the grades' narrower ladders and the eased lean against Velocity); the regulars within 0.01.
  const BASE = { hit: { C: -0.0556, '1B': -0.0133, '2B': -0.0225, '3B': -0.013, SS: -0.01, LF: -0.0054, CF: 0.0424, RF: 0.0047, DH: -0.0171 }, pit: 0.3327,
    rel: 0.4195, arsenal: { arsenal: 2.76, fastball: 0.99, breaking: 0.69, offspeed: 0.42 } };

  const HIT = ['contact', 'timing', 'launch', 'rawPower', 'recognition', 'discipline'];
  const PIT = ['velocity', 'command', 'deception'];
  const FLD = ['range', 'hands', 'arm'];
  const FAST = { FF: true, SI: true, FC: true };

  function fail(msg) { throw new Error('B3.overall: ' + msg); }
  function W() { if (!B3.overall.WORTH) fail('the WORTH table is missing (node tools/overall.js --part=worth)'); return B3.overall.WORTH; }

  // A table's value at x: straight lines between its rows, and past its ends the end rows' slope.
  function at(table, x) {
    let i = 1;
    while (i < table.length - 1 && x > table[i][0]) i++;
    const a = table[i - 1], b = table[i];
    return a[1] + (b[1] - a[1]) * (x - a[0]) / (b[0] - a[0]);
  }
  // The x where a rising table reaches y (the inverse of at).
  function inv(table, y) {
    let i = 1;
    while (i < table.length - 1 && y > table[i][1]) i++;
    const a = table[i - 1], b = table[i];
    return a[0] + (b[0] - a[0]) * (y - a[1]) / (b[1] - a[1]);
  }
  function clip(x) { return Math.max(20, Math.min(99, Math.round(x))); }
  function isPitcher(p) { return Array.isArray(p.pitches) && p.pitches.length > 0; }

  // ---- The Arsenal ----
  // Each pitch's weight: his chance to throw it in each kind of count, the kinds by their share of pitches and weight.
  // { type: weight }, adding to 1.
  function weights(p, twoStrike, e) {
    if (!isPitcher(p)) return {};
    e = e || B3.ratings.effective(p);
    const P = B3.tune.CPU.pitch, A = ARSENAL;
    const ts = twoStrike === undefined ? A.twoStrike : twoStrike;
    const mult = {};
    for (const t of p.pitches) mult[t] = B3.ratings.gradeMult(t, e.grades[t]);
    const share = (kind) => {
      const x = p.pitches.map((t) => {
        let v = (P.use[t] || 1) * B3.ratings.usePull(t, mult[t]);
        if (kind === 1 && FAST[t]) v *= P.behind;
        if (kind === 2 && t === e.putAway) v *= P.putAway;
        return v;
      });
      const s = x.reduce((a, b) => a + b, 0);
      return x.map((v) => v / s);
    };
    const kw = [A.kinds[0], A.kinds[1], A.kinds[2] * ts];
    const tot = kw[0] + kw[1] + kw[2];
    const sh = [share(0), share(1), share(2)];
    const w = {};
    p.pitches.forEach((t, i) => { w[t] = (kw[0] * sh[0][i] + kw[1] * sh[1][i] + kw[2] * sh[2][i]) / tot; });
    return w;
  }

  // His grades' worth: runs a team-game for a whole staff of him, against every grade at 60 (o.twoStrike, o.scale: for tools).
  function gradeRuns(p, o) {
    if (!isPitcher(p)) return 0;
    const e = B3.ratings.effective(p), w = weights(p, o && o.twoStrike, e), G = W().pit.grade;
    let v = 0;
    for (const t of p.pitches) v += w[t] * at(G, e.grades[t]);
    return v * (o && o.scale !== undefined ? o.scale : ARSENAL.scale);
  }

  // His whole arsenal's worth for the overall: his grades' runs plus his pitch types' values.
  function arsenalRuns(p, o) {
    if (!isPitcher(p)) return 0;
    const e = B3.ratings.effective(p), w = weights(p, o && o.twoStrike, e);
    let v = gradeRuns(p, o);
    for (const t of p.pitches) v += w[t] * (ARSENAL.types[t] || 0);
    return v;
  }

  // The rated grade whose whole arsenal at it (a 5-pitch arsenal, through the curve and the cap) reads x points: so an
  // Arsenal number is a grade, the one that on every pitch would be worth the same.
  let gradeOfEff = null;
  function ratedGrade(x) {
    if (!gradeOfEff) {
      gradeOfEff = [];
      for (let L = 20; L <= 99; L++) {
        const q = { pitches: ['FF', 'SI', 'SL', 'CH', 'CU'], arsenal: {}, ratings: {} };
        for (const t of q.pitches) q.arsenal[t] = { grade: L, shape: 0 };
        const e = B3.ratings.effective(q);
        gradeOfEff.push([q.pitches.reduce((s, t) => s + e.grades[t], 0) / q.pitches.length, L]);
      }
    }
    return at(gradeOfEff, x);
  }

  // raw: the numbers before the league's shift and unrounded (tools/overall.js --part=base measures the shift from them).
  function arsenal(p, raw) {
    if (!isPitcher(p)) return { arsenal: null, fastball: null, breaking: null, offspeed: null };
    const e = B3.ratings.effective(p), w = weights(p, undefined, e), G = W().pit.grade, shift = (base().arsenal || {});
    const num = (types, k) => {
      const list = p.pitches.filter((t) => !types || types.indexOf(t) >= 0);
      if (!list.length) return null;
      let v = 0, s = 0;
      for (const t of list) { v += w[t] * at(G, e.grades[t]); s += w[t]; }
      const x = ratedGrade(inv(G, v / s));
      return raw ? x : clip(x - (shift[k] || 0));
    };
    const A = ARSENAL.groups;
    return { arsenal: num(null, 'arsenal'), fastball: num(A.fastball, 'fastball'), breaking: num(A.breaking, 'breaking'), offspeed: num(A.offspeed, 'offspeed') };
  }

  // ---- Hitters ----
  // Runs a team-game against an all-60 player in his slot, by part.
  function hitterParts(p, pos) {
    const T = W(), e = B3.ratings.effective(p), out = {};
    for (const k of HIT) out[k] = at(T.hit[k], e[k]);
    out.baserunning = at(T.hit.baserunning, e.baserunning);
    out.speed = at(T.hit.speed, e.speed);
    if (pos !== 'DH') {
      for (const k of FLD) out[k] = T.pos[k][pos] * at(T.fld[k], e[k]);
      out.speed += T.pos.speed[pos] * at(T.fld.speed, e.speed);
      if (pos === 'C') out.framing = at(T.framing, e.framing);
    }
    return out;
  }
  function sum(o) { let s = 0; for (const k in o) s += o[k]; return s; }

  function base() { if (!B3.overall.BASE) fail('the BASE table is missing (node tools/overall.js --part=base)'); return B3.overall.BASE; }

  function hitter(p, opts) {
    const pos = (opts && opts.pos) || p.pos;
    if (!pos || pos === 'P' || B3.data.LINEUP_POS.indexOf(pos) < 0) fail((p.id || 'player') + ': a hitter needs a lineup position, not ' + pos);
    const S = SEASON, parts = hitterParts(p, pos), perGame = sum(parts);
    const runs = S.games * (perGame - base().hit[pos]);
    const war = S.regularWins + runs / S.runsPerWin;
    const seasonParts = {};
    for (const k in parts) seasonParts[k] = S.games * parts[k];
    return { overall: clip(50 + S.points * (war - S.regularWins)), war: war, runs: runs, perGame: perGame, parts: seasonParts, pos: pos };
  }

  // ---- Pitchers ----
  function roleOf(p, opts) {
    const r = (opts && opts.role) || p.role;
    if (r) return r === 'SP' ? 'SP' : 'RP';
    return p.ratings && p.ratings.stamina >= 40 ? 'SP' : 'RP';
  }

  // His pace (Session 36, C3): { ppa, opa } his pitches and outs a batter faced (PACE above).
  function pace(p, e) {
    const P = B3.overall.PACE;
    let ppa = P.ppa, opa = P.opa;
    for (const k of PIT) { ppa += at(P.dppa[k], e[k]); opa += at(P.dopa[k], e[k]); }
    const w = weights(p, undefined, e);
    let wp = 0, wo = 0, ws = 0;
    for (const t of p.pitches) { wp += w[t] * at(P.dppa.grade, e.grades[t]); wo += w[t] * at(P.dopa.grade, e.grades[t]); ws += w[t]; }
    return { ppa: ppa + wp / ws, opa: opa + wo / ws };
  }

  function pitcher(p, opts) {
    const T = W(), S = SEASON, e = B3.ratings.effective(p), role = roleOf(p, opts), P = B3.overall.PACE;
    const parts = {};
    for (const k of PIT) parts[k] = at(T.pit[k], e[k]);
    parts.arsenal = arsenalRuns(p);
    const staffRuns = sum(parts), perBF = (staffRuns - base().pit) / T.pa;
    // Wins above replacement: his batters times his runs saved a batter, plus his innings at replacement's gap
    // (an average starter's season is regularWins). From Session 36 (C3) a starter's batters are his Stamina's pitches over his
    // pitches a batter, and his innings those batters' outs (his pace); ipAvg is the same Stamina at the league's pace.
    let ip0, bf0, ip, ipAvg, bf, pc = null;
    if (P) {
      bf0 = S.starts * at(P.pitchesPerStart, 60) / P.ppa;
      ip0 = bf0 * P.opa / 3;
      if (role === 'SP') {
        pc = pace(p, e);
        bf = S.starts * at(P.pitchesPerStart, e.stamina) / pc.ppa;
        ip = bf * pc.opa / 3;
        ipAvg = S.starts * at(P.pitchesPerStart, e.stamina) * P.opa / (3 * P.ppa);
      }
    } else {
      ip0 = S.starts * at(S.inningsPerStart, 60);
      bf0 = ip0 * S.bfPerInning;
      if (role === 'SP') { ip = ipAvg = S.starts * at(S.inningsPerStart, e.stamina); bf = ip * S.bfPerInning; }
    }
    if (role !== 'SP') { ip = ipAvg = S.reliefInnings; bf = ip * S.bfPerInning; }
    const repSP = S.regularWins * S.runsPerWin / ip0;
    const rep = role === 'SP' ? repSP * ip : repSP * S.reliefShare * ip;
    const war = (bf * perBF + rep) / S.runsPerWin;
    const seasonParts = {};
    for (const k in parts) seasonParts[k] = bf * parts[k] / T.pa;
    seasonParts.league = -bf * base().pit / T.pa; // the league's average starter's runs, taken off so he is 50
    seasonParts.stamina = role === 'SP' ? repSP * (ipAvg - ip0) : 0;
    seasonParts.pace = role === 'SP' ? repSP * (ip - ipAvg) : 0; // Session 36 (C3): his own pace's innings at replacement's gap
    // A reliever's overall is on a scale of his own (owner's choice, Session 31): his runs saved a batter against the league's
    // average reliever, over an average starter's batters, at the starters' points a win. So a reliever's 70 pitches like a
    // starter's 70 a batter, and the league's average reliever is 50; his real wins (war) stay for team strength.
    const overall = role === 'SP' ? 50 + S.points * (war - S.regularWins)
      : 50 + S.points * bf0 * (staffRuns - base().rel) / T.pa / S.runsPerWin;
    return { overall: clip(overall), war: war, runs: S.runsPerWin * (war - S.regularWins), staffRuns: staffRuns,
      perBF: perBF, innings: ip, batters: bf, pace: pc, parts: seasonParts, role: role, scale: role === 'SP' ? 'wins' : 'relief' };
  }

  function detail(p, opts) {
    if (!p || typeof p !== 'object') fail('a player is needed');
    return isPitcher(p) ? pitcher(p, opts) : hitter(p, opts);
  }

  function of(p, opts) { return detail(p, opts).overall; }

  // His runs against an all-60 player, before the league's baseline: a hitter's runs a team-game in his slot, a pitcher's
  // for a whole staff of him (what BASE averages; tools/overall.js --part=base and --part=check).
  function raw(p, opts) {
    if (isPitcher(p)) {
      let v = arsenalRuns(p);
      const e = B3.ratings.effective(p);
      for (const k of PIT) v += at(W().pit[k], e[k]);
      return v;
    }
    return sum(hitterParts(p, (opts && opts.pos) || p.pos));
  }

  function potential(p, which) {
    const pot = p.potential || {};
    const d = which === 'hidden' ? pot.hidden : pot.shown;
    if (typeof d !== 'number' || d === 0) return of(p);
    const q = Object.assign({}, p, { ratings: {} });
    for (const k in p.ratings || {}) q.ratings[k] = clip(p.ratings[k] + d);
    if (isPitcher(p)) {
      q.arsenal = {};
      for (const t of p.pitches) q.arsenal[t] = Object.assign({}, p.arsenal[t], { grade: clip(((p.arsenal[t] || {}).grade || 60) + d) });
    }
    return of(q);
  }

  B3.overall = { of: of, detail: detail, arsenal: arsenal, arsenalRuns: arsenalRuns, gradeRuns: gradeRuns, weights: weights, raw: raw,
    potential: potential, pace: pace, WORTH: WORTH, BASE: BASE, SEASON: SEASON, ARSENAL: ARSENAL, PACE: PACE };
})(typeof globalThis !== 'undefined' ? globalThis : this);
