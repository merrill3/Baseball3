# Step 7b2f2: the outfield's throw on a low hit, time lost by the angle of the turn (paper again on the new base, then one build behind levers, off by default)

**One goal:** from the instant an outfielder has a low hit to the ball's arrival at a base, our clock runs as MLB's does **by the angle between his run and his throw**: on the batter's try for second and on throws behind a single. Report in `state.md` section 548. Branch `claude/r24-07b2f2-turn`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2f-reach/arms/r2.json` (the base, 543a).

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 544 (all), 544a, 544b (all), 544c, 541 (verdict and "Faults"), 543a (what is left of the infield); `tools/lib/audit/r24-07b2f2b/` (`all.sh`, `years.sh`, `fetch.sh`, `fetch6.sh`, `savant.py`, `turn.py`, `links.py`, `field.js`, `plan.md`, `out/`), `r24-07b2f2/prep.py`, `r24-07b2f/fetch.sh`, `r24-07b2a2/low.py`; in `js/core/` the outfielder's play on a hit (`BALL.gather`, `chargeGain`, `throwShort`, `throwLong`, `throwFar`, `FLD.route`, POS `react`) and the runner's choice to go. Copy scripts, don't rewrite.

**How each ball's place is read** (540a, 541a): a hit an outfielder picks up as written, its direction only; an infielder's ball at Savant's tracked point (`low.py`). Montreal and Denver stay out.

**What is known** (544, 544b, 544c; measured on MLB's plays)
- **The time lost goes with the angle of the turn,** none to 60 degrees and whole from 120, worth about .3 to .5 s at second base. With that ramp in, the throw's length adds little (+.16 to +.23 of logit for 50 ft; the ramp +1.6). First to third on a single shows it apart from the distance (+1.28, error .10). Home behind a single: on low balls only.
- **`BALL.chargeGain` has it backwards:** by the lines 58 of 100 balls get its .3 s, nine in ten of them with the fielder running 80 degrees or more away from the throw.
- **`BALL.gather` (.5) is a middle:** the gaps ask .26 to .38, the left line 1.2, the right .9.
- **In the gaps our fielder has the ball about .35 s late,** and that pays for the turn he doesn't make. *They cancel: mend one alone and the gaps open or shut.*
- **On paper** (544 part 4: the turn, the charge only for a man running at the base, `gather` .25): the eight line bands go from 16.2 off to 7.4, seven of eight within 10, gaps within 3 of the base.

**Not yours** (each stays as it is; if the goal can't be met without one, stop and say which)
- **Throws on doubles, to third and home:** there the angle's sign turns and nobody knows why (544b point 5). The rule must not touch them.
- `throwLong`, relays; left field's extra .3 s (no cause); how much a batter's speed counts; the ball's roll on the ground (asked outside: `gemini/ground-roll.md`); the infield (543a); anything about the bat.

**Part 1, paper, on the new base**
1. Run 544's meter again with r2 (MLB's own low hits through our outfield, nobody in the infield, each batter at his own speed): the eight line bands, the gaps, the links. *What moved since 544, and why?*
2. **The angle in our own plays:** how it is told in the engine at the pick-up (his run against the line to the base he throws to), and its spread on MLB's balls beside 544's.
3. **The way to the ball in the gaps** (.35 s late): which link is it (the first step, the route, the ball's speed along the ground)? Read only. *If it is the ball's roll, leave it and say what size is left for the turn's rule to carry.*
4. **The rule, sized on Savant's estimates, never on doubles:** the ramp's two ends and its height, each with its error; what `chargeGain` and `gather` become. Count the numbers.
5. **Faults that cancel,** and which each part bares. Then write the told numbers for **every** row of Part 3, and name the rows you expect to fail.

**Part 2, one build:** behind levers, off by default; with them off the game is unchanged (checksum `7aa3cff8`).

**Part 3.** Tries on 104 to 107, two at most. Judge once on **445 to 448**, beside the base and today's game on the same seeds.

| Row | MLB; base (544, to be read again) | Passes at |
|---|---|---|
| **Seconds late by the angle,** five steps (0 to 60, 60 to 80, 80 to 100, 100 to 120, 120 up), on MLB's balls | 0; base up to .7 to .9 late past 100 by the lines | each within .15 s; with its 10th and 90th percentile read |
| Batters to second of 100, eight line bands (right-handers -46 -42 38 42; left-handers the same) | 96 81 34 72; 78 50 68 90; base 78 51 27 56; 57 35 53 82 | seven of eight within 10; mean miss 8 or under |
| ... left gap, center, right gap, -38, 32 | 10 4 9 15 8; base 12 7 12 12 11 | each within 4 of MLB, none worse than the base by more than 2 |
| ... at 14 to 28 degrees: line, gap, gap, line | 70 41 40 70; base 67 44 45 69 | each within 5 |
| First to third on a single, by the angle (544b part 4) | ramp +1.28 | ours' growth with the angle within a third of MLB's |
| Second to home on a single, low balls | ramp +1.15 | *told, then read* |
| Throws on doubles to third and home; the runner from first scoring | 31 3 25; base 20 3 15 | **unmoved** (within 1) |
| Flies by the lines to second | even now | no more than 5 over |
| Triples of 100: left line, gaps, right line | .8 .4 8.6; base .1 .6 3.3 | *told, then read* |
| **Seasons:** doubles by direction (539's reader, places as above) | | no band worse than the base by more than its error |
| ... outs on the bases by the batter at second; singles stretched | read | *told, then read* |
| ... exit speed, launch, direction in the wrong place; fouls, strikeouts, walks | 1.0, 2.6, 3.6; 51.3, 22.7, 8.4 | each unmoved (within .1) |
| ... `whole.py`; `hitspread.py` | 1.4 | 1.5 or under; no worse |
| *Read, with told numbers:* doubles, triples, runs a team-game; hits of 100 low balls | 1.53; .12; 4.61; 28.8 | *read; nothing is tuned to them* |

**Stop and ask** if the rule can't be kept off throws on doubles; if the gaps open by more than 4 and nothing measured closes them; or if anything is off and you can't show why. Then write the puzzle with its full tables.

**Report** (section 548, in 543's style): the verdict first; the judged table with every row; the paper; what was built; told and got; faults bared; decisions (each "Claude's default"); what you aren't sure of; the checks. Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
