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

## Read (`out/cells2.txt`): MLB's seven spots
| Doubles in 1,000 | Pull | Middle | Other |
|---|---|---|---|
| MLB | 26.3 | 26.6 | 10.4 |
| nothing | 15.6 | 42.4 | 2.6 |
| O (outfield's three alone) | 24.1 | 26.2 | 9.6 |
| M (all seven) | 19.5 | 29.1 | 9.4 |
| BLM | 24.9 | 25.9 | 14.9 |
*Right:* too many down the lines with everything (39.8 against 36.7); grounders' hits fall out of the range (.2579 with M). *Wrong:* O and M differ by 5 on the pull line (the deeper third baseman stops grounders there); M gives less than I expected on the pull line (19.5, not 30).

## The spin from the contact, tossed (written before running)
The rule of `out/spin.json` (`spin-flight.json`) in place of the bend and of today's lift, with the lines and the seven spots, unrefitted directions: doubles 25, 27, 14 (55 %). Homers between 42 and 47 in 1,000 (65 %), the other way's still too many (12+), as directions aren't refitted. Infielders .1 s later give hard grounders back about .03 of their .08 (50 %).

## `cells3.txt`, read, and arm `f2` (written before it plays, 901 to 904)
Tossed: 26.1, 30.5, 14.0; homers 40.2 in 1,000 (I said 42 to 47: *wrong*, too few pulled), the other way's right (8.0; the curve on today's lift made 14). Infielders .1 s later give hard grounders .057 back, but all grounders go to .307: the fault is in hard ones only.
`f2` = `r11` + the contact's spin, lines, seven spots, directions refitted (`out/refit2.txt`, misfit 244; without the exit-speed part 319).
**Expected against `r11`:** homers 1.02 (.95 to 1.09; under the guard, 75 %); doubles 1.75, by line 29, 29, 9; triples .105; grounders' hits .268; 100+ mph grounders .38; strikeouts -.5; runs -.25; BABIP .283.

## `f2`, read (901 to 904 against `r11`)
Doubles by line 28.3, 32.3, 10.7 (I said 29, 29, 9); homers 1.080 (1.02); strikeouts -.24 (-.5); doubles 1.84 (1.75); triples .109 (.105); grounders .2626 (.268); 100+ mph stay low; runs -.05 (-.25: *wrong*). Too many doubles, all on grounders: they are picked up 25 to 70 ft deeper than MLB's in the gaps and on the lines (`out/pick.txt`).
Tossed after it (`out/cells5.txt`): grass that slows a rolling ball by 14 ft/s each second (9.2 today) brings 24.3, 24.1, 10.7. Outfielders' random spot of 8 ft in place of 17 leaves almost no triples, so the 17 is what makes triples today.

## Arm `f3` (written before it plays): `f2` with `rollDecel` 13 and drag .00130 (.001316)
**Expected against `r11`:** doubles 1.70, by line 26, 28, 10; triples .10; homers 1.11; grounders' hits .270; strikeouts -.25; runs -.05.

## `f3`, read (901 to 904 against `r11`)
Doubles 1.777 (I said 1.70: *wrong*), by line 27.1, 31.3, 10.0 (26, 28, 10); triples .101 (.10); homers 1.152 (1.11); grounders .2727 (.270); strikeouts -.295 (-.25); runs +.08 (-.05: *wrong*).
