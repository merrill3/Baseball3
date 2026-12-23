# R2.4 step 3, arsenals: the trial's fork, written before any result

`docs/overhaul/r24/03-arsenals.md` rules; **(D)** marks a detail settled here (Claude's default). Looked at so far: the packet, `state.md` 445 to 461a, step 2's tables, the code. No season, league or fit of this step has been played.

## 1. Seeds
| Use | Seeds |
|---|---|
| Fitting the draw's weights (no games) | leagues 131-160 |
| Gates 1 to 5, read (no games) | leagues 101-130 (as the sweeper's gate 7) |
| Seasons for fitting `use`, the pull and anything else read from games | 104-109, salted |
| Seasons no fit has seen, head and build | 110-115, salted |
| The rule's bands and its chance | 104-115 together; the unseen six are also printed apart |
| Ladders; worth | 58; leagues 104-115 |
| The judge (second half, not played here) | 161-172 |
| Never | 79-90, 97-99 |

A league seed with no games doesn't count as played (`seeds.json`).

## 2. The build (a scratch copy; kept as `trial.patch`)
1. **One draw over whole arsenals (D).** The size is drawn from MLB's shares by role. Then one set of that many types is drawn from all sets of that size with a four-seamer or a sinker in it (MLB: all but 0.3 % of starters and 0.7 % of relievers), each set weighted by the product of its types' weights (role x hand), its pairs' pulls (by role) and its types' shape pulls. One mechanism, no order of drawing, and each number has one lever.
2. **Pairs:** the packet's five only (CH+FS, SL+ST, FC+SL, SI+ST, FC+ST).
3. **Shape's pull:** SI, SL, ST, FS on arm angle, spin, the four-seamer's ride for the arm angle, speed. The cutter and the rest: none.
4. **The sweeper** is one of the eight types; `GEN.sweeper` is dropped. If its shares can't be kept, it goes back on top.
5. **The order of the draws changes** so shape is known before the arsenal; every type's Mastery and shape are drawn, owned or not, so the number of random draws no longer hangs on the arsenal (D). New leagues differ from today's either way.
6. **The pitcher's own order of use:** first read without it. If a share of the 1st, 2nd or 3rd pitch misses MLB's by over 2.5 points, each pitch gets a hidden normal from the id (beside the other own draws, `residOf`, so the seasons' salt covers it), its weight x e^(sd x z). It goes in everywhere the mix is worked out: `manager.js`, `overall.js`, `pitchcard.js` (D).
7. `CPU.pitch.use`, eight numbers.
8. **Only if a gate or guard needs it:** a step down in Mastery by a pitch's rank at birth, sized by the gap between the engine's own rank table and MLB's by **last** season's use.

## 3. What is fitted, to what
| Lever | To | On |
|---|---|---|
| `GEN.size` | MLB 2024-26's share of each size, by role | direct |
| type weights, role x hand | ownership 2024-26 by role and hand (so the sizes and ownership add up) (D) | leagues 131-160, exact sums over the sets |
| pair pulls, by role | the ten lifts, 2024-26 | the same |
| shape pulls | the slopes of owning on the four features, `front.txt` (SI SL ST FS), same regression as step 2's part 2 (role, hand, both, four features; ride 0 without a four-seamer) | the same |
| the pull's sd (one number, or one a role if one can't do both) | shares of the 1st, 2nd, 3rd pitch by role | leagues, then seasons 104-109 |
| `use` | use by type, starters and relievers, mean of 2024-26 (`mlb-card.json`), least squares over the two roles weighted by their pitches | 104-109 |
| `GEN.roleGrades`, Mastery by rank | only if the level or whiffs leave a guard | 104-109 |

At most **five rounds** of seasons on 104-109. Then the point is fixed and 110-115 are played once. A change after that is said to be one, and 110-115 stop being "unseen".

## 4. Gates (read as written in the packet; targets `front.txt` / `part1`, 2024-26, all six seasons where starred)
"Owns" on leagues is an expected share of 3 % or more from the mix's own weights (`B3.overall`'s, over the kinds of count), as MLB's is 3 % of pitches (D); the plain list is printed beside it, and the seasons' own reading (300+ pitches) too.
| | Read | Fails when |
|---|---|---|
| 1 | mean size, 2 numbers | outside 4.81-5.01 (starters), 3.73-3.93 (relievers) |
| 2 | share with each size, 2 to 7 | off by more than 4 points |
| 3 | ownership, 16 numbers | off by more than 5 points |
| 4 | five lifts x two roles | outside MLB's interval and more than 0.10 off |
| 5 | slopes of owning: SI on arm, SI on ride, ST on arm | wrong sign or off by more than half of MLB's (-1.00, -0.77, -0.53 per SD of 13.1 deg and 1.66 in) |
| 6 | share of the 1st, 2nd, 3rd pitch by role, on seasons, pitchers of 300+ pitches, role by most pitches | off by more than 2.5 points |

Reserves count in 1 to 5, as in the sweeper's gate 7.

## 5. Guards from seasons (bands fixed by `chance --freeze` on 104-115)
"2 SE" = 2 standard errors of the paired difference build less head at six seasons.
| Guard | Band |
|---|---|
| runs; HR; K % | 4.285-4.615; 1.0399-1.2401; 21.785-23.215 (the last two steps' bands) |
| BB %; whiff, all; BABIP | head +- 0.3025; 0.98483; 0.00572 (the same) |
| whiff of each of the eight types | head +- max(0.5, 2 SE) |
| whiff of each type, relievers only | no farther from MLB 2024-26 than the head + max(0.5, 2 SE) |
| use by type and role, 16 numbers | no farther from MLB 2024-26 than the head + 0.5, or within 1.0 |
| K % between pitchers: spread (SD, sampling noise taken out, 100+ batters) | head +- max(0.3, 2 SE) |
| the sweeper's lines (445): speed, ride, side, whiff, platoon; the slider's whiff; run value of both | 445's bands |
| starters' outs a start; the ten busiest relievers' innings | head +- max(0.3 outs, 2 SE); head +- max(3 innings, 2 SE) |

## 6. Guards by script
Mastery's and Velocity's worth (`staffs.js`'s way, leagues 104-115: fails only wholly outside 0.80 to 1.20 of the head's); ladder values against `drift/base-r24b.json`, `--skip-time` (at most 1 % outside); a season's time (median of three, alternating, at most +5 %); the save's size (printed; no limit is set in the packet: **fails over 5 MB**, the browser's store (D)); an old save opens and plays on with its pitchers unchanged; `test.js`, `gametest.js 1000 7`, `seasontest.js` 1-3, `boot-check.js`. In this half each is run on today's engine; those that can be are run on the build too.

## 7. The verdict
- **"One point passes everything":** all gates and season guards inside on 104-115, and on 110-115 alone every gate inside (guards there are printed with their misses), and every script guard passes on the build.
- **The rule is ready:** `lint` with no fault; `chance` at least 85 % at 12 seasons, two-stage; today's engine at most 15 %; the build half-way there at most 15 %.
- **Half-way (D):** each number of the build moved half of the way back to the head's (the mean of the two arms' stored seasons, seed by seed), and, for gates 1 to 5, a league drawn half from each generator.
- If nothing passes after about three hours of runs, that is the report.

## 8. Read, not gated
Relievers' and starters' K % before and after; whiffs by a pitch's rank, engine and MLB; the by-pitch card; splitter and sweeper speed; relievers' role changes; the Arsenal number and Overall by role; the other pairs; an old league played on under the new `use`.

## 9. Written after round 3 on 104-109 and before any season of 110-115 (three rounds of five used)
- **Two points are fixed, both played once on 110-115.** `named`: only the packet's levers (`point-named.json`, round 2). `byrole`: the same with one **new lever**, `CPU.pitch.relief`, a reliever's factor on `use` (`point-byrole.json`, round 3).
- **Why a new lever (measured, 104-109):** with one number a type, sliders need at most 13.28 % for starters and at least 15.55 % for relievers; the engine gives 13.26 and 14.95. Moving `use` moves both the same way. With the factor all 16 lines are in.
- **The point the rule is written for is `byrole`;** `named` is reported beside it.
- **Still out at both on 104-109:** relievers' sweeper whiffs (33.4 against at most 32.9) and BB % (8.95 against at most 8.92). *Hypothesis:* the luck of these six leagues, which all three rounds share: generated ratings of 30 leagues are the same in both arms, and relievers' sweepers' Mastery, Velocity and Spin are too. **What 110-115 should show if so:** the difference build less head in both near nought. If relievers' sweepers stay over a point above the head's there too, the hypothesis is wrong.
- A slip: leagues 113-128 were generated (ratings only, no games) for that check, so 113-115's ratings were seen; gates 1 to 5 read 101-130 as planned. No season of 110-115 had been finished or read.

## 10. Round 4 (the architect's rulings, written before any season of it is played or fitted)
- **Accepted:** `CPU.pitch.relief`, `CPU.pitch.liking`.
- **Bands (the architect's, by charter 5.6: a rule the unchanged engine fails more than 1 time in 10 is widened before it runs, all alike):** every guard at 2 SE goes to 3 SE, and BB % to the larger of 0.3025 and 3 SE. Still "at six seasons", still never under the old least widths. Bands given as numbers (runs, HR, K %, whiff, BABIP, 445's) and those tied to MLB for the gates stay. Relievers' sweepers keep their line.
- **One lever more:** `TYPE.ST.reach` (1.093), refitted once, aimed at MLB's 31.5 whiffs a 100 swings over both roles; nothing else moves with it. Way (D): four seasons of 104-107 at one other value give the slope against the same leagues at 1.093; the value is solved for the mean of 104-115 and rounded to three digits; then all twelve are played at it. No second fit, wherever they land.
- **Order:** the refit on 104-115 (arm `r4`); bands frozen there; then both arms on **116-121**, seasons this build has never played (spent long ago on other engines), every line reported; `chance` at 6, 12, 24.
- **The judge:** 161-172 if 12 seasons give 85 % or more; 161-184 if only 24 do; else stop.
- **What the wider bands still catch:** for each guard the shift from the head that fails 85 % of the time at the judge's length, and a build with every guard moved half its band the wrong way.
- **The two test failures** (Hands' errors; Command's aim): the same checks on ten other samples, head and build. Real if the build fails more often.
- **Screens:** pitch card and player page, a 6-pitch starter and a 5-pitch reliever, 1280x800 and 390x844, on the scratch copy.
- **Refit (slope from 104-107, n 4 paired: -1.36 -0.72 -0.43 -1.48 for +0.037): `TYPE.ST.reach` = 1.122.** Written before 104-115 are played at it.
- **Frozen on 104-115 at that value** (before 116-121): chance 69.8 / 86.8 / 94.1 % at 6 / 12 / 24; sweepers' whiffs 31.21 (aim 31.46), not refitted. Judge by the rulings, if 116-121 agree: 161-172.
