# R2.4's drift list

*Started Dec 24, 2026 (step 4b3, report 481). One line for each merge since R2.4 began: what the league line did, build less head, on that step's judge seasons (paired by seed; ± one standard error). Beside it MLB, and the running sum.*

**How to read it.** The changes add up; the levels don't have to, because each step's judge used its own seeds.

| Merge | Seasons a side | runs | walks % | strikeouts % | home runs | BABIP | starters' innings |
|---|---|---|---|---|---|---|---|
| before 1, the sweeper | 12 | 4.496 | 8.84 | 22.55 | 1.138 | 0.2952 | not saved |
| **1, the sweeper** | | +0.042 ± 0.022 | +0.10 ± 0.04 | -0.14 ± 0.06 | +0.018 ± 0.005 | -0.0007 ± 0.0007 | not saved |
| before 3, arsenals | 24 | 4.502 | 8.83 | 22.35 | 1.144 | 0.2939 | 5.28 |
| **3, arsenals** | | +0.002 ± 0.023 | -0.02 ± 0.06 | +0.07 ± 0.14 | +0.000 ± 0.008 | +0.0003 ± 0.0005 | +0.01 ± 0.01 |
| before 4, pitch choice | 24 | 4.537 | 8.94 | 22.25 | 1.145 | 0.2943 | 5.26 |
| **4, pitch choice** | | -0.123 ± 0.015 | -0.43 ± 0.02 | +0.49 ± 0.03 | -0.012 ± 0.004 | +0.0002 ± 0.0004 | +0.05 ± 0.01 |
| before 4b, zone % by count | 24 | 4.420 | 8.49 | 22.82 | 1.145 | 0.2935 | 5.31 |
| **4b, zone % by count** | | -0.003 ± 0.012 | -0.20 ± 0.03 | -0.16 ± 0.04 | +0.010 ± 0.004 | +0.0003 ± 0.0004 | +0.03 ± 0.01 |
| after 4b | | 4.417 | 8.29 | 22.66 | 1.155 | 0.2938 | 5.34 |
| **Sum of the changes** | | -0.082 ± 0.037 | -0.55 ± 0.08 | +0.25 ± 0.16 | +0.017 ± 0.011 | +0.0001 ± 0.0010 | +0.09 ± 0.02 |
| MLB, the longer years | | 4.444 | 8.16 | 22.77 | 1.142 | 0.2919 | 5.14 |
| MLB 2025-26 | | 4.465 | 8.40 | 22.33 | 1.155 | 0.2901 | 5.10 |

**What the sums say (Dec 24, 2026):**
- **Starters' innings went up at each merge we can read** (+0.01, +0.05, +0.03), away from MLB: 5.34 against 5.1. Two merges in a row is the map's flag. Nothing guards the sum; each step's own guard (within 0.1 of its head) let it through.
- **Walks fell two merges in a row** (-0.43, -0.20), toward MLB: 8.29 against 8.16 (2021-25) or 8.40 (2025-26). On the newer years they are already past MLB.
- **Runs** are down 0.08, about 0.03 to 0.05 under MLB. **Strikeouts, home runs and average on balls in play** end where they began, within the error.

**MLB's lines:** walks without intentional ones, strikeouts and average on balls in play from the pitch data, 2021-25; runs, home runs and innings a start from `tools/lib/realera.js`, 2022-26. The last line is 2025-26 for all six.

**Not saved:** the sweeper's seasons (step 1) didn't store starters' innings, so that sum starts at step 3.

**To add a merge:** put its folder and judge seeds in the list at the top of `tools/lib/audit/r24-04b3/drift.py`, run it from the repo's root, and paste the table here.
