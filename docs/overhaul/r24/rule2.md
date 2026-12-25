# R2.4: the big test's rule, rewritten (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default after the plan review (`plan-review.md`, 1.2). A measuring packet: no game is played, nothing goes into `js/`. It may run beside 4b14.*

**Why.** Packet 3's test (`04b9j-swing-ball.md`) asks for no line of 490 missed and 75 % by the tool. The tool gives 0 % at every length for `p2c`, though its misses are tiny, and some lines still hold us to *today's engine* (`j worth`, `g worth`) after 495g and 496t said MLB's. A test nothing can pass teaches nothing.

**The question:** what rule would a real MLB season pass, and an engine with a real fault fail?

## Do (branch `claude/r24-rule-1`, report **501**)
1. **Sort the 499 lines** of `r24-04b9j/rulej.json`: *gate*, *guard*, *recorded*, *drop*. Beside each: MLB's number (never today's), what it trades against, and the later step that moves it (`map.md`). A line that a later step moves is recorded. "Today" stays only where MLB has no number: tests, old saves, game time.
2. **Gates, 30 at most:** what the step is for and what a player sees: runs, homers, strikeouts, walks, BABIP, doubles, triples; hits by kind of ball; misses, swings, fouls and run value by pitch type; misses up and down. All must hold.
3. **Guards:** the rest. The number allowed out comes from MLB: read each recent season (2024, 2025, 2026; 2021 to 2023 as a check) against the other two by the same lines. None may be out by more than a size you set the same way.
4. **The 114 checkpoints** join as one line: at most N out, N from today's plan (36 on `p2c`, an MLB season 2 to 9, steps to come). Say what you'd set and why.
5. **Write the rule and commit it, then read `p2c` by it** (its 11 stored seasons, `r24-04b13/out/seasons/`). Don't move a band after that.
6. **Two trials:** the chance that an engine with MLB's numbers passes on 48 seasons (75 % or more), lines tied as they are in the stored seasons; and that five planted faults fail (today's grounders; `k4`'s flies; misses by height as before 4b9; strikeouts 1 point high; homers 8 % high).
7. **The debt list:** in `js/core/tune.js` and the arm `p2c.json`, every lever whose own note says it was set away from MLB's measured value to save another number. A table: lever, MLB's, ours, what it saves, which step pays it. Start: `BALL.bounceUp` .33 (published .38 to .60), `SWING.pathLA` (4 degrees an SD, MLB's angle 2.5), `pathPull` halved, `PIT.soft` .89.

**Stop and write to the architect** if no rule passes both trials. Seeds 353 to 400, 425 to 480 stay unplayed.
