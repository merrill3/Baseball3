# Step 4b2's second reader: the targets, before any season

*An independent review, its own session; Opus medium; branch `claude/r24-04b2-reader`; report `state.md` **478b**. Play no engine season. `js/` unchanged. The work is 478, the architect's rulings 478a, the brief `04b2-aim.md`. Look for what is wrong. The owner's word: accuracy over speed.*

**Answer first: READY, READY WITH CHANGES or NOT READY.**

1. **MLB's targets from the raw pitches, in your own code,** not `mlb.py`: place, height, zone %, chase and waste for the 80 cells; zone % behind by type; ground balls by type. The definitions too: arm side for both hands, height as a share of each zone (MLB's is each batter's, the engine's fixed and 1 to 2 in shorter), the behind group. Is leaving 2026 out of heights but not of place right?
2. **Is it the fifth run of R2.3's failure (301, 310, 315, 326, 329, 358, 364)?** Argue the case that it is. Check "77 % of zone aims still land" with your own arithmetic on the engine's scatter, sharp and wild pitchers apart: does a wild one lose more strikes?
3. **The patch.** Switched off, does it play the same (`gametest.js 1000 7`)? Switched on, is every branch reached and right (buried pitches, pitches inside, three balls, left-handers, the nibbler)? Are 64 numbers needed: what does the smallest rule that meets targets 1 to 3 look like?
4. **The rulings of 478a, attacked.** Target 7's new reading was made after the estimate was seen: is it right, too loose, and does it catch a build whose ground balls really get worse? Put its eight numbers in `targets.json`. Target 8: compute it on `point.json`, name the cells it catches, and say if it is a fair line or one no build could meet.
5. **What the targets don't see.** Would a build that passes all eight still look or play wrong? Hanging pitches, the platoon edge, sweepers and sliders to the same side, hit batters. Say what else must be printed.
6. **The chance that one point meets everything,** with your reason.

Commit and push after each part. Label causes measured or hypothesis. No model names in pushed files. Heading `## 478b. DRAFT ...` until finished; then message the session that created you.
