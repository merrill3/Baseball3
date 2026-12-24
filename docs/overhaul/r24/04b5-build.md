# R2.4 step 4b5: the build (the brief)

*Dec 24, 2026; the architect, session 3. Try 1. The trial passed on fresh seasons (`state.md` 482), its reader says build it as it is (482b), and the build's guards were rehearsed on a scratch copy (482c). The owner's OKs are in `04b5-join.md`.*

**The question:** does the trial's point, built into `js/`, do on 24 fresh seasons what it did on copies?

## What is built: exactly the trial, nothing refitted
1. `tools/lib/audit/r24-04b5/trial.patch`, and every number of `tools/lib/audit/r24-04b5/point.json` written into `js/core/tune.js` as plain values with comments in the house style (what it is, MLB's number, the step). No loader, no JSON.
2. **The two failing tests,** as `tools/lib/audit/r24-04b5/reader/tests.patch` and 482b part 4: the bridge sets this step's corner and count numbers to 0; put-aways measure the distance by type and keep 15 ± 2. Add small tests: the called zone shrinks with strikes and grows with balls; a corner is called and swung at less than an edge at the same distance.
3. **Proof that it is the trial's engine:** seasons 257 and 258 on the build give the trial's stored values, engine stamp aside. Look at anything that differs before the judge.
4. **Texts:** `DESIGN.md` (the two Session 18 choices, one zone in every count and the two-strike swings, are replaced by the owner's OK of Dec 24; what the umpire, the hitters and the aim do now), `ARCHITECTURE.md` where a number's home changes. In the game (Library, How to play) correct any sentence that is now wrong, and list them; new texts are the owner's. No "he", "him", "his" or "a man" in game text. Leave `docs/plan.md` and the map to the architect.

## The rule
`tools/lib/audit/r24-04b5/rule.json` as it stands, on **seeds 233 to 256, 24 seasons a side, read once,** with two guards changed here, before the judge:
- **Time:** `tools/lib/audit/r24-04b5/reader/time.js`: both sides as fresh copies in one folder, 16 rounds of 12 days, fastest against fastest, at most +5 %, nothing else running.
- **Ladders:** the 24 values in `tools/lib/audit/r24-04b5/architect/ladders-rehearsal.txt` are named moves. **Of all others, at most 1 % (12) outside.** Why, value by value, 482c.

Commit the rule's change, the build and its tests **before** the first judge season. Run the judge's seasons four at a time, the guards after them, the time guard alone.

**If anything misses:** `js/` and tests go back to the head; report what missed and by how much; refit nothing; spend no other seed.

## Printed, not judged
The by-pitch card; hit batters by side and by Command; chases by type at like places; strikeouts looking; the platoon edge with and without hit batters; the drift line (`docs/overhaul/r24/drift.md`, add this merge).

## Known and accepted
Chases by type get worse until 4b8. Hit batters go to the wrong side until 4b10. Four-seamers' approach angle reads too flat now that they land where MLB's do (step 7).
