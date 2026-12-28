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
