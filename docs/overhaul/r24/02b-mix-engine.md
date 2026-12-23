# Step 2, part 2: the engine beside MLB's mix and aim

*Measure, ships nothing; a Sonnet cloud session; branch `claude/r24-02b-engine`; report `state.md` **459**. On the engine with the sweeper (checksum 265673ac). MLB's side: `state.md` 454 and `tools/lib/audit/r24-02/out/`.*

**The question.** How far is our engine from step 2's tables, and what happens to the rest of the game if pitches are chosen MLB's way?

## Parts
1. **The engine's own tables,** made by the same scripts as MLB's (`r24-02/lib.py` and the parts), from six salted seasons (seeds 104 to 109): sizes, ownership by role and hand, pairs; use by side x count for owners; runners in scoring position, times through the order, the pitch before; aim by type x side x count group. First prove on one season that every column has MLB's sign and unit (side, arm side +, height in the zone), and that the engine's league numbers match its own season report.
2. **The gap,** ranked by how much of the league's pitches it touches: the ten largest for arsenals, choice and aim.
3. **A trial of step 4 in scratch** (not shipped): the manager's weight for a pitch x MLB's table (side x count), the present count rules (behind, put-away) taken out where the table covers them, `use` refitted so each type's league use holds. Six seasons beside the head's: the platoon edge of hitters and of pitchers (wOBA, same against opposite hand, beside MLB's 2024-26), runs, K, BB, HR, whiffs by type, the season's time. With and without the scoring-position rule (-4.4 points of fastballs with side and count held).
4. **Levers:** for each of the ten gaps, the setting that exists today, or "none", with the list of tables searched (`tune.js` `TYPE`, `CPU.pitch`, `GEN`).

## The fork for aim (set now, before any engine number)
With the engine's and MLB's 80 cells compared, each weighted by its pitches: **step 4b goes into R** if the mean miss in place or height is over 1.0 in, or the mean miss in the chase-and-waste share is over 2 points. Otherwise aim is closed as good enough and the numbers are kept. *Mean place is aim and miss together on both sides.*

## Gates
`js/` unchanged; `test.js` passes; every table re-made from committed scripts; the head's seasons identical in league line to a plain run of the same seeds and salts.

## Limits to say
Steps 3's bigger arsenals will change the choice table's effect: read here for direction and size, not as step 4's final numbers. MLB's 2026 zone is recorded lower at the top (454), so heights are compared on 2024-25 and on 2026 apart.

**Prediction (the architect):** the largest choice gaps are changeups by side and sinkers by count; the platoon edge grows by a tenth to a third; aim is off mostly for breaking balls low, and 4b goes in.
