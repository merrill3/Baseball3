# R2.4, the joint build, packet 2b: singles on flies, and double plays (the brief)

*Dec 25, 2026; the architect, session 3; Claude's defaults. Measured on the copy only, beside packet 2. Report 514. Nothing goes into `js/`.*

**The questions:** (a) why do our fielders catch flies that fall in MLB? (b) why do we turn 23 % fewer double plays?
**Read:** `state.md` 512a, 512, 511c, 508 and 507 (the fielders), 498. **Starts from:** the copy with `arms/q3.json`; `r24arch/airsplit.py`, `r24-04jb/` (`airhits.py`, `of.py`, `ofcell.py`, `split.py`).

## Do, in this order (branch `claude/r24-04jb-3`)
1. **Flies.** Send MLB's own balls through our field and set catches beside MLB's by where the ball comes down and how long it hangs: whole curves, by direction, not a total. The missing .37 singles for 100 fair balls: shallow, deep, or between two fielders? Then the cause: start (MLB's measured spots by batter side), read, running in against running back, the last steps, who calls it, the dive, or the infielders going out. `q3` puts outfielders 6 ft deeper than MLB's spots and .2 s slower: **find what that patch covers and take it out if you can.**
2. **Double plays.** MLB .739 a team and game, ours .570 (today's game .587). By arithmetic first: chances (a runner on first, under two out, a grounder), then the share turned, by where and how hard the grounder is hit and by the batter's speed. Say which part is short: chances, the choice to try, the throw to second, the turn, or the race to first.
3. **One mend each, from the cause found.** Expected numbers in `plan.md` first, then 901 to 904, then 905 to 908 (seen once by `q3`, so say so).

## Gates
Catches by hang time and distance within 3 points of MLB's in every cell of 300 balls or more; double plays .70 to .78; 512's totals stay in (homers, doubles, triples, hits on grounders .2633 to .2741); whole curves no worse than `q3` anywhere by more than .5 x, and hitters' averages nearer MLB's; **the three hitting curves under today's game + 1 x**. Runs are read and not aimed at. Never Montreal's park.
**Watch:** double plays take about .07 runs away and singles give about .04 to .05 back, so runs may well not rise. That is fine: don't bend anything to make up for it.
**Stop and write to me** if the cause is the balls and not the fielders, or if one of the two mends breaks grounders.
**Not here:** contact, flight, aim, ratings, `js/`. **Seasons:** 353 to 400, 425 to 472 and 505 up stay unplayed.
**The report:** verdict first; the lever as a small patch the port can take; what failed; defaults; what isn't verified. Short and plain. No model names.
