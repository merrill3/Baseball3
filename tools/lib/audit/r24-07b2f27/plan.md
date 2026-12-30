# Plan, step 7b2f27 (report 696): written before any row was looked at
Known when this was written: the brief, 695 to 695a, 693 part 2, `groundBall` / `offense` / `arrive` / `cover` read whole on the copy. No row of `t6`'s choice, no MLB count of this step.

**What the code does.** With a runner on first only and under two outs the man looks at one number: the runner's arrival at second less the ball's. Second, third and short throw there whenever it's over .12 s, first when it's over .45 (sd .3), the pitcher 1.0 (sd .4), the catcher .12. He knows the runner's true time and his own true arm; nothing is misread. So **our choice reads our race**: a race too easy shows up as going too often, and hardly as winning too often. The brief's rule can't tell those two apart, so reading 1c below is added.

## Readings and rules
**Set:** runner on first only, under two outs, launch under 10 (ours under 9.5, as 695), Colorado and our two high parks out, no bunts, balls each man ENDED with (`end` in `lib26.py`).
**Went to second:** MLB: a double play, a force, a fielder's choice (out or no out). Ours: he chose second, but for a wild throw (an error on both sides, counted apart). MLB's count leaves out: throws there that were scored a hit or an error, and looks at second that became a throw to first. The first baseman who steps on first and then throws to second is in MLB's count (a flag from the words' order, count only) and doesn't exist in ours: printed apart.
**Out at second:** double play or force; ours code 5 or 6 with second chosen.
- **1a.** Cells: man (4) x exit speed (under 75, 75 to 90, 90 up) x feet from second base (each man's own thirds of MLB's places; places on 15 ft squares, spread, on both sides). A cell counts with 40 balls or more on each side. Error: the larger of the binomial and the seasons' spread, both sides. Pitcher and catcher apart, by speed only.
- **1b. The brief's rule:** choice at fault: went 5 of 100 more, past two errors, in half or more of the counted cells under 90. Race at fault: went within 5 and out of 100 that went 5 more, in half or more of the same cells.
- **1c. Mine, the split the rule can't make:** going more AND winning as often or more (out of 100 that went no lower than MLB's less 1) means our race is easier; going more and winning less often (by over 1) means our bar is lower. Checked by working each of our plays again: (A) d seconds added to the ball at second, (B) d seconds added to the bar; each d set on MLB's outs at second of 100 balls; then which gives MLB's out of 100 that went. If the two differ by less than two errors: no cause shown.
- **1d.** Second reading without his place: man and exit speed only, and the bat (speed x launch) matched. A finding that turns over here isn't called measured.
**2.** Ours 10 50 90 by man: stop, ready to release, flight, the man at the bag, the ball there; the runner's feet at contact, his start, his seconds, his arrival; the margin; how many were off with the pitch. MLB beside: 678a's feet at release, the sprint speeds of MLB's runners on first on these same balls. Seconds d as (A), by man and by speed, with MLB's three years as the spread. A leg "could hold it" if d is inside what the leg's open numbers allow and it doesn't break a row MLB pins. It's a candidate, not a cause.
**3.1** Both rulers' code read, then one changed into the other a step at a time, each step's count. **3.2** The catcher's plays by exit speed and feet; each of our plays worked again with the old turn (`wide`), counts of double plays under each.

## Told beforehand (mine)
1. By the brief's rule **the choice** is at fault: 3 in 4. The race, by that rule: 1 in 10.
2. By 1c it is our race that is easier, not the bar: 3 in 5.
3. Seconds to add at second for the four under 90 mph: .10 to .30: 3 in 5. Third needs most: 1 in 2.
4. Our runner's feet and sprint speed are within .10 s of MLB's in all: 3 in 5 (so the feed's release, not the runner, is the open leg).
5. First's two counts are two rulers: 3 in 4.
6. The catcher's added double plays are mostly balls under 75 mph: 4 in 5; the pivot's and the feed's terms take about .4 s off his turn (from the code: about certain).
