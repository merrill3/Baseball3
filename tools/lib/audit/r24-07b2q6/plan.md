# 7b2q6: the man on second on a ground ball. What I expect, before each part is read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2q6-ask-at-third.md`. Nothing in `js/` or `tools/tests`. **Seen before (639, 640), so not blind:** MLB's man on second alone goes on 95 of 100 balls behind him, 46 in front; thrown at on 5.5 of 100 goes, out on 90 of 100 throws; by who has it: second 98, first 99, pitcher 72, short 60, third 26; 78 outs a season. In 640, ask + start came back within .04 s at third.
**Read before this was written:** the whole of `groundBall`, `arrive`, `offense` (part 3 asks for it), and Savant's lead page's columns. No season of mine and no row of MLB's.

## Part 1. The control
**The reader is 640's (`lib640.py`), at third only, with three named changes:**
1. *The mend the brief names:* the start is held (0 in the fit, not fitted).
2. **Each runner's own lead goes into the seconds:** feet at contact is a column the reader learns with. Ours: `s0` as the game has it. MLB's: Savant's lead at release off second for runners who held (`runner_moved=Hold`, target third, his own season, weighted over his clubs) + the same 2.3 ft walk; the league's own middle that season where he has none.
3. **How sure the runner must be (`d`) may differ by who has the ball** (pitcher, first, second, third, short): MLB's goes on 98 at second and 26 at third (639), so one number for all can't fit, and a poor fit there could lean on the ask. The control runs with it.

**What is measured of the start (550):** the lead at release is Savant's. **The walk from release to contact isn't published:** 2.3 ft is 550's own estimate between 1.2 and 3.0. That Savant's "secondary lead" is taken at release is also 550's reading. How fast he moves at contact (5 ft/s) isn't measured either.

🚩 **Found before the control ran: 640's `ours()` wrote the season's seed over the ball's y** (two columns had one name), so its reader never saw how deep the ball was had. Mine does. *That is a mend of a fault, not the brief's one mend.* How much sharper it makes the seconds is printed beside the control.
*Also before it ran: second and short apart in point 3 (first written as one, "middle"), and the fit climbs by Fisher scoring, not a simplex.*

**Rows:** second alone (`occ` 2), under two out, low balls an infielder had, no errors, thin-air parks out, as 640. Sets are drawn at MLB's size.
**Gate (the brief's, in numbers):** in each of six rows the ask within two of its errors of the truth and its error .5 s or less; planted rows also have the mean of ten draws within .05 s.
- *Planted, on `nearR`'s recorded plays:* ask .32 and ask .12, with the runner going at a rate and by the race: four rows.
- *As played:* `hbfw` and `nearR`, true ask .12.
**Beside the gate, not in it (named now):** the same planted rows with a fielder who never looks at him 70 times of 100, which is nearer MLB's 5.5 thrown at. If they fail, an ask read from MLB with a large "never looks" is reported as not read, whatever the gate says.
**The shift:** each planted and played row again with the held start 2 ft out either way; the ask's move is carried into the error. The error of the ask: over the plays (curvature), over the seasons, and the shift: the largest.

**Told (chance):** the four planted rows pass, 3 in 4. `nearR` passes, 3 in 4. `hbfw` passes, 1 in 2 (few throws: 9 outs a season, and errors large). The rows with "never" .7: 1 in 2. 2 ft moves the ask by .06 to .09 s, the other way about (he starts nearer, he asks less), 4 in 5.

## Part 2. MLB's ask at third (read only if part 1 passes)
**Outs at third are not all throws at him.** Retrosheet's codes name every hand on the ball, so I part them first: (a) the infielder's first throw goes to the man covering third, or he carries it there or tags him himself; (b) the out at first is made and the first baseman throws across; (c) a rundown by way of second or short. **Only (a) is an answer to what the infielder asks.** 639 and 640 counted all three as "thrown at". *A double play that starts with him counts as (a).*
**Told:** (a) is 60 to 85 of 100 outs at third with second alone (3 in 5); (b) under 25 (2 in 3).
**The curve:** of 100 who go, thrown at by seconds to spare as our clock has them: under 5 where the ball loses by any time, rising to under 50 even past .5 s (3 in 5): **MLB's infielder mostly doesn't look.** So: "never looks" .5 to .9 (3 in 5), ask .1 to .5 s with an error of .1 or more (3 in 5). Each year's ask within two errors of the others (3 in 4).
- By who has it: first and second base hardly ever, with time to spare; short, third and pitcher do (3 in 4).
- Third taken: outs at third 1 to 2.5 of 100; the ask there not readable (3 in 4), since the words don't say at whom an all-safe choice was thrown.
- Throws nobody wrote down: a throw to third too late is scored a choice only if the batter could have been out. If a third of late throws are missing, the ask falls by under .1 s (1 in 2).

## Part 3. Our man on second (our own plays, no reader)
From the code, before any season is opened: he goes if `est > B.dare`, where `est` is the throw **straight to third by whoever has it**, less his own run, with his error; nothing asks whether that fielder would throw there. So I expect **no hidden rule on a ball behind him: the race itself holds him, because he answers a throw MLB's fielder doesn't make.**
- Of his holds on balls to first and second base: `est` under .08 on all of them with third empty (certain, by the line); true seconds to spare under .08 on 85 to 95 of 100 (3 in 5); the `open` line holds him only with a man on third.
- What he had: the throw beats him by .1 to .3 s at the middle hold (3 in 5).
- Of the pieces: his start (19.5 ft) and his read (.2 s) can't close it at 98 of 100: with 8 ft more he goes on under 85 of 100 (3 in 5).
- In front, level overall and not cell by cell: too often to third base and in the hole, too seldom up the middle (4 in 5).

## Part 4. The candidate: written here before it is played, once parts 1 to 3 have their numbers.

## Part 2, read (`out/curve641.txt`), and the one mend (written after that reading, before the mend's control ran)
**Read:** ask -.04 s, but 84 of 100 "never look", the fit misses (452 of 247), and the row beside the gate nearest this (goes by the race, never .7) had failed. **By the rule above the ask is not read.** The reason is plain in the curve: with the ball there in time, first and second base throw at him on 1 of 157, short on 1 in 4. One share for all can't hold that.
**The named mend: how often he's looked at, by who has the ball** (five shares for one). Nothing else.
**Its control, at MLB's own regime:** our plays (`nearR`), the runner's five `d` and `j` as just read from MLB, shares never looked at .85 pitcher, .99 first, .99 second, .85 third, .6 short; ask 0, .12 and .32; race .07, top .95; MLB's size; ten draws each. Read two ways: **(i)** every throw told; **(ii)** outs only: a throw that got nobody is hidden, as a scorer hides it in a hit (race and top then held at the planted values, since outs alone can't give them). Gate as in part 1: each within two errors, its error .5 s or less, mean of ten within .05 s. The ask on MLB is read only the way whose three rows pass.
**What a throw nobody wrote down can do:** the words tell 9 throws at him that got nobody beside 143 outs. If (ii) passes and (i) and (ii) differ on MLB by over .1 s, the ask is a range, not a number.
**Told:** (i) passes, 1 in 2 (some 200 throws in a set). (ii) passes, 1 in 4: I expect ask 0 and .12 not told apart. The MLB fit's misfit falls under 1.5 a degree, 1 in 2. Part 4 is reached, 1 in 5.

## Part 4. The candidate `second`, before it is built or played
**Is it open?** Part 1 passed; part 2's ask is read by the way whose control passed: **.04 s, error .25 (the 2 ft), each year -.39 0 -.07**; part 3 names one cause. So yes. *The error is wide; .12, the game's own, is inside it.*
**What it is** (`arms/second.json`, lever `BALL.second` on the scratch copy): how sure he must be depends on who has the ball (first, second: he goes; pitcher: nearly always; short: about even; third: only with 1.5 s) with his own error 1.58 s, all as the reader gives them for MLB; the fielder looks at him 12, 2, 2, 31, 34 times of 100 (pitcher, first, second, third, short), and then asks .04 s, spread .41. **No size is fitted to an out or a total.** *His error of 1.58 s isn't eyesight: it says the race as our clock has it explains little of when MLB's man goes.*
**Paper, on our recorded plays:** second alone: held 33, up 64, out 2.7; goes 71 98 97 23 55 by who (MLB 73 98 98 24 60); thrown at 5.3 of 100 who go; 46 outs.
🚩 **Two gates can't be reached as the brief writes them, and I say so before playing:**
1. *Second and third, one out:* he can go only if the man on third does, and that man isn't to be touched. Ours goes on 56 of 100, MLB's on 83, so the man on second can't pass 56 (paper: 41); MLB 67.
2. *Outs at third, 78:* 22 of those are rundowns and relays after the out at first (Retrosheet), which our game doesn't have. The infielder's own are 56. I read both.
**So no sheet can come of it as the gates stand.** I play the build seeds all the same, `hbfw` beside it, because the rest (second alone, thrown at, double plays, hits, runs) is what a ruling needs. **The judged seeds 639 to 642 stay shut unless every gate but these two passes on 635 to 638;** if so they're opened once, and those two are read as they are.
**Told:** second alone, both cells within 8 (4 in 5); by who, within 10 in five of five (3 in 4); thrown at 4 to 7 (3 in 4); outs at third 40 to 60 (3 in 5); 628a's gates and A and B all pass where `hbfw` passes (4 in 5); double plays unmoved, within 1 (3 in 4); runs +.00 to +.04 a team-game (3 in 5); wild pitches unmoved (certain but for luck).

**Build seeds, read (`out/beside-build.txt`, `out/gates-build.txt`):** every gate passes but the two named above. Nothing in the arm is changed. So 639 to 642 are played, their hashes pushed unread, and read once. **Told:** the same two miss; outs at third 42 to 54; the other three cells within 8; of the A and B rows, one or none misses by luck.
