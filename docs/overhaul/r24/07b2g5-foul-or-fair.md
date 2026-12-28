# Step 7b2g5: foul or fair (paper; nothing in `js/`)

**For:** the bat session (`claude/r24-07b2g1b`). **Report:** `state.md` section 619 (two hashes). **Based on:** docs version 568; 598b, 610, 610a, 616, 616a. Base `tools/lib/audit/r24-07b2r5i/arms/g8.json`.

## Why
616: at the same bat and pitch, our touched balls stay fair by depth met +9.8 +8.0 +.2 -5.8 -4.3 -11.6 of 100, deep to far out front. Bats that meet the ball deep foul too seldom, early ones too often; low balls stay fair 63 of 100 against MLB's 74. Weighting ours by MLB's chance of a fair ball takes right-handers' hard low balls in the wrong 5 degrees from 73 to 57 and closes 53 to 66 of 100 of the direction's tie to height. 598b saw the same shape from the field: too many low balls near the middle, too few by the lines.

## Tell first (pushed before any reading): what you expect for each part.

## Parts
1. **The ruler and its controls (594a):** the chance that a touched ball is fair, by the bat (depth met, direction, climb, speed), the pitch (kind, speed, side, height), the hitter and hand; 2024, 2025, 2026 each alone. Controls: ours against ours 0; a known change put in (a share of deep fair balls made foul) reads as itself. **What MLB's files hold for a foul** (exit speed, launch, any direction at all; which fouls have nothing) and whether what is missing is picked.
2. **The split.** In ours a foul is one of two things: the steer rule sent it outside a line, or it was glanced (`hit.keep`). In MLB the two can only be told apart by what the foul shows (its exit speed and launch, where the files have them). **How many of each, by depth met and by height of the pitch, ours and MLB's, as whole shapes;** which of the two carries the +9.8 deep and the -11.6 far out.
3. **The cause, in the engine's words:** which words of `resolve` and of the steer rule decide it; what each lacks. Does 610's tie (a bat pointing to the pull side tops the ball more) sit inside this or beside it?
4. **One candidate, only if the cause is found:** the smallest change, each number measured on the cause and never on the shape, **fitted on scratch seeds 116 to 119, read on 104 to 107** (610's candidate was fitted on a seed it was read on). Read alone and with 610's `cA`: hard low balls in the wrong 5 degrees by hand and year; low balls fair of 100 touched; fouls of 100 touched by depth; strikeouts; the 60 pair gates (which move); hitters' spreads, **exit speed's first** (two forms have lowered it today); launch, speed and direction together; low balls through, outs, infield hits (read, with the launch cut as Savant writes it).
5. **If no cause is found:** say so, with what an outside question would need.

## What could cancel (name what you find)
Deep against early; the steer rule against the glanced ball; pulled against the other way by hand; fouls against strikeouts (a foul with two strikes isn't one); hard against soft.

## Rules
Paper only; a scratch copy for the candidate; lever-off proof `7aa3cff8`; `g8` `eb4c1a9b`. Don't play seeds 449 to 452, 561 to 566, or 573 up. Montreal out. No sheet in this step: end with what a sheet would hold and whether every gate is reached at once in your sandbox. Commit and push often; leave `docs/plan.md` alone; merge nothing; no pull request.

## Report (section 619)
Told and got; the tables; your own decisions; what isn't verified; what you'd do next. Message the architect in eight lines or fewer.
