# Step 7b2r: runners on a hit and on a fly (paper only, nothing in `js/`)

**One goal:** say where MLB's runners end up when the ball is hit, where ours do, and **why they differ**: the start, the way round the bases, the choice to go, or the throw. Report in `state.md` section 549. Branch `claude/r24-07b2r`. Opus, medium. **You change nothing in `js/`.**

**The base:** `tools/lib/audit/r24-07b2f2-turn/arms/t1.json` (548a).

**Read only:** `CLAUDE.md`; `state.md` 548a (the table and its bullets), 548 (part 5 and `adv.py`), 544b (parts 4 and 5: runners behind a single, the tag-up's side finding), 544 (the links table); `tools/lib/audit/r24arch/adv2.py` and `out/adv2.txt` (the architect's reader: start by making it again); `tools/lib/audit/r24-07b2f2-turn/` (`adv.py`, `play48.sh`, `season48.py`, `same48.js`), `r24-07b2f2b/` (`fetch.sh`, `fetch6.sh`, `savant.py`, `links.py`: Savant's extra-bases play lists, with its estimate for each try); in `js/core/ball.js` the runners on a ball in play (leads, when each starts, `at`, the estimate with `rn.run.judge`, the margin asked, tag-ups) and their numbers in `js/core/tune.js`. Copy scripts, don't rewrite.

**What is known** (548a; one reader on MLB's files and ours)
- Runner on first, a single: takes third on **30.7 of 100 in MLB** (the same in three seasons), **50 in ours** (52 in today's game). By outs MLB 26 28 38, ours 46 45 58. By field on low singles an outfielder had (548): MLB 14 37 43 (left, center, right), ours 42 75 80.
- Runner on second, a single: held at third 36 of 100 in MLB, 27 in ours; with two out both 18 to 20.
- Runner on third, a caught fly at 20 degrees up, under two out: still at third 38 in MLB, 45 to 50 in ours. *Too bold on hits, too careful on flies: they cancel in runs.*
- Runner on first, a double: held at third 60 in MLB, 53 in ours; but on MLB's own balls by the lines ours scores *less* often (548: 20 and 15 against 31 and 25). *Read both and say why they disagree.*
- Our legs, first steps and arms match MLB's published ones (544's links table). Home to second may be quick for slow runners.

**Part 1: MLB** (2024 and 2025 to fit, 2026 to read; six seasons where Savant's play lists allow; never a middle alone)
1. **The whole table of advances with one reader:** first to third and second to home on a single, first to home on a double, tag-ups from third and second, advances on ground outs. Each by outs, by field and depth of the pick-up, by launch and exit speed, by the runner's sprint speed (10th, 25th, 50th, 75th, 90th percentile), by the score and inning if it shows.
2. **The choice:** from Savant's play lists, how often runners try by Savant's own estimate of making it (steps of ten), and how often those who try are out. *At what chance does an MLB runner go?* By outs. Does a third-base coach's caution show (second to home against first to third at one estimate)?
3. **The start:** what MLB publishes on leads and jumps (Savant's lead distances; runs on contact with two out; a runner who must wait to see a low ball through, or a fly caught). Say what is published and what isn't.
4. **The way round:** first to third and second to home times by sprint speed, if any page gives them; else what the 90 ft splits allow.

**Part 2: ours** (seasons on 104 to 107 with the base; MLB's own balls through our field where 548's tools allow)
5. The same tables for our game. **Where is the first place ours parts from MLB's: at contact (where he stands, when he starts), at the next base (when he gets there), at the choice (the margin he asks), or at the throw?** Give each link in seconds with its 10th and 90th percentile.
6. **By outs:** with two out ours match MLB; with none or one they don't. What does our runner do differently then, and what does MLB's (holding for a liner, the ball in front of him or behind him)?
7. **The same choice on MLB's estimates:** put our runner's rule on Savant's plays: on which would he go where MLB's held, and the other way?
8. **Flies:** why ours tag too seldom (the margin asked, the throw's clock, the catch's place).
9. **Double plays** (.56 a team-game, MLB .75): does our runner's start from first take them away? Time to second on a grounder, ours against what MLB's plays allow.

**Part 3: what would mend it**
10. The cause or causes, each *measured* or *guess*, with a size. A mend for each with every number it needs and where MLB gives it. Count the numbers.
11. **Told sizes** for what a mend would move: each row of the table, outs on the bases, double plays, sacrifice flies, runs.
12. **Faults that cancel,** and which a mend bares (bold on hits against careful on flies; what the extra advances were paying for in runs).
13. **Gates for the build,** written so that a table can't simply be fitted to them: say which rows are fitted and which are only read.

**Stop and ask** if nothing in MLB's files can tell the start from the choice; then write the puzzle with its full tables and what would settle it.

**Report** (section 549, in 548's style): the verdict first; MLB's table with its percentiles and ours beside it; the links in seconds; the choice's curve; what you aren't sure of; decisions (each "Claude's default"); checks (`gametest.js 1000 7` still `7aa3cff8`). Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
