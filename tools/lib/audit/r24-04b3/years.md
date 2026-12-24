# Every league line and gate in use, and the years behind it (step 4b3, part 5)

*Lines from `r24-04b4/rule.json`, the newest rule. MLB's numbers: `out/years.txt` (my own count of every pitch), `tools/lib/realera.js` for runs, home runs and innings. **A proposal; nothing is moved.***

| Line or gate | Years now | Value now | 2021-25 | 2024-25 | 2025-26 | Did MLB move? | Proposed |
|---|---|---|---|---|---|---|---|
| Umpire just off one or two edges (shown: one) | 2025-26 (480c) | | 20.4 | 18.1 | 15 | **Yes, in 2025, by a grading change** | stays |
| Umpire just inside a corner | 2025 (480c) | | | | | same | stays |
| Zone % by count, 12 | 2024-25 (0-2, 1-2: 2021-25) | 0-0: 54.52 | 53.4 | 54.6 | 55.6 | **Yes, up with the umpires** (+1.1 in one winter) | **2025**; all counts but 0-2 and 1-2 |
| Swings in and off the zone (4-7b) | 2024-25 | | 67.4 / 28.4 | 67.2 / 28.3 | 66.2 / 28.2 | A little, in the zone | 2024-25 |
| Walks | 2021-25 | 8.13 | 8.16 | 8.05 | 8.40 | Year to year, 7.9 to 8.7 | **2025-26: 8.40** |
| Strikeouts | none written | 22.50 | 22.77 | 22.54 | 22.33 | Down slowly, 23.4 to 22.3 | **2025-26: 22.33** |
| First-pitch strikes | 2024-25 | 62.06 | 61.60 | 62.21 | 61.73 | 2024 is the high year | **2025-26: 61.73** |
| Hit batters | none written | 1.12 | 1.13 | 1.09 | 1.11 | No | stays, years written down |
| Runs a team-game | none written | 4.45 | 4.44 (2022-26) | 4.42 | 4.465 | No | stays |
| Home runs | none written | 1.14 | 1.14 (2022-26) | 1.14 | 1.155 | No | stays |
| Average on balls in play | today's engine | .2938 | .2919 | .2906 | .2901 | No, but for 2023's shift rule | **MLB, 2023-26: .2918** |
| Starters' innings | today's engine | 5.34 | 5.18 (2022-25) | 5.2 | 5.10 | Down slowly | **MLB, 2025-26: 5.10,** no farther |
| Whiffs, all types | today's engine | | 25.6 | 25.3 | 25.2 | Down slowly | MLB, 2024-26 |
| Whiffs, slider and sweeper | 2025 on (445) | | | | | Labels changed | stays |
| Whiffs by type and role, 16 | 2024-26 | | | | | Down 0.3 to 1.7 since 2021 | stays |
| Whiffs by type, the other 6 | today's engine | | | | | | MLB, 2024-26, no farther |
| Pitch use by type and role | 2024-26 | | | | | **Yes:** sweeper, splitter up; fastball down | stays |
| Pitch choice by side, runners, times | 2024-26 (third time through: 2021-26) | | | | | No | stays |
| Pitch choice, the mix table | 2021-26 | | | | | Yes, as pitch use | 2024-26 |
| Arsenal ranks | 2024-26 | | | | | | stays |
| Aim: place, height, corners (4b2's 97) | 2024-26 | | | | | Zone % did; 2026's plane differs | see below |
| Spread of walks and strikeouts, busiest relievers | today's engine | | | | | | stays until R2.5 |

**One rule that gives this table:**
1. **Whatever hangs on the umpire comes from the umpires' own years, 2025 on:** called strikes, zone %, walks, strikeouts, first-pitch strikes.
2. **What a trend moves: the last three years, 2024-26.** Use, whiffs, choice.
3. **What doesn't move: every year the rules allow.** Runs, home runs, hit batters, average on balls in play (from 2023, the shift rule).
4. **By place, 2026 is left out** or put on 2025's terms, since its pitches are recorded at another plane.
5. **Every line carries its years** in the rule file. Four carry none today.

**Against it:** two seasons are few, and 447 says never one alone. 2025's zone % by count is one season; 2026 on 2025's terms agrees with it (51.4 against 50.7 overall), but that conversion uses two average shifts. 2026's walks (8.65, the highest of the six) may include the ball-strike challenge system; I haven't checked that.

**What it would do to today's lines:** walks 8.29 to 8.38 pass on both. Strikeouts would sit 0.3 to 0.5 over MLB instead of 0.2 to 0.3. First-pitch strikes sit on the target instead of 0.3 under. Point B's 21.80 would be 0.53 under instead of 0.70. Starters' innings would show 0.24 too many, which no line shows today.
