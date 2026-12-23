# R2.4bm: the sweeper measured. Definitions, written before any result is printed (phase2-r24.md 3.6)

Seen before this file: the architect's quick read (`first-look.py`, 3.6's "What the architect has read"), P2.json's ST movement model and
L1's ST percentiles in the ledger, and two re-runs made to check that the scripts give back SL's engine numbers (P2; breakscatter.js, whose
ST scatter and active-spin rows it prints). No other sweeper number was read before this file.

## Data and populations
- Cache v2, the release `audit-cache-v2`, seasons 2024, 2025, 2026 (verified by hash). **2025 is the tables' season**; 2024 and 2026 beside it.
- Pitch types by Statcast's code: **SL, ST, SV** each alone; "SL+ST+SV" where a table was made that way; KC counts with CU.
- Intervals: 95 %, bootstrap over pitchers (1,000 draws, seed 20261223; pitchers drawn with replacement, all their pitches with them). A
  percentile ladder's row is over pitcher-seasons with 100+ of the type (the ledger's rule); n printed for each.
- Arm angle, velocity etc. are the cache's (hb is arm side +).

## Questions and how each is answered
1. The list: `list.md`, by reading `js/`. "Fitted on" is **SL alone**, **with ST (and SV)**, **both not MLB** (an engine-made number) or
   **not known**, each with the script or report that shows it.
2. MLB's numbers (`mlb.py`, plus the existing scripts where they made the engine's SL): movement model and residual SDs (P2's form), active
   spin and its link (breakscatter.js), scatter (breakscatter.js), speed off the four-seamer (each pitcher-season's mean less their own FF
   mean; FF must have 100+), whiff (per swing), chase (swings at pitches outside the zone), zone share, location shares (Savant attack zones;
   low = below the middle of the batter's zone; glove side of the plate's middle), called strikes (of takes, and of takes in the shadow),
   contact on balls in play (exit speed, launch angle, hard 95+, ground-ball share LA < 10, barrel not computed), run value per 100 pitches
   (delta_run_exp, the batting side's), usage by count (12) and by batter's side, the hanger row (breakscatter.js, along the type's own line).
3. Who throws one (`who.py`): pitcher-seasons with 300+ pitches (starter = 50 % or more of their games have the pitcher's first pitch in the
   1st inning, as in P6's "starter" rule; else reliever); "has" a type = 3 % or more of the pitcher-season's pitches. The same for 2024-2026
   pooled is shown only if a cell is thin. Arm slot bands by the pitcher-season's mean arm angle: under 25, 25-35, 35-45, 45 and over.
4. SV: pitcher-seasons' SV means against the league's ST and CU pitcher-season means (speed, ride, break), each difference over that type's
   SD between pitcher-seasons. The nearer by the root-sum-square of the three joins it (the plan's default).
5. Platoon: whiff and run value by batter side equal to / opposite of the pitcher's hand, ST and SL, per season, and the difference with its
   interval. Engine: the head's rule read from `pitch.js`, and one scratch run with an ST.
6. The build (`build.patch`, scratch copy only): ST added with question 2's numbers, SL's refitted numbers where MLB shows SL alone differs from
   the engine's pooled fit, generation by question 3, **no other tuning**. Six seasons, seeds 104-109 salted, head beside it. Lines: league line
   (R/G, AVG/OBP/SLG, HR, K%, BB%, SB), whiff, run value per 100, usage and movement by type, and Mastery's and Spin's worth.
7. Noise: the SD between seasons of each line in 6 over the six seeds (head and build).

## The fork (pre-set by the plan, 3.6)
If in question 6 ST's and SL's whiff, movement and usage all land within MLB's intervals or within reach of one existing lever each, 3.7 ships
it as a table split; if a line has no lever, it is named and settled before 3.7 goes to its reader.
Claude's defaults for reading it: **movement** = each type's median speed, ivb and hb (pitcher-seasons, 100+) inside MLB 2025's median's
interval, or within 25 % of the gap between SL and ST; **whiff** and **usage** = the engine's league rate inside MLB 2025's interval; "a lever"
= a named existing number that moves that line and only modestly the other lines (stated with the size if measured, else "not measured").
