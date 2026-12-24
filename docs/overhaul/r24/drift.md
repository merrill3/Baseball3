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
| before 4b8, swings by type | 24 | 4.430 | 8.23 | 22.22 | 1.158 | 0.2911 | 5.32 |
| **4b8, swings by type** | | +0.019 ± 0.011 | +0.18 ± 0.02 | +0.07 ± 0.04 | -0.004 ± 0.004 | +0.0006 ± 0.0003 | -0.05 ± 0.01 |
| after 4b8 | | 4.449 | 8.41 | 22.30 | 1.154 | 0.2917 | 5.27 |
| **Sum of the changes** | | -0.045 ± 0.040 | -0.32 ± 0.09 | -0.24 ± 0.17 | +0.015 ± 0.012 | -0.0032 ± 0.0011 | -0.00 ± 0.02 |
| MLB, the longer years | | 4.444 | 8.16 | 22.77 | 1.142 | 0.2919 | 5.14 |
| MLB 2025-26 | | 4.465 | 8.40 | 22.33 | 1.155 | 0.2901 | 5.10 |

**What the sums say (Dec 24, 2026, with 4b8):**
- **Strikeouts stopped falling** (+0.07): 22.30 against MLB's 22.33 (2025-26) or 22.77 (2021-25). The two falls before (-0.16, -0.57) are looked at in 483a. What is left is strikeouts looking, 4.80 % of batters against 5.24: 4b11's.
- **Walks rose** (+0.18): 8.41, at MLB's 8.40 (2025-26), over its 8.16 (2021-25). The sum is still -0.32.
- **Starters' innings came down a second time** (-0.05): 5.27 against 5.1. The sum is 0 now; nothing guards it (R2.5).
- **Runs** 4.45 against 4.44 to 4.47. **Average on balls in play** 0.2917, between MLB's two lines. **Home runs** 1.15, MLB's.

**MLB's lines:** walks without intentional ones, strikeouts and average on balls in play from the pitch data, 2021-25; runs, home runs and innings a start from `tools/lib/realera.js`, 2022-26. The last line is 2025-26 for all six.

**Not saved:** the sweeper's seasons (step 1) didn't store starters' innings, so that sum starts at step 3.

**To add a merge:** put its folder and judge seeds in the list at the top of `tools/lib/audit/r24-04b3/drift.py`, run it from the repo's root, and paste the table here.
