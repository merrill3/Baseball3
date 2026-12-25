# R2.4 step 4b16: holes of one's own (the brief; measure only)

*Dec 25, 2026 (Korean time); the architect, session 3. Claude's defaults; the owner's rules: "match MLB", and look past averages for "good fits and bad fits" (`state.md` 496d). Runs beside step 4b13; it changes nothing and needs no result of it.*

**The question:** how much of an MLB hitter's weakness is the hitter's own (a place, a pitch type, a speed), and how much is just being good or bad at contact? The same for a pitcher's strengths. In ours, misses down the middle go with misses on low slow pitches at r 0.74, MLB's at 0.43; pitchers 0.59 and 0.24.

**Read:** `state.md` 496b to 496f, `gap-scan.md`, `tools/lib/audit/r24arch/` (`spotfake.py`, `uppercut.py`, `contact_floor.py`), brief X1 in `docs/overhaul/briefs/` (matchups looked additive: respect it).

## Do (branch `claude/r24-04b16-1`, report **499**)
1. **MLB first,** 2021 to 2026 where the data allows, else 2024 to 2026. For each hitter, results by cell (type or speed group × height × side; few enough cells to be steady) less what the pitches seen and the hitter's general skill say. For misses, chases, and damage on contact.
   - **Is the rest real?** Split halves and the same hitter a year apart, with sampling noise taken out. Size it in points of misses. The raw r of 0.43 against 0.74 is partly noise: take that out on both sides before anything is claimed.
   - **How many kinds of hole are there?** The fewest traits that carry most of it (for example high fastballs against low breaking balls), and what they go with: attack angle, bat speed, swing length, height of the zone, side.
2. **Pitchers:** the same for a pitcher's misses by cell, after speed, movement and place are held.
3. **What it is worth:** does a hitter with a hole see more pitches there? Does a pitcher whose best pitch fits the hole gain, beyond the two added up? X1 said mostly additive: check it on the cells, not on totals.
4. **Ours, the same code,** three seasons of today's engine (`node tools/audit.js engine-cache`, seeds 104 to 106). Which numbers in `pitch.js` and `ratings.js` make a hitter's skill one thing? Name them, with the uppercut (4b14) in mind: it may give part of the holes by itself.
5. **The proposal, in words and numbers:** the smallest change that would give MLB's size of holes, whether it needs a new hidden trait or only the ones players have, what a scout or a coach could see of it, and the risk to what is already fitted. What MLB can't answer goes under its own heading, for the owner.

**Stop rules:** if the part that is their own is under 1 point of misses or doesn't repeat (r under 0.3 a year apart, noise taken out), say so plainly and propose nothing. No engine change, no build, no fitting. Seeds 353 to 400 and 425 to 472 stay unplayed.
