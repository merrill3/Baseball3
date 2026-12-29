# Step 7b2z: Daring across plays: is it one trait, and what goes with it (paper, MLB only; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2z` from the work branch. **Report:** `state.md` section 649 (two hashes). **Based on:** docs version 598; 642, 642a, 644b; DESIGN.md section 10, "Running".

## Why
The owner chose a hidden runner trait named Daring (Dec 29, 2026) and asked for **the correlation between baserunning and speed measures and daring**. 642 measured it on one play (the man on second on a grounder): one sd is 8.7 of 100 goings, it lasts from season to season, speed gives 4 of 100 of the difference between runners and Savant's extra-base runs 3. Before Daring is built wider than that play, we need to know whether the runner who goes on a grounder is also the one who takes the extra base on a hit, tags up, and steals: **one Daring, or a habit for each play**; and how it sits with Speed, Baserunning and age.

## Read first
`CLAUDE.md`; `state.md` 642 (the habit: how direction, the ball's speed and the fielder were taken out; the year-to-year reading; "What's his is his own") and 642a; `tools/lib/audit/r24-07b2q7/HANDOFF.md` (the rebuild; Savant's baserunning file's address is in `r24-07b2q8/HANDOFF.md`); `tools/lib/audit/r24-07b2o/HANDOFF.md` (Retrosheet's codes: runner advances, the going mark in the pitch string); 644 (the going mark tested).

## Tell first (pushed before each part is read).

## Parts
1. **Each runner's lean, play by play, MLB 2024 to 2026, a runner-season at a time, each with the situation taken out** (what an average runner does on that ball, in that state) **and its own error:**
   - going to third on a grounder from second (642's, rebuilt);
   - first to third on a single, second to home on a single, first to home on a double: **tries** (went, safe or out) against held, by where the ball was hit and by whom it was fielded, outs apart;
   - tagging from third on a fly, and from second, by the fly's depth;
   - steal tries of second for each chance (first base, second open), and the going mark with fewer than two out;
   - Savant's leads off first and second.
   **Say what each count is made of and who scored it.** Outs on the bases apart from tries: a daring runner and a poor one both make outs.
2. **What goes with it:** sprint speed; Savant's baserunning run value and its extra-base part; age; position; times on base; and, where our game has the like, the rating it would be (Speed, Baserunning).
3. **The correlations, as a table with errors** (resample runners): every lean against every other and against part 2's measures; **raw, and corrected for each measure's own noise** (its split-half or year-to-year reliability: two noisy measures of one trait correlate weakly); and with speed taken out. **The whole shape, not only r:** for runners in fifths by one lean, the others' means; the 10th, 50th and 90th percentile runner on each lean beside chance alone.
4. **One trait or several:** how much of the leans' shared difference one factor carries; which plays sit outside it (the steal is likely the manager's as much as the runner's: test it by club and by year).
5. **Who isn't in it** (survivorship): runners with few chances; slow runners seldom on second with a base open; a runner thrown out often is held by the coach or loses the green light, so the daring who survive are the fast; a runner's lean read only on plays where the coach let them choose. Say which way each bends the correlations and by how much, where it can be bounded.
6. **What it means for the build, in plain words:** Daring as one draw a player or several; its size on each play; whether it is drawn free of Speed and Baserunning or tied to them, and to age; **each number measured (with its error and its years) or missing.** Nothing is built.

## What could cancel
A daring runner's extra tries against the outs they cost (a lean that looks like skill); speed standing in for daring where only the fast are sent; the club's or coach's habit standing in for the runner's; noise in one-season leans against a real lack of any link.

## Rules
Paper only, MLB only; no seasons of ours are played; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; **no MLB play text and no player names in any committed file** (runners by a number of your own; counts only); downloaded data stays outside the repository; run Python on it with `-I`; fetch only what is openly published and don't work round a refusal. Each year alone; an error over three seasons beside the error over the plays, the larger used. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens, stop after the part you are in, write `tools/lib/audit/r24-07b2z/HANDOFF.md`, and say so.

## Report (section 649)
The answer first: is Daring one trait, and what goes with it. Then told and got; the table; who isn't in it; what it means for the build; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
