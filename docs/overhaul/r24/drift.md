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
| before 4b5, aim, corners and counts | 24 | 4.415 | 8.23 | 22.54 | 1.146 | 0.2945 | 5.35 |
| **4b5, aim, corners and counts** | | +0.018 ± 0.011 | +0.04 ± 0.02 | -0.57 ± 0.04 | +0.002 ± 0.004 | -0.0038 ± 0.0003 | -0.04 ± 0.00 |
| after 4b5 | | 4.433 | 8.28 | 21.97 | 1.148 | 0.2906 | 5.31 |
| **Sum of the changes** | | -0.064 ± 0.039 | -0.50 ± 0.08 | -0.31 ± 0.16 | +0.019 ± 0.012 | -0.0037 ± 0.0011 | +0.05 ± 0.02 |
| MLB, the longer years | | 4.444 | 8.16 | 22.77 | 1.142 | 0.2919 | 5.14 |
| MLB 2025-26 | | 4.465 | 8.40 | 22.33 | 1.155 | 0.2901 | 5.10 |

**What the sums say (Dec 24, 2026, with 4b5):**
- 🚩 **Strikeouts fell two merges in a row** (-0.16, -0.57), away from MLB: 21.97 against 22.33 (2025-26) or 22.77 (2021-25). That is the map's flag. **Looked at (483a):** 0.46 of 4b5's 0.57 is strikeouts looking, from sinkers with two strikes; swinging strikeouts are at MLB's rate. 4b8 mends it, not with `reach`.
- **Average on balls in play fell for the first time** (-0.0038): 0.2906, between MLB's two lines (0.2901 and 0.2919). It was 0.003 to 0.004 over them.
- **Starters' innings came down for the first time** (-0.04), toward MLB: 5.31 against 5.1. The sum is still +0.05, and nothing guards it (R2.5).
- **Walks** hold at 8.28, between MLB's 8.16 and 8.40. **Runs** 4.43 against 4.44 to 4.47. **Home runs** 1.15, MLB's.

**MLB's lines:** walks without intentional ones, strikeouts and average on balls in play from the pitch data, 2021-25; runs, home runs and innings a start from `tools/lib/realera.js`, 2022-26. The last line is 2025-26 for all six.

**Not saved:** the sweeper's seasons (step 1) didn't store starters' innings, so that sum starts at step 3.

**To add a merge:** put its folder and judge seeds in the list at the top of `tools/lib/audit/r24-04b3/drift.py`, run it from the repo's root, and paste the table here.
