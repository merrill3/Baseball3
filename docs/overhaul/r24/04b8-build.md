# R2.4 step 4b8: the build (the brief)

*Dec 24, 2026; the architect. The fourth trial passed on fresh seasons (`state.md` 487), its reader says build it as it is (488), ruled in 488a. Branch `claude/r24-04b8-build`, report `state.md` **489**.*

**The question:** does the trial's point, built into `js/`, do on 24 fresh seasons what it did on copies?

## What is built: exactly the trial, nothing refitted
1. The mechanism (`trial2/trial.patch`, `trial2/diagnostic.patch`) and every number of `trial4/point.json`, written into `js/core/` as plain values with comments in the house style (what it is, MLB's number, the step). No loader, no JSON. `trial4/mkpoint4.py` shows how the copy was made.
2. **The three test mends** in `trial4/tests.patch`. Add small tests: a type's lean, take and two-strike number move only that type's swings; the shares for no and one strike at 1 change nothing.
3. **Proof that it is the trial's engine:** `gametest.js 1000 7` gives checksum `2f46565d`, and seasons 305 and 306 give the trial's stored values, the engine stamp aside. Look at anything that differs before the judge.
4. **Texts:** `DESIGN.md` and `ARCHITECTURE.md` where they describe swings, chases, misses by count or cutters' aim. In the game (Library, How to play) correct any sentence that is now wrong, and list them. Game text never calls a player "he", "him", "his" or "a man". Leave `docs/plan.md` and the map to the architect.

## The rule
`trial4/rule.json`'s 252 judged lines as they stand, copied to the build's own folder, on **seeds 281 to 304, 24 seasons a side, read once.** Guards, set here before the judge:
- **Ladders:** seed 58; every row equal to the rehearsal's (`trial4/out/guards`); 0 values outside beyond the 24 of 482c and the 17 of 487.
- **Time:** at most +5 %, 16 rounds, fastest against fastest, nothing else running.
- **All tests; `gametest.js 1000 7`; the old save; the page check at both sizes; the season test on seeds 1 to 3 (its 90 s cap one at a time); worth.**

Commit the rule, the build and its tests **before** the first judge season. Judge seasons at most four at a time; the time guard alone.

**If anything misses:** `js/` and tests go back to the head; report what missed and by how much; refit nothing; spend no other seed.

## Printed, not judged
Swings and run values by type; misses by strikes; strikeouts looking and swinging; cutters' zone % by count; the drift line (`docs/overhaul/r24/drift.md`, add this merge).
