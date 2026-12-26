# R2.4 step 4b10a: how MLB's misses slant (the brief; measure only)

*Dec 26, 2026; the architect, session 3; Claude's defaults. Report 523, 70 lines at most. Branch `claude/r24-04b10a`. **Nothing changes in `js/`. The owner's usage is nearly spent:** read only what is named, print short tables, scripts of about a minute, no season but one export of ours. Aim to be done in 90 minutes. Commit and push after each question.*

**The question:** pitches that miss high go toward the arm side in MLB and low ones toward the glove side; ours don't. How much of that is the arm (the miss) and how much the aim (the target), and what single rule would give our game MLB's shape?

**Read:** `CLAUDE.md`; `state.md` 520j, 482 and 482b, 522a; `docs/overhaul/part1-charter.md` 5.11 ("Stop and ask outside"); in `js/core/pitch.js` the throw (lines 95 to 165) and the aim it calls; `tools/lib/audit/r24arch/sptests.py` and `sptilt.py` (start from them). MLB: 2024 to 2026 as the earlier steps fetched it (`r24-04b25/` and its brief say how). Ours: seasons 104 to 106 of today's `js/` (`node tools/audit.js engine-cache`).

**What is known** (one pitcher, type, count and batter's side; the tie between height and arm side):

| | FF | SL | ST | CU | CH |
|---|---|---|---|---|---|
| MLB | .27 | .46 | .51 | .54 | .47 |
| Ours | .00 | -.02 | -.02 | -.02 | .04 |

## Questions, in this order
1. **The shape, not only the tie.** For each type (SI, FC and FS too): the long axis's angle, the spread along it and across it, and the tails (share past 2 and 3 spreads, along and across), MLB beside ours. By year; by batter's side.
2. **Arm or aim?** Nobody publishes targets, so come at it three ways and say where they agree:
   a. Does the axis follow the pitcher's arm angle (`arm_angle`, low slot to high)? A miss of the arm should; an aim needn't.
   b. Two pitches in a row of one type, same count group and batter: what they share is aim, the rest the arm. Slant of each part.
   c. Is the slant the same with 0-0, 3-0 and 0-2, though the aims differ?
3. **How much do pitchers differ?** The true spread of the slant and of each spread, luck removed; are they tied to walks (our Command)?
4. **The aim by count** (520j, points 1 and 2): the mean place at each count against the pitcher's own 0-0, side **and** height, all types. Where are ours off by more than .1 ft?
5. **One rule, tried on paper.** Take our own pitches, turn each miss by a slant for its type (and the arm angle, if 2a says so), keep its total size, and read again: pitches in the zone by count, where misses land (nine boxes round the zone), hit batters by height (MLB hits the same side 1.4 times as often, ours the other side 1.75), low pitches under 1 ft, walks with the bases full. What gets better, what gets worse, what stays? *Only then say which lever you would add, with its numbers and what you expect a season to show.*

**Whole curves, not averages** (the owner's rule): each answer gives distributions or shares by slice, beside how much MLB's own years differ.
**Traps:** plate_x is the catcher's view, so flip it for left-handers; a high fastball that is meant to be high isn't a miss; small groups make ties look weaker; our exports may name columns differently.
**Stop and write to the architect** if a cause stays unknown after one good look, or something fails three times. Build nothing.

End with: a verdict in five lines, the tables, the lever as numbers, what isn't sure, and the prompt for the build. Then message the architect (session_01TDepaaN9sM23LKyEYRNoph).

**Added Dec 26, after the start: questions 1, 2a, 2c and part of 2b are already read** (`r24arch/slant.py`, `out/slant.txt`; the tables stand in `gemini/slanted-misses.md`). The axis follows the arm angle (four-seamers 31 degrees under a slot of 20 to 70 over 50), it is the same in every count group, the spread across it is .55 to .62 ft for every type, and only the spread along it differs (.82 to 1.07). Tails are normal. Check them in one pass at most, then spend your time on questions 3 (walks), 4 and 5.
