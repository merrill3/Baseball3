# 7b2f, the infield's reach: the plan, with what I told before each season (Dec 27, 2026)
Every place is read by `r24-07b2a2/low.py`. MLB 2024 and 2025 fit, 2026 read only. Montreal is out of every row. Base: `r24-07b2a2/arms/i.json` (here `arms/i.json`).

# Part 1, paper (tables in `out/`)
1. **The map** (`toss.txt`, `toss-2026.txt`): MLB's own low balls through our field. The base lets 166 and 162 of 1,000 by (right, left); MLB 191 and 197.
2. **Reach** (`toss.txt`, `cover-i.txt`, `near-i.txt`): ours is flat because a foot sideways costs our infielder what a foot straight in does, and because what he loses near him goes by the ball's speed, not by the time he had.
3. **The pitcher** (`pitcher-i.txt`): ours has 98 of 1,000, MLB's 69. All of it on balls of 50 to 80 mph, wide of the mound.
4. **Each mend alone, and together** (`mends.txt`).
5. **The fit** (`fit43.py`, `out/fit.txt`): to MLB's plays by position, seconds and feet, and to the pitcher's share by speed and feet. Not to hits, runs or a gate's total.

# Part 2: arms/r.json = i with
| Lever | Was | Now |
|---|---|---|
| `BALL.quick` (what he loses of balls he gets to, by the seconds he had) | off: `hot`, by the ball's speed | .20 at one second, e^(-4.1) a second, .45 at most; 66 of 100 of those get by |
| `BALL.after` (whether he gets there: seconds late, what a foot sideways counts as) | off | pitcher .05, 2.45; 1B 0, 1.45; 2B 0, 1.2; 3B 0, 1.4; SS 0, 1.2 |
| `BALL.spots`, second baseman against right-handers | 10 degrees | 6.5, 6.5, 6.3 (MLB's positioning page) |

# Part 3: told for try 1 (104 to 107), written before it was played
| Row | Passes at | Told | Passes? |
|---|---|---|---|
| Gets through, each step, MLB's balls through our field | 6 | right: 4 steps past it, worst 11; left: 2, worst 15 | **no** |
| ... on seasons | 8 | right: 4 past, worst 17; left: 1, worst 16 | **no** |
| Gets through of 1,000, right; left | 192; 196, within 5 | 199; 199 | **right no**; left just |
| Who has them, out, P 1B 2B 3B SS | 68 114 190 167 200, within 12 | 65 119 173 160 187 | 2B **no**, SS on the line; the rest yes |
| Reach by feet, 90 to 98, 98 up | 8 | first base **no** (6 or 7 of 11 cells); the others 1 to 6 cells at 90 to 98, 0 or 1 at 98 up | **no**, as a whole |
| Hits of 100 low balls by launch | 2.5 | see `out/told.txt`: 2 to 4 more than the base from -10 to 6 | **no** at -3 and 6 to 8 |
| Runners on, by direction | no step farther out than the base's | right-handers -6 to 6 (the second baseman's spot) farther out | **no** |
| Wrong place, right; left; above 10 degrees | 4.0; 3.4; 2.4 | as the base | yes |
| Fouls; strikeouts; walks; exit speed; homers | 51.4; 22.4; 8.3; 1.0; 1.18 | as the base | yes |
| `whole.py`; `hitspread.py` | 1.5; no worse | 1.4; the same | yes |
| *Read:* hits of 100 low balls | | 29.2 (base 26.5, MLB 26.6) | |
| *Read:* infield hits, errors of 1,000; double plays; doubles; runs | | 93 (82); 17; .55; 1.50; 4.60 to 4.65 | |

**Why through and hits are told too high:** the same field lets 18 to 20 more of *our* balls by than of MLB's (base: 186 and 180 in seasons, 166 and 162 on MLB's). We hit too many low balls at 105 mph up, and right-handers too many hard ones up the middle. That is the ball's (7b2g), and I don't close holes to hide it.
