# R2.4, the joint build, the second port (the brief)

*Dec 26, 2026; the architect, session 3; Claude's defaults. Report 517. The only session that changes `js/`.*

**The question:** does the game play `a3` ball for ball (new flight, MLB's outfielders, the two double-play mends, balls met out in front), in at most half as much time again as the game before the joint build (35 ms on the old measure; 15.7 to 16.1 ms in 513's)?
**Read:** `state.md` 516, 516a, 515, 515a, 514, 513, 513a. **Starts from:** the game as it is on the architect's branch (`q3`, 513) and `r24-04b23/arms/a3.json` on its copy.

## Do, in this order (branch `claude/r24-04jb-4`)
1. **Port as real code, not levers:** `r24-04jb4/port.diff` (`ball.js`; it holds 514's mends) and `r24-04b23/port.diff` (`pitch.js`), by hand where the lines moved. Numbers into `tune.js`, each with a short line on what it does. Drop what they replace (516 names five; 512's outfielder patch; the measuring levers).
2. **Prove it:** seasons 901 and 104 are the copy's, ball for ball (`r24-04jb2/proof.js`). Push before anything else. **Change no numbers.**
3. **Time,** if it is over the gate: only speed that keeps every ball the same.
4. **What hangs on it:** tests that hold old numbers (which, and why each moved; never looser without saying so), the drawing of plays (outfielders slowing at the wall, runners doubled off, the relay at second), and **the parks' run effects** (`tools/parks.js`, 513 point 4). *Montreal's is measured for its own number only; it stays out of every other test.*
5. **Record the ratings' worth** (`calibrate.js`), beside 513's.
6. `ARCHITECTURE.md`, `DESIGN.md` where they describe the ball, contact, fielders or parks.

## Gates
Ball for ball; time; `test.js`, `gametest.js 1000 7`, `boot-check.js`, `seasontest.js`.
**Not here:** any refit; 516's open misses. **Seasons 353 to 400, 425 to 472 and 505 up stay unplayed:** the review and the judge come next.
**The report:** verdict first; numbers in and out; what moved in tests; defaults; what isn't verified; next prompt. Short and plain. No model names.
