# 7b2h8, the chop by who fields it (paper and the bench): what I told, and when
**Written Dec 29, 2026, before any ball of this step was read.** Read so far: the brief, 584, 584a, 590, 590a, 631a, question 15's sheet and its answer whole, `hop()`, `flight()`, `firstStop()`, `groundBall()` and the bench's scripts. No table of this step exists yet. *Known already, so not told: the sheet's hits, shares and feet.*

**How things are read (fixed now)**
- *Who fielded it, MLB:* `hit_location` in Savant's search file: the scorer's first fielder, not tracked. *Where, MLB:* `hc_x, hc_y`, a mark set by hand on a drawing (631a: about 7 ft sd at an infielder); 1B to SS also by Savant's tracked 15 ft squares, where a play joins (`lowc.pkl`, `how`). The pitcher's and catcher's are the mark only.
- *Hits of 100 by fielder:* hits / all balls in play that fielder has first. Errors are neither hits nor outs in the count; printed beside.
- *Left out:* bunts, Denver, balls foul, balls with no fielder named. The batter's speed is Savant's sprint speed that season.
- *Ours:* the bench of 584 (MLB's own balls through our field), the working arm `hbfw` under every row. First control: 584's own arms must give the sheet's rows back within 1 of 100 (2 in the thin bands).
- *The hits' miss split in two:* by shares (who has it) and by rate (hits when he has it), each at the other's middle.
- Exit speed bands 30 40 50 60 70 80-95; under -30, under -45; 2024, 2025, 2026 each alone.

## Part 1
| | I expect |
|---|---|
| MLB, hits of 100 when the catcher has it, 30 to 50 mph, under -30 | 8 to 14 |
| ... the pitcher | 12 to 18 |
| ... third; first; short or second | 35 to 45; 10 to 20; 35 to 50 |
| Ours, "no push", catcher; pitcher, 30 to 50 mph | 2 to 5; 5 to 10: a half or less of MLB's |
| The answer's bet ("about twice too many outs" at 30 to 50 mph) | not twice: outs of 100 he has 90 against 97. The rate is wrong by a factor of 2 to 3 in *hits* |
| Under 50 mph, the hits' miss under "no push" | half shares (third and first get none), half rate |
| 60 to 95 mph under -45 | the miss is the middle infielders' and third's: shares, not the catcher |
| By the batter's speed | MLB's slope is steepest at third and the pitcher; the catcher's under half of it |
| The three years | the same within 4 of 100 at the pitcher; the catcher's hits too few a year to say by band |
| The working arm against 584's `d0` | the same within 1 (nothing it adds touches a ball in front of the plate) |

## Part 2
| | I expect |
|---|---|
| Exact repeats that stand out (a pair with 5 times its neighbors) under -30 | 2 to 6 pairs a year at most, under 3 of 100 chops; most under 50 mph (43 mph / -62 the likeliest) |
| Part 1's MLB rows without them | move under 2 of 100 but in the slowest band |

## Part 3
| | I expect |
|---|---|
| Chops under -45 that land on the plate (first 17 in past the front edge's rear... from the intercept point) | 20 to 35 of 100: the bat meets a ball a foot or two in front of the plate, so most land past it |
| 60 to 95 mph under -45: hits, plate against dirt, same speed and angle | within 5 of 100: the plate doesn't make the high chops (6 in 10) |

## Part 4
| | I expect |
|---|---|
| Were the sheet's 11 and 17 mm the coupled rule? | No. `loss` was raised to `dent`; the cap (half the forward speed) hid it on most chops under 60 mph; the spin was not cut |
| Cross's rule uncapped, 11 mm, catcher under -30 at 30 to 50 mph | 8 to 18 of 100 |
| ... 17 mm | near "no push": 25 to 32; hits 9 to 13 |
| Is 17 mm "no push"? | in who has it yes within 5; not in the spin after, so the second bounce differs |

## Part 5
| | I expect |
|---|---|
| Delay alone that mends the catcher's hits under "no push", 2024 | .4 to .7 s |
| ... speed alone; pickup alone | 14 to 18 ft/s; .4 to .8 s |
| One number mends hits and shares together, for either man | no for the pickup (shares can't move), perhaps for the delay |
| The sprint-speed slope with it | right within a third |
| What MLB's record measures of either man's start | nothing: Savant's infield list has only first to short. The catcher's pop times and the pitcher's landing aren't on these plays |

## Part 6
| | I expect |
|---|---|
| Share kept upward the hard chops ask for, with part 5's fielders | falling, .45 at 50 ft/s to .34 at 110; inside the answer's guess, which nobody measured |
| 2025 and 2026 agree with 2024's fit | within .03 |

## Part 1, got (first reading; tables `out/one.txt`, `out/two.txt`)
- Control: 584's arms tossed again give the sheet's rows back to the rounding (`out/ctl.txt`).
- MLB, hits of 100 when he has it, under -30 at 30 to 50 mph (2024 2025 2026): catcher 12 9 11, pitcher 14 14 11, third 54 38 52, first 11 9 5. "No push": catcher 1 2 1, pitcher 7 7 8, third 66 64 66.
- Under "no push" at 30 to 50 mph we are 8.3 hits short: 6.4 by who has it (the third baseman has 9 of 100, MLB's 17), 1.9 by how often. At 60 to 95 mph it is mostly how often, at every fielder.
