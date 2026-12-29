# 7b2u3: the steal, the lead and the jump, told first (Dec 29, 2026, before the table is fetched)
Paper. Nothing in `js/`; no candidate; no new seeds. Data outside the repository; ids and counts only.
## How each row will be read (set before the data)
- **Runner-season** is the unit; runners of 150 chances or more for spreads (the architect's cut), and all of them where chance is taken out by the model.
- **Chance out:** tries as a logistic with a normal habit by runner-season (658's `ml`), speed in the mean; the lead and the gain are then put in the mean, and what is left of the habit is read.
- **Selection:** the tries' columns are from the tries chosen, and a runner's try is also inside his all-chances average. So the all-chances columns are read twice: as given, and with the tries taken out (n x all less t x tries, over n less t), if Part 1 shows the counts allow it.
- **What a jump is worth:** outs on tries as a logistic on speed and the gain on tries, errors by resampling runners; thirds beside it.
## Told by me
1. `n_init` is chances counted by plate appearance or by pitch, not tries: chances with the next base open, by plate appearance, near 658's 43,291 a season: 3 in 5.
2. The gain on tries is worth 3 to 8 points of 100 from slow third to quick third, speed held: 3 in 5.
3. Our lead differs between runners by under .6 ft, 10th to 90th: 7 in 10.
4. With the tries taken out of the all-chances average, the lead still says something of who tries, and the gain says less than it did: 7 in 10.
5. The lead lasts to the next year better (r over .7) than the gain on tries (under .5): 7 in 10.
The architect's five are in the brief.
