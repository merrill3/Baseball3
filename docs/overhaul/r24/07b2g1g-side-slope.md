# Step 7b2g1g: the bat by the pitch's side, and by bat speed, inside each pair (paper; nothing in `js/`). The bat-papers session, branch `claude/r24-07b2g1b`

**One goal:** 562 part 2 found two pairs of faults that cancel inside the door's gates: by the pitch's side (ours turn too far to pull on inside sinkers from their own hand and too far the other way outside; right against right -7.5 to +4.4 at the 10th, left against left to +9.5) and by bat speed (MLB's slow swings are the deep ones; ours aren't tied that way). A door that opens by cancelling isn't open. **Measure both in every kind and pair, find what in the engine's form makes each, and check the door once more with gates that can't cancel.** Report in `state.md` **564**. Opus, medium.

**Read only:** `state.md` 558a, 562 (parts 1, 2, 4, 5) and 562a; your own tools in `r24-07b2g1e/` and `r24-07b2g1f/`.

**Tell first** (sizes, before measuring).

**Do**
1. **The side, in all six kinds and four pairs** (MLB beside the bench's m4 without the share of a hand): the place met and the direction, 10 50 90, in the five steps of side 562 used, and the height in three. **Is it fastballs only? Own hand only? The same slope everywhere?** Give the slope (degrees and inches a foot of side) for MLB and ours, with errors **by redrawing people** (562 part 4), and 2026 apart.
2. **Where the slope comes from in the engine's form:** which term carries the pitch's side into the place met and the direction (the reach, the pull's lean, `SWING.steer`'s `inside`, the rise). One at a time; say which one number would set MLB's slope and what it moves elsewhere (misses, fouls, exit speed, fair balls to pull, middle, other way).
3. **Bat speed inside a hitter:** MLB's tie of a swing's speed (against his usual) with the place met and the direction, by kind and count, beside ours. *Survivors: a slow swing that is met at all is a selected swing; say how you guard it (562 held it as a result, not a cause).* The left-handed hitter's slower swing against left-handers (558: .44 mph at the same depth) and the 1.5 mph too much exit speed left against left on every kind (562 part 5): is that one thing?
4. **The hand's usual** (562 part 1): put the fastball against that hand's usual into the bench. **Read our own league first:** do our left-handers throw 1.5 mph slower, as MLB's do (`node` on a generated league; say the number)? If they don't, say what the mend would do in the game.
5. **One point, written and pushed before scoring** (m6: form A, sideways past the fastball, the hand's usual, the side's slope mended if step 2 names one number; no share of a hand; no pitcher's own place, 562a). **The door once more: the 63 pair gates and the old 72 as they stand, and beside them the same gates cut by side in three (inside, middle, outside), told as a count with luck by people.** No second point.
6. **Faults that cancel:** list every pair you see inside a gate, mended or not.

**Then say:** open (every gate, or all but cells you name with their size and how sure) or shut and why; what the bat's last try would and would not mend, in a list the build can be held to.

**Rules:** percentiles beside every middle; measured or guess on every claim; no gate loosened or changed (new cuts are told beside, not put in place of); 2026 apart; MLB's files stay outside the repository; nothing in `js/` (checksum `7aa3cff8`). Tools under `tools/lib/audit/r24-07b2g1g/`. Leave `docs/plan.md` and the map to the architect; merge nothing to the work branch; no pull request. Message the architect in ten lines or fewer when done.
