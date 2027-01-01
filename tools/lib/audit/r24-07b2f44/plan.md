# 7b2f44 (713): plan, written before any season of ours or any MLB row of this step was read
**Seen before this was written:** the brief; 644 (1, 2), 675c, 710, 710a, 711a; in the copy's `ball.js`, whole: `caughtBall`, `backTime`, `drift`, `runTime`, `cover`, `runTrack`, where the runners are set up at contact. No row of this step.

## The lever table
| Lever (`BALL.off`, each word may be left out) | Pinned by | Where it acts, read from the code |
|---|---|---|
| `split`: the way back | the running splits, from a stand; measured, NOT fitted | `backTime`, every caller. Now: brake his walk (5 ft/s: .25 s, .6 ft), .3 s, then the longer of feet over .8 of his speed and a start at 20 ft/s/s: 1.84 s from 16 ft. New: brake his walk, then the split for the feet. About 1.45 s |
| `brake`: 20 ft/s/s from full speed | physics; a stand-in, NOT fitted | a going runner in `caughtBall`; now he stops dead and .3 s later is running back. New: speed/20 s and speed squared/40 ft farther, then the split from a stand |
| `race`: everyone races under 25 degrees | nothing (a rule) | `froze` in `caughtBall` asks for the type "line" (10 to 25). New: any ball under 25 an infielder, pitcher or catcher catches |
| `after`, and one of `sure` or `sd`: the start back | doubled off of 100 catches, all runners, three bands of seconds | `tOff`, for runners not going in the race. Now .55, 0, .55 after contact, give or take .3, never after the catch. He is held at his spot until then |
| `look`: the going runner looks in | doubled off of 100 catches with a man on: infield and pitcher at 25 up, and all outfielders' catches, one pooled rate | the same function: he runs from contact to `look` (or `after` past the catch, if sooner), then brakes |

**What the splits can't tell:** a dive (ends sooner: ours leans slow, so the fitted start leans early); a crossover start facing the field, not a swing's follow-through (the same way). They are batters', from the box.
**What else sits inside the fitted `after`, and trades one for one with it:** (1) **the code adds `BALL.tag` (.12 s) to a ball that only has to touch the bag** (`tBall + B.tag - tBack`); the tune file says "a force needs none", and doubling off is the same. Not my lever, left as it is: `after` comes out about .12 too late for it. (2) His walk's brake (.25 s) is counted after the start back, though he'd stop while he watches: `after` comes out up to .25 too early. (3) The release, the covering man, first base's own foot (catch + .1 s).
**A going runner is never raced by the fielder's own foot** (only the throw): kept as now.
**Seen in the code:** a runner who beats the throw costs the thrower no time; the next runner is raced as if none was thrown. So "one or more doubled off" on paper is exactly one less the product of the chances safe.

## The new way back at `backTime`'s other callers
1. **The tag-up** (`back[i] = max(catch, backTime)`; `tagupMargin` leaves at the later of the catch and `back`): moves only on balls caught under about 1.85 s, by up to .4 s sooner. Almost no fly is. A going runner's `back` becomes the later of the catch and his return: he may now be back in time to tag. Guard rows.
2. **`runTrack`, a runner who holds:** the picture only; no out or base reads it.

## Chance, count, bands
As 710's (`r24-07b2f41/plan.md`): caught in the air, man on, under two outs, no bunts, high parks and Coors' out; "doubled off" = one or more runners out at the base held at the pitch. **Bands of seconds in the air** (P and infield, under 25 degrees): **under .8; .8 to 1.2; 1.2 and up.** Ours: the catch's own time. MLB's isn't published: the engine's flight (arm `t14`) for the ball's speed and launch to where Savant marks it (644's way), named as worked out. I print the share of catches in each band on both sides; if they differ by over 10 of 100 I say so beside the fit.
**Error:** the larger of the binomial and the years' (or seasons') spread over root n. \* past two errors.

## The forms of the start back
- **A** (one number): `after` seconds past the catch.  - **B** (two): the same, or `sure` seconds after contact if that is sooner.  - **C** (two): `after` past the catch, give or take `sd`, never before .15 s after contact.
The choice: each fitted on the three bands by least misfit (gap over its error, squared, summed), plus 2 a number; the least wins. No form is added after the rows are seen without saying so. `look` is fitted after it, alone.
**First the check:** the replay of `t14`'s own rule on `t14`'s catches must give `t14`'s own doubled-off counts within two errors in each launch band.
**Stop:** `after` under 0 or over .6, or `look` under .2: no play.

## Each reading's rule
1. By launch, base (six cells), man, two halves of exit speed (MLB's middle in the band): within two errors or not. Under 30 chances printed, not ruled on.
2. Double plays by man, first only: catches out; catches in alike. "Moved" = `t15` less `t14` past two errors and past the null pair's.
3. Guards: `t15` less `t14` beside `t14n` less `t14`, a row moved only if past two errors and past the null pair.
4. What cancels: two rows' gaps of opposite sign, each past one error.
**The going bound:** if MLB's true share going is twice ours, about 3 of the 36.7 under 10 are theirs. I refit `after` with the pins lowered by what ours' own going runners add to each band, and give both.

## Told beforehand (mine)
1. The form chosen is A: 1 in 2. 2. `after` lands between .1 and .4: 3 in 5. 3. The fastest band (under .8) is the one that misses most on paper: 1 in 2. 4. First's own catches under 10 come out over MLB's 59.9: 3 in 5. 5. The pitcher's catches under 10 come out over MLB's 46.8: 1 in 2. 6. The played bands land within two errors of the paper: 4 in 5. 7. `look` has to be over .8 to give .6 of 100, because a runner who looks sooner is never out on a fly: 3 in 5.
