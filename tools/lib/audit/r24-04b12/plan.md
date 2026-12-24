# 4b12, how hard each pitch type is hit: method and expectations, written before any count of mine

*Dec 24, 2026 (UTC). Brief: `docs/overhaul/r24/04b12-contact.md`. Known to me when I wrote this: 488b, 493, 493a, the reports of the older contact work (403, 405), 4b9b's code and some of its outputs, and `js/core/pitch.js`. No pitch counted and no season played by me.*

## The guess I am testing (a hypothesis)
Reading `resolve()` shows two things that pull against fast pitches for no true reason:
1. **The loss off center is counted in shares of the fair core, not in inches** (`u = offQ / fair`). The core is narrower for a fast pitch (`foulPow`: a glancing hit on a fast ball goes back). So a four-seamer met half an inch off center loses more than a changeup met half an inch off. In real life an inch is an inch, and a narrow core should make what stays fair **cleaner**: the glancing ones are already fouls. `TYPE.reach` widens the core the same way for sinkers.
2. **The timing losses (depth, along the bat, late or early) grow with speed,** because the spread in ms does (`TIMING.sdPow` 3) and the depth is measured from one ideal for every pitch. If MLB's hitters meet fast pitches deeper and lose nothing by it, the ideal depth hangs on the pitch.

## Method
1. **493 checked** with my own code, from the raw cache files: misses by height for four-seamers and changeups in my own bins (feet over the zone's middle, 0.25 ft); the bat's middle and spread solved from misses and the side fouled, for the two types; ours from a season replayed today.
2. **MLB, 2024 to 2026,** each year apart, tracked swings (bat speed known, the competitive swings: the fastest 90 % of a hitter's, or 90+ mph off the bat). The most a swing can give = 1.23 x bat speed + 0.23 x pitch speed. For each type: bat speed, the ceiling, exit speed over it, squared-up share, launch angle; by height, place, count, speed.
   - **Inside one type:** exit speed on the pitch's speed, with hitter-season fixed; then place and count; then the same inside one pitcher too. Split into the ceiling's part and the efficiency's.
   - **Selection:** the same on all contact (fouls carry an exit speed too), so I can tell cleaner contact from "only the clean ones stay fair".
   - **Depth:** mean and spread by type and speed; exit speed over the ceiling by depth, by type: one best depth, or one per type?
   - **Plane:** attack angle less the ball's approach angle; efficiency by it, and by the vertical miss where it can be read (launch angle less attack angle).
   - Trees that know place, count, hitter's bat speed and one more thing, scored on held-out games: which facts replace the type's name for efficiency?
3. **Ours, the same table:** today's engine and 493's path change (`meet.patch`, arm 1 and 2), replayed. A probe records each factor of `evOf` on every ball in play. The gap between types split into logs of the factors.
4. **Levers** first by arithmetic on the recorded swings (redrawn, not re-scaled, where a lever changes who stays fair), then at most 16 seasons on copies, seeds 104 to 127, 2 at a time. Every number the brief names is printed for each arm. A pitcher's worth of a mph: run value on the pitch's own speed inside a type and a pitcher's fastball across pitchers, and by moving `velo` where that can be done without a season.

**Yes** = all of these on seasons: the eight types' order with rank correlation 0.8 or more and four-seamers on top, average gap by type (mean taken off) under 1.2 mph (today about 2.3), slope on pitch speed over 0, homers, runs and BABIP within the league's lines after a level reset, 110+ share no worse than today. **Partly** = at least half the four-seamer-to-changeup gap closed with guards that hold or have a named fix. Else **no**.

## What I expect
| | Odds |
|---|---|
| 493's table and its straight line come out again; I trust it | 90 % |
| MLB inside one type and hitter: a mph more gives +0.1 to +0.25 mph of exit speed on balls in play | 75 % |
| Most of that is the ball's own speed (0.23 a mph), efficiency flat or a little down | 65 % |
| On all contact with fouls in, four-seamers aren't squared up more than changeups: the type's gap in efficiency is mostly who stays fair | 45 % |
| MLB meets fast pitches deeper, by 2 to 4 inches (four-seamers against changeups) | 80 % |
| The best depth moves with the type | 60 % |
| Ours: counting the miss in inches alone closes 25 to 50 % of the four-seamer-to-changeup gap | 60 % |
| Ours: with the timing losses made fair to speed as well, 60 % or more | 55 % |
| Sinkers stay too soft (their wide core works against them) | 60 % |
| Homers, once the level is reset, inside the line together with the path change | 50 % |
| The share at 110+ gets worse, and needs a guard | 65 % |
| Velocity stays worth having | 85 % |
| The answer is "partly" or better | 65 % |

## The arms, and what arithmetic said before each was played (added as I went)
All on salted copies with `lever.py`; launch numbers fitted straight to MLB's cells on season 104 (`arith3.py`), no exit-speed number by type anywhere.
- **T1:** today's engine, no loss by depth, 0.4 % faster an inch out front. Said: homers 1.19, runs 4.48, four-seamers less changeups +1.5.
- **P1:** 493's arm 2 with the same. Said: homers 1.06, runs 4.52, +1.1.
- **P2:** P1 and 30 % of the off-centre loss counted in inches. Said: homers 1.06, +2.2.
- **P3** (after P1, P2 and T1 on 104): 0.3 % an inch, 15 % in inches, level down 0.2 %, every launch 1.5 degrees up. Said: homers 1.02 to 1.05, runs 4.35 to 4.45, BABIP .292 to .297, 110+ 2.4 %, +1.6. Seeds 104 to 107; 105 to 107 weren't in any fit.
