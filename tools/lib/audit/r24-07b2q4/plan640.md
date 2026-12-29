# 7b2q5: what the infielder asks and where the runner starts. The reader, its rules and what I expect, before anything is read (Dec 29, 2026)
Brief: `docs/overhaul/r24/07b2q5-ask-and-start.md`. Nothing in `js/` or `tools/tests`. **Seen before (639), so not blind:** thrown at 28 of 100 at home, 5.5 at third (man on second alone); put out on 69 and 90 of 100 throws; by who has it; the infield's place.

## The reader
- **Seconds to spare, F:** the runner's arrival less the ball's, the tag in it, at the base he'd go to. Above 0 the throw beats him. Ours is written by a new recorder (scratch copy) for every man not forced, whether he goes or not, and again with his start 8 ft nearer the next base.
- **F read, f:** what MLB's files also hold (who has it, the 15 ft cell where he has it, speed, launch, bat side, the men's sprint speeds), by 623's quadratic a fielder, learned on our plays (all four arms of 639, so the drawn-in infield is in it) and read on seasons it wasn't learned on.
- **Noise put into ours first:** infielders' places to the 15 ft grid; the pitcher's and catcher's place blurred as the written place is off for infielders in MLB's own files; launch in whole degrees, speed off the bat in .1; the runner's sprint speed blurred by .6 ft/s *(Claude's default: no file gives the play's own)*.
- **The fit, on counts by f (and by who has it): held; went, not thrown at; thrown at and safe; put out.** On our plays in the same cell, with their true F: he goes if -F + start + his error (spread j) beats d; the fielder throws if F - start beats the ask (spread s), but never looks on a share L; the throw gets him by a logistic of F - start with width w, at most C of 100. **start** is seconds earlier than our runner. All fitted together, since a runner who picks his balls bends both other curves.
- **Rows:** 639's plays, bunts out by the codes, errors out on both sides, under two out. A play the inning ended on: he went, no throw. MLB "thrown at": put out at the next base, or all safe on a choice.

## What "start" can and can't mean
It is **all** of the difference between MLB's clock and ours on that race: his lead, his break, our fielder's hands and arm, the catcher's tag. **A witness:** the force at home with the bases full, where MLB's runner has to go: the same reader, no choice of his. If the start read there is the same size, it is the clock and not the lead of a man who isn't forced.

## The controls and the gate (set now)
On plays the reader wasn't learned on, with the noise in:
1. `hbfw` as played: ask .12, start 0, d .08.
2. `nearR` as played (he goes at a rate): ask .12, start 0.
3. Planted on `nearR`'s recorded plays, by the fit's own kind of draw from the true seconds: ask .32; start 8 ft; both. The same three with him going by the race (d and j free), since MLB's does.
**Passes:** ask and start each within two of its errors of the truth in every one; and over ten draws of the planted ones the mean is within .05 s of the truth, so a wide error can't pass it. Errors: from the likelihood's curvature, beside the four seasons apart; the larger. **One named mend if it fails, then stop.**

## Told (chance)
1. Controls 1 and 2 pass (2 in 3). Planted ask alone and start alone pass (3 in 5); both together (1 in 2). *If one fails I expect the start, hidden behind w and C.*
2. F read against F true: off by .15 to .25 s a play.
3. MLB at home: ask .25 to .6 s, spread .3 or more (3 in 5). At third, man on second alone: mostly "never looks": L over .7 (1 in 2), not a large ask.
4. MLB's start at home .15 to .4 s earlier than ours, 4 to 11 ft (3 in 5). At third .0 to .3.
5. MLB's race is wider than ours: w twice ours or more (3 in 5); C 85 to 95 of 100.
6. In against back: the same start within two errors (1 in 2); a smaller ask in (3 in 5).
7. The force at home gives a start under .15 s (1 in 2).
8. Our man on second holding on a ball behind him: his error isn't it; he has under .08 s to spare on more than half of those (3 in 5). By name: the start (1 in 2).
9. Every number comes with its control met: 2 in 5. A sheet: 1 in 8.
