# 7b2f33 (702): plan, written before any season's rows are read
Checksums replayed on `c31`, rebuilt from nothing: none `7aa3cff8`, `t7b` `8ab20ae1`, `t8` `f9ba6827`. Code read whole on `c31`: `groundBall`, `arrive`, `clockRun`, `runTime`, `safeBy`, where `offense` makes a runner (speed, read, lead, start), `game.js`'s play check and its rule for voided runs.

## The lever table
| Lever | The one measure that pins it | Where it acts (read in the code) |
|---|---|---|
| (A) `BALL.two.know` = k | went to second by the runner's sprint, fast less slow third, the four, three speed bands (-9.2, -6.7, -7.4) | The choice compares a margin (the runner's seconds to second, `arrive`, less the ball's) with the bar. With k that margin is worked out again for a runner whose sprint is 27.5 + k x (his own less 27.5) ft/s (27.5 is `RUN.speed`, the code's average and Savant's median); his break (`read`), lead, walk-off and head start are his own. Used only for that comparison. The margin the race is drawn on (`safeBy`), the relay and every runner's track keep his true time. No draw |
| (B) `BALL.two.bar.sd` | the same three slopes | Already in the code since 700 (form (d) used it with a flat bar): one normal draw, seconds, added to the bar at each ball. The same thing as an error on the whole race as he sees it |
| `BALL.two.bar` `at`, `feet` | the six rows of 700 (second, third, short; under 75, 75 to 90) | the same comparison: a force at second, second, third or short with the ball, under two outs, in every state |
| `BALL.two.fail` | out at second of 100 gone, the four (96.0) | after the race says out, on fed balls, under two outs; no relay |
| Not levers | | first base's, the pitcher's and the catcher's bars; feed; pivot; turn; the runner; misplays; the bat |

**The table and the code agree, so no question to the architect.** Three things it leaves open, settled here (Claude's defaults):
1. **Who:** second, third and short only. First base's bar isn't a lever, and it already holds a spread of its own fitted with it. The slopes are the four's (as the brief's), with first's plays left as they are played. So first is in the slopes but can't be moved.
2. **Under two outs only:** with two outs the code takes the larger margin and asks no bar. It stays on the true race.
3. **The scoring (700a)** is a rule, not a number: `BALL.two.lostFC`, off by default. A force at second lost in the race is a fielder's choice when the ball would have beaten the batter to first (the code's own margin there above 0), else a single as now. Any fielder, any outs, every state: the ruling names no man. It does move the pitcher's hits, so that guard is read with it in mind.

## The forms and the choice
- Paper: `t8`'s own balls, each replayed with the lever (the lever changes nothing before the choice). First checked: replayed at `t8`'s own numbers it must give back the played choice.
- Each form has three numbers (its own, `at`, `feet`), fitted together on nine rows: the six levels and the three slopes. Misfit = the sum of ((ours less MLB) / error)^2, error = both counts'. **The lower misfit wins; within 2 of each other, (A),** since it has a cause and adds no luck.
- No third form. I looked: the runner's `read` and lead are the code's only other differences between runners, and both come from Baserunning, not sprint. A share of both (A) and (B) would be two numbers; the brief gives one.
- Also printed for both forms, not used in the choice: each third's level and the out at second by third.
- Then `fail` on paper, so the four's out at second is 96.0, true races and chosen bar in. One pass. If the race's own losses already pass 4.0 of 100, `fail` is 0 and I say so.

## The play
`t9` once on 631 to 634, beside `t8` and `t8`'s own null pair `t8n` (`BALL.nil`: one draw more). A second round only if one of the ten pinned rows is past two errors, then only the numbers, never the form; and not if the paper's refit gains less than 2 of misfit (then it is the seasons' luck).

## The reading's rules
Off MLB: past two errors. MOVED: past two errors from `t8` and past the null shift. First only, under two outs, launch under 10, as 700; runner's cuts 26.7 and 28.0 ft/s on both sides. "Flat" = each group inside two errors of MLB's. Batter's thirds: MLB's own cuts of seconds to first for MLB's, ours by our own thirds of the batter's time. Every reader prints balls in play a game, ours and MLB's, first.

## Told beforehand (mine; what would overturn each)
1. (A) wins: 4 in 5.
2. k comes out between .25 and .50: 3 in 5.
3. Neither form gets all three slopes within 3 of 100 on paper; (A) leaves one over: 2 in 5.
4. `fail` falls to .025 to .038, as lost races make up part of the 4.0: 3 in 5.
5. Out at second then falls with the runner's sprint: fast less slow -2 or more (MLB -.6): 7 in 10.
6. At 90 mph up for the three, went rises by less than 1.5 from 78.8: 3 in 5. Most of that hole is misplays and balls with no race.
7. Races lost at second reach 1.0 to 2.5 of 100 gone (`t8` .26), and nine of ten or more are a fielder's choice: 3 in 5.
