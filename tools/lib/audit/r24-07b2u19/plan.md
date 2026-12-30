# 7b2u19 (report 687): the steal after two missed verdicts. Plan, written and pushed before any row was read
Read so far: the brief, R2, 672a, 673a, 684a, 686, 686a, `held.py`'s output, and the steal's code in the patched copy (`steal`, `stealMargin`, `stealOdds` and their helpers, whole). No reader has been run.
**Known from the code, before any row:** in `e4` a try has one coin, `STEAL.after` (normal, .2317 s for second), added to a margin. The exchange and the throw are the catcher's own fixed numbers (no spread from try to try); the tag is a constant; the cover is a floor. The jump, Hold and the pitch's flight are before the catch and so are in the feet to go. Part of the battery's answer to speed (1 - .4943 of .5053) falls after the catch.

## Readings and their rules
**Sides.** Ours: `oursT` (second base), `e4` on 675 to 686. MLB: `lists()` (delayed steals out), as the judged rows have it. Same code on both.
1. **Curve** (2.2): caught of 100 at -6 to +6 ft from the side's own mean, all tries and thrown on. "Steeper" = the logistic's width falls by more than twice its error when held tries go out.
2. **Logistic** (2.3): tries within 8 ft of the mean; midpoint and width (feet for one unit of log-odds; 10 to 90 of 100 is 4.4 widths). Errors: catcher-seasons drawn whole, 200 times. "Too wide" = ours over MLB's by more than two errors of the difference.
3. **The race on both sides** (2.1): a probit of caught on pop time, feet to go and top speed, tries thrown on. 1 over the pop time's weight is the seconds of luck left over; the feet's weight gives it again. MLB's pop time is the try's own; it is read a second way with the catcher-season's mean.
4. **Which term:** each of our terms is set to its mean in turn and the width read again from the odds themselves. **`after` is at fault only if (a)** ours' width with `after` at MLB's leftover luck comes within two errors of MLB's thrown-on width, **and (b)** the width by thirds of pop time and by thirds of speed is too wide in at least five of the six and closed by the same number. If only (a): a guess.
5. **Why the coin came out at .2317:** it was fitted to all tries, held ones in, by the catcher's tenth. Tested by laying MLB's holds on our tries and refitting coin and level: if the coin falls by a fifth or more, the held ball is a cause by way of the fit even though it isn't one directly.
6. **Hand** (part 3): by season; 683 to 686 against 675 to 682 by the difference of the two means over the spread of seasons (Welch). Inside noise = under two.
7. **Reach** (part 4): outcomes redrawn on logged tries (`e4`'s, then `e4h`'s eight seasons), 20 draws a season, with (i) holds at MLB's rate by feet, (ii) one coin and one level, fitted to the six caught bins, men caught and the catcher's tenth only; then all 30 rows by 686's reader. Who goes is taken as unchanged (the runner's knowledge would need its cost refitted: a limit, said in the report). Met = no judged row past three, at most three past two, caught not past three. "Every gate at once" is read as the rule of 684a/684b, not as every row under two; both are shown.

## Told beforehand (mine)
1. MLB's thrown-on curve is steeper than its all-tries curve: 9 in 10. 
2. Ours is 1.2 to 1.5 times as wide as MLB thrown on: 7 in 10; against all tries 1.1 to 1.35: 7 in 10.
3. MLB's leftover luck, thrown on, is .15 to .19 s for our .23: 2 in 3.
4. With holds laid on, the refitted coin falls by a fifth or more: 7 in 10 (so the held ball is a cause by way of the fit).
5. 683 to 686 against 675 to 682 by hand: at least one row past two errors: 1 in 3.
6. On `e4h`'s tries a point meets the rule of 684a: 1 in 2; on `e4`'s: 1 in 5 (gain off left-handers).
