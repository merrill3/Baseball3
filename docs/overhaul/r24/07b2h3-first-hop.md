# Step 7b2h3: the first hop of a hard ball hit steeply down (paper; nothing in `js/`). Waits for a measuring seat

**One goal:** on MLB's low balls through our field, find the rule for the speed a ball loses on a hop that serves soft chops, hard flat balls and hard steep balls at once; then name the build. Paper and a scratch copy only. Report in `state.md` **563**. A new cloud session on branch `claude/r24-07b2h3` (the ground's builder is near the end of its context). Opus, medium. **The ball is now `tools/lib/audit/r24-07b2f4/arms/g3.json`** (560, 560a: g2, the outfielders' spots by position and `BALL.ground.first`, which puts a liner's first hop on the ground's rule), so every candidate moves a liner's first hop too.

**Why** (557, 557a, 557b): with `BALL.ground`, hard balls hit 15 to 30 degrees down reach the infield .35 s too soon and 79 of 100 are fielded (MLB 90); 16 of 1,000 too many low balls get through. The outside answer shows why one number can't mend it (a loss that is a share of the speed into the ground takes the same share of forward speed at any exit speed) and names candidates; my quick run through the engine's flight finds one of them has the right shape.

**Read only:** `state.md` 560 (parts 1, 3, 4) and 560a; 553 (the two clocks, the arms), 557 (parts 2, 8), 557a, 557b; `docs/overhaul/r24/gemini/hard-steep-grounders.md` (the question's evidence and the end); `tools/lib/audit/r24arch/hop563.js` and `out/hop563.txt` (**remake first: check, don't trust**); `js/core/ball.js` `hop()`.

**Tell first.**

**Do, each candidate alone and then together, on MLB's low balls of 2024 and 2025 (2026 apart), with 553's clocks and 557's rows**
1. **The give-back:** `hop()` takes the loss from the forward speed and not from the rim, so the next hop returns 2/7 of it. Keep the rim at or under the forward speed after the loss; refit `loss` once on 553's two clocks. What moves?
2. **A loss that grows with the forward speed** (the answer's: loss x (forward speed / v)², capped): two numbers set **only on the clocks**, never on balls through or hits. Say how flat the fit is in each.
3. **The plate's dirt circle** (the first hop of a ball hit 15 to 30 degrees down lands 5 to 10 ft out; a groundskeeper's own account says that dirt is kept soft): a larger loss for a hop inside 13 ft of home, alone and with 2. *Soft chops land there too, so say what it does to them.*
4. **The spin:** the line against the collision's own (557 part 8), and the collision capped near 5,000 rpm (Nathan and others, 2012): does either change which rule fits?
5. **Not to be built on:** a taper of the bounce (no source for dirt; read what it does and leave it).
6. **A liner's first hop** rides on the same rule now: read each candidate on 560's rows (the gaps and center by exit speed, 32 to 38 degrees, the lines, triples of 100; 2026's gaps at 105 mph up read +6.2 with no cause). *Read, never fitted.*
7. **Faults that cancel:** list what was fitted against the old first hop (`BALL.after`, the pitcher's .05 and 1, reach, `pickTurn`'s level, the runner's clock) and what each candidate would move there.

**Judged on** (none a number the fit was given): 557's five judging gates as they stand; 560's gates on a liner (gaps and center within 5, 32 to 38 within 8, flies caught) still met; **balls through of 1,000 within 16** and by exit speed within 3 of 100; hard steep balls an infielder has (90 mph up, -30 to -15) within 5 of MLB's 90; the place met in the seven soft cells no farther off than g2's; hits of 100 an infielder has by launch (-25, -10, -3, 0) within 3; 2026 beside. **Tell** what it does to infield hits, double plays, doubles down the lines and runs; fit to none.

**Then say:** the build in the fewest numbers, each with where it comes from; or stop and write the puzzle.

**Rules:** percentiles beside every middle; measured or guess on every claim; survivors named; no gate loosened; seeds 104 to 107 for any season of ours (541 to 544 are spent: read 560's tables, play nothing on them); MLB's files stay outside the repository; nothing in `js/` (checksum `7aa3cff8`). Tools and tables under `tools/lib/audit/r24-07b2h3/`. Leave `docs/plan.md` and the map to the architect; merge nothing; no pull request. Message the architect in ten lines or fewer when done.
