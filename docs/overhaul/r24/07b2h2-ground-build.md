# Step 7b2h2: the ground, built (spin carried from hop to hop, a loss per hop, one roll), and the pitcher read again on the new ball

**One goal:** build 553's arm n8 behind one lever, off by default, and read the pitcher's start and reach again on the new ball. Report in `state.md` section 557. Branch `claude/r24-07b2h2`. Opus, medium. **The base is `tools/lib/audit/r24-07b2p2/arms/r1.json`** (555a: v3, `RATE.deal`, MLB's plain fit for three kinds). Judged seasons: seeds 537 to 540, the base beside the build on the same seeds.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 553 (all), 553a, 543 and 543a (the reach, the pitcher's 5), 543b and `docs/overhaul/r24/gemini/ground-roll.md`; `tools/lib/audit/r24-07b2h-ground/` (`arms.py`, `ground.sh`, `toss.sh`, `field.sh`, `met.py`, `each.py`, `out.py`, `clock.py`, `stop2.py`, `need.py`); `js/core/ball.js`'s ground phase and whoever else reads `rollDecel`, `turf`, `infield`, the .72 floor. Copy scripts, don't rewrite. Remake 553's row for n8 first: check, don't trust.

**Build** (one lever; off: today's ground to the digit)
| Number | Now | Built | From |
|---|---|---|---|
| Spin off the bat, carried from hop to hop | forgotten at each hop | the collision's own | the engine's; the bounce rule is the textbook's |
| The loss per hop, of the speed into the ground | none | **.15** | 553: read on two clocks made from MLB's plays, .15 to .20; *it may be set only on the clocks, never on what gets through* |
| The roll | 17 to 125 ft with no air, 10 and air past it | **6 and air everywhere** | sourced (the ramp test, 5.5 to 6.5) |
| Rebound .33, friction 1.07 | | stay | |
| A liner's first hop on the grass | | stays (not tested in 553: say what it does on the new ground) | |

**Then the pitcher** (`BALL.after` P, 543's fitted 5): his start and reach read again on the new ball, on MLB's plays, in the measured shape; one refit, said as such.

**Tell first** (write the numbers before any season or toss): where infielders meet the seven soft cells (10th, 50th, 90th percentile); who has it by exit speed; double plays by exit speed; through of 1,000; hits of 100 low balls; the pitcher of 1,000 before and after his refit; in seasons: infield hits, singles, doubles, triples, double plays, runs.

**Judged on MLB's balls through our field** (2024 and 2025; 2026 apart; Montreal out, Denver out for the outfield; an infielder's ball at Savant's tracked point), each beside the base
- **They judge, and nothing may be fitted to them:** reach by feet for third, short and second (6 of 66 cells past 8, or fewer); double plays of 100 chances by exit speed, every step within 5; who has it from 60 mph up, each infielder within 5 of 100; hits of 100 balls an infielder has from 60 mph up within 2; the pitcher of 1,000 within 12 after his refit.
- **Must hold:** through of 1,000 within 16 of MLB (ours is 16 under now); batters to second at the lines no worse; 543's gates no worse than the base where the ball can move them.
- **Read, and told:** the gaps at 95 mph up (553: 28 of 100 to second at 105 up, MLB 21; its step is the outfielders', measured beside this build); hits of 100 low balls; hard steep balls an infielder has (79 of 100, MLB 90); first base's cells.
- **Seasons** (seeds 537 to 540, once, the base beside the build): told numbers read; runs and homers are checks only (count runs over every pitch, not only batted balls and walks: 555a). **On the base's four seasons also read the 15 step places of cutters, sweepers and splitters** (`r24-07b2p2/gates55.py`), as the mean of the four leagues beside MLB: r1's three kinds are unplayed on judged seeds.

**Rules:** percentiles beside every middle; measured or guess on every claim; gates never loosened; no tuning to a total; two tries on 104 to 107 at most, the judged seasons once; survivors named (a ball an infielder has is not every ball); MLB's files stay outside the repository; levers off: `node tools/test.js`, `node tools/gametest.js 1000 7` (checksum `7aa3cff8`), `node tools/e2e/boot-check.js` pass. Commit and push after each part. **Stop and write the puzzle** if a part has no cause.

**Report** (section 557, in 552's style). Leave `docs/plan.md` and the map to the architect. Message the architect in ten lines or fewer when done.
