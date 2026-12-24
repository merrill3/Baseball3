# R2.4 step 4b4, first half: the plan, written before any season

*Dec 24, 2026. The brief is `docs/overhaul/r24/04b4-corners.md`. `js/` stays unchanged. Today = this branch's engine (3c801410a96c) in a salted copy; build = the same copy with `trial.patch` and a set of levers. Everything here is Claude's default unless it says otherwise.*

## 1. MLB's targets (`mlb.py`, `out/mlb.txt`; 4.25 million raw pitches, hashes checked)
At one fixed set of places, counts and types, so a change is the umpires' or hitters' own. "Just" is within 0.3 ft.

| % | 2021 | 2022 | 2023 | 2024 | 2025 | 2026 | 2024-25 less 2021-23 | Target, 2024-25 (± 95 %) |
|---|---|---|---|---|---|---|---|---|
| 1. Called strikes, takes just off two edges | 2.7 | 2.4 | 1.8 | 1.8 | 1.4 | 0.9 | -0.7 ± 0.1 | 1.6 ± 0.2 |
| 2. ... just off one edge | 23.8 | 21.9 | 19.8 | 20.4 | 15.2 | 15.3 | -4.0 ± 0.2 | 18.0 ± 0.3 |
| 3. ... just inside a corner | 62.0 | 61.1 | 62.1 | 60.0 | 53.3 | 70.9 | -5.1 ± 0.4 | 56.3 ± 0.7 |
| 4. Swings just off two edges | 28.7 | 29.8 | 29.1 | 29.1 | 27.8 | 31.1 | -0.8 ± 0.5 | 28.8 ± 0.8 |
| 5. ... just off one edge | 45.5 | 46.3 | 45.0 | 44.9 | 43.5 | 47.3 | -1.4 ± 0.3 | 44.8 ± 0.5 |
| 6. ... just inside a corner | 51.0 | 52.1 | 51.9 | 51.2 | 49.7 | 52.9 | -1.2 ± 0.4 | 51.3 ± 0.7 |
| 7a. Swings off the plate | 28.7 | 29.4 | 28.5 | 28.4 | 27.5 | 30.4 | -0.9 ± 0.3 | 28.3 ± 0.4 |
| 7b. Swings in the zone | 67.6 | 67.5 | 66.9 | 67.3 | 66.2 | 66.7 | -0.6 ± 0.3 | 67.2 ± 0.4 |

- **Years: 2024 and 2025 for all eight** (map rule 7). The two halves differ by more than 2 standard errors in all but number 4. **2026 is out:** its recorded zone is smaller, and it stands 1.5 to 3 ordinary spreads from the five years before in seven of the eight.
- 🚩 **2024 and 2025 aren't alike for umpires:** off one edge 20.4, then 15.2. The mean straddles a change, so the limits of 2 and 3 are half that year's step.
- **How round, from MLB alone** (`size.py`): umpires 0.55 ft in five of the six years' groups (2026: 0.39); hitters 0.8 (0.75 to 1.0 by year, and flat: 0.6 to 1.0 fit almost alike).

## 2. The gates (numbers in `rule.json`)
Each is **ours less MLB's at the same places** (`reader.py`): every one of our pitches is given MLB's rate at its own place (`surface.json`; calls by place alone, swings also by count and type group), and the two means are compared over the pooled pitches.
- **1 to 6:** within 2 points, or half the step from 2024 to 2025 if that is more (2: 2.62; 3: 3.37).
- **7a and 7b:** no farther from MLB than today on the same seeds, or within 0.5.

## 3. The guards
Every season line of step 4b's rule, bands as they stand; its 13 gates are guards here. Two changes, both from the brief: **walks no farther than today + 0.37 from 8.13 %**; **hit batters 0.97 to 1.27 %**. "Head" bands are beside today on the same seeds. The scripts (worth, ladders, time, old save, tests) are named in the rule and run on today's engine by `lint`; they judge the build, not this trial. The by-pitch card is printed.

## 4. What may move: five numbers, all the same in every count
`PITCH.callRound`, `PITCH.callOut` (umpire); `CPU.swing.eyeRound`, `eyeOut`, `takeAll` (hitters). At 0, 0, 0, 0, 1 the season must be today's to the last number (checked on seed 104).

**Every other reader of the zone's edge in `js/core/`, and why it stays a box in the trial:**

| Where | What it does | |
|---|---|---|
| `pitch.js` 264, `expect` | how hard a pitch is to hit by place | box: it sets whiffs, which may not move here. MLB's whiffs are 15 to 20 points higher off two edges than one at the same distance: handed to 4b5 |
| 382, `away` | exit speed lost by place | box: its size (`locLoss`) is 0, so it does nothing |
| 392, `outside` | exit speed lost off the plate | box: how a ball is hit, not how it is judged |
| 528, `layOff` | is an off-speed pitch headed off the plate? | box: it only asks yes or no, and the plate is a box |
| `war.js` 138 to 148 | framing runs: takes sorted by distance from the box | not `zoneEdge`, but the same question. No game changes. **The build should sort by the umpire's own distance** |
| `inZone`, `season.js`'s maps, the drawn zone | zone %, heat maps | box: the rule book's zone, and the brief keeps the drawing |

## 5. Fitting: seeds 104 to 109, at most six rounds (a round = one set of levers on six seeds)
- **Start by arithmetic** (`fit.py`): a probe season notes, for every pitch, what the swing choice and the call rest on, so any five numbers give all eight gates at once. Least sum of squared misses, each over its limit (7a and 7b over 0.5). `takeAll` stays 1 if every gate can sit inside half its limit without it.
- **After each round:** the arithmetic is corrected by what the seasons read above it.
- **If a guard misses,** the room left inside the gates is used toward it: the point moves along the direction that helps the guard most, never past 70 % of a gate's limit. No other lever.

## 6. How I choose between points
1. For each point, `rule.js chance` on 104 to 109: the chance that **every** season line passes at 12 seasons, two-stage. The highest wins.
2. Within 3 points: fewer lines missed on the plain six seasons; then the smaller sum of squared gate misses over limits; then fewer numbers used.
3. Stop early if a point passes every line at 85 % or more, or after two rounds in a row that add under 3 points.
4. **Freeze** (`point.json`, committed). Then 110 to 121 once for today and once for the point. One read, one verdict; no change after it.
5. **The rule itself,** on 110 to 121: the point must pass at least 85 % (12 or 24 seasons), today's engine at most 15 %, and a build twice a limit off at most 15 %.
6. **If no point passes everything:** name the line, name the lever that would move it, stop. No line moves.

Never played: 79 to 90, 97 to 99, 122 and up. The build's judge: 233 to 256.

## 7. Predictions, before any season
- Today at like places: gate 1 +9 to +11, gate 4 +11 to +13, gate 3 +10 or more, gates 2 and 5 inside their limits. Today fails 1, 3, 4: 90 %.
- One point brings all eight gates inside: 80 %. `takeAll` is needed: 50 %.
- Umpire near 0.5 ft and +0.03; hitters 0.7 to 0.9 ft and +0.05 to +0.12.
- Walks rise 0.1 to 0.4 against today; runs +0.03 to +0.12; strikeouts within 0.4; hit batters unchanged.
- Whiffs fall a little (fewer swings at the hardest places). **The tight lines: walks' upper end and four-seamers' or sweepers' whiffs.**
- One point passes every line on 104 to 109: 55 %. The frozen point passes on 110 to 121: 45 %.

## Amendment 1, after round 1 (no line, lever or limit changes)
- **Round 1 puts all eight gates inside, and misses walks (9.40, ceiling 8.75), first-pitch strikes (59.2, floor 61.25), starters' innings and the spread of walks.**
- **The arithmetic was right about it** (walks +1.06 against +1.02 played), so it now has a chain through the counts (`chain.py`) and a search of the room inside the gates (`room.py`, `out/room.txt`). It says **no point holds both**: with every gate inside its limit walks rise at least 0.66 (allowed 0.37) and first-pitch strikes fall at least 1.25 (allowed about 0.5).
- **Rounds 2 and 3 are therefore the two ends, to check that with seasons.** Round 2: every gate inside, the fewest walks. Round 3: walks and first-pitch strikes inside, the smallest worst gate. This goes past the 70 % of section 5 on purpose: at 70 % the arithmetic finds no point at all. Round 4 is what the seasons of 2 and 3 say is best by section 6.

## The freeze (before any season of 110 to 121)
| Round | `callRound`, `callOut`, `eyeRound`, `eyeOut`, `takeAll` | Lines missed on 104 to 109 | Chance at twelve seasons |
|---|---|---|---|
| 1 | 0.394, -0.008, 0.924, 0.125, 1.24 | 4: walks 9.40, first-pitch strikes 59.2, starters' innings, spread of walks | 0 % |
| **2, frozen** | 0.422, 0.012, 0.9, 0.118, 1.247 | 3: walks 9.02, first-pitch strikes 59.9, starters' innings | 0 % |
| 3 | 0.438, 0.019, 1.038, 0.138, 1.005 | 5: gates 2, 4, 5, 7b; sweepers' whiffs | 0 % |

- **Two rounds in a row added nothing, so fitting stops at three (section 6, rule 3); round 4 isn't played.** Between the two ends the arithmetic misses both sides, and it has been within 0.05 on walks and 0.4 on every gate but 3 (0.6).
- **Round 2 is frozen by section 6, rule 2 (fewest lines missed): `point.json`. It is expected to fail** on walks, first-pitch strikes and starters' innings.
- Next: 110 to 121 once for today and once for the point.
- **After the verdict, one diagnosis on spent seasons, not a round and not a point:** the arithmetic on pitches thrown with step 4b2's frozen aim (a probe of its `point.json`, seeds 104 and 105), to name the lever that is missing. The aim may not move in this step and can't rescue this verdict.
