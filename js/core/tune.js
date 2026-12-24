// The one settings object for the engine: every calibration number, with what it does, and the
// placeholder value of every rating hook. Logic file: no DOM.
//
// Rating hooks (M1 step 1.2): the physics never reads a rating. It reads one input object per player, in
// physical units (inches, ms, mph, feet), made at game start by B3.ratings.inputs (step 1.3), which
// maps the player's ratings with the scales in RATE below and passes them to B3.tune.inputs. A rating of
// 50 (B3.ratings.AVG) gives exactly the placeholder value below (an average big-leaguer), and a player without ratings
// gets the placeholders.
//
// The 50 anchor (the ratings overhaul's R2.0a, Dec 11, 2026; backlog item 9, owner's choice): ratings were anchored at 60
// until then, and every rating-point table moved down 10 with the spread kept (a pure relabel: the same player plays the same).
// The history notes in this file and in B3.overall quote ratings on the old scale (subtract 10 for today's); Stamina kept
// its own scale (an average starter 60) until R2.0b moved it too. A test can override any input with player.sim = { bat: {...}, pit: {...},
// fld: {...}, run: {...} }. All values are Claude's defaults, set in steps 1.2-1.3 to give sane numbers
// and calibrated in step 1.4 against DESIGN.md section 7 (node tools/calibrate.js).
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  // R2.2e (the bridge, Claude's default): Aggressiveness and Swing Path are read continuously, in SDs of the draw from 50
  // ((v - 50) / RATE.tend.sd). Their hooks were sized per bucket step (-1 / 0 / 1); THIRDS is the mean of the outer thirds' z (a
  // 50 +- 12.2 draw, rounded, at or over 59: 1.29), so each old size / THIRDS plays a league of the old thirds as before.
  const THIRDS = 1.29;

  // ---- Rating hooks: placeholder inputs ----

  // Hitting (DESIGN.md section 10: each input names the rating whose job it is).
  const BAT = {
    contactSd: 1.30,   // R2.2b (Claude's default, the runs hold): 1.30, was 1.19, for the spread effort's removal took off (zone contact
                       // 84.6 -> 83.4% [MLB 83.4], whiffs 24.9 -> 25.7% [25.0]). Barrel (Contact's until R2.0b): spread of the *where* error, inches between bat and ball centers (Session 34, was 1.205: the level
                       // after step 2.1e's pitching changes, four seeds: runs 4.60 -> 4.65, K 23.0 -> 22.8%, whiffs 26.0 -> 25.8%; Session 33, was 1.22: the level
                       // after step 2.1d's hitting changes, four seeds: runs 4.61 -> 4.65, K 22.9 -> 22.7%, whiffs 26.0 -> 25.8%; Session 22, was 1.33: the
                       // level fit, SWING.attack; rated teams' whiffs 26.2 -> 25.5% of swings [MLB 2024 25.3]; Session 28, was
                       // 1.26: the level fit on the generated league, whose wider spread had whiffs at 26.7% and strikeouts 23.6%;
                       // Session 30, was 1.18: the level again after the pitching balance (the grades), which took the generated
                       // league to about 4.72 runs, K 22.4%, whiffs 25.4%; now 4.69, 22.7%, 25.8% over four seeds)
    timingSd: 20,      // Barrel (Timing's until R2.0b): spread of a CPU hitter's *when* error at 92 mph, in ms
    square: 1,         // Barrel (Timing's until R2.0b; Session 11, owner's choice: Timing's job is squaring up): multiplier on the exit speed he
                       // loses to a mishit, off center or mistimed (below 1: he keeps the barrel on the ball)
    timingLean: 0,     // hidden (R2.2c, spec 6.1, owner's choice: some hitters are early, some late; the size Claude's default): his own
                       // early / late lean, ms added to every *when* error (below 0: early, meets the ball out front), TIMING.lean x a
                       // z from his id (B3.ratings); 0 without an id. Not a rating: never saved, not shown, not in the overall
    timingCons: 1,     // hidden (R2.2c, as timingLean): his own timing consistency, a multiplier on his *when* spread (timingSd),
                       // exp(TIMING.cons x a z from his id) (B3.ratings); 1 without an id
    timingTop: 92,     // Barrel (Timing's until R2.0b; Session 33, step 2.1d item 2, owner's choice: handling velocity moves back from Contact, being late
                       // is a *when* error; Contact's from Session 11 to 32): the pitch speed (mph) around which he starts to run
                       // late (a soft step, TIMING.lateSoft)
    batSpeed: 71.7,    // Raw Power: average bat speed in mph (Savant's bat tracking: the sweet spot's speed at
                       // contact; step 1.5, real units, was 90.3 in the engine's own); each swing varies by SWING.batSd
    launchK: 22.267,   // R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 15 to R2.3d1's re-fit at share 1 (29.53; tools/lib/audit/d1/shift.json). Launch: degrees of launch angle per inch of *where* error near the bat's center (lower is a
                       // tighter band); it bends steeper toward the bat's edge (SWING.launchCurve; step 1.5, was 22)
    launchSd: 11.235,  // R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 16 to R2.3d1's re-fit at share 1 (6.47; tools/lib/audit/d1/shift.json). Launch: extra launch-angle noise in degrees (the swing's own plane; step 1.5, was 15; Session 22, was 12:
                       // the level fit, SWING.attack; Session 23, was 13.9: with SWING.launchBase, less on squared-up balls)
    sprayNoise: 23,    // Launch: spray-direction noise in degrees (spray control), on a mishit at the glancing edge
                       // (SWING.sprayBase; step 1.5, was 20 on every ball; Session 22, was 29: the spray fit, SWING.pullAt0)
    recognition: 0.8,  // Vision (Recognition until R2.0b): the chance he picks up a pitch (its movement and speed change), 0 to 1; one read per
                       // pitch (step 1.5 task 4, Session 12: was a share of every pitch, 0.75)
    breakRead: 1,      // Vision: multiplier on the late break (TYPE bite) of an off-speed pitch he swings at (below 1:
                       // he tracks the break; step 1.5 task 4, Session 12: so Recognition still counts once he reads nearly
                       // every pitch, as DESIGN.md section 10 says, "less fooled by off-speed and break")
    layOff: 0,         // Vision (Session 33, step 2.1d item 4, owner's choice: an early read helps lay off breaking balls): feet
                       // added to how far off the plate an off-speed pitch he picked up looks, when it is headed off the plate (above
                       // 0: easier to see as a ball; below 0, a poor recognizer's late read, it still looks hittable). 0 at the average
    track: 1,          // Vision (Session 33, step 2.1d item 2, owner's choice: tracking late break moves from Contact): the
                       // bat control on an off-speed pitch's late break, a multiplier on its bite in place of Contact's (SWING.contactAll);
                       // Contact keeps the location part and the fastballs' bite (their life is plain bat-to-ball, Claude's default)
    judgeSd: 0.4,      // Discipline: feet of noise in judging where a pitch will cross, for swing or take (Session 12, was
                       // 0.45: MLB hitters chase fastballs off the plate 24.8% of the time)
    judgeLean: 0.1,    // Discipline: feet he leans toward seeing a ball as a strike (the CPU's swing choice)
    aggressiveness: 0, // tendency (from R2.2e SDs from 50, Patient below 0, Aggressive above; R2.0b-R2.2d the bucket -1 / 0 / 1): the CPU's swing choice
    swingPath: 0       // tendency (from R2.2e SDs from 50, Ground-ball below 0, Lift above; owner's choice, Session 11; R2.0b-R2.2d the bucket): his swing's tilt
  };

  // Pitching. Grades and shapes are per pitch type: { FF: 1.1, SL: 0.9 }; a missing type is average.
  const PIT = {
    velo: 93.5,        // Velocity: four-seam fastball speed in mph; other types are a share of it
    commandSd: 0.48,   // Command: scatter around the target, feet on each axis
    // deception: deleted in R2.3j3b (pinned at 1 since R2.0b; Gate 1's read is now the throw's break off the pitcher's usual,
    // PITCH.devRead).
    // R2.0b (Claude's default): soft is pinned at 0.95, not 1, so the league's runs stay put without Deception's spread. Pinned at
    // 1 (the league's mean soft was 1.006, its mean deception 0.9995) runs fell 4.36 -> 4.22 a team-game over seeds 1-3, from
    // soft's spread alone (exit speed is convex in it; the read pin and the Timing merge each moved runs under 0.02 on the old
    // code): soft 0.96 gave 4.32, 0.93 4.42, K% and BB% unmoved. 0.95 plays like a Deception of about 43 did; R2.3 replaces it.
    // R2.1c (Claude's default, the architect's ask: the league back to the middle of 4.3-4.6 by the end of R2.1c): 0.95 -> 0.93.
    // Over seeds 1-3 R2.1b had left 4.33 (seed 2 at 4.25); R2.1c's movement at 0.95 gave 4.43 / 4.29 / 4.38 (4.37), at 0.94
    // 4.43 / 4.32 / 4.31 (4.35, the seasons' noise), at 0.93 4.49 / 4.38 / 4.39 (4.42).
    // Status (R2.3's final review, state.md 239-240): one league-wide constant since R2.0b, not a pitcher's skill; spec section 3
    // removes it; R2.3d3's paired test kept it (state.md 223); its removal moves to R2.3's second half with Gate 1.
    soft: 0.89,        // R2.2d2 (Claude's default, stop rule 3: R2.2's running total 0.02 of 0.02): 0.89, was 0.91: the extra pop-ups
                       // (launchCurveUnder) are outs; seeds 1-3 runs about 4.33 -> 4.41, AVG .241 -> .244. R2.1d: 0.93 -> 0.91 (runs: the flat-fastball term and the hooks reading own draws took the three seasons from 4.42 to 4.31 at soft 0.93 and vaa.in 1.0; at vaa.in 0.45, 0.91 gives 4.52, 4.35, 4.44; 0.89 to 0.92 move the mean about 0.04 a 0.01). Retired with Deception in R2.0b, pinned (see above; Session 19, owner's choice: the pitchers' contact skill): multiplier on the exit speed
                       // a hitter loses to a mishit against him, off center or mistimed (above 1: he is squared up less;
                       // the mirror of Timing's square)
    stamina: null,     // Stamina: pitches before fatigue sets in; null means the role's value in STAMINA
    q: null,           // R2.1c: each pitch's movement against its type's norm, inches on the type's quality line (B3.tune.MOVE), from
                       // its Mastery and his Spin (0 average; was grades, the movement multiplier)
    spin: 0,           // R2.1c: Spin as a z, (Spin - 50) / MOVE.spinPoints (his rpm and the Spin part of every pitch's break)
    resid: null,       // R2.1c: per type, his own draws from his id { v, h, s, spd } (normal z's; derived, never saved); R2.1f: e (his spin efficiency)
    scat: null,        // R2.1f: per type, Mastery's multiplier on each throw's break scatter (B3.tune.scatterOf; a missing type: no scatter)
    shapes: null,      // pitch shapes: degrees taken off the launch angle per type (+ ground-ball tilt, - fly-ball tilt)
    gaps: null,        // speed gaps under his fastball, mph, per type (Session 34: his change-up's); a missing type throws at its
                       // share of his fastball (B3.data.PITCH's v)
    relief: false,     // a reliever's own factor on the CPU's use (CPU.pitch.relief)
    putAway: null,     // the put-away pitch (his best-graded type); null: the CPU picks by pitch type
    aim: 0             // tendency (R2.3m: Zone Intent, (v - 50) / 50 x RATE.zoneK; below 0 nibbles, above 0 attacks): the CPU's pitch
                       // targets (B3.tune.CPU.pitch aimZone, aimSide, inset, nibble). 0 only for a pitcher without ratings, as
                       // BAT.aggressiveness (the retired Aim's pin at 0, R2.0b-R2.3, is gone)
  };
  const STAMINA = { SP: 82, LR: 50, other: 28 }; // placeholder Stamina by role, in pitches (Session 17: SP was 88, 92 before Session 16)

  // Fielding. A null takes the position's value from POS below (a fielder's inputs don't move with
  // his position in a game: there are no defensive substitutions in M1).
  // A fielder's ratings are graded against his position (step 1.4, Claude's default): Range and Arm at
  // the average (50) give the position's own first step and arm in POS.
  const FLD = {
    react: null,       // first step, seconds before he moves after contact (null: his position's, in POS)
    first: 1,          // Range: multiplier on that first step (below 1 is quicker)
    route: 0.915,      // Range: share of his top speed he keeps on the way to the ball (the route)
    hands: 1,          // Hands: error rate multiplier (0.5 is half as many fumbles, drops and wild throws)
    release: 0,        // Hands: seconds taken off every catch-and-throw (quick release; double-play pivots)
    arm: null,         // throw speed in mph (null: his position's, in POS)
    armPlus: 0,        // Arm: mph added to that throw speed
    framing: 0         // Framing (catchers): feet the borderline edge of the zone moves toward strikes
  };
  // Position values: [react s, arm mph, catch-to-throw s]. Shortstops and center fielders start quickest. Arms (Session 20):
  // Savant's 2024-2026 medians where step 1.4's were more than 1 mph off (1B 74.7, SS 83.5, LF 86.6); the catcher stays at 80
  // mph and 0.72 s (his pop time 2.02 s against Savant's median 1.95, arm 82.8 and exchange 0.65: with those, steals fell
  // to 0.58 a team-game at 66% safe, MLB's about 0.9 at 78%; reported)
  // Step 1.5: infielders' catch-to-throw is 0.25 s slower than step 1.4's (so ground balls by exit speed become hits
  // about as often as Statcast's: slow rollers beat more throws, and fewer runs come from hard grounders). Session 20: 0.05 s
  // slower than step 1.4's; the rest of that work now comes from fielding on the run (BALL.onRun), so slow rollers he
  // charges still beat throws while a ball hit at him is turned two (with Speed's real range and home to first).
  // Session 66 (Claude's default, the doubles session): outfielders read a ball 0.1 s longer (LF and RF 0.52, were 0.42; CF 0.46,
  // was 0.36), fitted with the corner infielders' spots (B3.data.FIELD) on the engine's own balls by type: they caught too many
  // fly balls and cut off too many balls in the gaps (doubles 1.24 a team-game between generated teams, now 1.51; fly balls'
  // doubles 2.6% [MLB 2024 4.7], now 3.2; line drives' 16.6% [18.3], now 18.5).
  const POS = {
    P: [0.55, 80, 0.75], C: [0.45, 80, 0.72], '1B': [0.32, 74.7, 0.65], '2B': [0.28, 78, 0.6],
    '3B': [0.28, 84, 0.75], SS: [0.26, 83.5, 0.67], LF: [0.52, 86.6, 0.95], CF: [0.46, 87, 0.9], RF: [0.52, 89, 0.95],
    DH: [0.4, 80, 0.8]
  };

  // Running.
  const RUN = {
    speed: 27.5,       // Speed: top sprint speed, feet per second (also a fielder's speed to the ball). Session 20: was 27;
                       // Savant's median (2024-2026, 1,712 player-seasons with 10+ competitive runs) is 27.5
    read: 0.2,         // Baserunning: seconds to read a ball in play and break
    jump: 0.12,        // Baserunning: seconds lost on the jump when stealing
    judge: 0.14,       // Baserunning: seconds of error when he judges an extra base (lower is better)
    lead: 0            // Baserunning: feet added to his lead off every base, and when he steals (step 1.4)
  };

  // ---- Ratings to hook inputs (M1 step 1.3; B3.ratings) ----
  // Ratings run 20-99 and 50 is an average big-leaguer (B3.ratings.AVG; DESIGN.md section 10). A rating first goes
  // through the top-end curve, then becomes u, tens of points from 50 (60 is u = 1). Each hook is then
  //   'mul': placeholder x step^u   (spreads and noise: they shrink as the rating rises, never below 0)
  //   'add': placeholder + step x u (speeds, shares and offsets)
  //   'up':  1 - (1 - placeholder) x step^u (a share that nears 1: what is left shrinks by a fixed share)
  // A fourth entry 'tens' makes u plain tens of points from 50 (after the curve), not the rating's step table (Session 19).
  // u is the rating's steps from 50, from its table in RATE.steps below (step 1.4), else tens of points.
  // Steps are Claude's defaults (step 1.3), aimed at +10 points for a whole lineup or staff being worth
  // about 0.3 runs per team-game; step 1.4's equal-value check tunes them.
  const RATE = {
    // The steep curve past 75 (the same shape for every rating; 85 before the 50 anchor): k x (r - 75)^2 extra points, so 80 plays
    // like 81.25, 85 like 90 and 89 like 98.8 (Stamina's too, from R2.0b). The capped combination bonus: in each group (the hitting
    // ratings; the pitching ratings with every pitch grade) only the biggest extra counts in full, the
    // others count at `others`, and the extras together add at most `cap` points.
    // Groups: hitting; pitching (with every pitch grade); defense and running (step 1.4).
    top: { from: 75, k: 0.05, others: 0.5, cap: 12 },
    // The pair synergies (Session 26 to R2.0b) are retired (owner's choice, the ratings overhaul's spec 6.2: none shows an
    // interaction in MLB); the cap above holds the curve extras alone.
    bat: {
      // R2.0b (owner's choice, spec 6.1): Barrel drives every hook Contact and Timing drove, each on its own table as it was
      // (contactSd on Barrel's own, Contact's; timingSd and square on Timing's, now RATE.steps.timingSd; timingTop on its own; R2.2c:
      // square on Barrel's own too).
      // R2.2s (owner's choice, Dec 12: the Contact / Barrel split): contactSd, timingSd and timingTop are Contact's, each on the table it
      // had (contactSd on Barrel's, RATE.steps.barrel, by name; plan check item 2), so with Barrel = Contact a hitter plays as before.
      contactSd: ['contact', 'mul', 0.88, 'barrel'],
      // R2.2c (spec 6.1, owner's choice: the temporal error is Barrel's plus a hidden per-hitter draw; the sizes Claude's defaults):
      // Barrel keeps the share of timingSd that MLB's link between zone contact and timing consistency supports (r -0.09, B1), 0.98
      // a step, was 0.85; the hidden consistency (TIMING.cons) carries the rest of its spread.
      timingSd: ['contact', 'mul', 0.98, 'timingSd'],
      // R2.2c (owner's choice, Dec 11: squaring up is Barrel's, the spatial block's, G-SQ): on Barrel's own table (contactSd's), 0.935
      // a step, was 0.87 on Timing's (Session 37, was 0.9); about the same size at 20 and 80, so the squared-up ladder holds (Savant's
      // way p5 / p50 / p95 27.2 / 33.4 / 40.3 % [26.0 / 32.6 / 39.7]). SWING.contactLoss re-checked at 0.5 with square 0.90: G-SQ's
      // residual no better (0.26 against 0.31) and the ladder no closer, so it stays 0.28.
      square: ['barrel', 'mul', 0.935],
      timingTop: ['contact', 'add', 1.0, 'timingTop'], // Session 33: Timing's (Contact's from Session 11), on its own table below
      launchK: ['launch', 'mul', 0.87],
      launchSd: ['launch', 'mul', 0.87],
      sprayNoise: ['launch', 'mul', 0.87],
      batSpeed: ['rawPower', 'add', 1], // a step is one mph (step 1.5: the table below is the real ladder)
      // R2.0b: Recognition is Vision (its hooks and tables as they were).
      recognition: ['vision', 'up', 0.6], // Session 12: was 0.75, so the population's off-speed whiff spreads as MLB's
      breakRead: ['vision', 'mul', 0.95],
      // Session 33 (step 2.1d item 2): Contact's bat control on late break, on its own table (Contact's as it was) and steeper than
      // Contact's 0.88: at 0.88 the move changed Recognition's off-speed whiff by under a point; at 0.6 its low end climbs toward
      // the ladder (54.5 / 41.5 at 20 / 40 [62.1 / 44.8]) with the league's off-speed whiff spread inside MLB's (95th 42.6 [44.8])
      track: ['vision', 'mul', 0.6, 'track'],
      layOff: ['vision', 'add', 0.04, 'layOff'], // Session 33 (item 4): feet a step of its own table (RATE.steps.layOff)
      judgeSd: ['discipline', 'mul', 0.85],
      judgeLean: ['discipline', 'mul', 0.7]
    },
    // Defense and running (step 1.4). Range, Arm and Framing count fully at their key spots (DESIGN.md
    // section 10: Range at SS and CF, Arm in RF and at C, Framing at C, Hands at SS, Speed in CF,
    // Baserunning for a regular), and less elsewhere, because those spots get the most chances.
    fld: {
      first: ['range', 'mul', 0.9],
      route: ['range', 'add', 0.012],
      hands: ['hands', 'mul', 0.8],
      release: ['hands', 'add', 0.03],
      armPlus: ['arm', 'add', 1], // a step is one mph (Session 20: the table below is the real ladder; was 2.5 mph a step)
      framing: ['framing', 'add', 0.015]
    },
    run: {
      speed: ['speed', 'add', 1], // a step is one ft/s (Session 20: the table below is the real ladder; was 0.8 a step)
      read: ['baserunning', 'mul', 0.8],
      jump: ['baserunning', 'mul', 0.8],
      judge: ['baserunning', 'mul', 0.8],
      lead: ['baserunning', 'add', 1.0]
    },
    pit: {
      velo: ['velocity', 'add', 1], // a step is one mph (Session 13: the table below is the real ladder)
      // Session 14: was 0.88 (the test population's walk, edge and chase spreads). Session 34 (step 2.1e item 1, owner's choice: the
      // walk spread moved from Aim onto Command): was 0.92; walks 13.0 / 11.0 / 9.3 / 7.2 / 5.0 at 20 / 40 / 60 / 80 / 99 -> 14.5 /
      // 11.6 / 9.3 / 6.7 / 4.5 [MLB 15.3 / 12.3 / 8.0 / 4.8 / 2.1]; at 0.88 a 20 walked 16.8 and edge % at 99 was 55.2 [50.1].
      commandSd: ['command', 'mul', 0.90],
      // R2.0b: Deception and its two hooks are retired (owner's choice, spec section 3: the contact skill emerges, Gate 1's read
      // moves to movement in R2.3); pit.deception stays at its neutral 1 and pit.soft at its pin (0.89 from R2.2d2, B3.tune.PIT) for every pitcher until then.
      // Was deception: ['deception', 'mul', 1 / 0.75] (the mirror of Recognition) and, from Session 19 (owner's choice: the
      // pitchers' contact skill), soft: ['deception', 'mul', 1.079, 'tens'].
    },
    // Step tables (step 1.4): for each rating, [points after the curve, steps from 50], straight lines
    // between rows (each row 10 points lower from R2.0a, the 50 anchor; the rows at 10 keep the lines between 20 and 30 as they
    // were; R2.0b, ratings from 1 (owner's choice): a row at 1 on the 10-20 line extended, a placeholder until R2.4 or the minor
    // leagues size the tables below 20, Claude's default). Set by node tools/calibrate.js --part=fit so that +10 points are worth about the same
    // runs at every level and for every rating (the equal-value check); a rating without a table steps
    // one per 10 points. Session 23 (step 1.5 task 7, the one calibration): Timing, Launch, Recognition, Discipline, Hands, Framing
    // and Baserunning refitted after the new weak contact, the hook spin, the outfield and the aim (115,321 plate appearances a
    // condition); not Raw Power and Velocity (real ladders), Contact and Command (the population), Speed, Arm and Range (real
    // ladders; owner's choices, Sessions 14 and 23). The grades and Deception were refitted too and put back: refitted, the rated
    // starters' K% came out 13.6 / 19.7 / 26.4 at the 5th / 50th / 95th percentiles [MLB 15.3 / 21.5 / 30.0] (kept: 15.6 / 22.2 /
    // 29.0) and the league's strikeouts 20.5% [21.5-23]; realism wins (owner's choice, Session 8), so they stay set by the
    // pitchers' population (Sessions 13 and 19) and their worth is reported. Session 24: Recognition's and Discipline's are back
    // to Session 22's as well: refitted they narrowed the ratings' own ladders and the test population's spreads (chase %, 40 to 80,
    // 9.6 points [MLB 19.2]; off-speed whiff 11.3 [25.2]); Timing's refit stays (its ladder narrower, but the population's
    // squared-up spread is already wider than MLB's: the league's spread wins, owner's choice, Session 10).
    steps: {
      // Contact (step 1.5 task 4): step 1.4's table x 0.6 now that Contact scales the whole *where* spread (SWING.contactAll),
      // so the test population's whiff and zone-contact spreads match MLB's (the owner's ladder rule, Session 10).
      // Session 33 (step 2.1d item 3, owner's choice: a steeper low end): rows 20-50 steeper (were -2.426, -1.9, -1.33, -0.702), so a 20
      // makes contact as the worst big leaguer (zone contact 66.5, whiff 42.1 [66.6 / 42.3]); 40 stops where the league's zone-contact
      // low tail reaches MLB's (5th percentile 75.0 [75.0]; the league's spread wins).
      // R2.0b: Barrel's own table, Contact's (contactSd; R2.2c: square too); Timing's below is timingSd's.
      barrel: [[1, -6.04], [10, -4.6], [20, -3.0], [30, -1.6], [40, -0.75], [50, 0], [60, 0.802], [70, 1.742], [80, 2.891], [90, 4.388], [100, 6.312]],
      // Session 33 (step 2.1d item 2, Contact's parts split up): the two jobs Contact gave away keep their own ladders, read on the
      // new rating's points. Handling velocity (bat.timingTop, Timing's) and tracking late break (bat.track, Recognition's) start
      // on Contact's table as it was, so each part's size is unchanged by the move.
      timingTop: [[1, -2.8994], [10, -2.426], [20, -1.9], [30, -1.33], [40, -0.702], [50, 0], [60, 0.802], [70, 1.742], [80, 2.891], [90, 4.388], [100, 6.312]],
      track: [[1, -2.8994], [10, -2.426], [20, -1.9], [30, -1.33], [40, -0.702], [50, 0], [60, 0.802], [70, 1.742], [80, 2.891], [90, 4.388], [100, 6.312]],
      // The lay-off (Session 33, step 2.1d item 4): tens of points (after the curve) above 60, steeper below (a poor recognizer's late
      // read of a breaking ball keeps it looking hittable; with plain tens the chase gap's low end stayed at half MLB's).
      layOff: [[1, -7.62], [10, -6], [20, -4.2], [30, -2.7], [40, -1.3], [50, 0], [60, 1], [70, 2], [80, 3], [90, 4], [100, 5]],
      timingSd: [[1, -2.3132], [10, -1.883], [20, -1.405], [30, -0.933], [40, -0.465], [50, 0], [60, 0.464], [70, 0.928], [80, 1.393], [90, 1.862], [100, 2.337]],
      launch: [[1, -3.2896], [10, -2.701], [20, -2.047], [30, -1.382], [40, -0.702], [50, 0], [60, 0.732], [70, 1.504], [80, 2.334], [90, 3.252], [100, 4.311]],
      // Raw Power (step 1.5): mph of average bat speed from 71.7, on the real ladder (Savant 2024-2026: the worst
      // player-season 62.4, 5th percentile 67.3, median 71.7, 95th 76.1, best 81.2), rows at the points after the curve.
      rawPower: [[1, -11.2508], [10, -9.332], [20, -7.2], [30, -4.438], [40, -1.751], [50, 0], [60, 1.724], [70, 4.322], [75, 5.251], [81.25, 6.181], [90, 8.013], [98.8, 9.478]],
      vision: [[1, -2.8608], [10, -2.382], [20, -1.85], [30, -1.369], [40, -0.746], [50, 0], [60, 0.946], [70, 2.287], [80, 4.433], [90, 7.866], [100, 13.358]],
      discipline: [[1, -5.075], [10, -4.112], [20, -3.042], [30, -2.014], [40, -1.014], [50, 0], [60, 0.945], [70, 2.147], [80, 3.667], [90, 5.975], [100, 8.284]],
      // Velocity (Session 13): mph of four-seam speed from PIT.velo, on the real ladder (Savant 2024-2026, pitchers with 250+
      // batters faced, against their median 94.4: the worst season 82.3, 1st percentile 87.8, 5th 90.7, 25th 92.9, 75th 95.9,
      // 95th 97.9, 99th 99.3, best 101.4), rows at the points after the curve; the step 1.4 fit had 20 at 69 mph.
      velocity: [[1, -17.059], [10, -12.1], [20, -6.59], [30, -3.7], [40, -1.5], [50, 0], [60, 1.5], [70, 3.5], [75, 4.2], [81.25, 4.9], [90, 6.0], [98.8, 7.0]],
      // Command (Session 14): step 1.4's rows below 60 x 0.75, so poor Command walks as MLB's worst do (with the 0.92 step).
      // Session 34 (step 2.1e item 2, real wildness): the rows below 60 x 0.7 (were -2.488, -1.881, -1.274, -0.653), the bad misses
      // (PITCH.wild) taking over part of the low end: walks 14.5 / 12.7 / 11.6 / 10.4 at 20 / 30 / 40 / 50 -> 15.0 / 12.8 / 11.3 / 10.1
      // [MLB 15.3 / 14.3 / 12.3 / 9.7], edge % 40.2 / 40.8 / 41.2 / 41.3 -> 39.5 / 40.5 / 40.9 / 41.6 [35.5 / 37.9 / 39.4 / 41.5].
      command: [[1, -2.1245], [10, -1.742], [20, -1.317], [30, -0.892], [40, -0.457], [50, 0], [60, 0.92], [70, 1.899], [80, 2.952], [90, 4.098], [100, 5.368]],
      // The grades (Session 30, M2 step 2.1a task 4, the owner's balancing of the pitching ratings; the sizes Claude's defaults): refitted
      // on whiff % against the table's steps (the slider, change-up and curve averaged; every pitch of a staff at one step, 1,600
      // games a step) so each +10 adds about the same whiffs: from 40 to 80 the distances from the engine's own average are 0.8 of
      // MLB's at the population's percentiles (60 +- 12.2 per standard deviation, so 50 and 70 are the 20.5th and 79.5th, between
      // the real ladder's 25th / 75th and 5th / 95th; 0.8 keeps the pitchers' population on MLB's spreads, which carry a season's
      // noise and the other skills), and below 40 and above 80 they follow MLB's ladder step for step. With TYPE's gradeStep (each
      // type's own ladder) and the off-speed pitches' gradeSd below average. Was (Session 28) [[20, -7.141], [30, -4.387],
      // [40, -2.666], [50, -1.304], [60, 0], [70, 1.388], [80, 2.288], [90, 2.972], [100, 3.639], [110, 4.307]]: steep from 60 to 70
      // (slider 31.6 to 39.1 [MLB 33.9 to 39.3]), flat from 70 to 80 and at both ends.
      // Session 34 (step 2.1e item 6, owner's choice: the grades' top lifted to MLB's): rows 80-110 2.5 / 3.6 / 5.0 / 6.4 (were 2.108 /
      // 2.934 / 4.037 / 5.14): whiff at 80 / 90 / 99, slider 43.6 / 48.4 / 55.4 -> 45.3 / 52.1 / 60.6 [MLB 47.5 / 54.0 / 60.2], change-up
      // 39.0 / 45.4 / 54.6 -> 42.2 / 51.2 / 60.7 [46.4 / 50.2 / 59.8], curve 44.0 / 47.4 / 53.2 -> 44.9 / 50.8 / 56.9 [44.6 / 51.2 / 55.6];
      // the starters' K% stars 4.6% [5]; the league's slider and change-up tops on MLB's (95th 47.6 [47.5], 45.7 [46.4]).
      // Session 36 (step 2.1g item 4, G2, owner's choice: the grades' ladders on MLB's skill spread, each type's season ladder x the
      // square root of its year-to-year r, slider 0.72, change-up 0.68, curve 0.68; real.js skill): the rows 50 and 70-110 x about
      // 0.8 (were -0.901 / 1.147 / 2.5 / 3.6 / 5.0 / 6.4; 20-40 already on it). Whiff at 50 / 80 / 99 against the sweep's 60, slider
      // -5.5 / +11.0 / +23.1 [skill -5.5 / +11.5 / +22.3] (was -6.5 / +14.3 / +30.0), change-up -4.5 / +12.0 / +24.1 [-4.8 / +12.4 /
      // +23.5], curve -4.7 / +8.9 / +19.7 [-5.1 / +9.8 / +18.9].
      mastery: [[1, -3.2079], [10, -2.892], [20, -2.541], [30, -1.733], [40, -0.775], [50, 0], [60, 0.918], [70, 2.025], [80, 2.84], [90, 3.85], [100, 4.93]],
      range: [[1, -2.542], [10, -2.101], [20, -1.611], [30, -1.099], [40, -0.563], [50, 0], [60, 0.593], [70, 1.22], [80, 1.884], [90, 2.591], [100, 3.347]],
      hands: [[1, -3.3113], [10, -2.765], [20, -2.158], [30, -1.507], [40, -0.793], [50, 0], [60, 0.896], [70, 1.931], [80, 3.165], [90, 4.703], [100, 6.513]],
      // Arm (Session 20, the ladder rule): mph from his position's arm (POS), on the real ladder (Savant 2024-2026 arm strength,
      // the eight positions' ladders around their medians, averaged: the worst -9.9, 1st percentile -7.7, 5th -5.6, 25th -2.4,
      // 75th +2.5, 95th +6.3, 99th +8.8, the best +10.4), rows at the points after the curve. Was step 1.4's fit at 2.5 mph a
      // step (-4.0 mph at 20, -2.4 at 40, +4.8 at 80, +10.5 at 99).
      arm: [[1, -11.88], [10, -9.9], [20, -7.7], [30, -5.6], [40, -2.4], [50, 0], [60, 2.5], [70, 6.3], [75, 7.55], [81.25, 8.8], [90, 9.7], [98.8, 10.4]],
      framing: [[1, -1.4383], [10, -1.189], [20, -0.912], [30, -0.62], [40, -0.315], [50, 0], [60, 0.322], [70, 0.647], [80, 0.969], [90, 1.285], [100, 1.59]],
      // Speed (Session 20, the owner's Session 7-8 choices: a realistic range, each ft/s doing what it does in real baseball):
      // ft/s of sprint speed from RUN.speed, on the real ladder (Savant 2024-2026, 1,712 player-seasons with 10+ competitive
      // runs: the worst 22.1, 1st percentile 23.9, 5th 25.0, 25th 26.5, median 27.5, 75th 28.3, 95th 29.4, 99th 30.0, best
      // 30.5), rows at the points after the curve. Was step 1.4's fit at 0.8 ft/s a step (25.75 ft/s at 20, 28.6 at 99).
      speed: [[1, -7.02], [10, -5.4], [20, -3.6], [30, -2.5], [40, -1.0], [50, 0], [60, 0.8], [70, 1.9], [75, 2.2], [81.25, 2.5], [90, 2.78], [98.8, 3.0]],
      baserunning: [[1, -6.2557], [10, -5.002], [20, -3.609], [30, -2.34], [40, -1.147], [50, 0], [60, 1.122], [70, 2.235], [80, 3.355], [90, 4.499], [100, 5.685]]
    },
    // R2.1d (G-SHAPE, P5; the owner kept shape as a hidden tilt): 8 -> 6, the ground-ball tilt left after break and approach angle.
    // With 8 the tilt added a true SD of 3.7 GB points per pitcher-season to the 7.0 the physics gives (tools/pitchladder.js seasons,
    // 100+ balls in play); MLB's residual after break, VAA, location, count and batters is about 2.8 (P5's 0.028). Scaled 2.8 / 3.7.
    shape: 6,          // degrees off the launch angle at shape +1 (ground-ball tilt); -1 is a fly-ball tilt (Session 19: was 4,
                       // with which a pitcher's every pitch at +1 or -1 gave a ground-ball % of only about 46.5 or 33.5 [MLB
                       // starters 2024-2025: 5th percentile 32.9, 95th 53.0, best 66.0])
    // Stamina: pitches before fatigue sets in, by rating (points after the curve; straight lines between; past the last row
    // its slope; flat below the first). One scale for every role: relievers are low-Stamina pitchers. 50 is the placeholder
    // starter. R2.0b (Claude's default): every row 10 lower, as the other ratings' in R2.0a (it kept its own scale then, an
    // average starter 60), so the notes below quote the old scale (subtract 10); below 10 (the old floor) it stays at 18
    // pitches (Claude's default, a placeholder: the 10-20 slope extended would reach 0 pitches by about 5).
    // Session 16 (step 1.5 task 4): from 30 up, fitted so a starter's pitches per start (everyone else at 60) follow the
    // real starters' ladder (Baseball-Reference 2024-2026, 615 seasons with 10+ starts: 1st percentile 63, 5th 76, 25th 83,
    // median 87, 75th 90.5, 95th 95, 99th 98, best 100); 20 stays a short reliever (the worst real starter-season was an
    // opener's, 17). Relievers sit at about 20-30. Was [[20, 18], [30, 28], [40, 45], [50, 68], [60, 92], [70, 102], [80, 110],
    // [90, 117], [100, 123]] (a starter's 56 pitches a start at 40, 111 at 99).
    stamina: [[1, 18], [10, 18], [20, 57], [30, 70], [40, 77.5], [50, 82], [60, 86], [70, 91], [81.25, 95], [98.8, 97.5]],
    // The continuous tendencies through today's buckets (R2.0b, Claude's default; B3.ratings.bucket): Aggressiveness and Swing
    // Path are stored 1-99 (50 Balanced / Level) and read -1 at or under low (Patient, Ground-ball), 1 at or over high
    // (Aggressive, Lift), else 0, until R2.2 reads them continuously. 41 and 59 cut a 50 +- 12.2 draw (rounded) 24 : 51 : 24,
    // the old 1 : 2 : 1 mix. (The tendencies were the bucket words until R2.0b; Aim, the third, is retired.)
    bucket: { low: 41, high: 59 },
    // R2.2e: the engine reads the tendencies continuously, (v - 50) / sd (GEN.sd's 12.2: one SD of the draw); `bucket` above
    // stays only for the words in the tools (genleague.js) and tests.
    tend: { sd: 12.2 },
    // Zone Intent (R2.3m; spec row 44, G-AIM; the mechanism phase2-r23.md 6.2): the hidden tendency as the CPU's aim, continuous,
    // pit.aim = (zoneIntent - 50) / 50 x zoneK (B3.ratings.hooks). B3.tune.CPU.pitch reads aim -1 / 0 / 1 exactly as the old
    // Nibbler / Balanced / Attacker (aimZone x aimSide, the insets, the nibble payoff) and straight lines between and past them.
    // zoneK fitted so the engine's per-pitcher zone % beyond mix, count, walks, spread and stuff (P4's G-AIM residual) has MLB's
    // spread (state.md 249; tools/lib/audit/r23m/zonefit.js): MLB 2024-2026's residual SD 2.55 / 2.53 / 2.29 pts (mean 2.45, 250+
    // batters faced); the engine's (3 seasons a point) 1.33 at 0, 1.94 at 2, 2.31 at 3.5, 2.77 at 5; at 4 2.47 on fresh seeds
    // (+0.6 %). One SD of the draw (12.2) is aim 0.98, about the old Nibbler or Attacker.
    zoneK: 4,
    // R2.2f (spec 2, charter rule 3; the weights Claude's default until R2.5's influence map measures them): Bat Control, a display
    // rollup of Contact, Barrel and Launch, not stored and not in the overall. Weighted by MLB's value per +10 rating points
    // (spec 2: Contact's zone contact 0.16, Barrel's squared-up 0.41, Launch 0.10, of 0.67; the architect's plan check, item 9).
    batControl: { contact: 0.24, barrel: 0.61, launch: 0.15 }
  };

  // ---- Physics and rules numbers ----

  const PITCH = {
    // The release point (R2.1b, docs/overhaul/phase2-r21.md section 2; Claude's defaults): Extension and Arm Slot are read as an
    // MLB percentile, the rating's z = (rating - 50) / points (players.js draws them 50 +- 12.2), and set straight-line between the
    // 5th / 25th / 50th / 75th / 95th percentiles of MLB 2025 (tools/lib/audit/ledger.json L1.extension.extension, fastballs' mean
    // extension a pitcher, ft; L1.arm_slot.arm_angle, degrees), the end slopes carried past them. The release distance is 60.5 ft
    // less the extension (flightMs), so a long strider's pitches get to the plate sooner. The release height and side come from
    // the arm angle by a simple geometry: shoulder + arm x sin(angle) up, side + arm x cos(angle) out to his arm side, plus his own
    // spot on the rubber (rubberSd, a draw from his id: derived, never saved). shoulder 4.09 ft (the stride lowers it) and arm
    // 2.75 ft fit MLB's fastball release heights (5.02 / 5.52 / 5.81 / 6.05 / 6.48 ft; these give 5.06 / 5.52 / 5.81 / 6.05 /
    // 6.35); side -0.26 ft and rubberSd 0.62 ft MLB's release sides (0.78 / 1.40 / 1.88 / 2.32 / 3.09 ft, SD about 0.70).
    release: { points: 12.2, ext: [5.77, 6.2, 6.48, 6.72, 7.16], angle: [16.86, 31.31, 38.78, 45.45, 55.23],
      shoulder: 4.09, arm: 2.75, side: -0.26, rubberSd: 0.62 },
    // A pitcher's speed today (R2.1b, spec section 7's speed state; P6: MLB's game-to-game SD of a pitcher's fastball, 0.68 mph):
    // drawn once a game when he throws his first pitch, mph added to his fastball and so to every pitch he throws. 0.66 with the
    // fade's own day-to-day wobble (0.15) makes 0.68. Claude's default.
    daySd: 0.66,
    contactFt: 3.4,    // the ideal contact point, feet in front of the plate's tip
    avgSpeedShare: 0.92, // average speed over the flight, as a share of release speed (drag)
    // R2.1d: the approach angles (B3.pitch.approach; Claude's defaults). The induced break is taken as built over the last breakFt
    // feet before the plate (a constant pull; Statcast's break is measured over the last 40-50 ft, and 42 puts the types' VAA and
    // HAA medians near MLB's at their usual heights), gravity over the whole flight; the angles at the plate's front (17 in).
    approach: { breakFt: 42, g: 32.174, frontFt: 17 / 12 },
    speedSd: 0.7,      // pitch-to-pitch speed spread, mph
    // Real wildness (Session 34, step 2.1e item 2, owner's choice: a heavy tail on a low-Command pitcher's scatter): a pitch is a
    // bad miss, its scatter x size, with chance share x (his scatter now / the average's - 1) to power when that is above 0 (his
    // fade counts): about 6% of a 20's pitches, 1.5% of a 40's, 0.3% of a 50's. The sizes are Claude's defaults, with Command's
    // table below 60 x 0.7 (RATE.steps.command), so a 20 walks as MLB's worst and the league's high walk tail stays MLB's.
    wild: { share: 1.5, size: 2.5, power: 2, max: 0.25 }, // max: the chance's cap (a worn-out wild pitcher)
    // Hit by pitch (Session 37, step 2.1h item 1, owner's choice C-b: a new rule of play and a Command job; the sizes Claude's
    // defaults): a taken pitch crossing more than ZONE.halfWidth inside (feet toward the batter) hits him with chance
    // 1 / (1 + exp(-(base + perFt x feet inside + low if it crosses under lowZ + high if over highZ))), MLB's (a logistic fit to the
    // 3,878 taken pitches 0.83+ ft inside of 12 Statcast days 2024-2025, 132 hit batters: about 1% at 1.3 ft, 10% at 1.9, 40% at
    // 2.4 at the hips; up and in, near his hands and shoulders, and at his feet more often than at his hips). A swing is not checked.
    hbp: { base: -10.0, perFt: 3.52, low: 1.0, lowZ: 1.0, high: 2.44, highZ: 3.0 },
    // The fade (Session 17, the owner's Session 16 choice: a gradual fade paced by Stamina, wearing down velocity, command and
    // stuff together; replaces Session 16's fatigue, none until his Stamina's pitches and then 1.2 mph and 30% more scatter
    // every 20). With x = his pitches / his Stamina's pitches (B3.ratings.stamina), he plays as if his Velocity, Command and
    // every pitch grade were points x x^power + past x (x - 1)^2 (past his Stamina) points lower. A point is a rating's slope
    // at 60: velo mph, command on the log of his scatter (RATE.pit.commandSd's 0.92 over the step table's 50-70 rows),
    // grade on the movement multiplier (RATE.mastery.step over the Mastery table's 50-70 rows). Claude's defaults, fitted with
    // tools/starters.js to MLB 2024's starters (DESIGN.md section 10, "Starters deeper in games").
    // max (Session 20, Claude's default): the fade stops growing at this many points (about 15 mph off his fastball), so a
    // pitcher a player leaves in long past his Stamina stays a pitcher (without it a reliever at eight times his pitches threw
    // at minus 300,000 mph and walked every batter; the CPU's pitching changes almost never let a pitcher get that far)
    // Session 30: grade 0.0123 (was 0.0166), the new grade table's 50-70 rows (x the type's gradeStep in B3.pitch), so a point of fade
    // is still a grade point. R2.1c: mastery 0.1025 Mastery steps of inches a point (0.0123 / 0.12, the same grade point: B3.pitch
    // takes mastery x the type's inches a step, MOVE's step, off its q).
    fade: { points: 3, power: 2, past: 40, velo: 0.15, command: 0.00656, mastery: 0.1025, max: 100 },
    // Familiarity (Session 17, the owner's Session 16 choice: an order penalty, the same for every pitcher): each time a
    // hitter has already faced this pitcher in the game he plays as if his Recognition and Timing were `points` higher. Per
    // point (the ratings' slopes at 60): the share of pitches he doesn't pick up x unread (RATE.bat.recognition's 0.6 over
    // the table's 50-70 rows), his *when* spread x timingSd and the exit speed he loses to a mishit x square (Timing's 0.85
    // and 0.9 over its 50-70 rows; Session 24: recomputed for Session 23's Timing table, were 0.9881 and 0.9923).
    familiar: { points: 1, unread: 0.9577, timingSd: 0.9925, square: 0.9951 },
    // The umpire's zone (R2.4 step 4b5, state.md 480 to 482; the owner's OK, Dec 24, 2026: "match mlb on umpires and swings by count"; the sizes
    // Claude's default, fitted to MLB's called strikes at like places). Were all 0: a square box, the same in every count.
    callRound: 0.4375, // the radius of the called zone's corners, feet: just off two edges at once MLB calls few strikes, and the square box gave
                       // 10.4 points too many of them (4.3 off one edge, 19.0 just inside a corner); now 0.3, 0.2 and -0.2 [MLB 2025-2026]
    callOut: 0.0054,   // feet the called edge sits outside the zone's, everywhere alike
    callBall: 0.0155, callStrike: -0.0447, // feet the called edge moves out a ball and a strike: the zone grows on 3-0 and shrinks on 0-2, as MLB
                       // 2025's; the average miss over the 12 counts is 16% of what it was
    callWidth: 0.085,  // umpire: feet over which a borderline call goes from likely strike to likely ball (the logistic's
                       // scale; Session 15, was 0.055: MLB 2024's called strikes by feet from the zone padded by the ball,
                       // 97.6 / 93.1 / 85.7 / 66.6 / 33.9 / 15.9 / 5.3% from 0.4 ft inside to 0.3 ft off, 109,184 pitches)
    framingCap: 0.1,   // a catcher's framing can move the edge at most this many feet
    // A pitch's movement against its type's norm (R2.1c: move = 1 + q / unit, B3.tune.moveOf; was its grade, the movement
    // multiplier, from Session 13, step 1.5 task 4: the grades' whiffs had come through the bite, which Session 12 made small next
    // to a hitter's own spread):
    // R2.3j3a / j3b (point G, state.md 259 and 266; Claude's defaults, the architect's named settings): Gate 1's read per pitch. The
    // share not read x (1 + devRead x (dev - devMean[type])), dev this throw's break off the pitcher's usual (inches), devMean the
    // league's mean for the type (so the league's read level is kept): a throw that strays further from the usual fools more
    // (MLB: -0.13 mph and +0.35 whiff points an inch).
    devRead: 0.21,
    devMean: { FC: 2.825, CU: 2.788, CH: 3.008, FF: 2.291, SI: 2.513, FS: 3.582, SL: 2.789, ST: 3.61 },
    moveHide: 2.5,     // the share of pitches a hitter doesn't pick up: x (1 + moveHide x (move - 1)), at least 0 (a better
                       // pitch is harder to read; at Mastery 99, move 1.46, he misses reading 2.15x as many)
    moveSurprise: 1.5  // how far an unread pitch fools him: x (1 + moveSurprise x (move - 1)), at least 0 (B3.pitch fool)
  };

  // Movement from spin (R2.1c, docs/overhaul/phase2-r21.md section 2; Claude's defaults where not said). Each pitch's induced
  // vertical break (ivb, inches up), horizontal break (hb, inches to his arm side) and rpm start from P2's league models
  // (tools/lib/audit/out/P2.json, MLB 2025 pitcher-seasons, least squares): each is intercept + speed (mph) + arm angle (deg) +
  // (arm angle - 35)^2 + extension (ft), so a faster pitch spins more and a higher slot rides more (P3: four-seam ride against arm
  // angle r 0.72). sd is the residual SD [ivb in, hb in, rpm] around the model, the pitcher-to-pitcher spread the ratings fill:
  //   Spin     the pitcher's spin, z = (Spin - 50) / spinPoints, carries spinLoad of each type's rpm residual (P2: the rpm
  //            residuals share one cross-type factor, 0.43 of their variance); the rest is the pitch's own (ownLoad, from his id).
  //            The active spin scales the break (Magnus: break grows with the active spin over the speed), so the Spin part of
  //            the break is the type's break x that share of rpm. It counts in the hooks only where it takes the pitch farther
  //            from his fastball (a four-seamer: more ride and run; a curve: more drop), never against it (a cutter's or
  //            splitter's extra spin is played as nothing: the hooks get only Mastery there).
  //   Mastery  the pitch's own shape and polish: inches along the type's quality line (a four-seamer: along its own break, ride
  //            and run; every other type: away from the four-seamer, along the median difference between the two). Its league SD
  //            is the residual's share on that line (at most cap of either axis's), so Mastery's inches are P2's 1.6-3.6.
  //   own      what is left of each axis's residual, a fixed draw per pitcher and type from his id: the break's look, not its
  //            worth (the hooks don't read it; R2.4's joint generation may tie it to the ratings).
  // The hooks read a pitch's movement against its type's norm, q inches along the quality line, as move = 1 + q / unit (at least
  // min), with unit = the inches a Mastery step adds / (bridge.step x bridge.type): so a pitch at its type's norm (Spin 50, no
  // own draw) plays exactly as grade 1 did, and each Mastery point exactly as it did (tools/tests/bridge.test.js).
  // at: MLB 2025's median speed by type, arm angle and extension (L1), where each type's norm and quality line are taken.
  // stepsSd: the SD of Mastery's table steps over three generated leagues (players.js, after the curve and the cap).
  // eff: spin efficiency by type (P2's active-spin medians), the share of rpm that moves the ball, for the ladders.
  // speedSd (R2.1b review): a fixed speed offset per pitcher for the type, mph from his id, so the league's slider and curve
  // speeds spread as MLB's (L1: p5-p95 81.4-89.8 and 73.7-84.8 mph; the engine had 0.82 and 0.56 of those widths).
  // air: the break x (the park's air density / the league's mean park's)^air (L1: Coors' pitch break 0.804 [0.797, 0.813] of
  // elsewhere's at 0.82 of its density: ln 0.804 / ln 0.82). It moves the inches thrown, not the hooks (the ball's flight already
  // carries Coors in B3.ball's air; the hooks reading it is R2.3's or the architect's call).
  // fadeSpin: rpm lost a point of fade (the fade lowers spin a little; the hooks' fade is Mastery's, PITCH.fade.mastery).
  // R2.1f (tools/breakscatter.js, tools/lib/audit/r21f-targets.json; every number MLB 2025's, Claude's defaults unless marked):
  // effP: each pitcher's own spin efficiency (owner's choice, Dec 12): Savant's active spin by type across pitchers, percentiles
  //   5/25/50/75/95 (%), read at his own draw (B3.ratings.residOf's e, from his id: never saved). The card's Gyro is 100 less it.
  // effLink: how efficiency moves the break, inches a point [ivb, arm-side hb]: each pitcher-season's mean break less P2's model,
  //   on his active spin with his rpm held (n 75-499 by type; 2024 and 2026 within a few hundredths). A low-efficiency four-seamer
  //   rides and runs less; a gyro change-up loses lift and fade; a curve's efficiency is its drop. Its spread is taken out of his own
  //   draws (ev, eh), never Mastery's or Spin's, and capped by them (effCap of what an axis's own draws hold), so a type's
  //   pitcher-to-pitcher break spread stays P2's; it counts in the hooks (B3.tune.moveOwn), centred on the type's mean efficiency.
  // scatter: each throw's own break (owner's choice, Dec 12: the hung slider and the perfect one): v, h the SDs (in) of a normal
  //   draw a pitch, r their correlation; MLB's within pitcher-season spread (50+ pitches of the type) less the engine's own spread
  //   before it (speed, the day, the parks: tools/pitchladder.js before R2.1f). k: Mastery tightens it (a polished pitch repeats):
  //   the scatter x exp(-k x his Mastery z - k^2), k the true SD of the log scatter across pitchers that their break size and
  //   release's repeatability don't explain (split halves of odd and even games, partial r 0.54-0.89 by type: pitchers differ
  //   consistently); the - k^2 keeps the league's mean square scatter MLB's.
  const MOVE = {
    model: {
      FF: { v: [7.364, -0.009, 0.154, -0.002, 0.516], h: [2.222, 0.161, -0.184, -0.001, -0.364], s: [801.478, 17.639, -0.497, -0.003, -20.11], sd: [1.641, 2.666, 133.5] },
      SI: { v: [-23.333, 0.135, 0.24, 0, 1.642], h: [13.975, 0.092, -0.119, -0.003, -0.472], s: [593.134, 17.475, -0.614, -0.006, -1.399], sd: [2.532, 1.683, 129.32] },
      FC: { v: [-25.751, 0.355, 0.006, -0.001, 0.304], h: [-14.616, 0.188, -0.097, 0, -0.088], s: [1646.99, 16.708, 0.259, -0.03, -117.517], sd: [2.851, 1.828, 168.56] },
      SL: { v: [-28.189, 0.296, -0.043, 0.001, 0.92], h: [-17.348, 0.203, 0.016, -0.001, -0.756], s: [2546.49, 8.576, -0.53, -0.001, -130.196], sd: [3.07, 2.567, 203.89] },
      ST: { v: [0.532, -0.056, -0.103, -0.001, 1.32], h: [-28.982, 0.155, -0.017, -0.001, 0.512], s: [1749.877, 26.526, 0.878, 0.041, -215.97], sd: [2.899, 2.482, 214.354] },
      CU: { v: [-21.601, 0.201, -0.207, 0.002, 0.607], h: [-55.246, 0.471, 0.206, 0.001, -0.066], s: [3267.76, 7.729, -3.596, 0.171, -185.609], sd: [3.578, 2.968, 253.6] },
      CH: { v: [5.582, -0.132, 0.22, 0, 0.4], h: [14.192, 0.047, -0.083, 0, -0.145], s: [1728.33, 4.821, -1.817, 0.062, -46.977], sd: [2.933, 2.088, 285.44] },
      FS: { v: [-15.553, 0.092, 0.211, 0.002, 0.344], h: [8.808, 0.209, -0.049, -0.003, -2.096], s: [-1271.92, 45.596, -6.451, 0.008, -164.138], sd: [2.568, 2.377, 257.86] }
    },
    at: { speed: { FF: 94.39, SI: 93.76, FC: 89.65, SL: 86.39, ST: 82.46, CU: 79.82, CH: 86.26, FS: 84.95 }, arm: 38.78, ext: 6.48 },
    stepsSd: { FF: 1.113, SI: 1.172, FC: 1.157, SL: 1.182, ST: 1.182, CU: 0.837, CH: 1.121, FS: 1.025 },
    eff: { FF: 0.913, SI: 0.868, FC: 0.467, SL: 0.313, ST: 0.502, CU: 0.726, CH: 0.911, FS: 0.861 },
    spinPoints: 12.2, spinLoad: 0.66, ownLoad: 0.75, cap: 0.8,
    bridge: { step: 0.12, type: { SL: 0.957, ST: 0.957, CU: 0.869, CH: 1.06, FS: 0.974 } }, // the old grade's step (RATE.mastery.step x TYPE.gradeStep)
    min: 0.3,
    speedSd: { SL: 1.5, ST: 1.75, CU: 2.8 },
    air: 1.1,
    fadeSpin: 2,
    // R2.2s (Claude's default): the least rpm a pitch shows, so the models' low tail (a slow splitter with low Spin and a low own rpm draw
    // reached 120 rpm in the R2.2s league) stays inside MLB's range. rpm moves no ball (the break is its own sum), so only the number
    // shown and logged changes.
    rpmFloor: 600,
    effP: {
      FF: [72.67, 84.8, 91.3, 95.8, 99.1], SI: [69.29, 79.78, 86.75, 92.8, 98], FC: [24.28, 37.65, 46.7, 55.4, 66.63], SL: [15.81, 23.53, 31.3, 39.18, 50.2], ST: [33.55, 43.48, 50.2, 57.33, 67.72],
      CU: [41.7, 61.4, 72.6, 82.18, 93.5], CH: [68.72, 83.1, 91.1, 96.5, 99.1], FS: [65.5, 77.83, 86.05, 91.95, 96.95]
    },
    effLink: { FF: [0.105, 0.253], SI: [0.162, 0.09], FC: [0.181, 0.024], SL: [0.051, -0.111], ST: [-0.132, -0.147], CU: [-0.174, -0.058], CH: [0.164, 0.106], FS: [0.111, 0.091] },
    effCap: 1,
    scatter: {
      FF: { v: 1.566, h: 2.079, r: -0.106, k: 0.087 }, SI: { v: 2.071, h: 1.925, r: -0.145, k: 0.121 },
      FC: { v: 2.277, h: 2.151, r: 0.342, k: 0.138 }, SL: { v: 2.416, h: 2.085, r: 0.207, k: 0.204 }, ST: { v: 2.781, h: 2.957, r: 0.15, k: 0.112 },
      CU: { v: 2.144, h: 2.236, r: 0.027, k: 0.148 }, CH: { v: 2.566, h: 2.31, r: -0.083, k: 0.191 },
      FS: { v: 3.038, h: 2.918, r: 0.05, k: 0.171 }
    },
    // R2.3s3 (phase2-r23.md 6.3 item 4; state.md 251, 252): two per-type weights in the hooks, 1 (today's) for a type not listed.
    // scType: the share of a throw's own scatter (sc) the hooks read. The break still scatters as thrown; only how much a hung or
    //   extra-sharp throw plays as one changes. Fitted so the hanger rows (pitchladder R21f.hanger, seeds 1-3, runs per 100 pitches,
    //   least-breaking tenth less most-breaking within the pitcher) land on MLB 2025's: SL 0.33 [-0.35, 1.01], FS -0.21 [-2.20, 1.61].
    // spinType: the type's own Spin effect on the quality line, spinRel x the norm's break on the line (today's at 1), is scaled by it,
    //   in the hooks and in the break as thrown; the part that comes from his own speed and release (the break there less the norm's)
    //   and the off-line part of Spin's break are unchanged. So the cutter's extra spin moves it along its line (more cut) and the
    //   splitter's toward the fastball, as MLB's pitcher-seasons do (r23s3/spin.js: in a Spin z, FC +0.62, FS -0.37, MLB's in / SD x
    //   spinLoad). FS's norm has almost no break on its line (-0.07 in), so its factor is large; spinQ (Mastery's share) is unchanged.
    scType: { SL: 0.13, ST: 0.13, FS: 0 },
    spinType: { FC: -4.04, FS: 42.5 }
  };
  // A type's model at a speed, arm angle and extension: [ivb, hb, rpm].
  function moveModel(type, speed, arm, ext) {
    const m = MOVE.model[type], a2 = (arm - 35) * (arm - 35);
    const f = (c) => c[0] + c[1] * speed + c[2] * arm + c[3] * a2 + c[4] * ext;
    return [f(m.v), f(m.h), f(m.s)];
  }
  // A type's constants: norm [ivb, hb, rpm] at MOVE.at, the quality line (dv, dh), Mastery's inches a step (step), the hooks'
  // unit, Spin's inches a z on the quality line (spinQ, at least 0), Spin's share of rpm a z (spinRel), and the own draws' SDs
  // (ev, eh inches; es rpm). Every type has one (a type outside the models plays as a four-seamer's line, unit 1).
  // Kept once worked out (a pitch reads it several times); a tool that changes MOVE calls B3.tune.moveClear().
  let moveCache = {};
  function moveClear() { moveCache = {}; }
  function moveType(type) {
    return moveCache[type] || (moveCache[type] = moveTypeOf(type));
  }
  function moveTypeOf(type) {
    const M = MOVE, A = M.at;
    if (!M.model[type]) return { norm: [0, 0, 0], dv: 0, dh: 0, step: 0, unit: 1, spinQ: 0, spinRel: 0, ev: 0, eh: 0, es: 0 };
    const b = moveModel(type, A.speed[type], A.arm, A.ext), sd = M.model[type].sd;
    let dv = b[0], dh = b[1];
    if (type !== 'FF') { const f = moveModel('FF', A.speed.FF, A.arm, A.ext); dv -= f[0]; dh -= f[1]; }
    const n = Math.hypot(dv, dh); dv /= n; dh /= n;
    const vv = sd[0] * sd[0], vh = sd[1] * sd[1];
    const spinRel = M.spinLoad * sd[2] / b[2];               // Spin's share of the rpm (and of the break) a z
    const sv = spinRel * b[0], sh = spinRel * b[1];          // Spin's break a z, inches
    const spinQ = Math.max(0, sv * dv + sh * dh);
    // Mastery's variance on the line: the residual's there less Spin's, capped so neither axis is all Mastery.
    let a2 = vv * dv * dv + vh * dh * dh - spinQ * spinQ;
    a2 = Math.max(0, Math.min(a2, M.cap * Math.min(dv ? vv / (dv * dv) : Infinity, dh ? vh / (dh * dh) : Infinity)));
    const step = Math.sqrt(a2) / M.stepsSd[type];
    const unit = step / (M.bridge.step * (M.bridge.type[type] || 1));
    // R2.1f: his own efficiency's part of the break comes out of his own draws' (each axis capped at effCap of them).
    const ev0 = Math.sqrt(Math.max(0, vv - a2 * dv * dv - sv * sv)), eh0 = Math.sqrt(Math.max(0, vh - a2 * dh * dh - sh * sh));
    const ef = effStats(type), lk = M.effLink[type] || [0, 0];
    const cap = (x, own) => (ef.sd > 0 ? Math.sign(x) * Math.min(Math.abs(x), M.effCap * own / ef.sd) : 0);
    const efV = cap(lk[0], ev0), efH = cap(lk[1], eh0);
    return {
      norm: b, dv: dv, dh: dh, step: step, unit: unit, spinQ: spinQ, spinRel: spinRel,
      ev: Math.sqrt(Math.max(0, ev0 * ev0 - efV * efV * ef.sd * ef.sd)), eh: Math.sqrt(Math.max(0, eh0 * eh0 - efH * efH * ef.sd * ef.sd)),
      es: M.ownLoad * sd[2],
      efV: efV, efH: efH, effMean: ef.mean, effSd: ef.sd
    };
  }
  // A type's efficiency across pitchers as drawn (effP read at a normal z, clipped as B3.ratings' draws at 3 and to 0-100):
  // { mean, sd } in points (a sum over a fine grid of z).
  function effStats(type) {
    const P = MOVE.effP[type];
    if (!P) return { mean: 0, sd: 0 };
    let w = 0, m = 0, m2 = 0;
    for (let z = -3; z <= 3.0001; z += 0.01) {
      const d = Math.exp(-z * z / 2), e = effAt(type, z);
      w += d; m += d * e; m2 += d * e * e;
    }
    m /= w;
    return { mean: m, sd: Math.sqrt(Math.max(0, m2 / w - m * m)) };
  }
  // A pitcher's efficiency (points, 0-100) at his draw z: the type's percentiles read at z.
  function effAt(type, z) { return Math.max(0, Math.min(100, pctAt(z, MOVE.effP[type]))); }
  // His own efficiency for a type (a share, 0-1) from his own draws (B3.ratings.residOf's e); without one, the type's median.
  function effOf(type, own) {
    return own && Number.isFinite(own.e) && MOVE.effP[type] ? effAt(type, own.e) / 100 : (MOVE.eff[type] || 0);
  }
  // The break his own efficiency adds [ivb, hb] inches (0 without a draw: the norm).
  function effBreak(type, own) {
    if (!own || !Number.isFinite(own.e) || !MOVE.effP[type]) return [0, 0];
    const K = moveType(type), x = effAt(type, own.e) - K.effMean;
    return [K.efV * x, K.efH * x];
  }
  // Mastery's scatter multiplier for a pitch (R2.1f): exp(-k z - k^2), z his Mastery in the league's SDs of its table steps.
  function scatterOf(type, steps) {
    const S = MOVE.scatter[type];
    if (!S || !S.k) return 1;
    const z = (steps || 0) / (MOVE.stepsSd[type] || 1);
    return Math.exp(-S.k * z - S.k * S.k);
  }
  // The hooks' movement for q inches against the type's norm on its quality line: 1 at the norm (B3.pitch reads it).
  function moveOf(type, q) { return Math.max(MOVE.min, 1 + (q || 0) / moveType(type).unit); }
  // R2.1d: the hooks read the break as thrown against the type's norm on its quality line. The norm is the type's model at the
  // pitch's own speed and the pitcher's own arm angle and extension (P2: the expected movement for his slot), at the league's mean
  // park; so what counts is Spin's and Mastery's inches, his own draws and the park's air (Claude's default: the slot and speed act
  // through their own hooks, the approach angle and R2.3's slot novelty, not twice). b: the model [ivb, hb] at his speed and release;
  // qm: Mastery's inches (less the fade); sp: Spin's share of the break (spinRel x z); own: his own draws; air: the park's multiplier.
  // Worked out on the line (the thrown inches less the norm, projected), so at Spin 50, no own draws and the mean park it is qm exactly.
  // R2.1f: sc, this throw's own scatter { v, h } inches (B3.pitch draws it), counts the same way: a hanger plays as one.
  // R2.3s3: x MOVE.scType on the scatter's share; Spin's norm part x MOVE.spinType (spinExtra; 1 for a type not listed: today's).
  function moveHook(type, b, qm, sp, own, air, sc) {
    const K = moveType(type), bd = b[0] * K.dv + b[1] * K.dh, w = scW(type);
    return air * (qm + sp * bd + spinExtra(type, sp) + moveOwn(type, own) + (sc ? w * (sc.v * K.dv + sc.h * K.dh) : 0)) + (air - 1) * bd;
  }
  function scW(type) { const w = MOVE.scType && MOVE.scType[type]; return Number.isFinite(w) ? w : 1; }
  function spinW(type) { const w = MOVE.spinType && MOVE.spinType[type]; return Number.isFinite(w) ? w : 1; }
  // R2.3s3: the inches on the quality line MOVE.spinType adds to Spin's part (sp = spinRel x his z): (spinType - 1) x sp x the norm's
  // break on the line, the same at every release; 0 at spinType 1.
  function spinExtra(type, sp) {
    const w = spinW(type);
    if (w === 1 || !sp) return 0;
    const K = moveType(type);
    return (w - 1) * sp * (K.norm[0] * K.dv + K.norm[1] * K.dh);
  }
  // His own draws' inches on the type's quality line (R2.1d: they now count in the hooks; R2.1f: his own efficiency's with them).
  function moveOwn(type, own) {
    if (!own) return 0;
    const K = moveType(type), e = effBreak(type, own);
    return (K.ev * (own.v || 0) + e[0]) * K.dv + (K.eh * (own.h || 0) + e[1]) * K.dh;
  }
  // A pitch's hook inches expected at the type's norm release and speed and the mean park, for the CPU's pitch mix (usePull): q (his
  // rating's, Mastery's and Spin's at spinQ), Spin's part taken as thrown (spinRel x the norm's break on the line, which for a cutter or
  // splitter is a little below 0 where spinQ held it at 0), and his own draws.
  function moveExpect(type, q, spin, own) {
    const K = moveType(type), bd = K.norm[0] * K.dv + K.norm[1] * K.dh;
    return (q || 0) + (K.spinRel * bd * spinW(type) - K.spinQ) * (spin || 0) + moveOwn(type, own);
  }
  // A park's break multiplier: its air density against the league's mean park's (BALL.air's ref and height, unscaled: k is the
  // owner's size for the ball's flight), to MOVE.air. P2's models are the league's, so the mean park is 1.
  function airBreak(elev) { return Math.exp(-MOVE.air * ((elev === undefined || elev === null ? BALL.air.ref : elev) - BALL.air.ref) / BALL.air.height); }

  // How each pitch type plays (on top of its speed and movement in B3.data.PITCH).
  //   bite      extra *where* spread (inches): late, hard-to-track movement
  //   surprise  share of the unread movement (inches) that becomes *where* error
  //   lift      degrees added to the launch angle: the type's usual tilt (sinkers and splitters on the
  //             ground, four-seamers in the air)
  //   miss      MLB's whiff % per swing for the type (Savant 2024 pitch-arsenal leaderboard; sliders with sweepers):
  //             only for breaking a tie for the put-away pitch (B3.ratings.putAway)
  // The release point from Extension and Arm Slot (R2.1b; PITCH.release): { ext ft, armAngle deg, relZ ft up, relX ft to his arm
  // side, perc } for a rating, a tendency and his rubber spot's z (0 the middle). perc is the share of his release speed a hitter
  // feels (perceived speed): (60.5 - MLB's median extension) / (60.5 - his), so a pitcher at the median is felt at his own speed
  // and a foot more extension about +1.7 mph at 94 (P6: +1.68 a foot, 60.5 / (60.5 - extension) geometry).
  const Z5 = [-1.6449, -0.6745, 0, 0.6745, 1.6449];
  function pctAt(z, ys) {
    let i = 0;
    while (i < 3 && z > Z5[i + 1]) i++;
    return ys[i] + (ys[i + 1] - ys[i]) * (z - Z5[i]) / (Z5[i + 1] - Z5[i]);
  }
  function releaseOf(extension, armSlot, rubberZ) {
    const R = PITCH.release, rad = Math.PI / 180;
    const ext = pctAt((extension - 50) / R.points, R.ext), ang = pctAt((armSlot - 50) / R.points, R.angle);
    return {
      ext: ext, armAngle: ang,
      relZ: R.shoulder + R.arm * Math.sin(ang * rad),
      relX: R.side + R.arm * Math.cos(ang * rad) + R.rubberSd * (rubberZ || 0),
      perc: (60.5 - R.ext[2]) / (60.5 - ext)
    };
  }
  Object.assign(PIT, releaseOf(50, 50, 0)); // the placeholder pitcher: MLB's median release

  const TYPE = {
    //   reach     (R2.3j3b, s2's fit, state.md 257; Claude's default carried, the architect's named setting) the bat's reach (SWING.radius)
    //             x this for the type, the fair core growing with it: each type's contact on swings lands on MLB's
    //   chase     multiplier on SWING.chaseSd (the extra spread per foot outside the zone; step 1.5 task 4): an off-speed
    //             pitch off the plate is still breaking away from the bat (MLB 2024 whiff % of swings: fastballs 16.2 in
    //             the zone and 32.1 outside it, off-speed pitches 19.3 and 52.8)
    //   breaking  an off-speed pitch: Recognition's breakRead scales its bite (Session 12)
    //   foolTime  the move (the grade until R2.1c) also scales the timing error when he doesn't read it (Session 13: a change-up's
    //             or splitter's grade is its speed change as much as its movement; a curve's is its drop)
    //   (gradeStep, Session 30, M2 step 2.1a task 4, sized each type's grade a Mastery step so its whiff ladder climbs as MLB's does:
    //             the change-up's most, the curve's least, MLB 2024-2026 from the 5th to the 95th percentile 18.1 to 46.4 and 20.5 to
    //             44.5, the slider 20.0 to 47.5. R2.1c keeps those sizes as MOVE.bridge.type, the hooks' unit.)
    //   moveSd    (R2.1c, was gradeSd) the whole *where* spread x move^moveSd (Session 19: a four-seamer's ride or a sinker's sink beats the
    //             bat; MLB 2024-2026, four-seam whiff % across pitchers 12.7 to 32.0 at the 5th and 95th percentiles, velocity
    //             explaining r 0.34 of it). Session 30: the off-speed pitches below an average grade too ([0.5, 0]): a flat
    //             breaking ball or change-up is easier to put the bat on, so the ladder keeps falling below 40 (it read as one level,
    //             about 19% whiffs, from 20 to 40 [MLB 12-20]: below a grade of about 40 every pitch was read and fooled no one)
    // Session 12 (step 1.5 task 4, with one read per pitch): fastballs' bite +0.15, off-speed pitches' bite x 0.4 and
    // surprise 0.15 (an unread pitch now carries the whole surprise, a read one none), so the whiffs by type and zone
    // follow MLB's. Session 13 (the grades' reach): the curve's surprise 0.085 (was 0.15: its drop against a fastball is
    // 26 in, so an unread curve was nearly always missed; MLB's curve whiff at an average grade, 32.8%).
    // R2.4 step 4b5: every reach again (4b2's, x 0.99), since where each type lands changes how often it is missed: whiffs by type and the league's
    // strikeouts at MLB's (were FF 1.039, SI 1.303, FC 1.083, SL 1.01, ST 1.165, CU 1.044, CH 1.022, FS 0.951).
    // R2.4 step 4b8: every reach again (4b5's, x 0.97 to 1.05), since hitters now swing at each type where MLB's do. Was FF 1.0504, SI 1.3196,
    // FC 1.1059, SL 0.9861, ST 1.1009, CU 1.0395, CH 1.0593, FS 0.9949.
    FF: { bite: 0.65, surprise: 0.12, lift: 6, miss: 21.9, chase: 0.7, moveSd: [0.3, 0.8], reach: 1.0264 },
    SI: { bite: 0.15, surprise: 0.12, lift: -6, miss: 13.5, chase: 0.7, moveSd: [0.15, 0.3], reach: 1.2846 },
    FC: { bite: 1.05, surprise: 0.12, lift: 1, miss: 23.7, chase: 0.7, reach: 1.109 },
    SL: { bite: 0.64, surprise: 0.15, lift: 0, miss: 33.8, chase: 2.3, breaking: true, moveSd: [0.5, 0], reach: 0.9891 },
    // R2.4b: the sweeper is the slider's row with its own whiffs (reach) and platoon edge (side: x both PLATOON numbers, 1 for a type
    // without one; MLB 2025's whiffs a swing, same side less opposite: sweepers 6.5 points, sliders 3.3).
    ST: { bite: 0.64, surprise: 0.15, lift: 0, miss: 31.9, chase: 2.3, breaking: true, moveSd: [0.5, 0], reach: 1.137, side: 2.05 },
    CU: { bite: 0.52, surprise: 0.085, lift: -1, miss: 33.0, chase: 2.3, breaking: true, moveSd: [0.5, 0], reach: 1.0917 },
    // Session 34 (step 2.1e item 8, owner's choice: the change-up's speed gap as a new job): gapDrop 1.16 (an unread change-up ends
    // that many inches lower a mph of gap beyond 8.1, before the surprise's share), surprise 0.15 -> 0.22 and gradeStep 1.174 -> 1.06
    // (its level and ladder with the smaller, MLB-sized gap: 10.9 mph under an average fastball before, 8.1 now). Whiff +1.17 a mph
    // of gap at the same fastball [MLB +1.16] (was +0.20); the league's change-up whiff 17.2-48.8, median 30.4 [18.1-46.4, 31.4].
    CH: { bite: 0.6, surprise: 0.22, lift: -4, miss: 31.9, chase: 2.3, breaking: true, foolTime: true, moveSd: [0.5, 0], gapDrop: 1.16, reach: 1.0756 },
    FS: { bite: 0.6, surprise: 0.15, lift: -8, miss: 35.1, chase: 2.3, breaking: true, foolTime: true, moveSd: [0.5, 0], reach: 1.0198 }
  };

  const SWING = {
    radius: 2.75,      // bat radius plus ball radius, inches: a bigger *where* error misses
    foulBack: 0.575,   // R2.2b (Claude's default): 0.575, was 0.545: with effort gone hard swings foul where they whiffed, so pitches per PA
                       // rose 3.83 -> 3.95 on gametest's teams [MLB about 3.89], now 3.90. The share of radius past which contact is a glancing foul (tipped back; step 1.5, was 0.52: about
                       // half of all bat contact is foul, as in MLB; Session 12, 0.45; Session 22, was 0.42: with the wider
                       // spray more fouls come from balls hit outside the lines, so fewer are tipped back; 0.445 in the spray
                       // fit, 0.463 in the level fit; Session 23, 0.465 in the spray refit, 0.495 for strikeouts 22.7% and 3.89 pitches per PA on the target table;
                       // Session 25, was 0.495: with timeFoul's fouls, for strikeouts and pitches per PA again), for a pitch at foulRef mph ...
    foulRef: 88,       // ... and it narrows as (foulRef / pitch speed)^foulPow (step 1.5 task 4: a faster pitch is fouled
    foulPow: 2.5,      // back more often; MLB 2024: 43% of swings at fastballs are fouls, 32% at off-speed pitches)
    foulSpeedShare: 0, // share of this pitch's own speed in that (Session 13; the rest is the type's typical speed, PIT.velo x
                       // its share): 0 keeps the fastball/off-speed split without tying a pitcher's velocity to his BABIP (with
                       // 1, from 50 to 20 Velocity his BABIP fell .290 to .258 and pop-ups rose 9.5 to 15.2%).
                       // Session 30 (M2 step 2.1a task 4, the owner's Velocity top-up, stopped under the owner's rule): 1 gave per mph
                       // of fastball K% +1.70 [MLB the same pitcher year to year +1.69] with whiffs +0.99 [across pitchers +0.93]
                       // (paired replays, 116,000 PA; with 0, +1.28 and +1.00) and BABIP stayed flat, but fouls rose 1.0 per swing per
                       // mph [MLB about +0.05 across 249 pitchers], and the generated starters' strikeouts spread past MLB's: K% as far
                       // above the median as MLB's top 5%, 9.4% of starters (0.5: 8.6%; 0: 7.5%) [5], the population's K% 13.2-32.5
                       // [15.6-31.7]. MLB's K per mph across pitchers is +0.99, and the population is across pitchers.
    missMs: 80,        // a *when* error past this many ms misses the ball
    timeRadius: 0.7,   // share of the bat's reach (radius) lost at missMs; scales with the square of the *when*
                       // error (step 1.3: so velocity and Timing move whiffs, not only exit speed)
    timeFoul: 0.6,     // share of the fair core (foulBack) lost at missMs, with the square of the *when* error: a mistimed swing that
                       // reaches the ball is fouled away more often (Session 25, owner's choice to fix Velocity's exit-speed miss; Claude's
                       // default for the mechanism). Per mph of fastball the engine's exit speed against fell 0.39 mph and hard-hit % 0.81
                       // points (MLB +0.05 / +0.15): a harder thrower's late swings were weak balls in play, through the bar's timing part
                       // (about 0.28 mph) and timeLoss (about 0.21). With this, TIMING.sdPow 3 and SWING.bar refitted: -0.05 / -0.09 on
                       // three seeds' average, whiff +0.93 [+0.93], K% +1.38 (was 1.36) [+1.69]
                       // R2.1b (Claude's default): 0.6, was 1.5, with veloSd 2.7: mistimed contact fouled less, so a hard thrower's
                       // strikeouts grow less than his whiffs (across pitchers K% was 1.4 x whiffs a mph, MLB 1.1 x)
    // Location: pitches far from the middle are harder to square up (inches of extra spread per foot).
    edgeFrom: 0.8,     // feet inside the zone's edge from which location starts to matter (step 1.4: from near the
                       // middle, so a pitch down the middle is the easiest to hit; it was 0.4)
    edgeSd: 2.4,       // per foot from edgeFrom inside the edge outward
    chaseSd: 3.0,      // per foot outside the zone, on top of edgeSd
    veloSd: 2.7,       // the whole spread x (his fastball / PIT.velo)^veloSd (Session 13: Velocity brings whiffs, not weak
                       // contact; real per mph, the same pitcher year to year: whiff +1.65, K% +1.69, exit speed -0.16).
                       // Session 31 (owner's choice: MLB's year-to-year numbers; the size Claude's default), was 2.5: paired
                       // replays per mph K +1.79, whiffs +1.52 (were +1.33, +1.03); one knob moves both, K a little faster.
                       // Session 36 (step 2.1g item 2): 3.7, was 4.2, for the rushed hitter's extra chases (CPU.swing.rush):
                       // K +1.81 [+1.69], whiffs +1.51 [+1.65]
                       // R2.1b (Claude's default): 2.7, was 3.7, with timeFoul 0.6, for MLB's across-pitcher slopes (whiff 0.86
                       // [0.68, 1.06], K% 0.94 [0.75, 1.13] a mph; were 1.01 and 1.32 over three seasons). The same pitcher's
                       // year-to-year slopes (tools/velo.js) fall to about K +1.4, whiffs +1.2, under MLB's +1.69 / +1.65: the two
                       // can't both hold while the generator ties stuff to velocity (R2.4's joint)
    todaySd: 0.012,    // R2.1b (Claude's default): the spread also x exp(todaySd x his speed today over his usual), so the day's
                       // fastball counts more than veloSd alone gives it (G-SEP, MLB +0.017 [0.013, 0.022] whiff a mph; 0.013 without)
    chaseMove: true,   // an off-speed pitch's extra spread off the plate (TYPE.chase above 1) scales with its move (Session 13; was chaseGrade)
    locLoss: 0,        // share of exit speed lost per foot from edgeFrom inside the edge outward (step 1.3; step 1.5,
                       // was 0.08; Session 23, was 0.04: the bar's location part, SWING.bar, carries it)
    chaseOff: 1.9,     // an off-center hit's loss (offLoss) grows by this share per foot outside the zone (Session 21, Claude's
                       // default: a chased pitch is mostly met weakly, a squared-up one still hard; Statcast 2024, 54,043 pitches:
                       // 82.5 / 78.8 / 74.3 mph at 0-0.2 / 0.2-0.4 / 0.4-0.7 ft off the zone, the engine's 86.3 / 85.8 / 82.6, now
                       // about 86 / 80 / 74)
    collision: 0.2277, // R2.3d2 (the fallback of the architect's pre-set rule, state.md 219; R2.3d1's hold, state.md 218: the squared-up exit-speed lever holds the runs at launch share 0.5 with PIT.soft 0.89 kept, 0.2277 by a line through seeds 1-3; was 0.23). exit speed = collision x pitch speed at the plate + (1 + collision) x bat speed, for a
                       // squared-up ball (step 1.5: Savant's 0.23 with bat speed in real units; step 1.4 had 0.12)
    contactAll: 1,     // Contact's reach (step 1.5 task 4): the location and movement parts of the *where* spread are
                       // multiplied by (his Contact spread / an average hitter's) to this power (0: Contact moves only its
                       // own part, as in steps 1.2-1.5 task 3; 1: the whole spread)
    costLA: 0.12,      // R2.2b (Claude's default, the plan's split): the launch angle reads the *where* error / cost^costLA, so a faster
                       // bat's extra spread moves contact and misses more than the launch angle's spread: LA spread across hitters
                       // +0.07 a mph, attack angle held [MLB +0.09, 0.01-0.17] (0: +0.30; 1: -1.45). B3.pitch.resolve.
    speedCost: 0.035,  // R2.2b (Claude's default, B3, links off): 0.035, was 0.04, with effort near 0 (whose removal steepened zone contact
                       // per mph): across hitters whiff +1.28 a mph [MLB +1.37, 1.18-1.57], zone contact -1.12 [-1.00, -1.15 to -0.83].
                       // A faster bat costs accuracy (step 1.5, owner's choice, Session 10): the *where* spread is
                       // multiplied by e^(speedCost x mph of his average bat speed above BAT.batSpeed), tuned so each mph
                       // moves whiffs, squared-up % and average exit speed as across real hitters (tools/ratingstats.js)
    barrelCost: 0.003, // R2.2b (Claude's default, B3, links off): 0.003, was 0.0035, with effortBar: mean exit speed +0.71 a mph [MLB 0.645,
                       // 0.58-0.72], its 90th percentile +0.83 [0.854, 0.80-0.90] (at 0.0035 +0.67 and +0.78). And along the bat (the same choice): exit speed is multiplied by e^(-barrelCost x those mph), so
                       // each mph of average bat speed adds about as much exit speed as across real hitters (0.57 mph
                       // on average, 0.83 at the top) instead of the squared-up formula's 1.23
    effort: 0.005,     // R2.2b (Claude's default, B3): 0.005, was 0.5 (+11.2 whiff points per SD of a swing's own bat speed against MLB's
                       // +0.48 [0.20, 0.76]; at 0 the engine gives about +0.44, at 0.01 +0.70, so nearly all of it is gone). The
                       // share of the *where* spread added per standard deviation of a swing's bat speed above his own
                       // average (taken off below it): a harder swing than his usual is less accurate (step 1.5)
    effortBar: 0.2,    // R2.2b (Claude's default, B3's effort): the bar's noise (bar.sd) x (1 + effortBar x z) for a swing z SDs over his
                       // own average, so a harder swing gains less exit speed than its bat speed gives: within a hitter +0.64 mph a mph
                       // [MLB +0.62, 0.59-0.65] (0: +0.84), while its whiffs barely move (effort). B3.pitch.resolve.
    batSd: 3.8,        // mph: one swing's bat speed against his average (step 1.5: Savant's fast-swing rate, 75+ mph,
                       // is about 19% of swings at a 71.7 average)
    batCap: 2.5,       // R2.2b (Claude's default, B3): 2.5, was 1.3, toward MLB's swing-z tail (p99 2.45; the engine's was 1.75, max
                       // 1.9); the exit speed's 90th percentile and blasts stay in their ladders.
                       // His hardest swing: batSd x this above his average (step 1.5: Raw Power is a ceiling; Statcast's
                       // hardest-hit balls stop near 110 mph for an average bat)
    plateShare: 0.9,   // pitch speed at the plate as a share of release speed
    offLoss: 0.34,     // R2.3f2 (the architect's ruling, state.md 212): back to 0.34, c3's hold undone. R2.3c3 (the architect's named hold, temporary: R2.3d re-levels; 0.30 Claude's default): 0.30, was 0.34, after the new
                       // flight (seeds 1-3 4.25 / 4.30 / 4.21 -> 4.34 / 4.43 / 4.37; 0.28 gave 4.40 on seed 1). R2.2e (Claude's default, the runs hold): 0.34, was 0.36 (the contact,barrel link at -0.1 took about 0.07 runs; seeds 1-3 4.28-4.33 -> 4.35-4.39). R2.2b: 0.36, was 0.37, with bar.loss 0.135. Exit speed lost at the glancing edge (scales with the *where* error to offPow; step 1.5, was 0.42
                       // with a square; Session 22, was 0.45: with foulBack's wider fair core; Session 23, was 0.485: with SWING.bar)
    offPow: 2.25,      // R2.2d (Claude's default, the architect's targets: home runs 1.07-1.21 a team-game, average near .245): 2.25, was
                       // 2.5, with offUnder 1.0: a ball met a little off center keeps less of its exit speed, so fewer near-misses carry out
                       // (seed 1, one season, with the launch fit: HR 1.35 -> 1.19, average .237 -> .247, runs 4.43 -> 4.49). The power: a near-center hit loses little, a mishit near the edge a lot (step 1.5)
    // Contact quality from Contact to Timing (Session 37, step 2.1h item 3, H-a; the size Claude's default): offLoss x (his Contact's
    // spread / the average's)^-(contactLoss x offPow) (B3.pitch.resolve), with Timing's square table wider (RATE.bat.square 0.9 ->
    // 0.87 a step). Generated hitters, at the same bat speed, per point of zone contact (Savant 2024-2026, 951 hitter-seasons):
    // squared-up % 0.508 -> 0.261 [0.226], exit speed +0.085 -> -0.031 [-0.041], hard-hit % +0.285 -> +0.026 [-0.175]; at 0.5 squared-up
    // fell to 0.113. Timing's squared-up ladder 20 -> 99 23.1 points wide [MLB 26.7; about 0.7x before]; Contact's zone contact and
    // whiffs unchanged; the hitters' wOBA spread .264-.392 [.265-.373] (was .269-.398).
    qualityBand: 'band', // R2.2s (plan check item 1): 'band' maps the quality offset inside the band the ball landed in (fair stays fair);
                       // 'contact' maps it inside the whole reach, so it decides foul or fair too (the variant; pitch.js resolve).
    foulLoss: 0.55, // R2.2e (Claude's default, the architect's R2.2s tails): a foul's off-center exit-speed loss x this (fouls are counted,
                    // never played), so fouls are squared up at MLB's share of fair balls' rate (24.4 % against 65.4 %, ratio 0.37). One season:
                    // 1 / 0.9 / 0.8 / 0.65 / 0.5 / 0.4 gave 0.28 / 0.29 / 0.29 / 0.32 / 0.39 / 0.48; the games are the same (no draws).
    contactLoss: 0, // R2.2s: retired (the quality offset carries Contact out of the contact quality); was 0.28.
    // (R2.2b note) R2.2b (Claude's default): 0.28, was 0.35: with effort gone a good-contact hitter's balls came off 1.9 mph softer than a
                       // poor one's (pitch.test.js, Contact 70 against 45 at the same timing; it was 1.0 before R2.2b), now about 1.0 again.
    offUnder: 1,       // R2.3j3b (C3, j3c): 1, was 0.7922. R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 0.8 to R2.3d1's re-fit at share 1 (0.784; tools/lib/audit/d1/shift.json). R2.2d2 (Claude's default, the architect's review of R2.2d: exit speed by batted-ball type): 0.8, was 1.0: a ball met
                       // under the center loses less than one met over it again, so fly balls and pop-ups come off harder than grounders (seeds
                       // 1-3, every ball in play, by launch-angle band under 10 / 10-25 / 25-50 / over 50: 87.3 / 92.1 / 89.6 / 77.7 -> about
                       // 88.1 / 92.5 / 91.1 / 80.5 mph [MLB 2024-2026 86.5 / 93.4 / 90.0 / 82.0]), the home runs held on the launch side
                       // (attack), not by flattening exit speed. R2.2d: 1.0, was 0.855: under the ball loses as much as over it; fly balls still come
                       // off harder than grounders (89.6 against 87.3 mph; they were 92.4 against 87.8). Share of that loss when the bat passes under the ball (step 1.5: Statcast's fly balls come off
                       // harder than its ground balls)
    timeLoss: 0.245,   // exit speed lost at missMs (scales with the square of the *when* error; step 1.5, was 0.45)
    lateLoss: 0,       // R2.3j3b (point G, j3a): 0, was 0.47: the depth's own loss (depthLoss) carries it. Was: a late swing loses this share more than an early one (step 1.5: the bat isn't up to speed yet;
                       // Statcast's opposite-field balls come off slower than pulled ones; Session 22, was 0.75: the engine's
                       // opposite-field fly balls came off 9.7 mph slower than its pulled ones, MLB's 6.6, now about 8)
    bar: {             // Along the bat (Session 23, owner's choice: a ball met off the wrong part of the bat, jammed or off the end,
                       // set by the pitch's side-to-side location and the swing's timing plus noise; it costs exit speed, keeps the
                       // launch angle; Timing makes it smaller and Deception larger). The error: inches from the barrel's sweet spot
                       // toward the handle (jammed, above 0) ...
      perFt: 11,       // ... per foot the pitch is inside (toward the batter; Session 25, was 9.1: with the larger noise, so pitches 0.7+ ft
                       // inside are still met under 80 mph about 45% of the time [53], as before)
      perMs: 0.18,     // ... per ms the swing is late (early: toward the end; Session 25, was 0.235: a harder thrower's later swings
                       // jammed him too much, so his exit speed against fell where MLB's doesn't)
      sd: 4.1,         // ... and its noise, inches (Session 25, was 2.3: it keeps the soft contact that the timing part and timeFoul's
                       // fouls took away; rated teams' exit speed 88.9 [89.2], grounders under 80 mph 10.8% of balls in play, was 11.4)
      loss: 0.135,     // R2.2b (Claude's default, the runs hold): 0.135, was 0.11, with offLoss 0.36: the top of the exit speeds back
                       // toward MLB's after effort's removal (90th percentile and max(EV, 88) a touch over MLB's medians). The share of exit speed lost 10 inches from the sweet spot (to the power pow), x jam when jammed
      pow: 1.8,
      jam: 1.35
      // Fitted (Session 23, two Nelder-Mead fits with offLoss, offUnder, timeLoss, locLoss, launchBase, BAT.launchSd and launchK)
      // on rated test teams against the 12 Wednesdays of 2024: balls in play by exit speed x launch angle (64 cells), their worth at
      // Statcast's expected BA and wOBA by exit speed x launch angle, squared-up efficiency (exit speed / (1.23 bat speed + 0.23
      // pitch speed)) and the share under 80 mph by the pitch's side-to-side location, the share at 0.8 or more, exit speed's
      // percentiles and by direction. Soft (under 85 mph) balls at 18-25 degrees 2.4% of balls in play [2.4], was 1.3; at 10-18
      // degrees 2.4 [2.4], was 1.6; pitches 0.7+ ft inside under 80 mph about 47% [53], was 29; xBA / xwOBA on contact .316 / .367
      // [.316 / .367], was .309 / .355 after the first fit
    },
    evSd: 2.5,         // exit-speed noise, mph (step 1.5, was 2.5: a swing's own bat speed carries most of the spread; Session 21: 2.5
                       // again, with chaseOff the exit speeds' 10th-90th percentiles 68 / 82 / 93 / 99 / 103.5 [69 / 80.5 / 91.5 / 99 / 104.5])
    attack: 10.35,     // R2.3j3b (point G, j3a's fit for the mean LA with the depth terms): 10.35, was 14.076. R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 12.25 to R2.3d1's re-fit at share 1 (15.90; tools/lib/audit/d1/shift.json). R2.2d2 (Claude's default with offUnder; the architect's review: home runs near 1.15): 12.25, was 14.5: the plane
                       // lower holds the home runs once fly balls come off harder (seeds 1-3 about 1.17 a team-game with launchCurveUnder and
                       // PIT.soft [1.07-1.21]); the league's median launch angle 13.0 -> about 11.6 [MLB 2024 13] and ground balls 44.8 ->
                       // about 47.1% of balls in play [MLB 2024-2026 43.8]. R2.2d (Claude's default, with launchCurve and heightLA): 14.5, was 15.8: the hitters' mean launch angle 13.9 -> about 12.8
                       // [MLB 13.4] and the hardest balls' 15.0 -> about 12.9 deg, so fewer reach the home-run band; launch angle of a dead-center hit at the middle of the zone, degrees (step 1.5, was 13.5; Session 12,
                       // 19.5: with one read per pitch fewer swings roll over an unread pitch; Session 22, was 17.5: the level fit
                       // (a Nelder-Mead with BAT.launchSd, foulBack, BAT.contactSd, offLoss and the two-strike takes, CPU.swing.take,
                       // on rated test teams against MLB 2024: launch angles by band and percentile, strikeouts and the share
                       // looking, whiffs, fouls, pitches per plate appearance, chase, with the spray kept). Launch angles are now
                       // compared by band, as the engine sorts its balls (12 Wednesdays of 2024, all balls in play: under 10
                       // degrees 44.6%, 10-25 22.3, 25-50 22.3, over 50 10.8; 10th / 50th / 90th percentiles -22 / 13 / 51): the
                       // engine's had 41.2 / 23.8 / 25.2 / 9.8, too few ground balls and too many fly balls, now 44.4 / 22.3 / 22.9 /
                       // 10.4
    launchCurveUnder: 0.166, // R2.3j3b (C3, j3c's lever, state.md 265 and 270): 0.166, was 0.6082 (R2.3d1's re-fit at share 1): fewer pop-ups. R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 1.05 to R2.3d1's re-fit at share 1 (0.166; tools/lib/audit/d1/shift.json). R2.2d2 (Claude's default, the architect's review: an asymmetric curve): the curve for a ball met under the
                       // center (offLA < 0) in place of launchCurve; see launchCurve. Unset, launchCurve serves both sides.
    launchBase: 0.709, // R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 0.75 to R2.3d1's re-fit at share 1 (0.668; tools/lib/audit/d1/shift.json). share of the hitter's launch noise (BAT.launchSd) on a dead-center hit, growing to all of it at the glancing
                       // edge (Session 23, with SWING.bar: MLB 2024's best-squared balls leave at 10.4 degrees with a spread of 15.5,
                       // the engine's had 14.7 / 18.8, so its hardest balls flew too high and too low)
    launchCurve: 0.1756, // R2.3d2 (the architect's ruling, state.md 219): launch shift share 0.5, halfway from R2.2d2's 0.3 to R2.3d1's re-fit at share 1 (0.051; tools/lib/audit/d1/shift.json). R2.2d2 (Claude's default; the architect's ruling: the pop-up target is the over-50 deg share, MLB 10.4%): 0.3 over the
                       // ball with launchCurveUnder 1.05 under it, was 0.75 both ways. One curve can't raise the over-50 share without widening
                       // each hitter's launch-angle spread (1.0 both ways: over 50 deg about 9.5% but spread 28 -> 30.8 deg [MLB median 28.45],
                       // a target R2.2d set and R2.2d2 holds); a flatter chop over the ball makes room for the pop-ups under it: over 50 deg
                       // 8.2 -> about 9.3%, the 90th percentile 46.3 -> about 48 deg [51], spread about 27.3. The pop-ups are outs, so the
                       // runs came back with PIT.soft (seeds 1-3). Under 1.2 gives about 10.3% but runs 4.23-4.36 at the same soft.
                       // R2.2d (Claude's default, B1's ladders): 0.75, was 1.5: each hitter's launch-angle spread 36.7 -> about 28 deg [MLB
                       // median 28.45], the league's 10th / 50th / 90th percentiles -31 / 14 / 62 -> about -22 / 13 / 46 [MLB 2024 -22 / 13 /
                       // 51], over 50 deg 14.0 -> about 8.2% of balls in play. At 1.5 an inch and a half off center gave about 100 deg. Per square inch: the *where* error's launch angle grows as off x (1 + launchCurve x off^2), so
                       // a ball hit far under the center pops up and one far over it is chopped (step 1.5)
    heightLA: 10,      // R2.2d (Claude's default): 10, was 13.5: four-seamers up popped up 22.7% of balls in play (over 50 deg), now about
                       // 14.4 [X3: 10.8-14.5], and the league's spread narrows with it. Degrees of launch angle per foot the pitch is above the middle of the zone (2.55 ft; step 1.5,
                       // was 7)
    // Session 23 (Claude's default): the spray refitted (sprayTop, pullAt0, sprayLA, insidePull, sprayBase, BAT.sprayNoise; a
    // Nelder-Mead with foulBack, on the same 12 Wednesdays) with ground balls' recorded angles x 0.95 instead of 0.75 (the squeeze
    // was wrong: tools/replay.js) and with who fields MLB's grounders and air balls (Statcast's hit_location): the engine's
    // pull-side corner infielder fielded 17.9% of its grounders [26.8], now 22-23; hits per ball in play on 2024's ball .316
    // [.320], was .309; grounders' bins weighted 0.2 (Statcast's coordinates for grounders cluster where the fielders stand).
    // The spray (Session 22, step 1.5 task 6, Claude's defaults: a Nelder-Mead fit with foulBack and offLoss on 12 Wednesdays of
    // 2024, 9,374 balls in play and 54,043 pitches: the spray's bins by type, fouls and foul outs, exit speed's percentiles and by
    // direction; DESIGN.md section 10, "The spray"). The tilted bat carries most of it: a ball hit under the center rises and
    // drifts the other way, one hit over it is driven down and pulled.
    pullAt0: -17,      // spray of a perfectly timed swing, degrees toward the pull side (minus is pull; step 1.5, was -6;
                       // Session 12, -7.5: fewer swings are early on an unread pitch, and more pitches are fastballs; Session 22, -16)
    sprayPerMs: 1.05,  // degrees of spray per ms of *when* error (early pulls, late goes the other way; Session 22, was 1.0)
    insidePull: 19.4,  // degrees toward the pull side per foot the pitch is inside (Session 22, was 12: the measured slope,
                       // diluted by the noise, now near MLB's 11-12 for air balls)
    sprayBase: 0.78,   // share of the batter's spray noise on a dead-center hit, growing to all of it at the glancing edge
                       // (step 1.5: a squared-up ball goes where the bat points; a mishit squirts; Session 22, was 0.35: hard-hit
                       // balls went too often to the pull side, MLB's go everywhere)
    sprayLA: 0.66,     // R2.3j3b (point G, j3a): 0.66, was 2.25 (the depth curve, depthPull, carries the opposite-field push). Was: degrees toward the opposite field per degree of launch angle he gets from hitting under the
                       // ball's center (step 1.5: a ball hit under slices the other way; Statcast 2024: 27% of fly balls
                       // are pulled and 57% of pop-ups go the other way, against 49% of ground balls pulled; Session 22, was 1.4)
    sprayTop: 0.41,    // degrees toward the pull side per degree of launch angle he loses hitting over the ball (Session 21 hook;
                       // Session 22, was 0)
    sprayCap: 34,      // degrees of lift (either way) past which sprayLA and sprayTop add no more (Session 21 hook; Session 22, was
                       // 99: a pop-up drifts the other way no further than a high fly ball, so fewer slice foul)
    sprayAng: 0,       // degrees toward the opposite field per degree of launch angle above sprayMid (toward the pull side below it,
    sprayMid: 15,      // within 30 degrees either way; Session 21 hook, at no effect: the Session 22 fit found 0.04)
    // R2.4 step 4b8 (Claude's default): misses by strikes. Ours missed 2.5 points of swings too seldom with no strikes and 0.9 and 0.75 too often
    // with one and two [MLB 2024-2025, at like places]; now -0.5, -0.1 and +0.3.
    noStrike: 1.062,   // x his *where* spread with no strikes (was 1): he swings freely
    oneStrike: 0.971,  // the same with one strike (was 1)
    twoStrike: [0.7825, 1], // R2.4 step 4b8: the share 0.7825, was 0.80 (above). R2.2b (Claude's default, B3): the mph 1, was 2 (adjusted two-strike bat speed -2.00 against MLB's -1.03
                       // [-1.13, -0.92], now about -1.00); the spread share stays (whiffs -6.0 points [-5.92]). With two strikes a hitter shortens up (step 1.4; Session 12, was 0.64: MLB 2024 whiffs 25.9% of
                       // swings before two strikes and 24.5% with two): [share of his *where* spread, mph of bat
                       // speed he gives up (step 1.5; it was 4% of exit speed)]. Session 65 (Claude's default): 0.80, was 0.75,
                       // for the league's strikeouts: K 21.2% [MLB 2022-2026 22.1-22.7], now 22.5 (starters 22.0 [21.6-22.1],
                       // relievers 23.1 [22.4-23.6]); two-strike whiffs were 21.8% of swings [24.5]. The bat speed stays 2: at 1
                       // the runs came back through home runs (1.28 a team-game [1.07-1.21]), as with a livelier ball
    // R2.1d (X3, B1; Claude's sizes): the approach angle. A hitter expects a fastball to come in at the angle its type's norm would
    // at that speed and spot (the median release, the norm's break): one flatter by dvaa degrees ends higher than his bat, so the
    // *where* error's mean moves vaa.in inches under the ball a degree (more whiffs up and more pop-ups and fly balls; a steeper
    // one, more ground balls). Additive only (X3: no approach x attack-angle interaction). types: the fastballs.
    vaa: { in: 0.45, types: { FF: 1, SI: 1, FC: 1 } }, // in: X3's four-seamers-up pop-up gap, flat minus steep 3.7 points (one season: 0 gives -0.1, 0.25 1.6, 0.5 4.7, 1.0 6.0; three seasons: 0.4 2.3, 0.5 5.1, 1.0 7.2)
    shapeSd: [0.09, 0], // R2.1d: 0.12 -> 0.09 with the tilt's 8 -> 6 degrees (scaled alike, so it stays about value-neutral). The shape's counterweight (step 1.4, owner's choice: value-neutral): share of the
                       // *where* spread taken off per unit of ground-ball shape (easier to square up), and
                       // added per unit of fly-ball shape (harder). Session 19, with the 8-degree shape: refitted (was
                       // [0.112, 0.09], which on Session 18's code cost +0.29 runs a team-game at +1 and saved 0.27 at -1); the
                       // value bends (a big tilt either way moves hitters off their best launch angle), so +-0.5 and +-1 are
                       // balanced within about +-0.1 runs. Session 24 (step 1.5 task 7): refitted again (was [0.137, 0.065]:
                       // after Session 23's flight, a fly-ball shape at -1 saved 0.24 runs; a larger fly-ball share saves
                       // more, as a harder-to-square ball is weak contact): over seeds 1-3, +0.5 / -0.5 / +1 / -1 cost
                       // +0.05 / +0.09 / -0.03 / -0.02 runs a team-game. Session 25 (with Velocity's fix, SWING.timeFoul): was
                       // [0.125, 0.015], -1 saved 0.13 over seeds 1-3; now +0.06 / +0.09 / -0.00 / -0.07
    // Swing path (owner's choice, Session 11: a hitter's own shape; the sizes are Claude's defaults): per unit of
    // R2.3j3a / j3b (Gate 1's depth link, point G, state.md 259 and 266; C3, 265; K1, 298; the architect's named settings):
    // depthMap: the swing's *when* error (ms, tm) to MLB's contact depth (inches, out front above 0), the engine's and MLB's balls-in-play
    // quantiles; depthPull: degrees toward the opposite field by depth (in place of sprayPerMs x tm); depthLoss: the exit speed kept by
    // depth; depthLA: degrees added to the launch angle by depth (C3: MLB's launch angle by depth fifth). Knots ascending, straight
    // lines between, flat past the ends (pitch.js knots).
    depthMap: {
      tm: [-76, -29, -23, -19, -15, -12, -10, -7, -5, -3, -1, 2, 4, 6, 9, 12, 15, 19, 24, 31, 78],
      depth: [71.59, 43.08, 40.09, 38.12, 36.58, 35.25, 34.04, 32.95, 31.92, 30.92, 29.94, 28.96, 27.98, 26.97, 25.92, 24.77, 23.51, 22.05, 20.2, 17.43, -5]
    },
    depthPull: { at: [-1.73, 25.62, 29.3, 32.78, 37.1, 67.59], deg: [75.69, 32.61, 4.39, -0.99, -29.36, -86.96] },
    // depthLoss: C3's + t x (E1's - C3's), knot by knot (tools/lib/audit/r23j3b/blend.js), t the one fitted lever (runs at 4.45 on
    // seeds 1-2, t in 0-1): t = 0, the bound (seeds 1-2 4.50 / 4.46 at t = 0), so C3's table (j3c).
    depthLoss: { at: [-1.73, 25.62, 29.3, 32.78, 37.1, 67.59], mul: [1.2439, 0.9208, 0.992, 0.9876, 1.0794, 1.0552] },
    // R2.3j3b2 (the architect's named lever, phase2-r23.md 6.3 item 1l; fitted to the opposite fly balls' 100+ mph share, MLB 8.0 %):
    // the exit speed kept at depthLoss's deepest knot, in place of its mul[0] (C3's 1.2439, kept above for the record; pitch.js).
    // 0.975, was C3's 1.2439: fitted on seeds 4-7 (7.99 % there).
    // R2.3j3b3 (the architect's named lever, 6.3 item 1q): 1.04, was 0.975 (j3b2), refitted on seeds 1-6 to the opposite fly balls'
    // 100+ mph share (MLB 7.96 %, cache v2 2024-26): 8.21 % there.
    depthDeep: 1.04,
    depthLA: { at: [-5, 23.51, 27.98, 31.92, 36.58, 71.59], deg: [-21.36, -3.77, 8.69, 9.87, 4.38, -2.46] },
    // swingPath (+1 Lift, -1 Ground-ball), degrees added to his launch angle (real: the 15th and 85th percentiles of
    // hitters' average launch angle sit about 4.5 degrees from the median), degrees of spray toward his pull side
    // (real: +0.8 pull points per degree of launch angle), and the share of his *where* spread added (taken off for
    // Ground-ball): the counterweight that keeps it about value-neutral (real: +0.19 whiff points per degree).
    // R2.2e (continuous, per SD of Swing Path from 50; owner's choice Dec 11: "Lift slightly better", sized to MLB; the sizes
    // Claude's defaults): the bridge was the buckets' sizes / THIRDS (3.7 -> 2.87, pull 5 -> 3.88, pathSd [0.0271, 0.0155]), which
    // played as the buckets did but made +1 SD of mean LA worth only 0.35 runs a degree [B4 about 0.81: +3.8 runs per 600 PA per
    // SD of mean LA]. Fit by paired replays (tools/swingpath.js, 1500 games): pathSd [0, 0] 0.70 a degree; [0, -0.02] 0.82 (Lift
    // would need a smaller *where* spread than Balanced to reach B4, so no real whiff cost); 3.2 with [0, 0.005]: Lift +1 SD
    // +1.57 runs (+4.2 deg), Ground-ball -1 SD -4.23 runs (-4.4 deg), about 0.67 a degree, 3.1 runs per MLB SD [3.79, CI
    // 1.86-5.81]; the hitters' mean LA 5th-95th 6.8-20.8 deg [B1 5.6-21.0]. Lift keeps a whiff cost (smaller than MLB's
    // +0.19 points a degree) and its pop-ups. pathPull stays at the bridge: 7.75 or 11.6 turned Lift's worth negative (pulled
    // grounders go foul, strikeouts rise), so the pull ladder's width stays a miss for a later packet.
    pathLA: 3.2,
    // R2.3j3b (K1, state.md 298; owner's choice, Dec 18): pathPull halved, 5 / THIRDS (3.88) -> 1.938 degrees a SD; Lift still pulls more.
    pathPull: 1.938,
    // R2.3j3b (K1's M3, j3d; the architect's named setting): inches of contact depth (out front above 0) a SD of Swing Path, for the
    // depth's own terms only (depthLoss, depthLA, depthPull, the recorded depth): MLB's lifters meet the ball further out front.
    pathDepth: 0.5,
    pathSd: [0, 0.005], // [share taken off per SD of Ground-ball, share added per SD of Lift]
    foulLine: 45       // the foul lines, degrees from straightaway center
  };

  const TIMING = {
    refMph: 92,        // timingSd is the spread at this pitch speed
    sdPow: 3,          // the spread grows as (speed / refMph) to this power (step 1.4; was +60% per 10 mph, floored; Session 25, was 6:
                       // Velocity's whiffs come from SWING.veloSd, and a harder thrower's wider timing spread made weak contact, not whiffs)
    latePerMph: 6,     // ms late per mph well above the hitter's timingTop (Velocity attacks Timing; Session 13, was 8: with
                       // SWING.veloSd carrying Velocity's whiffs, less of it goes into late, weak contact)
    lateSoft: 4,       // mph over which lateness eases in around timingTop (step 1.4: a soft step, so every
                       // mph of Velocity counts; 8 x 4 x ln(1 + e^((speed - top) / 4)) ms)
    gearUp: 0.6,       // share of his fastball's lateness a hitter makes up by starting earlier, on every pitch
    // R2.2c (spec 6.1, owner's choice: the temporal error is Barrel's plus a small hidden per-hitter draw; the sizes Claude's
    // defaults, fitted with tools/batladder.js to B1's contact-depth ladders): each hitter's own lean (ms SD) and consistency
    // (SD of the log of his timingSd multiplier), independent of each other and of every rating (BAT.timingLean, timingCons).
    // lean: 2.5 ms, so the hitters' mean contact depth spreads as MLB's (tools/batladder.js, seed 1, two seasons: p5-p95 23.8-36.0 in,
    // width 1.1x [MLB 23.8-34.8]; at 0 it was 0.45x) and depth goes with pull as MLB's (r 0.38 [0.37]). At 8 ms (MLB's spread if the
    // engine's ms were a quarter of Savant's) pull's spread reached MLB's but each SD of lean cost 3-4 runs per 600 PA, over the
    // gate (+-1, tools/timingdraw.js). cons: 0.045, with Barrel's share of timingSd cut (RATE.bat.timingSd 0.85 -> 0.98), so timing
    // consistency goes with zone contact at about r -0.15 [MLB -0.09; it was -0.70 with Barrel's whole share]. At 0.093 its spread
    // relative to the median was MLB's (p5 / p95 0.87 / 1.15 of it [0.89 / 1.15]) but each SD was worth about 2 runs per 600 PA
    // (the engine prices timing scatter where MLB's barely does), over the gate, so it is shrunk to about half and its spread
    // stays narrower than MLB's (said in state.md section 171).
    lean: 2.5,
    cons: 0.045,
    readShare: 0.45    // share of an unread speed change that shows up as timing error (hitters adjust mid-swing)
  };

  // Handedness (owner's choice, Session 3): a small platoon edge for hitters facing opposite-handed
  // pitchers. Its size is set and reported at calibration (step 1.4).
  const PLATOON = {
    recognition: 0.03, // recognition added against an opposite-handed pitcher (taken off against same-handed)
    contactSd: 0.03    // share of the *where* spread taken off against an opposite-handed pitcher (added against same)
  };

  // Ball flight, fielding, throws and running (M1 step 1.2 task 7).
  // Off keys (R2.3i, the final review's finding 9; comments only): live code that changes nothing at today's values, kept on
  // purpose for the later fielding pass (state.md 218a, 233). They are not calibration: don't read them as fitted.
  //   onRunCap 1000          no cap on the infielder's off-balance cost (ball.js still takes the min() on every throw)
  //   mishitBox 0            no mishit slowing the batter out of the box (R2.3f5's mechanism, built and off), so
  //   mishitMid, mishitTop   are read by nothing that matters while mishitBox is 0
  //   contact.mis            worked out on every contact (pitch.js) for mishitBox; nothing reads it while mishitBox is 0
  const BALL = {
    // Session 21 (step 1.5 task 6, Claude's default): drag, dragPow, lift and liftFull refitted on 4,296 real air balls (Statcast,
    // 12 Wednesdays of 2024, 10-70 degrees and 70+ mph, each one's own exit speed, launch angle and spray through this flight):
    // the gap to Statcast's distance falls from 30 to 23 ft rms, and the home runs (367 against MLB's 369) peak at 25-35 degrees
    // as MLB's do. Before, balls at 20-30 degrees fell 10-16 ft short and those at 35+ carried 20-60 ft too far (at 100-105 mph
    // and 35-40 degrees, 61% home runs against MLB's 26%), so high fly balls fell in and left the park too often.
    // R2.3c3 (the architect's choice, state.md 202; fitted in R2.3c2, start A, on every 2024-2026 air ball in audit-cache-v2 with
    // the carry spread below in, Denver left out, hookFrom held at 13): drag 0.00158 -> 0.001706, dragPow 0.77 -> 0.542, lift
    // 0.00123 -> 0.001667, liftFull 29 -> 43.3, sliceLift 0.016 -> 0.0100, hookLift 0.025 -> 0.0161, hookTo 27 -> 25.6. The
    // distance gap's cell rms 8.91 -> 7.28 ft, home runs +8.2% -> +1.7% of MLB's (tools/carryfit.js, carryfit-r23c2.json).
    drag: 0.001706,    // R2.3c3 (was 0.00158). Air drag per foot for 2024's ball (step 1.5: 0.00165; before that 0.0018; Session 21: 0.00161; Session 23: refitted
                       // with the hook spin below, on the same air balls from 6 degrees: the distance gap by launch angle x direction
                       // 18.7 -> 5.4 ft, home runs 369 [369])
    live: 1.0,         // the league's ball: its drag is drag x live. Session 64 (owner's choice: the run level of MLB 2022-2026, reversing
                       // Session 22's livelier ball): 1, MLB 2024's own ball. The league as played (tools/eraspread.js, 8 seasons) scores
                       // about 4.4 runs a team-game [MLB 2022-2026 4.28-4.62], .243 / .317 / .394, 1.2 home runs. Before:
                       // (owner's choice, Session 22: a livelier ball, near 2019's, so the
                       // league scores 4.6-4.7 runs with more home runs and SLG than the bands; 1 is the 2024 ball the flight was
                       // fitted on, which tools/replay.js uses for real balls). Rated teams at 1 / 0.981 / 0.969 / 0.95 / 0.932:
                       // runs 3.89 / 4.15 / 4.35 / 4.67 / 5.00, AVG .234 / .239 / .242 / .248 / .254, home runs 1.14 / 1.29 / 1.43 /
                       // 1.62 / 1.81 a team-game. Session 37 (step 2.1h item 1): 0.95 -> 0.960, so the league keeps the owner's runs band with
                       // hit batters on base (about 1% of plate appearances, +0.12 runs a team-game, and walks +0.3 points from the pitches
                       // inside): on generated teams at 0.958 / 0.962 runs 4.77 / 4.71 (two seeds), SLG .426 / .423, home runs 1.50 / 1.47
                       // (they were 4.85, .434, 1.58 at 0.95 with hit batters); 0.960 with the zone table's +0.008. Session 39 (M2 step
                       // 2.3, Claude's default): 0.960 -> 0.980, the level re-measured on the league as played (rest, injuries, the
                       // reserves and the bullpen shuttle: reserve pitchers throw about a third of the innings at an ERA about 1 run
                       // higher, as MLB's depth arms do, so the league at 0.960 scored 5.00-5.10): leagues 1 / 2 at 0.98 runs 4.72 /
                       // 4.57, AVG .251 / .245, OBP .322 / .319, SLG .418 / .408, home runs 1.36 / 1.34. Rated teams (everyone 60,
                       // the calibration's context) now play below the band: the league's 60 is the active players' average, and
                       // the depth that also plays is below it.
    dragRef: 140,      // ft/s (95 mph) at which the first flight's drag is `drag` ...
    dragPow: 0.542,    // R2.3c3 (was 0.77) ... and it grows as (dragRef / speed) to this power below it, falls above it (step 1.5: 0.3): the drag
                       // crisis, so a high fly ball slows and dies near its peak
    lift: 0.001667,    // R2.3c3 (was 0.00123): backspin lift per foot on balls hit in the air (step 1.5: 0.00065, before that 0.0009; Session 21: 0.00117)
    sliceLift: 0.0100, // R2.3c3 (was 0.016): share of that lift lost per degree a ball goes toward the opposite field (step 1.5: it leaves with
                       // slice spin; Statcast 2024 fly balls carry 338 ft pulled, 326 to center, 285 the other way)
    hookLift: 0.0161,  // R2.3c3 (was 0.025). Session 23 (hook spin, Claude's default): share of full lift taken off per degree a low ball goes toward the pull
    hookFrom: 13,      // side past hookFrom degrees short of straightaway, ...
    hookTo: 25.6,      // R2.3c3 (was 27) ... fading to none at hookTo degrees of launch angle (it may push the ball down: topspin). Real pulled line
                       // drives come off a topped swing and dive: on Statcast 2024's air balls at 10-14 degrees pulled 30+, 183 ft [the
                       // engine's had 234], at 18-22 degrees 9 home runs [27]; now 176 ft and 12
    liftFull: 43.3,    // degrees of launch angle at which backspin (and lift) is full; less below it (Session 21: was 35; R2.3c3: was 29)
    // The carry spread (R2.3c3, the architect's choice, state.md 202; sized in R2.3c2 from the real distances' split into park,
    // game and ball parts, on 25-50 degree balls, where the home runs are): spinSd, a per-ball draw of backspin made with the
    // contact (B3.pitch: contact.spinZ), the ball's lift x max(0, 1 + spinSd z), so no draw turns backspin into topspin; airSd,
    // a per-game draw of the day's air made at the game's start (B3.game: g.airZ, carried in each contact as contact.airZ), the
    // air's density (so drag and lift both) x (1 + airSd z), on the batted ball's flight only (the pitches' break doesn't read
    // it: under a tenth of an inch). About 9.8 and 4.9 ft of carry at 25-50 degrees; real 100 mph, 28 degree balls spread 17.1
    // ft, the engine's 16.3 (8.0 without). A contact without the draws (tools/replay.js, tools/flightfit.js) flies at z = 0.
    spinSd: 0.386,
    airSd: 0.0359,
    dt: 0.02,          // integration step in the air, seconds
    sample: 0.1,       // the ball's path is kept every this many seconds (fielding and the play script)
    startHeight: 3,    // feet: the ball's height at contact
    bounceUp: 0.42,    // share of the downward speed kept on a bounce
    // R2.3j3b (s2 / n1, state.md 247 and 257; the architect's named settings): an air ball's first bounce on the outfield grass
    // (launched at 10+ degrees, landing grassFrom ft or more from home) keeps grassOn of its forward speed (ball.js).
    // R2.3j3b2 (the architect's named lever, 6.3 item 1l): grassOn 1.0, was 0.6 (j3b), fitted on seeds 4-7 to MLB's doubles (1.61 a
    // team-game; 1.610 there), at its physical ceiling (no forward speed lost on that bounce).
    grassOn: 1.0,
    grassFrom: 150,
    // R2.3j3b2 (the architect's named lever, phase2-r23.md 6.3 item 1l; fitted in 0-15 to the low power tercile's bloops' hit rate,
    // MLB .669): feet the outfielders play deeper along their own angles than B3.data.FIELD.pos. 15, the range's top: the bloops stay
    // under MLB's there (.633 on seeds 4-7), and deeper lets more drop (j3f: .575 at 0).
    // R2.3j3b3 (6.3 item 1q, the range 0-15 ft, fix (b)): refitted to the bloops on seeds 1-6, still at the top: .639 there at 15 ft.
    ofDeep: 15,
    bounceOn: 0.72,    // share of the forward speed kept on a bounce (step 1.5, was 0.78: hard grounders reach fielders
                       // as often as Statcast's do)
    bounceFric: 1.07,  // friction on a bounce (Session 21, Claude's default): the forward speed lost is bounceFric x (1 + bounceUp) x
                       // the downward speed, at most down to bounceOn (the rolling limit), so a skimming grounder keeps its speed
                       // and a steep chop doesn't. Before, every bounce took bounceOn's share: real grounders at -10 to 0 degrees
                       // and 90-100 mph are hits 30-33% of the time (Statcast 2024), the engine's 6-9% on the same balls.
                       // Fitted with reach, glove and catchAt below on 9,374 real balls in play (12 Wednesdays of 2024, each
                       // through this engine's flight and fielding with average fielders, ground balls' directions x 0.75 as
                       // Savant's own pull shares say; tools/replay.js): hits .318 of them [.317], total bases .499 [.507], the
                       // error by exit speed and launch angle about half what it was
    rolling: 4,        // ft/s of bounce below which the ball rolls (slowing at a steady rate)
    rollDecel: 9.2,    // ft/s per second a rolling ball slows (grass). R2.3j3b3 (the architect's named lever, 6.3 item 1q): 9.2, was 9, fitted on
                       // seeds 1-6 to doubles (MLB 1.579 a team-game, j3b2's measure on cache v2): 1.575 there
    wallBack: 0.1,     // share of speed a ball keeps bouncing off the wall. R2.3j3b3 (the architect's named setting, 6.3 item 1q; j3t's, state.md 324): 0.1, was 0.2
    maxTime: 12,       // seconds: a guard
    reach: 8.3,        // feet: a fielder can catch a ball this high (with a reach or jump; Session 21: was 8)
    glove: 4.4,        // feet: a fielder gets a ball this far from where he stands (arm, glove, lean; Session 21: was 4)
    diveReach: 4,      // feet a dive (a diving stop or catch) reaches past the glove
    wallReach: 10.5,   // feet: a leap at the wall
    // Parks (M2 step 2.1b, Session 31; Claude's defaults): a park's air density is exp(-k x (elevation - ref) / height) of the
    // standard park's (height: the air's scale height, density -3.6% a 1,000 ft; ref: the league's mean elevation, so the
    // standard park is the average one; k sized with tools/parks.js so the owner's thin-air park, New Mexico at 5,310 ft,
    // plays about +10% runs). Outfielders play parkDepth of the fence's difference from the standard park's deeper.
    // R2.1d: k 0.2 -> 0.08. The pitches' hooks now read the thin air's lost break (MOVE.air), which alone took New Mexico from
    // +9.7% to +16.7% runs; the carry is refit so the park plays as before (tools/parks.js: +9.6%, Salt Lake +7.1%, was +7.0%).
    air: { height: 27500, ref: 806, k: 0.08 },
    parkDepth: 0.5,
    parkDepthMax: 20,
    fieldHeight: 3.5,  // feet: a bouncing ball this low can be fielded
    catchSd: 0.09,     // seconds: how sharply a catch's chance falls off with the margin
    catchAt: 0.045,    // seconds of margin for an even chance at a running or diving catch (Session 21: was 0.05)
    diveLoss: 0.6,     // seconds a diving stop adds before the throw
    getUp: 1.0,        // seconds a fielder loses chasing a ball he dove for and missed
    gather: 0.25,      // seconds to pick up a ball in the outfield
    accel: 20,         // ft/s per second: how fast runners and fielders reach top speed
    fieldSpeed: 0.35,  // share of a fielder's sprint-speed edge over the placeholder Speed that he runs to a ball with (Session 20,
                       // Claude's default: Statcast's sprint speed is a top speed on the bases, and a catch is a short burst where
                       // the jump and the route count more). Savant 2024-2025 OAA against sprint speed: center fielders +3.0 outs
                       // a ft/s (r 0.42, 122 seasons), corner outfielders +0.9-1.0; with the full edge the engine's center fielder
                       // gained 9-13 a ft/s, now 2.6-4.6 (left field 0.6-1.2)
    throwShort: 0.9,   // average speed of a throw as a share of release speed, up to 100 ft
    throwLong: 0.68,   // ... at throwFar and more (an arc, a bounce or a relay); in between it slides
    throwFar: 300,     // feet where a throw reaches throwLong's share
    tag: 0.12,         // seconds to apply a tag (a force needs none)
    playSd: 0.07,      // seconds: how sharply a close play's chance falls off
    turn: 0.12,        // seconds a runner loses rounding a base
    batterBox: 0.525,  // seconds out of the box after the swing, for a right-handed batter at RUN.speed (Session 20: was 0.3,
                       // which made home to first 4.31 s at the median Speed; Savant 2024-2025, 1,009 player-seasons: 4.45 s at
                       // 27.5 ft/s, both sides together, about 40% of them from the left)
    boxPer: 0.0345,    // seconds he gains out of the box per ft/s of Speed above RUN.speed (Session 20, Claude's default: fast
                       // runners also burst out quicker; with it home to first falls 0.128 s per ft/s, as Savant's, r -0.88;
                       // acceleration alone gives 0.094)
    lefty: 0.12,       // R2.3f2 (the architect's ruling, state.md 212: a measured value, not a fit): 0.12, was 0.08. Seconds a
                       // left-handed batter saves to first: Savant 2024-2026 sprint times, batters who bat one way only, at the
                       // same sprint speed a lefty is 0.11-0.125 s quicker (R2.3f1, state.md 211)
    mishitBox: 0,      // R2.3f5 (owner's choice, Dec 14: a mishit slows the batter out of the box; the size Claude's default, fitted):
                       // seconds added to the batter's start per unit of the ball's mishit loss above mishitMid (B3.ball.mishitOf)
    mishitMid: 0.181,  // ... the mishit loss of MLB's average ground ball in play (2024-2026, mapped at mishitTop), where the start stays batterBox
    mishitTop: 106,    // ... mph: a real ball's exit speed maps to its loss as 1 - ev / mishitTop (the engine's mean top over its balls in play, 105.9)
    pivot: 0.63,       // R2.3j3b3 (the architect's named lever, 6.3 item 1q): 0.63, fitted on seeds 1-6 to GIDP (MLB 0.650, j3b2's measure): 0.653.
                       // R2.3j3b (s2, state.md 257; the architect's named setting): 0.65, was 0.45. Seconds for the pivot man to catch and throw on a double play
    onRun: 0.036,      // R2.3f2 (the architect's named lever, state.md 212; the value Claude's default, fitted): 0.036, was 0.02 (x1.80):
                       // fitted on tools/replay.js's soft grounders (under 90 mph, under 10 degrees; every 2024-2026 ball in
                       // audit-cache-v2, Denver out, each with its batter's side, common random numbers) to MLB's in-park hits
                       // (the group's gap -.0125 -> 0 with BALL.lefty 0.12). Session 20:
                       // seconds an infielder adds to his catch-to-throw per foot he ran to a ground ball (Session 20, Claude's
                       // default: he sets his feet before he throws), fitted with the catch-to-throw in POS so infield hits
                       // (FanGraphs 2024-2025: 0.71-0.72 a team-game, bunt hits included) and grounded-into double plays
                       // (0.64-0.67) come out as MLB's
    onRunFree: 8,      // ... past this many feet (a ball hit near him is fielded set)
    onRunCap: 1000,    // R2.3f4 (state.md 216, the architect's ruling): ... and at most this many feet past it (the cost of an
                       // off-balance throw is mostly fixed; the run itself already costs time through his speed). 1000 = no cap
    adapt: 0.7,        // share of a batter's time to first above or below the average batter's that the infield makes up on
                       // plays at first (Session 20, Claude's default): it plays in and hurries against fast runners, and takes
                       // its time against slow ones. Fitted to MLB's infield hits by sprint speed (FanGraphs and Savant
                       // 2024-2025, 633 player-seasons with 250+ PA, bunts left out: 2.1% of balls in play under 26 ft/s, 2.5%
                       // at 27-28, 3.6% at 29+, +0.34 points a ft/s; without it the engine's rose 1.2 points a ft/s)
    infield: 125,      // feet: grounders past this have left the infield
    lead: [12, 18, 12], // feet: leads off first, second and third
    shuffle: [6, 8, 5], // feet a runner who isn't stealing adds on the pitch (his secondary lead), off each base
    shuffleV: 5,       // ft/s he is still moving toward the next base when the ball is hit
    chargeFt: 15,      // feet an outfielder must come in toward home to field a hit for it to count as charging it
    chargeGain: 0.3,   // seconds quicker his throw is then (momentum toward the infield)
    frontSp: 5,        // degrees: a grounder hit left of this is in front of a runner on second (he holds till it's through)
    armBlind: 0.5,     // share of a fielder's arm above (or below) his position's that runners don't see when they
                       // judge a throw (step 1.4: so a strong arm throws out runners who test it, not only holds them)
    dare: 0.08,        // seconds of margin a runner wants before taking an extra base: one number for every
                       // runner, not a player trait (owner's choice, Session 3)
    // R2.3j3b3 (the architect's named lever, phase2-r23.md 6.3 item 1q; j3t's scratch key, state.md 324, made real): seconds of margin
    // the batter-runner wants before stretching to third only (ball.js hit(): the stretch to second keeps BALL.dare). A league setting,
    // not a rating hook. At BALL.dare's 0.08 it plays as before.
    // Fitted on seeds 1-6 to triples (MLB 0.137 a team-game, cache v2 2024-26): -0.395 (0.140 there). A negative margin: the batter goes
    // for third on a ball the throw beats by up to about 0.4 s, never thrown out stretching (M1's rule).
    // R2.3j3s (6.3 item 1v): moved here from RUN.dareBat3, so it stays out of every player's run inputs (ratings copy RUN's keys).
    dareBat3: -0.395,
    // Break-even chance of being safe for taking third (3) or home (4) on a hit, by outs (0, 1, 2), from a
    // run-expectancy table: an out at third or home costs a lot with nobody out, little with two out
    // (Session 7; the rule by base and outs is the owner's choice, Session 8; the rates are Claude's default).
    // Still one rule for every runner, not a player trait.
    breakEven: { 3: [0.73, 0.73, 0.9], 4: [0.93, 0.75, 0.42] },
    dareShift: 0,      // seconds added to every break-even margin (a calibration knob)
    ofIn: 12,          // feet outfielders play in with a runner on second (Session 7, provisional)
    ofEffort: 0.55,    // share of an outfielder's top arm speed on a short throw after a hit, rising to all of it by
                       // throwFar (Statcast arm strength is his hardest throws; Session 7, provisional)
    halfway: 0.45,     // share of the way a runner goes on a fly ball that may be caught
    dropRead: 1,       // a runner at halfway breaks this many reads (RUN.read) after the ball drops
    dropSure: 0.4,     // seconds a fielder must be judged short of a ball in the air for runners to go before it lands
    dropJudge: 1,      // the runner's error judging that, as a multiple of his RUN.judge
    airRead: 2,        // ... and then he goes after this many reads (a line drive's freeze)
    foulRoom: 28,      // feet of foul ground beyond the lines where a foul fly can be caught
    backstop: 55       // feet behind home plate to the backstop
  };

  // Errors (Hands sets the multiplier). About 0.5 errors a team-game was the target (DESIGN.md section 7); R2.3r2 (state.md 300)
  // aims at MLB's 0.42-0.46: reached on error 0.20-0.24 and errors that only give the runners a base 0.11-0.19 a team-game.
  // ground, throw and fly are R2.3r1's ratios applied to the older values (named, not fitted: grounders 2.1x MLB, flies about 4x).
  const ERR = {
    ground: 0.01536,   // a fumbled ground ball (0.032 x 0.48, R2.3r2)
    throw: 0.00864,    // a wild throw, per 100 ft of throw (0.018 x 0.48, R2.3r2)
    fly: 0.00225,      // a dropped fly ball or line drive (0.009 x 0.25, R2.3r2)
    hard: 2,           // multiplier on a diving or running play
    adv: 0.0224,       // R2.3r2: an outfielder misplays a hit (the runners and the batter take a base more), x Hands; fitted on seeds 1-2 to 0.15 a team-game
    advIn: 0.5,        // R2.3r2: the same on a force play's relay, as a share of adv (named, not fitted)
    // R2.3r6 (state.md 337): catcher's interference, a chance per plate appearance at the batter's first swing (fitted on
    // seeds 13-14 to B-Ref's XI, 0.019 a team-game, r1 290), and the catcher's throw getting away on a steal that was safe,
    // a chance per such throw (fitted on seeds 13-14 to 0.010 a team-game, a measured ceiling, r6 fix (b))
    ci: 0.00057,       // fitted: at 0.00059, seeds 13 / 14 gave 0.0220 / 0.0177 (mean 0.01985), scaled to 0.019 (linear in the chance)
    stealThrow: 0.016  // fitted: at 0.017, seeds 13 / 14 gave 0.0090 / 0.0121 (mean 0.01055), scaled to 0.010
  };

  // R2.3r3 (phase2-r23.md 6.3 item 1j): wild pitches, passed balls, balks, pickoff-throw errors and the dropped third strike.
  // After a pitch with a runner on that isn't put in play and doesn't end the plate appearance (a ball, a called or swinging
  // strike), a wild pitch or passed ball has chance grid(depth, wide) x scale, league-wide. The grid is r1's MLB excess
  // advance per pitch with runners on (state.md 290, tools/lib/audit/r23r1/out/r23r1.json grid_noncore, 2024-26 pooled,
  // negatives clipped to 0), by depth below the zone's bottom as the statcast export reads it (szBot) and distance wide of
  // the plate (|x| - 0.83); the core (|x| <= 1, 1.5 <= z <= 3.5) has none. Every runner moves one base. pbShare of them are
  // passed balls (unearned runs), the rest wild pitches. After any pitch that leaves the plate appearance open, with runners
  // on, a balk or pickoff-throw error (every runner one base) has chance bk; bkShare of them are balks (earned), the rest
  // pickoff-throw errors (E-1, unearned). Strike three in the dirt (the grid's two lowest rows) with first open or two out
  // gets by the catcher with chance k3, and the batter takes first. No draws while a chance is 0.
  const WP = {
    scale: 1.576,      // x the grid: fitted on seeds 1-2 to B-Ref's WP + PB, 0.34 a team-game (a line through 3 points)
    pbShare: 0.15,     // passed balls' share of WP + PB (B-Ref 2024-26; named, not fitted)
    bk: 0.00145,       // balks + pickoff-throw errors, per pitch with runners on: fitted on seeds 1-2 to 0.07 a team-game
    bkShare: 0.52,     // balks' share of that (B-Ref 2024-26: 535 balks in 14,576 team-games = 0.0367; measured, named)
    k3: 0.0451,        // strike three in the dirt that gets by: fitted on seeds 1-2 to 0.010 a team-game
    szBot: 1.7208,     // the zone's bottom as the export writes sz_bot (ZONE.bottom + the ball's radius), feet
    depth: [-1.5, -1, -0.5, 0],          // row edges: depth (z - szBot) under -1.5, -1.5..-1, -1..-0.5, -0.5..0, 0 and up
    wide: [0, 0.5, 1, 1.5],              // column edges: |x| - 0.83 under 0 (over the plate), 0-0.5, 0.5-1, 1-1.5, 1.5 and up
    grid: [
      [0.11692, 0.13666, 0.16726, 0.22300, 0.31381],
      [0.02658, 0.03769, 0.05384, 0.07034, 0.13998],
      [0.00095, 0.00552, 0.01987, 0.05338, 0.12841],
      [0, 0, 0.00400, 0.02354, 0.08484],
      [0.00328, 0.00211, 0.00502, 0.02010, 0.09042]
    ]
  };

  // Steals: the runner against the pitcher's delivery, the pitch's flight and the catcher's throw.
  const STEAL = {
    delivery: 1.05,    // seconds from the pitcher's first move to release (from the stretch)
    secondLead: [3, 7], // extra feet of lead a stealing runner takes off first and off second
    sd: 0.12,          // seconds of noise on a steal play
    adapt: 0.8         // share of a runner's Speed edge (his time to the next base against a runner at the placeholder Speed)
                       // the battery makes up (Session 20, Claude's default): it holds fast runners and slide-steps, and pays slow
                       // ones less mind. MLB's steal success hardly moves with speed (FanGraphs and Savant 2024-2025: 75% under
                       // 25.5 ft/s, 75-79% from 25.5 to 29.5, 82% past 29.5); without it the engine's went 30% / 75% / 91%
  };

  // The CPU's choices (B3.manager.cpu, M1 step 1.3 task 10). Claude's defaults, tuned in step 1.4.
  const CPU = {
    // Steals (step 1.4): before each pitch the CPU judges the runner's chance (B3.ball.stealOdds: his jump
    // and Speed against the delivery and the catcher's release and Arm). Below `min` he stays; from there
    // to `full` his chance of going on this pitch rises to `rate`. Steals of third need more. He judges
    // his chance with an error of `judge` x his Baserunning's judge seconds on the margin.
    // green (Session 20): his chance of going on a pitch x e^(green x his ft/s over the placeholder Speed): fast runners get the
    // green light more often (MLB's attempts rise steeply with sprint speed while their success stays about flat).
    // Fitted: a lineup at Speed 40 / 80 tries 0.23 / 2.47 times as many steals as an average one [MLB, per time on first: 0.21 /
    // 2.3; attempts 2.0% of times on first under 25.5 ft/s, 12.8% at 27.5-28.5, 26.3% past 29.5].
    // Session 28: rate x 0.93 (was 0.09 / 0.05): the generated league's Speed leans by position sent more runners (1.04 attempts
    // a team-game [0.8-1]).
    // Session 65 (Claude's default): rate x 0.8 (was 0.084 / 0.047): the league as played tried 1.10 steals a team-game [MLB
    // 2022-2026 0.68-0.94; 0.88-0.94 since the 2023 rules], now 0.92 at 80-81% safe [75.4-80.2]; the leader 64 [41-73] (was 73),
    // 19 players with 30+ [6-24] (was 29).
    steal: { min: [0.68, 0.78], full: [0.85, 0.92], rate: [0.067, 0.038], twoOut: 0.6, judge: 0.8, green: 0.42 },
    // Tag-ups (step 1.4): the lead runner goes when he judges his chance (B3.ball.tagupOdds, plus his own
    // Baserunning error) is at least this, from second or from third.
    tagup: { need: { 2: 0.8, 3: 0.6 } },
    swing: {
      // A CPU hitter swings when the pitch looks to cross inside this line: feet from the edge of the zone
      // (below 0 inside), by balls (rows 0-3) and strikes (columns 0-2). He takes the corners early in the
      // count and protects the plate with two strikes; on 3-0 he waits for one down the middle.
      // Session 12: two strikes 0.09 ft tighter (MLB 2024 swings at 59.9% of two-strike pitches).
      // Session 15: before two strikes 0.05 ft looser, with more blind takes (below): MLB 2024's swing curve by feet from
      // the zone (tools/ratingstats.js, the population check's swing curves by thirds of hitters).
      // Session 18: two strikes 0.04 ft looser (was 0.15 / 0.15 / 0.13 / 0.1), with twoSd and the two-strike takes (below).
      // R2.4 step 4b5 (Claude's default under the owner's OK of Dec 24, 2026): line and take fitted together, count by count, to MLB 2024-2025's swings
      // in the zone and off it at like places, with the round corners (eyeRound) in: the 24 rates' average miss is 11% of what it was (about a third by two other measures, 482b). Was
      // [[-0.07, 0.01, 0.19], [-0.07, 0.04, 0.19], [-0.08, -0.02, 0.17], [-0.3, -0.05, 0.14]].
      // R2.4 step 4b8: again, with the types' own numbers (type, below) in. Was [[-0.0904, 0.0113, 0.1343], [-0.0578, 0.0252, 0.1936],
      // [-0.082, 0.0228, 0.215], [-0.2967, -0.0465, 0.1977]].
      line: [[-0.0818, -0.0064, 0.1097], [-0.0575, 0.0056, 0.176], [-0.0672, 0.0207, 0.2078], [-0.2941, -0.0248, 0.2316]],
      agg: [0.05 / THIRDS, 0.04 / THIRDS, 0.015 / THIRDS], // feet the line moves out per step of Aggressiveness, by strikes, for an average
                           // lean (judgeLean); in proportion to his own lean (Session 15: x 0.5, so the tendency stays about
                           // value-neutral with the fitted takes: each chase costs more than a first-pitch take)
      // Chance he takes all the way, whatever the pitch looks like, by balls and strikes.
      // Session 15: fitted count by count to MLB 2024's swings at pitches 0.4 ft or more inside the zone (0-0 52.0%, 0-1 84.6,
      // 1-0 71.2, 1-1 85.5, 2-0 66.0, 2-1 89.5, 3-0 17.7, 3-1 83.9; 109,184 Statcast pitches): real hitters take mostly the first
      // pitch and 3-0 (was [[0.24, 0.096, 0], [0.144, 0.08, 0], [0.24, 0.096, 0], [0.9, 0.12, 0]]).
      // Session 18: with two strikes 0.02 (was 0): frozen by a pitch he wasn't looking for (MLB 2024 takes 4.9% of two-strike
      // pitches 0.4 ft or more inside the zone; the engine took 2.8%, all from Discipline's noise).
      // Session 22: with two strikes 0.009 (was 0.02; the level fit, SWING.attack): strikeouts looking 25.6% of strikeouts on rated
      // teams, now 23.6 [MLB 2024 23.7].
      // R2.4 step 4b5: with line, above (two strikes back up: MLB's hitters let more strikes go by than ours did). Was [[0.44, 0.1, 0.009],
      // [0.22, 0.1, 0.009], [0.25, 0.03, 0.009], [0.8, 0.1, 0.009]].
      // R2.4 step 4b8: with line again; each is now the chance before the type's own share of its odds. Was [[0.4429, 0.1441, 0.0476],
      // [0.2817, 0.1236, 0.0456], [0.2954, 0.1145, 0.0442], [0.7951, 0.1493, 0.043]].
      take: [[0.457, 0.1366, 0.0306], [0.2913, 0.1163, 0.0326], [0.3142, 0.113, 0.0312], [0.8272, 0.1555, 0.0357]],
      // R2.4 step 4b8 (Claude's default): hitters treat each pitch type its own way (B3.manager's swing), as MLB's do: they let more fastballs
      // off the zone go by, chase more slow stuff, and take a curve or a sweeper all the way more often. lean: feet his line moves out for
      // the type; two: feet more with two strikes (only sinkers needed it: ours swung at 14 points too many of them off the zone); take: x the odds
      // that he takes it all the way. Fitted to MLB 2024-2025's swings at like places: the average miss by type is 16% of what it was off the
      // zone, 8% in it. Was none (every type alike: chases 28% at fastballs and at off-speed [MLB 25, 34], now 24 and 34).
      type: {
        FF: { lean: -0.0836, two: 0, take: 0.684 },
        SI: { lean: -0.091, two: -0.152, take: 1.025 },
        FC: { lean: -0.05, two: 0, take: 0.656 },
        SL: { lean: 0.074, two: 0, take: 1.045 },
        ST: { lean: 0.0762, two: 0, take: 1.694 },
        CU: { lean: 0.1662, two: 0, take: 2.269 },
        CH: { lean: 0.0919, two: 0, take: 0.763 },
        FS: { lean: 0.1304, two: 0, take: 0.71 }
      },
      aggTake: 0.45 / THIRDS,       // share of those takes an Aggressive hitter skips (a Patient one adds): he judges
                           // more pitches himself, which pays off with good Discipline (owner's choice). Session 15:
                           // was 0.6 (Aggressive moved zone swing 2x as much as chase; MLB's overall swing moves both alike)
      // With two strikes he commits sooner to protect the plate, so he judges where the pitch will cross more roughly: feet of
      // noise added (in quadrature) to his Discipline's judgeSd, the same for everyone (Session 18: MLB 2024's two-strike swing
      // curve is flatter than its curve before two strikes; the engine's had the same steepness, so it swung 2-3 points too
      // often in the zone and chased 3-5 points too little).
      twoSd: 0.15,
      // A harder thrower rushes his decision (Session 36, step 2.1g item 2, V1, owner's choice; the sizes Claude's default):
      // per mph of the pitcher's fastball over PIT.velo, his judgment noise x exp(sd) and his line `lean` feet toward a strike.
      // Sized by paired replays (tools/velo.js, both staffs at 40-80) to MLB's same pitcher a mph faster (real.js dvelo): chase
      // +0.69 [+0.70], zone swing +0.24 [+0.22], swing +0.42 [+0.48], exit speed -0.11 [-0.16] (were +0.15, +0.24, +0.17,
      // -0.09); walks +0.02 [-0.27] (were +0.24: the engine's at-bats still lengthen +0.048 pitches a mph [MLB +0.007]).
      rush: { sd: 0.021, lean: 0.0077 },
      side: { inside: 0.1, away: 0.06 }, // Session 37: feet nearer a strike off the inside edge, farther off the outside one (B3.pitch.look)
      // R2.4 step 4b5 (Claude's default): hitters let pitches off two edges at once go by more than pitches off one, as MLB's do. With the square
      // box they swung at 13.9 points too many of them (2.5 off one edge, 11.9 just inside a corner); now -0.7, 0.9 and 1.1 [MLB 2024-2025].
      eyeRound: 0.82,      // the radius of the corners of the zone a hitter swings at, feet (was 0: square)
      eyeOut: 0.097,       // feet nearer a strike every pitch looks (was 0), which gives back the swings the corners take away
      takeAll: 1,          // x every chance of taking all the way: a lever for fits (it does the same as the 12 take numbers)
      lookShare: 1,        // share of the movement he doesn't read that misleads where he thinks it crosses
      lookCloser: true     // a misread draws his eye toward the zone, never away from it, on each axis (step 1.5 task 4)
    },
    pitch: {
      // How often each type is thrown when the pitcher has it, before grades and the count.
      // Session 12: so the test staffs throw MLB 2024's mix (fastballs 56%: FF 35.6, SI 16.6, FC 8.0; SL 21.2, CU 6.3,
      // CH 9.0, FS 3.2; Savant's pitch-arsenal leaderboard, sweepers and slurves with sliders).
      // Session 34 (step 2.1e item 7): CU 0.65 -> 0.8, CH 0.75 -> 0.95, FC 2.5 -> 1.8, so the generated league throws MLB's mix (it had
      // CH 7.4, CU 5.6, FC 11.3%; now 9.1, 6.6, 8.8 [9.0, 6.3, 8.0]) and a pitcher with a curve throws it 14.5% of the time when 50+ PA
      // end on it (was 13.4 [MLB 19.2]): with too few curves thrown only the best reached 50 PA, which stretched the league's curve
      // whiff past MLB's.
      // R2.4b (Claude's default): sweepers on their own, so SL 1.6 -> 1.1 and ST 1.06, with FF 2.5 -> 2.38, FC 1.8 -> 1.7, CU 0.8 -> 0.84,
      // CH 0.95 -> 1.01, fitted on 45 salted seasons to MLB 2025's mix (sliders 14.4 %, sweepers 7.7; tools/lib/audit/r24b2).
      use: { FF: 3.129, SI: 1.92, FC: 1.551, SL: 1.062, ST: 1.056, CU: 0.996, CH: 1.023, FS: 1.394 }, // refitted with the mix (R2.4 step 4)
      // Better pitches get thrown more: weight x e^(moveUse x u), u = Mastery steps of inches on the quality line (B3.ratings.usePull;
      // R2.1c, was gradeUse on the grade's steps, the same number at Spin 50). Session 34 (step 2.1e
      // item 5, owner's choice: the double payoff checked against MLB): [below an average grade, above it], was 0.3 both ways. MLB's
      // pitchers barely throw their better breaking and off-speed pitches more: within a pitcher-season with two or more (50+ PA
      // ending on each; Savant 2024-2026, 465), log usage +0.015 a whiff point, the best one 48.4% of them; the engine at 0.3 had
      // 0.038 and 51.0%, now 0.018 and 47.6%. A pitch below average stays pulled down (MLB's pitchers keep poor pitches out of their
      // arsenals or rarely throw them; at 0.12 both ways the league's change-up whiff low tail fell 3.4 points below MLB's).
      // A reliever's factor on `use` (R2.4 step 3, Claude's default): relievers throw more sliders and sweepers than starters who own them.
      relief: { FF: 0.675, SI: 0.929, FC: 1.05, SL: 1.277, ST: 1.561, CU: 1.045, CH: 0.812, FS: 1 },
      moveUse: [0.3, 0],
      // A pitcher's own liking for a pitch, so arsenals have MLB's order of use (R2.4 step 3, Claude's default): weight x e^(liking[0] x z),
      // z a hidden normal from the id (B3.ratings.residOf's u), at most liking[1]: a pitch can be shunned further than favored, so the first
      // two stay close, as MLB's relievers'. Fitted on seasons 104-109 (tools/lib/audit/r24-03).
      liking: [0.6, 1],
      // The choice by the batter's side and the count (R2.4 step 4, Claude's default): each type's weight x mix[type][side: 0 the same as the
      // pitcher's, 1 the other][balls x 3 + strikes]. Fitted until the realized use in each cell over the pitcher's own season use is MLB's
      // (tools/lib/audit/r24-04; the table: state.md 454). It replaces `behind` (fastballs x 1.8 two balls behind).
      mix: {
        FF: [[0.896, 0.69, 0.901, 0.819, 0.684, 0.833, 1.119, 0.819, 0.813, 4.642, 1.425, 1.041], [1.091, 1.022, 1.176, 1.009, 0.963, 1.041, 1.199, 1.001, 1.002, 4.763, 1.53, 1.179]],
        SI: [[1.739, 1.282, 0.402, 1.835, 1.378, 0.578, 2.176, 1.652, 0.891, 3.604, 2.402, 1.512], [0.67, 0.428, 0.301, 0.704, 0.454, 0.355, 1.073, 0.67, 0.441, 2.153, 1.203, 0.69]],
        FC: [[1.143, 0.819, 0.452, 1.257, 0.812, 0.443, 1.625, 1.15, 0.521, 1.244, 1.592, 0.842], [1.148, 1.151, 0.459, 1.383, 1.187, 0.546, 1.636, 1.394, 0.718, 1.448, 1.634, 1.104]],
        SL: [[1.292, 1.443, 1.701, 1.288, 1.319, 1.47, 0.991, 1.162, 1.209, 0.34, 0.783, 1.021], [0.626, 0.622, 0.86, 0.616, 0.672, 0.884, 0.647, 0.741, 0.847, 0.289, 0.593, 0.753]],
        ST: [[1.244, 1.818, 2.633, 1.066, 1.535, 2.075, 0.61, 0.974, 1.494, 0.196, 0.515, 0.842], [0.618, 0.489, 0.587, 0.474, 0.528, 0.646, 0.349, 0.479, 0.664, 0.08, 0.303, 0.533]],
        CU: [[0.693, 0.77, 1.322, 0.48, 0.742, 1.187, 0.288, 0.481, 0.938, 0.049, 0.207, 0.486], [1.452, 1.219, 1.854, 0.915, 1.175, 1.737, 0.482, 0.813, 1.43, 0.088, 0.34, 0.812]],
        CH: [[0.214, 0.437, 0.588, 0.33, 0.518, 0.679, 0.294, 0.468, 0.726, 0.113, 0.258, 0.449], [0.973, 2.373, 1.961, 1.653, 2.291, 1.867, 1.053, 1.531, 1.64, 0.302, 0.745, 1.009]],
        FS: [[0.269, 0.657, 1.229, 0.37, 0.733, 1.292, 0.272, 0.494, 1.01, 0.136, 0.248, 0.44], [0.697, 2.019, 2.649, 0.925, 1.796, 2.44, 0.527, 0.94, 1.74, 0.17, 0.419, 0.786]]
      },
      putAway: [1, 1.8],   // the pitcher's best pitch (pit.putAway) x this before two strikes and with two, on top of the mix
      runners: 0.828,      // fastballs (FF, SI, FC) x this with a runner on second or third (spec.md 52)
      times: [1, 0.745, 0.699], // a game's first pitcher: fastballs x this the 1st, the 2nd, the 3rd or later time a batter comes up
      // The league's own moments, for a pitcher's usual mix (B3.ratings.usualMix: the Overall and the pitch card): the share of pitches by
      // side and count, the share with a runner on second or third, and a starter's shares by time through the order.
      moments: {
        counts: [[0.129, 0.0652, 0.036, 0.0489, 0.0497, 0.049, 0.0171, 0.026, 0.0414, 0.0057, 0.0112, 0.0257],
          [0.1276, 0.0633, 0.0338, 0.049, 0.0489, 0.0468, 0.0174, 0.0259, 0.0401, 0.0058, 0.0114, 0.0252]],
        runners: 0.253, times: [0.399, 0.384, 0.217]
      },
      // Chance the target is in the zone, by balls (rows) and strikes (columns), for a Balanced pitcher.
      // Session 16: fitted so average pitchers' zone % by count is MLB's (2024-2025 Statcast, every pitch: 0-0 54.4, 0-1 45.5,
      // 0-2 32.4, 1-0 55.7, 1-1 50.5, 1-2 38.2, 2-0 59.5, 2-1 56.8, 2-2 47.1, 3-0 63.2, 3-1 62.2, 3-2 58.9; the engine had the
      // first pitch 50.3 and 3-0 72.0). Was [[0.53, 0.42, 0.21], [0.62, 0.52, 0.32], [0.73, 0.67, 0.47], [0.82, 0.8, 0.72]].
      // Session 18: two strikes +0.047 / +0.038 / +0.02 / +0.015 (was 0.219 / 0.317 / 0.484 / 0.673), so zone % by count stays
      // MLB's with the buried put-aways (bury, below: they no longer stray into the zone as nearer targets did).
      // Session 28: every count -0.012 (the level fit on the generated league: its pitchers' zone % was 50.4 [MLB 49.4] and its
      // walks 7.8% [8-9]).
      // Session 34 (step 2.1e item 3): 0-0 +0.013 (was 0.588), so the first pitch is in the zone as MLB's (54.7% on 13,646 0-0
      // pitches of the attack days; the engine 53.4).
      // Session 37 (step 2.1h item 1): every count +0.008 (was [[0.601, 0.425, 0.254], [0.622, 0.517, 0.343], [0.668, 0.649, 0.492], [0.718, 0.678, 0.676]]), taking back the walks the pitches
      // inside added (league BB 8.5 -> 8.2-8.3% on generated teams).
      // R2.4 step 4b (Claude's default): all twelve refitted with MLB's pitch choice in (step 4's mix had moved pitches in the zone a second time: 0-1 2.9
      // points under MLB, 3-0 2.8 over), to MLB's zone % by count, measured again: 2024-2025 for ten counts, 2021-2025 for 0-2 and 1-2, which
      // hold still (tools/lib/audit/r24-04b). Pitches in the zone, not strikes: those also hang on swings and calls. Was [[0.609, 0.433, 0.262],
      // [0.630, 0.525, 0.351], [0.676, 0.657, 0.500], [0.726, 0.686, 0.684]].
      // R2.4 step 4b5 (Claude's default): all twelve again, with where each type is aimed (spots) in, to MLB 2025's zone % by count (average miss 0.66
      // -> 0.16 points). Was [[0.5967, 0.4829, 0.2982], [0.6390, 0.5577, 0.3934], [0.6891, 0.6651, 0.5186], [0.6732, 0.6931, 0.6683]].
      zone: [[0.6111, 0.4844, 0.2836], [0.6485, 0.5842, 0.3883], [0.7005, 0.6835, 0.5349], [0.6769, 0.7076, 0.6813]],
      // Targets in the zone added by Aim, by balls and strikes, per step (Attacker +1, Nibbler -1; none with three balls).
      // Session 16 (was one number per style, all 0): fitted so Attacker and Nibbler sit as far from Balanced, count by count, as
      // MLB's top and bottom thirds of pitchers by the zone % their walks don't explain (2024-2025, 566 pitcher-seasons with 250+
      // batters faced: half the gap 2.5 / 4.45 / 4.85 at 0-0 / 0-1 / 0-2, 2.4 / 3.8 / 4.85 at 1-0 / 1-1 / 1-2, 0.95 / 2.75 / 3.8
      // at 2-0 / 2-1 / 2-2, none with three balls). With the insets (below) that is about the 15th and 85th percentiles of zone %.
      // Session 34 (step 2.1e item 1, owner's choice: the walk spread moved from Aim onto Command): x 0.85 (was [[0.025, 0.065, 0.083],
      // [0.025, 0.056, 0.086], [-0.01, 0.02, 0.051], [0, 0, 0]]), with Command's step 0.92 -> 0.90 and good Command leaning Nibbler
      // (B3.players GEN.commandLean): the league's BB% 4.9-12.5 [MLB 4.8-12.3] as before; stopped at 0.85 by the league's zone % (at
      // x 0.7 its spread was 0.88x MLB's, at x 0.5 0.83x; at 0.85 44.9-54.8 [44.2-54.9]).
      aimZone: [[0.0213, 0.0553, 0.0706], [0.0213, 0.0476, 0.0731], [-0.0085, 0.017, 0.0434], [0, 0, 0]],
      // aimZone x this for Nibbler, Balanced, Attacker (Session 16): with the table as fitted, a nibbler gave back part of his gap by
      // falling behind more often (his extra balls are chased less than MLB's nibblers'), so x1.5 makes the gaps in zone % alike
      // both ways, as MLB's thirds are (47.4 / 50.4 / 53.3): Nibbler 46.9, Balanced 49.9, Attacker 52.9 for average pitchers, near the
      // 15th and 85th percentiles (46.1, 52.7). The cost: ahead in the count his gap is about 1.5x MLB's low third's.
      aimSide: [1.5, 0, 1],
      // Targets in the zone added by pitch type (step 1.5 task 4: MLB 2024 zone % 55.0 for fastballs, 42.5 for off-speed).
      // R2.4 step 4b5 (fitted in 4b2, state.md 479): a number a type, with spots: how often each is in the zone, MLB 2024-2025 (was 0.08 for the
      // fastballs, -0.135 for the rest).
      // R2.4 step 4b8: FC 0.0337, was 0.0394 (cutters in the zone behind in the count: 60.0%, was 60.3 [MLB 59.65]).
      zoneType: { FF: 0.0656, SI: 0.0345, FC: 0.0337, SL: -0.034, ST: -0.033, CU: -0.065, CH: -0.1675, FS: -0.1912 },
      // Targets in the zone: feet inside the nearest side and top or bottom, by Aim (Nibbler, Balanced,
      // Attacker). A nibbler works the corners; an attacker comes in toward the middle.
      // Session 14: +0.04 (MLB's attack zones). Session 16: the styles half as far from Balanced (was [0.28, 0.76] and
      // [0.4, 0.92]): MLB's nibblers don't work the edges more (edge % 43.1 / 43.3 / 43.1 by thirds of the zone % their walks
      // don't explain); they throw strikes less often (aimZone) and a little less over the middle (meatball % 6.9 / 7.7 / 8.5).
      inset: [[0.31, 0.8], [0.34, 0.84], [0.37, 0.88]],
      groove: 0.04,        // feet of extra inset (toward the middle) on targets in the zone with three balls
      chase: [0.06, 0.55], // targets outside the zone: feet off the edge (Session 14: was 0.03-0.5; MLB's attack zones)
      // With two strikes, the chance (by balls) that a target outside the zone is a put-away buried well off the plate, buryOff
      // feet off the edge (any pitcher alike). Session 18: MLB 2024's share of out-of-zone pitches 1 ft or more off grows with
      // strikes, 0-2 21.6%, 1-2 19.0, 2-2 13.5, 3-2 10.1 (8 Wednesdays, 35,393 Statcast pitches); the engine's was about 7-10% in
      // every count, so it threw too many two-strike pitches near the edges (too many called strikes, too few chased whiffs).
      bury: [0.15, 0.12, 0.065, 0.05],
      buryOff: [1.1, 1.7],
      // The buried pitch follows his Command (Session 36, step 2.1g item 5, C2, owner's choice; the size Claude's default): buryOff x
      // (his scatter / the average's) to this power. MLB (12 Statcast days 2024-2025, real.js bury): the waste band's share of a
      // pitcher's two-strike pitches beyond the shadow rises about 2 points a walk point (28.6 / 32.0 / 37.4% by thirds of BB%).
      // At 3 (120 generated teams): 22.7 / 28.2 / 31.3%, 1.76 a walk point [1.95 +- 0.46] (at 0: 28.4 / 29.6 / 31.0, 0.55; at 4
      // 2.00, but the sharp third 21.3). A wild pitcher's buried pitch is already in the waste band, so only a sharp one's moves.
      buryCommand: 3,
      commandAim: [0.5, 0.4, 1.5], // targets in the zone (insets) x (his scatter / the average's) to this
                           // power, between these limits: sharper command aims nearer the edges (step 1.4)
      commandOff: [0.5, 0.4, 1], // the same for targets off the plate (feet off the edge), but a wild pitcher doesn't aim
                           // farther off than an average one (Session 14)
      // First-pitch strikes (Session 34, step 2.1e item 3, owner's choice: Command's new job; the size Claude's default): on 0-0,
      // targets in the zone + first x (1 - his scatter / the average's): +6% at Command 99, +2.7% at 80, -1.6% at 40, -3.1% at 20.
      // First-pitch strike % 54.7 / 57.8 / 59.5 / 63.2 / 66.8 at 20 / 40 / 60 / 80 / 99 -> 52.9 / 57.3 / 60.3 / 66.5 / 73.6 [MLB
      // 51.4 / 55.8 / 62.4 / 68.5 / 74.5]; the league's 55.6-68.9 [55.8-68.5]. Aim's 0-0 gap adds to it (a nibbler's first-pitch
      // strikes rise with his Command as a Balanced pitcher's do, a few points lower).
      first: 0.3,
      // A Nibbler's targets off the plate x (his scatter / the average's) to this as well (Session 34, step 2.1e item 1b, owner's
      // choice: nibbling pays with good Command; the size Claude's default): Nibbler +0.24 / +0.10 / -0.14 runs allowed a team-game
      // against Balanced at Command 40 / 60 / 80 (was +0.12 / +0.09 / -0.01), Attacker -0.09 / -0.01 / +0.09. Stopped at 1 by the
      // league's edge % (95th 46.3 [MLB 45.7]; at 1.5 on the targets in the zone it was 49.1).
      nibble: 1,
      // Inside off the plate (Session 37, step 2.1h item 1, hit batters; Claude's defaults): this share of the targets off the plate
      // that aren't buried, x (his scatter / the average's)^-insideCommand x insideCount [not ahead, ahead in the count], insideOff
      // feet off the inside edge, insideZ feet high. The engine's pitches inside are then MLB's (12 Statcast days; % of pitches
      // 1.2-1.6 / 1.6-2.0 / 2.0-2.4 / 2.4+ ft inside about 2.3 / 0.95 / 0.3 / 0.08 [MLB 2.89 / 1.02 / 0.29 / 0.08]; was 0.86 / 0.11 /
      // 0.02 / 0.01) and hit batters about 1.05% of batters faced [MLB 1.10]. insideCommand 1 with insideCount (Command's sweep, 400
      // games a level): hit batters at 40-99 1.45 / 1.11 / 1.04 / 0.93 / 0.85 / 0.90 / 0.91% [MLB at those walk rates 1.21 / 1.15 /
      // 1.12 / 1.02 / 0.99 / 0.94 / 0.86]; with the share flat in Command they fell to 0.45 at 99 (pitcher-seasons by thirds of BB%:
      // 0.061 a walk point [MLB 0.031]), at power 2 they were flat (0.016). The count keeps the walks they add (about 0.4 points at
      // every level, inside pitches being farther off than the other targets) a level shift the zone table takes back, not a change
      // in Command's walk ladder.
      // R2.4 step 4b5: 0.0017 (was 0.11): spots now puts pitches inside, by type, so hardly any need this. The hit batters' side is still
      // wrong (more to the other side, where MLB hits the same side more): step 4b10.
      inside: 0.0017, insideCommand: 1, insideCount: [0.4, 2.0], insideOff: [0.1, 0.8], insideZ: [1.0, 3.8],
      low: { FF: 0.4, SI: 0.75, FC: 0.55, SL: 0.7, ST: 0.7, CU: 0.8, CH: 0.8, FS: 0.85 }, // share of targets kept low, by type, with spots off
      // Where each type is aimed (R2.4 step 4b5; Claude's default, fitted in 4b2, state.md 479, to where MLB 2024-2025's pitches end up by type, batter's
      // side and count). B3.manager's spotOf adds them up on the log odds (0 is an even chance). null: off, aims as before the step.
      spots: {
        // The chance the target is on the pitcher's arm side of the plate, and the chance it is low: [same-side batter, opposite-side].
        arm: { FF: [-0.93, 0.48], SI: [0.89, 0.98], FC: [-4.84, -0.79], SL: [-3.15, -0.23], ST: [-2.18, 0.14], CU: [-1.59, 0.34], CH: [-0.3, 1.88], FS: [-0.44, 1.39] },
        low: { FF: [-0.55, -0.96], SI: [0.82, 0.52], FC: [0.74, -0.3], SL: [1.88, 1.65], ST: [1.8, 1.43], CU: [1.36, 1.28], CH: [2.26, 1.85], FS: [2.34, 1.72] },
        // Added by the type's family (four-seamers, sinkers, cutters, breaking, off-speed): [with two strikes, on 0-1].
        family: { FF: 'f', SI: 's', FC: 'c', SL: 'b', ST: 'b', CU: 'b', CH: 'o', FS: 'o' },
        armBy: { f: [0.05, -0.26], s: [-0.78, 0.09], c: [0.38, -0.43], b: [-0.66, -0.37], o: [0.44, 0.53] },
        lowBy: { f: [-1.58, -0.89], s: [-0.33, -0.02], c: [0.11, -0.22], b: [2.37, 1.71], o: [0.88, 0.87] },
        // Of targets off the plate: the share that miss past its side (the rest over or under it), and the feet off it x this.
        across: { FF: 0.49, SI: 0.78, FC: 0.71, SL: 0.49, ST: 0.77, CU: 0.3, CH: 0.42, FS: 0.3 },
        far: { FF: 0.83, SI: 0.75, FC: 1.0, SL: 1.34, ST: 1.49, CU: 1.67, CH: 1.2, FS: 1.3 }
      }
    },
    pull: {
      // The starter's hook (Session 17, the owner's Session 16 choice: MLB-like; replaces Session 16's rules, out at 11 pitches
      // past his Stamina, at his Stamina from the 7th inning, or for 5 runs). Before each batter he comes out with chance
      // 1 / (1 + e^-z), x his pitches over his Stamina's (B3.manager.load): before an inning z = (x - at) / width; in the
      // middle of one z = (x - midAt) / midWidth + trouble x (runs this inning + onBase x runners on); + fourth when the batter
      // due up would face him a fourth time. Claude's defaults, fitted with tools/starters.js to MLB 2024's exits (DESIGN.md
      // section 10).
      // Session 64 (Claude's default, the owner's ERA recalibration): at 1 -> 1.04, so rotation regulars throw nearer MLB 2022-2026's
      // 90-92 pitches a start (28+ starts) and more of them reach 162 innings. Cruising (cruise > 0: the leash grows cruise x his
      // Stamina for each run under the league's rate, par runs a 27 outs, for his outs so far, and shrinks as much for each run
      // over, at most cruiseMax) would give MLB's spread by quality (ERA+ 140+ 90-93 pitches, under 85 84-86; 0.03 measured it),
      // but it counts total runs, which the owner's Session 16 hook leaves out: off (0) until the owner decides.
      // Session 67 (the owner's choice: on, "especially if they're veterans"): cruise 0.01 within +-0.05 (Claude's default; 0.03
      // within 0.15 made starts too dependent on runs: 94 pitches at 0 runs, 78 at 5+, MLB 2024 86.6 and 82.5; 0.01 gives 90.3
      // and 83.1, as close to MLB's runs table as off); a veteran's longer leash (not the shorter one) and its cap x (1 + vet)
      // at vetFull years old and over, rising from vetFrom (Claude's defaults).
      hook: { at: 1.04, width: 0.05, midAt: 1.25, midWidth: 0.04, trouble: 2.4, onBase: 0.3, fourth: 3, cruise: 0.01, par: 4.4, cruiseMax: 0.05,
        vet: 0.5, vetFrom: 29, vetFull: 33 },
      reliever: 1,         // a reliever comes out at this share of his Stamina's pitches
      relieverRuns: 3,
      oneInning: ['CL', 'SU'], // roles that pitch one inning: out when a new inning starts after 3 outs
      middleOuts: 6,       // a middle reliever goes at most this many outs,
      middleRest: 12       // and doesn't start another inning (after 3 outs) within this many pitches of his Stamina's
    }
  };

  function has(o, k) { return o && Object.prototype.hasOwnProperty.call(o, k); }

  function merge(base, over) {
    const out = {};
    for (const k in base) out[k] = has(over, k) ? over[k] : base[k];
    return out;
  }

  // One player's inputs for the physics: { bats, throws, bat, pit, fld, run }. The game makes these at
  // start through B3.ratings.inputs, which passes the inputs from his ratings as `rated` ({ bat, pit, fld,
  // run }, each partial). Layers, last wins: the placeholders here, then `rated`, then player.sim.
  function inputs(player, rated) {
    const sim = player.sim || {};
    rated = rated || {};
    const pit = merge(merge(PIT, rated.pit), sim.pit);
    if (pit.stamina === null) pit.stamina = has(STAMINA, player.role) ? STAMINA[player.role] : STAMINA.other;
    pit.q = Object.assign({}, pit.q || {});
    pit.resid = Object.assign({}, pit.resid || {});
    pit.scat = Object.assign({}, pit.scat || {});
    pit.shapes = Object.assign({}, pit.shapes || {});
    pit.gaps = Object.assign({}, pit.gaps || {});
    return {
      bats: player.bats || 'R',
      throws: player.throws || 'R',
      bat: merge(merge(BAT, rated.bat), sim.bat),
      pit: pit,
      fld: merge(merge(FLD, rated.fld), sim.fld),
      run: merge(merge(RUN, rated.run), sim.run)
    };
  }

  B3.tune = {
    BAT: BAT, PIT: PIT, STAMINA: STAMINA, FLD: FLD, POS: POS, RUN: RUN, BALL: BALL, ERR: ERR, WP: WP, STEAL: STEAL,
    PITCH: PITCH, releaseOf: releaseOf, MOVE: MOVE, moveModel: moveModel, moveType: moveType, moveClear: moveClear, moveOf: moveOf, moveHook: moveHook, spinW: spinW, spinExtra: spinExtra, moveOwn: moveOwn, moveExpect: moveExpect, airBreak: airBreak, effOf: effOf, effBreak: effBreak, scatterOf: scatterOf, TYPE: TYPE, SWING: SWING, TIMING: TIMING, PLATOON: PLATOON, RATE: RATE, CPU: CPU,
    inputs: inputs
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
