# Step 7b2h7b: the flight by side, with the bat's own tilt and level direction (a sandbox paper; nothing under `js/`; no season, no seed; NO VERDICT; report 746)
**Your branch: `claude/r24-07b2h7b`. Bench: 732's (`tools/lib/audit/r24-07b2h7a/`: `lib7a.py`, `aimed.py`, `fly7.js`, `gates7a.py`, `part2.py`). Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 732, 732a, 732b (by offset); `docs/overhaul/r24/gemini/pulled-high-flies.md` from "Short form of the answer" to the end; `tools/lib/audit/r24-q34/test34.py` and its `out/test34.txt`; 732's `plan.md` and the bench files above.

## Why
MLB's balls ask for drag that falls from the opposite line to the pull line and for a fifth less lift at the opposite line (732). Our flight charges sidespin 1.472 times a backspin's drag, which has no physical ground; it was a cover. The measured cause (732b): at like speed, launch, direction and climb, 10 degrees more BARREL TILT (`swing_path_tilt`) costs 3.9 ft at the opposite line and gains about 1 on the pull side. Our spin knows only the bat's climb.

## Do
0. **Proof:** 732's row by side at launch 30 to 49 comes back on your bench with six deals (within 1 ft a cell), and test34's part A2 on MLB's feet comes back to the digit.
1. **The rows no fit will see, on today's flight.** Run test34's fits (A2, A3, A6: carry on speed, launch, direction, year, climb, barrel tilt, and with the bat's level direction) on OUR flown feet for the same balls, six deals. Print ours beside MLB's. Today's tilt row must be near 0; the climb's row tests our backspin rule by side (MLB: +.4 +3.0 +4.1 +4.0 +3.4 +.9 at launch 30 to 45; -.5 +.8 -1.4 -5.0 -9.4 -12.6 at 20 to 29).
2. **Forms, written in `plan.md` and pushed before any fit or any flown row of theirs:**
   - (a) sidespin's drag multiplier at 1, nothing else changed (nothing fitted);
   - (b) (a) + the barrel's tilt turns part of the backspin into slice: one or two constants;
   - (c) (b) + sidespin from the ball's starting direction less the bat's level direction, in place of the direction alone;
   - (d) the outside answer's own: an uneven cut by direction alone (a smaller slope on the pull side), no bat columns.
   You may add one form of your own there. Plain drag and lift levels may be refit with each (two constants). Fit on EVEN games, feet and seconds together; aim with `aimed.py`.
3. **Judge on ODD games:** 732's gates (feet by launch, seconds, five sides, hang by side, homers of 100) and part 1's rows, which no fit saw; the hook's size by side (85 to 90 ft at the opposite line is what 545 found; say what each form gives); the pulled row apart for homers and balls that stayed in. All years and each; both hands and each. Say which constants trade against each other (their correlations).
4. **What the game would need:** does the engine's swing have a barrel tilt and a level bat direction at contact today (`js/core`, read only; say what exists)? From MLB: the tilt's mean and spread by pitch height (thirds) and by batter (the spread between batters' means), counts only.

## Told beforehand (the architect)
1. **Form (a) alone leaves the opposite line 8 ft or more long:** 4 in 5. 2. **Today's climb row at launch 20 to 29 on the pull side is within 4 ft of MLB's -12.6:** 1 in 2. 3. **Form (b) or (c) gives the tilt's row at the opposite line within two errors of -3.9 on odd games:** 1 in 3. 4. **Hang at the opposite line falls from .24 s long to under .10 under (b) or (c):** 1 in 2. 5. **Some form reaches every one of 732's gates on odd games:** 1 in 5.

## Rules
Own branch only; never `main`; no pull request; none of the five docs; nothing under `js/` or `tools/tests`. No verdict and no build proposed: the architect rules. Every form and every gate is written before its rows are seen; anything chosen after is said so. MLB's side: counts and fitted numbers only; no play text, no names, no raw rows printed or saved; never print a downloaded file's first lines; data stays outside the repository; Python on it with `-I`; if files must be fetched again, 732's `fetch.sh` routine, a generic User-Agent, one request at a time, stop if a site refuses. Write only into `tools/lib/audit/r24-07b2h7b/`; before each commit `git status --short` shows nothing outside it and `state.md`. Long fits in the background. Order if room runs short: 0, 1, 2a, 2b, 3 for those, then 2c, 2d, 4; a `HANDOFF.md` names what isn't done. Stop at 70,000 tokens by your own estimate; start the report at 52,000.
