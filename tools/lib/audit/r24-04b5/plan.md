# R2.4 step 4b5, the trial: the plan, written before any season

*Dec 24, 2026. The brief is `docs/overhaul/r24/04b5-join.md`. `js/` stays unchanged. Today = this branch's engine (3c801410a96c) in a salted copy; build = the same copy with `trial.patch` and a set of levers. All lines are in `rule.json` (171: 12 gates, 148 guards, 11 printed). What follows is Claude's default unless it says otherwise.*

## 1. Where the brief needed a reading
| The brief | What I found | Reading, the one that matches MLB |
|---|---|---|
| Gates 1 to 3: "MLB 2025-26", "2025", with "4b4's limits" | 4b4's limits for gates 2 and 3 (2.62, 3.37) were half the step from 2024 to 2025, needed because its years straddled it | limits as written; the years are the new ones, so MLB's values are 1.1, 15.3 and 52.8 |
| Numbers from 2025 alone | the shared lint stops on one season alone | kept, as ruled in 480c and 481c. `lint.sh` counts those 27 stops apart; any other fault fails |
| "No count ends farther than today beyond noise" | no pitches by count and place were saved | noise = two standard errors at 12 seasons a side, from the spread of the 12 saved seasons 110 to 121, with MLB's own sampling error (`noise.py`: 0.3 to 1.3 points). It leaves out how much MLB's hitters move from year to year (0.4 to 3.4 points a count), so it is strict |
| Corners: five numbers, `takeAll` at most 1.05 | `takeAll` multiplies the 12 `take` numbers of layer 4, so the two can't be told apart | `takeAll` stays 1 |
| Gate 5 (2025) beside 4b2's zone % behind by type (2024-25) | the two years differ by 0.5 to 1 point in these counts | both kept; the room is 1.0 to 1.4 a type. **Looked at early** |
| Step 4b's 13 zone % lines (2024-25) | gate 5 is the same thing on 2025 | gate 5 replaces them, with their limits: mean 0.35, a count 1.5, 3-0 2.5 |
| 4b4's gates 7a and 7b (chase, zone swing) | gate 4 covers both, more tightly | printed |
| "MLB's numbers leave out what the game hasn't got" | measured (`years.py`): without bunts and substitutes 2024-25 strikeouts are 22.4 (22.5 with), walks 2021-25 8.1, hit batters and balls in play the same | no line moves |

## 2. The gates' measure
- **Places** (1 to 6): 4b4's own code. MLB's rate at each of our pitches' places, then the two means.
- **By count** (3 and 4): 4b3's tables: a level by count, type group and distance from the edge, plus a value by place. On the pitches they were made from they give MLB's own rates exactly. Average misses are weighted by MLB's pitches in the count.
- **Aim** (6): 4b2's judge (`nine.py`), targets 1, 2, 3, 5, 7 and 8. Target 9 (hit batters) is a season line.

## 3. Fitting: seeds 104 to 109, at most six rounds (a round = one set of levers on six seeds)
0. **Rebuild first:** today and the reader's point MJr on 104 and 105, beside 481b's numbers. MJr on all six seeds is the look at where it stands, and not a round.
1. **By arithmetic, layer by layer, in the brief's order.** Each season notes, for every pitch, what the swing choice and the call rest on, so any corners, lines, takes and umpire can be worked out without playing.
   - Umpire (`callRound`, `callOut`, `callBall`, `callStrike`): least squares on gates 1 to 3 over their limits and the 12 counts over half of today's average miss.
   - Hitters (`eyeRound`, `eyeOut`, `line`, `take`): the same on gates 4 to 6 and the 24 cells.
   - Zone %: each count moved by its miss over 0.5, as 481b.
   - `reach`: one factor, set from the round's strikeouts by 480b's rate (-0.30 strikeouts a 1 % up).
2. **Aim inside 70 % of every gate's limit.** If a season line misses, the room left inside the gates is used toward it.
3. **Every layer is written down:** the chosen point's layers are played one on top of the other on 104 to 109.

## 4. How I choose between points
1. Fewest lines missed on the plain six seasons (gates and guards together).
2. Then the highest two-stage chance at 12 seasons (`rule.js chance`, 104 to 109).
3. Within 3 points: the smaller sum of squared gate misses over limits, then the earlier round.
4. **Stop** at no line missed and 85 % or more, or after two rounds in a row that add under 3 points, or at six.
5. **The fallback, as the brief names it:** if no point with the umpire by count (layer 5) has every line inside on 104 to 109 after four rounds, the last two fit layers 1 to 4 and 6 without it, and that is frozen if it has every line inside there. Chosen on 104 to 109 only.
6. **Freeze** (`point.json`, committed). Then 257 to 268 once for each engine. One read, one verdict, no refit, whatever it says.
7. **If nothing passes everything:** name the line and the lever that would move it, freeze the best by 1 to 3, read it once for a clean number, stop. No line moves.

## 5. The rule tested both ways
On the fitting seasons and again on 257 to 268: a build like the point passes at least 85 % (12 or 24 seasons), today's engine at most 15 %, each gate a stated step off at most 15 %.

**Never played:** 79 to 90, 97 to 99, 122 to 127, 233 to 256.

## 6. Predictions, before any season
- The rebuild gives 481b's walks, strikeouts and first-pitch strikes to the second decimal: 95 %.
- MJr's gate 4 (swings off two edges) lands between -1.5 and -2.8: 80 %. The hitters' radius falls to 0.7 to 0.8 and brings it inside 1.4 without breaking gates 5 and 6: 75 %.
- MJr misses gate 5's mean: 60 %. The refit mends it.
- Both average misses by count are under half of today's: calls 85 %, swings 85 %. **The likeliest line to fail among the 36 counts:** a count where today is already right (0-0 or 3-1).
- The season's tight lines: strikeouts, hit batters, average on balls in play, and zone % behind for one type (2025 against 2024-25).
- `reach` ends at 0.97 to 0.985. Walks 8.1 to 8.4, runs 4.40 to 4.50, starters' innings 5.27 to 5.33.
- Wild pitches and passed balls rise by 0.01 to 0.03, since aim goes lower: 60 %; past the line: 15 %.
- One point has every line inside on 104 to 109: 65 %. The frozen point has every line inside on 257 to 268: **45 %.** The fallback is needed: 20 %.

## Rounds (written as they were played)
- **Rebuild.** Today's 1,853 values on 104 are 4b4's to the last number, and `trial.patch` switched off changes none. MJr gives 481b's 8.24 / 22.26 / 61.52. On the full rule it misses 4 of 163: gate 4 (-2.08), swings off the zone at 3-2, and zone % behind for cutters and changeups (the clash of years named in section 1).
- **Round 1** (from MJr): hitters' radius 0.82, all 24 cells set to MLB, zone % behind in the count aimed 0.65 under 2025's. Misses 2: sinker whiffs (13.95, limit 13.93), and starters' (13.51, limit 13.49).
- **Round 2** (from round 1): `reach` 0.99 of 4b2's in place of 0.98; swings in the zone with two strikes aimed 0.5 under 2024-25's, where MLB's 2025 hitters were (0.4 to 1.0 under 2024's); zone % behind 0.5 under.
- **Round 2 has every one of the 163 lines inside.** Chance at 12 seasons 64 % (two-stage; 94 % drawn directly), under the 85 % that stops the fit. Held down by the ten busiest relievers' innings (83 %; no lever, it swings by 4.6 innings a season by itself, and the three points read -2.1, -0.4 and -4.7) and zone % behind for cutters (90 %).
- **Round 3** (from round 2): zone % behind aimed 0.65 under 2025's, everything else centred again.
- **Round 3 has every line inside too;** chance 56 %. It adds nothing by the number, but the whole difference is the ten busiest relievers (70 %). Without that line rounds 2 and 3 are alike.
- **Round 4:** the middle of rounds 2 and 3. If it adds under 3 points, that is two in a row and the fit stops.
- **Round 4 has every line inside;** chance 64 %, 0.1 over round 2. That is two rounds in a row under 3 points, so the fit stops after four of six.
- **The choice:** rounds 2 and 4 miss nothing and stand within 3 points (64.0 and 64.1), so the smaller sum of squared gate misses decides: round 4's 1.53 against 1.79 (round 3's is 1.54, but its chance is 8 points lower). The fallback isn't needed.
- **Frozen: `point.json`, round 4,** committed before any season on 257 to 268.
- **The read, 257 to 268, both engines, once:** all 163 lines inside (`out/judge.txt`). Nothing is refitted.
