# 7b2f8 (report 631): which reading of MLB's directions is true. What I tell, and when
**Before any reading** (Dec 28, 2026). Read: the brief, 624d, 540, 540a, `shift.txt`, low.py. *Known already, so not a guess:* today's legs on MLB's balls let 175 180 178 through put right, 190 197 192 as written; the two lie 5.9 degrees sd apart on fielded balls.

**A thing found while reading the scripts, before measuring:** the two rulers already read MLB's hits at Savant's own estimate (`same.py` and `ruler.py` take `ix, iy` for every listed play, had or not). So on MLB's side both have been "everything tracked" all along; "put right" was only true of the balls we toss (the level, and our side of the cells).

**Words fixed now (Claude's defaults).**
- **World A (tracked is true).** Truth: today's legs (`v0`) on MLB's low balls put right, starts `M`, one draw; every play's true direction and result are known. Rewritten: (T) an infielder's ball on its 15 ft square, spread over it, as low.py does; (W) its chart mark: the mark's own error borrowed from a like MLB play (2024-25's odd games, alone on its key; same fielder's spot, batter's side, out or infield hit, nearest square), its local mean and its scatter, the scatter less what the square itself adds; at half, one and one and a half times. Shift alone and scatter alone beside it. The pitcher's and catcher's balls as they are (Savant doesn't track them), as in MLB's readings.
- **Hits:** written = true (and Savant's estimate off by 540 part 3's table), or Savant's estimate = true (and written off by it). Both.
- **World B, my addition, the mirror (written is true).** The same built the other way: truth from the balls as written, Savant's points off by borrowed differences. *Why:* errors borrowed from MLB's own pairs may give back MLB's 14 to 17 whichever side is called true. If B does that, the made-up world alone settles nothing, and what settles it is which side's error a third witness can see (the bat, with the man's start held).
- **Control:** every ball re-read on its exact direction gives the truth back within 1.5 of 1,000. If not: stop.
- Readings are of balls that stay fair; balls a reading puts foul are counted beside, since they leave the count.
- **Everything tracked on MLB:** hits through at Savant's square, joined by season, month, fielder, spot, side, home, exit speed; a hit with no partner takes a like joined one's place. Joined ones alone beside it.
- **Hits' referee:** the bat test of 540 with whole games held out, errors by games drawn again; zones by the two readings' mean against the men's usual spots (583's rule), so neither picks its balls. Lines: every low ball, before any filter. And one landmark more: **the hole in the hits.** Hits must be scarcest straight at the man. Where that hole sits against his tracked start, in either reading, says which frame hits share with the men.

**Told.**
1. World A: control within 1. Put right (and everything tracked with true estimates) +2 to +4 over the truth, from the squares. As written over by 13 to 18 at 540's size, 4 to 8 at half, 20 to 28 at one and a half (7 in 10). Mostly scatter, not shift (6 in 10). Moving the hits changes a reading by under 3 (6 in 10).
   World B: put right reads **under** its truth by 10 or more (7 in 10): the mirror holds.
2. MLB, everything tracked: `v0` within 5 of put right (6 in 10), under rather than over. Cells for `v0` within 3 of put right's; controls pass.
3. The bat for hits through the right side: margins under .15 degree, not decided (6 in 10). Lines: written puts more low balls foul than tracked (6 in 10). The hole in the hits: at the man within 1.5 degrees as tracked, 2 to 4 off toward first as written, second base (6 in 10).
4. Second toward first: balls had there by the first baseman in MLB but by our second baseman (5 in 10).
5. I expect to judge on everything tracked, 8 in 10 sure for outs, 6 in 10 for hits.

**Stopped in part 1 (Dec 28, 2026): the control failed.** Every ball re-read on its exact line: world A -2.1 of 1,000 (told within 1, mark 1.5), world B -2.6; one draw each (`out/world-0.txt`). Nothing of part 1 counts until it is met.
**The cause, as I see it (not tested):** a ball had was re-read on the line it really ran, a ball through on the line it was *aimed* along before the game's own draws bent it. So balls had sit a little nearer the men than they should beside balls through. MLB's hits are written where they were picked up, so a hit should be re-read at the place our outfielder picked it up (the toss keeps it), and the control should read both kinds where they were met.
**The mend asked for, one try, mark unchanged at 1.5, two draws:** those two readings of a hit through. Added with it, because MLB's pairs show it: a hit's written place with the pairs' own scatter as well as their shift.
**Seen already, so not a guess any more:** in this unmended world put right reads about 10 over the truth, as written about 18 over at 540's size, everything tracked about 1 over; the mirror (B) reads put right 8 OVER its truth, not under: what I told for B was wrong.
**Told for the mended run:** control within 1 (7 in 10); as written less put right +6 to +11 (8 in 10; MLB's own is +14 to +17); everything tracked within 3 of the truth (7 in 10).
**The architect's go** (Dec 28): one try, two draws, mark 1.5, told numbers as above. The control is one reading only, named now: balls had where they were met, balls through where our outfielder picked them up (row `X`, hits "true, as written"), both draws together, world A; B's beside it at the same mark.
**Got:** the mended control reads -2.9 (draws -2.4, -3.4; world B -3.0): **failed. Part 1 ends; `out/world*.txt` give no sizes.** Report: `state.md` 631.
