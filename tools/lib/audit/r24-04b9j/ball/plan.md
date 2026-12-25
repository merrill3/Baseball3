# The swing and the ball, packet 2 (the ball): method and predictions, written before any count or season of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b9j-swing-ball.md`, packet 2. Known to me when I wrote this: 490 to 495c, the tools and their stored outputs, `js/core/pitch.js`, and three numbers in `DESIGN.md` (line 569: the same MLB pitcher a mph faster, 335 pairs of seasons: strikeouts +1.69 points, exit speed -0.16 mph, ERA -0.21 with an error of 0.08). One trial run of 200 games, only to time the tool. No count of MLB's pitches, no season.*

## 1. What the ratings are worth, and why it moved
**Units.** Ten points from 50 to 60: Velocity 1.5 mph of fastball, Raw Power 1.72 mph of bat speed (`RATE.steps`). Every price is given a mph.

**Taking the change apart** (`worth12.js`: 1,500 paired games a seed, seeds 11 to 14, so 6,000 an arm, as 495's). The groups:

| | Levers |
|---|---|
| **P** path | `meet` |
| **E** edges and the swing's other numbers | `missAt`, `reach`, `chase`, scatter by strikes, `fairShare` |
| **C** | `contactAll` |
| **D** depth | `depthLoss` off, `depthBat`, `offInches`, `collision` |
| **L** launch | `lift`, `heightLA`, `depthLA`, `attack` |

- **Put in one at a time on today, and taken out one at a time from `j4`.** If the two agree, that part is the cause. If they don't, parts work together and I say so. P and E were fitted together, so one without the other is a warped engine; I also run P and E together.
- **Read by its parts,** not only by runs: strikeouts, walks, homers, hits on balls in play, exit speed. Runs from linear weights (`LW`, less noisy) beside runs scored. **A part is named the cause only if its share is over two errors.**

**MLB's price** (cache v2, 2024 to 2026, regular season), run value from `delta_run_exp`, put in runs a team-game.
- **Velocity, between pitchers:** a pitcher-season's run value on his own mean four-seam (or sinker) speed; held: rise and side movement, extension, arm height, place, role. **Within:** the same pitcher, a year apart, the change on the change. Weighted by pitches; errors over pitchers.
- **Raw Power, between hitters:** a hitter-season's run value a plate appearance on his mean bat speed (competitive swings); the same with misses a swing held. **Within:** a year apart. Also on the best tenth of exit speed.
- **Ours on the same measure:** the same regressions on stored replays of today and `j4`, beside the paired games' price a mph. The paired games are the true price of a rating; the regression shows what a leaderboard would show.
- **Steady enough to use** means: the between and the within estimate agree within two errors, the price's error is under a third of it, and 2024-25 and 2025-26 give the same sign. Otherwise the architect's fallback holds.

## 2. The swing's small refit
`fitj.py` from `j4`'s swings (116 to 119 replayed for their recordings; not counted as seasons), `chase` up to 2.0 for sinkers and 3.4 for cutters, misses by strikes held so that strikeouts come out at 22.2 or more on today's 22.23.

## 3. The ball, by arithmetic
Ball by ball on `j4`'s recorded balls, all random parts kept; the arithmetic must rebuild every recorded exit speed and launch angle before it is used. In the brief's order: launch in shares of the core; early swings (flies later and less, front grounders more); `lift`, `heightLA`, `depthLA`; depth and inches; the level. New levers only in the copy, off until set, and then the copy plays as before to the last value.

## 4. Seasons
At most 24 and four settings, on 104 to 127 and 329 to 352; the last at least 8. Judged as a difference from today on the same seeds where today's stored season exists.

## Predictions
| | Odds |
|---|---|
| Velocity's loss is mostly the swing's (P and E), not the ball's | 70 % |
| Of the two, the path more than the edges | 60 % |
| `contactAll` moves neither by more than 0.03 | 85 % |
| Raw Power's gain is mostly fewer strikeouts for a fast bat (the swing), not more homers | 45 % |
| The depth change alone adds 0.05 or more to Raw Power | 50 % |
| MLB's price for Velocity is steady enough by my test | 55 % |
| It is nearer to today's (-0.21 runs a mph) than to `j4`'s (-0.11) | 75 % |
| MLB's price for bat speed is steady enough by my test | 40 % |
| It is nearer to `j4`'s (+0.24 a mph) than to today's (+0.12) | 45 % |
| Launch in shares brings curves' and sweepers' pop-ups inside the line in play | 70 % |
| Sinkers end inside 0.35 of run value | 50 % |
| Homers by type: the average gap at 0.45 or less in play | 40 % |
| One point meets every gate of the rule in play, the worth of the ratings too | 25 % |

## 5. The first setting, `k1` (written before it is played)
**Ruled by the architect (Dec 25):** `SWING.veloSd` freed, Velocity's ten points -0.24 to -0.35 runs, aim -0.29, its strikeouts not past today's +2.6; Raw Power's limit +0.29 to +0.42 for ten points, from MLB.
**The point:** the swing refitted on `j4`'s swings (cutters' `chase` 2.5, sinkers' 2.0; misses +0.10 points, with two strikes +0.19); `veloSd` 3.6; the ball fitted on `j4`'s balls with every lever at once, after the brief's order had been tried step by step on one season.
**Expected** (arithmetic, on the scale of today's 24 seasons): homers 1.11; BABIP .294; runs 4.48; strikeouts 22.35; 110+ mph 2.5 %; exit speed gap 1.0; run value 0.14 on average, sinkers +0.37 (over the line), curves -0.29; pop-ups inside; splitters' homers 1.4 under MLB (outside).
**Odds:** strikeouts inside 22.2 to 22.8 by the difference 75 %; homers inside 1.10 to 1.18 55 %; sinkers inside 0.35 40 %; every gate 15 %.

## 6. The second setting, `k2` (written before it is played)
**What `k1` showed (104 to 107):** early flies are mended (homers by type 0.26 off MLB on average, splitters 1.4 under). Launch came out 1 to 1.5 degrees higher than MLB for six types, BABIP .0039 over today's, sinkers +0.39 of run value, two foul lines of balls off the plate missed. Ten points of Velocity were worth only -0.16 runs though their strikeouts were already at +2.6.
**Why Velocity was short:** by paired games the new ball mends it with the same `veloSd` (-0.27, strikeouts +2.6), and `veloSd` 4.4 adds nothing, so 3.6 stays. Hypothesis, not measured: a pop-up lost too much exit speed, and a faster pitch is popped up more.
**The point:** the swing refitted on `k1`'s swings, then 1 % more spread by hand for strikeouts. The ball refitted on `k1`'s balls with one more existing number free, `SWING.offUnder` (the exit speed lost when the bat is under the ball: 1 today, 0.61 now), as `k1`'s balls at 45 degrees and higher left 3 to 5 mph softer than MLB's. Three numbers came out at zero and are dropped: `depthBat.per`, the inches' share, and what an early swing costs.
**Expected** (as a difference from today, on today's 24-season scale): homers 1.133; BABIP .2937; runs 4.46; strikeouts 22.45; 110+ mph 2.0 %; exit speed gap 1.0; run value 0.16 on average, sinkers +0.35 (at the line), curves -0.25; splitters' homers 1.0 under MLB (at the line); launch inside for every type. Velocity -0.27, Raw Power +0.41.
**Odds:** strikeouts inside 75 %; homers inside 1.10 to 1.18 80 %; BABIP inside .289 to .295 70 %; sinkers inside 0.35 50 %; launch by type all inside 70 %; every gate 25 %.

## 7. The third setting, `k3` (written before it is played)
**What `k2` showed (108 to 111, 4 seasons):** 17 lines of 490 missed. Homers by type 0.22 off on average and every type inside; launch inside but for splitters (8.9, limit 7.7); sinkers' run value at the line (+0.352). A little too many misses with two strikes (1.08, limit 0.91) and by sinkers, cutters, sweepers and splitters; curves' fouls in the zone. Homers -0.057 from today (1.095 on the 24-season scale: just under 1.10). A mph of fastball -0.143 between pitchers (MLB -0.138).
**Worth of `k2` in paired games:** Velocity -0.22, Raw Power +0.43: each just outside.
**Why, and the two existing numbers I use for it (my defaults, for the architect to keep or change):**
1. `SWING.lateLoss` 0.5, 0 today. It was 0.47 until the depth table (`depthLoss`) took over the cost of being late; the new ball has no such table, so a late swing cost nothing extra. Paired, with 2: Velocity -0.28.
2. `SWING.speedCost` 0.042, 0.035 today. Raw Power's extra worth was missing strikeouts: +0.62 points a mph in `k2`, today +0.96, MLB +1.12 (homers and other hits already as MLB's or over). Paired: Raw Power +0.33, strikeouts +1.46 for ten points.
`veloSd` 3.4 for 3.6, as Velocity's strikeouts came out at +2.73 with 3.6 (today's +2.59, tool's error 0.05). Tried and not taken: `TIMING.latePerMph` 8 gives a faster pitcher MLB's homers (-0.057 a mph; MLB -0.056) but puts Velocity's strikeouts at +3.1.
**The point:** a third of the way from `k2`'s swing to its refit (the whole way took misses by place to 3.1, limit 3), four types' reach by hand; the ball refitted on `k2`'s balls with `lateLoss` 0.5. `depthBat` and `offInches` are out.
**Expected** (difference from today, 24-season scale): homers 1.135; BABIP .2925; runs 4.47; strikeouts 22.33; 110+ mph 2.25 %; run value 0.14 on average, sinkers +0.31, curves -0.10; launch by type inside; splitters' homers 0.4 under. Velocity -0.28, Raw Power +0.33.
**Odds:** strikeouts inside 22.2 to 22.8 80 %; homers inside 1.10 to 1.18 90 %; BABIP inside 80 %; sinkers inside 0.35 70 %; launch all inside 75 %; every gate on four seasons 25 %.

## 8. The fourth and last setting, `k4` (written before it is played)
**What `k3` showed (112 to 115, 4 seasons):** 10 lines of 490 missed, each by a little: sinkers' run value 0.39; sinkers in the zone put in play too little; sinkers' misses off the zone at the line (1.42); curves in the zone fouled too little; misses with two strikes 0.94 (0.93); balls in play by strikes 64 % of today's gap (50); whiffs of cutters, sweepers and changeups 0.2 to 0.3 over; cutters' ground balls 0.06 over. Homers -0.021 from today, BABIP +.0014, runs +0.05, strikeouts +0.14.
**Sinkers' run value taken apart (`sinker.py`):** they are put in play 2.0 fewer times in 100 pitches than MLB's (beside the other types) and fouled off 0.9 more. Lift is not the way: by arithmetic, higher sinkers are worth more to the pitcher, not less (more pop-ups). So sinkers get their own number in `SWING.fairShare` (it has a place for every type; my fit had tied five types together), and curves theirs.
**Worth of `k3`:** Velocity -0.28 (linear weights -0.23), Raw Power +0.40 (+0.43), Barrel +0.12, Contact +0.25. All inside, two near an edge, so a little more of the same: `lateLoss` 0.6, `speedCost` 0.046, `veloSd` 3.6.
**The point:** `k3` moved by hand: sinkers 5 % more fair, curves 1 % less, five types' reach by 0.3 to 0.9 % (fewer misses), `off` 0.171; lifts up 0.2 to 1 degree for four-seamers, sinkers, cutters, sweepers and splitters.
**Expected** (difference from today, 24-season scale): homers 1.14; BABIP .2925; runs 4.49; strikeouts 22.25; run value 0.15 on average, sinkers 0.34, sweepers and curves -0.28; splitters' homers 0.8 under. Velocity -0.29, Raw Power +0.36.
**Odds:** strikeouts 22.2 or more by the difference 60 %; homers inside 95 %; BABIP inside 85 %; sinkers inside 0.35 60 %; launch all inside 80 %; two-strike misses inside 75 %; every line of the rule on the seasons played 25 %.
**Seasons:** 116 to 127, twelve; the total is then 24.
