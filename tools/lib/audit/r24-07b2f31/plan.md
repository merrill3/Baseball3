# 7b2f31 (700): plan, written before any season's rows are read
Checksums on `c30` before this: none `7aa3cff8`, `t6` `e4225206`, `t7b` `8ab20ae1`. Code read whole on `c30`: `groundBall`, `cover`, `toBase`, `safeBy`, `infieldStop`, `firstStop`, `reachT`, `fieldAt`, `arrive`; `game.js` `checkPlay`, `inPlay`.

## The lever table
| Lever | The one measure that pins it | Where it acts (read in the code) |
|---|---|---|
| `BALL.two.fail`: a flat chance that a play to second by one of the four gets no out there | out at second of 100 that went, the four, first only taken, under two outs (96.0) | After the race's own draw (`safeBy`) says out, before the relay, so a failed play has no relay. Every state with a force at second, under two outs, his own carry to the bag too. **As the code stands a runner safe at second is scored a single** (`'1B'`, or `'E'` after a misplay), and `game.js` refuses `'FC'` with no out; MLB calls 384 of 388 a fielder's choice. Asked the architect; my pick is `'FC'` with no out, in the scratch copy's `game.js` too |
| `BALL.two.bar`: second's, third's and short's bar for a force at second, two numbers at most | went to second of 100, by man (second, third, short), under 75 and 75 to 90 mph: six rows | `askAt`, for b = 2 and a force, under two outs, in every state (so also with first and second, or first and third taken). Not in the race: the throw, feed, turn and relay are as they were. Home and third keep .12. What he doesn't send to second goes to first or nowhere, so it also moves outs at first, infield hits and double plays |
| **Not levers** | | first base's bar; the pitcher's; the catcher's; feed speed; pivot; turn; the runner; misplays; the bat |

## The forms (paper: `t7b`'s own balls, each replayed with the bar; exact but for the draws, as the bar changes nothing in the race)
- (a) `at`: one flat bar. One number.
- (b) `at` + `feet` x the throw's feet / 10. Two.
- (c) `at` + `away` x his speed away from second as he gets the ball (ft/s, never under 0). The code keeps no speed: I work it out as sqrt(2 x accel x feet run) up to his top speed, 0 if he was there .1 s or more early, times the cosine of his run against the line away from second. Two.
- (d) `at` with a normal spread `sd` at each ball: what the code already does for first and the pitcher (`W.pick.at`), so it is a form it offers. Two. *696 found a judging error misses at 90 up; it is here to be beaten.*
- **The choice:** misfit = the sum over the six rows of ((ours less MLB) / error)^2, error = both counts' (the larger of the binomial and the years' or seasons' spread). Lowest wins; a two-number form must beat (a) by more than 4; within 1 of each other the one named first. Nothing at 90 up, by feet or by runner is looked at before the form is chosen and its numbers are written down.
- `fail` is then set on paper so the four's out at second of 100 gone is 96.0, with the chosen bar in. One pass.

## The play, and a second round
`t8` once on 631 to 634; beside it `t7b` and its null pair `t7bn` (`BALL.nil`). A second round only if one of the seven pinned rows is past two errors, and then only the numbers, never the form.

## The reading's rules
Off MLB: past two errors. MOVED: past two errors from `t7b` and past the null shift. First only, under two outs, launch under 10, as 696; bands of feet are 696's (each man's own thirds in MLB). By the runner: MLB's slopes, fast less slow: -9.2, -6.7, -7.4. Flat failure is flat if each group is inside two errors of MLB's.

## Told beforehand (mine; what would overturn each)
1. The form chosen is (c): 2 in 5; (b): 2 in 5; (a) or (d): 1 in 5.
2. (a)'s flat bar comes out .25 to .40 s: 3 in 5.
3. `fail` is .035 to .042, as the bar takes out the tight races: 4 in 5.
4. The paper's six rows and the played arm's agree within one error in five of six: 3 in 4.
5. At 90 mph up third ends lowest against MLB of the three, by 5 of 100 or more: 3 in 5.
6. Out at first only under 75 mph rises from about 21 to 26 or more of 100 (MLB 30.0): 3 in 5.
7. "Nobody out" ends further over MLB, as the failures add about 2.5 of 100: 7 in 10.

## Settled with the architect before any season was read (his answer, Jan 1, 2027)
1. The flat failure is scored `'FC'` with no out, scratch copy only. The race's own losses stay singles; I give their count.
2. **Only on a fed ball, not one he carries to the bag himself** (mine was every play). His count of MLB, nobody out of 100 gone by feet from second: 0 to 20 ft 1.6 (.5), 20 to 40 3.5 (.4), 40 to 70 4.4 (.3), 70 up 4.5 (.4). Still one number, pinned by 96.0 of all that went; those four rows are an unfitted test. My told line 3 was written for every play; fed balls alone need a little more, so I keep it as written and score it so.
3. The bar for a force at second only; other states read, not fitted. His speed at pick-up is worked out, not kept by the code.
