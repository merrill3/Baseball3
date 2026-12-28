# Step 7b2f6h: do MLB's middle infielders lean with the pitch, or is the start written late? Then the backhand's size (paper; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 594 (two hashes). **Based on:** docs version 547; 583, 588, 588a.

## Why
588 left two things MLB shows and our game lacks. The second decides how long our reach really is: at short and second, a degree of this ball's direction goes with .41 to .50 of a degree of the man's start, where the batter's rule and charging make .13 to .32. Either he leans before the ball is hit, or Savant writes his start after his first step.

## Part 1: which reading (MLB alone; told first in `plan.md`, pushed)
1. **Is it in the pitch?** Join each play to its pitch (you have the join). With the batter's rule held: does the start go with the pitch's side of the plate (inside or outside to this batter), its height, its kind (fastball, breaking, offspeed) and its speed? Then the test: **with the pitch's side, height, kind and speed held, how much of the .41 to .50 is left?** If little: he leans with the pitch called. Say which part carries it. *The catcher's target isn't in the file; where the pitch went stands in for where it was meant, with scatter: say how much that weakens the test (a pitch that misses its spot by a foot tells nothing of the call).*
2. **Is it a step already taken?** If the start were written after contact, the tie would grow with the time he had: slower balls, and balls hit later in the pitch's flight. Read the tie by exit speed and by the ball's seconds to him. And his start's distance from the same man's usual start, by direction to the ball: a step taken shows as a shift *along* the line to the ball, a lean with the pitch as a shift *sideways only*.
3. **Third base beside them** as the control (the tie there is .14 and .28).
4. **By the count and with men on** (a called pitch is likelier known with a man on second? a hit-and-run?): a read, two lines.
5. **Survivors:** only balls in play to an infielder are here. A man who leans the wrong way lets it by, and Savant still has the play (through); say whether balls through show the same tie as balls stopped.

## Part 2: the backhand, sized (MLB alone, as 588 sized the rest: even games; read on odd games and 2026)
Seconds more he needs on his backhand, and the no-outs' share there, by position; whether it grows with feet aside; whether the no-outs are the longer throw (seconds the batter needs against the throw's length) or the pick-up. *One form, the smallest that fits; nothing fitted to a gate's rows.*

## Then (only if part 1 gives a size)
Door B's bench once more, **one point named beforehand:** P0 with the lean at MLB's size and the backhand. The two gates as 588 read them, and our seasons' own balls (through, outs, infield hits) beside. If it meets both gates in both sets of years: the sheet. If not: what is left. **No second round.**

## Rules
- Measured or guess on every claim; percentiles and the shape beside every middle; each input from MLB with where it comes from and its error; a correction on a ruler gets its control (588a).
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. If your context nears its limit, stop at a pushed commit and say where you are.

## Report (section 594)
Which reading, first, with its measure; the backhand's size; the bench if run; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
