// Player generation (M2 step 2.1a task 2, Session 27). Logic file: no DOM. The owner's choices it follows are in
// DESIGN.md sections 5, 6 and 10 (ratings 1-99 (20-99 until R2.0b) with 50 an average big-leaguer, B3.ratings.AVG; ratings independent except Raw Power
// against Barrel (Contact's until R2.0b) and stuff against Command; stars mostly specialists with real holes;
// handedness; ages and a hidden potential; positions; arsenal sizes; names). Every number in GEN is Claude's default.
//
//   B3.players.context(seed)              a league's generation state: { seq, used, deal? } (the next id number, the
//                                         names in use, so no two players share a name, and the league's tag: dealOf)
//   B3.players.dealOf(seed)               the league's tag for its players' hidden draws, or undefined (B3.tune.RATE.deal)
//   B3.players.hitter(rng, ctx, opts)     one position player. opts (all optional): pos (his main position, from
//                                         LINEUP_POS; drawn if missing), tier ('regular' | 'bench' | 'reserve'), level
//                                         (points added to his hitting ratings' mean, half to defense and running;
//                                         default by tier), age
//   B3.players.pitcher(rng, ctx, opts)    one pitcher. opts: role ('SP', 'CL', 'SU', 'MR', 'LR'; default 'SP'), tier,
//                                         level (points added to Velocity, Command and his pitches' Mastery), age
//   B3.players.squad(rng, ctx, opts)      one organization's 40 players: { regulars (9, one per LINEUP_POS), bench (4),
//                                         starters (5), relievers (8: CL, SU, SU, MR x 4, LR; the short relievers' roles
//                                         by their overall, B3.overall, from Session 29), reserves (14: 7
//                                         hitters, 7 pitchers) }. opts.level shifts every player (step 2.1b's balance)
//   B3.players.gameCallingOf(p)           a catcher's Game Calling (R2.3k2a): a fixed draw from the player's id, not
//                                         the league's rng (B3.save.STEPS[2] gives old saves' catchers the same)
//   B3.players.GEN                        the numbers below (tools may change them for experiments)
// rng is a B3.rng generator; the same seed gives the same players.
//
// A player (the shape B3.game and B3.ratings take; DESIGN.md section 10 lists the ratings):
//   { id, name, first, last, country, age, bats, throws, pos,                     pos 'P' for a pitcher
//     cross?,                                  hitters: a position on the other side (infield or outfield) he can
//                                              also play, about 1 player in 20 (owner's choice, Session 6)
//     role, pitches, arsenal,                  pitchers: role, his pitch types, { type: { mastery, shape, gap? } }
//     ratings, tendencies, potential: { hidden, shown } }
// potential is in rating points: how far his ratings are headed from here, on average (above 0 for young players, 0 at
// 28-31, below 0 past 31). hidden is the truth that M6's growth function uses; shown is what people see, drawn from it
// once with an error that shrinks with age. Task 3 (the overall) shows it on the overall's scale.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const GEN = {
    // The test population's spread and links (tools/ratingstats.js, Sessions 8-19), so the league is what the ladders
    // were fitted on: AVG + sd x z for every rating (AVG 50 from R2.0a, the 50 anchor; it was 60, with every table 10 higher).
    sd: 12.2,
    // The hitters' trade-off links (Session 31, owner's choice: MLB-like trade-offs, so strikeout hitters also walk more and hit
    // for more power, and contact hitters hit for less; the pairs and sizes are Claude's defaults, sized on the generated
    // hitters against MLB's 2024-2026 seasons): correlations between the hitting ratings' draws. Pairs not named are 0.
    // Sized on 160 teams of generated hitters (tools/ratingstats.js --part=pop) against MLB's [brackets]: wOBA stars 6.3% / 1.3%
    // [5 / 1] (were 9.8% / 2.2%), wOBA's spread 1.21x MLB's (was 1.49x); K% with BB% +0.19 [+0.17], with ISO +0.25 [+0.32], with
    // wOBA -0.12 [-0.08]; zone contact with ISO -0.39 [-0.39], with exit speed -0.53 [-0.43]; chase with K% +0.09 [-0.03];
    // exit speed with BB% +0.29 [+0.32]. Raw Power against Contact goes from Session 10's -0.3 to -0.5 inside the set.
    // R2.0b: Contact's links are Barrel's, Recognition's Vision's (Timing, merged into Barrel, had none); R2.4 cuts them to MLB's
    // size (owner's choice, spec 6.5).
    // R2.2s (owner's choice, Dec 12: the Contact / Barrel split; plan check item 5): the links were Contact's, so they move from Barrel to
    // Contact; one new link, contact,barrel, is the draw's correlation between the two (Claude's default, sized so the hitters' r of zone
    // contact with squared-up, bat speed held, lands near MLB's 0.12; R2.4 fits the joint distribution). R2.2e (the architect's R2.2s
    // tails, Claude's default): -0.1, was 0.2, fitted on squared-up per fair ball (MLB's held r -0.16): one season each, link 0.2 / 0 /
    // -0.1 / -0.2 gave 0.20 / 0.06 / -0.04 / -0.02 (n about 340, +-0.05); the floor is Contact's share of the *when* error, which costs
    // exit speed (SWING.timeLoss). G-SQ's residual 0.38 -> 0.45 [0.51].
    hitLinks: { 'contact,rawPower': -0.5, 'contact,discipline': -0.35, 'contact,vision': -0.4, 'rawPower,discipline': 0.3, 'contact,barrel': -0.1 },
    stuffCommand: -0.2,  // Command against his stuff, his Velocity and grades together (owner's choice, Session 19; size Claude's)
    // His grades against his Velocity (Session 31, Claude's default under the owner's Session 19 rule, pitchers' traits linked as
    // MLB's go together): a soft-tosser sticks in the majors only with better pitches, which is why MLB's strikeouts rise
    // +0.99 per mph across pitchers but +1.69 for the same pitcher year to year (the engine's per-mph effect since Session 31).
    // Session 36 (step 2.1g item 4, G2, owner's choice: the lean eased so the league's whiff spreads by type stay MLB's with the
    // grades on the skill ladders): -0.15 (was -0.3). 120 teams: the width p5-p95 of whiff by type, slider 27.6 [MLB 27.5], curve
    // 23.8 [24.0], change-up 30.7 [28.3]; the starters' K% 13.6-29.9 [15.3-30.0], K% stars 6.4% [5]; at 0 the stars 8.5%, at -0.3
    // the slider 25.7 and K% 95th 28.8.
    veloGrades: -0.15, // Session 31: -0.3, sized on the generated starters (160 teams): K% 14.1-30.5 [MLB 15.3-30.0], K% stars 5.8% [5]
    // (aimLean 0.4 and commandLean 0.4, the Aim tendency's leans from Sessions 19 and 34, went with Aim in R2.0b.)
    // Low Discipline leans Aggressive (Session 33, step 2.1d item 7, owner's choice: chases that don't add strikeouts; the size is
    // Claude's default): the correlation between the hitter's Discipline draw and Aggressiveness draw (continuous from R2.0b; it was a
    // hidden normal cut at its quartiles, 1 : 2 : 1). MLB's
    // free swingers chase and also swing at strikes early, so chasing doesn't raise their strikeouts (chase with K% -0.03).
    // Built and left at 0 (stopped by the realism rule, docs/plan.md step 2.1d item 7): at 0.2 / 0.4 / 0.7 the generated hitters'
    // chase-K% link went 0.20 -> 0.16 / 0.16 / 0.10 [MLB -0.03], while their walks spread past MLB's (1.04x / 1.12x / 1.11x
    // without the sampling noise, was 0.97x) and at 0.7 the chase spread too (95th 41.2 [39.5]). That was with the buckets.
    // R2.2e (refit, Claude's default; G-AGG, MLB r 0.53 [0.45, 0.61]): one season each, 0 / 0.2 / 0.4 gave r 0.44 / 0.48 / 0.59,
    // with walks (width 0.91x / 0.94x / 0.99x), strikeouts (1.00x / 1.08x / 1.07x) and chase (0.91x / 0.96x / 1.03x) all inside
    // MLB's spread now that the tendency reads continuously; 0.3 aims at MLB's 0.53.
    aggLean: 0.3,
    // A pitch type's Mastery spread x this (Session 34, step 2.1e item 7, owner's choice: the league's curveballs reined in; the size
    // Claude's default): the curve's x 0.7, with MLB's mix (B3.tune.CPU.pitch.use): the league's curve whiff 21.9-57.7 -> 22.4-49.2
    // (5th-95th) [MLB 20.5-44.5], the median 35.9 -> 33.9 [32.8]; at x 0.55 the 95th was 47.6 (the rest is the season's noise
    // and the other ratings).
    masterySd: { CU: 0.7 }, // (was gradeSd until R2.1c)
    // A change-up's speed gap, mph: mean, sd, lowest, highest (Session 34, step 2.1e item 8; Claude's default from MLB: Savant
    // 2024-2026, 421 change-ups with 50+ PA ending on them, gap under the faster of his four-seam and sinker 8.1 +- 2.2 mph, not
    // moving with his fastball's speed). null: every change-up at its type's share of his fastball.
    chGap: [8.1, 2.2, 3, 15],
    shapeSd: 0.35,       // a pitch's shape: shapeSd x a normal, rounded to 0.1, within -1 to 1
    shapeOwn: 0.8,       // the share of each shape's variance that is the pitcher's own tilt, shared by his pitches
    // Position leans, in points from the average (Claude's defaults, Session 27). Raw Power: first basemen, designated hitters and
    // right fielders hit for more power, middle infielders and catchers for less (MLB 2024 ISO by position about .130 at
    // second base to .180 at DH). Speed is a raw sprint (ft/s), so it leans by position too (Savant: catchers about 26,
    // center fielders about 28.5 ft/s). Range, Hands and Arm are graded against his own position (B3.tune.POS), so they
    // don't lean. Each lineup's leans add to 0, and the spread around them is cut so a lineup's spread stays sd.
    posPower: { C: -3, '1B': 4, '2B': -4, '3B': 1, SS: -3, LF: 1, CF: -2, RF: 3, DH: 3 },
    posSpeed: { C: -10, '1B': -7, '2B': 4, '3B': -2, SS: 7, LF: 1, CF: 13, RF: 1, DH: -7 },
    dhDefense: -8,       // a designated hitter by trade is a poor fielder: Range, Hands and Arm this much lower
    // Aging already in the current ratings: Speed and Velocity lose this many points a year past `from` (sprint speed and
    // fastball speed fade from about 30); everyone gets back the league's average loss, so the mean stays AVG.
    fade: { from: 30, speed: 1, velocity: 1 },
    relieverVelocity: 5, // relievers throw harder (MLB's relievers about 1 mph above starters; 10 points are 1.5 mph)
    // Command by role (Session 65, Claude's default, the owner's ERA-gap list): starters throw more strikes than relievers, as MLB's
    // do (Baseball-Reference 2022-2026: starters walk 7.5-8.3% of batters, relievers 9.0-9.7%; a pitcher who can't throw strikes
    // doesn't last as a starter). Points added to his Command at birth by role (SP; every reliever role). Before, the league's
    // starters walked 8.9% and its relievers 9.0%.
    roleCommand: { SP: 7, RP: -4 },
    // ... and relievers have the better pitches (stuff over command; starters the reverse), so starters stay a little worse per
    // inning than relievers, as MLB's (ERA 0.13-0.28 higher, K% 21.6-22.1 against 22.4-23.6): points added to each pitch's grade
    // at birth by role (on each pitch's Mastery from R2.0b).
    roleGrades: { SP: -3, RP: 1 },
    // Stamina: starters as the test population; relievers about 25-40 pitches, a long man 45-55: [mean, sd, lowest, highest].
    // R2.0b: 10 lower (Claude's default; it kept its own scale, an average starter 60, through R2.0a), the starters' bounds the
    // scale's (were 20-99 on the old scale).
    stamina: { SP: [50, 12.2, 1, 99], LR: [18, 1.5, 15, 22], RP: [13.5, 1.5, 10, 18] },
    // Arsenals (R2.4 step 3; owner's choice, Dec 23, 2026: they follow MLB's; how is Claude's default). The size by role from MLB's shares
    // (size). Then one whole set of that many types is drawn from every set of that size with a four-seamer or a sinker in it, each
    // weighed by the product of its types' weights (by role and hand), its pairs' pulls (pairs, by role: the ones MLB keeps apart or
    // together) and its types' shape pulls (shape: a log weight an MLB SD of the pitcher's four-seam speed, arm angle, four-seam spin
    // and four-seam ride for the arm angle; only where MLB showed one on a season not fitted). Fitted on 30 leagues to MLB 2024-26's
    // owning at 3 % of pitches (tools/lib/audit/r24-03/fitdraw.py). fastOnly: a factor on the sets of four-seamers, sinkers and cutters
    // alone, so about 0.4 % of relievers throw nothing else (MLB 2024-26: 4 of 986; 2.3 % without it).
    arsenal: {
      fastOnly: 0.1,
      size: { SP: { 2: 0.1, 3: 5.4, 4: 29.7, 5: 37.7, 6: 22.7, 7: 4.4 }, RP: { 2: 9.0, 3: 28.9, 4: 37.0, 5: 20.1, 6: 4.8, 7: 0.2 } },
      types: {
        SP: { R: { FF: 5.01, SI: 0.482, FC: 0.717, SL: 4.18, ST: 0.174, CU: 0.786, CH: 1.76, FS: 0.573 },
          L: { FF: 3.64, SI: 0.306, FC: 0.593, SL: 3.12, ST: 0.092, CU: 0.568, CH: 12.7, FS: 0.734 } },
        RP: { R: { FF: 4.09, SI: 0.811, FC: 0.887, SL: 6.12, ST: 0.625, CU: 0.325, CH: 0.858, FS: 0.318 },
          L: { FF: 3.03, SI: 1.74, FC: 0.714, SL: 5.18, ST: 0.605, CU: 0.426, CH: 1.24, FS: 0.16 } } },
      pairs: { SP: { 'CH+FS': 0.0119, 'SL+ST': 0.272, 'FC+SL': 0.162, 'SI+ST': 2.9, 'FC+ST': 2.08 }, RP: { 'CH+FS': 0.0337, 'SL+ST': 0.137, 'FC+SL': 0.185, 'SI+ST': 2.64, 'FC+ST': 1.47 } },
      shape: { at: [94.1, 38.1, 2280], sd: [2.46, 13.1, 146, 1.66], ride: [9.417, 0.154], SI: [0.01, -1.26, 0.03, -0.97], SL: [0.33, 0.04, 0.16, -0.15], ST: [0.02, -0.65, 0.41, -0.23], FS: [0.28, 0.14, -0.28, 0.15] }
    },
    // Handedness (owner's choice, Session 3; the shares Claude's, about MLB's): batters 58% right, 32% left, 10% switch;
    // pitchers 72% right. Catchers and infielders but first basemen throw right; a left-handed batter throws left 60%.
    bats: { R: 58, L: 32, S: 10 },
    throwsL: { R: 0.03, L: 0.6, S: 0.15 },
    pitcherL: 0.28,
    // Ages (owner's choice, Session 25: about 21-40, a realistic mix). Weights for 21, 22, ... 40: big-leaguers as MLB's
    // (median 28), reserves younger (median 25: prospects on the 40-man roster).
    ages: {
      major: [1, 2.5, 5, 7.5, 9.5, 10.5, 10.5, 10, 9, 8, 7, 5.5, 4.5, 3.5, 2.5, 1.5, 1, 0.6, 0.3, 0.2],
      reserve: [5, 10, 14, 15, 13, 11, 9, 7, 5, 4, 3, 2, 1, 0.6, 0.4, 0, 0, 0, 0, 0]
    },
    // Potential (owner's choice, Session 25: a hidden potential, the shown one drawn from it): points still to gain by his
    // peak, about 1.6 a year under 27 (a 21-year-old about +10, give or take 5), none at 28-31, about 1.2 a year lost past 31.
    potential: { peak: 27, perYear: 1.6, sd: [2, 0.6], decline: 31, fall: 1.2, seen: [3, 2, 1] },
    // Tiers (Claude's defaults; step 2.1b may change them): bench players and reserves are weaker.
    level: { regular: 0, bench: -4, reserve: -7 },
    // Infield and outfield both (owner's choice, Session 6: about 1 in 20, mostly bench utility men).
    // Catchers and designated hitters never cross, so the eligible bench men cross more: about 5% of all hitters.
    cross: { regular: 0.01, bench: 0.22, reserve: 0.05 },
    // The new stored keys drawn on their own (R2.0b; placeholders until R2.4 fits the joint distributions, Claude's default):
    // independent draws at AVG + sd x a normal, the pitchers' Spin and Extension (they have hooks since R2.1; only their draw is
    // still independent here), and the tendencies (hitters' Aggressiveness and Swing Path, pitchers' Arm Slot and Zone Intent, all
    // 1-99, 50 the middle). R2.3k3 (owner's choice, Dec 18; state.md 274): Craftiness is scratched; its draw stays as a discard
    // (in pitcher(), below), so every league's rng sequence, and so every player and game, is exactly as before.
    inert: ['spin', 'extension'],
    pitcherTend: ['armSlot', 'zoneIntent']
  };

  const HIT = B3.ratings.HIT; // R2.2s (plan check item 3): the one hitting list
  const INFIELD = ['1B', '2B', '3B', 'SS'], RIGHT_ONLY = ['C', '2B', '3B', 'SS'];

  function fail(msg) { throw new Error('B3.players: ' + msg); }
  function clip(x) { return Math.round(Math.max(B3.ratings.MIN, Math.min(B3.ratings.MAX, x))); }
  function avg() { return B3.ratings.AVG; }
  function pickW(rng, table) {
    const keys = Object.keys(table);
    return keys[rng.weighted(keys.map((k) => table[k]))];
  }
  function mean(obj) { const v = Object.values(obj); return v.reduce((a, b) => a + b, 0) / v.length; }
  function varOf(obj) { const m = mean(obj), v = Object.values(obj); return v.reduce((a, b) => a + (b - m) * (b - m), 0) / v.length; }
  // The spread left once a lean takes its share, so the whole stays sd.
  function within(lean) { return Math.sqrt(Math.max(0, GEN.sd * GEN.sd - varOf(lean))); }

  // deal (step 7b2p2, B3.tune.RATE.deal): the league's own tag, put on every player made with this context, so the hidden draws made from an
  // id (B3.ratings.drawId) are the league's own. Seven letters or so, from the seed; undefined with the lever off or no seed. No rng is read.
  function dealOf(seed) { return B3.tune.RATE.deal && seed !== undefined ? B3.names.hash('deal:' + seed) : undefined; }
  function context(seed) {
    const ctx = { seq: 0, used: {} }, deal = dealOf(seed);
    if (deal !== undefined) ctx.deal = deal;
    return ctx;
  }

  function ageOf(rng, tier, given) {
    if (given !== undefined) {
      if (!(given >= 18 && given <= 45)) fail('age must be 18 to 45, not ' + given);
      return Math.round(given);
    }
    return 21 + rng.weighted(GEN.ages[tier === 'reserve' ? 'reserve' : 'major']);
  }

  // The league's average fade, given back to everyone (so the mean stays AVG).
  function fadeOf(age) { return Math.max(0, age - GEN.fade.from); }
  function meanFade() {
    const w = GEN.ages.major;
    let t = 0, n = 0;
    w.forEach((x, i) => { t += x * fadeOf(21 + i); n += x; });
    return t / n;
  }

  function potentialOf(rng, age) {
    const P = GEN.potential;
    let hidden;
    if (age < P.peak) hidden = Math.max(0, rng.normal(P.perYear * (P.peak - age), P.sd[0] + P.sd[1] * (P.peak - age)));
    else if (age <= P.decline) hidden = 0;
    else hidden = -P.fall * (age - P.decline);
    const seenSd = age <= 24 ? P.seen[0] : age < 28 ? P.seen[1] : P.seen[2];
    return { hidden: Math.round(hidden * 10) / 10, shown: Math.round(hidden + rng.normal(0, seenSd)) };
  }

  function identity(rng, ctx) {
    if (!ctx || typeof ctx.seq !== 'number' || !ctx.used) fail('ctx must come from B3.players.context()');
    const n = B3.names.pick(rng, ctx.used);
    ctx.seq++;
    const p = { id: 'p' + ctx.seq, name: n.first + ' ' + n.last, first: n.first, last: n.last, country: n.country };
    if (ctx.deal !== undefined) p.deal = ctx.deal;
    return p;
  }

  function levelOf(opts) {
    const tier = opts.tier || 'regular';
    if (!Object.prototype.hasOwnProperty.call(GEN.level, tier)) fail('tier must be regular, bench or reserve, not ' + tier);
    return { tier: tier, level: (opts.level !== undefined ? opts.level : 0) + GEN.level[tier] };
  }

  // A continuous tendency (R2.0b): AVG + sd x z, on the scale (B3.ratings.bucket reads today's three buckets from it).
  function tend(z) { return clip(avg() + GEN.sd * z); }
  // Aggressiveness (Session 33; continuous from R2.0b): leans on the hitter's Discipline draw by -aggLean (0: independent).
  function aggOf(rng, zd) {
    const a = GEN.aggLean;
    return tend(-a * zd + Math.sqrt(1 - a * a) * rng.normal(0, 1));
  }

  // The Cholesky factor of the hitting ratings' correlations (GEN.hitLinks, in HIT's order), kept until the links change.
  let hitKey = null, hitL = null;
  function hitFactor() {
    const key = JSON.stringify(GEN.hitLinks);
    if (key === hitKey) return hitL;
    const n = HIT.length, C = HIT.map((a, i) => HIT.map((b, j) => (i === j ? 1 : 0)));
    for (const pr in GEN.hitLinks) {
      const [a, b] = pr.split(','), i = HIT.indexOf(a), j = HIT.indexOf(b);
      if (i < 0 || j < 0 || i === j) fail('bad hitLinks pair ' + pr);
      C[i][j] = C[j][i] = GEN.hitLinks[pr];
    }
    const L = HIT.map(() => new Array(n).fill(0));
    for (let i = 0; i < n; i++) {
      for (let j = 0; j <= i; j++) {
        let s = C[i][j];
        for (let k = 0; k < j; k++) s -= L[i][k] * L[j][k];
        if (i === j) { if (s <= 1e-9) fail('hitLinks is not a valid set of correlations'); L[i][j] = Math.sqrt(s); }
        else L[i][j] = s / L[j][j];
      }
    }
    hitKey = key; hitL = L;
    return L;
  }

  function hitter(rng, ctx, opts) {
    opts = opts || {};
    const { tier, level } = levelOf(opts);
    const pos = opts.pos || B3.data.LINEUP_POS[rng.int(8)]; // a drawn position is a fielding one
    if (B3.data.LINEUP_POS.indexOf(pos) < 0) fail('bad position ' + pos);
    const p = identity(rng, ctx);
    p.age = ageOf(rng, tier, opts.age);
    p.pos = pos;
    const bats = pickW(rng, GEN.bats);
    p.bats = bats;
    p.throws = RIGHT_ONLY.indexOf(pos) >= 0 ? 'R' : (rng.next() < GEN.throwsL[bats] ? 'L' : 'R');
    // Hitting: independent normals, Raw Power against Contact, Raw Power's position lean.
    const z0 = HIT.map(() => rng.normal(0, 1)), Lh = hitFactor(), z = {};
    HIT.forEach((k, i) => { let x = 0; for (let j = 0; j <= i; j++) x += Lh[i][j] * z0[j]; z[k] = x; });
    const r = {};
    const A = avg();
    for (const k of HIT) r[k] = A + level + GEN.sd * z[k];
    r.rawPower = A + level + GEN.posPower[pos] + within(GEN.posPower) * z.rawPower;
    // Defense and running: graded against his position, so they don't lean (but a designated hitter fields poorly); Speed
    // leans by position and fades with age.
    const half = level / 2, dh = pos === 'DH' ? GEN.dhDefense : 0;
    r.range = A + half + dh + GEN.sd * rng.normal(0, 1);
    r.hands = A + half + dh + GEN.sd * rng.normal(0, 1);
    r.arm = A + half + dh + GEN.sd * rng.normal(0, 1);
    if (pos === 'C') r.framing = A + half + GEN.sd * rng.normal(0, 1);
    if (pos === 'C') r.gameCalling = gameCallingOf(p);
    r.speed = A + half + GEN.posSpeed[pos] + GEN.fade.speed * (meanFade() - fadeOf(p.age)) + within(GEN.posSpeed) * rng.normal(0, 1);
    r.baserunning = A + half + GEN.sd * rng.normal(0, 1);
    p.ratings = {};
    for (const k in r) p.ratings[k] = clip(r[k]);
    p.tendencies = { aggressiveness: aggOf(rng, z.discipline), swingPath: tend(rng.normal(0, 1)) };
    // Infield and outfield both: an infielder can also play left field (center for a middle infielder), an outfielder
    // second or third base.
    if (pos !== 'C' && pos !== 'DH' && rng.next() < GEN.cross[tier]) {
      p.cross = INFIELD.indexOf(pos) >= 0 ? (pos === 'SS' || pos === '2B' ? 'CF' : 'LF') : (rng.next() < 0.5 ? '2B' : '3B');
      if (p.cross === '2B' || p.cross === '3B') p.throws = 'R';
    }
    p.potential = potentialOf(rng, p.age);
    return p;
  }

  const TYPES = ['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'];
  const SETS = {}; // size -> every set of so many types with a four-seamer or a sinker in it
  for (let m = 1; m < 256; m++) if (m & 3) { const l = TYPES.filter((t, i) => m >> i & 1); (SETS[l.length] = SETS[l.length] || []).push(l); }

  // The pitcher's shape in MLB SDs, as GEN.arsenal.shape reads it: [speed, arm angle, spin, ride for the arm angle], the four-seamer's
  // whether or not it is thrown.
  function shapeOf(p, mastery) {
    const S = GEN.arsenal.shape, q = { id: p.id, throws: p.throws, ratings: p.ratings, tendencies: p.tendencies, pitches: ['FF'], arsenal: { FF: { mastery: mastery, shape: 0 } } };
    if (p.deal !== undefined) q.deal = p.deal;
    const pit = B3.ratings.hooks(q).pit, v = pit.velo * B3.data.PITCH.FF.v;
    const b = B3.pitch.breakOf({ park: null }, { p: { pit: pit } }, 'FF', v, pit.q.FF, 0, pit.resid.FF);
    return [(v - S.at[0]) / S.sd[0], (pit.armAngle - S.at[1]) / S.sd[1], (b.rpm - S.at[2]) / S.sd[2], (b.ivb - S.ride[0] - S.ride[1] * pit.armAngle) / S.sd[3]];
  }

  // A pitcher's pitch types (GEN.arsenal), fastballs first. x: shapeOf's.
  function arsenalOf(rng, role, throws, x) {
    const A = GEN.arsenal, kind = role === 'SP' ? 'SP' : 'RP', W = A.types[kind][throws], P = A.pairs[kind], w = {};
    const sets = SETS[pickW(rng, A.size[kind])];
    for (const t of TYPES) w[t] = W[t] * (A.shape[t] ? Math.exp(A.shape[t].reduce((s, c, i) => s + c * x[i], 0)) : 1);
    return sets[rng.weighted(sets.map((l) => {
      let v = l.every((t) => t === 'FF' || t === 'SI' || t === 'FC') ? A.fastOnly : 1;
      for (const t of l) v *= w[t];
      for (const k in P) if (l.indexOf(k.slice(0, 2)) >= 0 && l.indexOf(k.slice(3)) >= 0) v *= P[k];
      return v;
    }))].slice();
  }

  function pitcher(rng, ctx, opts) {
    opts = opts || {};
    const { tier, level } = levelOf(opts);
    const role = opts.role || 'SP';
    if (['SP', 'CL', 'SU', 'MR', 'LR'].indexOf(role) < 0) fail('bad role ' + role);
    const p = identity(rng, ctx), rp = role !== 'SP', A = avg();
    p.age = ageOf(rng, tier, opts.age);
    p.pos = 'P';
    p.role = role;
    p.throws = rng.next() < GEN.pitcherL ? 'L' : 'R';
    p.bats = rng.next() < 0.85 ? p.throws : (p.throws === 'L' ? 'R' : 'L');
    // Velocity, Command and a Mastery for every type, owned or not (so the draws taken never hang on the arsenal): independent normals,
    // Mastery leaning on Velocity (veloGrades). (Deception, drawn here until R2.0b, is retired.)
    const z = { velocity: rng.normal(0, 1), command: rng.normal(0, 1) }, vg = GEN.veloGrades, shapeZ = {};
    for (const t of TYPES) z['g:' + t] = vg * z.velocity + Math.sqrt(1 - vg * vg) * rng.normal(0, 1);
    const gOff = GEN.roleGrades ? GEN.roleGrades[rp ? 'RP' : 'SP'] : 0;
    const masteryAt = (t) => clip(A + level + gOff + GEN.sd * (GEN.masterySd[t] || 1) * z['g:' + t]);
    p.ratings = { velocity: clip(A + level + (rp ? GEN.relieverVelocity : 0) + GEN.fade.velocity * (meanFade() - fadeOf(p.age)) + GEN.sd * z.velocity), command: A }; // Command waits for the arsenal, below
    const st = GEN.stamina[role === 'SP' ? 'SP' : role === 'LR' ? 'LR' : 'RP'];
    p.ratings.stamina = Math.round(Math.max(st[2], Math.min(st[3], rng.normal(st[0], st[1]))));
    // Shapes: the pitcher's own tilt shared by all the pitches, plus each pitch's own.
    const own = rng.normal(0, 1);
    for (const t of TYPES) shapeZ[t] = rng.normal(0, 1);
    const shapeAt = (n) => Math.round(Math.max(-1, Math.min(1, GEN.shapeSd * (Math.sqrt(GEN.shapeOwn) * own + Math.sqrt(1 - GEN.shapeOwn) * n))) * 10) / 10;
    p.potential = potentialOf(rng, p.age);
    // The change-up's speed gap under the fastball, mph (Session 34, step 2.1e item 8, owner's choice: a change-up works better the
    // slower it is than the fastball).
    const gap = GEN.chGap ? Math.round(Math.max(GEN.chGap[2], Math.min(GEN.chGap[3], rng.normal(GEN.chGap[0], GEN.chGap[1]))) * 10) / 10 : 0;
    // The keys drawn on their own (R2.0b): Spin, Extension; Arm Slot and Zone Intent (hidden).
    for (const k of GEN.inert) p.ratings[k] = tend(rng.normal(0, 1));
    p.tendencies = {};
    for (const k of GEN.pitcherTend) p.tendencies[k] = tend(rng.normal(0, 1));
    p.pitches = arsenalOf(rng, role, p.throws, shapeOf(p, masteryAt('FF')));
    // The stuff as one standard normal: the sum's spread allows for the grades leaning against Velocity (veloGrades). Command leans against it.
    const m = p.pitches.length;
    const zs = (z.velocity + p.pitches.reduce((t, k) => t + z['g:' + k], 0)) / Math.sqrt(1 + m + 2 * m * vg + m * (m - 1) * vg * vg);
    const cOff = GEN.roleCommand ? GEN.roleCommand[rp ? 'RP' : 'SP'] : 0;
    p.ratings.command = clip(A + level + cOff + GEN.sd * (GEN.stuffCommand * zs + Math.sqrt(1 - GEN.stuffCommand * GEN.stuffCommand) * z.command));
    p.arsenal = {};
    for (const t of p.pitches) p.arsenal[t] = { mastery: masteryAt(t), shape: shapeAt(shapeZ[t]) };
    if (p.arsenal.CH && GEN.chGap) p.arsenal.CH.gap = gap;
    return p;
  }

  // Game Calling (R2.3k2a; owner's choice, Dec 18: a catcher's own shown rating, inert until R2.3k2). Drawn from the player's id
  // (B3.ratings.idZ), not the league's rng, so league generation and every game stay exactly as before, and an old save's
  // catchers get the same value a new league would give them (B3.save.STEPS[2]). Its spread is Framing's (GEN.sd), with no
  // tier lean: an old save doesn't keep a player's tier, so new and old draw alike (Claude's defaults).
  function gameCallingOf(p) { return clip(avg() + GEN.sd * B3.ratings.idZ(p, 'gameCalling')); }

  const BENCH = ['C', 'SS', '2B', 'CF'];
  const RESERVE_POS = ['C', 'SS', '2B', '3B', '1B', 'CF', 'RF'];
  const PEN = ['CL', 'SU', 'SU', 'MR', 'MR', 'MR', 'MR', 'LR'];
  const RESERVE_ROLES = ['SP', 'SP', 'SP', 'MR', 'MR', 'MR', 'LR'];

  function squad(rng, ctx, opts) {
    const level = (opts && opts.level) || 0;
    const out = { regulars: [], bench: [], starters: [], relievers: [], reserves: [] };
    for (const pos of B3.data.LINEUP_POS) out.regulars.push(hitter(rng, ctx, { pos: pos, level: level }));
    for (const pos of BENCH) out.bench.push(hitter(rng, ctx, { pos: pos, tier: 'bench', level: level }));
    for (let i = 0; i < 5; i++) out.starters.push(pitcher(rng, ctx, { role: 'SP', level: level }));
    for (const role of PEN) out.relievers.push(pitcher(rng, ctx, { role: role, level: level }));
    // Session 29 (the overall, task 3): the short relievers' roles go by quality, the best overall the closer, the next two
    // the setup men (the roles don't change how a reliever is drawn, so the draws are as before).
    if (B3.overall && B3.overall.WORTH && B3.overall.BASE) {
      const pen = out.relievers.slice(0, PEN.length - 1).map((p, i) => ({ p: p, o: B3.overall.of(p), i: i }));
      pen.sort((a, b) => b.o - a.o || a.i - b.i);
      pen.forEach((x, i) => { x.p.role = PEN[i]; out.relievers[i] = x.p; });
    }
    for (const pos of RESERVE_POS) out.reserves.push(hitter(rng, ctx, { pos: pos, tier: 'reserve', level: level }));
    for (const role of RESERVE_ROLES) out.reserves.push(pitcher(rng, ctx, { role: role, tier: 'reserve', level: level }));
    return out;
  }

  B3.players = { GEN: GEN, shapeOf: shapeOf, context: context, hitter: hitter, pitcher: pitcher, squad: squad, gameCallingOf: gameCallingOf, dealOf: dealOf };
})(typeof globalThis !== 'undefined' ? globalThis : this);
