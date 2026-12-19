# R2.3j3s: the ball Speed test's shift, the rule (written before any number of the combined engine's Speed property was read)

The failing test: `ball` "Speed: more infield hits and more extra bases", assertion "the infield adjusts to the runner": with
`BALL.adapt` 0 (flat), Speed's effect on infield hits (31 against 23 ft/s, the test's 120-game contact set) must be more than 2 x the
effect with `BALL.adapt` 0.7 (adapted). The combined engine gives 0.197 against 2 x 0.0995 (read from test.js's message only).

**What Session 20's job is** (docs/archive/plan-M1-M2.md step 1.5 task 5; `tools/runningdefense.js`): the infield makes up
`BALL.adapt` of a batter's time to first against the average batter's, so Speed moves infield hits about as much as MLB's by sprint
speed (MLB: +0.34 points of balls in play a ft/s, runningdefense.js's REAL table, FanGraphs + Savant 2024-25); without it, several
times as much.

**Measures** (Claude's defaults, C):
1. `runningdefense.js --part=speed` (the away lineup at Speed 30 / 50 / 70; infield hits % of balls in play; its slope a ft/s from
   the lineup's real ft/s at 30 and 70), on the head (r6, `js/` as 0891283) and on the combined engine, with `BALL.adapt` 0.7 and 0,
   each at two game seeds' worth (the tool's own sampling; SE from the two runs and the binomial count).
2. The test's own ratio (flat effect / adapted effect) on 20 contact sets (the test's method, 120 games each, seed strings
   'ball contacts K n', K = 1..20), head and combined: mean, SD; and the test's own set.
3. Why it moved: the same ratio on the test's own contact set with the combined engine's contacts and the head's ball keys, and
   the head's contacts with the combined ball keys (grounder mix vs `pivot`, `rollDecel`, `grassOn`, `ofDeep`, `wallBack`).

**The rule** (pre-set):
- **The property holds** if, on the combined engine, the adapted slope (1) is within 2 SE of MLB's 0.34, or no further from 0.34 than
  the head's adapted slope plus 2 SE of the difference; **and** the flat slope is at least 2 x the adapted one in (1)'s pooled runs
  ("several times as much"), or no less than the head's ratio minus 2 SE.
- If it holds: the test's margin is re-stated from the measurement (2): the bar becomes the combined engine's 20-set ratio mean
  minus 3 SD, rounded down to 0.1, never above 2; reported under "Tests changed" with the head's and the combined distributions.
- If it doesn't hold: stop and report (a real shift; the architect rules). Nothing else in the packet is judged.
