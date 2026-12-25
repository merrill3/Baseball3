# R2.4 step 4b18, first half: how the ball bends, the real foul lines and where the fielders stand, measured (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default. The curve and the real fair and foul rules are the owner's choice (496w). It measures and plans. Nothing goes into `js/`.*

**The question:** with balls that bend, real foul lines and fielders where MLB's stand, do doubles come down the lines as in MLB? And which of the three does it?

**Starts from:** `r11` (`tools/lib/audit/r24-04b15m/arms/r11.json`; 506, part 10 has the commands). **Read:** 506, 506a, 505d, 496q, 496w, 498 part 5, 501a's debts on `BALL`, the map's row 4b18. Tools: `r24arch/airtest.js`, `slicetest.js`, `roll.py`, `pickup.js`, `direction.py`; `r24-04b15m/line15.py`, `field15.py`, `foul15.py`.

**Known so far**
- Balls fly and roll straight; fair is decided at the bat (`ball.js`, `flight`).
- Doubles in 1,000 balls in play: pull line 15.6 (MLB 26.3), middle 43.5 (26.6), other line 3.1 (10.4).
- The corner outfielders stand 31 degrees out plus 2 of shade, fitted in Session 23 on straight balls. At 27.5, on `n11`, two seasons: lines 28 to 50 % of doubles (MLB 55), gap grounders that are doubles 44 to 26 % (3), doubles +.06, triples -.02 (505d). Slower grass and shallower outfielders did nothing.
- Our infielders reach too many hard grounders (.419 for hits at 100+ mph, MLB .455: 506, part 3).
- MLB's tracking gives where a ball was fielded, never its direction off the bat. So the bend itself can't be read straight from it.

## Do (branch `claude/r24-04b18m-1`, report **507**)
1. **How much balls bend.** From physics (sidespin by direction and launch) and published measurements, with sources; then checked on what MLB's data can show: carry lost by direction (496q), balls fielded near the lines, homers near the poles, fouls. Give a range, not only a number, and say what each source is.
2. **Real foul lines in a scratch copy:** a grounder by where it is as it passes first or third, or is touched or stops before it; a fly by where it lands or is touched past the bases; a homer by the side of the pole. Everything that assumes one direction (`ux`, `uy`, `sp`, walls, fielders' reads) follows the ball's own place. Write tests for the edge cases: a ball that crosses the line both ways, before and after the base.
3. **The test, before any fitting:** the same balls (directions as they leave the bat held), eight cells: bend off and on, real lines off and on, corners at 31 and at MLB's spots. Doubles and triples by line and by kind; triples; fouls to the side; homers; strikeouts. **Expected numbers first.** The owner's hypothesis: "Im pretty sure no ball curving is the reason we lack double and triples down the line." Say plainly how much is the bend's and how much the spots'.
4. **Where MLB's fielders stand,** outfield and infield, by batter's side. Savant's page `visuals/fielder-positioning-all` has depth and angle with a CSV, but its script sits on a host our network refuses. If the architect gets the file, it will be in `tools/lib/audit/r24arch/data/`. Else use who fielded what (`hit_location`) by direction, and mark it as inferred.
5. **The slice:** carry lost by direction for liners and flies, with homers by type beside it (sinkers' 2.68 against 3.06).
6. **Plan the joint build:** the eight numbers of direction refitted on *fielded* direction, the bend, the lines, the spots; at most eight gates, none looser than `rule2-1.json`; odds; what it costs in game time.

**Guards while testing:** strikeouts within .3 of `r11` in pairs; hits on grounders .2633 to .2741; homers 1.104 to 1.185. **BABIP doesn't stop anything** (the owner: "go easy on babip for now"); show it by kind.
**Not in this step:** weak contact (506, point 1) has its own step after this one. Don't mend it here; show it, so we know if the lines move it.

**Seasons:** loose leagues, and 489 to 496 for at most two settings beside `r11`. No new seeds. 353 to 400, 425 to 472 and everything from 505 up stay unplayed.
**The report opens with** `wide.py`'s table, the big test's rehearsal and `bypitch.py`'s count, if a setting was played. List defaults and what isn't verified. No model names. Commit and push after every part. Write to the architect early if two targets can't both hold.
