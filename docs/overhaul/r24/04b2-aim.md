# Step 4b2: aim by pitch type, the reach check

*Measure only, ships nothing. Opus medium, a cloud session; branch `claude/r24-04b2-aim`; reports `state.md` **478** (the targets, MLB only) and **479** (the reach check). Two halves with a stop between: the second waits for step 4b (477) in the work branch. Written Dec 24, 2026, before any season of it was played.*

**The question.** Can pitches end up where MLB's do, by type and side, without losing the zone % behind in the count?

## What is known
- **Four builds tried this in R2.3** (k4c to k4f: 301, 310, 315, 326) and were closed (329). The wall: zone % behind in the count stopped at 51.7 to 54.3, MLB 57.28.
- **Why, *measured* (358, 364):** they also put in MLB's spreads and links. 94 % of the behind targets were in the zone and only 54 % landed there (the engine as shipped: 76 %). The scatter lost the strikes, not the places.
- **Today's miss (459, seeds 104 to 109, before steps 3 and 4):** place 2.50 in, height 2.84 in, chase and waste 2.44 points. The side comes from the batter alone; four-seamers and sinkers are aimed 3.4 to 4.8 in low.
- **What is different here:** today's scatter is not touched. Only *where* a pitcher aims changes. *Hypothesis:* that gives most of the gain and keeps the strikes.

## What may move (nothing else)
1. Where a pitch is aimed, by type x batter's side x count group: which side of the plate, high or low, and how far off when out of the zone.
2. `CPU.pitch.zone` (12) and `zoneType` (8), refitted to the same MLB zone %.
3. `TYPE.*.reach` (8), each type's whiff level: a changeup that is really thrown low misses more bats, and the level was fitted on the wrong place.

**Not allowed:** scatter (`commandSd`, `spotSd`), links between spots, hitters' or umpires' settings, any target moved to where a point lands.

## A pass: one point, all of these at once
| | Target | Limit |
|---|---|---|
| 1 | Place, mean miss over the 80 cells (459's reading) | 1.0 in |
| 2 | Height, the same, as a share of each side's own zone | 1.0 in |
| 3 | Chase and waste share, the same | 2.0 points |
| 4 | Zone % by count | step 4b's gates, unchanged |
| 5 | Zone % behind, by type (four-seamers, sinkers, cutters, sliders at least) | set in 478 from MLB's season spread and the engine's noise |
| 6 | Runs, HR, BABIP, walks, K %, whiffs by type, use, the spreads and every other season line of step 4b's rule | unchanged |
| 7 | The by-pitch card's ground balls by type (478a) | each type no farther from MLB than today's plus target 5's kind of allowance (at least 1.0 point); the mean by use no farther than today's |
| 8 | No cell gets worse (478a) | no cell with 0.1 % or more of MLB's pitches more than 1.0 in farther off in place or height than today's |
| 9 | Hit batters, % of plate appearances (478c) | 0.97 to 1.27 |

**Rulings 478a and 478c win over anything here.** They add: `CPU.pitch.inside` may move; cutters are a family of their own; target 7's mean has 0.1 point of room and is read a second time without four-seamers and sinkers; start from `r24-04b2/reader/point-reader.json`.

1 to 3 are 459's limits, set before any engine number then. **A near miss isn't a pass.** The owner OK'd one build only if one point meets every target (475a).

## First half: the targets (MLB only; no engine season)
1. Read 301, 310, 315, 326, 329, 358, 364, 454, 459, 472 to 476c, and k4f's patch. **Say in ten lines why this isn't the fifth run of the same thing, or that it is.**
2. MLB's place, height, zone %, chase and waste for each cell, in fresh code, the seasons by the map's rule 7. 2026's called zone was smaller (476b): keep it out of heights and zones unless you show it agrees. Compare with 454.
3. **Where a pitch was aimed isn't recorded.** Say how a target follows from where pitches land, given our scatter, and which cells can't be reached for that reason alone: arithmetic on the engine's own scatter is enough, no season.
4. The new aim code as a patch in a scratch copy, switched off by default and then playing as today to the last pitch. Keep it small: say how many numbers it needs, and whether a rule could replace a table.
5. `targets.json`, every target and limit above, committed. **Stop and report (478).**

An independent reader checks 478 before the second half.

## Second half: the reach check (after 477 is merged)
1. Fit on seeds 104 to 109, at most **eight rounds**; read the frozen point on 110 to 121 beside today's engine.
2. If a target can't be met with the others, map the trade: what each inch of place costs in zone % behind.
3. Report 479: one point meets all, or the limit's name. Print the platoon edge, the share of mismatched pairs (`formH3`, like for like), hanging pitches' share, and the season's time.

Then a second reader (479b), then the architect's ruling: the one build, or 4b2 closes and R goes on to 4c and 5.

**Predictions (the architect):** place and height come within an inch; four-seamers up cost some strikes behind but less than in R2.3; the tight one is ground balls or whiffs by type, not zone %. Chance that one point meets everything: 45 %. *The owner's:* to be asked.

**Never play 79 to 90, 97 to 99 or 209 to 232.**
