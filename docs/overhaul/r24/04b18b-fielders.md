# R2.4 step 4b18b: how our fielders get to grounders, measured (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default. A short step. It measures and plans; nothing goes into `js/`.*

**The question:** with MLB's spots, the bend and the real lines (`f3`), why do our infielders turn too many hard grounders and too few slow ones into outs, and why do our outfielders pick grounders up 20 to 75 ft too deep? Mend each with a cause, and see doubles and triples come right.

**Starts from:** `f3` (`tools/lib/audit/r24-04b18m/arms/f3.json`; 507 part 12 has the commands). **Read:** 507 (parts 2, 6, 6b, 6c), 507a, 506g part 3, 506h, 506c idea 4, 505d. Tools: `reach18.py`, `mid18.py`, `ground18.py`, `pick18.js`, `toss.sh`; `r24arch/hardsoft.py`, `times.js`, `plays.py`, `cov.js`.

**Known**
- Slow grounders: `BALL.onRun` (the cost of throwing on the run) is most of it (507a). It was raised to .036 and then set to .0265 to make infield hits, so check infield hits beside it.
- Hard grounders: not the ground's drag, not range. Ours are too sure: nearly always out near a fielder, nearly always a hit far from one. Spots varying by 16 ft fit by distance, but MLB's vary by 3 to 5 ft by hitter.
- `cover()` takes the first name on a list; the ruling is that whoever gets there first covers (506g). MLB: the pitcher takes 38 % of the first baseman's putouts at first, the second baseman .1 %.
- Outfield pickups: MLB 242 to 262 ft, ours 254 to 331. Slower grass helps now that spots are right, but makes dribblers hits. Outfielders' random spot of 17 ft makes most of our triples.

**Changed on Dec 25 (507b), read it first:** MLB's directions were measured from the wrong home plate; use (126.0, 205.0), 2.375 ft a unit (507c). The second baseman stands near 11 degrees against right-handers, not 6.7. Together they explain much of "too sure"; what's left is hard balls near a fielder (.15 for hits, MLB .24). **507d:** MLB's infielders reach but don't hold 4 to 7 in 100 hard grounders that become hits, ours about 1; try that first, sized to its table, before any wider spots. Tools: `r24arch/infield.py`, `atfielder.py`.

## Do (branch `claude/r24-04b18b-1`, report **508**)
1. **Put the settled things in first:** who covers first; the first baseman holding a runner (Savant's spots with a runner on first, 507 part 10); shading by hitter, .2 degrees a degree (`BALL.own`). Read 6b, 6c and `hardsoft.py` again. How much is left?
2. **Slow balls:** fit `onRun` (and only that) on hits by exit speed under 85 mph. Beside it: infield hits a team-game, bunts out, and throwing errors.
3. **Hard balls:** find the cause of "too sure". Candidates: a chance to mishandle or deflect that grows with the ball's speed at the glove (MLB: errors and infield singles by exit speed and distance can tell); the first step's time varying from play to play; dives. **Expected numbers first.** One number, with a cause. If only wider spots work, say so and call it a patch.
4. **Outfield pickups:** when and where ours start in, what line they take and where they meet the ball, against MLB's by exit speed and direction. The ball's speed in the grass is one candidate, the choice of where to cut it off another. One number, with a cause. Then doubles by line and kind, and triples.
5. **Refit direction once** on the result, and drag for homers last. Play the arm on 901 to 904 beside `r11`.
6. **Update the joint build's plan** (507 part 8): gates, odds, game time and how to cut it (507 puts 10 to 15 ms a game on the curve's small steps; at most 10 % is allowed).

**Gates for the arm** (507's, none looser): doubles 1.516 to 1.642; triples .1225 to .1513; doubles by line each within 15 %; hits on grounders .2633 to .2741, and by exit speed within .04 in each of the seven bands of 507a; strikeouts within .3 of `r11` in pairs; homers 1.104 to 1.185. BABIP is shown by kind and stops nothing (owner's choice, 505d).
**If all hold:** play 489 to 496 once, and open the report with `wide.py`'s table, the big test's rehearsal and `bypitch.py`'s count. If they don't, keep the seeds and say which can't hold together.
**Look at the whole spread, not only averages** (owner's rule): by distance from the fielder, by speed, by side.
**Not in this step:** weak contact (4b15c), wind, rundowns, backing up throws.

**Seasons:** loose leagues 901 and up; 489 to 496 at most once. 353 to 400, 425 to 472 and everything from 505 up stay unplayed. Never Montreal's park.
**The report:** the verdict first, what failed next, defaults, what isn't verified, and the next session's prompt. No model names. Commit and push after every part. Write to the architect early if two targets can't both hold.
