# 7b2p, pitch speeds: the paper, and what I told before any season was played with the levers (Dec 28, 2026)
Base: `r24-07b2r3/arms/c1.json`. With the levers: `arms/v1.json`. Written after the base's seasons 104 to 107 and MLB's files were read. Outputs in `out/` (`widths`, `shape`, `told-steps`).

**Paper**
1. **547d's tables remade:** `split.py t1` and `spread.py t1` give its `out/split.txt` and `out/spread.txt` digit for digit, from files fetched afresh. On c1 the same picture.
2. **Widths** (two errors: MLB's and the base's together, pitchers drawn again; at least .2 and at most .8, as 547d has them): in `out/widths.json`. The base's own error is too small for the three kinds that have no spread, so those widths are, if anything, tight.
3. **The shape:** every kind's steps lean to the slow side in MLB, the changeup's and the curve's most. One number for all seven kinds (`MOVE.lean` .2, a shifted lognormal: the mean and the spread stay) puts all 35 places within .40 of their width on paper. A lean for each kind gains little (.39 at worst); none at all leaves changeups at .72 and cutters at .56.
4. 🚩 **Each pitcher's draw for a kind comes from his id, and every league has the same ids.** So the pitchers are the same 617 on every seed, tries and judged alike: a new seed isn't a new draw. Seeds 461 to 464 are fresh for the season's luck and for who throws what, not for these draws.
5. **Those draws are a little fast for the pitchers who throw cutters** (mean +.11 of a spread, the same on all four seeds). With the form's own share (.9522) the forecast misses two of the cutter's five places. So its share is .9506, .15 mph slower. All other numbers are MLB's fit, untouched by our draws.
6. **A pitcher's own spread inside a game:** splitters are .97 in MLB, with the fastballs (.94), not with the rest (1.01 to 1.20). So .95 for four-seamers, sinkers and splitters, 1.09 for the other five. Same count of numbers as the brief.

**What reads a pitch's speed or flight time**
| Reader | What it does with faster pitches |
|---|---|
| The hitter's reference (`SWING.veloSd`, the rush in his eye, a changeup's drop) | reads speed against `PIT.velo`, which moves too: nothing for the average pitcher |
| His timing (`TIMING.refMph` 92, `timingTop` 92) | fixed in mph: his spread grows 3 % and he is later. *This is where the misses come from.* Not mine to move |
| His eye (`fallOf`) | reads a kind's fall at its usual speed: moves with the share, by definition |
| The bat's depth, exit speed | a faster pitch is met a little deeper; off the bat +.2 mph at the top |
| Steals and the catcher's throw | the pitch lands 4 ms sooner: a runner's chance falls about .7 of 100 on the same try, and he sees that |
| A runner going with the pitch | 4 ms less of a start, about .1 ft: nothing |
| Movement | read at the pitch's speed: a cutter 1 mph faster rises .36 in more, a slider .30; so the new spread of steps spreads their break a little. No number of its own is touched |
| Tiring | takes off mph, not a share: the same drop |
| Who is made with which kind | the arsenal's rule is centered on MLB's 94.1, so our faster pitchers get more sliders (68.2 to 70.6 of 100 pitchers) and splitters (16.9 to 17.8), fewer cutters (37.9 to 36.5). No number touched; read |

**Told for `arms/v1.json`** (seeds 104 to 107; "read" rows as the change from c1)
| Row | MLB | c1 | Told | Passes? |
|---|---|---|---|---|
| Rested fastball: all, starters, relievers | 94.42 94.20 94.72 | 93.56 93.33 93.90 | 94.46 94.23 94.80 | yes |
| Starters less relievers | .52 | .57 | .57 | yes |
| Average four-seamer, starters 10 50 90 | 91.3 93.8 96.5 | 90.4 93.1 95.8 | 91.3 94.0 96.7 | yes |
| ... relievers | 91.9 94.8 97.5 | 90.8 93.8 96.5 | 91.7 94.7 97.4 | yes |
| Steps, seven kinds, five places | | | `out/told-steps.txt`; nearest the edge: sweepers' 10th -.39 (.43), cutters' 25th +.21 (.23), splitters' middle +.31 (.45), curves' 25th +.33 (.46) | yes, cutters narrowly |
| Inside a game: fastballs; the rest | .93; 1.09 | .72; .72 | .96; 1.10 (splitters .96) | yes; curves -.10 and changeups +.09 are near the edge |
| Steps going together | .45 .56 .37 | 0 | 0 | read |
| The table by kind, mean | 94.5 93.8 89.7 86.2 82.5 80.3 85.8 86.5 | 93.4 92.8 88.4 85.8 81.7 78.9 85.1 84.4 | 94.3 94.0 89.7 86.1 82.6 80.2 86.3 86.3 | read |
| Misses, all | 25.3 | 25.2 | +.85 | read |
| ... FF SI FC SL ST CU CH FS | | | +.9 +.9 +.5 +1.2 +.7 +.8 +.9 -2.6 | read |
| Strikeouts; walks; fouls of balls touched | 22.3 8.5 50.8 | 22.6 8.4 51.3 | +.85; +.15; +.4 | read |
| Exit speed, mean and 90th | 88.4 104.6 | 88.7 104.9 | -.07, +.2 | read |
| Launch and direction in the wrong place; exit speed | | 2.3 3.4 .8 | the same within .2 | read |
| Homers; runs; hits of 100 low balls | 1.14 4.45 26.6 | 1.20 4.60 28.6 | +.03; -.02; the same | read |
| Steals: tries; safe of 100 | | .800; 78.9 | -.03; -.5 (a real, small fall: the pitch gets there sooner) | within the luck (.066, 2.4) |
| 551's five runner rows | | 57.5 80.1 45.0 73.8 30.6 | the same | yes |
| `whole.py`; `hitspread.py` | | 1.4 | 1.4; strikeouts' spread the same | read |
| 2026 alone | | | the fastball .24 to .35 short; the steps pass but splitters' slow end | read |

**After the first try (v1, seeds 104 to 107), before the second (v2)**
- v1 passes 54 of 55 gates. Curves' spread inside a game is .103 under (gate .1). *My reader first rounded that to .10 and called it a pass; it no longer rounds.*
- **Splitters weren't the only kind near the fastballs: changeups are 1.01.** So in v2 .95 is for four-seamers, sinkers, changeups and splitters, and 1.12 for the four that break (cutters, sliders, sweepers, curves). Told: .96 and 1.13; the farthest kind .07 off.
- **Sinkers read .16 of spread where .27 was built** (`sinker52.py`): his own sinkers are part of the fastball they are measured against, so only his share of four-seamers shows. Built .55 it should read MLB's places (told -.82 -.57 -.43 -.25 -.12; MLB -.81 -.54 -.41 -.28 -.10).
- Everything else in v2 is v1's, and told the same as v1 got it.

**After the second try (v2), before the judged seasons**
- v2 passes 53 of 55. Sweepers' slowest tenth is .44 under (gate .43) and splitters' middle .47 over (.45). *Neither kind's numbers changed between the tries;* who has 50 pitches did. Both were told near the edge.
- It is point 4 and 5's luck again: our 617 pitchers' own draws, the same in every league, run wide to the slow side for sweepers and fast in the middle for splitters.
- **So sweepers and splitters get what cutters got: their two numbers fitted to MLB's places through our own pitchers' draws** (`ourpool.py`): sweepers .8789 and 1.77 (were .8772, 1.87), splitters .9115 and 2.42 (were .9130, 2.30). *Price: a pitcher who joins later draws afresh, and his sweeper comes .16 mph fast, his splitter .14 slow, his cutter .15 slow, on average.* Sliders, curves, changeups and sinkers keep MLB's own fit.
- **This arm, `arms/v3.json`, is judged without a try of its own.** Two tries are used. Told for its steps: `out/told-v3.txt` (farthest .7 of a width). Everything else is told as v2 got it on the tries, except splitters' misses: 0 to .3 fewer.
