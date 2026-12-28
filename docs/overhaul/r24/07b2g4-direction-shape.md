# Step 7b2g4: the direction's shape (paper; nothing in `js/`)

**For:** the bat session (`claude/r24-07b2g1b`). **Report:** `state.md` section 610 (two hashes). **Based on:** docs version 561; 595a, 596 part F, 598, 598b, 605, 605a, 604a. Base `tools/lib/audit/r24-07b2r5i/arms/g8.json`.

## Why
Today's infield sits near MLB in our seasons because two faults cancel (605a): its legs are a little too long (182 of 1,000 low balls through on MLB's own balls; MLB 194) and **the working bat sends too many low balls near the middle and too few by the lines** (+16). The infield session measured the bat's part (598b): moving our low balls to MLB's middle changes nothing (220 to 222 through on the bench's model), to MLB's spread too nothing (224), **onto MLB's whole shape 207.** It is the shape inside the spread, on balls 85 mph up. 596 named three parts of the bat's direction on hard low balls (the bat 1.4 degrees, off-center .7, the steer rule 1.5), a steer scatter of 10.1 degrees against 8.0, and a timing slope of .81 against .95 (right against left).

## Tell first (pushed before any fit or season): what you expect for each part.

## Parts
1. **The ruler, with its controls first (594a):** direction of balls in play by 5 degrees, by hand, by launch band (under 9.5 as MLB writes it: ours rounded to the nearest whole degree first, 602b; 10 to 25; over 25) and speed band (under 85, 85 to 95, 95 up), ours less MLB's, **2024, 2025, 2026 each alone.** Controls: ours against ours with other luck reads 0; a known change (one you put in: a shift of 2 degrees, and a known change of shape with the middle and spread held) reads as itself. Say what error MLB's written direction has (it is worked from the place the ball was fielded: 2026 notes) and what that does to the shape.
2. **Where the shape's fault comes from:** by pitch kind, side and height of the pitch, early and late, the hitter's own lean, off-center, the steer rule's leftover. Which of 596's three parts makes "too many just left and right of second, too few by both lines"? The spread between hitters (direction 4.10 against MLB's 3.91) and its 10 25 50 75 90 beside it: **a shape mended by making hitters more alike is not a mend.**
3. **A candidate, if the cause is found:** the smallest change (name each word and where its number is measured; a guess is never an input), fitted on even games of 2024-25, read on odd games and on 2026. **Judged on:** the shape by 5 degrees on hard low balls, both hands, each year; the 60 pair gates of m9's sheet (none new failing; say which of the 8 that fail move); hitters' spreads (direction, climb, misses, exit, launch) no worse; launch by direction together (598: each alone is right within 1, together 3 of 1,000).
4. **Seasons, scratch seeds 104 to 107,** `g8` against the candidate: the same rows, and low balls through, outs and infield hits **told before as going the wrong way** (about 182 to 185 through with today's legs: that is the pair opening, not a failure). Push the candidate's arm and scratch patch so the infield session can read its balls on the bench's model once.
5. **The launch edge on your own readers** (asked in 598a's note, not in 604): which gated rows of the bat's sheets are cut on launch against MLB's whole degrees, what each reads with ours rounded first, and any that changes sides.

## What could cancel (name what you find)
The middle against the shape; pulled against the other way by hand; hard balls against soft; the bat's direction against the place the ball is met along the bat (604's `mD` reads it).

## Rules
Paper only; nothing in `js/` (a scratch copy for the candidate; lever-off proof `7aa3cff8`; `g8` `eb4c1a9b`). Don't play seeds 449 to 452, 561 to 566, or 573 up. No sheet in this step: end with what a sheet would hold and whether, in your sandbox, every gate is reached at once. Montreal out. Whole spreads beside every middle. Commit and push often; leave `docs/plan.md` alone; merge nothing; no pull request.

## Report (section 610)
Told and got; the tables; your own decisions; what isn't verified. Message the architect in eight lines or fewer.
