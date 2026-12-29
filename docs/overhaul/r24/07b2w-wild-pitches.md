# Step 7b2w: the wild pitch's scale (a paper and one tune value in an arm; no line of `js/` changes)

**For:** a fresh session, on a new branch `claude/r24-07b2w` from the work branch. **Report:** `state.md` section 638 (two hashes). **Based on:** docs version 590; 637, 637a; `map.md` section 3 ("Wild pitches, passed balls and balks are in the game ... a guard ... MLB 0.34").

## Why
Our wild pitches and passed balls come to .51 a team-game on league seasons (.47 on `gametest`'s test teams, every lever off); MLB's are .34 (1,431 and 238 a league-season, 2024 to 2026). `WP.scale` (1.576, `js/core/tune.js`) was fitted in R2.3 when too few of our pitches reached the dirt. Since 4b10 our pitches land where MLB's do, so the scale is paid twice (637's reading; not yet shown by a run).

## Read first
`CLAUDE.md`; `state.md` 637 (its "Read this first" and the table's rows for wild pitches, passed balls, the third strike that gets away) and 637a; `js/core/tune.js` `WP` with its comment, and `js/core/game.js` `wildPitch` and what calls it (whole functions). `tools/lib/audit/r24-07b2o/` has MLB's counts and how they were made (`retro.py`, `out/retro.txt`, `out/shapes.txt`, `offwp.py`); `tools/lib/audit/r24-07b2r7/HANDOFF.md` says how an arm is run (`LEVERS`, `B3_TWEAK=tools/lib/audit/r24arch/tweak.js`; without `B3_TWEAK` the levers are silently ignored) and how seasons are played. The working arm is `tools/lib/audit/r24-07b2q2/arms/hbf.json` (`gametest 1000 7`: `d6d13505`); every lever off gives `7aa3cff8`.

## Tell first (pushed before each part is read).

## Parts
1. **Show the cause, don't take it on word.** The grid (`WP.grid`) is MLB's own chance by place. Apply it, with a scale of 1, to MLB's pitches with runners on (2024 to 2026, each year alone) and to ours: what does each give a team-game? If MLB's places with a scale of 1 don't give about .34, say what the grid leaves out (the clipped negatives, pitches the rule doesn't draw on: read `wildPitch` for which pitches get a draw) before anything else.
2. **Choose the value by a rule set before the seasons are read:** a scale of 1 (named) if on our seasons it reads within the seasons' own spread of .34; otherwise the value the grid's own arithmetic gives, with its reason. **Not a value fitted to make the total right.**
3. **Play, as an arm (a tune override, no code):** `hbf` and `hbf` with the new scale; and every lever off beside every lever off but the scale. Seeds 631 to 634 (unplayed; hashes pushed first; read once). Count from the log.
4. **Read whole shapes, MLB each year beside:** a team-game; per pitch with runners on; by the grid's rows and columns (depth and width); by pitch kind; by count; passed balls' share (`pbShare` .15; MLB 238 of 1,669); **by pitcher and by catcher: the spread across them** (a season's wild pitches by pitcher at the 10th, 50th, 90th percentile and the top one; MLB's the same; the owner agreed on Dec 26 that outlier wild-pitch pitchers may be left out, so say where ours stops); runners moving two bases (MLB 21 a season; ours none: named, not mended).
5. **The neighbours fitted on the same old seeds:** the third strike that gets away (`k3`; ours 62 a league-season, MLB 52): the same reading, the same rule for the value. Balks and pickoff throws that get away (`bk`; 170 and 152 against 178 and 154): confirm level; change nothing.
6. **What it moves besides:** runs a team-game (a check only, never tuned), steals tried (a runner who moved on a wild pitch can't steal that base), double-play chances, unearned runs.

## What could cancel
Too many wild pitches against too few steals of second (637: 420 short) in bases moved; the scale against the places (if a later step moves places again, the grid follows by itself: say so); wild pitches against passed balls inside one total; a few pitchers against the rest.

## Rules
`js/` and `tools/tests` untouched: the value is an arm's override only. Commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; downloaded data stays outside the repository; fetch only what is openly published and don't work round a refusal. Never play 585 to 590 or 627 to 630. Nothing to `main`, no pull request, `docs/plan.md` untouched. A guess is not a count: mark it.

## Report (section 638)
The answer first: the value, why, and what it reads. Then told and got; the shapes; decisions (Claude's defaults); what isn't verified; the arm's file and its `gametest 1000 7` and `8` checksums. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
