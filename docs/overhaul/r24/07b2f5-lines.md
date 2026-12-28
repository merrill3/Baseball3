# Step 7b2f5: the outfield's rest, first part: low balls at the lines (paper; nothing in `js/`). The 7b2r4 session, branch `claude/r24-07b2r4`

**One goal:** on MLB's own low balls at the lines (launch under 20 degrees, 38 degrees out or more, past the infield), played through our field on arm **g4** with 570's clock, **the batter takes second 48 of 100 under 10 degrees where MLB's takes it 77, and 70 against 79 from 10 to 20; the fit reads it as .69 s and .44 s missing from our defense there** (566, 566a). The hop isn't it, the pick-up's +.33 is already in, and the gaps are right. **Find where the time is, measured on MLB's plays, and name a build or say there is none yet.** Report in `state.md` **571**. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 566 (part 7 and its tables), 566a, 570 ("What 7b2r5 should be built with"), 570a, 567a (what Savant's point may mark), 560 and 560a (the outfield's rest: the wall, the carom, the quarter of MLB's doubles our outfielder cuts off), 548 and 551 (`pickTurn`); your own tools in `tools/lib/audit/r24-07b2r4*/`; in `js/core/ball.js`: who gets a ball past the infield and when, the wall and the corner, a fair ball that rolls foul, the batted ball's bend, `BALL.pickTurn`, `gather`, `chargeGain`, `throwLong`; the parks' lines and side walls in `js/core/` (Montreal out of every test).

**Tell first** (in `r24-07b2f5/plan.md`, pushed before measuring): where you think the .69 s is, in parts that add up, and what each test below will show.

**Do**
1. **Make 566's rows again first** (under 10 at the lines: MLB 77, ours 48, .69 s; 10 to 20: 79, 70, .44; the gaps beside them). If they don't come out, stop and say so.
2. **What MLB's mark is.** The search file's written place (`hc_x`, `hc_y`) reads 186 265 319 ft from home on these balls (10 50 90) where our outfielder has them at 247 286 327. Is the mark where the ball landed, where it was first touched, or where it was picked up? Test it on the data, don't reason it: against `hit_distance_sc` and the launch on liners that land in the outfield, on grounders through the infield, on balls that reach the wall, with caught flies as the control (567: right within 1 ft there). **Say what can and can't be known.**
3. **Where the missing time sits, whole spreads, 2024 and 2025 with 2026 apart:** by launch (under 5, 5 to 10, 10 to 20), exit speed, feet from the line where it passes the bag, left line against right, pulled against the other way (the batter's hand), how far our outfielder runs and at what angle to the ball's path (is the ball going away from him?), whether ours has it before the wall or at it, and the park. *One cut at a time; then the two that carry most, crossed.*
4. **Candidates, each alone on a scratch copy, sized from MLB and not from the row that judges it:**
   - **where the corner outfielder stands** (Savant's positioning by the batter's hand against our spots; the tails, not the middle: logged since 521);
   - **his way to the ball:** ours runs to the first point he can have it. Does a fielder at the line have to go around the ball, or behind it to the wall?
   - **the ball beside the line:** our bend toward the line, the roll on the grass and the track, the side wall and the corner (does ours die, carom or run to the corner as often as MLB's doubles need?). *560 found our outfielder cuts off a quarter of MLB's doubles: is this that?*
   - **the throw from the line:** the turn (he fields it going away from second), the length, a relay;
   - anything of your own.
5. **The other way, in the same balls** (don't mend one side of a pair): first to home on a double is 57 of 100 against MLB's 43, and at the lines on balls 20 degrees up our batter goes to second too often (77 against 65). Read both in every candidate.
6. **Triples and doubles by launch and line or gap** on MLB's balls, each candidate against g4 (triples are .06 against .14 a team-game in our seasons).
7. **Faults that cancel:** every pair, mended or not. **Survivors:** the lines' singles are the quick ones (566); a batter who tries is one who saw something. Say where that bends a row.

**Then say:** a build named with its numbers (each measured, with its source and error) and what it will not mend; or what is still without a cause, written with its tables so it could go to an outside question.

**Not yours:** balls 20 degrees up as a goal of their own (the next part); the runner's clock (570); the throw home (outside question 8); the infield; the bat.

**Rules:** percentiles beside every middle; measured or guess on every claim; how each ball's place is read, said at the top of the report; no gate loosened; don't fit a number by the rows that judge it; nothing in `js/` (levers off, checksum `7aa3cff8`); a scratch copy for any candidate; Montreal's park out of every test; commit and push often. Tools under `tools/lib/audit/r24-07b2f5/`. Leave `docs/plan.md`, the map and `ARCHITECTURE.md` to the architect; merge nothing to the work branch; no pull request. Message the architect in ten lines or fewer when done.
