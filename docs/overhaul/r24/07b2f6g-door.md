# Step 7b2f6g: door B's bench for the whole infield at once (paper; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 588 (two hashes). **Based on:** docs version 540; 579a, 582a, 583, 583a.

## Why
The infield's reach closed by door C (574a). Since then three papers found causes nobody had: the reach was read on a blur (579), a back door in `BALL.after` (582), and the bench's own aim (583). Charter 5.11 R2, door B: a new try may be proposed only if one point reaches every gate at once on the bench first. **This paper is that test. Any build after it is the owner's to OK.**

## The point's parts (each sized on MLB alone, written in `plan.md` and pushed before any gate is read)
1. **The back door shut** (567's `one`).
2. **The reach:** the later step (582's sizes by position) scaled between 0 and 1, and the shorter dive beside it. *Size it on the plays run again (`same.py`) at equal seconds only, with Savant's point taken as it is and drawn in by .5 and 1 ft: three readings.*
3. **The hot ball near him:** read `hot()` and `knocked()` in `js/core/ball.js` whole first. In MLB's plays, of balls within 20 ft of a man, by exit speed and seconds: stopped for an out, had with no out, got by. Size `BALL.quick`'s chance and its `past` share (and whatever else that code needs) on those, by position, pitcher and catcher apart. *Nothing sized on infield hits' total or on through.*
4. **The starts:** third's spread to MLB's; the batter's rule as 583 sized it (it is small: say what it adds).

## The gates and reads (both sets of years; three draws)
- **Gate:** the 66 reach cells **on Savant's own distance and side**, the first try's width (6), with MLB's own floor beside (579: .8 to 3.1).
- **Gate:** the plays run again: through of 100 by position within 1.5 of MLB's; feet farther at equal seconds within 1 ft at every side.
- **Reads, each with MLB beside:** stopped of 100 by feet aside (0 to 2.5 ... 20 to 25), the shape close in; infield hits by speed (under 70, 70 to 85, 85 up) and whose; outs of 100; double plays (the first try's gate, 5); who has chops and hits on chops (the chop's topspin is a paper of its own, 7b2h5a: read only); launch and place met as 574 read them.
- **The bench's total through:** read against MLB's with the aim's error put on both alike (say how), not against 194.
- **Seasons, a read:** our own low balls (g4's seasons you hold) through of 1,000 and by position, today and with the point, beside MLB's 194; and the same with our bat's directions swapped for MLB's (583's `ours.py`). *This is the ruler that doesn't share the bench's aim.*

## Then
- **If one point meets both gates in both sets of years:** the sheet for a try (what changes in `js/`, function by function, lever names, proofs, the gates as above, told numbers for six fresh seasons), and which pairs it leaves standing.
- **If none does:** the nearest point, what it misses and by how much, and whether MLB alone shows a cause. No second round here.

## Rules
- Nothing fitted to the rows that judge it; measured or guess on every claim; percentiles and the shape beside every middle; survivors named. Each input the bench takes from MLB: where it comes from and its error.
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. If your context nears its limit, stop at a pushed commit and say where you are.

## Report (section 588)
The measure first (the plays run again; the cells on Savant's ruler); the hot ball's sizes; the reads; seasons; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
