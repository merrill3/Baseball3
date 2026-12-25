# A hitter's own slow swings: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b19-slow-swings.md`. Known to me when I wrote this: the brief's tables, 496f, 496g, 498a, 500, 500a, `slow.py`'s code, `resolve()`, `expect()` and `cpuTiming()` in `u1`'s copy. No MLB pitch counted, no game played by me.*

## 1. Method
1. **Half swings first.** Savant gives each swing's length, its miss distance and where the bat met (or passed) the ball. A half swing should be short as well as slow. If speed and length make two heaps, the line between them settles it. The umpire calls a half swing a swing, so MLB's swing and miss totals hold them, and ours were fitted to those totals: ours has them as ordinary full misses.
2. **What brings a slow swing:** place, type, two strikes, and how far off the timing was (attack direction and the depth of contact, each less the usual for that type and place). Then **what slowness gives with place, type and strikes held:** misses, fouls, launch, exit speed, hits. Raw and held side by side.
3. **Reach check, by arithmetic on `u1`'s recorded swings (104 to 106):** bat speed = usual + noise (a smaller `batSd`) - a loss that grows with what the engine already knows: feet off the plate (`outside`), the timing error (`tm`), the *where* error, two strikes. No list of odds by place, no new cause.
4. **Fit to places** at three hitters; expected numbers written here before play.
5. **104 to 106,** two settings at most; then 481 to 488 once.

## 2. Predictions
| | Odds |
|---|---|
| Speed and length make two heaps; half swings are 2.5 to 4.5 % of tracked swings | 75 % |
| Without them, swings 8+ under are 6 to 7.5 % (9.9 with them) | 65 % |
| Most of the 61 % of misses at 16+ under is half swings; held and without them, a slow swing misses under 8 points more than a usual one | 65 % |
| Place explains more of the slowness than timing does | 70 % |
| Slow swings' low launch (0 to 4 degrees) shrinks by half or more once place and type are held | 55 % |
| A loss from place, timing and two strikes reaches the total and the rise off the zone together | 70 % |
| It also reaches the few, middling and many hitters (their spread within a third) without a number of their own | 45 % |
| The usual swing must rise .3 to .8 mph to hold the mean exit speed | 65 % |
| Homers rise when it does, and have to be paid somewhere | 60 % |
| 104 to 106: every gate holds on the first setting | 25 % |
| 481 to 488: every gate holds | 30 % |

## 3. Half swings settled, and the reach check (before any season of the new point): it can be done
*MLB: measured. Ours: arithmetic on `u1`'s 1.03 million recorded swings of 104 to 106.*
- **Half swings are a heap of their own** 20 to 45 mph under the usual; the two heaps meet at about 50 mph. 2.6 % of tracked swings are under 50 mph (2.85 with 2,212 unflagged bunts put in play), and about three in four of them miss. **Without them 7.3 % of MLB's swings are 8+ under, not 9.9; 1.0 % are 16+, not 3.9; off the zone by half a foot or more 21 to 31 %, not 30 to 50.** Our game has them as ordinary full misses (its swing and miss totals were fitted to MLB's, which hold them), so it is not short of swings; only the bat speed it writes down differs. Every reading here is on swings of 50 mph on, both sides.
- **What brings a slow swing:** the reach off the plate, two strikes, and being late. A fastball met deepest: 33 % are 8+ under in the zone, met out front 0.3 %.
- **What slowness gives, place, type and strikes held:** NOT more misses (22 % at 12 to 16 under, 26 at the usual); more fouls (61, 47 of contact), launch 14 degrees lower, exit speed 10 mph lower.
- **One sum of lateness, reach and two strikes** (`SWING.slow`) gives MLB's share in 20 cells and by lateness, with no list by place.
- **The engine already had stand-ins for slow bats:** `chaseOff` (chased balls weak), `lateLoss` (late ones weak), a jam by lateness. With real slow swings the fit takes them nearly away, and exit speed by place and depth gets closer to MLB than either alone.

## 4. Expected on 104 to 106 (`arms/v1.json`), written before it is played
| | MLB | `u1` | Expected | Gate |
|---|---|---|---|---|
| 8+ under, all | 7.3 | 1.9 | 7.8 | 5.9 to 8.8 |
| 8+ under by feet off (0, .25, .5, 1, on) | 4.2, 9.9, 14.4, 20.8, 31.2 | 2 everywhere | 4.9, 9.5, 13.6, 18.7, 27.4 | .5 ft on within a fifth |
| Own bat speed, 1st, 10th, 25th, 75th | -15.9, -6.8, -3.2, 2.6 | -8.9, -4.9, -2.6, 2.6 | -15.4, -7.0, -3.2, 2.5 | 2 allowances |
| Hitters' 10th, 50th, 90th, share 8+ under | 4.8, 7.2, 10.1 | 1.3, 1.9, 2.5 | 5.3, 7.7, 10.3 | |
| Misses held, 12-16, 8-12 under | 22, 20 | 27, 25 | 27, 26 | a third |
| Launch held, 12-16, 8-12 under | 1.6, 4.6 | 14, 14 | 2.2, 4.8 | a third |
| Exit speed: mean, 95+, 110+ | 88.7, 39.8, 1.56 | 87.9, 38.0, 2.29 | 88.4, 38.5, 1.7 | no farther than `u1` |
| Homers; runs | 1.14; 4.45 | 1.174; 4.49 | 1.186; 4.50 | 1.10 to 1.18; 4.35 to 4.55 (on eight) |
| BABIP; doubles; grounders; liners; flies | | .2897; 1.588; .279; .643; .243 | .290; 1.59; .279; .645; .247 | 4b14's |
| Pitch lines out | | 6 | 6 | 8 |

Pitch lines, misses, fouls, uppercut and gap: as `u1` (no lever touches whether a ball is met). **The number that pays:** the usual swing, .7 mph slower (homers). Odds the gates hold on this setting: 60 %.

## 5. The first setting on 104 to 106, and the second (written before the second is played)
- **Right:** slow swings by place, strikes and hitter as expected (8+ under 7.8 %; launch held 1.7 and 4.8 degrees, MLB 1.6 and 4.6). All field gates hold but homers (1.181, gate 1.18).
- **Not good:** 12 pitch lines out (8 at most, `u1` 6). Five are homers by type (four-seamers 6.15, limit 6.09; curves, change-ups, splitters a hair under their floors; the average gap .52, limit .45), one four-seamers' ground balls (35.48, limit 35.35). *Cause:* balls off fastballs came off .9 mph too soft in `u1` and slow pitches' .8 too hard (MLB, in the zone); that error hid that our slow pitches make too few homers at MLB's exit speed (balls pulled too seldom: 4b15). Soft grounders, too, are fewer (a new break: -0.4 to -4.0 allowances).
- **The second setting (`arms/v2.json`):** the same slow swings; the losses refitted with soft and hard shares by launch in the fit, homers a little lower, and launch by type set by hand (curves +1.0 degrees, change-ups +1.4, splitters +1.5, sweepers +.5, cutters -.4, sinkers -.3).

**Expected on 104 to 106:** slow swings as before; exit speed 88.1 to 88.2, 95+ 37.8, 110+ 1.8; homers 1.17, BABIP .290, doubles 1.59, grounders .281, liners .645, flies .243; soft grounders' share (10.0 in MLB) 9.7; homers by type four-seamers 6.04, curves 4.0, change-ups 2.92, splitters 2.64; four-seamers' ground balls 34.9, change-ups' 48.0. Pitch lines out: 6 to 8. Odds every gate holds: 55 %.

## 6. The second setting on 104 to 106, and what I expect on 481 to 488 (written before they are played)
Every gate holds; 7 pitch lines out, 33 of 114 checkpoints (`u1` 36). `v2` is frozen (`arms/v2.json`).

| | Gate | `u1`, 104-106 | `v2`, 104-106 | Expected, 481-488 |
|---|---|---|---|---|
| Flies' hits | 239 on | 242.6 | 239.9 | 239.8 |
| Grounders; liners | to 285; 633 to 653 | 279; 643 | 281; 644 | 281; 641 |
| Pop-ups; choppers | 4 on; to 170 | 5; 154 | 5; 160 | 5; 158 |
| BABIP | .287 to .295 | .2897 | .2901 | .2915 |
| Doubles; triples | 1.538 to 1.618; .117 to .157 | 1.588; .137 | 1.595; .140 | 1.595; .140 |
| Homers; runs | 1.10 to 1.18; 4.35 to 4.55 | 1.174; 4.49 | 1.170; 4.48 | 1.135; 4.43 |
| Misses, one SD of Swing Path; gap up less down | 2.1 to 2.9; 8 to 11 | 2.19; 10.0 | `out/read-v2-104-106.txt` | 2.25; 9.8 |
| Pitch lines out of 490 | 8 | 6 | 7 | 5 to 9 |

- **Flies are the likeliest to fail:** `u1` had .2393 on 473 to 480. The drop from .2426 is 1.3 errors of a difference (2.0 in 1,000), and the balls' own speed, launch and side say 0 (`out/flies-u1-v2.txt`), so I take it as mostly chance. Odds flies hold: 65 %; pitch lines 70 %; every gate: 45 %.
- Slow swings can't be read from these seasons (the recorder writes bat speed only for balls that are met); they are read from the 104 to 106 caches.
- **An ordering mistake, mine:** I wrote 481 to 488 into the spent list before playing them, so `season.js` refused all of them at its first check; not one pitch was thrown. I took the line out again, and it goes back in with the results.

## 7. 481 to 488, played once
**One gate fails: doubles 1.6213 (.0107), ceiling 1.618.** Flies hold (.2419), grounders just (.2844, to .285), 8 pitch lines out of 8 allowed, none past half its band. Nothing is retuned after this.
