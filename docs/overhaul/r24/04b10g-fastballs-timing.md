# Step 4b10g: fastballs, how timing and a swing's own speed decide a miss (build behind levers, off by default)

**One goal:** on fastballs, misses by the bat's direction and by the swing's own speed follow MLB's curves, without breaking the heights. **Never fit to the strikeout rate.** Report in `state.md` section 529. Branch `claude/r24-04b10g`. Opus, medium.

**Read only:** `CLAUDE.md`; `docs/overhaul/part1-charter.md` 5.11; `state.md` 527d (the last table), 528, 528a; `js/core/pitch.js` `expect`, `resolve` (`SWING.slow`, `effort`, `mistime`, `pass`), `cpuTiming`; the same names in `js/core/tune.js`. Copy scripts, don't rewrite: `tools/lib/audit/r24-04b10f/` (`rec.js`, `paper.py`, `fit.py`, `thirds`, its season reader), `tools/lib/audit/r24arch/{powerhalf,hitspread,ksum}.py`.

**Always on:** `tools/lib/audit/r24-04b10f/arms/h2.json`.

**The fault, two faces.** On time our fastballs are missed 3 to 9 % (MLB 11 to 15), very late 75 to 79 % (MLB 45 to 52). And a hitter's harder swings must miss *more*; ours miss less, because late swings are slowed (`SWING.slow`) and then miss (`mistime`), while `SWING.effort` (.005) charges almost nothing for swinging hard. 4b10f aimed the league's curve at MLB's alone and high two-strike four-seamers broke (62 to 83 % missed, MLB 54), so timing, heights and effort have to be refitted together.

**Part 1, on MLB (short).** Fastballs, same type, place, strikes: misses by bat direction *and* the swing's speed against the hitter's own average, as one table (and slow pitches beside it). How much slower is a late swing in MLB, and in ours? Does the price of a harder swing change with direction or height?

**Part 2, the lever.** The fewest numbers that give both curves: `mistime.cost` and `pass` for fastballs, `effort` by pitch kind (its size was set on one straight slope over the whole range, which hides MLB's bend), and `slow.late` only if part 1 shows our late swings are slowed too much. Leave MLB's two ends alone (more than 12 mph under and 8 over the own average, 2 % each: unexplained). What 4b10f fitted for how hitters differ (`own`, `path`) stays unless misses' spread moves.

**How to work:** paper first, told numbers written down, then seasons 104 to 107 (two tries at most), judged once on **373 to 376** beside H2 and today's game on the same seeds.

| Measure | MLB | H2 | Passes at |
|---|---|---|---|
| Own swings, fastballs, points of misses a mph (-8 to +5) | +.97 | -1.48 | +.6 to +1.3 |
| ... slow pitches | +.40 | +.92 | +.1 to +.9 |
| ... each group from -8 to +8 mph, against MLB's | | up to 13 off | within 3 points |
| Fastballs missed by direction, each group of 10 degrees with 2 % or more | | up to 30 off | within 5 points |
| 527's nine cells; heights with two strikes; types; misses by strikes | | 2.6; - ; 3.2; .9 | no worse by more than .3; heights no worse than H2 |
| `hitspread.py`: spread of misses; ties of strikeouts with homers and with wOBA on contact | 5.90; .53, .68 | 5.66; .51, .59 | 5.4 to 6.4; .43 to .63; .55 to .78 |
| ... spread of strikeouts, homers, wOBA | 5.57, 1.17, .024 | 4.84, 1.35, .029 | *read:* no worse than H2 by more than .15, .05, .002 |
| Best less worst third at the same timing, fastballs | 9.6 | 6.7 | read |
| Strikeouts; walks; runs; homers | 22.4; 8.2 | 22.2; 8.8; 4.51; 1.13 | *read:* 21 to 23.5; 7.2 to 9.2; 4.1 to 4.8; 1.05 to 1.2 |

Read as well: exit speed and squared up a mph of usual bat speed (`powermix.py`; H2 +.83 and -.40, MLB +.68 and -1.25: the next step's job, don't fit it), 95+ mph a ball in play, `whole.py`, and ten points of Contact alone in runs (`onerating.js`; H2 .9): 🚩 stop if it falls to .3 or below.

**Stop rules:** two tries. If the direction curve and the heights can't both hold on paper, stop there and show the table where they clash: that is a finding, not a failure. If something is off and you can't show why, write the puzzle down with its tables and stop. Levers off: every test in `CLAUDE.md`, checksum `8f71bea7`; levers on: `gametest.js 1000 7`. No downloaded packages or MLB data in a commit. Commit and push after each part. Merge nothing. Message the architect in ten lines or fewer.
