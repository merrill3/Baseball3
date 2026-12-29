# 7b2t: the runner behind the throw. What I expect, written before any part is read (Dec 29, 2026)
Pushed before anything is counted. **What I have already seen:** 636's printed table, which has MLB's shares for each year, 2026 with them (fifteen cells), 635's and 637b's yearly rows, and 651e's singles. So 2026 is not unseen by me: it is kept out of every fit and every choice, and read once, but the bench's form was drawn by someone who knew its rough shape. Same for the architect.

## The bench
MLB's own plays (Savant), each ball where it was caught (moved in to the glove as 632 did) or, on singles, where our outfield has it (twelve tosses a ball). No season of ours is played for it. A play gives chances, not one outcome, so nothing is drawn.

**Used as the game or a measurement has it (not fitted):** throws' seconds and arms (half of an arm's edge seen by the runner), exchange by position, the turn, home's .53 s and the pick-up's .33, how cleanly it was had (.33 s on throws home from a catch, .72 on hits) known to all, luck nobody sees (.34 on throws home from a catch and on all hits; none to third from a catch, as in the game), the runner's clock (tau .74), his own error .2 s, two-out and in-the-air starts, the close play's .07. **The cutoff man stands 50 ft short of the lead's base** (the answer: 40 to 60; doctrine, not a measurement; 40 and 60 are shown). Third baseman from left, first baseman from center and right; shortstop on a throw to third.

**The rule**
1. The lead goes by the game's own rule. On flies the rows are those where he went and made it, so the bench weighs how cleanly the ball was had by that.
2. The outfielder gives the lead up when the lead's seconds to spare, plus his error (sd **E**), are over **X**; then he throws straight at the runner behind's base. Else he throws at the lead's base.
3. The cutoff man cuts and sends it behind when the play behind is closer than the lead's (no number of its own); from his glove to his release **T**.
4. The runner behind goes at once if he beats a throw straight at him by **C**; else, if the throw is for the lead, **D** later, if he beats the cut throw by **C**. C takes the place of the game's ask for him, whatever the outs.

**The five unknowns, the answer's range, the range searched (s):** X .8 to 1.0 on flies, .6 to .9 on hits [.2 to 1.6]; E .35 to .50 [.05 to 1.2]; C .45 to .65 [-.2 to 1.4]; D .4 to .6 [0 to 1.2]; T .70 to .80 measured on middle infielders, .85 to 1.05 guessed for a first baseman [.5 to 1.4]. **One set for flies and hits** (637c: one rule); each side is also fitted alone, to see whether they ask for the same numbers.

## The fit
Counts by cell, 2024 and 2025: how often he goes (binomial) and his outs (Poisson). Cells: from second, field by depth (under 290, 290 to 320, 320 up); from first with a man on third, and with a man on second, by depth; singles with first and second taken, field by outs (under two, two). Not seen by the fit: his speed, the state, the batter's second, the lead's rows. The bases-full man on first is left out (two men ahead of him).
**Controls first:** (a) the bench's seconds against the game's own numbers on known plays (the lead's going on MLB's flies under the game's rule within 5 of 100 of MLB's); (b) planted numbers come back from drawn plays, each within two of its own errors; (c) the same with 12 ft of noise on where it was caught, to see which number takes the noise.
**A pair trades freely** when their correlation is past .9, or one can move over the answer's whole range and the other make it good for under 4 points of deviance (scaled by the fit's own misfit).

## The judge
2026's outcomes are cut off into a file of their own, its hash pushed before a fit. The fit's predictions for 2026 are pushed before the outcomes are opened, then read once. A row passes within two errors (the larger of the plays' and, where it can be had, the years') or within its told range.

## Told
**Part 1.** Our man on third, lead rows with somebody behind or not: tries on short flies (under 260, 260 to 290 ft) within 5 of 100 of MLB's in left and center (3 in 5), under MLB's by 5 to 15 in right under 260 (1 in 2). Outs near level (2 in 3).
**Part 3.** Best X .6 to 1.1 (3 in 5), E .3 to .7 (1 in 2; it takes the marks' noise too), C .1 to .5, under the answer's (3 in 5), D near 0 to .4 (1 in 2), T not pinned (4 in 5).
- E and X go together (correlation past .7, 3 in 5); D and T trade freely, since both only make the cut throw's race longer or shorter (4 in 5): D takes off his seconds just what T adds. C and E part by outs (1 in 2).
- Flies alone and singles alone ask for different X (3 in 5).
- 2024 alone judged on 2025: total within 4 of 100 (3 in 4).
**Part 4, on 2026.** Short right within 15 of 100 (3 in 5), within two errors (2 in 5). At least one deep cell too high by more than 10 (3 in 5). From first by depth: still wrong on deep flies (1 in 2). Singles: two out more than under two out in the bench as in MLB (4 in 5), but the gap too small (3 in 5). Outs of tries from first on singles 3 to 7 (1 in 2). Batter's second over 16 of 100, more than 25 (3 in 5). By speed: our slope steeper than MLB's still (4 in 5).
**Part 5.** The lead's outs fall by a third or more, since he isn't thrown at when he has much to spare and is let in when the throw is cut (1 in 2: those with much to spare were safe anyway).
**Part 7.** No sheet (4 in 5).

## Added after the first fit and its control were read (Dec 29, 2026; 2026 still closed)
- **The first fit misses its own rows** (deviance 424 on 37; planted plays give 26 to 36) and D, T and X run to the edge of their range.
- **One control on the singles' bench failed** (`ctl2.py`, written after the fit): under two out, in the air, it sends the lead home on 58 of 100 where MLB does on 46. **One mend, named:** singles are read only where the lead scored, as flies are read only where he made it. The fit is made again from the start; the first is kept (`out/fit1-before.txt`).
- `sens.py` says which assumption the misfit hangs on. It is a look at the fitted years, not a new rule.
- **Two sets of numbers go to 2026:** the told form's one set, and flies and singles each with its own. Nothing else is judged.
- **Fault of mine, found before 2026 was opened:** my cut rule (he cuts when the play behind is the closer) cuts 0 of 100 throws, at any T in the range: the throw home is always the closer play. So stage two was empty and T and D could not matter to outs. **Mended once: he cuts when the lead beats the throw (his seconds to spare are over zero).** No number of its own. Everything is fitted again from the start; what the empty rule gave is in `out/before/`. *This is chosen after the fitted years were seen; 2026 was not.*
- **Told for 2026 with these numbers** (`out/told26.txt`, hash of the chances on its first line): neither set passes. "Each its own" gets more rows in than "one set" and than 636's rule (4 in 5). Out for certain, I expect: singles under two out (told 10 to 16 too high in all three fields), from first with a man on second ahead on deep flies, right field deep, outs with two out. Short right with its own numbers: within 15 of 100 (2 in 3). His speed: told slope steeper than MLB's (4 in 5).
