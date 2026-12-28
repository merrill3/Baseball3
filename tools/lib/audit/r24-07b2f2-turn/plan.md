# 7b2f2, the outfield's throw on a low hit: the paper, and what I told before each season (Dec 28, 2026)
Places as 540a and 541a say. Montreal and Denver out. Base: `r24-07b2f-reach/arms/r2.json`. *The lever's code (`BALL.pickTurn`, off) was written while MLB's files came down; its sizes and every told number below were written before any season was played with it.*

# Part 1, paper (tables in `out/`)
1. **The meter on the new base:** 544's `meter`, `turn`, `away`, `savant`, `split`, `levers`, `apart`, `apart2` and our links come back line for line. Nothing moved, and nothing could: `r2` differs from `i` in the infield only, and the meter has no infield.
2. **The ramp's ends** (`size.txt`, `ends.txt`): none to 60 degrees is refused. Second base and first to third together are 68 short in log likelihood with 60 to 120, 0 with 15 to 105. With the throw's length free to take any shape: second 7.9 short, first to third 29.5, second to home 40.9.
3. **Its height** (`height.txt`): .44 s (.03) at 30 to 120 in our own seconds; .35 to .75 s by the runner's speed (`size.txt`). I take .5.
4. **The level** (`level.txt`): with that height Savant's own estimate asks for +.04 s where he runs at the base; I take 0. *(Matched to how often MLB's batters go, it would ask .22. That is a total of doubles, so I don't use it.)*
5. **So:** nothing while run and throw differ by 30 degrees or less, `gather`'s .5 s from 120. `gather` keeps its size and becomes the whole turn; `chargeGain` and `chargeFt` go, on these throws. Two new numbers (30, 120), two dropped (.3 s, 15 ft).
6. **544's paper row (.48 s of turn on top of the .3 s charge) counts the angle twice:** .78 s from end to end, where the plays ask .3 to .75.
7. **A fault of the base, not mine to mend:** on low singles our runner on first goes to third on 66 of 100, MLB's on 33; second to home 83 and 70 (`adv.txt`). It is the same outfielder and the same clock as at second base, where he is if anything too quick, so it is the runner's: his start, his way round second, or his nerve. *So a level can't be read off throws behind a single; the growth can.*

# Part 3: told for try 1, `arms/t1.json` (104 to 107)
| Row | Base | Told | Passes? |
|---|---|---|---|
| Seconds late, low balls, MLB's through our field, five steps | -.50 -.13 .17 .56 .41 | -.38 -.13 .13 .50 .40 | **no:** three of five steps past .15 |
| Line bands (right -46 -42 38 42; left) | 78 51 27 56; 57 35 53 82 | 82 55 30 62; 63 38 55 85; 2 within 10, mean miss 12.3 | **no** |
| Left gap, center, right gap, -38, 32 | 12 7 12 12 11 | 11 6 11 13 11 | yes |
| 14 to 28: line, gap, gap, line | 67 44 45 69 | 70 43 44 71 | yes |
| First to third by the angle (ramp; MLB +1.28) | +.57 | +1.32 | yes |
| Second to home, low (MLB +1.15) | +3.77 | +4.0 (ours is too sharp for this row to say much) | read |
| Throws on doubles; the runner from first scoring | | the same | yes |
| Triples: left line, gaps, right line | .1 .6 3.3 | the same | read |
| Seasons: low bands (right; left) | 84 48 19 61; 55 18 51 84 | 88 52 22 67; 61 21 53 87 | no band worse |
| ... gaps; 14 to 28 | 13 6 12 10 9; 74 48 49 74 | 12 5 11 11 9; 77 47 48 76 | no band worse |
| ... outs by the batter at second | 0 | 0 (never, by M1's rule) | read |
| ... first to third, second to home, of 100 singles | 65; 85 | 60; 82 | read |
| ... balls, fouls, strikeouts, walks; `whole.py`; `hitspread.py` | | the same | yes |
| ... doubles, triples, runs, hits of 100 low balls | 1.53 .138 4.61 28.8 | 1.54 .138 4.58 28.8 | read |

**So I expect the step not to pass whole:** the lines stay late by .4 to .85 s past 80 degrees. The turn as Savant's plays size it carries about a quarter of what they lack.

**Got:** `state.md` 548, part 4. No second try: nothing measured after the first asked for another size.
