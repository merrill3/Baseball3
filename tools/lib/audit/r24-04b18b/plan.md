# 4b18b: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 508.*

## Read before any test
- **Home plate is in the wrong place in every tool that turns Savant's hit coordinates into feet and degrees** (`hc.py`, `out/hc.txt`). They read home at (125.42, 198.27), 2.495 ft a unit. 46,000 caught flies and liners with a measured distance put it at (126.0, 205.7), 2.366 ft: half within .6 ft (1.7 before), the same in 30 parks. As read before, 36 % of the first baseman's outs lie past 45 degrees; moved, 1.0 %.
- So grounders' directions were stretched, most for balls fielded near home (`out/home.txt`): spread 24.8 degrees as read, 21.3 moved; pulled past 30 degrees 33.8 %, 24.0 moved.
- **"Too sure" on hard grounders is partly this** (`out/holes-f3.txt`): at 105+ mph MLB's hits near and far from a fielder go 305 to 741 in 1,000 with home moved (395 to 671 before); ours 173 to 802.
- MLB's infield hits on hard balls are flat, about 50 in 1,000 at every distance and speed; ours fall to 10. A ball stopped but not handled is missing in ours.

## Read before the hard-ball test
- **Deflections grow with speed** (`out/deflect.txt`): MLB's descriptions call 8 grounders in 1,000 under 60 mph "deflected by" an infielder, 13 at 75 to 85, 23 at 95 to 100, 26 at 100 and up. Savant credits those hits to the infielder, so they count as infield hits here.
- **Spots vary less than ours** (`out/vary.txt`): an infielder stands 3 to 6 ft from the midpoint on average (third basemen with a left-handed batter 12), about 2.5 to 4.5 ft one SD a way; fielders' own averages differ by 2 to 6 ft more. Ours vary 7.5. So 507's 16 ft is ruled out as a cause. Outfielders: 8 to 11 ft one SD a way, ours 17.
- g2 (tossed) lacks a flat share of hits at every distance at 95+ mph: near a fielder .115 (MLB .231).

## The hard-ball test (written before running)
`BALL.hot`: the chance that a grounder or liner an infielder reaches isn't handled, at 80 mph at the glove, growing with the ball's energy (speed squared). Half are knocked down (an infield hit), half go by to the outfield; the half is read from the table above, not fitted.
**Expected** with about .13 of the hard ones not handled, hits in 1,000 at 95+ mph by degrees from the nearest fielder: 230, 280, 370, 490, 605, 740 (MLB 231, 287, 404, 479, 545, 672). So near and middle right (75 %), and far ones .06 too many (70 %): what is left there is range or dives.
Infield hits at 95+ about .055 (70 %). All grounders +.03 before `onRun` is lowered (65 %).
**`onRun`:** .010 to .014 puts 60 to 85 mph right (70 %); under 60 mph stays .03 to .06 too high (65 %).

## The outfield test (written before running; bases empty, on `arms/g3.json`)
Read first: our outfielders already meet a grounder at the earliest point they can, so choosing where to cut it off can't bring pick-ups in. What is left: a ball too fast in the grass, or spots that vary too much (17 ft; MLB 8 to 11).
- **`rollDecel` 13 to 17 and 21** (possible now that a ball that stops in the infield is played): pick-ups in by about 7 and 13 ft (65 %), doubles off grounders 15 to 13 and 11 in 1,000 balls (60 %), slow grounders within .02 of before (70 %), hard ones within .01 (75 %).
- **Spots at 10 ft instead of 17:** pick-ups in by under 5 ft (60 %), fewer doubles off grounders in the gaps (55 %), triples down by a third or more (75 %), hits on flies and liners down (60 %).
- **`dareBat3` .18 to -.20:** triples up by half (65 %), doubles down by as many (80 %).
**Read** (`out/of1.txt`): slower grass did all I expected (17: 11.8 doubles off grounders, MLB 11.4; pick-ups in by 1 to 23 ft); spots at 10 ft leave almost no triples (.3), so 17 stays, a patch; `dareBat3` gives +2.2 triples in 1,000.

## The arm `g4` (written before playing): `g3` with `rollDecel` 17, `hot` .22 (pays back the hits the grass takes) and `dareBat3` -.10
Expected, a team-game: doubles 1.62 (70 % inside the gate), triples .135 (60 % inside), homers 1.16 (85 %); hits on grounders .266 (75 % inside), every band within .04 (80 %); doubles by line 25, 30, 9.3 (each within 15 % of the gate's old-home numbers: 80 %); strikeouts within .3 of `r11` (90 %).
**Read, `g4`:** every gate holds but strikeouts (-.79; limit .3). Doubles 1.636, triples .124 (both by a hair), homers 1.170, grounders .267, lines -1, +6, -2 %.
**Cause:** directions refitted to the right home spread less, so fewer balls go foul: 49.5 % of contact (MLB 50.8, `r11` 50.8, `f3` 50.6). `foulshare.py`.

## `g5` (written before playing): `g4` with the fair core x .974 for all eight types (`SWING.fairShare`), sized on MLB's foul share, never on strikeouts; `dareBat3` -.10 to -.16, as fewer balls in play take 1 % off triples
Expected: fouls 50.7 % (80 %); strikeouts -.25 (inside .3: 60 %); doubles 1.615, triples .129 (75 % both inside); homers 1.155; grounders .267.
**Read, `g5`:** strikeouts -.21, all gates in but triples, .1214 (floor .1225; one season's noise is about .005). The fouls' cause holds.

## `g6` (written before playing): `g5` with `dareBat3` -.28, aimed at the middle of the triples' range (.137), not its edge. Leagues 901 to 904, then 905 to 908, never looked at before, beside `r11`
Expected: triples .133 (inside on both fours: 75 %), doubles 1.605, the rest as `g5`; all gates on 901 to 904: 70 %, on 905 to 908: 60 %.
**Read, `g6` on 901 to 904:** every gate holds: strikeouts -.13, homers 1.149, doubles 1.598, triples .137, grounders .266 and every band within .02, lines -2, +5, -1 %.

## `g6` on 489 to 496, once (written before playing them; only if 905 to 908 hold too). `r11` there in brackets
| | Expected | Odds the gate holds |
|---|---|---|
| Strikeouts, change from `r11` | -.15 | 85 % |
| Homers; doubles; triples a team-game | 1.145; 1.60; .137 (1.14; 1.60; .13) | 90; 90; 85 % |
| Hits on grounders; worst band | .265; .02 off (.264) | 80; 95 % |
| Doubles by line | -2, +6, 0 % | 85 % |
| Checkpoints out of 114 | 29 (32) | *none set* |
| The big test: gates of 24; guards of 261 | 2; 34 (2; 36) | fails, 95 % |
| Pitch lines out | 7 (7) | 70 % |
| All the step's gates together | | 55 % |

**Read, `g6` on 905 to 908** (never looked at before): every gate holds again: strikeouts -.20, homers 1.144, doubles 1.572, triples .144, grounders .267, bands within .02, lines -3, +3, -2 %. So `g6` is frozen and 489 to 496 are played.

## After the architect's 507b to 507f (merged once `g6` had been read)
Home plate at the ruled (126.0, 205.0), 2.375 from here on (`mlbg.py`). The second baseman against right-handers, checked on three years as asked (`out/liners.txt`): median 9.4, 10.7, 8.7 (pooled 9.4), by share caught 10.4, 11.3, 9.9 (10.5). So 10, not 11; the page says 6.3.
**Expected of `g6` with that spot at 10** (written before tossing): dead centre and just past it to the pull side come toward MLB's (75 %); all grounders within .004 (65 %); no gate lost (65 %).
**Read:** the gap by direction at 85+ mph, right-handers, 93 to 57 in 1,000 (`bydir.py`); all grounders +.005. At 11 it is 55 and +.008.

## `g7`, the point for the joint build (written before playing): `g6` + second baseman at 10 against right-handers, `hot` .20 (pays the hits back), path points every .05 s (saves about 4 ms a game). Loose leagues 901 to 908 only: 489 to 496 are spent on `g6`
Expected: every gate holds on both fours (65 %): grounders .268, strikeouts -.15, doubles 1.60, triples .138, homers 1.147, doubles by line on 507c's home -5, +5, -13 %.
**Read, `g7`:** every gate holds on both fours (`out/gates-g7.txt`); all eight: strikeouts -.22 (.07). Time a game: today 16.3 ms, `r11` 23.2, `g7` 24.6 (`out/time.txt`).
