# Step 7b2e: hard contact and the bat's direction (paper, then one build behind levers, off by default)

**One goal:** our hard-hit balls come off bats turned as MLB's are, so hard flies go to each part of the field as often as MLB's, the opposite line above all. Report in `state.md` section 538. Branch `claude/r24-07b2e`. Opus, medium. You are the only session changing `js/`.

**Always on:** `tools/lib/audit/r24-07b2d/arms/g.json` (accepted as the base, 537a). "Base" below is that arm.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 537 (part 3), 537a, 535b (part 2), 534 (part 2); `tools/lib/audit/r24-07b2d/plan.md` 1.2 and 1.3 with `line.py`, `line2.py`; in `js/core/pitch.js` the swing's timing, bat speed, `collide` and the direction (`SWING.steer`); `SWING` in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24-07b2d/` (`judge.sh`, `run.sh`, `told.py`, the readers), `tools/lib/audit/r24-07b2c/` (`homers`, `evwhy`, `value`), `tools/lib/audit/r24arch/{joint,jointzone,jointtail,dircheck,evcurves,whole,hitspread}.py`.

**Not yours:** the flight (`BALL`), which balls stay fair, the collision's losses (`slip`, `whole`), the infielders (7b2f), the hand (4c). Montreal's park stays out of every test.

**What is known**
- Hard flies (98 mph up, 18 to 36 degrees), of 100, from the opposite line to the pulled line in steps of 7.5 degrees: MLB 2025 `1.7 3.2 5.5 7.3 9.1 10.2 11.2 10.6 10.8 11.1 10.5 8.9`; base `3.8 4.5 6.2 7.3 8.5 9.8 9.4 9.4 10.0 10.5 10.8 9.8`. Spread 22.0 degrees in MLB, ours 23.9. Today's game is no better (`r24arch/out/jointzone.txt`).
- Past 30 degrees the other way: MLB 4.8 of 100 hard flies, ours 8.5. Of the 3.7 too many: 1.2 the rule's "met under", **1.7 our bats** (on hard contact their direction spreads 19.2 degrees, MLB 17.5), .8 the flight's turn (537 part 3).
- 537's told mend, `steer.under` 10 to 20 % less on hard balls only, is a size with no cause shown. At 86 to 98 mph we already send as many balls there as MLB.
- The balls we send to the opposite third are .8 mph harder, 1.2 degrees higher and 1.1 degrees nearer the line than MLB's, so 46 of 100 leave the park (MLB 36).

**Part 1, paper** (MLB 2024 and 2025 to fit, 2026 to read; every curve as percentiles, never a mean alone)
1. **The fork, written before you measure: why is our hard contact spread wider in the bat's direction?**
   - *A, the bat:* in MLB a swing that meets the ball late and deep, turned the other way, is slower (the bat is still speeding up), and one far out front has passed its best. Read bat speed and exit speed against the bat's direction and against how deep the ball is met, MLB beside ours: percentiles 5, 20, 50, 80, 95 in each band, left-handed and right-handed apart. If ours lose less at the ends, that is the cause.
   - *B, the meeting:* bat speeds agree, but how squarely the ball is met depends on the bat's direction in MLB and not in ours (speed kept, as 7b2c read it, by direction).
   - *C, the place:* both agree, and the spread comes from where pitches are (inside, outside) and which are swung at. Then it is the direction rule's or the swing choice's; say which.
   - Give each its share of the 1.7, and say what is left.
2. **"Met under":** is `steer.under` too strong on hard balls in MLB's own swings (none of our balls in the reading)? If a cause from 1 already takes the hard balls away from the line, refit it after, not before.
3. **Survivor bias:** MLB's hitters who hit hard the other way are a chosen few. Read the curves within hitters (the same hitter's late and early swings) as well as across them, and on hitters under 100 balls touched.
4. Show the reach: one point that meets every row of Part 3. Write the told numbers for **every** row before you build, and name the rows you expect to fail.
5. **Stop line:** if no cause you can show on MLB's swings accounts for at least half of the 2.9 (the bats' and the rule's parts), stop. Write the puzzle with its full tables for an outside question. *Don't build a size without a cause.*

**Part 2, build:** one mechanism, each lever read alone. Misses, fouls and launch mustn't move by more than chance; if your cause moves them, say so before building and message the architect.

**Part 3, seasons.** 104 to 107 (two tries at most), judged once on **429 to 432**, beside the base and today's game on the same seasons.
| Measure | MLB | Base | Passes at |
|---|---|---|---|
| Hard flies past 30 degrees the other way, of 100 | 4.6 to 4.9 | 8.5 to 8.8 | 6.3 or less |
| ... the twelve steps above | | | each within 1.5 |
| The bat's direction on hard contact, spread | 17.5 | 19.2 | 18.3 or less |
| Bat speed and exit speed by the bat's direction, five bands, percentiles 5 20 50 80 95 | read on paper | read | each within 1.5 mph, or no farther than the base |
| Homers of 100 hard flies, opposite third (537's row) | 36 | 46 | 41 or less |
| Homers pulled past 20 degrees, right; left | 58; 61 | 54.0; 57.5 | within 4 |
| Exit speed in the wrong place; speed by launch, 535a's rows | 2.4 | 1.4 | 1.8 or less; no row's quantile out that the base has in |
| Grounders by direction; fair launch, in the wrong place | .9; .7 | 3.9; 2.5 | 5 or less; 3 or less |
| Fair balls in the wrong place, all three (`joint.py`) | about 4 | 7.3 to 7.9 | no worse than the base |
| Homers; runs | 1.144; 4.45 | 1.159; 4.40 | 1.104 to 1.185; *read* (7b2f still to come) |
| Strikeouts; walks; fouls | 22.3; 8.2; 50.8 | 22.7; 8.2; 51.3 | 21.8 to 22.9; 7.9 to 8.6; 50 to 51.5 |
| `whole.py`, typical curve; `hitspread.py` | 1 | 1.5 | 1.5 or less; no spread farther from MLB than the base's by more than its error |

Read as well, don't mend: what a mph of bat speed and ten points of Raw Power are worth beside the base (537 read .44 for Power, the base before it .57); soft balls (86 to 98 mph) past 30 degrees the other way, which are right now and must stay so; doubles by launch (`jointdoubles.py`); left-handed against right-handed pull.

**Stop rules:** two tries. If something is off and you can't show why, write the puzzle down with its tables and stop. Don't tune toward homers or runs. Levers off: every test in `CLAUDE.md`, checksum `7aa3cff8`; levers on: `gametest.js 1000 7` and the list of tests that fail beside the base's six. MLB's files stay outside the repository; no downloaded packages in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
