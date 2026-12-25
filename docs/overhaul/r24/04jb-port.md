# R2.4, the joint build, packet 2: `q3` into the game (the brief)

*Dec 25, 2026; the architect, session 3; Claude's defaults. Report 513. The only session that changes `js/`.*

**The question:** does the game play `q3` ball for ball, in at most half as much time again as today's?
**Read:** `state.md` 512a, 512, 511b, 511c; `ARCHITECTURE.md` on the pitch, the ball and `tune.js`. **Starts from:** `tools/lib/audit/r24-04jb/arms/q3.json` on 4b15e's copy with `lever15e.py`, `lever15f.py` and `lever04jb.py`.

## Do, in this order (branch `claude/r24-04jb-2`)
1. **Port it as real code, not as levers.** The arm's numbers go into `tune.js`, each with a short line on what it does and where it was measured. The parks' fences move in `teams.js` as each park's own points (511c's rule worked in). **Take out what it replaces:** dead numbers and branches go.
2. **Prove it:** seasons 901 and 104 in `js/` are the copy's `q3` ball for ball. Commit and push here before anything else.
3. **Then the time.** Today's game 34 to 35 ms, `q3` 59 to 62. **Gate: at most 1.5 times today's; aim 1.25.** Profile first and say where the time goes. Speed that keeps every ball the same comes first. A change that moves balls (a coarser step in the flight, say) is shown on seasons 901 to 904 and `whole.py`, and is taken only if no gate or curve moves by more than its noise. Never trim a model piece to save time: write to me.
4. **What hangs on the old ball:** tests that hold old numbers (say which and why each moved), the page's own drawing of the flight if it makes its own, saves started before (the owner doesn't mind losing old leagues), `ARCHITECTURE.md` and `DESIGN.md` where they describe the ball, contact or fences.
5. **Look at the drawn parks:** fences moved by up to 7 ft. Open three parks at both sizes; say whether drawings and engine still agree. Change no drawing.

## Gates
Ball for ball; time; `test.js`, `gametest.js 1000 7`, `boot-check.js`, `seasontest.js`; the ratings' worth is recorded, not gated (`node tools/calibrate.js`; no re-fit of the step tables).

**Not here:** the outfielders' run in and double plays (`04jb-field.md`, another session on a copy: I'll send you its result to add at the end), aim, whiffs, ratings. **Seasons 353 to 400, 425 to 472 and 505 up stay unplayed:** the judge comes after both.
**The report:** verdict first; what failed; numbers in and out; defaults; what isn't verified; next prompt. Short and plain. No model names.
