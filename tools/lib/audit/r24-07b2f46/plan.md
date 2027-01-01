# 7b2f46 (715): plan, written before any MLB row of this step or any row of ours was read
**Seen before this was written:** the brief; 713, 713a, 710 (parts 1, 2), 644 (1 to 3); 713's scripts and the top of its `out/fit.txt`; in the copy's `ball.js`, whole: `caughtBall`, `cover`, `toBase`, `backTime`. **So the architect's first line is not blind for anyone who read 644:** it already has, off second on liners at an infielder (by the words' name "liner", not by launch), first taken 271 of 1,000 and empty 134, with no errors given. This step counts it by launch, with errors, by year and by who caught it. I score the line but it is no surprise either way.

## What `cover` does (read whole)
`t = toBase(fd, b) - fd.react * .5`, and `toBase` is `fd.react + runTime(distance from his spot to the bag, his speed, from a stand)`. So he starts **half a reaction AFTER contact**, not at contact less half a reaction. It is the same on every play, whatever the ball does; nothing in it waits for the catch. He runs to the bag itself (no 2 ft off, as the fielder's own foot has). Of those who cover the bag (first: 1B, 2B, P; second: SS, 2B; third: 3B, SS), not the man who caught it, the soonest.

## Chance, count, error (713's and 710's)
Caught in the air by the pitcher or an infielder, launch under 25, under two outs, no bunts, high parks and Coors' out. A chance is **one runner on one base**. Doubled off: out at the base he held, on a play that made two (MLB), or the play's own result (ours). Error: the larger of the binomial and the years' (seasons') spread over root n. **Forced:** the man on first always; on second with first taken; on third with the bases full.

## Part 1's rule
- **The split shows** if, for the man on second, all under 25 degrees, first taken less first empty is past two errors (the two errors squared, summed, rooted). By launch, by year, by who caught it: printed beside. Under 30 chances printed, not ruled on.
- **Not the same as "it is the force":** with first taken the middle infielders stand at double-play depth, nearer second, and the mix of who caught it can differ. So I also print the gap held level: cells of launch (two) by who caught it (pitcher, corners, middle), each cell's gap weighted by its chances in both states together. If under half of the raw gap is left I say the split isn't shown to be the runner. The stop-or-go for part 3 stays the raw one, as the brief has it.
- **A test of the other reading, MLB only:** the same gap by who caught it, when the catcher of the ball is a corner man or the pitcher (a throw to a covering man) and when it is a middle man.
- The man on third: bases full less not, the same rule, alone.

## Part 2's rule
`t14`'s seasons, replayed with one more recorder (S46: the throw's release, its flight, the covering man's seconds from contact, his reaction, who he is; draws nothing, checksum shown). Paper B: `after` -.08, `sure` 1.10, 713's other settings (look .6, tag .12). Each runner's chance alone, as 713's by-base table. First the check: 65.5 and 47.2 off second, 19.0 and 7.3 off first must come back.
**What the ball waits for:** own foot if it is sooner than the throw with its covering man; otherwise the man if he is later than the throw, otherwise the throw. **At the bag before the catch:** the covering man's seconds from contact less than the catch's.

## Part 3 (only if part 1's split is past two errors)
Form: `min(catch + after_f or after_u, sure)`, never before .15 s after contact; grids -.4 to 1.0 by .04, `sure` .9 to 2.0 by .1 and none. **Set, not fitted:** no tag seconds on any doubling off; the covering man starts at the later of the catch and half a reaction after contact; all else 713's.
**Pins:** doubled off of 100 runners, forced and unforced apart, by MLB's seconds in the air (644's way): **under .8, .8 to 1.2, 1.2 up.** A band with under 60 of MLB's chances in a group is joined with the next. Misfit: gap over its error, squared, summed.
**Stop:** either reaction under 0 or over .6. Then I say so and fit nothing else. A number at the end of its grid is no fit.
**Unfitted test:** by base and launch (six cells), second by first taken or empty, and by who caught it: within two errors or not.
**Seen in 713, not mended here:** MLB's worked-out seconds run long past the fielder; I print the fit to the fielder's mark beside it only if there is room.

## Part 4 (only if the split doesn't show): as the brief.

## Told beforehand (mine)
1. The split at second is past two errors: 9 in 10 (644 was read). 2. Held level by launch and man, over half of it is left: 3 in 5. 3. Third's split is within two errors: 3 in 5. 4. Our covering man is at second before the catch on **under 1 in 10** of these balls (from the code: some 2 s of running against a catch at about 1 s): 4 in 5. 5. At second the ball waits for the covering man, not the throw, on over half: 7 in 10. 6. Part 3 trips the stop rule, and by a reaction **over** .6 (a man who starts at the catch is some .8 s later): 1 in 2. 7. On paper B the pitcher's catches are the widest miss at second by who caught it: 2 in 5.
