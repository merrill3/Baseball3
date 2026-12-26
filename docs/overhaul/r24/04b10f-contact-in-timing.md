# Step 4b10f: what a mistimed swing costs depends on the hitter (build behind levers, off by default)

**One goal:** hitters differ from each other as much as MLB's do again, with W2 on. **Never fit to the strikeout rate.** Report in `state.md` section 528. Branch `claude/r24-04b10f`. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 527, 527a; `js/core/pitch.js` `expect`, `resolve` (`SWING.mistime`, `SWING.pass`), `cpuTiming`; `js/core/ratings.js` where Contact, Vision and bat speed become numbers; in `js/core/tune.js` `SWING` (`contactAll`, `speedCost`, `effort`, `pathMiss`, `highLow`, `mistime`, `pass`). Copy scripts, don't rewrite: `tools/lib/audit/r24arch/{hitspread,bystrikes,ksum,homeedge}.py`, `tools/lib/audit/r24-04b10d/` (`whocontact.py`, `rec.js`, its fit and season reader).

**Always on:** `tools/lib/audit/r24-04b10d/arms/w2.json`; its league-wide numbers may be refitted only to hold the league's misses where they are.

**What MLB shows** (527 part 4): the best and worst thirds of hitters time the ball alike; at the *same* timing the worst miss 9.6 points more on fastballs, 11.2 on breaking balls, 13.5 on changeups.

**Part 1, on MLB (short).** At the same timing and place, how do misses depend on (a) the hitter's own miss rate on the *other half* of the games, (b) bat speed, (c) attack angle? Is the difference between hitters wider on well-timed swings, on mistimed ones, or the same share of each? Whole curves by direction, for the three groups. This decides the lever's shape.

**Part 2, the lever.** What sets a hitter apart in the *where* error today (Contact; the cost of a fast bat, an effortful swing, a steep swing) also scales what being mistimed costs (`mistime.cost`) or the reach, whichever part 1 shows. As few numbers as will do. **The price of power stays:** a faster bat and a steeper swing must cost as many more misses as in MLB. Don't tie Contact harder against power to get there (*owner's warning, 495j*).

**Part 3, only once part 2 passes on paper:** the small exit-speed refit 527 asks for (hard contact 1.5 points up), league-wide numbers only.

**How to work:** paper first (the same swings, new costs), told numbers written down, then seasons 104 to 107 (two tries at most), judged once on **369 to 372** beside W2 and today's game on the same seeds.

| Measure (`hitspread.py`, 300 or more batters) | MLB | W2 | Passes at |
|---|---|---|---|
| True spread of strikeouts | 5.57 | 4.07 | 5.1 to 6.1 |
| ... misses a swing | 5.90 | 4.66 | 5.4 to 6.4 |
| ... homers | 1.17 | 1.43 | 1.0 to 1.3 |
| ... wOBA | .024 | .031 | .020 to .027 |
| Tie of strikeouts with homers; with wOBA on contact | .53; .68 | .34; .50 | .43 to .63; .58 to .78 |
| Best less worst third at the same timing, fast / breaking / change | 9.6 / 11.2 / 13.5 | read | within 2 |
| 527's nine cells, types and misses by strikes | | 2.8; 2.9; .8 | no worse by more than .3 |
| 95+ mph a ball in play; exit speed curve (`whole.py`) | | 1.5 points up; 1.2x | within 1 point; .9x |
| Strikeouts; walks; runs; homers | 22.4; 8.2 | 22.5; 8.6; 4.54; 1.19 | *read:* 21 to 23.5; 7.2 to 9.2; 4.1 to 4.8; 1.05 to 1.2 |

Read as well: hitters' strikeouts at the 5th to 95th percentile (MLB 12 14 17 22 26 29 32, W2 15 16 19 22 25 28 30); the tie of strikeouts with walks (.26, W2 -.02); each of Contact's, Raw Power's, Swing Path's and Vision's worth in runs and in strikeouts, by changing one rating alone.

**Stop rules:** two tries. If strikeouts' spread passes and homers' or wOBA's doesn't, the cause is another one: stop and show where the extra spread sits (which rating, which balls). If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `8f71bea7`; levers on: `gametest.js 1000 7`. No downloaded packages or MLB data in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.

**Added Dec 26 (state.md 527b, survivor bias):** read `hitspread.py`'s table by level of use too (`r24arch/survive.py`), and don't raise the price of a fast bat (`speedCost`): between MLB's hitters a mph goes with 1.0 to 1.3 points of misses, within one hitter with only about .2, so part of that tie is who reaches MLB. Hold it where W2 has it (read .85 to 1.18) and report any shortfall in the strikeouts' tie with homers instead of forcing it.
