# 7b2f48 (717): plan, written before any row is read on any arm
Measuring only: no lever, no arm, no verdict. Seasons 631 to 634 (spent). Seeds 687 to 690 are not played. Checksums shown first on c40: levers off `7aa3cff8`, `t14` `6b9d2de7` (again with `rec48.js`, which only adds the batter's speed, and draws nothing).
Arms read: `none` (today's game), `t14`; null copies with `BALL.nil` true: `nonen`, `t14n`.

## One frame
MLB: `mlb40()` (709; holds 705's and 699's columns) with `mlb38()`'s man charged and kind (707) and the batter's sprint speed (new column, the sprint page's). Ours: `our40()` with `rec38.js`'s rows and `rec48.js`'s speed. Low balls: launch under 9.5 (MLB's whole degrees, under 10), no bunts, high parks out. One reader, `rows48.py`, makes every row as (counted, out of) on this one frame, so balls shared by rows are known.
- **had**: who ended with it (`end`); off a glove to an outfielder is through (693). **by the bat**: ours weighted to MLB's mix of exit speed and launch (`wb`, lib26).
- **first only**: `FD()` (lib36): first taken only, under two outs, had by pitcher to short, balls caught in the air out of both sides.
- **gone** (went): a play to second; a wild throw is not in ours. Two readers differ for first base: read37 counts his step-then-throw plays as gone in MLB, 714's `M_()` takes them out. **I take 714's** (ours never counts them).
- **Error of a row**: MLB: the larger of sampling and the three years' spread (sd over root 3); ours the same over four seasons (root 4) (`se` in lib26, the readers' own).
- **errors off** = (ours less MLB) / root of both squared.

## Rows (75 judged)
**A (18), by the bat.** Hits of 1,000 low balls in the cell: exit speed under 75, 75 to 90, 90 up, by launch under -10, -10 to 0, 0 up: A1 to A9. Hits in the strip of 1,000 of ALL low balls, direction under -27, -27 to -9, -9 to 9, 9 to 27, 27 up (minus = third base's side; `g`, lib24): A10 to A14. Hits that ended with an infielder (pitcher to short) of 100 low balls, batter's sprint under 26, 26 to 27, 27 to 28, 28 ft/s up: A15 to A18.
**B (5), by the bat.** Hits ended with him of 1,000 low balls: first, second, third, short, pitcher.
**C (16), first only.** Gone of 100 had: first, second, third, short (4); the four by exit speed (3); the four by the runner's speed, MLB's thirds as cuts (`CUTS`, 3). Out at second of 100 gone: first, second, third, short (4). Failed plays of 100 gone, the four (MLB: a fielder's choice with nobody out, as read38; ours: gone, no out made). The runner past second of 100 failed plays, the four.
**D (15), first only.** Double plays (`turn`: 709's count, his step-then-throw in) of 100 had: first, second, third, short, the four (5); the four by exit speed (3). Himself of 100 gone: second, short (2). First base's plays of 100 had (`hisM`, `hisO`): himself one out; feed, one; second first, one; second first, two; himself then second (5).
**E (6), first only.** Pitcher: gone of 100 had; out at second of gone; turned of outs at second; double plays of 100 had. Catcher: gone; double plays. (*The catcher's are few plays; a normal error is rough there.*)
**F (15), raw counts, each of first, second, third, short, pitcher, of 100 low balls had.** Own glove: an error in the event column, charged to him, not "throwing"; ours code E with a misplay (`el`) or any not a throw. Throw: the event column's, "throwing"; ours code E decided as kind 3 with no misplay. The words' kinds ours makes: read38's kinds 1 (the feed) and 2 (out at second made), charged to him. Errors of the event column charged to another man are in neither of the first two.
**G, read only.** Runs a team-game, balls in play a game (`proof`), double plays by man with first and second, first and third, full.

**Overlap with the known misses** (listed in the report): first base's himself by speed → D "himself, one" and "himself then second" by level only; his feed from past 22 ft → D "feed, one"; soft balls near second and 30 to 45 ft → D by exit speed, second's and short's double plays and himself; who has the chop, the pitcher's slow level balls → B pitcher, every "had" of E and F; pick-up feet → none directly; double plays with caught balls in → none (out of both); errors on hits and "other" → none (kinds 3 and 4 left out).

## Part 2, the simulation (seed 717, 100,000 draws)
A right model's errors off are normal with variance 1 (both errors) and correlated. **The correlation is measured, not guessed:** each row is counted over out of on the same frame, so each ball has a known pull on each row; the sum over balls of the products is the rows' covariance, MLB's and ours (`t14`) added. So a ball in several bands or groups is counted as shared, across groups too.
- **Way 1:** errors as known: z from N(0, correlation). **Way 2, as the rule is used:** each of three years and four seasons drawn apart with its own sampling (and, where a row's years spread more than sampling, that extra), the errors worked out again from those seven values by the larger-of rule, then errors off. **Way 3:** independent rows (to show what sharing does).
- **k**: the lower pass rate of ways 1 and 2. All of A to F together 90 in 100 or a little more, "none past three" in it. Start each group at the smallest k with 97 or more by itself; raise the group that gains most until the whole is at 90; if "none past three" alone holds the whole under 90, that is said and the number given for none past 3.5 and 4 too.
- **MLB's years**: each year against the other two's mean. MLB's error = the larger of the two years' sampling and their spread (sd over root 2); the year's = its own sampling. (*Against the spread of all three, a year can't come out past 1.5 errors, so that would be no test.*) The same with sampling only.
- **Null pair**: `t14n` in `t14`'s place against MLB, and `t14n` against `t14` directly.

## Part 3
Mean of squared errors off for each group, `none` and `t14`, with both null copies. Spread: each arm's eight seasons (arm and null copy) split 35 ways into four and four; the sd of the difference of the two halves' number. A difference between two arms is called real past two of those (the larger arm's).

## Told beforehand (mine)
1. `t14` nearer in C, D, E and F; not in A. B nearer by little (1 in 2).
2. All groups together, "at most one in ten past two and none past three": a right model passes about 75 in 100 by way 1; "none past three" alone costs about 15.
3. MLB's years: at least one row past three in the 75 in some year: 3 in 5.
4. `t14` has at least one row past three errors in A and in F; most in C and D inside two.

## Mended before any row was read (proof lines only seen)
"Kind 3" is a fumble AND a wild throw in today's game (3,617 of its 3,621 errors), so F's split as first written can't be read there. **A throw is now: code E, no misplay, and the throw stage reached** (rec28's "batter to first" is filled; in `ball.js` a fumble returns before it). Own glove: every other code E of his. The same rule on both arms. The words' kinds leave out plays already code E (none overlap).
