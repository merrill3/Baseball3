# Step 7b2r2: the runner's lead when the ball is hit, and two rules of when he may go (one small build behind levers, off by default)

**One goal:** a runner stands where MLB's does when the ball is hit, tags on any fly an outfielder catches, and goes with the pitch when forced with two out and a full count. **Nothing about how he chooses, how he judges, or any throw.** Report in `state.md` section 550. Branch `claude/r24-07b2r2`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2f2-turn/arms/t1.json` (the base, 548a).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 549a (all), 549 (parts 1, 2, 7, 8 and "Not sure"); `tools/lib/audit/r24-07b2r/` (`copy49.sh`, `arms49.sh`, `play49.sh`, `table.py`, `links.py`, `mlb.py`, `size49.py`, `plan.md`, `out/`); in `js/core/ball.js` the runners on a ball in play (where each stands at contact, the tag-up, who runs on the pitch) and in `js/core/tune.js` `lead`, `shuffle`, `secondLead` and the steal's numbers. Copy scripts, don't rewrite.

**What is built** (549 part 8; each a published distance or a rule of the game)
- **A. The lead at contact:** 16 ft off first and 19.5 off second in the middle (now 18 and 26), from Savant's leads at release (10th, 50th, 90th percentile: 11.9, 13.5, 15.1 off first; 15.4, 17.2, 18.9 off second) and the walk after it. *Say how the walk's size is known, and give ours the spread too, not only the middle.* Third base: read MLB's, and change ours only if it is published.
- **G. He tags on any fly an outfielder catches,** whatever its launch (ours never does above 50 degrees; MLB's scores on 24 of 100).
- **H. Two out and a full count: forced runners go with the pitch.**

**Not yours** (if the goal can't be met without one, stop and say which): what a runner asks before he goes and how he misjudges (549's C, D); his quickness (B); any throw (E, I, `BALL.pickTurn`); steals and pickoffs, which must not move (a steal starts from `lead` and `secondLead`, not from the walk: keep it so, and show it); the infield; the bat.

**Part 1, paper** (short)
1. Where our runner stands at release and at contact, off each base, with the 10th and 90th percentile, beside Savant's. What exactly changes in the code for A, and that a steal doesn't see it.
2. G and H on MLB's plays: how often each case comes up, and what MLB's runners do in it (549 has both).
3. Write the told numbers for **every** row of Part 3 before you build, and name the rows you expect to fail. 549's trials give most of them.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`).

**Part 3.** Tries on 104 to 107, two at most. Judge once on **453 to 456**, beside the base and today's game on the same seeds.

| Row | MLB; base | Passes at |
|---|---|---|
| **Feet off the base at release and at contact,** first and second: 10th, 50th, 90th percentile | 11.9 13.5 15.1; 15.4 17.2 18.9 at release | each within 1 ft at release; at contact *told, then read* |
| **Scores from third on a fly an outfielder catches above 50 degrees,** under two out | 24; 0 | within 6 |
| **Two out, full count, runner on first, a single: takes third;** a double: scores | 75 (other counts 40); 80 (55) | the difference between full counts and others within a third of MLB's |
| Steals: tries and success a team-game; pickoffs; caught stealing | as the base | **unmoved** (within the luck of four seasons; say what that is) |
| First to third and second to home on a single; first to home on a double; third to home and second to third on a fly (549's reader, outfielders' balls; by outs) | 33; 68; 40; 80; 30. Base 60; 86; 45; 68; 30 | *told, then read:* A, G and H aren't sized to reach MLB here |
| ... each by sprint speed (six steps) and by field | 549 part 1 | *read* |
| Outs on the bases of 100 tries, each row | 2.0; 3.1; 7.1; 2.3; 3.7 | *read* |
| Force outs at second and double plays a team-game | .73; .57 | *told, then read* |
| Doubles, triples, homers, hits of 100 low balls; batters to second (548's bands) | as the base | each unmoved (within .1; the bands within their error) |
| Exit speed, launch, direction in the wrong place; fouls, strikeouts, walks | 1.3 2.6 4.6; 51.2 22.8 8.4 | each unmoved (within .1) |
| `whole.py`; `hitspread.py` | 1.4 | 1.5 or under; no worse |
| *Read, with told numbers:* runs, sacrifice flies a team-game | 4.45, .265; base 4.60, .226 | *read; nothing is tuned to them* |

**Stop and ask** if a steal can't be kept from seeing the new lead, or if anything is off and you can't show why. Then write the puzzle with its full tables.

**Report** (section 550, in 548's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
