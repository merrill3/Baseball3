# Joint build packet 1: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 512.*

## Told, before anything was played
- **Flight** (`f3`): drag power 0, lift to speed^1.5, spin draw 2.5 degrees, a ball's own drag 5.5 %. 100 mph at 28 degrees, ours less MLB, other line to pull line: +.7, -1.5, -1.1, +.7, -2.6 ft.
- **Contact** (fit `n0`): off the centre a ball loses .75 x (1 - collision's speed / square hit's)^.75; over the ball besides .066 x inches^1.98, at most 30 %. No loss by type.
- **MLB's own balls through this flight and our field:** homers 4.25 for 100 (MLB 4.53), doubles 4.70 (5.92), hits on grounders .224 (.263). Our contact: 4.02, 4.24, .229.
- So homers and doubles can't reach their gates before the field is mended. Homers: our fences are 5 to 7 ft deeper than MLB's in the gaps. Doubles: fielders.

## Before arm `q0` is played (`f3` + `n0`, 901 to 904)
| | Expected | Odds |
|---|---|---|
| Levers off (`p3` on this copy, 901): the same ball for ball | yes | 95 % |
| The miss by inch and type | in | 85 % |
| Homers a team-game (1.104 to 1.185) | .96 to 1.05: out | 80 % |
| Doubles (1.516 to 1.642) | 1.12 to 1.28: out | 80 % |
| Hits on grounders (.2633 to .2741) | .235 to .25: out | 80 % |
| 50+ fair; all in play | 8.0 to 8.8; 10 to 11 | 65 % |
| Exit speed by launch, medians past 50 degrees within 3 mph | yes | 75 % |
| Fair balls under 60 mph under 5 % | 4.6 to 5.4 | 50 % |
| Direction gap under 2.5 | 1.9 to 2.4 | 75 % |
| Homers by four sides within 15 % | center in, other -20 %, pull past 25 -15 % | 55 % |
| Strikeouts against `p3` | -.3 to +.3 | 70 % |

**`q0` was never played** (the session limit stopped it, and the architect's 511b and 511c came first). The copy with every new lever off replays `p3`'s 901 ball for ball: checked.

# Second start: from `p4`, fences in (511b, 511c), the field refitted on MLB's own balls first
- **Glancing balls turn too far? By arithmetic, no one mend does it** (`out/glance.txt`). Less grip (.3 to .15) gives fouls straight back MLB's speed (.78 to .86 of the pitch's), but more balls go up past 70 degrees (11.3 to 13.3 %, MLB 4.0 and 6.2 with no launch). So only the speed curve is mended.
- **Flight and fences:** MLB's own balls give homers 4.52 for 100 (MLB 4.53); by side 5.9 12.2 31.3 41.8 (7.3 10.8 30.9 42.1).
- **Why MLB's grounders gave .224:** not lost levers. The same balls give .234 in `p4`'s flight, .225 in the new one; and MLB's own grounders give 19 in 1,000 fewer than our contact's (.243).
- **The field** (`arms/field-1.json`): corner outfielders 1 degree toward center, all outfielders' read .17 s later, `hot` .24 to .27, `onRun` .0145 to .0155. MLB's own balls then give doubles 5.93 (MLB 5.92), by line 23 29 7 (23 27 9), triples .50 (.53). `dareBat3` goes from -.28 to `dare`'s own .08, as played seasons give nearly twice the told triples: one number fewer.
- **Contact** (fit `u0`, on `p4`): homers told 4.55, doubles 5.8, hits on grounders .252 (played runs about .017 higher).

## Before arm `q1` is played (901 to 904)
| | Expected | Odds |
|---|---|---|
| The miss by inch and type | in | 80 % |
| Homers (1.104 to 1.185) | 1.08 to 1.16 | 65 % in |
| Doubles (1.516 to 1.642) | 1.55 to 1.68 | 60 % in |
| Triples (.1225 to .1513) | .11 to .15 | 60 % in |
| Hits on grounders (.2633 to .2741) | .264 to .275 | 65 % in |
| Runs (4.35 to 4.54) | 4.40 to 4.65 | 55 % in |
| 50+ fair (7.8 to 8.7); all (9.8 to 10.8) | 7.8 to 8.7; 9.7 to 10.8 | 65 % |
| Exit speed by launch past 50 degrees within 3 mph of MLB | yes | 75 % |
| Fair balls under 60 mph under 5 % | 4.6 to 5.5 | 45 % in |
| Direction gap under 2.5 | 1.9 to 2.4 | 75 % |
| Homers by side against MLB's own balls (5.9 12.2 31.3 41.8), 15 % | other side out (8.5), three in | 60 % |

**Read (`q1`, 901 to 904):** in: the miss (.9), doubles 1.559, direction gap 1.94, hard flies pulled 36.0, balls under 60 mph 4.2 %, pop-ups' exit speed (70 and up: 79 mph, MLB 82; `p3` 60). Out by a little: homers 1.067, triples .1135, grounders .260, 50+ fair 7.77 and all 9.58. Runs 4.10 (I told 4.40 to 4.65: wrong; `p4` has it too). Why: fouls 51.9 % (MLB 50.8, told would play lower), and balls at 0 to 30 degrees leave 1 mph softer in the upper half than MLB's (100+ mph: 32 %, MLB 38). Played balls are .5 mph softer than told ones.

## The contact's one refit, and the infield's: arm `q2` (fit `v0`)
Aimed past what `q1` measured: fouls told 1.1 points fewer, fair 50+ .5 more, exit speed told .5 mph softer than MLB's is matched. Nothing is aimed at homers. `hot` .27 to .285, `onRun` .0155 to .0165, `dareBat3` .08 to -.05.
| 901 to 904 | Expected | Odds |
|---|---|---|
| Homers | 1.09 to 1.15 | 65 % in |
| Doubles | 1.54 to 1.62 | 80 % in |
| Triples | .122 to .145 | 65 % in |
| Hits on grounders | .264 to .273 | 75 % in |
| 50+ fair; all | 7.9 to 8.4; 9.8 to 10.3 | 70 % in |
| Direction gap | 1.9 to 2.2 | 85 % in |
| Under 60 mph | 4.0 to 4.6 % | 85 % in |
| Runs (4.35 to 4.54) | 4.18 to 4.35: out | 65 % |

**Read (`q2`, 901 to 904; whole curves on 104 to 106):** every total in but runs: homers 1.139, doubles 1.559, triples .1388, grounders .2681, 50+ fair 7.99 and all 9.89, runs 4.23 (average .230). Whole curves: typical 2.3x (gate 2.1, out), 12 over 4x (in), pop-ups' speed 3.7x (in); out: hitters' average 4.7x (today's game 1.8), hits on balls in play 2.7x and pitchers' 2.1x (.7, .8). Homers the other way 9.1 % against 5.9 from MLB's own balls: out. One cause of the runs and the average: on the same balls in the air our outfield gives 1.4 fewer singles per 100 than MLB's (`airhits.py`), 160 to 290 feet out.

## The outfielders' one refit: arm `q3`, the last
Fitted on MLB's own balls: 6 ft deeper than MLB's measured spots, read .17 to .20 s, `dareBat3` -.05 to -.17 (triples). Contact and flight as `q2`. It mends about half the runs' gap; I expect that gate to stay out, and I won't reach for it with anything else.
| 901 to 904, then 905 to 908 | Expected | Odds |
|---|---|---|
| Homers | 1.10 to 1.17 | 85 % in |
| Doubles | 1.52 to 1.61 | 75 % in |
| Triples | .12 to .15 | 60 % in |
| Hits on grounders | .264 to .272 | 85 % in |
| Average; runs | .233 to .237; 4.27 to 4.38 | 30 % in |
| Whole curves: typical; over 4x | 2.1 to 2.3; 11 to 13 | 35 % in |
| Hitters' average | 3 to 4x | 10 % in |

**Read (`q3`):** 901 to 904, then 905 to 908: homers 1.143, 1.127; doubles 1.551, 1.546; triples .136, .136; grounders .2685, .2693: in, as expected. Runs 4.33, 4.30 (average .2335, .2331): out, inside my range. Whole curves: typical 2.3x (out), 12 over 4x (in), hitters' average 4.5x (I said 3 to 4: wrong). Last arm.
