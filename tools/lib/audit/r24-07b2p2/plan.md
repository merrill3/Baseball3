# 7b2p2, hidden draws by league: the paper, and what I told before any season was played (Dec 28, 2026)
Base: `r24-07b2p/arms/v3.json`. Arm `arms/d1.json`: v3 and `RATE.deal`. Arm `arms/r1.json`: the one refit allowed, written now and read only if d1 fails at a cutter's, sweeper's or splitter's place. Judged on 465 to 472, once.

**Paper** (`out/draws.txt`, `out/paper.txt`)
1. **The count of shared ids, remade:** every new league has the same 1,200 ids, all 1,200 shared by any two, and each is the same kind of player (600 pitchers, 600 hitters).
2. **With the lever on each draw is still a z** (30 leagues), no two draws of one player lean on each other, and the same id in two leagues has nothing in common (r 0; it was 1).
3. **The fixed deal was not a level one.** Weighted by who plays, every league's hitters had a loft draw of -.13 of a spread (-.15 degrees of climb), an early or late lean of -.08, and the regular catchers a Game Calling draw of +.46 (told: it has no hook). Pitchers who throw cutters +.13 of a spread fast.
4. **v3 with fair draws, less MLB:** nearest the edge are cutters' middle (-.21 of .23) and 25th (-.17 of .23), sweepers' 25th (+.27 of .33) and splitters' 10th (-.45 of .67). Eight leagues' luck is .05 to .20 there.
5. **MLB's plain fit** (7b2p's own form, no draw of ours in it): cutters .9522 and 1.63, sweepers .8772 and 1.87, splitters .9130 and 2.30.

**Told for d1 on 465 to 472** (beside v3 on the same seeds)
| Row | Told |
|---|---|
| Gates in each league alone | 3 to 6 of 55 fail in a league; cutters in about 60 leagues of 100, sweepers and splitters 55, sliders 40, changeups 30, curves 10, sinkers 0 |
| **The mean of the eight** | all 55 pass, or cutters' middle or 25th fails (about 4 chances in 10). Steps as point 4 |
| Relievers' four-seamer, 10th | no hidden draw is in it. About 91.7 (MLB 91.93, gate .4): the mean passes; two or three leagues alone fail |
| Misses; strikeouts; walks | v3's within .15; .15; .1 |
| Homers; runs | +.01 to +.02 from the loft (launch +.15 degrees); runs within .05 |
| Exit speed's wrong place | 1.3, the same within .2 |
| True spread between hitters: strikeouts, homers | the same within luck (.3; .08) |
| `whole.py` | 1.5, the same |
| Spread between leagues of any row | a little wider than v3's, since the leagues now differ in one more way |
