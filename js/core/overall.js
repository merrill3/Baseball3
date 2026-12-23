// The overall and the Arsenal numbers (M2 step 2.1a task 3, Session 29). Logic file: no DOM. The owner's choices it
// follows (DESIGN.md sections 5 and 10): the overall tracks value (WAR) by position, on the 20-99 scale (about 50 an
// average regular, 70 and up an all-star, 80 and up an MVP type), weighting each rating by its measured worth, so a
// player's strengths drive it; one Arsenal number on the ratings' scale (his pitches' Mastery, their grades until R2.0b, combined by worth, weighted toward his
// best, the put-away pitch counting most) plus numbers for his fastballs, breaking balls and off-speed pitches. Every
// number below and the way they combine are Claude's defaults (DESIGN.md section 10, "The overall").
//
//   B3.overall.of(player, opts)          his overall, 20-99 (a whole number). opts (optional): pos (a hitter's position;
//                                        default player.pos), role ('SP' or 'RP' for a pitcher; default from player.role)
//   B3.overall.detail(player, opts)      { overall, war, runs, parts, perGame | staffRuns, ... }: runs above an average
//                                        player at his position over a full season, wins above replacement, and each
//                                        rating's share of the runs (see below)
//   B3.overall.arsenal(player)           { arsenal, fastball, breaking, offspeed }: 20-99, null for a group he doesn't throw;
//                                        the league's average pitcher reads 50 (Session 31's 60, before R2.0a's 50 anchor)
//   B3.overall.arsenalRuns(player)      his arsenal's worth for the overall, runs a team-game for a whole staff of him
//                                        (his Mastery's runs and his pitch types' values); masteryRuns(player) the Mastery part,
//                                        weights(player) each pitch's weight (tools/overall.js fits and checks them)
//   B3.overall.potential(player, which)  the overall his potential leads to: every rating moved by his potential points
//                                        (which: 'shown', the default, or 'hidden')
//   B3.overall.pace(player, e)           { ppa, opa }: a pitcher's pitches and outs a batter (Session 36, C3; needs PACE)
//   B3.overall.WORTH, BASE, SEASON, ARSENAL, PACE   the tables and numbers below
//
// How: each rating's worth is measured in the game's own replays (tools/overall.js --part=worth, as the equal-value check:
// one rating moved from 20 to 99, everyone else at the average) and read here at his rating after the top-end curve, the pair
// synergies and the combination cap (B3.ratings.effective), so those count too. A hitter's runs a team-game are his
// hitting, running and (by position) fielding; a pitcher's are a whole staff of him, per batter faced, times a season's
// batters (a starter's from his Stamina). Runs above his position's average over a season, plus an average regular's
// 2 wins above replacement, become the overall at 6 points a win: 2 wins is 50, about 5.3 is 70, 7 is 80.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // Each rating's run value against the average (B3.ratings.AVG), measured by tools/overall.js --part=worth: [points after the
  // curve, runs a team-game]; past the ends, the end rows' slope (R2.0b: a row at 1 on the 10-20 line extended, a placeholder,
  // Claude's default). R2.0a (the 50 anchor, Dec 11, 2026): every table's points moved down 10 (a pure relabel); the
  // history notes in this file quote ratings on the old 60-anchored scale (subtract 10 for today's). SEASON.inningsPerStart
  // and PACE.pitchesPerStart are by Stamina, 10 lower from R2.0b (it kept its own scale through R2.0a), flat below 10 (R2.0b, Claude's default). hit: one hitter (a lineup's / 9; speed is his running); pit: a whole staff of him (runs saved; grade is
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
  // Session 37, after step 2.1h (the same 1,500 games, 116,899 replayed per condition; hit batters, the less lively ball and
  // contact quality from Contact to Timing): Contact -0.235 / +0.197 one hitter at 20 / 99 (was -0.295 / +0.339), Timing -0.165 /
  // +0.217 (-0.145 / +0.172), Command -1.03 / +1.42 a staff (-0.95 / +1.42), Velocity -2.13 / +2.15; the rest within noise.
  // Session 40, on the 0.980 ball (BALL.live 0.960 -> 0.980, step 2.3; the same 1,500 games, 116,110 replayed per condition):
  // Contact -0.217 / +0.174 one hitter at 20 / 99 (was -0.235 / +0.197), Velocity -1.76 / +2.09 a staff (-2.13 / +2.15),
  // Deception -1.84 / +2.20; the rest within noise or a few percent smaller (more runs a game, so each run a little cheaper).
  const WORTH = {
    pa: 38.64,
    hit: {
      // R2.0b (owner's choice, spec 6.1): Barrel takes Contact's and Timing's tables added together (so a player's Overall is
      // unchanged when Contact = Timing); R2.4 re-prices it. Contact's was [[1, -0.2836], [10, -0.2169], [20, -0.1428], [30, -0.0723], [40, -0.0347], [50, 0], [60, 0.0245], [70, 0.0522], [81.25, 0.0951], [98.8, 0.1736]],
      // Timing's [[1, -0.1916], [10, -0.1583], [20, -0.1213], [30, -0.0766], [40, -0.0394], [50, 0], [60, 0.0387], [70, 0.0809], [81.25, 0.1154], [98.8, 0.1818]].
      barrel: [[1, -0.4752], [10, -0.3752], [20, -0.2641], [30, -0.1489], [40, -0.0741], [50, 0], [60, 0.0632], [70, 0.1331], [81.25, 0.2105], [98.8, 0.3554]],
      launch: [[1, -0.1506], [10, -0.127], [20, -0.1008], [30, -0.0685], [40, -0.0344], [50, 0], [60, 0.0334], [70, 0.06], [81.25, 0.0843], [98.8, 0.1501]],
      rawPower: [[1, -0.2458], [10, -0.2174], [20, -0.1858], [30, -0.1209], [40, -0.0503], [50, 0], [60, 0.0426], [70, 0.097], [81.25, 0.1344], [98.8, 0.1892]],
      vision: [[1, -0.3716], [10, -0.2974], [20, -0.2149], [30, -0.1482], [40, -0.0712], [50, 0], [60, 0.0502], [70, 0.0964], [81.25, 0.1226], [98.8, 0.1481]],
      discipline: [[1, -0.2427], [10, -0.1979], [20, -0.1481], [30, -0.0981], [40, -0.0469], [50, 0], [60, 0.0405], [70, 0.0816], [81.25, 0.1276], [98.8, 0.1833]],
      baserunning: [[1, -0.0833], [10, -0.0668], [20, -0.0485], [30, -0.0339], [40, -0.0117], [50, 0], [60, 0.0196], [70, 0.0392], [81.25, 0.0619], [98.8, 0.0811]],
      speed: [[1, -0.1554], [10, -0.1206], [20, -0.0819], [30, -0.0578], [40, -0.0208], [50, 0], [60, 0.0195], [70, 0.0615], [81.25, 0.0761], [98.8, 0.0946]]
    },
    pit: {
      velocity: [[1, -2.35], [10, -1.7599], [20, -1.1042], [30, -0.6494], [40, -0.3278], [50, 0], [60, 0.3823], [70, 1.0523], [81.25, 1.4956], [98.8, 2.0948]],
      command: [[1, -1.4617], [10, -1.0705], [20, -0.6358], [30, -0.356], [40, -0.1594], [50, 0], [60, 0.3147], [70, 0.6027], [81.25, 0.887], [98.8, 1.4431]],
      mastery: [[1, -1.6006], [10, -1.4658], [20, -1.316], [30, -0.9408], [40, -0.4446], [50, 0], [60, 0.658], [70, 1.4498], [80.75, 2.1497], [91.4, 2.9472]]
    },
    fld: {
      speed: [[1, -0.6064], [10, -0.4476], [20, -0.2711], [30, -0.1777], [40, -0.0549], [50, 0], [60, 0.0442], [70, 0.1363], [81.25, 0.1721], [98.8, 0.197]],
      range: [[1, -0.9311], [10, -0.7547], [20, -0.5587], [30, -0.355], [40, -0.17], [50, 0], [60, 0.1799], [70, 0.3638], [81.25, 0.5617], [98.8, 0.8612]],
      hands: [[1, -0.7245], [10, -0.5683], [20, -0.3947], [30, -0.2694], [40, -0.1285], [50, 0], [60, 0.1036], [70, 0.2327], [81.25, 0.4365], [98.8, 0.6284]],
      arm: [[1, -0.6593], [10, -0.5475], [20, -0.4233], [30, -0.3241], [40, -0.1173], [50, 0], [60, 0.1213], [70, 0.2611], [81.25, 0.3452], [98.8, 0.4542]]
    },
    pos: {
      range: { C: 0.002, '1B': 0.067, '2B': 0.167, '3B': 0.098, SS: 0.157, LF: 0.164, CF: 0.177, RF: 0.157 },
      hands: { C: 0.128, '1B': 0.066, '2B': 0.186, '3B': 0.159, SS: 0.275, LF: 0.04, CF: 0.08, RF: 0.052 },
      arm: { C: 0.24, '1B': 0.014, '2B': 0.075, '3B': 0.085, SS: 0.164, LF: 0.111, CF: 0.18, RF: 0.12 },
      speed: { C: 0, '1B': -0.002, '2B': 0.109, '3B': 0.005, SS: 0.076, LF: 0.221, CF: 0.332, RF: 0.242 }
    },
    framing: [[1, -0.1493], [10, -0.1291], [20, -0.1067], [30, -0.0727], [40, -0.0351], [50, 0], [60, 0.035], [70, 0.0652], [81.25, 0.1094], [98.8, 0.1749]]
  };

  const SEASON = {
    games: 155,             // a regular's games (about 650 plate appearances)
    starts: 32,             // a starter's starts
    reliefInnings: 65,      // a reliever's innings (MLB's regular relievers about 60-70)
    bfPerInning: 4.3,       // batters faced an inning (the league's 38.5 plate appearances a team-game over 8.9 innings)
    // A starter's innings a start by Stamina (after the curve), measured by tools/overall.js --part=stamina (Session 29:
    // 500 games a level; 63 / 75 / 87 / 95 / 100 pitches at 30 / 40 / 60 / 80 / 99, Session 16's ladder).
    inningsPerStart: [[1, 1.305], [10, 1.305], [15, 2.546], [20, 3.703], [30, 4.479], [40, 4.92], [50, 5.151], [60, 5.384], [70, 5.635], [81.25, 5.749], [98.8, 5.879]],
    runsPerWin: 10,         // FanGraphs' rule at the league's 4.7 runs a game
    points: 6,              // overall points a win
    regularWins: 2,         // an average regular's (or starter's) wins above replacement: the overall's 50
    reliefShare: 0.25       // a reliever's replacement level a inning, as a share of a starter's (FanGraphs: .470 against .380)
  };

  // A starter's pace (Session 36, M2 step 2.1g item 6, C3, owner's choice: Command pays in innings; every number Claude's
  // default): his innings are his Stamina's pitches a start over his own pitches an inning, not 4.3 batters an inning for
  // everyone. pitchesPerStart by Stamina (after the curve) from tools/overall.js --part=stamina (average teams); his pitches a
  // batter (ppa) and outs a batter (opa) are the league's at the average plus each rating's change, read at his ratings as WORTH is
  // (the grades: each pitch's by the Arsenal's weights), from the same replays (tools/overall.js --part=worth, a whole staff
  // at each level). So a sharp pitcher (fewer pitches a batter, fewer baserunners) goes deeper on the same pitch count, a
  // strikeout pitcher's longer at-bats cost him some. null: the old way (inningsPerStart and bfPerInning).
  // Measured in Session 36 (tools/overall.js --part=worth --only=pit, 1,500 games of plate appearances, seed 1; --part=stamina, 500
  // games a level): an average starter 86.9 pitches a start, 3.907 pitches and 0.686 outs a batter (5.69 pitches an out); at Command
  // 80 / 99 5.31 / 4.92 pitches an out, Velocity 80 5.75, Deception 80 5.52, every grade 80 5.38.
  const PACE = {
    pitchesPerStart: [[1, 22.632], [10, 22.632], [15, 43.284], [20, 62.852], [30, 75.916], [40, 83.14], [50, 86.91], [60, 91.31], [70, 95.482], [81.25, 97.772], [98.8, 99.772]], // Session 40
    ppa: 3.9081, opa: 0.6968,
    dppa: {"velocity":[[1,-0.6237], [10,-0.4604], [20,-0.279], [30,-0.162], [40,-0.0649], [50,0], [60,0.0742], [70,0.1756], [81.25,0.2467], [98.8,0.3353]], "command":[[1,0.1536], [10,0.1238], [20,0.0907], [30,0.056], [40,0.03], [50,0], [60,-0.0551], [70,-0.1085], [81.25,-0.1563], [98.8,-0.2148]], "mastery":[[1,-0.213], [10,-0.1882], [20,-0.1607], [30,-0.1045], [40,-0.0392], [50,0], [60,0.0172], [70,0.0286], [80.75,0.0339], [91.4,0.0464]]},
    dopa: {"velocity":[[1,-0.0636], [10,-0.0467], [20,-0.0279], [30,-0.0171], [40,-0.0089], [50,0], [60,0.0104], [70,0.0269], [81.25,0.0379], [98.8,0.0536]], "command":[[1,-0.0513], [10,-0.0386], [20,-0.0245], [30,-0.0144], [40,-0.0072], [50,0], [60,0.0147], [70,0.0252], [81.25,0.036], [98.8,0.0546]], "mastery":[[1,-0.0415], [10,-0.0382], [20,-0.0345], [30,-0.0235], [40,-0.0116], [50,0], [60,0.0199], [70,0.0436], [80.75,0.0641], [91.4,0.0867]]}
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
    kinds: [0.637, 0.072, 0.291],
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
    // Session 37, after step 2.1h (the same 60 arsenals): r 0.974, rms 0.126 (the old formula 0.965; grades alone r 0.77); was kinds
    // [0.631, 0.070, 0.299], scale 0.884, types FF -1.261, SI -0.02, FC 0.318, SL 0.901, CU 0.671, CH 0.632, FS 1.013.
    // Session 40, on the 0.980 ball (the same 60 arsenals; 63.7 / 7.2 / 29.1%): r 0.963, rms 0.135 (the old formula 0.953; grades
    // alone r 0.79); was kinds [0.637, 0.070, 0.293], scale 0.93, types FF -1.18, SI -0.184, FC 0.386, SL 0.834, CU 0.784, CH 0.686,
    // FS 0.79.
    scale: 0.904,
    types: { FF: -0.983, SI: -0.299, FC: 0.45, SL: 0.781, ST: 0.781, CU: 0.67, CH: 0.612, FS: 0.445 },
    groups: { fastball: ['FF', 'SI', 'FC'], breaking: ['SL', 'ST', 'CU'], offspeed: ['CH', 'FS'] }
  };

  // The league's average players (tools/overall.js --part=base: the mean of a large generated league, B3.players): a
  // regular's runs a team-game at each position, and a starter's runs for a whole staff of him, both against an all-average
  // player. Each is the overall's 50, so an average regular at his position and an average starter are 50. Session 29: 4,000
  // organizations (standard errors about 0.002 runs a hitter, 0.006 a staff: a fifth of an overall point or less). A
  // position's mean carries its leans (a center fielder's Speed 74 is worth +0.04 runs a game, a catcher's Speed 50 and Raw
  // Power 57 cost about as much): that is the positional adjustment. The starter's +0.57 is the average generated arsenal's
  // worth (a pitcher throws his better pitches more, and the grades' table is steeper above 60 than below). Session 30, after the
  // pitching balance (the same 4,000 organizations): the starter's +0.42 (was +0.57: the grades' table is less steep above 60
  // and the fit's scale smaller); the regulars' within about 0.01 runs of Session 29's.
  // Session 31 (owner's choices: relievers on a scale of their own, the Arsenal re-centered to 60): rel, the league's average
  // reliever (the squads' eight bullpen arms) for a whole staff of him; arsenal, the league's mean raw Arsenal numbers (every
  // starter and reliever; a group among those who throw it) minus the average rating (60 then, B3.ratings.AVG now: the
  // shift is the same on either scale), taken off so the average pitcher reads it.
  // Session 31, after Velocity's change and the generator's new links (the same 4,000 organizations): the starter's +0.40, the
  // average reliever's +0.40 (he throws harder, and his arsenal is smaller); the raw Arsenal averages 63.6.
  // Session 33, after step 2.1d's hitting changes and the new WORTH table (the same 4,000 organizations): the starter's +0.47, the
  // average reliever's +0.48 (both +0.07: the hitters' level and the pitchers' re-measured worth); the regulars within 0.02 runs.
  // Session 34, after step 2.1e's pitching changes, the level and the new WORTH and ARSENAL (the same 4,000 organizations): the
  // starter's +0.42, the average reliever's +0.47 (were +0.47 and +0.48 in Session 33; +0.36 / +0.40 in this session's interim run
  // after item 5); the regulars within 0.01 runs.
  // Session 36, after step 2.1g and the new WORTH and ARSENAL (the same 4,000 organizations): the starter's +0.33, the average
  // reliever's +0.42 (were +0.42 / +0.47: the grades' narrower ladders and the eased lean against Velocity); the regulars within 0.01.
  // Session 40, on the 0.980 ball with the new WORTH and ARSENAL (the same 4,000 organizations): the starter's +0.357, the average
  // reliever's +0.433 (were +0.323 / +0.400); the regulars 0.003-0.012 runs lower (each run a little cheaper on the livelier ball).
  // R2.0b, the key reset (the same 4,000 organizations; node tools/overall.js --part=base): re-anchored so the league's average
  // regular, starter and reliever stay 50 without Deception and with Barrel and Mastery (Claude's default; R2.4 re-prices): the
  // starter's +0.364, the average reliever's +0.352 (were +0.357 / +0.433: Deception's share gone), the raw Arsenal 51.96 (was
  // 52.75); the regulars within 0.01 runs (Barrel's table is Contact's and Timing's together).
  const BASE = { hit: { C: -0.0706, '1B': -0.0231, '2B': -0.0367, '3B': -0.0249, SS: -0.0203, LF: -0.0197, CF: 0.0212, RF: -0.0065, DH: -0.0258 }, pit: 0.3644,
    rel: 0.3516, arsenal: { arsenal: 1.96, fastball: 0.35, breaking: -0.31, offspeed: -1.27 } };

  const HIT = B3.ratings.HIT; // R2.2s (plan check item 3): the one hitting list
  const PIT = B3.ratings.PIT; // R2.2s: the one pitching list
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
  // Two clips: the overall's own scale (20-99, 50 an average regular), and the ratings' (B3.ratings.MIN-MAX) for the Arsenal
  // numbers and the ratings a potential leads to (Stamina's too, from R2.0b).
  function clip(x) { return Math.max(20, Math.min(99, Math.round(x))); }
  function clipRating(x) { return Math.max(B3.ratings.MIN, Math.min(B3.ratings.MAX, Math.round(x))); }
  function isPitcher(p) { return Array.isArray(p.pitches) && p.pitches.length > 0; }

  // ---- The Arsenal ----
  // Each pitch's weight: his chance to throw it in each kind of count, the kinds by their share of pitches and weight.
  // { type: weight }, adding to 1.
  function weights(p, twoStrike, e) {
    if (!isPitcher(p)) return {};
    e = e || B3.ratings.effective(p);
    const P = B3.tune.CPU.pitch, A = ARSENAL;
    const ts = twoStrike === undefined ? A.twoStrike : twoStrike;
    const mult = {}, own = {};
    for (const t of p.pitches) own[t] = B3.ratings.likingOf(p, t);
    for (const t of p.pitches) mult[t] = B3.ratings.masteryQ(t, e.mastery[t]); // Mastery's inches (R2.1c; was its grade)
    const share = (kind) => {
      const x = p.pitches.map((t) => {
        let v = (P.use[t] || 1) * (p.role && p.role !== 'SP' ? P.relief[t] || 1 : 1) * B3.ratings.usePull(t, mult[t], own[t]);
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

  // His grades' worth: runs a team-game for a whole staff of him, against every grade at the average (o.twoStrike, o.scale: for tools).
  function masteryRuns(p, o) {
    if (!isPitcher(p)) return 0;
    const e = B3.ratings.effective(p), w = weights(p, o && o.twoStrike, e), G = W().pit.mastery;
    let v = 0;
    for (const t of p.pitches) v += w[t] * at(G, e.mastery[t]);
    return v * (o && o.scale !== undefined ? o.scale : ARSENAL.scale);
  }

  // His whole arsenal's worth for the overall: his grades' runs plus his pitch types' values.
  function arsenalRuns(p, o) {
    if (!isPitcher(p)) return 0;
    const e = B3.ratings.effective(p), w = weights(p, o && o.twoStrike, e);
    let v = masteryRuns(p, o);
    for (const t of p.pitches) v += w[t] * (ARSENAL.types[t] || 0);
    return v;
  }

  // The rated grade whose whole arsenal at it (a 5-pitch arsenal, through the curve and the cap) reads x points: so an
  // Arsenal number is a grade, the one that on every pitch would be worth the same.
  let gradeOfEff = null;
  function ratedGrade(x) {
    if (!gradeOfEff) {
      gradeOfEff = [];
      for (let L = B3.ratings.MIN; L <= B3.ratings.MAX; L++) {
        const q = { pitches: ['FF', 'SI', 'SL', 'CH', 'CU'], arsenal: {}, ratings: {} };
        for (const t of q.pitches) q.arsenal[t] = { mastery: L, shape: 0 };
        const e = B3.ratings.effective(q);
        gradeOfEff.push([q.pitches.reduce((s, t) => s + e.mastery[t], 0) / q.pitches.length, L]);
      }
    }
    return at(gradeOfEff, x);
  }

  // raw: the numbers before the league's shift and unrounded (tools/overall.js --part=base measures the shift from them).
  function arsenal(p, raw) {
    if (!isPitcher(p)) return { arsenal: null, fastball: null, breaking: null, offspeed: null };
    const e = B3.ratings.effective(p), w = weights(p, undefined, e), G = W().pit.mastery, shift = (base().arsenal || {});
    const num = (types, k) => {
      const list = p.pitches.filter((t) => !types || types.indexOf(t) >= 0);
      if (!list.length) return null;
      let v = 0, s = 0;
      for (const t of list) { v += w[t] * at(G, e.mastery[t]); s += w[t]; }
      const x = ratedGrade(inv(G, v / s));
      return raw ? x : clipRating(x - (shift[k] || 0));
    };
    const A = ARSENAL.groups;
    return { arsenal: num(null, 'arsenal'), fastball: num(A.fastball, 'fastball'), breaking: num(A.breaking, 'breaking'), offspeed: num(A.offspeed, 'offspeed') };
  }

  // ---- Hitters ----
  // Runs a team-game against an all-average player in his slot, by part.
  function hitterParts(p, pos) {
    const T = W(), e = B3.ratings.effective(p), out = {};
    // R2.2s (plan check item 7): Contact and Barrel split Barrel's old table by MLB's parts until R2.4 re-prices them (B3.ratings.JOINT:
    // Contact 0.16 / 0.57, Barrel 0.41 / 0.57), so a player with both equal keeps today's Overall.
    for (const k of HIT) out[k] = B3.ratings.JOINT[k] !== undefined ? B3.ratings.JOINT[k] * at(T.hit.barrel, e[k]) : at(T.hit[k], e[k]);
    out.baserunning = at(T.hit.baserunning, e.baserunning);
    out.speed = at(T.hit.speed, e.speed);
    if (pos !== 'DH') {
      for (const k of FLD) out[k] = T.pos[k][pos] * at(T.fld[k], e[k]);
      out.speed += T.pos.speed[pos] * at(T.fld.speed, e.speed);
      if (pos === 'C') out.framing = at(T.framing, e.framing);
      // Game Calling (R2.3k2a) is inert and priced at 0 here: R2.3k2 gives it a part at its worth.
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
    return p.ratings && p.ratings.stamina >= 30 ? 'SP' : 'RP'; // 40 before R2.0b moved Stamina to the 50 scale
  }

  // His pace (Session 36, C3): { ppa, opa } his pitches and outs a batter faced (PACE above).
  function pace(p, e) {
    const P = B3.overall.PACE;
    let ppa = P.ppa, opa = P.opa;
    for (const k of PIT) { ppa += at(P.dppa[k], e[k]); opa += at(P.dopa[k], e[k]); }
    const w = weights(p, undefined, e);
    let wp = 0, wo = 0, ws = 0;
    for (const t of p.pitches) { wp += w[t] * at(P.dppa.mastery, e.mastery[t]); wo += w[t] * at(P.dopa.mastery, e.mastery[t]); ws += w[t]; }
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
      bf0 = S.starts * at(P.pitchesPerStart, B3.ratings.AVG) / P.ppa;
      ip0 = bf0 * P.opa / 3;
      if (role === 'SP') {
        pc = pace(p, e);
        bf = S.starts * at(P.pitchesPerStart, e.stamina) / pc.ppa;
        ip = bf * pc.opa / 3;
        ipAvg = S.starts * at(P.pitchesPerStart, e.stamina) * P.opa / (3 * P.ppa);
      }
    } else {
      ip0 = S.starts * at(S.inningsPerStart, B3.ratings.AVG);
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

  // His runs against an all-average player, before the league's baseline: a hitter's runs a team-game in his slot, a pitcher's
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
    for (const k in p.ratings || {}) q.ratings[k] = clipRating(p.ratings[k] + d);
    if (isPitcher(p)) {
      q.arsenal = {};
      for (const t of p.pitches) q.arsenal[t] = Object.assign({}, p.arsenal[t], { mastery: clipRating(((p.arsenal[t] || {}).mastery || B3.ratings.AVG) + d) });
    }
    return of(q);
  }

  B3.overall = { of: of, detail: detail, arsenal: arsenal, arsenalRuns: arsenalRuns, masteryRuns: masteryRuns, weights: weights, raw: raw,
    potential: potential, pace: pace, WORTH: WORTH, BASE: BASE, SEASON: SEASON, ARSENAL: ARSENAL, PACE: PACE };
})(typeof globalThis !== 'undefined' ? globalThis : this);
