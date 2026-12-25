# 4b18, first half: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Read before this page: MLB's own tables (`out/spots-mlb.txt`, `out/bend-mlb.txt`), where `r11`'s fielders really stand, and `line15.py` on `r11`, loose leagues 901 to 904. Not run yet: any ball that bends.*

## The bend tried
The heading turns, for each foot flown, by `BALL.lift` x q / sqrt(1 + q^2), q = (degrees to the pull side - 10) / w. One number is fitted (w), one is published (10: the direction where a ball neither hooks nor slices).
- **w = 27.5 (middle):** a ball at 105 mph and 20 degrees, straight away, comes down 6.3 degrees to the opposite side; published 6 to 7 (Nathan, FanGraphs 2016, hard-hit balls of 2015). **w = 55 (low):** about half.
- The ball stops curving at its first bounce (nothing published found; a lower bound).

## The spots tried
Corner outfielders 28 degrees out, shade 1.5 (read from who catches what: 27 to 29.5; MLB's glossary zone is centred at 27). Same depth.

## The test
The same 160,000 balls `r11`'s bats met fair in leagues 901 to 904, with their directions off the bat, those past the lines too, tossed through the field, bases empty: bend off, on; real lines off, on; corners at 31 and 28. Then the full change with half the bend, and with each ball coming down where it did before (the bend's heading alone).

## Expected (doubles in 1,000 balls in play: pull line, middle, other line; MLB 26.3, 26.6, 10.4)
| Cell | Pull | Middle | Other | Sure of it |
|---|---|---|---|---|
| nothing | 15.6 | 43.5 | 3.1 | |
| lines only | same | same | same | 95 % |
| spots only | 20 | 32 | 5 | 70 % |
| bend only | 24 | 36 | 8 | 55 % |
| bend and lines | 21 | 37 | 7 | 55 % |
| all three | 26 | 26 | 10 | 45 % |
- **The bend does more than the spots for the lines** (pull and other together): 60 %. **The spots do more for the middle:** 75 %.
- Fouls, share of balls met inside the fair core: bend and lines +3 points; strikeouts up .3 to .8 (60 %), so `fairShare` or the directions must be refitted.
- Homers fall 5 to 10 % with bend and lines (55 %). Triples down with the spots, up with the bend (55 %).

## Read (after the test; `out/cells.txt`)
All three: 29.6, 26.2, 11.2. Bend and lines 21.0, 36.8, 4.8. Spots and lines 24.1, 30.4, 7.0. *Right:* lines alone change nothing; the spots do more for the middle; all three near MLB's; fouls and homers move. *Wrong:* "the bend does more than the spots for the lines": of the two lines' missing 18.5, the spots alone give 12.9 and the bend alone 7.6 (together 22.6). "Bend only" can't be read: without the real lines, balls that land foul count as fair (110 doubles in 1,000). Fouls rose 8 points of the balls met, not 3.

## The eight cells again, with MLB's tracked spots (written before running, 14:15 UTC)
All seven fielders where MLB's stand by batter's side (506b; `spots.json`), not fitted; `ofDeep` 0, `ofIn` 2. The cells above used corner outfielders guessed from who catches what (28, shade 1.5) and today's depth; they stay as a variant. M = the seven spots, O = the outfield's three only, FLM = all with the tilted-spin flight (`flight.json`).
| Doubles in 1,000 | Pull | Middle | Other | Sure |
|---|---|---|---|---|
| M | 30 | 33 | 8 | 55 % |
| O | 30 | 33 | 8 (within 1 of M) | 75 % |
| BLM | 35 | 28 | 13 | 50 % |
- **Bend and spots together put too many down the lines** (over 40, MLB 36.7): 65 %.
- Hits on grounders fall with the seven spots, .264 to about .255, out of the range (60 %): the infield's angles favour the pull side, where grounders go.
- Hits on hard grounders don't rise to MLB's .455 (80 %).
