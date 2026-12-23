# R2.4 step 2, part 1 (MLB only): definitions, checks and fork, copied before any result

Copied from `docs/overhaul/r24/02-mix-measured.md`. Committed before any script was run on the data for a result (what had been looked at: file hashes, row counts, date ranges, the columns, and the season means of `zone`, `sz_top`, `sz_bot`, `arm_angle` and sinker break).

## Definitions (fixed)
- **Data:** releases `audit-cache-v2` (2024-26) and `audit-cache-v3` (2021-23), hashes checked against their manifests; regular season; bunts out of nothing here (a pitch is a pitch).
- **Types:** FF SI FC SL ST CU CH FS, with KC and SV in CU and FO in FS; PO UN FA EP KN CS SC left out.
- **Owns:** a pitcher-season of 300+ pitches owns a type he throws at 3 % or more (`r24b/arsenal-sizes.py`); every size and ownership number also at 5 %.
- **Role:** by outing. A starter is his team's **first pitcher of the game**, found from the data, not "pitched in the first inning". A pitcher-season's role is the one with most of his pitches.
- **Side:** same = `stand` equals `p_throws`. **Horizontal place** is turned so that + is the pitcher's arm side. **Height** is in the batter's own zone (0 the bottom, 1 the top).
- **Error:** 95 % bootstrap over pitchers, 400 draws. A cell under 500 pitches is printed and flagged, never used for a rule.

## Checks before any new number is believed
The scripts reproduce, on 2024-26 and this repository's earlier definitions: starters 4.91 and relievers 3.88 pitches; changeups 4.4 % same side and 15.5 % opposite; sinkers 21.8 and 11.6 (`state.md` 443). **One known conflict to settle:** the fastball drop with runners in scoring position is 4.3 points in `spec.md` 52 and 2.27 in the ledger's G-STRETCH row (68). Say what each measured, and give the number with side and count held.

## The fork (set now)
- **Part 2:** out of sample no better than role and hand for a type → step 3 draws that type by role and hand.
- **Part 4:** side + count misses every cell with 500+ pitches by at most 1.0 point → step 4 uses the added rule; else the table.
- **Part 5:** the same with 1.0 in and 2 points of zone share.
- Nothing is decided here about whether the engine is off: that is part 2 of this step.


## How the open points are read (Claude's defaults, set before any result)
1. **Qualified pitcher-season:** 300+ pitches of the eight types. Used for parts 1 to 4. Part 5 (aim) uses every pitch of the eight types.
2. **Role:** each game's first pitcher for each team makes a "start" outing; every other outing is relief. A pitcher-season is a starter's if at least half of his pitches were in start outings.
3. **Interval:** 400 draws of pitchers (the same draws for every number and season set, so differences between season sets are paired). A pitcher drawn brings all his seasons.
4. **Part 1 pairs:** by role; "independence" is the product of the two ownership shares within that role.
5. **Part 2:** "own fastball speed and spin" are the pitcher-season means over four-seamers and sinkers (cutters if he has neither), so that a curve owner's spin isn't raised by his curves. Arm angle: the mean over his pitches. Four-seam ride for arm angle: the mean induced break of his four-seamers less a straight line on arm angle fitted on 2024-25; set to 0 (no flag, which would tell the model whether he has a four-seamer) under 20 four-seamers. The ride term is left out of the four-seamer's own model. Baseline: role and hand. "Better" means the 2026 loss (log loss for owning, squared error for log use) falls, with the 95 % interval of the fall above 0. Owning and use are judged separately.
6. **Parts 3:** ranks are means over pitcher-seasons with zeros for pitches not thrown; also given by arsenal size.
7. **Part 4:** a cell's log ratio is log(pitches of the type / expected), pooled over its owners, expected = each owner's pitches in the cell times his own season share. n is the owners' pitches in the cell (the denominator). The added rule is fitted by proportional fitting (it keeps each side's and each count's totals). Misses are in points of use against the full table; printed both as fitted and with shares re-summed to 1 over each pitcher's arsenal. The fork uses the larger, and both 2024-26 and 2021-26 must pass.
8. **Runners, time through the order, pitch before:** observed less expected, expected = the pitcher's season share times the side-by-count ratio, re-summed to 1. "Pitch before" is the previous pitch of the same plate appearance.
9. **Part 5 count groups:** two strikes (any count with two strikes, 3-2 included), 3-0, ahead (0-1), even (0-0, 1-1), behind (1-0, 2-0, 2-1, 3-1). Heart, shadow, chase, waste: the cache's `zone` (Savant's attack zones). The added rule is fitted type by type (a side term and a count-group term for each type). The 1.0 in limit is put on the mean and the spread, both ways; height in inches is the zone fraction times 12 x the mean zone height in feet of the seasons read. Zone limit: each of the four shares within 2 points. n is the pitches of that type in the cell.
10. **2026's zone:** `sz_top` and `sz_bot` change in 2026 (the top is lower and half as spread). Height and zone shares are given as recorded, and also with each batter's own 2021-25 mean zone for every season (batters seen only in 2026 keep their own). The fork must pass both ways.
11. **Part 6:** steady if the two halves differ by no more than 2 standard errors, or by under 0.5 points of use or 0.5 in (only those two units). Otherwise moving. A moving number is put down as a **step at 2023** when 2022 to 2023 is the largest year-to-year move, is over 2 standard errors and is at least two thirds of the gap between the halves. That the rules caused it is a hypothesis.

## Amendment to 11, after the checks' output (it changes no fork line)
As written, 11 called the scoring-position drop a step at 2023 although 2023 moved against the gap between the halves (by season: 3.7, 4.3, 3.1, 3.6, 4.3, 5.0 points). The rule had no direction, and 2023 (a season under the new rules) sits in the older half. From here a step at 2023 also needs: the 2022 to 2023 move goes the same way as 2023-26 less 2021-22, and is at least two thirds of that difference.

## Amendment to 5, before part 2 was run
Averaging four-seamers and sinkers would let the sinker's share into "fastball speed" and "spin" (a sinker is slower and spins less), so a sinker owner would look slow and low-spin for that reason alone. Speed and spin are now the four-seamer's (20 or more thrown); without one, the sinker's plus the average four-seam less sinker gap of pitchers who have both, else the cutter's plus its gap. The gaps come from the seasons the model is fitted on.
