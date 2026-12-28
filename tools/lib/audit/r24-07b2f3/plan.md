# 7b2f3, the outfielders and a hard low ball: what I told, written before any toss of this step (Dec 28, 2026)
Ball: `r24-07b2h2/arms/g2.json`. Base for "no worse": r1. I know 557's tables (gaps 13 and 28 to second at 95 and 105 mph up, MLB 7 and 21) and I have read the code; I have not read an outfielder's spot on any MLB play yet.

**From the code (before any toss):** `firstToBall` walks along the ball's path and takes the *soonest* point the outfielder can reach. So he already cuts the ball off as soon as anyone could, with a perfect line. A deeper line can only have the ball later. A ball is "past him" only when no point of the path can be reached before the ball runs down or hits the wall.

| Candidate | Told: to second in the gaps at 95 to 105 and 105 up (g2 13, 28; MLB 7, 21) | At the lines, 75 to 105 (g2 53 54 66; MLB 69 70 77) | Triples of 100 in the gaps (1.3; MLB .4) |
|---|---|---|---|
| (a) A deeper line, any size | the same or more; it mends nothing | the same or up 1 to 3 (later) | up |
| (b1) His spot's spread, 17 ft each way, to MLB's own | MLB's is about 12 to 14; gaps down 2 to 4 | the same (1) | down .3 to .5 |
| (b2) Deeper for the hitters who hit hard | down 1 to 2 at 105 up | up 1 to 2 | down .1 to .3 |
| (c) Start and top speed | already MLB's (544); no size asked | | |
| (d1) After a liner's first hop: our hop hands the ball more spin than a rolling ball can have when it loses speed by the floor, so the next hop throws it forward. Cap the rim at the ball's own speed | down 0 to 1 on low balls; down 2 or more at 14 to 28 | the same | down .1 to .3; 14 to 20 degrees more |
| (d2) Side spin on the ground, toward the line | the same | up 3 to 8 a degree or two; 544 measured no such bend in MLB | the same |
| (e) Corner, side wall | nothing (544) | nothing | nothing |
| (f) Left against right | read only | | |

**I think no one of them is enough;** (b1) with (b2) and (d1) together: gaps 8 and 23, inside 5. The lines stay 10 or more short: no cause that I can name.
The infield's rows can't move under (a) to (c); under (d1) they can't either (it only touches balls launched 10 up that land 150 ft out).

# Added after the first tosses (g2, spot, cap, line2), before the next
**Got so far:** MLB's spread is 9 deep and 13 across (I told 12 to 14). With it, triples fall more than I told (low 1.2 to .7 of 100, MLB .8), the gaps less (13 28 to 11 28; told 2 to 4 down). The cap moves nothing I'd call real (told .1 to .3 of triples, 2 at 14 to 28: wrong). A deeper line is worse in the gaps, as told, but it lifts the lines by 6 to 8 (I told 1 to 3).
**A candidate I hadn't listed (d3):** the liner's first hop has its own rule (`grassOn`, `grassFric`, 521), fitted while everything after it died. By the ground's own hop a ball that slides or grips loses more there: about 35 ft/s of 110, now 28. Arm `hop1`: the first hop by the ground's rule like every other (three numbers go). **Told:** gaps at 95 up down 3 to 5; triples of 100 at 14 to 20 down .5; lines the same or down 2; balls launched 14 to 20 to second at 95 to 105 down 3 to 5 (they're about right now, so this may break them).
**The rest, told:** `ev` nothing over 1; `late` .1 s: lines up 2 to 3, gaps up 1; `top` a foot/s slower: the same as `late`; `bend` 2 degrees: lines up 2 to 4; `side` (side wall 10 ft nearer): lines down 0 to 2.

# Added after the second tosses and the two clocks, before the level is read
**Got:** `hop1` with MLB's spread (arm `s1`): gaps 9 and 25, center 4 and 9, every gap and center cell within 5, triples .7 of 100 (MLB .8). The lines got 1 to 2 worse (51 51 63 80). `late` and `top` lift the lines and open the gaps; `ev`, `side` nothing; `bend` 3 to 4 at the lines (and MLB's balls bend no more than ours, 544).
**The two clocks on s1:** ours is too soon by .2 to .6 s at the lines and in left field, near 0 in center and the gaps.
**The one candidate left with a source outside these rows: a level on the outfielder's throw.** 551 found on caught flies, throws home, that ours favors the arm by .23 .24 .23 s at every turn (2024 and 2025; 2026 .29 .32 .25), no cause. Same outfielder, same throw. Arm `s1` with `pickTurn` .24 to .74 in place of 0 to .5. *No number from second base in it.*
**Told:** lines at 75 to 105 up 58 58 70 85; 32 to 38 up 2 to 4; gaps 11 and 26, center 5 and 10; the eight bands' mean miss 14.6 to 8; 2026 the same within 3. Against it: our runners from first already take third too often, and a level makes that worse by about 5 of 100.

# The candidate whole (arm `fin`), told before its tosses and seasons
**The spread's numbers are not the first ones:** 9 and 13 held the parks' own depth, which our game adds itself (`parkDepth`). Within one park, side, position and season, cells taken out: **7 ft deep, 12 across** (2024, 2025, 2026: 6.9 12.1; 6.9 12.4; 6.7 11.9).
`fin` = g2 + `BALL.spot.of` [7, 12] + the first hop by the ground's own rule + `pickTurn` .24 to .74 (551's quarter second, on hits and on tag-ups, since the lever holds both).
**Told, MLB's balls:** as `s1` with the level, within 2: lines at 75 up 66 63 71 84; gaps at 95 up 11 27; center 6 11; triples .6. High flies (28 to 50 degrees): we catch 1 to 2 of 100 more (the 17 ft was part of what lets them fall: a fault that cancels).
**Told, seasons 104 to 107, fin less g2, a team-game:** triples -.05; doubles 0 to +.04 (lines up, gaps down); singles -.10 (flies caught); homers same; runs -.05 to -.15; third to home on a fly from 73 to about 80 of 100 (MLB 80); first to third on a single up 3 to 5 of 100 (worse).

# Added after the try on 104 to 107, before the level is read at third
**Got:** triples .186 to **.095** (told -.05, got -.09; MLB .137), doubles 1.604 to 1.564 (told 0 to +.04), runs 4.68 to 4.50, singles -.05. The triples missing are at 20 degrees up (36 of 1,000 team-games against MLB's 67) and at the right line. *Our own rule keeps the batter's try for third on the old clock (`gather`), so the level never reached it.*
**A second reading, same number:** the same .24 s on the throw behind a batter going to third (no turn there: 548 saw none on triples). **Told, on MLB's balls under 14 degrees:** triples .5 to .7 of 100 (MLB .8), right line 4.3 to 6 (10); 14 to 20: 1.5 to 2.0 (2.3); 20 to 28: 1.8 to 2.6 (4.8). Seasons: .095 to about .12. *If it takes more than .5 s to match, the lack isn't the arm's.*
**Got at third:** under 14 degrees .5 to 1.0 of 100 (MLB .8), 14 to 20 1.5 to 2.8 (2.3), 20 to 28 1.8 to 3.4 (4.8); the seconds that would match: .18 .16 .38 (errors .04), 2026 .10 .08 .32. **So third asks for the same quarter second on balls under 20 degrees, more above.**
**Last try, arm `all`:** `fin` with the level on every throw of an outfielder after a hit, the old clock's too (third, home). **Told, 104 to 107:** triples .095 to .13; doubles -.03; runs +.05 from `fin` (4.55); first to home on a double up 5 of 100 (worse); first to third, second to home up 3 to 5 against g2 (both arms).
**Got from `all`:** triples .162 (told .13; MLB .137): too many. Doubles 1.505, runs 4.56, first to home on a double 53 to 47 of 100. **First to third on a single is 10 of 100 worse in both arms, not the 3 to 5 I told.**
