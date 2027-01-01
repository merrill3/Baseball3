# 7b2f38b (707b): plan. Written before any season's row is read (t12b and its null are played, not read)
Base `t12b` (`3cf0d972`), null `t12bn` (`BALL.nil`), new `t13`. Seasons 631 to 634.

## The settings (MLB's counts, `../r24-07b2f38/HANDOFF.md`), where each acts (read from `resolve`'s ground play in `ball.js`, whole; `checkPlay`, `finishPlay`, `earnedStep` in `game.js`; `errorPlay`)
| Setting | The four; the pitcher | Acts in |
|---|---|---|
| share of failures with an error | .922; .894 | only where the flat failure took an out: the race at second won, a force, under two outs, a FED ball, by 2B, 3B, SS, 1B (`fail`) or P (`failP`). Never the catcher, a carried ball, or a race lost (a plain fielder's choice with nobody out, no error) |
| of those, charged to the man at the bag | .121; .095 | the same; the rest to the man who had the ball. Charged by `play.err`, as the relay's error is: the code stays FC |
| of those, every runner one base more | .280; .500 | the relay's own loop: the runner from first to third, one from second scores. Not built: home from first (5 of 99; 0 of 21) |
| of those, the batter to second | .323; .190 | the same; only if second is empty |
| the code's own wild feed | no draw | where the flat failure acts, before the race. It stays for the catcher, two outs, and throws to first, third and home. Today it sends the runner from first to second only, the batter to second one time in four (never past him) |
| `fail`, `failP` | pinned, see below | the same place as the first row |
| `gamecheck.js` | a fielder's choice with an error may have no out | the copy only; needed at the port |

**Pin (arithmetic, no search):** first only, under two outs, low balls not caught in the air, `t12b` and `t12bn` pooled: `f = 1 - (target x gone - outs he carried) / (fed outs + fed failures)`; targets 96.0 (the four together) and 90.5 (the pitcher). The folded wild feeds are taken to win and lose races as the other feeds do.
**A limit told now:** the .922 is MLB's share of ALL its failures; ours also loses some races with no error. So ours' share with an error comes out a little under .922. Not corrected: the brief sets the settings straight from the counts.
**Round two** only if an out-at-second row (the four; the pitcher) of `t13` is past two errors from its target.

## Each reading's rule
- Every reader prints its balls in play a game beside MLB's first. `*`: past two errors (MLB's and ours together) from MLB. **MOVED:** `t13` past two errors from `t12b` AND past the null pair's shift.
- **Errors of 100 balls had, by man:** low balls, all states. MLB as 707 (the man who had it when the event column says error, plus the man the words charge). Ours: the man who had it when the code is an error's, plus the infielder `play.err` charges. Raw counts on both sides, no reweighting. Count A: all of MLB's kinds. Count B: MLB's without "on hits" and "other". Printed by kind.
- **Runner on third or home after a failed feed:** first only, under two outs, went to second, nobody out; ours counts the plain failures and lost races too. Not a free test: the setting nearly fixes it.
- **First and third, nobody out:** of 100 low balls to the four with first only and nobody out: nobody out on the play, the runner from first on third, the batter on first. MLB from the words' flags: event a hit, an error or a fielder's choice, "to 3rd", no score, no "to 2nd".
- **Not to move (item 2):** `read37.py`'s rows with `t12b` in `t11`'s place: out at second of gone by man and feet, by the runner's third (702's cut); went by man; double plays with first only by man; himself of gone under 30 ft; the pitcher's three rows; infield hits. The out at second is pinned, so its rows by man, feet and runner are the spread.
- **Read only:** errors a game (all balls, the box score's E) beside MLB's; runs a team-game.

## Told beforehand (this session)
1. Count A: second, third and short all low past two errors; first base the one that may be inside: 3 in 4. Overturned by any of the three inside. (So the architect's line 1, count A, fails.)
2. Count B: all four inside two errors: 3 in 5. Likeliest to miss: second, high, as ours' relay goes astray 1.12 of 100 for MLB's .70.
3. None of item 2's rows is MOVED: 3 in 5 (over thirty rows are read, so one by luck is likely enough).
4. Runs: on paper under +.01 a team-game; what is played will be the null's noise (about .03 either way), so the architect's line 3 is scored on the paper number too: 9 in 10.
5. First and third, nobody out: `t12b` low past two errors, `t13` inside: 1 in 2.
6. One round is enough: 4 in 5.
