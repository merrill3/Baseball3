# 7b2r5p (state.md 620): the start in the air for the runner on first. Paper and scratch; written step by step, each before its reading (Dec 28, 2026)
**What the architect ruled (618a), kept here whole:**
1. The reader's zero in the air first: why our own plays (`hb10`) read +.15 s; mend the reader or say what it can't see. **No MLB reading in the air until our own read within .1.**
2. The start in the air in place of `loose`, sized on MLB's plays, tries and outs of tries together, 2024-25; tried on 2026; with its error (MLB's outs 42 and 30). `tight` .09 stays.
3. Told first: B2's halves; outs of tries in the air and on the ground under two out, and with two out.
4. Eight new scratch seasons, seeds 120 to 127, merged build, `hb10` against the mended arm: every gate with its room in errors; outs by kind beside B5; force plays, double plays of 100 chances, infield hits against `h8`.
5. If every gate has two errors of room AND the outs by kind are within two errors of MLB's: rewrite the added part of `../r24-07b2r5b/sheet.md`. If not: say which and stop.
Seeds 585 to 590 untouched. State section 620, two hashes, eight lines or fewer. No size after the seasons.

## Step 1: the zero (told before it's read)
Read our own plays in the air, one thing at a time: (a) the game's own seconds to spare; (b) the reader's, with the game's own start (went at once, or halfway); (c) the reader's as it is; each with and without the runners going with the pitch.
**Told:** (a) reads 0 within .03; (b) within .06; (c) +.15 / +.24: so the gap is which start he made (7 in 10). *Wrong if (a) is off by more than .05: then the fault is in the choice's form, not in the start.*

## Step 1, got: told wrong
(a) +.013, right; (b) **+.24, wrong: it isn't the start.** The reader gives him .17 s too much on balls in the air: hands and turn +.09, throw +.03, pick-up +.02, runner +.03. **Cause (inferred from the pieces):** when the outfielder bobbles it, the batter takes second and the play isn't a single any more, so singles hold the clean pick-ups. The reader weighs a toss by the batter's chance of stopping at first, but not together with how cleanly the ball was picked up.
**Mend (`reader.py`):** one hidden draw a play, how cleanly it was picked up, moves the batter's choice and the runner's together. **Told:** our own plays in the air read within .1 (6 in 10), on the ground and with two out within .05. MLB's plays are not read before that.

## Step 1b: the reader's outs (its first form asked the wrong thing; both facts read from `ball.js`, `hit`)
First mended form: +.03 in the air, -.03 ground, +.01 two out, but it expected 3.9 outs of 100 tries where ours had 2.0. Two facts it lacked: **(i) nobody throws at a runner with .4 s or more to spare** (`m < 0.4`), so no out comes there; **(ii) the batter can't take second while the man ahead stops there,** so the batter's choice takes plays away only when the runner went. Both go in as the code has them.
**The bar before any MLB play is read:** our own plays: asks within .05 in the air, on the ground and with two out; outs of tries within two errors; and a known change put in read back: `hb12` (asks .16 less in the air, .09 more elsewhere) within .04, its start 0 within .06 with both free.

## Step 1b, got
| our own plays | asks (0) | tries, reader | outs, reader | `hb12`'s known change, read back |
|---|---|---|---|---|
| in the air, under two out | **-.01 (.01)** | 22.6, 22.7 | 2.0 (.4), 2.5 | -.18 (put in -.16) |
| on the ground | -.05 (.01) | 37.2, 36.9 | 2.2 (.3), 2.5 | +.11 (+.09) |
| two out | -.01 (.01) | 42.3, 41.4 | 3.1 (.3), 3.8 | **+.03 (+.09): too little** |
- **In the air it passes** (the architect's .1 and my .05). With both free it reads a start .06 (.06) sooner where none is: that zero is taken off.
- 🚩 **My own bar is missed off the air:** ground by .003; two out by its outs (2.3 errors) and the change read back. So nothing on the ground or with two out is read from it: `tight` stands as ruled.

## Step 2: MLB's start in the air, rules and told (before any MLB play is read by this reader)
- The batter's own rule at second (its middle and its width) is fitted for MLB on his plays with nobody on, 2024-25, and for ours on ours, the same way; the runner's reading is shown with the game's rule too.
- Three forms on MLB's plays in the air under two out: he asks less (`a`), he starts sooner (`d`), both. Tries and outs together, luck and error as the game has them (S .75, U .34, E .23), no throw at .4 s or more. **Size = MLB 2024-25 less ours, start alone,** if start alone is within 2 points of both and better than the ask alone; else both, or stop if the ask alone is best by 2 or more.
- 2026 is tried with that size: points against its own best, tries and outs expected.
- One number at most: `clock.hits.jump`, seconds sooner for the runner on first on a ball in the air that clearly drops, under two out. Halfway plays aren't touched.
**Told:** start alone .10 to .25 s sooner, error .03 to .05; start against ask 1 to 5 points for the start; 2026 within 2 points.

## Step 2, got, and the arm: told before it was played
- MLB's batter at second asks .14 s (2024-25; 2026 .13): the game's own number is .136. *Ours couldn't be fitted the same way: his rows aren't recorded.*
- **In the air under two out it is the start:** sooner by **.165 s (.04)** on 2024-25 less ours (+.190 less +.025); 2026 +.184. Start alone is 1.2 points under both free, the ask alone 12 (2026: 0 and 10). With 2024-25's start 2026 is .5 point off its own best, tries 26.0 (26.3), outs 2.3 (2.8).
- **So MLB's runner goes about .24 s after contact on a ball that clearly drops, ours .40.**
- **The arm, `hb13`** = `hb10` + `tight` .09 (as ruled) + **`jump` .16** (no `loose`). `jump` also moves him on a double (he can't know yet which it is): B6 is watched.

**Told, eight seasons, 120 to 127:**
| | MLB | told |
|---|---|---|
| B2 in the air; on the ground | 26.8; 32.5 | 25.5 to 27.5; 32 to 34 |
| outs of 100 tries, under two out: in the air | 3.0 (.5) | 1.7 to 2.5: within two errors |
| **... on the ground** | 2.2 (.4) | **1.0 to 1.6: within two errors only 1 in 2** (`tight` makes him more careful; it read 1.2 with `hb12`) |
| **... two out** | 1.2 (.2) | **1.8 to 2.4: within two errors only 1 in 3** |
| B5 to third; B6 | 2.0; 7.1 | 1.7 to 2.2; 7 to 8.2 |
| first to home on a double, tries | 43 | 44 to 46 |
| every gate, two errors of room | | 8 in 10 |
| double plays, force plays, infield hits against `h8` | | as 618b: -1.5, +4.4 of 100; -1.6 of 1,000 |
| runs less `hb10` | | -.02 to +.05 |

**So all of rule (5): about 1 in 5.** Nothing is sized again after the seasons.
"Within two errors": the gap over the two errors together, ours (the larger of the seasons' scatter and counting) and MLB's counting.
