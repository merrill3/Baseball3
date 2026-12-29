# 7b2r7: the runner behind the lead tags up. Told first (report 635)
**A slip of mine, found before anything was read:** 634 said the runner behind goes on 78.9 and 80.3 of 100 flies where the lead made it. Those are how often the *lead* made it (`r24-07b2r6/out/extra.txt`). Of flies where the lead made it, the runner behind went on 42.1/78.9 = 53 and 36.7/80.3 = 46. The brief carries my slip.

**Seen already, so not told:** both moved, by state (second and third 42.1, full 36.7, first and third 8.9, first and second 3.3 of 100 flies); the runner behind almost never goes when the lead stays; ours 0.

## Part 2, MLB (`behind.py`). Outfield catches, under two out, two or more on; Denver out; doubled off kept apart
**What can't be read:** where a throw went, but for outs and errors in the words. Savant's throw list has mph and no base. "Cut" and "held" only where the words say so.
- Behind him from second, lead scored: goes 60 of 100 to right, 60 to center, 35 to left; under 40 of 100 with none out in left (6 in 10).
- Rises with depth: from about 20 of 100 under 260 ft to 80 over 340 (7 in 10). One out against none: fewer with one out, by 10 or more (6 in 10).
- Faster runners more: slowest fifth 40, fastest 65 (6 in 10). Score and inning: little (within 8 of 100; 6 in 10).
- His outs: under 2 of 100 tries (7 in 10). The defense chooses him over the lead on under 1 of 100 (7 in 10).
- From first with the lead going home from third: 10 of 100, and mostly on deep balls (6 in 10).

## Part 3, what our clock would have him do
- Control: our own lead runner through the same reading gives our tries back within 1 of 100, and a planted .10 s comes back within .03.
- MLB's runner on second behind a lead going home, by the built rule for a lone man on second at the same ball: tells 30 to 40 of 100 where MLB's go 53 and 46; so he goes **more** than the clock says, for the throw goes home (6 in 10). In seconds: he asks .2 to .4 s less than a lone man (5 in 10).
- From first: the clock (a lone man on first never tags in our game) has no measured ask to second, so it's read in seconds only.
**Came, part 2:** he goes on 54.3 (1.7) [2nd & 3rd] and 46.7 (1.6) [full] of flies where the lead made it; 1 or 0 where the lead stayed. Right 81 and 71, center 51 and 50, left 25 and 18: *right and left further apart than told.* Depth isn't a rise but a trough: lowest at 290 to 320 ft (34, 27), highest over 350 (86, 81). *Wrong.* One out against none: level at 2nd & 3rd, 9 fewer when full. *Mostly wrong.* Speed 51 to 57 and 41 to 51: *weaker than told.* Score and inning: little, right. Outs 17 of 920 tries: right. **The defense gets him over the lead on 17 of about 1,840 flies: right.** From first behind a man on third 12.2 (1.0), highest on short balls (30 under 260 ft), not deep: *wrong.*

## Part 3, how it is read (`behclock.py`; told before it is run)
His seconds to spare at his base if the throw came straight there (the built clock: `flygeo` with turn .45), and a curve: he goes when seconds + error (sd w) are over his ask. Fitted on the plays: ask a and width w.
- **Controls:** (1) our own lone men on second: the fitted ask within .03 s of what the game asks; (2) the same with .10 s planted in our goes: comes back within .03; (3) MLB's lone men on second: within .06 of the built ask (it was fitted there, so this is a check of the join).
- **Told:** behind a lead who goes home he asks .3 s less than a lone man (sign: 8 in 10; size within .15: 4 in 10). At the same seconds at third he goes more the closer the lead's race at home is (6 in 10). With seconds at third and at home both in, field and depth add little: left, center and right told within 6 of 100 each (5 in 10).
- From first: no built ask. Told: he asks .2 s more than a man going from second to third, for second is worth less (5 in 10).
**The one mend to the reader:** controls 1 and 2 passed (+.019; .104), control 3 failed (+.073 (.012), allowed .06). It lacked 632's sized number: with one out a man on second asks .17 s more. Put into MLB's ask (not ours, whose game hasn't it). If control 3 still fails, part 3 stops.
**Came, part 3 (`out/clock2.txt`):** the mended control 3 passed (-.033). He asks .25 s less with none out and .43 less with one out than a lone man: *right in sign, near in size.* The closer the lead's race at home, the more he goes: .48 (.03) s of ask for each second the lead has to spare, .49 .53 .42 by year: *right.* Left, center, right told 21, 52, 74 (made 21, 51, 76): *right.* Depth is not all told: under 260 ft 56 made, 36 told; 290 to 320 ft 30 made, 43 told.
**A lone man's own rule would send him on 35 of 100; he goes on 50.**

## Part 3b (`noise.py`; told before it is run)
- **Control 4, before the .48 is used:** a rule planted on our own flies (ask -.27, .48 a second at home, one out -.20), read through noise that gives our lone man MLB's width (.55): (a) the catch moved, (b) seconds nobody saw, his alone. Told: .48 comes back within .08 under both (6 in 10); if not, the planted size that reads .48 is the one to use, and if (a) and (b) ask for sizes more than .15 apart, the size isn't known.
- **From first,** seconds at second on a throw straight there, the lead's seconds beside: told he asks more than the built .14 s, by .5 s or more (6 in 10); the lead's seconds matter with a man on third (5 in 10).
- **Our own flies under the rule,** by state, field and outs, where the lead goes: told within 6 of 100 of MLB's in both states, within 10 in each field (5 in 10).
**Came, part 3b:** control 4 **failed**: .48 planted reads .59 (the catch moved 24 ft) or .18 (seconds unseen); what reads .48 is .31 or .68, further apart than .15. **So .48 isn't used, nor the ask beside it.** That he asks less than a lone man, and goes more on a close race at home, stands as a direction only.
**From first:** no reading (the fits don't settle; goes hardly follow his seconds: 19 6 7 26 of 100). No number is taken for him.

## Part 3c, the one mend (`cellfit.py`; told before it is run)
What the reader lacked: MLB's seconds carry noise, so they can't stand in the fit. Mend: MLB's side is counts alone (field x depth x outs, and state), our flies give the exact seconds in each cell, and the rule's three numbers (a: less asked than a lone man; c: ask for each second the lead has to spare; one: more or less with one out) are those that give MLB's counts. His error is the game's (.23).
- **Control:** the rule planted on half our flies, as many as MLB's (1,832), their depth blurred by 24 ft, read by the other half: a, c and one back within two errors, c within .10, in eight draws' mean. If it fails, part 3 has no size and parts 6 and 7 aren't done.
- **Told:** passes (6 in 10). c .3 to .7, a -.2 to -.4. Cells fit but for under 260 ft (3 cells of 24 over two errors).
- Then the three years apart, and 2024-25 read on 2026.
**Came, part 3c:** the control **failed**: c planted .5, .2 and 0 comes back .66, .48 and .39. The mend is spent. **The runner behind has no size: no rule is built, arm three isn't played.**

## Part 6, what can still be read: `hbf` and `hbm` (`hbf` with 632's two sized mends: one3 .17, legs .05), 623 to 626. 627 to 630 stay unopened
- **Told:** a man on second with one out goes 6 to 9 fewer of 100 (MLB is under ours there; 8 in 10); none out unmoved. Home: slowest fifth more, fastest fewer by 1 to 3 of 100, all within 1 (7 in 10); outs at home within .4 (7 in 10). Every A gate that `hbf` meets, `hbm` meets (6 in 10). No B gate moves by two errors (8 in 10). Runs within .03 a team-game (7 in 10).
**Came, part 6:** third with one out 33.3 to 27.6 (MLB 26.6): *right*, none out unmoved: *right*. Home: slowest +4.3, fastest -3.8: *more than told*; outs at home 2.5 to 2.4: *right*. Gates kept: *right*. Runs -.046 (.019): *wrong* (told within .03).
