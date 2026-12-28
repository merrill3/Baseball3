# Step 7b2f3: the outfielders and a hard low ball, on the new ground (paper; nothing in `js/`)

**One goal:** find, on MLB's own balls, why hard low balls get past our outfielders in the gaps and up the middle and too seldom beat them at the lines, now that the ground is right; and name the build. Paper and a scratch copy only. Report in `state.md` section 559. The 7b2h2 session carries it on, on its own branch. Opus, medium.

**Why now** (557, 557a): the ground's build passes every gate that judges, and bares the outfield. On MLB's balls with arm g2: batters to second in the gaps 13 and 28 of 100 at 95 to 105 and 105 mph up (MLB 7 and 21); at the lines 53 and 54 at 75 to 85 and 85 to 95 (MLB 69 and 70); triples on low balls in the gaps 1.3 of 100 (MLB .4). In seasons: triples .184 a team-game (MLB .137), runs +.14. **g2 isn't the base until this is mended** (553a's rule: "the gaps no more than 6 over, or the outfielders' step comes first").

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 557 (parts 4 to 6), 557a, 544c, 548a (the turn), 544d and `docs/overhaul/r24/gemini/outfield-rest.md` (leads, not inputs); `js/core/ball.js`: how an outfielder starts, runs to a ball on the ground, and what he does with one he can't cut off. Base ball: `tools/lib/audit/r24-07b2h2/arms/g2.json`.

**Tell first** (before any toss; I tell mine in 557a).

**Do, each cause alone and then together, on MLB's low balls (launch under 20) that reached MLB's outfield, through our field**
1. **What ours does, written down from the code:** where he stands (`BALL.spots`), when he starts, the line he runs, the point he takes the ball at (the first he can reach, or deeper), what happens when no point can be reached before the ball is past him, and how the wall and the corners end it. *553 guessed "he takes it at the first point he can"; settle it.*
2. **What MLB's do, as far as public data shows it:** where the ball is picked up (direction and depth: say how each ball's place is recorded and whether depth can be trusted), seconds till a fielder has it (a clock made from what batters and runners then do, as 553's two clocks: say how much it leans), by direction (lines, 32 to 38, gaps, center), exit speed and launch, the 10th to 90th percentile. Savant's outfielder jump (reaction, burst, route) and its positioning pages are published: use what they give.
3. **The candidates, one at a time:** (a) his line to the ball: straight to the nearest point of its path, or a deeper cut-off (a margin that grows with the ball's speed); (b) where he starts: depth and shade toward the gaps by hitter, and the spread from play to play (ours is one bell); (c) his start and top speed against Savant's jump; (d) the ball past the infield: a liner's first hop and what the carried spin does after it (557 part 5), and whether a pulled ball's side spin carries it toward the line on the ground (ours has none); (e) the lines' own: the corner, the side wall, foul ground; (f) left against right field.
4. **Which of them move which row,** and whether one small set brings the gaps, the lines, center, the triples and 548's bands inside together **without touching the infield's rows** (557's gates that judge must read the same).
5. **Faults that cancel:** list every number fitted while the ball died in the grass that reads an outfielder's seconds (`chargeGain`, `gather`, the turn, `throwLong`, 510's doubles).

**Judged on** (MLB's balls, 2024 and 2025; 2026 apart; Montreal and Denver out): batters to second of 100 hits by direction and exit speed (20 cells; within 5 in the gaps and center, within 8 at the lines, none worse than the base r1 by more than 3); triples of 100 by direction within 1; seconds till he has it at the 10th, 50th and 90th percentile by exit speed; 548's eight bands no worse than r1. **Fit nothing to runs, doubles or triples a team-game:** they are told and read.

**Then say:** the build in the fewest numbers, each with where it comes from; its gates (none a number the fit was given); told numbers for seasons. Or, if no cause shows for a row, stop and write the puzzle with its full tables.

**Rules:** percentiles beside every middle; measured or guess on every claim; survivors named (only balls that got through MLB's infield are thrown; MLB's written depth for a hit is where it was fielded); no gate loosened; seeds 104 to 107 for any season of ours; MLB's files stay outside the repository; nothing in `js/` (checksum `7aa3cff8`).

**Report** (section 559, in 557's style). Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
