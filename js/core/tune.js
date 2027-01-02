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
    launchK: 19.6582,  // Launch: how far off center he meets the balls he hits, against the average hitter's (this number): the spread
                       // SWING.hit.s x his / this (R2.4 step 4b15e, state.md 511; it was degrees an inch until then)
    launchSd: 3.645,   // Launch: the bat's climb from swing to swing, degrees (511, 512)
    sprayNoise: 32.8,  // Launch: spray control: his direction's noise x his / this (SWING.dir has the sizes; 510)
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
    swingPath: 0,      // tendency (from R2.2e SDs from 50, Ground-ball below 0, Lift above; owner's choice, Session 11; R2.0b-R2.2d the bucket): his swing's tilt
    // Hidden (R2.4 steps 4b14, 4b18b and 4b19): SDs from a z off his id (B3.ratings); 0 without an id. Never saved, shown or in the overall.
    steady: 0,         // how much his bat speed varies from swing to swing (SWING.slow.own)
    loft: 0,           // how much he lofts the ball (SWING.loft)
    highLow: 0         // a high-ball hitter below 0, a low-ball hitter above (SWING.highLow)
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
    own: null,         // R2.4 step 4b10b: his own draws from his id for where he aims and how long and wide he misses (B3.ratings; null: none)
    relief: false,     // a reliever's own factor on the CPU's use (CPU.pitch.relief)
    putAway: null,     // the put-away pitch (his best-graded type); null: the CPU picks by pitch type
    usual: undefined,  // his usual fastball, mph: four-seamer and sinker as he throws them (B3.ratings, only with TIMING.off on; 7b2g1n, state.md 592).
                       // It must be listed here: inputs() below hands a game only the names in this list, and without it gapOff falls back to velo
    hold: undefined,   // Hold, a hidden rating: a normal z from their id (B3.ratings, only with STEAL.hold on; state.md 670)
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
  // R2.4 (state.md 498 and 512): the reads refitted on MLB's own balls: infielders .04 s sooner; 515: outfielders .653 s, with BALL.legs;
  // 521: each spot its own, since MLB's center fielders start about .1 s sooner than its corners (2024, 2025 and 2026 alike).
  const POS = {
    P: [0.51, 80, 0.75], C: [0.41, 80, 0.72], '1B': [0.28, 74.7, 0.65], '2B': [0.24, 78, 0.6],
    '3B': [0.24, 84, 0.75], SS: [0.22, 83.5, 0.67], LF: [0.678, 86.6, 0.95], CF: [0.597, 87, 0.9], RF: [0.694, 89, 0.95],
    DH: [0.4, 80, 0.8]
  };

  // Running.
  const RUN = {
    speed: 27.5,       // Speed: top sprint speed, feet per second (also a fielder's speed to the ball). Session 20: was 27;
                       // Savant's median (2024-2026, 1,712 player-seasons with 10+ competitive runs) is 27.5
    read: 0.2,         // Baserunning: seconds to read a ball in play and break
    jump: 0.12,        // Baserunning: seconds lost on the jump when stealing
    judge: 0.14,       // Baserunning: seconds of error when he judges an extra base (lower is better)
    stealHabit: undefined, // their own habit of stealing, a normal z from their id (B3.ratings, only with CPU.steal.habit on; state.md 662)
    daring: undefined, // Daring, a hidden trait: a normal z from his id (B3.ratings, only with BALL.second on; state.md 646).
                       // It must be listed here: inputs() below hands a game only the names in this list, and without it nobody has any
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
    // Step 7b2p2 (Claude's default, off): true gives each new league's players their own hidden draws (B3.players.dealOf). It is read only when
    // a league is made; after that the players carry it, so a franchise keeps its draws whatever this says.
    deal: false,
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
    // Milestone R, step 7b2p (state.md 552; null: off, every kind has speedSd): the kinds listed scatter by their own, mph.
    speedSdOf: null,
    // How far a pitch lands off its target (R2.4 steps 4b10b and 4b10e, state.md 525 to 531; Claude's default, fitted to where MLB 2024-2026's
    // pitches end up): two normals on a slanted axis, for MLB's misses lie along the throwing arm (B3.pitch.missSize, missOf).
    miss: {
      axis: 15,        // degrees past his arm angle the long axis stands: a miss up goes to his arm side
      // Feet, [along the axis, across it], by type, for the league's average Command.
      size: { FF: [0.78, 0.51], SI: [0.77, 0.5], FC: [0.82, 0.47], SL: [0.91, 0.49], ST: [0.96, 0.51], CU: [1.04, 0.5], CH: [0.91, 0.5], FS: [0.96, 0.5] },
      commandAt: -0.037, command: [0.7, 0.4], // Command: both sizes x (his commandSd over PIT's, its log less commandAt) to these powers
      all: [0.04, 0.055], own: [0.07, 0.06], // log SDs of his own draws (hidden, from his id): one for all his types, and one more for each
      fade: 0.003,     // both x e^(fade x his tiredness in points)
      // A stand-in until clubs drop wild pitchers, as MLB's do (4b10e): what sets a starter apart, Command (round starters' usual, `at`) and the
      // hidden draws alike, narrowed to this share, here and in where he aims (CPU.pitch.place). 1: off. It holds about half a point of walks.
      regular: { share: 0.78, at: -0.031 },
      three: 0.8        // with three balls, the share left of what sets a pitcher's misses apart
    },
    // 🚩 Read by nothing but its own random draw since 4b10's port (532): miss, above, holds his whole miss. The draw stays so that seasons are the ones
    // 4b10e judged, ball for ball; it can go with the next change that moves seasons anyway. What it was:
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
    // The umpire's zone (R2.4 steps 4b5 and 4b10c; the owner's OK, Dec 24, 2026: "match mlb on umpires and swings by count"; the sizes Claude's
    // default, fitted to MLB's called strikes at like places). Each edge has its own place and softness, for MLB's umpires are sharp and tight
    // at the sides and softer up and down (B3.pitch.callEdge): [feet it sits outside the zone's, its logistic's scale in feet].
    callAt: {
      side: [0.0708, 0.0605], low: [0.0926, 0.0654], high: [-0.0152, 0.0787],
      ball: 0.0112, strike: -0.0321, // feet every edge moves out a ball and a strike: the zone grows on 3-0 and shrinks on 0-2
      corner: 3.4187   // how round the corners are (bigger: rounder): off two edges at once MLB calls few strikes
    },
    callWidth: 0.085,  // umpire: feet over which a borderline call goes from likely strike to likely ball (the logistic's
                       // scale callAt's edges are turned into; Session 15, was 0.055: MLB 2024's called strikes by feet from the zone padded by the ball,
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
    // Milestone R, step 7b2p (state.md 552; all three off). share: a kind's speed as a share of his fastball, in place of its PITCH.v
    // (B3.data). lean: how far pitchers' own speeds for a kind stretch to the slow side, one number for every kind, as MLB's do (stepZ; 0: even).
    // gap: a change-up's saved gap as it is thrown, { from: [mean, sd] as drawn (GEN.chGap), to: [mean, sd] mph }, leaning with the rest.
    share: null,
    lean: 0,
    gap: null,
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
  // A kind's speed as a share of his fastball (MOVE.share, else B3.data's PITCH.v).
  function shareOf(type) { return MOVE.share && MOVE.share[type] !== undefined ? MOVE.share[type] : B3.data.PITCH[type].v; }
  // A pitcher's draw z for a kind's own speed, stretched to the slow side by MOVE.lean (a shifted lognormal; mean 0 and sd 1 stay).
  function stepZ(z) {
    const k = MOVE.lean;
    return k ? (Math.exp(k * k / 2) - Math.exp(-k * z)) / Math.sqrt(Math.exp(k * k) * (Math.exp(k * k) - 1)) : z;
  }
  // His own speed for a kind against the kind's usual, mph (R2.1c, MOVE.speedSd), from his draws (B3.ratings.residOf).
  function ownSpeed(type, own) { return own && MOVE.speedSd[type] ? MOVE.speedSd[type] * stepZ(own.spd || 0) : 0; }
  // A change-up's gap under his fastball as thrown, mph, from the one he was drawn with (MOVE.gap).
  function gapOf(gap) {
    const G = MOVE.gap;
    return G ? Math.max(0, G.to[0] - G.to[1] * stepZ((G.from[0] - gap) / G.from[1])) : gap;
  }
  function speedSdOf(type) { const P = B3.tune.PITCH; return P.speedSdOf && P.speedSdOf[type] !== undefined ? P.speedSdOf[type] : P.speedSd; }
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
    // Every reach, and sinkers' and cutters' chase (off the plate they are missed as slow pitches are), are R2.4's at the bat (step 4b21,
    // state.md 505; refit with SWING.mistime and pass in 4b10, 527 to 529), with the pitch's nearness to each type on top (SWING.near).
    FF: { bite: 0.65, surprise: 0.12, miss: 21.9, chase: 0.7, moveSd: [0.3, 0.8], reach: 1.4755 },
    SI: { bite: 0.15, surprise: 0.12, miss: 13.5, chase: 1.999, moveSd: [0.15, 0.3], reach: 1.5379 },
    FC: { bite: 1.05, surprise: 0.12, miss: 23.7, chase: 3.383, reach: 1.349 },
    SL: { bite: 0.64, surprise: 0.15, miss: 33.8, chase: 2.3, breaking: true, moveSd: [0.5, 0], reach: 0.8524 },
    // R2.4b: the sweeper is the slider's row with its own whiffs (reach) and platoon edge (side: x both PLATOON numbers, 1 for a type
    // without one; MLB 2025's whiffs a swing, same side less opposite: sweepers 6.5 points, sliders 3.3).
    ST: { bite: 0.64, surprise: 0.15, miss: 31.9, chase: 2.3, breaking: true, moveSd: [0.5, 0], reach: 1.0317, side: 2.05 },
    CU: { bite: 0.52, surprise: 0.085, miss: 33.0, chase: 2.3, breaking: true, moveSd: [0.5, 0], reach: 0.852 },
    // Session 34 (step 2.1e item 8, owner's choice: the change-up's speed gap as a new job): gapDrop 1.16 (an unread change-up ends
    // that many inches lower a mph of gap beyond 8.1, before the surprise's share), surprise 0.15 -> 0.22 and gradeStep 1.174 -> 1.06
    // (its level and ladder with the smaller, MLB-sized gap: 10.9 mph under an average fastball before, 8.1 now). Whiff +1.17 a mph
    // of gap at the same fastball [MLB +1.16] (was +0.20); the league's change-up whiff 17.2-48.8, median 30.4 [18.1-46.4, 31.4].
    CH: { bite: 0.6, surprise: 0.22, miss: 31.9, chase: 2.3, breaking: true, foolTime: true, moveSd: [0.5, 0], gapDrop: 1.16, reach: 0.7951 },
    FS: { bite: 0.6, surprise: 0.15, miss: 35.1, chase: 2.3, breaking: true, foolTime: true, moveSd: [0.5, 0], reach: 0.9776 }
  };

  // The swing and the contact. R2.4 rebuilt it from MLB's bat tracking and every tracked ball (state.md 495 to 512; the joint build's
  // point q3, tools/lib/audit/r24-04jb/arms/q3.json; built in 04jb packet 2, 513). Each number says what it does and the step that
  // measured it; older keys' histories are in git and docs/archive.
  const SWING = {
    radius: 2.75,      // bat radius plus ball radius, inches: a bigger *where* error misses
    missMs: 80,        // a *when* error past this many ms misses the ball
    // Mistimed swings miss as MLB's do (R2.4 steps 4b10d, f and g, state.md 527 to 529; B3.pitch.resolve). Pairs are [fastballs, slow pitches].
    mistime: {
      at: [-6.16, 1], cost: [2.3774, 6.2678], // the bat's reach x e^(-cost x ((his *when* error - at ms) / missMs)^2): a bat far ahead of a slow pitch nearly always misses
      own: [0.306, 1.035],   // the cost x (his *where* spread over an average hitter's for this pitch)^own: poor contact hitters pay more
      path: [0.131, 0.131]   // ... and x e^(path x his Swing Path): a steep swing is on the ball's line for less time
    },
    // What decides the rest: the *where* error (B3.pitch.expect) as a miss counts it.
    pass: {
      mid: [0.215, 0.0463], share: [1.1502, 0.6509], // its middle: share x expect's, moved mid inches up
      sd: [2.548, 5.705, 3.853], wider: [-0.1779, 0.5403], // its spread x (itself / the usual, sd [fastballs, breaking, changeups])^wider ...
      own: 0.756,      // ... with the hitter's own part of it to this power instead
      strikes: [0.9645, 0.8722, 0.6478] // fastballs: x this with no, one and two strikes (slow pitches: noStrike to twoStrike)
    },
    // A swing harder than his usual misses more, as in MLB: mistime's cost x e^(late x mph over his usual), up to `top` mph, where MLB's curve goes flat.
    push: { late: [0.2423, 0.0616], top: 3.11 },

    // --- How far the bat misses the ball's height (B3.pitch.expect): the *where* error's middle ...
    // R2.1d (X3, B1; Claude's sizes): the approach angle. A hitter expects a fastball to come in at the angle its type's norm would
    // at that speed and spot (the median release, the norm's break): one flatter by dvaa degrees ends higher than his bat, so the
    // *where* error's mean moves vaa.in inches under the ball a degree (more whiffs up and more pop-ups and fly balls; a steeper
    // one, more ground balls). Additive only (X3: no approach x attack-angle interaction). types: the fastballs.
    vaa: { in: 0.45, types: { FF: 1, SI: 1, FC: 1 } },
    // The bat comes through on one path (4b9b, 493): at inches over the ball's middle on a pitch 2.55 ft up, height inches lower against
    // the ball a foot up, rise inches lower an inch of the pitch's upward break past 8.
    meet: { at: -0.9385, height: 1.1792, rise: 0.0374 },
    // ... and its spread. Location: inches of extra spread a foot.
    edgeFrom: 0.8,     // feet inside the zone's edge from which location starts to matter (step 1.4)
    edgeSd: 2.4,       // per foot from edgeFrom inside the edge outward
    chaseSd: 3.0,      // per foot outside the zone, on top of edgeSd
    chaseMove: true,   // an off-speed pitch's extra spread off the plate (TYPE.chase above 1) scales with its move (Session 13; was chaseGrade)
    // Each edge moved outward by its own feet (below 0: a bat reaches that side better than the box says) and the corners rounded to
    // `round` feet, so misses sit where MLB's do by side and height (4b9, 490 and 492).
    missAt: { inside: -0.9622, outside: -0.6484, up: -0.5483, low: -0.3647, round: 2.5179 },
    noStrike: 0.792,  // x a slow pitch's *where* spread with no strikes (fastballs: pass.strikes; 4b8, 487; refit 527)
    oneStrike: 0.4716, // ... with one strike
    twoStrike: 0.1825, // ... with two: he shortens up (step 1.4). The bat speed it costs is slow.two
    veloSd: 3.6,       // the whole spread x (his fastball / PIT.velo)^veloSd (Session 13: Velocity brings whiffs, not weak contact;
                       // 4b20, state.md 500: strikeouts +1.29 a mph)
    todaySd: 0.012,    // R2.1b (Claude's default): the spread also x exp(todaySd x his speed today over his usual), so the day's
                       // fastball counts more than veloSd alone gives it (G-SEP, MLB +0.017 [0.013, 0.022] whiff a mph; 0.013 without)
    shapeSd: [0.09, 0], // R2.1d: the shape's counterweight (step 1.4, owner's choice: value-neutral): share of the *where* spread taken
                       // off per unit of ground-ball shape (easier to square up), and added per unit of fly-ball shape (harder)
    contactAll: 1.9,   // Contact's reach: the location and movement parts of the spread x (his Contact spread / an average hitter's) to
                       // this power (step 1.5 task 4; 495)
    speedCost: 0.046,  // a faster bat costs accuracy (step 1.5, owner's choice, Session 10): the spread x e^(speedCost x mph of his
                       // average bat speed above BAT.batSpeed), so Raw Power brings whiffs as across real hitters (496)
    // Hitters' own holes (4b14, 500). A steep swing crosses the pitch's line instead of travelling along it: the spread's share added
    // a SD of Swing Path, by the pitch's height in feet (straight lines between), for fastballs and for slow pitches.
    pathMiss: { at: [1.75, 2.5, 3.2], fast: [0.0497, 0.049, 0.1584], slow: [0.204, 0.096, 0.1] },
    // High-ball and low-ball hitters (499, 500): the share added a foot above mid (at most `most` ft either way) x a hidden number from
    // the player's id (bat.highLow, B3.ratings).
    highLow: { sd: 0.334, mid: 2.42, most: 1.5 },
    evenH: 0.2561,     // holds the league's misses with those two: a wider spread costs a little more than a tighter one saves
    // What a pitch is at the bat, by nearness and not by name (4b21, 505): each of eight types' usual speed gap under the fastball (mph),
    // upward and arm-side break (inches) in `at`; a pitch is a share of each, a bell over `sd` x tau. `by`: what each type adds.
    //   mid, slope   inches to the *where* error's middle, and inches a foot of height (with meet)
    //   up, low, inside, outside   feet that edge moves (with missAt)
    //   off          added to TYPE.chase: how much more it is missed off the plate
    //   reach        the bat's reach x e^this (with TYPE.reach)
    //   aim          inches added to the usual miss of a ball that is hit, on MLB's own scale (4b15e, 511; with hit.c1)
    near: {
      tau: 0.8, sd: [1.642, 4.199, 3.701],
      at: { FF: [-0.002, 15.777, -8.215], SI: [0.652, 8.024, -14.93], FC: [4.672, 7.199, 2.458], SL: [7.928, 1.39, 4.63], ST: [11.815, 0.238, 14.147], CU: [14.502, -9.292, 10.439], CH: [8.05, 5.15, -14.137], FS: [9.395, 3.002, -10.522] },
      by: {
        mid: { FF: -0.4731, SI: -0.1126, FC: -0.083, SL: 0.0316, ST: -0.1447, CU: -0.1506, CH: 0.6667, FS: 0.4654 },
        slope: { FF: 0.1728, SI: 0.5665, FC: 0.7797, SL: 0.5112, ST: 0.1793, CU: 0.4033, CH: -0.23, FS: -0.1789 },
        up: { FF: -0.4788, SI: -0.9762, FC: -0.6341, SL: -0.6946, ST: -0.7919, CU: -0.4488, CH: -0.1211, FS: -0.4899 },
        low: { FF: -1.1678, SI: -0.1485, FC: 0.0342, SL: -0.1301, ST: -0.2106, CU: -0.259, CH: 0.2717, FS: 0.165 },
        inside: { FF: -0.4562, SI: 0.2344, FC: -0.1677, SL: -0.2776, ST: 0.0412, CU: 0.2906, CH: -0.7339, FS: 0.6148 },
        outside: { FF: 1.0787, SI: -0.0179, FC: 0.0593, SL: -0.0228, ST: -0.0426, CU: -0.3911, CH: -0.7575, FS: -1.4253 },
        off: { FF: -2.4301, SI: 2.8129, FC: 2.2011, SL: 10.1959, ST: 5.7456, CU: 5.5906, CH: -1.7049, FS: 4.1329 },
        reach: { FF: 0.2124, SI: -0.0069, FC: 0.0558, SL: 0.0298, ST: -0.0352, CU: 0.0852, CH: -0.2198, FS: 0.081 },
        aim: { FF: -3.348, SI: -0.052, FC: -1.305, SL: -0.892, ST: -1.952, CU: 0.907, CH: -0.46, FS: 0.524 } // (516)
      }
    },

    // --- The bat's speed (B3.pitch.resolve)
    batSd: 3.4824,     // mph: one swing's bat speed against his average (step 1.5; 502)
    batCap: 2.5,       // his hardest swing: batSd x this above his average (step 1.5; R2.2b: MLB's 99th percentile 2.45 SDs)
    // Slow swings (4b19, 502 and 504): one sum, mph lost, of how badly the hitter was fooled.
    slow: {
      up: [2.4984, 3.2088], // [fastballs, slow pitches] mph his untroubled swing is over his average, so the average stays the average
      late: [0.0998, 0.0998], from: [-5.0054, -21.224], // mph a ms later than `from` [fastballs, slow pitches] ...
      soft: 10,        // ... which starts softly, over about this many ms
      early: [0.0091, 0.0784], back: [-20, 0], // mph a ms earlier than `back` ms before `from`, [fastballs, slow pitches] (4b10g)
      reach: 4.1403, near: 0.1728, pow: 0.6974, // reaching: mph x (feet outside the zone, plus near)^pow
      two: 1.2487,     // mph with two strikes
      tip: 3.0219, tail: 0.0917, bend: 1.922, // a swing slowed past tip mph is slowed more still: tail x (mph past it)^bend
      own: 0.1         // hitters differ in how much their swings vary: x e^(own x a hidden number from the id, bat.steady)
    },
    // The *when* error (ms) to how far out front the ball is met (inches, out front above 0), the engine's and MLB's quantiles
    // (R2.3j3a, state.md 259). Knots ascending, straight lines between, flat past the ends (pitch.js knots).
    depthMap: {
      tm: [-76, -29, -23, -19, -15, -12, -10, -7, -5, -3, -1, 2, 4, 6, 9, 12, 15, 19, 24, 31, 78],
      depth: [71.59, 43.08, 40.09, 38.12, 36.58, 35.25, 34.04, 32.95, 31.92, 30.92, 29.94, 28.96, 27.98, 26.97, 25.92, 24.77, 23.51, 22.05, 20.2, 17.43, -5]
    },

    // --- One collision of a round bat and a round ball gives launch and exit speed together (4b15c, 509; 4b15e, 511; 04jb, 512)
    hit: {
      // How far off center a ball that is hit is met: MLB's own miss (Savant's, square to the line bat and ball close on), a bell with its
      // middle c1 x (the swing's usual miss + near.aim) and spread s inches (x his launchK / the average's), cut at R inches.
      c1: 0.3358, s: 1.2768, R: 2.7, // (516)
      // The bounce: q (and qs a mph slower than 160) the speed given back along the line of centers; grip: the share of the slip between
      // bat and ball the bat takes away, at most fric x the push; spin: mph of the ball's surface speed an inch of upward break.
      q: 0.2242, qs: 0.00091, grip: 0.2857, fric: 0.3, spin: 1.25,
      // The bat's climb, degrees: `at` on a ball met 30 inches out front, 2.55 ft up; per inch farther out; up a foot higher; own a mph
      // of this swing over his usual.
      at: 9.03, per: 0.806, up: 1.58, own: 0.127,
      // Inches our contact reads farther out front than MLB's: for every ball, and a foot higher up by type (4b15d, 510).
      back: 1.6, deep: { FF: 2.8, SI: 2.9, FC: 5.2, SL: 6.3, ST: 5.2, CU: 8.7, CH: 3.4, FS: 4.3 },
      // Of the balls met x inches off, the share that stays in front: 1 / (1 + |(x - keep[0]) / keep[1]|^keep[2]); the rest are fouls back
      // or away (511).
      keep: [-0.0317, 1.4315, 3.908],
      // 7b2b's levers, off (state.md 535). keep may hold two more, a cut of its own for topped balls. broad: [x the bell's spread, inches farther
      // under]; graze: how a glanced ball's launch and speed are read off the tilted bat, degrees its roll varies.
      broad: null, graze: null,
      // 7b2c's levers, off (state.md 536). whole: true, the bounce softens with the whole closing speed; slip: [size, pow], a topped ball loses a
      // varying share more, growing with the inches (with edge.over at 0, whose place it takes).
      whole: null, slip: null,
      // Contact draws in the edge (4b24, 520): past `from` inches off center the way to the rim is squeezed by (the hitter's own Contact
      // spread / `mid` x the 50s')^pow, so what a better contact hitter saves goes in play and not foul; the middle is left alone.
      draw: { from: 1.0, pow: 1.9, mid: 1.055 },
      // Exit speed (512; refit in 4b10h, 530): top x the most the swing can give, less off x (the share the collision loses)^lose, and on a ball met on its
      // upper half over x inches^pow more, at most `most`.
      top: 1.0275, off: 0.798, edge: { lose: 0.7465, over: 0.1222, pow: 2.595, most: 0.3415 }
    },
    pathLA: 3.35,      // degrees added to the bat's climb a SD of Swing Path (R2.2e; 504)
    loft: 1.2,         // degrees of climb a SD of a hidden number from the id (bat.loft): some hitters loft the ball more (4b18b, 504)

    // --- What else costs exit speed
    collision: 0.2242, // the most a swing can give is (1 + this) x bat speed + this x pitch speed at the plate (Savant's squared-up rule, 0.23)
    plateShare: 0.9,   // pitch speed at the plate as a share of release speed
    barrelCost: 0.0011, // R2.2b (step 1.5, owner's choice): exit speed x e^(-barrelCost x mph of his average bat speed above BAT.batSpeed):
                       // across hitters mean exit speed +0.71 a mph [MLB 0.645, 0.58-0.72], its 90th percentile +0.83 [0.854]
    barrelSlip: 0.0205, // ... and what a mishit loses x e^(barrelSlip x the same mph): a faster bat loses little on its best-hit balls, more on the middling ones (4b10h, 530)
    // Where along the bat the ball is met (516, on MLB's 350,000 balls with bat tracking), inches from the body: an early bat has turned past
    // the ball and meets it toward its end, a late one toward the hands. Session 23's jams (owner's choice) live here now.
    along: {
      // How far out front a *when* error meets the ball: 30 + (depthMap's inches - 30) x share x (86 / mph)^pow, `inside` farther a foot
      // inside, and `low` of hit.deep for a low pitch.
      reach: { share: 0.886, pow: 0.8857, inside: 1.9935, low: 0.3652 },
      // The place: `at` for a ball 30 inches out front, 2.4 ft up; per an inch farther out, foot fewer a foot inside, up fewer a foot
      // higher (MLB's own slopes), and its spread sd.
      at: 36.3, per: 0.753, foot: 9.71, up: 0.63, sd: 5.9263,
      hand: { size: 0.1174, from: 37.6641, pow: 1.82 }, // jammed: the exit speed lost, size x (inches short of `from` / 10)^pow
      end: [46.56, 2.9868], // the bat's end: half of it at end[0], over a width of end[1]. A ball all the way there ...
      lose: 0.3844,    // ... loses this share of its exit speed
      over: 0.191, wide: 0.1263, // ... has the bat pass this many inches farther over it, and its miss varies this share more
      to: 23.6996, loose: 20.5255, // ... and leaves this many degrees pulled, whatever the bat points at, scattered this many more
      climb: { rise: -0.0107, fall: 0.1766, from: 42.0 }, // inches: `rise` farther under the ball for each inch out front; past `from` the bat climbs over it, `fall` an inch
      turn: 15.1518    // degrees more pulled for each SD of the place's own draw
    },
    // Bat speed past the hitter's own usual pays less and less, as MLB's does (4b24, 520): exit speed counts the swing's mph less `rate` of
    // what is past `from`, easing in over `soft` mph.
    hard: { from: 2.1, soft: 1.4, rate: 0.9 },
    evSd: 0.5,         // exit-speed noise, mph: a small debt, no cause known (502, 505)

    // --- Which way the ball goes (4b15d, 510; MLB's own bat angles): degrees toward the pull side
    dir: {
      A: 15.5155,      // a ball met square, `at` inches out front, in the middle
      bat: 1.3, per: 2.302, at: 28.8, foot: 3.1, mean: 0.2, // where the bat points: bat x (per an inch farther out front + foot a foot inside + mean)
      in: 7.7,         // ... and the pitch's own push, a foot inside
      batSd: 3.8155,   // the bat's own noise, degrees
      sd: 2.7744, wide: 1.8923, soft: 17.154, // the ball's: sd + wide x (lift / 31.6)^2, x (1 + soft x the square of the speed it lost)
      tilt: [33.2, 7, 5.5] // the barrel hangs below the hands: degrees on a pitch 2.25 ft up, fewer a foot higher, and its spread. A ball met
                       // under its center goes the other way, a topped one to the pull side
    },
    steer: null,       // MLB's own rule for the direction in place of `dir` (7b2a, state.md 534; tools/lib/audit/r24-07b2a/arms); null: off. It may carry `open` and `turn.pow` (7b2e, state.md 538)
    // The working bat's parts (7b2g1n, state.md 586), all left out in 546's arm: rise (degrees by the pitch's rise in inches, x and y; climb: degrees an inch over 6),
    // side and high (the turn an inch, a share more a foot inside, a foot over 2.4; [fastballs, cutters, slow pitches]), tie (climb x the bat's own draw of direction).
    bat: null,         // where the bat meets the ball for its two angles, by pitch type, and how it points and climbs there, as MLB's bats do (7b2g1, state.md 546;
                       // tools/lib/audit/r24-07b2g1/arms); null: off, and the direction and climb hang on SWING.along's place alone. It works with `steer`.
    pathPull: 1.938,   // R2.3j3b (K1, state.md 298; owner's choice, Dec 18): degrees toward the pull side a SD of Swing Path; Lift pulls more
    foulLine: 90       // degrees from center past which a beaten-down ball is a foul at once; the real lines are B3.ball's (508)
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
    // Ms later (below 0: earlier) by count, [balls][strikes] (4b10d, 527): he looks for a fastball early in the count and waits with two strikes.
    wait: [[-2.6, 1.31, 3.6], [-3.03, 0.66, 2.84], [-4.88, -1.08, 1.97], [-4.88, -4.34, -0.64]],
    off: null,         // the working bat's *when* error (7b2g1n; m9, state.md 581 and 586): set for the pitcher's own fastballs (pit.usual); null: off.
                       // gap: mph under them; mid, sd: ms at each gap. late: a ms for each ms his fastball makes the hitter late; left: mph a left-hander's
                       // fastball counts more, OUR league's gap between the hands (.13; MLB's own is 1.44). up, toward, side: ms an inch of rise over 8, an
                       // inch of break toward the hitter, a foot of release side, [near the fastball, 6.5 mph under]. angle, slow: ms a degree the ball
                       // comes across, a foot inside (bend: degrees an inch of break; slow: x the gap). change: ms on change-ups and splitters. count:
                       // x `wait` and keep: ms, [fastballs, cutters, breaking, offspeed]. at, early, lateCost: SWING.mistime's, early by gap.
    readShare: 0.45    // share of an unread speed change that shows up as timing error (hitters adjust mid-swing)
  };

  // Handedness (owner's choice, Session 3): a small platoon edge for hitters facing opposite-handed
  // pitchers. Its size is set and reported at calibration (step 1.4).
  const PLATOON = {
    recognition: 0.03, // recognition added against an opposite-handed pitcher (taken off against same-handed)
    contactSd: 0.03,   // share of the *where* spread taken off against an opposite-handed pitcher (added against same)
    // R2.4 step 4c (state.md 533; null: off): what the pitcher's hand does to the swing itself, on MLB's sizes. A table by type is read by the
    // pitch's own speed and movement (SWING.near's shares), so a pitch between two types gets a share of each; one number is for every type. Each is the whole gap between
    // the hands: half to one, half to the other; `left` is what a left-handed pitcher adds over a right-handed one, shared out so the
    // league's average stays (lefties: their share of the pitches).
    //   swing   mph faster he swings against the opposite hand; left: mph faster at left-handers (below 0: slower)
    //   miss    the bat's reach x e^miss longer against the opposite hand, so he misses less; left: at left-handers
    //   over    inches less the bat passes over the ball against the opposite hand (a sinker running in on him is beaten down)
    //   meet    share less a ball that is hit is met off center (its spread, SWING.hit.s, as a power of e); left: at left-handers
    //   place   the pitcher's scatter (PITCH.miss) x e^place wider to the opposite hand; left: at left-handers
    hand: null
  };

  // Ball flight, fielding, throws and running (M1 step 1.2 task 7).
  // Off keys (R2.3i, the final review's finding 9; comments only): live code that changes nothing at today's values, kept on
  // purpose for the later fielding pass (state.md 218a, 233). They are not calibration: don't read them as fitted.
  //   onRunCap 1000          no cap on the infielder's off-balance cost (ball.js still takes the min() on every throw)
  //   mishitBox 0            no mishit slowing the batter out of the box (R2.3f5's mechanism, built and off), so
  //   mishitMid, mishitTop   are read by nothing that matters while mishitBox is 0
  //   contact.mis            worked out on every contact (pitch.js) for mishitBox; nothing reads it while mishitBox is 0
  const BALL = {
    // The flight (515): one law fitted on MLB's own air balls, distance and time in the air together, a caught ball read where it was caught.
    // Before: 512's, on distance alone; R2.3c3's drag, lift, slice and hook by direction (git, state.md 202).
    drag: 0.001522,    // air drag per foot at dragRef for 2024's ball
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
    dragRef: 140,      // ft/s (95 mph): the speed at which `drag` and `lift` are as given; in the air both grow as (dragRef / speed)^(1/8)
    lift: 0.002626,    // full backspin's lift per foot at dragRef
    // Its spin, from how the bat met it (507), in degrees. Backspin: the launch past u0, less a x the bat's own climb past 9. Sidespin: k x
    // the direction toward the pull side past `at`. Lift, turn and drag grow with them and level off at W; drag: what full spin adds to
    // the drag; sd: the ball's own draws of both (spinZ, cutZ). sat: lift alone levels off again, x 1 / sqrt(1 + (sat x backspin / 30)^2), so
    // high balls come down in time; m: how much more sidespin counts toward the drag (515).
    bend: { W: 27.68, u0: 10.89, at: 10.51, k: 0.6417, a: 0.5169, drag: 0.571, sd: 2.5, sat: 0.6807, m: 1.472 },
    dragSd: 0.055,     // the ball's own draw of drag (dragZ): seams and spin axis (512: carry's spread by speed)
    // share (7b2d, state.md 537; off): how much of that draw the ball's lift takes too; 1: a ball that drags 5 % more lifts 5 % more, so
    // the two cancel near 26 degrees and carry spreads more on flat and high balls, as MLB's does. Goes with dragSd .0647, bend.sd 2.965.
    share: 0,
    // airSd: a per-game draw of the day's air made at the game's start (B3.game: g.airZ, carried in each contact as contact.airZ), the
    // air's density (so drag and lift both) x (1 + airSd z), on the batted ball's flight only (the pitches' break doesn't read it: under
    // a tenth of an inch). R2.3c3, state.md 202. A contact without the draws (tools/replay.js) flies at z = 0.
    airSd: 0.0359,
    dt: 0.02,          // integration step in the air, seconds
    sample: 0.05,      // the ball's path is kept every this many seconds (fielding and the play script): at 0.1 it slipped past gloves (498)
    startHeight: 3,    // feet: the ball's height at contact
    low: null,         // low balls (7b2a, 534): { spin: true: topspin below 0 degrees too, height: feet up at contact, over: [from, to] degrees of launch over which that eases to startHeight }; null: off
    bounceUp: 0.33,    // share of the downward speed kept on a bounce (498: a chop came up too high)
    // An air ball's first bounce on the outfield grass (launched at 10+ degrees, landing grassFrom ft or more from home) loses forward
    // speed by the grass's friction, grassFric, and keeps at least grassOn of it (R2.3j3b, state.md 247 and 257; 521: one share, .68, sent
    // steep liners on to the wall and held flat ones back; fitted on MLB's own liners, where they're picked up and what they became).
    grassOn: 0.55,
    grassFric: 0.7,
    grassFrom: 150,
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
    rollDecel: 17,     // ft/s per second a rolling ball slows in the infield (508, was 9.2: slow balls stop)
    turf: 10,          // ... and on the outfield grass, where the air's drag comes on top (521: at one rate for every speed, slow balls
                       // died 25 ft short of where MLB's are picked up and hard ones ran 25 ft too far)
    // The ground (milestone R, step 7b2h2, state.md 553 and 557; null: off, the four numbers above). On: the ball keeps its spin from hop to
    // hop, so only its slip against the ground costs it speed (the textbook's bounce: a solid ball that slides or grips), with bounceUp and
    // bounceFric as they are; bounceOn, rollDecel and turf aren't read. spin: the topspin the bat's collision gave it, rpm: [level, per degree
    // of launch, per degree of the bat's climb, per mph of exit speed], between spinEnds; loss: the share of its speed into the ground that
    // every hop also takes from its speed forward; roll: ft/s per second it slows once it rolls, anywhere, with the air's drag on top.
    // The arm's: { spin: [-5314, -158, 138.8, 53.9], spinEnds: [-6000, 9000], loss: 0.15, roll: 6 }.
    // first: true (step 7b2f4, state.md 559 and 560): a liner's first bounce on the grass goes by this rule too, and grassOn, grassFric and
    // grassFrom aren't read. Left out: that bounce keeps its own rule.
    // Three words for a hop (step 7b2h4, state.md 563 and 565; each left out: off). by: ft/s forward at which loss is as written; it grows
    // with the square of the forward speed. circle: [feet from home, how much more loss a hop inside it takes], the plate's dirt circle.
    // rim: true: after a hop the ball's rim never turns faster than the ball goes. That arm's: loss 0.1125, by 95, circle [13, 0.1], rim true.
    ground: null,
    wallBack: 0.1,     // share of speed a ball keeps bouncing off the wall. R2.3j3b3 (the architect's named setting, 6.3 item 1q; j3t's, state.md 324): 0.1, was 0.2
    maxTime: 12,       // seconds: a guard
    reach: 8.3,        // feet: a fielder can catch a ball this high (with a reach or jump; Session 21: was 8)
    glove: 4.4,        // feet: a fielder gets a ball this far from where he stands (arm, glove, lean; Session 21: was 4)
    diveReach: 4,      // feet a dive (a diving stop or catch) reaches past the glove
    jumpReach: { reach: 10, from: 60 }, // feet: an infielder leaps this high for a ball in the air `from` ft or more from home (498)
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
    fieldHeight: 5,    // feet: a bouncing ball this low can be fielded (498, was 3.5)
    // A hard ball isn't always handled (508, Statcast's hit_location and hits by speed): the chance `hot` at 80 mph over the ground at the
    // glove, growing with the speed's square; hotPast: the share of those that get by, the rest are knocked down.
    hot: 0.285,
    hotPast: 0.5,
    // Milestone R, step 7b2f (state.md 543; levers, off: null). quick: what an infielder loses of the balls he gets to goes by the seconds he
    // had, not by the ball's speed: at1 of them at one second, falling e^(-fall) a second, `most` at most; past: the share that gets by.
    // after: which grounders he gets to, by position: [seconds later off the mark, how many feet a foot to the side counts as; straight in or
    // back counts one]. It says whether he has the ball, not when: those he has he has as soon as his own legs take him there.
    quick: null,
    after: null,
    catchSd: 0.09,     // seconds: how sharply a catch's chance falls off with the margin
    catchAt: 0.045,    // seconds of margin for an even chance at a running or diving catch (Session 21: was 0.05)
    diveLoss: 0.6,     // seconds a diving stop adds before the throw
    getUp: 1.0,        // seconds a fielder loses chasing a ball he dove for and missed
    gather: 0.5,       // seconds to pick up a ball in the outfield (515: .25 was too quick on balls to the lines)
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
    // Two at second (514, on MLB's own grounders): the feed's catch-to-throw is `feed` seconds shorter (at least .3) and the run to the ball
    // costs it only the share `run`; the turn takes `pivot` seconds, `wide` more a foot of the feed past 40, and varies by sd.
    // Step 7b2q3 (state.md 623, 628, 629), the infield's choice on a grounder with a force, under two out. pick, null: off, no draw; on:
    //   { home: 0.6, late: 0.55, homeSd: 0.6, at: { P: [1.0, 0.4], '1B': [0.45, 0.3] } }, all four words there (inPlay throws if one isn't)
    // Third: only the fielder who can carry the ball to the bag. at: seconds to spare the pitcher and the first baseman ask before they throw to
    // second, and the spread of that, one draw an option; everyone else asks what they did (.12). home: asked at the plate with the bases full,
    // homeSd its spread, one draw; never under the .12. late: less asked there from the 7th on with the score within a run.
    // The draws go in the options' order (home, then second), and are taken even when home is already chosen.
    two: { feed: 0.253, run: 0.55, pivot: 0.717, wide: 0.0091, sd: 0.3035, pick: null },
    // A liner an infielder catches (514): a runner who isn't stealing turns back this many seconds after contact, off first, second and
    // third, give or take sd, and can be doubled off.
    freeze: { at: [0.55, 0, 0.55], sd: 0.3 },
    // Outfielders' legs, MLB's own (515): top speed (ft/s) at the average Speed and Range; the seconds more for a way straight `back` or
    // straight `in` (x the way's share of it ^ backPow, inPow); `wall` more at the fence, fading to none `near` feet from it. Their first
    // step is POS's.
    legs: { top: 28.14, back: 0.563, backPow: 3.6, in: 0.184, inPow: 1.7, wall: 0.45, near: 15 },
    // Outfielders don't catch every ball they reach in time (521, on MLB's 104,809 chances: 92 of 100 with .3 to .5 s to spare, 84 at the
    // wall with .5 to .75): the share missed is open[0] x (its seconds to spare / .3, at most 1) x e^(-seconds / open[1]), and within
    // legs.near feet of the fence wall[0] x e^(-seconds / wall[1]).
    miss: { open: [0.136, 0.42], wall: [0.03, 20] },
    onRun: 0.0165,     // seconds an infielder adds to his catch-to-throw per foot he ran to a ground ball (Session 20: he sets his feet
                       // before he throws), refitted with POS on MLB's own balls (498, 512)
    inBack: 0.008,     // seconds a foot an infielder loses going back under a ball in the air, his back to it (498; 515)
    inTurn: 0.3,       // ... and the seconds lost turning for it, whole from 10 ft back (515)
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
    // Milestone R, step 7b2r2 (state.md 550; two levers, off: null and false). contactLead { at, per, walk }, each [off first, off second]: feet off
    // the base at release for a runner who isn't stealing (Savant's leads), feet more for each foot his Baserunning adds to `lead`, and feet he
    // walks until the ball is hit; it takes the place of lead + shuffle there (third base keeps them), never in a steal. fullGo: with two out and a
    // full count, forced runners go with the pitch.
    contactLead: null,
    // The man on second, not forced, on an infielder's grounder under two out (state.md 642, 646; a lever, off: null). { KI, I } his log-odds of going
    // by the ball's direction (degrees, minus toward third), { KP, P } the same on the pitcher's and catcher's balls; v a ft/s from 27.5; br a step of
    // Baserunning; own: one sd of his Daring; clock: a second the ball beats him to third by, shortstop's balls alone, with turn, short's own line moved
    // at KI's knots so his share stays. look: how often that fielder looks at him, hole: shortstop's past cut degrees toward third; then the margin he
    // asks, ask, with one draw's sd.
    second: null,
    fullGo: false,
    // The working ground ball (step 7b2pt1, state.md 726, from tries 664 to 718; the working arm is tools/lib/audit/r24-07b2pt1/arms/t16f.json).
    // Levers, all off. Those with a line of their own below are null; the others are not there at all, which is off.
    //   way: { one: true }: who picks up a ball no infielder could stop is asked of the men as `after` has them. Its other words are tries not taken:
    //     up, home, spinTo (the bounce); start, early, toFirst, back, keep, keepOn, high, dive, yield, past (reaching it); away, turn, hands, run (the throw).
    //   misplay: a ground ball misplayed costs time in place of the sure error. at: the chance at 90 mph, ev: its growth by 10 mph, time: the mean seconds
    //     lost, err: the share scored an error when it cost the out. P: the pitcher's own (slow: their chance under 60 mph; by: their chance by speed and how the
    //     ball comes; err as { at, v }: by speed; air: the share of level balls in the air they don't hold), C.slow: the catcher's, four: { at, ev, err } by man.
    //     P.airLost: seconds such an air ball costs them. A STAND-IN: in MLB it goes off them, often to another man, and the game has no such play (695).
    //     A ball an infielder misplays stays theirs too: a stand-in for one that goes off their glove to another man (692, 693).
    //   push: { grip }: a limit on how far a ball spinning forward is pushed on by a bounce, a share of bounceFric's own force (rim, fwd, share: not taken).
    //   spot.by: { empty, first, other } x { R, L } x man: where they stand by the bases and the bat, [deep, across] spreads; three parts: two places to stand.
    //   quick.edge, quick.by: a ball they only just get to is missed more often; a man's own words in quick (not taken).
    //   two.back: the turn grows by feet of throw from behind the line to first, in place of wide.   two.know: how much of a runner's speed they know.
    //   two.bar { at, feet }, two.barC: seconds to spare the three infielders, and the catcher, ask before they throw to second.
    //   two.fail, two.failP: the share of good feeds to second nothing comes of, the infielders' and the pitcher's. two.err { four, P }: their errors,
    //     [an error at all, the covering man's, it goes far, the batter moves up too].   two.lostFC: a race lost at second is scored a fielder's choice.
    //   two.lateP: seconds later the relay is after the pitcher's feed.   two.near { flip, two, keep, floor }: by the bag at second, a toss or their own foot.
    //   two.own: their own turn after their own step on second, by man.   two.own1 { tag, choose, bar, late }: the first baseman, second or their own bag first.
    //   nil: true: one draw more on each ground ball and nothing else, the null copy of an arm.
    way: null,
    misplay: null,
    push: null,
    nil: false,
    chargeFt: 15,      // feet an outfielder must come in toward home to field a hit for it to count as charging it
    chargeGain: 0.3,   // seconds quicker his throw is then (momentum toward the infield)
    // Milestone R, step 7b2f2 (state.md 548; a lever, off: null). { from, to, least, most }: an outfielder's seconds from having a hit to starting
    // his throw, by the degrees between his run and the throw: least to `from`, most past `to`. It takes the place of gather and chargeGain on the
    // batter's try for second and on throws at runners behind a single; throws on doubles keep those two.
    pickTurn: null,
    // Step 7b2r3 (state.md 551; a lever, off: false): pickTurn's rule on an outfielder's throw home after a catch too.
    catchTurn: false,
    // Milestone R, step 7b2r5a (state.md 561, 570, 570h, 575; a lever, off: null). The runner's clock on caught flies, in seconds:
    //   { tau: 0.74, turn: { from: 30, to: 120, least: 0, most: 0.45 }, home: 0.42, third: 0.15, sure: 0.2, hits: null }
    // tau: how he gets up to speed, a curve in place of `accel`'s steady push (561: MLB's 90-ft splits). turn: the turn of the outfielder who
    // caught it before he throws to third or home, by the degrees between his run and the throw, as in pickTurn (570: the size is measured, the 30
    // and 120 are a choice). home: more on an outfielder's throw to the plate (561, 570, 570g: measured; its cause isn't known). third: more a
    // runner asks before he tags for third (570). sure: his error in judging at average Baserunning (561), which with the outs after the catch
    // also sets the seconds he asks for. hits: the same clock on hits (step 7b2r5m, below).
    // Step 7b2r5j (state.md 589, 597, 599), three words more, each left out: off. { .., home: 0.53, plate: 0.25, clean: 0.33, luck: 0.34 }: on an
    // outfielder's throw to the plate only. plate: more a runner asks before he tags for home. clean: how cleanly it was caught, one draw's sd on
    // the throw's start, which the runner sees. luck: everything after, one draw's sd on the ball's arrival, which he doesn't. The four were
    // sized together on MLB's flies, and home, plate and luck trade against each other: never change one alone.
    // Step 7b2r5k (state.md 603, 607), one word more, left out: off. behind: { by: 3, from: 4, more: 0.18 }: a runner on third asks `more` seconds
    // more before he tags for home when his side is `by` runs or more behind in inning `from` or later, whoever caught it (as plate). No draw, and nowhere else. It goes with
    // plate: 0.23 (plate alone was sized on every score, these too): never move one without the other.
    // Step 7b2r5m (state.md 611, 613), the same clock on hits. hits: { pick: 0.33, round: 0.33, care: 0.3, wait: 0.72, front: 0.44, see: 0.5,
    // clean: 0.72, dear: 0.11 }, seconds; null: off; on, all eight must be there (inPlay throws if one isn't). pick: more an outfielder needs to
    // pick a ball up than to throw a caught one. round: lost at each base rounded. care: more a runner asks at third under two out, and the batter
    // there always. dear: more the runner on second asks for home under two out. wait: he goes later on a ball in the air; front: sooner on a
    // grounder in front of him; see: he sees any other grounder through (all three the runner on second, under two out). clean: how cleanly the
    // outfielder picked it up, one draw's sd a ball, which every runner sees (clock.clean is the catch of a fly: another word, another draw).
    // sure and luck are the clock's own, on hits too: luck on an outfielder's throw at a runner. wait, front and dear go together: never one alone.
    // Step 7b2r5s (state.md 622, 626), three words more in hits, for the runner on first only; each left out: 0, and the game goes on without it.
    // { .., jump: 0.16, quick: 0.15, tight: 0.18 }: jump: he goes sooner on a ball in the air that clearly drops, under two out; quick: sooner
    // with two out; tight: with two out he asks more before he tries for third. Never before contact. Not on ground balls the infield plays.
    // On, a hit reads neither BALL.turn, ofEffort, dareBat3 nor dareFor, nor on an outfielder's ball gather, chargeGain or pickTurn.
    // With the clock on, a tag-up reads neither pickTurn, catchTurn nor accel, nor the size of CPU.tagup.need (only that his base has one).
    clock: null,
    frontSp: 5,        // degrees: a grounder hit left of this is in front of a runner on second (he holds till it's through)
    armBlind: 0.5,     // share of a fielder's arm above (or below) his position's that runners don't see when they
                       // judge a throw (step 1.4: so a strong arm throws out runners who test it, not only holds them)
    dare: 0.08,        // seconds of margin a runner wants before taking an extra base: one number for every
                       // runner, not a player trait (owner's choice, Session 3)
    // R2.3j3b3 (the architect's named lever, phase2-r23.md 6.3 item 1q; j3t's scratch key, state.md 324, made real): seconds of margin
    // the batter-runner wants before stretching to third only (ball.js hit(): the stretch to second keeps BALL.dare). A league setting,
    // not a rating hook. At BALL.dare's 0.08 it plays as before.
    // A negative margin: the batter goes for third on a ball the throw beats by a little, never thrown out stretching (M1's rule).
    // R2.3j3s (6.3 item 1v): moved here from RUN.dareBat3, so it stays out of every player's run inputs (ratings copy RUN's keys).
    // Refitted in 515 with MLB's outfielders: 0.35 (512: -0.17).
    // 521: 0.40, with the ball's longer roll.
    dareBat3: 0.35,
    // Break-even chance of being safe for taking third (3) or home (4) on a hit, by outs (0, 1, 2), from a
    // run-expectancy table: an out at third or home costs a lot with nobody out, little with two out
    // (Session 7; the rule by base and outs is the owner's choice, Session 8; the rates are Claude's default).
    // Still one rule for every runner, not a player trait.
    breakEven: { 3: [0.73, 0.73, 0.9], 4: [0.93, 0.75, 0.42] },
    dareShift: 0,      // seconds added to every break-even margin (a calibration knob)
    // Where the fielders stand (507, MLB's average spots, home plate mended in 507c; 515 took out 512's deeper
    // outfielders): [feet from home, degrees from center, plus toward right field] by the batter's
    // side, with nobody on, a runner on first only, and any other runners.
    spots: {
      empty: {
        L: { '1B': [124.6, 37.89], '2B': [148, 19.59], '3B': [124, -24.12], CF: [322.7, -1.67], LF: [291.5, -28.39], RF: [300.9, 26.27], SS: [152.9, -4.72] },
        R: { '1B': [113.6, 29.62], '2B': [153, 10], '3B': [122.1, -36.63], CF: [323, 1.51], LF: [302.5, -26.2], RF: [291.3, 27.93], SS: [148.2, -18.51] }
      },
      first: {
        L: { '1B': [89.3, 40.99], '2B': [143.4, 19.87], '3B': [121.6, -24.14], CF: [323, -1.57], LF: [292.2, -28.36], RF: [300.6, 26.4], SS: [149.8, -4.39] },
        R: { '1B': [87.8, 40.56], '2B': [149.1, 10], '3B': [119, -36.68], CF: [323.2, 1.47], LF: [302.6, -26.25], RF: [291.4, 28.05], SS: [144.9, -17.54] }
      },
      other: {
        L: { '1B': [116.5, 37.92], '2B': [142.7, 19.23], '3B': [109.9, -30.44], CF: [320.4, -1.62], LF: [289.9, -28.18], RF: [298.9, 26.28], SS: [146.7, -4.9] },
        R: { '1B': [108.1, 30.5], '2B': [146.5, 10], '3B': [116.7, -36.66], CF: [320.6, 1.43], LF: [300.1, -26.19], RF: [289.8, 27.89], SS: [143.1, -18.01] }
      }
    },
    // They lean toward a Lift hitter's pull side too (507): inf and of, the infield's and the outfield's share of the degrees a SD of his
    // Swing Path pulls his grounders (gb) and his balls in the air (air).
    own: { inf: 0.2, of: 0.2, gb: 1.94, air: 1.94 },
    // Feet, one SD each way: where he happens to stand on this pitch (498). of may also be [deep, across], one pair for all three outfielders,
    // or a pair for each: { LF: [deep, across], CF: .., RF: .. } (step 7b2f4, a lever: state.md 560).
    spot: { of: 17, inf: 7.5 },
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
    // Levers on `throw` (step 7b2pt1, state.md 726; from 718), not there is off. far { q, floor }: the chance a throw goes wild by its length, floor + the share of a
    // normal spread of q x feet / 100 past 1 (or { at, pow }); throwIn { ft, by }: x by for a pitcher under ft from home; throwBy { man: x }: not taken.
    fly: 0.00225,      // a dropped fly ball or line drive (0.009 x 0.25, R2.3r2)
    hard: 2,           // multiplier on a diving or running play
    adv: 0.0224,       // R2.3r2: an outfielder misplays a hit (the runners and the batter take a base more), x Hands; fitted on seeds 1-2 to 0.15 a team-game
    advIn: 0.5,        // R2.3r2: the same on a force play's relay, as a share of adv (named, not fitted)
    // Step 7b2y3b (state.md 730), a lever, null is off: MLB's errors on hits, in place of adv on a hit (adv stays the relay's). Every number is MLB's 2024 to 2026
    // (tools/lib/audit/r24-07b2y3b/shares.py); every chance x Hands. All six words or none:
    //   miss [single, double, triple], each [nobody on, somebody on]: an outfielder misplays it, a chance per hit.
    //   toss [single, double, triple], each [0, 1, 2 out]: an outfielder's throw gets away, a chance per hit, only with somebody on.
    //   inf { P, C, 1B, 2B, 3B, SS }: the throw gets away on an infield hit on the ground, a chance per HIT with nobody on (not per throw: that isn't measured).
    //   on: inf x this with somebody on.
    //   bat { miss, toss, inf }, the batter past the hit: none [1, 2, 3 bases] with nobody on; some [after a single, after a double], each [stays, when a runner
    //     could still move; then of those who go, 1, 2, 3 bases]. A triple's batter scores.
    //   run { miss, toss, inf }, a runner past where the hit left them: [the batter stayed, the batter went], each [[0, 1, 2 from second], [0, 1 from third]].
    // Three more words (step 7b2y3b2, state.md 733; r24-07b2y3b2/shares2.py), each may be left out and then changes nothing. All are multipliers whose mean over MLB's own
    // hits in each cell of the word they go on is 1, so miss, toss and inf x on stay MLB's rates there:
    //   tossOn, x toss: [single, double, triple], each [0, 1, 2 out], each [first only; second taken, whatever else; third taken and second empty], the bases before the hit.
    //   infOn, x inf x on: { P, C, 1B, 2B, 3B, SS }, each by the same three groups of bases.
    //   missBall, x miss: [single, double, triple], each [nobody on, somebody on], each [launch under 10 degrees, 10 to 25, 25 up].
    onHit: null,
    // Step 7b2y3c (state.md 736), two levers, null is off. Every number is MLB's 2024 to 2026 (tools/lib/audit/r24-07b2y3c/plan.md, out/shares736.txt); every chance x Hands.
    //   catch { 1: { P, 1B, 2B }, 2: { 2B, SS }, 3, 4 }: on a grounder's first throw that beat the runner, the chance the fielder covering that base doesn't hold it. The out
    //     is lost, and the error is theirs; bases as on a wild throw. Not on a ball carried to the bag, nor on a feed to second that BALL.two.err rules: its own share has it.
    //   drop { far, out: [ran under `far` feet, ran `far` or more], inf: { line, fly, popup } }: in place of fly and its .35 seconds to spare, the chance a fair ball in the air
    //     (10 degrees up or more) that was caught is dropped: an outfielder's by the run, everyone else's by the kind of ball. Foul or lower balls keep fly.
    //     One more word, may be left out and then changes nothing (step 7b2y3c2, state.md 740): outBall { line, fly, popup }, each [under far, far or more], x out. Its mean
    //     over MLB's own fair chances in each run group is 1, so out stays MLB's rate there (tools/lib/audit/r24-07b2y3c2/two740.py).
    catch: null,
    drop: null,
    // Steps 7b2y3d and 7b2y3d2 (state.md 747), two levers, null is off. Every number is MLB's 2024 to 2026 (tools/lib/audit/r24-07b2y3d2/plan.md, out/); the chance of an error that loses an out isn't touched.
    //   bases { fumble, wild, catch, dropOut, dropIn }: where everyone ends after an error that lost an out, by kind (dropOut, dropIn: an outfielder's drop, anyone else's).
    //     A kind left out plays as with null. The failed feed to second isn't here: BALL.two.err has its bases. Each [under two out, two out], each by who is on (1 first + 2 second
    //     + 4 third, 0 to 7), each a list of whole endings [share, batter, from first, from second, from third] (1 to 4, 4 home; null nobody there).
    //     The two out states may hold the same list (arm y7, where neither had 30 plays) or the same words in part (arm y8: each its own plays mixed with ten plays of one prediction for both).
    //   steal { p, alone, third, who }: in place of stealThrow. p: the chance, of each made steal (not of each throw: nobody counts the throws), that the throw gets away, [second with third empty, second with third taken, third], pickoff
    //     breaks out. The runner thrown at takes, on a steal of second, alone [1, 2 bases], or with a runner on third, who scores, third [0, 1, 2]; on a steal of third, home.
    //     who [second, third], each { pos: share }: who is charged. Errors on steals of home aren't here (MLB had 14 in three years), nor those on which nobody moved up.
    bases: null,
    steal: null,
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
    feet: null,        // step 7b2u4 (state.md 662), a lever, off: a stealing runner's lead and jump away from the average runner's, x this
    luck: null,        // the same step, a lever, off: in place of sd
    // Step 7b2u6 (state.md 668), levers, all off:
    clock: false,      // a stealing runner runs on BALL.clock's curve (tau), not runTime's steady push
    run: null,         // [second, third]: seconds they have run when the ball is let go, for the middle jump; their secondLead is part of that ground, so it goes
    try: null,         // { sd, seen }: a jump drawn on each pitch, seconds; `seen` is the share of its variance they know before they decide
    after: null,       // [second, third]: one normal spread after the catch, seconds, in place of sd (or luck) and BALL.playSd
    level: [0, 0],     // with `after`: seconds given to the runner (below 0: taken), what the pieces leave over
    // Step 7b2u7 (state.md 669), levers, both off:
    // Step 7b2u8 (state.md 670), levers, both off:
    hold: null,        // { sd }: Hold (owner's choice, Dec 29, 2026: a hidden pitcher rating): seconds of delivery their own, one sd; a better Hold is a quicker one.
                       // A normal z from the pitcher's id (B3.ratings), tied to no other rating and not to their hand. Runners know it
    lead: null,        // [second, third]: a stealing runner's lead, feet, the middle runner's, in place of BALL.lead
    // Step 7b2u13 (state.md 676), levers, both off: the handed start. MLB's runners are now and then given a start, every runner as often on a chance.
    handed: null,      // { big: [right, left], early: [right, left] }: chances of a big jump and of an early break on a pitch, by the pitcher's hand
    handedFeet: null,  // { big: [..], early: [..] }: feet off first as the ball leaves the hand, even quantiles from least to most
    leftLead: 0,       // step 7b2u17 (state.md 684), a lever, off: feet a runner on first is nearer the bag, before the pitcher moves, on a try off a left-hander
    leftCost: 0,       // step 7b2u16 (state.md 682), a lever, off: seconds a runner on first takes off their chance against a left-hander, before they go
    path: 90,          // feet from bag to bag a stealing runner has, their lead in it (87.75 by the rule book: 18-inch bags, first and third inside the square, second centred)
    adaptAt: null,     // the share of the battery's answer to their speed (adapt) that falls before release, a quicker delivery; the rest falls after the catch.
                       // The race adds the same seconds either way: it moves only where they are at release, at the catch and when the bat meets the ball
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
    steal: { min: [0.68, 0.78], full: [0.85, 0.92], rate: [0.067, 0.038], twoOut: 0.6, judge: 0.8, green: 0.42,
      // when (step 7b2u2, state.md 659; a lever, off: null): in place of twoOut, `go` x outs[to second, to third][0, 1, 2] x score[before the 7th, from it on][the
      // batting side's lead: -4 or worse; -3, -2; -1; level; +1; +2, +3; +4 or more] x hand[to second, to third][right, left].
      when: null,
      // habit (step 7b2u4, state.md 662; a lever, off: null): `go` x e^(habit x the runner's own hidden z).
      habit: null },
    // Tag-ups (step 1.4): the lead runner goes when he judges his chance (B3.ball.tagupOdds, plus his own
    // Baserunning error) is at least this, from second or from third.
    // anyFly (step 7b2r2, state.md 550; a lever, off): he may tag on any fly an outfielder catches, one over 50 degrees up (PO) too.
    tagup: { need: { 2: 0.8, 3: 0.6 }, anyFly: false },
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
      // R2.4 step 4b10c: line, take and type again, with `seem` (below) and the called edges (PITCH.callAt) in. (Before, line: [[-0.0818, -0.0064, 0.1097],
      // [-0.0575, 0.0056, 0.176], [-0.0672, 0.0207, 0.2078], [-0.2941, -0.0248, 0.2316]].)
      line: [[-0.1017, -0.0062, 0.1344], [-0.0478, 0.0161, 0.1884], [-0.0297, 0.0374, 0.2038], [-0.425, 0.0093, 0.1993]],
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
      take: [[0.3061, 0.0741, 0.0208], [0.1919, 0.0629, 0.0238], [0.2605, 0.0777, 0.0202], [0.7784, 0.1473, 0.0237]],
      // R2.4 step 4b8 (Claude's default): hitters treat each pitch type its own way (B3.manager's swing), as MLB's do: they let more fastballs
      // off the zone go by, chase more slow stuff, and take a curve or a sweeper all the way more often. lean: feet his line moves out for
      // the type; two: feet more with two strikes (only sinkers needed it: ours swung at 14 points too many of them off the zone); take: x the odds
      // that he takes it all the way. Fitted to MLB 2024-2025's swings at like places: the average miss by type is 16% of what it was off the
      // zone, 8% in it. Was none (every type alike: chases 28% at fastballs and at off-speed [MLB 25, 34], now 24 and 34).
      type: {
        FF: { lean: -0.1282, two: 0, take: 0.561 },
        SI: { lean: -0.0312, two: -0.152, take: 1.567 },
        FC: { lean: 0.0146, two: 0, take: 1.193 },
        SL: { lean: 0.0853, two: 0, take: 1.921 },
        ST: { lean: 0.1258, two: 0, take: 3.392 },
        CU: { lean: -0.0184, two: 0, take: 2.536 },
        CH: { lean: 0.1294, two: 0, take: 1.187 },
        FS: { lean: 0.0969, two: 0, take: 0.954 }
      },
      aggTake: 0.45 / THIRDS,       // share of those takes an Aggressive hitter skips (a Patient one adds): he judges
                           // more pitches himself, which pays off with good Discipline (owner's choice). Session 15:
                           // was 0.6 (Aggressive moved zone swing 2x as much as chase; MLB's overall swing moves both alike)
      // With two strikes he commits sooner to protect the plate, so he judges where the pitch will cross more roughly: feet of
      // noise added (in quadrature) to his Discipline's judgeSd, the same for everyone (Session 18: MLB 2024's two-strike swing
      // curve is flatter than its curve before two strikes; the engine's had the same steepness, so it swung 2-3 points too
      // often in the zone and chased 3-5 points too little).
      twoSd: 0.002, // about none since 4b10c (was 0.15): seem's strikes do its work
      // A harder thrower rushes his decision (Session 36, step 2.1g item 2, V1, owner's choice; the sizes Claude's default):
      // per mph of the pitcher's fastball over PIT.velo, his judgment noise x exp(sd) and his line `lean` feet toward a strike.
      // Sized by paired replays (tools/velo.js, both staffs at 40-80) to MLB's same pitcher a mph faster (real.js dvelo): chase
      // +0.69 [+0.70], zone swing +0.24 [+0.22], swing +0.42 [+0.48], exit speed -0.11 [-0.16] (were +0.15, +0.24, +0.17,
      // -0.09); walks +0.02 [-0.27] (were +0.24: the engine's at-bats still lengthen +0.048 pitches a mph [MLB +0.007]).
      rush: { sd: 0.021, lean: 0.0077 },
      side: { inside: 0.1, away: 0.06 }, // Session 37: feet nearer a strike off the inside edge, farther off the outside one (B3.pitch.look)
      // R2.4 step 4b5 (Claude's default): hitters let pitches off two edges at once go by more than pitches off one, as MLB's do. With the square
      // box they swung at 13.9 points too many of them (2.5 off one edge, 11.9 just inside a corner); now -0.7, 0.9 and 1.1 [MLB 2024-2025].
      eyeRound: 0.817,     // the radius of the corners of the zone a hitter swings at, feet (was 0: square)
      eyeOut: 0.097,       // feet nearer a strike every pitch looks (was 0), which gives back the swings the corners take away
      takeAll: 1,          // x every chance of taking all the way: a lever for fits (it does the same as the 12 take numbers)
      // How high a pitch seems when he chooses (4b10c; B3.pitch.look): he must choose before it is done falling, so it seems to cross higher than it
      // will, by `share` (with no, one and two strikes) of what its type falls beyond `at` feet, and by `unread` more if he didn't pick it up.
      seem: {
        share: [0.293, 0.253, 0.204], unread: 0.23, at: 2.177,
        low: [0.641, 0.739, 0.806], // under the zone each foot counts for this much, by strikes
        high: [0.132, 0.02, -0.069], top: { CH: 0.238, FS: 0.238 } // feet higher a pitch in the upper half looks, by strikes and for a type
      },
      lookShare: 1,        // share of the movement he doesn't read that misleads where he thinks it crosses
      lookCloser: true     // a misread draws his eye toward the zone across the plate, never away from it (step 1.5 task 4; up and down: seem)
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
      // Where he aims (R2.4 steps 4b10b, c and e, state.md 525, 526 and 531; Claude's default, fitted to where MLB 2024-2026's pitches end up). One
      // place for each type, batter's side and count, moved by what is the pitcher's own (B3.manager's placeOf). It took the place of a chance of
      // the zone, insets, chases, buried pitches and pitches inside, each with its own rule. Counts run 0-0, 0-1, 0-2, 1-0 ... 3-2; feet.
      place: {
        // By type: [same-side batter, opposite-side], each [feet to his arm side of the plate's middle, feet up] by count.
        at: {
          FF: [[[-0.175, -0.18, -0.264, -0.172, -0.145, -0.225, -0.129, -0.13, -0.172, -0.068, -0.079, -0.113], [2.729, 2.886, 3.296, 2.662, 2.786, 3.134, 2.638, 2.675, 2.895, 2.612, 2.649, 2.682]],
            [[0.136, 0.041, 0.243, 0.091, 0.044, 0.172, 0.145, 0.077, 0.117, 0.161, 0.104, 0.068], [2.762, 2.997, 3.393, 2.719, 2.892, 3.209, 2.681, 2.741, 2.955, 2.645, 2.659, 2.686]]],
          SI: [[[0.17, 0.265, -0.032, 0.167, 0.24, 0.016, 0.165, 0.194, 0.051, 0.13, 0.184, 0.112], [2.395, 2.326, 2.417, 2.324, 2.348, 2.393, 2.334, 2.35, 2.386, 2.369, 2.338, 2.346]],
            [[0.235, 0.225, 0.076, 0.207, 0.166, -0.049, 0.243, 0.199, -0.041, 0.254, 0.223, 0.086], [2.387, 2.431, 2.732, 2.35, 2.414, 2.655, 2.366, 2.383, 2.544, 2.418, 2.354, 2.424]]],
          FC: [[[-0.463, -0.613, -0.882, -0.411, -0.506, -0.756, -0.354, -0.429, -0.575, -0.364, -0.302, -0.307], [2.325, 2.277, 2.257, 2.327, 2.323, 2.273, 2.309, 2.283, 2.29, 2.213, 2.343, 2.355]],
            [[-0.181, -0.313, -0.183, -0.202, -0.27, -0.126, -0.112, -0.186, -0.131, -0.125, -0.12, -0.074], [2.582, 2.667, 2.579, 2.562, 2.639, 2.554, 2.522, 2.55, 2.563, 2.392, 2.484, 2.469]]],
          SL: [[[-0.429, -0.628, -0.933, -0.421, -0.512, -0.797, -0.316, -0.383, -0.603, -0.395, -0.291, -0.337], [2.071, 1.827, 1.576, 1.996, 1.927, 1.655, 2.091, 2.026, 1.833, 2.003, 2.099, 2.062]],
            [[-0.031, -0.153, -0.316, -0.077, -0.14, -0.293, -0.033, -0.106, -0.231, 0.042, -0.055, -0.116], [2.108, 1.816, 1.461, 2.056, 1.95, 1.58, 2.141, 2.092, 1.805, 2.111, 2.1, 2.071]]],
          ST: [[[-0.427, -0.682, -1.117, -0.436, -0.567, -0.971, -0.336, -0.438, -0.73, -0.192, -0.366, -0.407], [2.163, 1.926, 1.693, 2.094, 2.01, 1.767, 2.135, 2.116, 1.895, 2.146, 2.143, 2.103]],
            [[0.078, 0.03, -0.237, -0.016, -0.002, -0.159, 0.009, -0.038, -0.108, -0.305, -0.067, -0.039], [2.206, 1.958, 1.571, 2.113, 2.044, 1.739, 2.224, 2.103, 1.945, 1.858, 2.243, 2.152]]],
          CU: [[[-0.225, -0.396, -0.638, -0.233, -0.312, -0.541, -0.217, -0.264, -0.399, 0.082, -0.083, -0.241], [2.059, 1.746, 1.283, 1.966, 1.849, 1.446, 1.995, 1.974, 1.709, 1.89, 2.015, 1.911]],
            [[0.089, 0.08, -0.096, 0.089, 0.062, -0.057, 0.078, 0.069, -0.009, -0.047, 0.098, -0.012], [2.069, 1.75, 1.21, 2.02, 1.884, 1.446, 2.098, 1.994, 1.695, 2.018, 2.106, 1.96]]],
          CH: [[[0.055, 0.05, 0.015, 0.037, 0.07, 0.02, 0.084, 0.057, 0.016, 0.242, 0.072, 0.04], [1.97, 1.681, 1.403, 1.917, 1.798, 1.5, 1.97, 1.923, 1.667, 2.179, 1.961, 1.932]],
            [[0.381, 0.517, 0.722, 0.377, 0.421, 0.61, 0.312, 0.357, 0.467, 0.319, 0.285, 0.287], [1.987, 1.751, 1.505, 1.985, 1.856, 1.628, 2.022, 1.976, 1.765, 2.067, 1.997, 1.969]]],
          FS: [[[0.07, 0.008, 0.039, 0.061, 0.064, 0.023, 0.008, 0.033, 0.051, 0.195, 0.021, 0.077], [1.925, 1.61, 1.433, 1.805, 1.731, 1.458, 1.746, 1.831, 1.651, 2.262, 1.81, 1.829]],
            [[0.319, 0.394, 0.532, 0.273, 0.332, 0.467, 0.172, 0.273, 0.385, 0.273, 0.268, 0.198], [1.989, 1.713, 1.514, 1.908, 1.815, 1.622, 1.903, 1.941, 1.752, 1.949, 1.965, 1.815]]]
        },
        // The aim's own scatter by count: [along the miss's axis, across it] (PITCH.miss.axis; turn: degrees more for a type).
        spread: {
          FF: [[0.301, 0.328, 0.497, 0.213, 0.292, 0.431, 0.173, 0.137, 0.322, 0.05, 0.05, 0.088], [0.312, 0.37, 0.431, 0.289, 0.338, 0.405, 0.245, 0.291, 0.349, 0.171, 0.206, 0.236]],
          SI: [[0.355, 0.409, 0.541, 0.294, 0.369, 0.487, 0.242, 0.258, 0.392, 0.137, 0.162, 0.192], [0.211, 0.238, 0.339, 0.167, 0.214, 0.297, 0.137, 0.153, 0.23, 0.085, 0.105, 0.125]],
          FC: [[0.279, 0.311, 0.499, 0.174, 0.269, 0.426, 0.115, 0.05, 0.305, 0.05, 0.05, 0.05], [0.314, 0.365, 0.421, 0.294, 0.338, 0.398, 0.256, 0.295, 0.347, 0.193, 0.222, 0.249]],
          SL: [[0.285, 0.321, 0.536, 0.154, 0.273, 0.453, 0.05, 0.05, 0.315, 0.05, 0.05, 0.05], [0.184, 0.252, 0.317, 0.153, 0.217, 0.29, 0.077, 0.155, 0.229, 0.05, 0.05, 0.05]],
          ST: [[0.274, 0.347, 0.584, 0.096, 0.278, 0.495, 0.065, 0.098, 0.327, 0.065, 0.065, 0.065], [0.084, 0.123, 0.174, 0.077, 0.101, 0.15, 0.03, 0.08, 0.108, 0.03, 0.03, 0.03]],
          CU: [[0.252, 0.302, 0.567, 0.05, 0.234, 0.467, 0.05, 0.05, 0.291, 0.05, 0.05, 0.05], [0.182, 0.252, 0.319, 0.147, 0.217, 0.292, 0.063, 0.15, 0.229, 0.05, 0.05, 0.05]],
          CH: [[0.214, 0.258, 0.494, 0.05, 0.197, 0.405, 0.05, 0.05, 0.251, 0.05, 0.05, 0.05], [0.141, 0.219, 0.293, 0.091, 0.179, 0.264, 0.05, 0.1, 0.193, 0.05, 0.05, 0.05]],
          FS: [[0.253, 0.294, 0.536, 0.05, 0.238, 0.444, 0.05, 0.05, 0.287, 0.05, 0.05, 0.05], [0.148, 0.224, 0.297, 0.102, 0.185, 0.266, 0.05, 0.105, 0.199, 0.05, 0.05, 0.05]]
        },
        axis: 15, turn: { SI: -50.7, ST: -31.4 },
        // How much nearer the zone's middle a pitcher aims whose misses are wide, Command's part and the hidden part alike: the distance x (the
        // miss's size over the average's)^-room, on the first pitch, behind, even or 0-1, with two strikes, with three balls.
        room: [1.5, 1.4, 1.4, 1.3, 0.5],
        intent: 0.05,  // a nibbler (Zone Intent) aims farther out, an attacker nearer in: x e^(-intent x aim), not with three balls
        // His own places against the league's (hidden, from his id): SDs in feet, [side, height].
        own: {
          all: [0.053, 0.105], bat: [0.084, 0.018], type: [0.08, 0.15], side: [0.12, 0.085], // every pitch; every pitch to this side's batters; the type; the type to this side
          count: [[0.13, 0.12], [0.062, 0.03], [0.07, 0.03], [0.13, 0.16], [0.13, 0.13]], // the type in each of room's five count groups ...
          ahead: [[0.063, 0.115], [0.063, 0.115]], // ... with a part the even and two-strike groups share
          three: 0.7 // with three balls, the share left of the parts that aren't the count's
        }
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
      middleRest: 12,      // and doesn't start another inning (after 3 outs) within this many pitches of his Stamina's
      // R2.4 step 4e (Claude's defaults; state.md 519). A bullpen running low (no more arms left than innings after this one, at least
      // one): a reliever stays past his role's inning, to low.load x his Stamina's pitches or low.runs runs.
      low: { load: 1.35, runs: 5 },
      // The limit: nobody goes on past last.load x his Stamina's pitches (a reliever, nor past last.pitches) while an arm is left, a
      // tired one too once the bullpen is empty; a tired arm called in comes out at last.called x his.
      last: { load: 1.5, pitches: 90, called: 1 }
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
    PITCH: PITCH, releaseOf: releaseOf, MOVE: MOVE, shareOf: shareOf, stepZ: stepZ, ownSpeed: ownSpeed, gapOf: gapOf, speedSdOf: speedSdOf, moveModel: moveModel, moveType: moveType, moveClear: moveClear, moveOf: moveOf, moveHook: moveHook, spinW: spinW, spinExtra: spinExtra, moveOwn: moveOwn, moveExpect: moveExpect, airBreak: airBreak, effOf: effOf, effBreak: effBreak, scatterOf: scatterOf, TYPE: TYPE, SWING: SWING, TIMING: TIMING, PLATOON: PLATOON, RATE: RATE, CPU: CPU,
    inputs: inputs
  };
})(typeof globalThis !== 'undefined' ? globalThis : this);
