# 7b2g14 (758): the bat's ruler, second cut. Plan, pushed before any count (Jan 2, 2027)
MLB alone; nothing of ours is read. One form, the brief's. *Known before this was written: 757's rows, years and errors, and its checkers' findings (the brief had me read them); so the families below are not blind to 757's numbers. No six-year number and no number on the new rows is known.*

## Rows (113; 757's reader, swings, d by season, kinds, cells, launch classes, unless said)
- **Games** numbered by sorted id. **Steps** d/2 rounded, -6 to +6 (|d| to 7 in); balls past 7 are out of the by-step rows.
- **Cells**: 757's 1,512 (kind x depth in 3 inches x two strikes x height sixth x side third), cuts on MLB's touched balls of the three years with |d| to 7. **Full cell** = 5 or more touched balls at every one of the seven steps in each of 2024, 2025, 2026, all hitters counted. The mix = the full cells' touched balls, one for all steps; nothing borrows. By-kind rows: the same full cells of that kind, that kind's mix.
- **Hitters' thirds**: a hitter = one side in one season (the unit of d). Own spread = SD of d over all of the unit's swings with a d. Two cuts in mph put a third of MLB's touched balls in the steps (three years together) in each third; the same two numbers for every set, year, and later a model. Each by-step row (A, B, D, by kind too) is worked out inside each third with the cells' mix and the three are averaged, equal weight. **Inside a third a full cell with no ball at a step in that sample drops out there and the rest is scaled up**: I print how much of the mix that is and the held means.
- **A (32)**: fair of 100 touched, 7; fouls read 25 up of 100 touched, 7; each by kind at -4, 0, +4, 18.
- **B (14)**: the turn (launch less the bat's climb) less the mean of its cell and step *over all hitters* (757's definition; a mean inside a third would rest on two or three balls), widened by root n/(n-1), balls alone in cell and step out; then inside each third SD and middle half's width.
- **C (17)**: squared up of 100 fouls; foul speed's 25th, 50th, 75th, 90th in four launch classes. As played.
- **D (28)**: exit speed of touched balls with a reading, 4 quantiles x 7 steps.
- **E (13)**: fair balls 95 up a game, 4 launch classes; fair launch of 100, 9 classes. As played.
- **F (9)**: as 757, with its hold on full cells too (F has no steps: 5 or more touched balls in each year), no borrowing. Read only: hitters' own SD of d at the 10th, 50th, 90th hitter (units with 300 or more touched balls; the three years and each year).
- **The .1 mph grid** (C's and D's speed quantiles, and the level row below): a ball read v is spread evenly over v - .05 to v + .05 and the quantile is read inside that step. A model's speeds must be rounded to .1 first, then treated alike.
- **Unread fouls** both ways as 757 (way 2 shares them like the read fouls of their own third, step and kind). Errors and pass rates by way 1.
- Sets as 757: all, 2024, 2025, 2026, even, odd, INPUT (even games of 2024, 2025), JUDGED (2026 and the odd games).

## A row's error, as variances added
1. **Model's sampling**: mean over the three years of one year's resampling variance / 4.
2. **Judged sampling**: JUDGED's resampling variance. Resampling = whole games inside each year, 400 draws (INPUT 200).
3. **.375 x the drift of its family.** A row's years' variance less the mean of those years' sampling variances, averaged over the family in like units, cut at 0 after the average.
- A drift from **six years** (2021 to 2026): C's 16 foul speeds, E's 13, and **the level of exit speed** = the mean of the 25th, 50th, 75th, 90th of every read touched ball, as played.
- **D's drift = the level's (six years) + its own (three years)**: its own = the row less the mean of D's 28 rows that year, sampling variance worked out the same way.
- Everything else three years.

## Families (units), and when a row leaves
A fair by step (7), A fouls by step (7), A fair by kind (9), A fouls by kind (9): points. B SD (7), B middle half (7): degrees. C squared up (1). C foul speeds (16, mph, six years). D own part: four, by quantile (7 each, mph). E hard balls a game (4, as a share of the row's level, six years). E launch shares (9, points, six years). F spread of d: SD, 10th, 90th (3, as a share of level). F median of d (1). F mph an inch (3). F correlation (1). F mph for 10 degrees (1).
- **Six years**: a row whose own drift (SD, cut at 0) is past 1.8 of its family's pooled drift (the family with it in) leaves. **Three years** (two degrees of freedom, so 1.8 would throw out rows by chance): a row leaves if its years' variance over (its sampling variance + the family's pooled drift) is past ln(20 n), n the family's rows: 5 of 100 that any row of a family that truly drifts alike leaves. Once only, no second pass. Rows that leave one family make one new family together.
- **Outside the cap** (count in k only): families of one row resting on three years. By the list above C squared up, F median, F correlation, F mph for 10 degrees, and any single leaver of three years.

## The rule
In each group no more than k rows past two errors, none past four (bar the rows outside the cap). k and raises as the brief's part 4. A pass rate must be met by both seeds (20,000 trials each; 758 and 1758).

**A right model, simulated**: MLB's judged = a JUDGED draw + drift (.25, .25, .5 of 2024, 2025, 2026's); the years = a draw of each + drift; the model = four seasons drawn from MLB's years (2024 twice), no drift. The error is worked out afresh from the drawn years (six, where six are used), families and sampling errors held as found. **The size of a row's drift in the made worlds is its family's**, as the brief's part 2 defines a row's drift. *The other reading (each row its own three-year size, cut at 0, as 757's world had) is run beside it as a read; if it would change a criterion I say so in the report's first lines.*
**Three worlds of ties:** (1) as 757: one random mix of the three observed year vectors for all rows; (2) half of each row's drift variance common to its family, half its own; (3) untied. D's level is one shift common to D's 28 rows in every world (that is what it is), tied to the rest in world 1; the ties above are for D's own part.

**A year against the others** (made or real): against the mean of the other two of 2024 to 2026; variance = its sampling + the others' / 4 + 1.5 x drift, the drift from the years left: the other two, or the other five where six are used. The year tested is never in its own error. Same families, k, cap.
**Wrong models** (shifts on MLB's all-years rows; "fails" = breaks any group): three quarters of the slope = one model with all by-step rows of A, B and D flattened about d = 0 by a quarter of their weighted line, by-kind rows by a quarter of their own -4 to +4 slope; D's 28 rows + 1.0; C's 16 foul speeds + 1.5; B's seven SD rows all at the value at 0 (middle half left). Each must fail 9 in 10 in every world.

## Criteria (the brief's, word for word)
"(i) part 4's 9 in 10, each group and at once, in all three worlds; (ii) a made-up year of MLB's kind against the others passes at once 3 times in 4 (the packet's tied world and the half-common one), and no more than one real year of 2024 to 2026 fails any group; (iii) a model with three quarters of MLB's slope by step in A, B and D fails 9 in 10; all of D 1.0 mph high fails 9 in 10; all of C's foul speeds 1.5 mph high fails 9 in 10; B's SD flat by step at its level at 0 fails 9 in 10. **If any is not met: say which and by how much, try nothing else, and stop.**"

## Inputs and judged rows
As 757: weighted lines over the seven steps on INPUT (slope, level at 0) for A, B, D; C's squared up and medians; F's SD, mph an inch, mph for 10 degrees. Single levels are listed.

## Told (mine) and what would overturn each
1. The full cells keep 35 to 60 of 100 of the mix. Overturned outside that.
2. k: A 4, B 2, C 3, D 5, E 2, F 2 before raises, and at once under 9 in 10 before raises, mended by four raises or fewer. Overturned by any k more than one off.
3. The likeliest criterion to miss is (ii), a made year, because the other two years alone size most drifts: 50 to 75 of 100. Overturned by 75 or more.
4. 2025 is the one real year that fails (D or E). Overturned by none or two failing.
5. All four wrong models fail 95 of 100 or more; the nearest is C 1.5 mph high. Overturned by any under 95.
6. Fouls under -20, 75th and 90th, don't leave their family in six years. Overturned if either leaves.
7. The level of exit speed drifts more over six years than over the last three.

## Added before any count, as the architect answered (Jan 2, 2027)
The three readings above are accepted. Criterion (i) is printed both ways (drift of its family's size, where it is scored; and each row's own size, by the same k and by k found again); if the own-size world misses 9 in 10 by more than 5, the report says so at the top. How much of D's drift variance is the level is printed; "untied" is for the rest only.
