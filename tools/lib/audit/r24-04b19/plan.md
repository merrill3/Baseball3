# A hitter's own slow swings: method and predictions, written before any count or game of mine

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b19-slow-swings.md`. Known to me when I wrote this: the brief's tables, 496f, 496g, 498a, 500, 500a, `slow.py`'s code, `resolve()`, `expect()` and `cpuTiming()` in `u1`'s copy. No MLB pitch counted, no game played by me.*

## 1. Method
1. **Half swings first.** Savant gives each swing's length, its miss distance and where the bat met (or passed) the ball. A half swing should be short as well as slow. If speed and length make two heaps, the line between them settles it. The umpire calls a half swing a swing, so MLB's swing and miss totals hold them, and ours were fitted to those totals: ours has them as ordinary full misses.
2. **What brings a slow swing:** place, type, two strikes, and how far off the timing was (attack direction and the depth of contact, each less the usual for that type and place). Then **what slowness gives with place, type and strikes held:** misses, fouls, launch, exit speed, hits. Raw and held side by side.
3. **Reach check, by arithmetic on `u1`'s recorded swings (104 to 106):** bat speed = usual + noise (a smaller `batSd`) - a loss that grows with what the engine already knows: feet off the plate (`outside`), the timing error (`tm`), the *where* error, two strikes. No list of odds by place, no new cause.
4. **Fit to places** at three hitters; expected numbers written here before play.
5. **104 to 106,** two settings at most; then 481 to 488 once.

## 2. Predictions
| | Odds |
|---|---|
| Speed and length make two heaps; half swings are 2.5 to 4.5 % of tracked swings | 75 % |
| Without them, swings 8+ under are 6 to 7.5 % (9.9 with them) | 65 % |
| Most of the 61 % of misses at 16+ under is half swings; held and without them, a slow swing misses under 8 points more than a usual one | 65 % |
| Place explains more of the slowness than timing does | 70 % |
| Slow swings' low launch (0 to 4 degrees) shrinks by half or more once place and type are held | 55 % |
| A loss from place, timing and two strikes reaches the total and the rise off the zone together | 70 % |
| It also reaches the few, middling and many hitters (their spread within a third) without a number of their own | 45 % |
| The usual swing must rise .3 to .8 mph to hold the mean exit speed | 65 % |
| Homers rise when it does, and have to be paid somewhere | 60 % |
| 104 to 106: every gate holds on the first setting | 25 % |
| 481 to 488: every gate holds | 30 % |
