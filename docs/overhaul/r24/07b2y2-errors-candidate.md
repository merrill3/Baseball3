# Step 7b2y2: the infield's errors on a ground ball, a candidate on a scratch copy (fumbles, wild throws, the missed catch; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2y2` from the work branch. **Report:** `state.md` section 650 (two hashes). **Based on:** docs version 614. Read `state.md` 645 whole and 645a, then 651c and 651d (what "who has it" holds on each side), 614 (its reader and note f). Start from `tools/lib/audit/r24-07b2y/HANDOFF.md`: it rebuilds MLB's rows, the copy and the recorder.

## Why
By name our errors are level with MLB's; by outs lost they aren't (645a): MLB loses 1,327 first outs a league-season to errors, ours 997. On grounders: fumbles 675 for 632 but spread wrongly over fielders and speeds; wild throws 447 for 279, rising with the throw's length where MLB's rise with about its cube; the missed catch of a throw 87 for none; a fumble or wild throw with a force on is never a "choice with an error" in ours (MLB: 2.4 of 100 chances with a man on first). **This step builds only those three kinds.** Drops in the air, errors on hits and the turn are the next step (7b2y3); don't touch them.

## The working arm
**`hbfw2`** (`tools/lib/audit/r24-07b2w/arms/hbfw2.json`; `gametest 1000 7` gives `39096a04`, seed 8 `5010a477`; with levers off `7aa3cff8`). Levers need `B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js`; without it they are silently ignored. Prove the copy before anything is read.

## Tell first (pushed before each part is read). A script written after its result was seen is named as such.

## The candidate (every size from 645's tables; **none fitted to a total, none fitted on the judged seeds**)
1. **Fumbles:** the chance by who has it (MLB of 1,000 grounders he had: P 9.5, 1B 13.3, 2B 12.4, 3B 20.7, SS 17.7), by exit speed (rising to 95 mph, then flat: 11.8 13.5 16.4 17.2 19.8 18.1 18.7 by 645's bands), a man on first (19.1 against 14.0), and nothing for how far he went. Hands as today. *How position, speed and the man on first combine without counting one twice is yours: fit the form on MLB's plays (645's join), say it, and check it gives back each margin.*
2. **Wild throws:** by the throw's length to about its cube (power 3.1, error .6), who throws and to which base (645 part 4's two tables), the run before it (each 10 ft adds about 35 of 100), the batter's hurry (.1 s quicker adds 9 of 100). On an infield hit a throw is thrown away on 43 of 1,000.
3. **The catch of a throw missed:** the pitcher covering first 11.5 of 1,000 (3.3), the first baseman 1.1; at second about 5.
4. **With a force on, an error is a choice with an error:** nobody out, the batter's line a fielder's choice (645 part 2). Scoring only; the bases are what they are.
5. **What follows** (645's shares by kind): the batter on second or better on 7 of 100 fumbles and 23 of 100 wild throws; runners by MLB's shares for the kind and the thrower. *Where a thrown-away ball ends isn't measured (an outside question is held): use the shares, and say so.*
6. All of it behind one new lever in the copy, off by default, so `7aa3cff8` and `39096a04` come back unchanged with it off. **Write the change as one patch file** (as `tools/lib/audit/r24-07b2q9/sheetpatch.py` did), committed, so a later build is the same bytes.

## Seeds
Build and check on **659 to 662** (they may be replayed). **Judged once on 663 to 666:** play them once, push the hashes of every output before any is opened, then read once. No gate, number or script changes after that push. Our own error for a rate comes from the four seasons; MLB's from 645 (the larger of the plays' own and the years').

## Gates (rates, so that who has the ball more or less often than MLB's doesn't decide them; **for each say what the count holds on each side, and count both sides by the fielder who ended with the ball, as 651c did**)
| | MLB | Passes within |
|---|---|---|
| G1 fumbles of 1,000 grounders had: P, 1B, 2B, 3B, SS | 9.5 13.3 12.4 20.7 17.7 | 2.5 each, or two errors of the pair if larger |
| G2 the same by exit speed, 645's seven bands (first to short) | 11.8 13.5 16.4 17.2 19.8 18.1 18.7 | 3 each |
| G3 a man on first less nobody on | +5.1 | 2 |
| G4 wild throws to first of 1,000 throws: P, 1B, 2B, 3B, SS | 13.1 9.3 3.3 21.1 14.9 | 3 each, or two errors of the pair |
| G5 to first by 2B, 3B, SS, by length (645's five bands) | 2.0 8.2 12.3 16.6 26.7 | 3 each; the last 4 |
| G6 to second of 1,000: P, 1B, 2B, 3B, SS | 66.6 43.3 9.9 8.7 8.6 | two errors of the pair |
| G7 the catch missed at first of 1,000: pitcher covering; first baseman | 11.5; 1.1 | two errors of the pair |
| G8 the batter on second or better of 100: fumbles; wild throws | 7; 23 | 4; 6 |
| G9 choices with an error of 100 chances with a man on first under two out (614's note f) | 2.4 | 1 |
| G10 outs lost a league-season: fumbles; wild throws; the missed catch | 675; 447; 87 | 10 of 100 each (**a check that the cells add up, never an aim**) |
| G11 with the lever on, no gated row of 614's reader moves by more than two errors of the pair, but G9's and "a runner only" | | |

**Read, not gated** (print them): outs lost in all (MLB 1,327; drops and hits aren't built, so ours will be short); "reached on error" by name; runs a team-game and the runs errors cost (645 told +.07; a told number, not an aim); between fielders with 100 chances or more, fumbles and wild throws of 1,000 at the 10th, 50th, 90th, and how the two go together (MLB .02; ours puts both on Hands: for R2.5, not for you); infield hits of 1,000; double plays; 614's row "a runner only" and its six outcomes of 100 chances.
**Owed reads on `hbfw2`, same seasons, print them:** 628a's rows; runners' going rates on first to third and second to home at the 10th, 50th, 90th by runner (30 chances or more); how often a runner already stealing third is looked at by `BALL.second`'s rule.

## What cancels (say for each whether your gates see it)
Short throws lost too often against long ones too seldom; soft grounders against hard; the second baseman's throws against third's and short's; too few outs lost against each too cheap; fumbles up at third and short against down at pitcher and first, level in total.

## The verdict
Every gate with pass or miss, its told range and the four seasons' lowest and highest. **A sheet only if every gate passes.** One miss: say which mechanism owns it and stop; no second candidate in this step.

## Rules
Nothing in `js/` or `tools/tests`; the copy stays outside the repository; only the patch file, scripts and counts are committed. **A reader prints counts, never a play's words: no play text with players' names in any committed file or printed output.** MLB's and Retrosheet's data outside the repository (the Retrosheet notice in the report); Python on downloaded data with `-I`. Commit and push often, each commit ending with the two closing lines your environment gives; no model names in files. Spread and percentiles with every measure. A fit is not a measurement: say which each number is. A group sorted by an outcome is never then read on that outcome. A level made of misses that cancel is not a pass. No new rating and no change to Hands' meaning. Nothing to `main`, no pull request, `docs/plan.md`, `DESIGN.md` untouched. **Check your context before the judged seasons are played (it should be under 200,000 tokens); if it isn't, write `tools/lib/audit/r24-07b2y2/HANDOFF.md` with the patch proved on the build seeds, and stop without playing them.** Say in the report how full your context was at the end.

## Report (section 650)
The answer first: outs lost by kind and who, against MLB, and whether every gate passed. Then told and got; the gates' table; what cancels; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
