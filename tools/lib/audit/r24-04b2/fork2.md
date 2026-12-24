# R2.4 step 4b2, second half: the plan, written before any season

*478, 478a, 478b and 478c win over the brief. Measure only: `js/` stays unchanged. Today = the engine with step 4b (477), in a salted copy. Build = the same copy with `aim.patch` and a set of levers.*

## 1. What may move
The aim numbers (`CPU.pitch.spots`), `CPU.pitch.zone`, `zoneType`, `inside`, and `TYPE.*.reach`. Nothing else. Families: four-seamers; sinkers; cutters; breaking; off-speed. Start: `reader/point-reader.json`.

## 2. The nine targets, how each is read (`nine.py`)
- **1 to 3 and 8:** the 80 cells, pooled pitches of the seasons, from `hook.js` (the shared `season.js`, with every pitch's place added up on the side; no change to the game or to `season.js`). Target 8 compares each cell with today's on the same seeds.
- **4:** step 4b's lines "1 counts" and "2 ..." as they stand. **5:** the engine's own zone flag, more balls than strikes.
- **6:** every other season line of `r24-04b/rule.json`, no band moved. Bands "beside the head" are beside **today, this engine**. The script guards (worth, ladders, old save) belong to a build, not to this check; the season's time is printed.
- **7:** each type's miss at most today's plus its allowance; the mean miss by use at most today's + 0.1; the same over the six types that aren't four-seamers or sinkers. Today's from the same seeds. The use that weights is MLB's.
- **9:** hit batters 0.97 to 1.27 % of plate appearances.

## 3. Fitting: seeds 104 to 109, at most eight rounds (a round = one set of levers played on the six seeds)
- **Aim:** place and height are straight lines in the chances, so the arithmetic (`reader/sim.js`) is fitted to *MLB's number less what the last season round read above the arithmetic in that cell*. Target 8 is inside the fit.
- **Zone table and `zoneType`:** moved by the season's own miss over 57 points for 1.00 of aim.
- **`reach`:** moved by the seasons' whiffs, aiming at the middle of what the type's three lines (all, starters, relievers) and today's allow together. **`inside`:** toward 1.12 % hit batters.
- **`far`:** one round goes to all eight at 1. If that point does as well (section 4), it is the one taken.

## 4. How I choose between points (fixed here)
1. For each point: 4,000 draws of 12 seasons out of its six, drawn twice (the six again first, then the twelve), today's drawn with the same seeds. **The chance = the share of draws in which every line of all nine targets passes.**
2. The highest chance wins. Within 3 points of chance, the one with fewer lines missed on the plain six seasons; then the one whose worst line has more room, in standard errors of twelve seasons; then the one with fewer numbers.
3. Rounds stop early only if a point passes every line and its chance is 85 % or more. Otherwise all eight are used, or fewer if two rounds in a row add nothing (under 3 points of chance).
4. **Then freeze** (`point.json`, committed), and play 110 to 121 once for today and for the point. No change after that. One read, one verdict.

## 5. If no point meets everything
Name the line or lines that stop it, and why no allowed lever moves them. Then **the trade map**: what an inch of place costs in the lines that stop it. Points between today's aim and the frozen one (one half of the way in every chance, the zone table refitted by the same slope), on 104 to 109 only. They are for the map, never to replace the frozen point.

## 6. Printed, not judged
478b's part 5: hit batters by type, side and by walk-rate thirds; breaking balls high with two strikes; the 25-box map; left- and right-handers apart; home runs and pulled balls by type; wild pitches. Also the platoon edge, mismatched pairs (`formH3`, like for like), hanging pitches, the share of zone aims that land in the zone, the season's time, strikes % by count.

## 7. Predictions, before any season
- Targets 1 to 5 and 8 pass on 110 to 121: 80 %. Ground balls: 75 %.
- What stops it, if anything: whiffs of one type where starters and relievers pull apart, or home runs from higher four-seamers.
- Walks fall a little; strikeouts rise and `reach` takes them back. Runs within 0.05.
- One point meets all nine: 40 %.

**Never played here:** 79 to 90, 97 to 99, and any seed from 122 up.

## Amendment 1, after rounds 1 and 2
- **Round 1 passed targets 1 to 5 and 7 to 9.** Round 2 brought every whiff line inside with `reach`. **Walks, runs and starters' innings miss in both** (walks 7.65 and 7.45, floor 7.79).
- **`far` is fitted now, to MLB's waste share by type** (one number a type). Our breaking and off-speed pitches are far off the plate less often than MLB's (6.8 % of all pitches, MLB 8.1), and such pitches are seldom chased. It is an aim number and moves toward MLB; no target moves.
- The round with `far` at 1 (section 3) is played only if a point with fitted `far` passes, since dropping it can only take walks away.

## Amendment 2, after round 3
- **Round 3 passed every line, with a 57 % chance of doing it again at twelve seasons.** Walks, runs and BABIP are close to their edges.
- **`reach` now aims at MLB's whiffs by type** (starters' and relievers' misses balanced), as far as the type's lines leave 3 standard errors of room, instead of the middle of the allowed band. Reason seen in rounds 1 to 3: fewer whiffs mean shorter plate appearances, so fewer walks and runs. It moves toward MLB; no line moves.

## Amendment 3, after round 4
Round 4 passed every line too (chance 42 %); it differs from round 3 by about the noise of six seasons. **From round 5 on, what the seasons read above the arithmetic, and the whiffs, are averaged over the rounds that share this design (3 on).** The choice between points (section 4) doesn't change.

## The freeze (before any season of 110 to 121)
| Round | What changed | Lines missed, of 106 | Chance at twelve seasons |
|---|---|---|---|
| 1 | the reader's start, zone table refitted | 9 | 0 % |
| 2 | `reach` refitted | 4 | 0 % |
| **3** | `far` fitted to MLB's waste share | **0** | **57 %** |
| 4 | `reach` to MLB's whiffs | 0 | 42 % |
| 5 | corrections averaged over rounds 3 and 4 | 1 (runs) | 20 % |
| 6 | round 5 with `far` at 1 | 4 | 0 % |

- **Rounds 4 and 5 added nothing, so fitting stops at six rounds (section 4, rule 3). Round 3 has the highest chance and is frozen: `point.json`.** `far` is needed.
- **Its 57 % is flattered:** rounds 3 to 5 are nearly the same point, and the best of three was picked. Pooled, they read runs 4.297 against a floor of 4.285.
- Next: 110 to 121 once for today and once for the point. No change after that.

## Amendment 4, after the verdict (110 to 121: 105 of 106 lines pass; walks 7.76 % against a floor of 7.79)
**No point meets everything.** The trade map (section 5) gets a second point, three quarters of the way, because place and height would still be inside their limits there and half way they wouldn't. Both on 104 to 109. They are for the map: they were chosen after the verdict and can't replace the frozen point.
- **Changed before either was played:** 80 % of the way instead of 75 (the arithmetic reads place 1.03 in there, over the limit), and `inside` at 0 in both (a mixed `inside` hits 1.34 to 1.47 % of batters).

## Amendment 5, after the two map points: one control
Half way already loses 0.45 points of walks, nearly all that the frozen point loses (0.52). But both map points have `inside` at 0 where today has 0.11, so the map mixes two changes. **The control `h00`: today's aim, `far` and `reach`, with `inside` at 0 and the zone table refitted the same way, on 104 to 109.** If it loses about as much, `inside` is the cost and not place; if it loses little, the first half of the move is. For the map only; it can't become the point.
- **Result:** the control loses 0.29 of walks and 0.09 runs, over half of what the frozen point loses. So the first step (zone % by type and `inside`) costs more than all the aim after it.
