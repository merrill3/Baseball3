# R2.4 step 4b3: the counts, measured (the brief)

*Dec 24, 2026; the architect, session 3. Kind: measure and plan; nothing is built, `js/` stays as it is. A second reader follows. Defaults are Claude's; matching MLB by count is the owner's choice.*

**The question:** in each of the 12 counts, how far is the game from MLB, which faults hide each other, and in what order should they be fixed?

## What comes in
`state.md` 479b, 479f to 479h, 480, 480b, 480c. Tools: `r24-04b4/chain.py`, `r24-04b4/reader/chain2.py`, `r24-04b2/architect/count.py` (all under `tools/lib/audit/`). Two engines: **today's**, and **B** (corners on 4b2's aim, `r24-04b4/reader/join2.json`), because the game should soon look like B.

## What is measured
1. **The table of the 12 counts,** MLB beside both engines, with intervals: zone %, the umpire's edge, swings in and off the zone, whiffs a swing, fouls, wOBA on balls in play, strikes %, and wOBA after the count. Compared at like places where place matters.
2. **The swap test:** MLB's version of each part put into the chain, on both engines, one at a time, in pairs and all together (where pitches go; the umpire; swings; whiffs by place; fouls; contact). Read walks, strikeouts, first-pitch strikes, wOBA. **Which faults cancel?** If all of MLB's parts together don't give MLB's totals, say what is missing.
3. **479f again on both engines:** arithmetic against behavior.
4. **Whiffs around the edges** (480b: off two edges MLB 56 %, ours 40; just inside a corner 31 against 22): how big, by type and count, which existing number would move it.
5. **Years.** One table for every league line and gate in use: which years its target comes from now, whether MLB moved, and what one consistent choice (map rule 7) would give. **Propose; move nothing.** Umpires are ruled already (480c).

## What it hands over
- A short order of steps with a price for each: what it moves, what it must be judged with, its likely tight lines. Say plainly if 4b5, 4b6 and 4b7 should be joined, reordered or cut.
- `docs/overhaul/r24/drift.md` started: a line for each merge since R2.4 began (steps 1, 3, 4, 4b), from the judges' saved seasons, beside MLB, with the running sum.

## Limits
Engine seasons on seeds 104 to 109 only, no new fitting, no lever moved except swaps in scratch copies for part 2 (two or three of the largest swaps played as a check on the chain). Never 79 to 90, 97 to 99, or any seed from 122 up. If the chain and the seasons disagree in sign, the seasons win, and say so first.
