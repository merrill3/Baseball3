# Step 4b10h: what a mph of bat speed pays on contact (a refit behind levers, off by default)

**One goal:** a mph of a hitter's usual bat speed brings MLB's exit speed and MLB's cost in squared-up balls, with the league's exit speeds where MLB's are. Report in `state.md` section 530. Branch `claude/r24-04b10h`. Opus, medium. A small step: league-wide numbers only.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 528a (part 1), 529, 529a; `js/core/pitch.js` from the bat's speed to the exit speed (`SWING.barrelCost`, `hard`, `along`, `slow`); the same names in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24arch/{powermix,powerpay,hitspread,powerhalf}.py`, `tools/lib/audit/r24-04b10f/{recev.js,fitev.py,price.py}`, `tools/lib/audit/r24-04b10g/` (season reader).

**Always on:** `tools/lib/audit/r24-04b10g/arms/p2.json`. **Misses don't move:** nothing that decides whether the bat meets the ball is touched.

**What MLB shows** (528a): between hitters a mph brings +.68 ± .03 mph of exit speed and -1.25 ± .06 points of squared-up balls; one hitter who gains a mph, +.48 ± .07 and -1.36 ± .22. Ours +.81 and -.43. Today's game had +.70 and -.76, so the levers of 4b10 opened part of it.

**Part 1, on MLB (short).** Where does the fast bat lose it: on every ball or on the poorly met ones, by pitch kind, by the bat's direction? The whole curve of squared-up share (exit speed over the most possible) for the slowest, middle and fastest thirds of bats, MLB beside P2. And why did the levers open the gap (P2 against today, same curves)?

**Part 2, the refit.** Begin with `SWING.barrelCost` (the owner chose that a faster bat costs exit speed; its size is ours to fit). A second number only if part 1 shows the loss sits in one kind of contact. Then the league's level, so that 95+ mph and homers come back: fastballs 41 % at 95+ (MLB 44).

**How to work:** paper first, told numbers written down, then seasons 104 to 107 (two tries at most), judged once on **377 to 380** beside P2 and today's game on the same seeds.

| Measure | MLB | P2 | Passes at |
|---|---|---|---|
| Exit speed a mph of usual bat speed (path held) | +.68 | +.81 | +.60 to +.76 |
| Squared up a mph, points | -1.25 | -.43 | -1.6 to -.9 |
| 95+ mph a ball in play: all; fast, breaking, change | 39.6; 44, 35, 33 | 38.5; 41, 35, 35 | within 1 point; within 2 |
| Exit speed curve (`whole.py`), slowest and fastest third of bats read too | 1 | - | no worse than P2 |
| True spread of homers; wOBA; wOBA on contact | 1.17; .024; .043 | 1.21; .025; - | 1.0 to 1.3; .020 to .027; .036 to .050 |
| Tie of strikeouts with homers; with wOBA on contact | .53; .68 | .52; .65 | .43 to .63; .55 to .78 |
| Homers a team-game; runs | 1.14 | 1.06; 4.39 | 1.10 to 1.19; 4.30 to 4.60 |
| Misses' spread; own swings; strikeouts | 5.90; +.96, +.38; 22.3 | 6.13; +.82, +.37; 22.4 | as P2 (nothing here should move them) |

Read as well: ten points of Raw Power, Contact and Barrel alone, in runs (`onerating.js`; Raw Power 7.7, Contact 2.2; 🚩 stop if Contact falls to .3 or below); homers and wOBA on contact a mph; hard flies' homers; the spread of squared-up share between hitters (MLB 5.6 points raw, ours 3.9).

**Stop rules:** two tries. If exit speed and squared up can't both hold, or homers' spread falls out when they do, stop on paper and show the clash. If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `8f71bea7`; levers on: `gametest.js 1000 7`. No downloaded packages or MLB data in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
