# Plan, step 7b2f54 (report 723). Written and pushed before any row, MLB's or ours, was read by this step
**Why step 7b2f6 went on without `keep` (three lines; 567, 574, 605):**
1. `kt` (`keep` [.75, .5] with hands .2 s quicker and a slower turned throw) passed the one-line gates on 2024 and 2025, but missed the reach gates (8.0, and 10.6 on 2026, for 6), and the third baseman's hole stayed.
2. It rests on Savant's point being where he picks the ball up (never proven), and needs a hands' number that nothing measures: with `keep` alone double plays fall.
3. It met chops too deep (about 115 ft for MLB's 102 at 60 to 70 mph), so the mean place met hid a miss each way; the chain went on to legs, hands and races pinned on "the first point he can reach".

**What the code does (read whole).** `after(fd)`: a copy of the man with a later (or sooner) first step and each foot sideways counted as so many: it decides WHETHER he gets there. `firstStop`: for each man of the infield walks the path in time and takes the first point where his legs (`after`) and his own run both get there; the earliest man has it; else the ball that stops; else a dive. `keepAt(path, his own run, that point, [s, share])`: looks at every later point up to the first one past his own starting depth, finds the most seconds to spare there, and takes the first point with at least min(s, share x the most). So it is never more than one path point deeper than he stood, it can't make him miss a ball, it skips the pitcher and the catcher, and with a later pick-up another man can now be the earliest. Dives and stopped balls don't use it. A later pick-up also lowers the chance of a hot ball knocked down (`BALL.quick` goes by the seconds), though the ball itself is the same.
**No conflict between the brief and the code.**

**Arms:** `t16f`, `k50` [.5, .4], `k75` [.75, .5], `k150` [1.5, .8], each with its null copy (`BALL.nil`), and today's game with its null (needed by 722's reader). Seasons 631 to 634 only. Checksums shown first.

**The rule I will try for Savant's mark (1b).** From the start and meeting squares: the angle between the way he went and the straight line from his start to home. In front if under a cut, behind if over another, else to the side. Cut a whole number of 5 degrees from 20 to 80 (behind: 100 to 160). Also tried: feet in at least k times the feet across (the same thing when k is free: it is a check), and a cut in feet in. A play that starts and ends on one square goes to the commonest mark of such plays. Chosen on 2024 by plays right of 100; read on 2025 and 2026 unchanged. If one angle does not pass 75 of 100 I say so and use the best. Ours: our starts and pick-ups on MLB's squares (720's mended ones), same cuts.
**Two MLB sides, never mixed:** (i) every tracked play, Savant's own mark (the architect's count); (ii) tracked plays joined to the search files and had by that man, under 10 degrees: Savant's mark, and the rule's mark. **Ours is compared with (ii) by the rule on both sides.** Ours' feet: his feet from start to pick-up, the same squares both sides, and also his true feet beside Savant's whole-feet column.
**Bands:** exit speed under 75, 75 to 95, 95 up. State: nobody on; first only under two outs; rest (the total only). Sprint (1d): under 26.5, 26.5 to 28, 28 up. Feet to the side: 0-8, 8-16, 16 up. Pick-up bands for hits: 722's own (`other50.py`, MLB's own percentiles in each speed by launch cell).
**Errors:** the larger of the count's and the spread between years (or seasons). Past two is said as past two. Nothing is chosen by our rows.

**Told beforehand (mine):**
1. One angle gives back 80 or more of 100 marks: 3 in 5.
2. `t16f`: third's in front at 95 up, by the rule, over .50: 3 in 4.
3. At [1.5, .8] third's in front at 95 up is still over MLB's: 1 in 2.
4. First base's median pick-up at [.75, .5] is within 4 ft of MLB's: 2 in 5.
5. Infield hits rise at every step of `keep`, and double plays of 100 chances fall at every step: 7 in 10.
6. Group B's or F's number at [.75, .5] is at least twice `t16f`'s: 3 in 5.
7. Third's throws from 135 ft up at [.75, .5] are over 30 of 100 (t16f about 19): 3 in 5.
8. Runs a game rise with every step: 3 in 4.
