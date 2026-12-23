# R2.4b, the sweeper ships, try 1 of 2: every rule, written before any season

`phase2-r24.md` 3.7 with 3.7a (which wins). **(D)** marks a detail settled here (Claude's default). MLB numbers: `../r24b/out/`, 2025, 95 % intervals.
Known before: everything in 441 and 444 (the reader's six seasons at the first point among it). Seen since: the worth script's timing run on the head (one league, 10 games a pair).

## 1. Seeds
| Use | Seeds |
|---|---|
| Who throws one (gate 7), no games | leagues 101-130 |
| Fit, noise, chance to pass | 104-148, salted (spent) |
| Worth guard | leagues 104-115 (spent) |
| Ladders | 58 (the base kit's own) |
| **The judge, once** | from 149 up: 149-154, 149-160 or 149-172 |
| Never read | 79-90, 97-99 |

Salted: `../r24a2/salted.sh` on scratch copies, `SALT=<seed>-`; head and build on the same seeds and salts.

## 2. The build
As 3.7 and 3.7a. Details **(D)**:
- An added sweeper goes last in the arsenal; at the limit it takes the place of a pitch that is neither the first nor the slider. The draws for who, where, Mastery and shape come from the player's id.
- An added (or replacing) sweeper's Mastery: role, tier, the Velocity link and the spread of any pitch, its own normal. Its shape: the pitcher's own tilt and its own part. A **swapped** sweeper is the slider's draw under a new name (Mastery and shape kept).
- `overall.js`: the slider's value (.781), because the tool's fixed list has no ST.
- First check: `GEN.sweeper` off and the old weights give 709832db **and** the same generated league and season as the head.

## 3. Who throws one, before any season
`GEN.sweeper`'s swap, both and give, by role, fitted on 30 leagues to MLB 2025: ST 42.2 (SP) and 37.3 (RP), slider too 20 and 12.8, slider 70 and 63.6 %. Slot and hand factors stay 441's. **Gate 7:** SP 36.5 to 48.7, RP 32.1 to 42.9, slider too (share of all pitchers) 12.9 to 19.2. "Has" is in the arsenal, reserves included. The spread over leagues is reported, no standard error from 30.

## 4. Lines read from seasons
Each line is the plain mean over seasons of the season's value; movement is the season's median pitcher-season of 100+ sweepers **(D)**.
| Line | Inside |
|---|---|
| 1 ST speed; ride; side | 81.49 to 83.55; 0.15 to 1.60; -16.32 to -11.30 |
| 2 ST whiff / swing | 30.46 to 32.86 |
| 3 SL whiff / swing | 32.05 to 34.12 |
| 4 use, % of pitches, ST; SL | 6.8 to 8.7; 13.3 to 15.6 |
| 5 use of FF SI FC CU CH FS | abs(build - MLB) at most abs(head - MLB) + 0.5; MLB 32.0, 15.6, 7.5, 9.0, 10.4, 3.4 |
| 6 ST whiff, same side less opposite | 4.61 to 8.35 |
| g runs; HR; K % | 4.285 to 4.615; 1.0399 to 1.2401; 21.785 to 23.215 (`r24a2/bands.json`) |
| g BB %; whiff %; BABIP, build less head | within 0.3025; 0.98483; 0.00572 (the same) |
| g whiff of FF SI FC CU CH FS, build less head | within max(0.5, 2 SE of the paired difference **at six seasons**), fixed from the fitting seasons, the same at any judge length |
| g run value / 100 of SL; ST | distance from MLB's interval (SL -0.27 to 0.04; ST -0.28 to 0.15) at most the head's **slider's** distance from the slider's, plus 2 SE at six seasons of (build type less head slider), paired |

## 5. Guards not read from seasons
- **Worth** (`staffs.js`): leagues 104-115, 15 pairs of teams each, 60 games a pair, the head's plate appearances for both arms, ratings +- 12.2, runs. Ratio build / head, 95 % interval by resampling the 180 pairs 10,000 times **(D)**. Fails only if the whole interval is outside 0.80 to 1.20; wider than 0.4: "not decidable", no fail. **A fail at the fit: stop, tell the architect.** `r24b/worth.js` is printed, never judged.
- **Ladders:** both on seed 58 (not salted), `driftcheck.js` against `drift/base-r24.json`, ladder values only **(D, as `r24a2/fork.md`)**. Unnamed flagged values at most 1 % of those compared. **Named, fixed now:** a row about the slider or sweeper itself: its id or label holds SL, ST, slider or sweeper as a word. Nothing else is named after the fact; if it is over 1 %, stop. Run at the first and last round.
- **Tests:** all pass (each changed one listed), `gametest.js 1000 7`, `seasontest.js` 1-3, `boot-check.js`, an old save loads and plays on, save size read against 3.6 MB.
- **Time:** a season at most +5 %, alternating single runs, median of three each.

## 6. Levers and the fit
`TYPE.ST.reach`, `TYPE.SL.reach`, `TYPE.CU.reach`, `CPU.pitch.use` (eight types), `TYPE.ST.side`. Nothing else.
- **Round 1:** the reader's point, seeds 104-124.
- **Aims:** ST whiff 31.66; SL whiff 33.13, moved only if the line is not clear of its limit; CU whiff the head's; ST and SL use 7.7 and 14.4; the other six toward MLB; side 6.50. Steps by the slopes measured so far.
- **At most four rounds.** The last round's point is played on all 45, and only those 45 set the bands and the chance.
- **First read:** do gates 2 to 6 pass at once? If no round does it: stop.

## 7. The chance to pass
10,000 trials; each resamples the 45 seasons, then draws 6, 12 or 24 of them; **every line of section 4 at once**, both arms on the same seasons. **This two-stage reading decides**; drawing directly is printed. The judge's length is the shortest with 85.0 % or more. **None: stop, no try used.**
**Near its limit (D):** a line with no lever that passes alone under 95 % at that length goes to the architect before the judge. No lever: 1, g runs, HR, K, BB, whiff all, BABIP, the whiffs of FF SI FC CH FS, both run values.
**A limit, said now:** the levers are fitted on the seasons the chance is read on, so it is somewhat flattered.

## 8. The judge
`bands.json` holds every band as a number; `judge.py` reads only it. Tried on a spent set, both pushed first. Then once, head and build, on the seeds of section 7. Every line of section 4 inside, and section 5 passed: ship. One line out: missed, `js/` back to the head, the build kept as a patch.

## 9. Stops, with no try used
The chance under 85 %; runs or walks out of band at the last round; a worth fail; the ladder guard over 1 % unnamed; a no-lever line near its limit; gates 2 to 6 never together.

## Settled after round 2, before the judge (no judge seed read)
- **The point:** `use` as round 1's; reach ST 1.093, CU 1.044, SL 1.01; ST side 2.05. Two rounds used.
- **The judge's length: 12 seasons, 149-160.** Chance 95.0 % two-stage (80.6 at six, 99.2 at 24). Every line without a lever passes alone at 98 % or more.
- `bands.json` is from the 45 seasons 104-148. The judge script was tried on 104-115 (`out/judge-trial.txt`).
