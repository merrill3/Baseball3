# Step 7b2r5h: the sheet for the runner's clock's second try (paper; nothing in `js/`)

**For:** the runner session (`claude/r24-07b2r4`). **Report:** `state.md` section 589 (two hashes). **Based on:** docs version 541; 575a, 577a, 580a, 585a, 587, 587a. **No more measuring papers on the caught fly after this** (585a).

## What is ruled (587a): build the sheet to it
No coming-in term; `home` flat; `tau` untouched. Luck after the catch goes into the throw home, unseen by the runner. Something the runner sees goes in only at the size left once our reader's own error is out. `home` and the asking are sized together with those in one fit on 2024-25. Gates A1 to A7 as written in `tools/lib/audit/r24-07b2r5/gates.md`, no width moved. Seeds 555 to 560.

## The sheet (in `tools/lib/audit/r24-07b2r5h/sheet.md`), in this order
1. **The reader's control, first.** Take our own seasons' caught flies with a man on third (the six you hold) and read them **twice**: with the game's true clock, and as you read MLB's (the usual spot for the fielder, his season arm, the chart's point, the runner's season speed). The spread of the difference is the reader's own error. Then: MLB's "seen" .34 less that error (in squares) is what is real. *Say plainly how 577's "ours .00, .24" was read: with the truth or with the reader.* Errors; by field.
2. **The fit, once:** unseen luck, what is left of seen, `home`, the asking, together on 2024-25; 2026 read. The trade between them shown as a table (three sizes of unseen), so nobody mends one alone later.
3. **What changes in `js/`,** function by function (read each whole first): where the unseen draw enters the throw home (`tagTimes`, the clock's throw) and what the runner's asking sees of it (nothing); where a seen draw would enter, if any is left; the lever's new fields with `null` or today's value as default so `a5` still gives `76e46f2a`; the new arm file. Seeds: which random stream each draw takes from, so nothing else in a game moves when the lever is off (`7aa3cff8`).
4. **Proofs the builder must show:** lever off `7aa3cff8`; `a5` unchanged `76e46f2a`; the built game's own parts run on MLB's flies give MLB's tries within 2 of 100 in every row of A1 and A2 **before a season is played**; unit tests, listed.
5. **The gates and the reads:** A1 to A7; beside them where the outs come as one line (`edge.py`) with its chance, tries and outs by the runner's speed, tries across (60 to 90 degrees), outs of tries by field. **Your told number for each, with its error from four scratch seasons (seeds 104 to 107). If a gated row sits within its own error of its gate, say so at the top: the build isn't dispatched until it doesn't (575a).**
6. **What stays wrong and is named:** feet run in; speed's worth (.07 to .10 against the splits' .11); whatever of the width is left.

## Rules
- Nothing fitted to the rows that judge it; fit 2024-25, read 2026; say what you had seen before each choice. A size that can't be measured doesn't go in.
- Nothing in `js/` (a scratch copy for the four seasons is fine, as in 570); checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. Your context is long: stop at a pushed commit if it nears its limit and say where you are.

## Report (section 589)
The control's answer first; the fit; the told numbers and any row near its gate; what the builder must not do. Message the architect in eight lines or fewer.
