# 7b2u16: plan, written before any new number is read (Dec 30, 2026)
**Seen before writing:** the brief; 680 and 680a; 7b2u15's hand-off, plan, `reach-e2.txt`, `e2-read.txt`, `fit-e2.txt`'s head and hold lines; brief 7b2u14; the emulator's, the readers' and the patch's code. **Not seen:** any fit or season of `e3` or `e3h`; what `hold.sd` reads by either estimator on `e2`'s own tries.
Build seeds 675 to 682 only; 683 to 686 not played. **One round, two arms, the last: no further fit after the rows are seen.**
## Levers of `e3` (from `e2`), as I fit them: each lever moves on its own measure alone
| Lever | Its one measure | How |
|---|---|---|
| `CPU.steal.habit` | the habit row, .67. **Fitted, so not judged** | the row's own estimator on tries drawn from the emulator (`reach680.py`'s `row()`) |
| `CPU.steal.green` | tries of 100 by runner, 25th 50th 75th 90th (.48 1.38 3.13 4.93). **So the rows "tries 50" and "tries 90" are fitted too** | least squares on MLB's errors |
| `STEAL.level`, second | tries of 1,000 Savant chances, five speed bands | the same |
| `STEAL.level`, third | third's tries by plate appearance, 1.74 (`e2` 1.73): its total of goes kept at `e2`'s | one number, one row |
| `CPU.steal.when.hand`, second, **left only** (right held) | tries left over right, .78. **Fitted row** | one number, one row |
| `STEAL.hold.sd` | pitchers' lasting spread in gain, .94 ft, **on a reading the seasons give**; else held at .0841 | below |
| **all the rest** | held at `e2`'s, `when.outs` for third and `when.hand` right included | |
The levers are moved in turn, each to the best of its own measure with the others standing, round and round until none moves. (680's fit moved all together on all aims: that is how a lever left its own row.)
**Emulator against season:** where `e2`'s emulated and played readings of an aim differ by more than the played reading's own error, the aim is shifted by the difference; otherwise it isn't.
**So of the 22 rows, fitted:** habit, tries 50, tries 90, tries left over right. **Unfitted: 18.**
## `hold.sd`: the check first, before any fit
Suspects, from the code: (a) two estimators: the emulator's `erows` takes the spread by moments from known weights; the seasons' reader (`noise()`, and MLB's .94) regresses squared gaps on 1/n; (b) the handed starts, 5 of 100 tries at up to 20 ft of gain, are heavy tails that `noise()` reads as luck or as spread by accident. On `c4` (no handed starts) the two agreed (.97, 1.05).
Test, on `e2`'s own seasons: both estimators on the played tries, handed starts in and out; then tries drawn from the emulator's weights and read by `noise()`, many times, for its mean and its scatter over eight seasons.
**Mended** if the drawn reading's mean is within one of its own scatters of .58 **and** it moves with `hold.sd` by more than that scatter between .04 and .16. Then `hold.sd` is fitted on it. **Not mended** otherwise: held at .0841.
## `e3h`: one new number in the patch, `STEAL.leftCost` (0: off)
Seconds taken off the margin in `stealOdds` when the pitcher throws left, start of second only (its measure is second's). Off: old checksums. Pinned by feet off the base at release on ordinary tries, left less right, +.27; `when.hand` left refitted on .78 with it. Nothing else differs from `e3`. By-hand rows then fitted: at release. Unfitted: feet to go, gain on tries, caught.
## Told, mine
1. The estimator, not the game, makes most of the .97 against .58 (7 in 10); I can mend it (1 in 2).
2. `habit` lands .70 to .78 (7 in 10); played habit row .62 to .72 (3 in 5). 3. Never tries 7.8 to 9.2 of 100 (7 in 10).
4. The share row 3 to 12 (3 in 5). 5. `leftCost` .02 to .04 s (4 in 5).
6. `e3`'s unfitted rows: none past three (7 in 10); gain on tries off left-handers still past two (7 in 10).
7. `e3h`: gain off left-handers 10.70 to 10.88 (7 in 10); feet to go left less right -.25 to -.45 (3 in 5); caught off left-handers 18.8 to 20.5 (3 in 5).
8. `e3h` less `e3`: at least one row besides the by-hand ones moves by more than one error, by luck alone (3 in 5: eight seasons an arm, 18 rows).
9. Foot between tries in both 3.0 to 3.4 (4 in 5). 10. Runs within .03 of `who` (4 in 5).
## After the hold check (`out/hold-e2.txt`), before the fit: `hold.sd` stays at .0841
Not mended by the rule above: tries drawn from the emulator and read by the seasons' own reader give .77 (.06), the seasons .58 (jackknife .10). The cause is found: the reader (`noise()`), not the game. The same played tries read 1.02 by moments (emulator .98), and 1.13 by `noise()` once the handed starts are out. On feet at release by moments, handed starts out, `e2` is 1.12 (.02) for MLB's 1.03 (.04): nothing there asks for a larger `hold.sd`.
## The fit, on paper, before any season is played
**How the levers are moved changed once, after a paper fit and before a season:** moved all at once, `green` (the curve) and `level` (the bands) each move the total of tries and chase each other without end (`out/fit-unsettled.txt`; nothing from it is kept). Now nested: at each `green` the other levers stand at the best of their own measures; `green` is then the best of the curve alone. Same levers, same measures, one answer (`out/fit.txt`).
`e3`: habit .7338, green .4334, level .1604 and .4363, left .4476 (right .5934 held). `e3h`: leftCost .0288 s, left .5291.
**The table's own conflict, said before play:** `green` is the lever that sets how tries rise with speed, but its named measure is the curve. On the curve it goes .371 to .433 (the curve's cost 10.4 to about 8, little), and the fastest band goes 47.4 to 52.4 of 1,000 (MLB 48.8 (1.1)), about three errors over. Played as briefed. At .371 the bands cost 10 and hardly any of the curve is lost.
**Told for it:** the 29-and-up band 50 to 56 played, past two errors in both arms (7 in 10); caught 19.0 to 20.5 (7 in 10).
## Changed before any row of `e3` or `e3h` was read, on the architect's word
The arms with `green` .433 were stopped while playing, deleted unread, and are not arms (`out/fit-curve.txt` keeps their paper). **`green` is held at `e2`'s .371**, which its true measure (how tries rise with speed) already pinned; **the curve by runner is read, no lever's aim.** Free: `habit` (its row), `STEAL.level` (second on the bands; third on its total of goes, which a lower habit would cut by 11 of 100), `when.hand` left (.78), and `leftCost` in `e3h` (+.27). Still the one round.
**So the 22 rows, fitted:** habit and tries left over right. "Tries 50" and "tries 90" are **unfitted** now: 20 unfitted.
Told for it, in place of the .433 lines: the 29-and-up band within two errors (4 in 5); caught 19.0 to 20.3 (7 in 10); tries 50 between 1.25 and 1.40 (7 in 10).
