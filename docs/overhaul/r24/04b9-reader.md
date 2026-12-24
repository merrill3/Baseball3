# R2.4 step 4b9: the second reader (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3. Kind: measure and judge. Branch `claude/r24-04b9-reader`, report `state.md` **491**. You didn't write 490; doubt it.*

**The question:** the first trial's point puts misses and fouls where MLB's are, yet strikeouts fall from 22.16 to 21.79 % (MLB 22.40, floor 21.80). **Why, and what should the second try change so that it passes for a true reason?**

Read: `04b9-place.md`, `state.md` 484b, 489b to 490a, `tools/lib/audit/r24-04b9/` (plan, part 1, rule, out).

## 1. Is 490 right?
- Run its judge again. Rebuild its two-strike table by your own code, from the stored seasons and cache v2.
- Look for a choice made after a result, a wrong year or population (bunts, position players pitching, intentional walks, foul tips, foul bunts), and a foul or a ball in play counted differently in ours and MLB's.

## 2. Where the 0.61 is
By the table, about 0.29 is too few batters reaching two strikes and 0.32 too few of those striking out. Split each by cause, holding the others at MLB's: the places thrown, swings, misses, fouls, called strikes, by count.
- **Early counts first:** 43.1 % put the ball in play before two strikes, MLB 42.4. The step's own lines on fouls and swings in play by strikes hold, so is it the swings, the places, or what is left inside those lines?
- **Called third strikes:** 4.69 against 5.27 (2024-25) or 5.15 (2025). 490 says mend the umpire first and it returns; 484b gave the umpire 0 to 0.1 at our places. **Which is right?** Say what 4b11 can honestly bring.

## 3. What should the second try be?
Judge at least these, each with the chance it passes on 24 new seasons, runs and the later steps counted:
- **a.** the same point with early contact mended (which number?);
- **b.** the two-strike spread moved within its line;
- **c.** the umpire step (4b11) first or together with it;
- **d.** the misses alone now, fouls later (or the other way round);
- **e.** something better you find.

You may play mends on **104 to 127** only, at most 36 seasons in all; they are arithmetic checks, not fits. **329 to 352 may be read again as spent seasons, never fitted on. 353 to 376 stay unplayed.**

Then say **which lines are too near their limits** for a fair chance, and whether any limit is narrower than its noise. Don't widen the strikeouts' floor.

## 4. What everyone missed
Including me. Low sliders, the high edge (4 to 7 points off still), changeups' run value going the wrong way (0.16 to 0.32, MLB 0.11), hit batters.

**Report:** the answer first, one recommended second try with its numbers to start from, the case against it, your defaults, what isn't verified. Plain, short words.
