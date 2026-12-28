# Step 7b2r3: the outfielder's turn on the throw home after a catch (one small build behind a lever, off by default)

**One goal:** an outfielder who catches a fly loses the same time turning to throw home as he does on a hit: 548's rule (`BALL.pickTurn`: 0 s at 30 degrees or less, .5 s at 120 or more) on the throw home after a catch. **No new number.** Report in `state.md` section 551. Branch `claude/r24-07b2r2` (go on there, after merging `origin/claude/optimistic-rubin-5osy34`). You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2r2/arms/l1.json` (the base, 550a).

**Read only:** `state.md` 550a, 549b (all), 549c, 549 part 5, 548 (the rule and how the angle is taken); `tools/lib/audit/r24-07b2r/` (`tagfit.py`, `sec49.py`, `mlb.py` and what 549b added: the fit of "our clock favors the arm by", by the turn's steps); your own `r24-07b2r2/`; in `js/core/ball.js` the tag-up (`tagup`, `tagupOdds`) and `turnShare`. Copy scripts, don't rewrite. Remake 549b's table of steps before you build: check, don't trust.

**What is built:** on a caught fly with a runner on third, the fielder's seconds from the catch to his throw home grow with the angle between his run to the catch and the line to home, by `BALL.pickTurn`'s own ramp. **The runner's own reading of the play sees the same clock** (say how it reads it now, and show that it does after). Behind a lever, off by default; with it off the game is unchanged (checksum `7aa3cff8`).

**Not yours** (if the goal can't be met without one, stop and say which): the throw to third after a catch (549b: the turn doesn't show there; it must not move); what a runner asks before he goes; the quarter second that is left with no turn (no cause: nothing is fitted to it); any throw on a hit; leads; the infield; the bat.

**Part 1, paper** (short): the steps again on MLB's flies with the rule as you will code it (what is left at 0 to 30, 30 to 60, 60 to 90, 90 to 120, 120 up; 2024 and 2025, then 2026 read); the angles in our seasons beside MLB's (10th to 90th percentile); told numbers for **every** row of Part 2, written before the build.

**Part 2.** Tries on 104 to 107, two at most. Judge once on **457 to 460**, beside the base and today's game on the same seeds.

| Row | MLB; base (l1) | Passes at |
|---|---|---|
| **Seconds our clock favors the arm on the throw home, by the turn's steps** (549b's fit on MLB's own flies; 0 to 30, to 60, to 90, to 120) | .28 .34 .45 .57 before | each step within .08 of the four steps' mean; 2026 read |
| **... in our own seasons** (the same fit finds our own setting) | 0 at every step | within .05 at every step |
| The angle of the turn in our seasons, 10th 25th 50th 75th 90th percentile | 25 57 101 137 160; ours 25 61 102 136 160 | unmoved |
| **Second to third on a fly** (by outs; outs of 100 tries) | 30.2; 30.0 | unmoved (within 1) |
| Third to home on a fly: of 100; by outs; by field; by sprint speed (six steps); above 50 degrees; outs of 100 tries | 80.4 (78 81); 78 87 75; 77 81 80 80 81 83; 23; 2.3. Base 67.7; 63 79 59; 55 58 66 72 73 76; 8; 3.6 | *told, then read:* the rule isn't sized to reach MLB |
| The four rows on hits (first to third, second to home, first to home on a double) and 548's bands | as the base | unmoved (within the error) |
| Doubles, triples, homers, hits of 100 low balls; exit speed, launch, direction in the wrong place; fouls, strikeouts, walks; steals | as the base | each unmoved (within .1; steals within their luck) |
| *Read, with told numbers:* sacrifice flies, runs, double plays | .265, 4.45, .73; base .226, 4.50, .559 | *read; nothing is tuned to them* |

**Stop and ask** if the steps don't level, if the runner's reading can't be made to see the clock, or if anything is off and you can't show why.

**Report** (section 551, in 550's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared and faults that cancel; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
