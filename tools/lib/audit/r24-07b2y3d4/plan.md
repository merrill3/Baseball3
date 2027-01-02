# Step 7b2y3d4 (report 753): the judged play of arm `y8`. The plan, pushed before any of seasons 699 to 702 is played (Jan 2, 2027)
Known beforehand: the brief, `state.md` 751 and 751a, 751's printouts, 747's and 744's readers. This session didn't build `y8`. Nothing under `js/`, `tools/tests` or `r24arch/` is changed.

**Arms:** `joined3`, `joined3n` (`../r24-07b2pt1/arms/`), `y8`, `y8n` (`../r24-07b2y3d3/arms/`). **Seasons:** 699, 700, 701, 702, each arm on all four; each begun once.

## Proof, before any fresh season
1. The repository, seed 7: off `7aa3cff8`, `joined3` `98465d0a`, `y8` `3465cbbb`, `y8n` `8dd628a9`. **Done when this was pushed: all four came back, "all checks passed"**; so did the marked copy for the three arms and `joined3n` (`f953c0ae`).
2. 751's readers as they stand (`read751.py`, `guard751.py`, `rows751.py gb|st`) on 631 to 634 give 751's printed rows back to the digit. If one doesn't: stop, message the architect.
3. My gate reader on the same spent seasons: its chances a draw must be `guard751.txt`'s. Its other numbers there are only a look at whether the gates can be computed.

## The four gates, word for word from 751a, ruling 3
`y8` passes if ALL of:
- **(a) The game is whole:** every game of every arm ends "all checks passed"; the session's first act is the old checksums (`7aa3cff8`, `98465d0a`, `3465cbbb`).
- **(b) As many errors:** at each kind of error draw (fumble, wild throw, feed, missed catch, the two drops), `y8`'s chance a draw is within 3 standard errors of `joined3`'s (errors from the draws themselves, both arms). The sum a season is a read.
- **(c) The drawn endings are the table's:** chi-square of the drawn endings against `y8`'s shares, cells with 5 or more expected, its chance SIMULATED from the table at the same list counts: .02 or more. Steal errors of each of the three classes within 3 standard errors of the lever.
- **(d) Nothing else moved:** on the ground ball's 75 rows and the steal's 30 (737's and 689's readers, errors alike, own throws), `y8` against `joined3` AND against `joined3n`: no more rows past two errors than the null pair (`joined3` against `joined3n`) has, plus two; and no row past three errors against both.

## How each is computed (settled here, before a fresh row)
- **(a)** `rec753.js` puts every game of every season of the four arms (regular, spring, postseason) through `tools/lib/gamecheck.js`'s `check` and `limitCheck`, the two calls behind `gametest.js`'s "all checks passed". Pass: no problem in any game, and every season finished.
- **(b)** Regular games, 751's marks. Chance a draw = the chances summed / the draws. Its standard error = the spread of the chances over the draws / root of the draws (my recorder adds each chance's square). The gap / the two errors joined: within 3 for each of six kinds. The feed is marked before its first draw, as 751 did. Beside it, as a read: what was drawn, and the spread between seasons.
- **(c)** Every game of `y8`'s four seasons. The reviewer's statistic (`ana.py`'s A, `cal.py`'s `obs`): lists and cells with n x share of 5 or more, sum of (got - expected)^2 / expected; 20,000 simulated draws from `y8`'s table at the same list counts (`cal.py`'s multinomial, seed 11); the chance is the share of those at or past ours. Steal: the chances asked that could be given (not barred, game alive), errors against n x lever, error root of n p (1 - p). The reviewers' instrumented copy isn't in the repository, only `rec.js`: `marks753.py` puts the marks in again, and `rec753.js` carries `rec.js`'s logic and its check that the log shows the drawn ending. The marked copy plays the repository's games (checksums above).
- **(d)** 751's `rows751.py`, which runs 737's and 689's readers; the lines "y8 against joined", "y8 against joinedn", "the null pair, joined against joinedn". **The count is taken for the 75 by themselves and for the 30 by themselves**, as 751a quotes them. The two together are printed too; if the two ways judge differently I say so and ask. "No row past three errors against both" is read as: no row that is past three against `joined3` and also past three against `joined3n`. A row past three against one only is printed.
- The judgment: PASS if all four pass, else FAIL. No gate is loosened, re-cut or replaced. If one can't be computed as written: stop and say so.

## The reads (no gate), each beside MLB's and 751's on 631 to 634, each season's own value printed
Cost over the out (whole, the batter's own, a man ahead), bases given, runs on the play, steal errors a season; errors by base state; the man on second home after each drop, under two out and with two out; runs a team-game `y8` less `joined3`, and the null pairs; balls in play a game; the chances' sum a season.

## My told lines
1. (a) passes: no problem in any game.
2. (b) passes, the largest of the six gaps between 1 and 2.5 errors.
3. (c) passes: the simulated chance between .1 and .9; each steal class within 2 errors.
4. (d) passes: on the 75, `y8` 0 to 4 rows against each; on the 30, 0 to 2; none past three against both.
5. The whole judgment: PASS (about 9 in 10, as 751a says).
6. The cost over the out .79 to .82, short of MLB's .833; the batter's own within .015 of .707; a man ahead 1.23 to 1.30.
7. Runs on the play 180 to 205 a season (MLB 283); bases given .115 to .130; steal errors 130 to 155.
8. Errors with a man on first only 13.5 to 16 of 100 (MLB 11.6); second and third 1 to 2 (MLB 3.0).
9. After an outfield drop the man on second is home too often under two out (30 to 55 for 19) and too seldom with two out (65 to 90 for 95); after an infield drop likewise (15 to 45 for 8; 40 to 75 for 84).
10. Runs a team-game, `y8` less `joined3`, within .07 of nought.
