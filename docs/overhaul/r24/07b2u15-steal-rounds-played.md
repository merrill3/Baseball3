# Step 7b2u15: the steal, round 2 played, and round 3 for the hand (a candidate on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `docs/overhaul/r24/07b2u14-steal-round-two.md` (its lever table, read list and rules hold except as changed below); `state.md` 676a, 678 and 678a; `tools/lib/audit/r24-07b2u14/HANDOFF.md` and `plan.md`. Report as `state.md` section **680**. Nothing in `js/` or `tools/tests`. **Judged seeds 683 to 686 are NOT played.** Build seeds 675 to 682 only.

## Round 2 (play it first; `fit678.py` is written and has never been run)
As brief 7b2u14, with one change: **the hand's aim (feet to go at the catch by hand) is not fitted.** `CPU.steal.when.hand` is fitted on tries against left-handers over right-handers (.78) alone. Feet to go by hand, feet at release by hand and caught by hand are **read**.
- `STEAL.feet` stays at .435. Savant's chances set the level of tries. No new lever in round 2.
- The architect's six told lines in brief 7b2u14 are scored on this round (line 5, on left-handers, is expected to miss now; score it anyway).

## Round 3 (only one of these two; say which in `plan.md` before it is fitted)
**A. If round 2 leaves no judged row past three errors: the hand.** One new number in the patch (old checksums back with it off): a cost in seconds off a left-hander **inside what the runner judges before going**, so fewer go and those who go start better. Pinned by: **feet off the base at release on ordinary tries, left less right, +.27 (.06)** (MLB 22.53 and 22.26). `when.hand` refitted with it on .78. Nothing else moves from round 2. Not fitted on caught by hand, feet to go by hand, or gain on tries by hand: they are read.
- Not built here: left-handers' slower pitch (MLB 1.4 mph, .16 ft of running; R2.5's).
**B. If round 2 leaves judged rows past three errors:** round 3 mends those; say what changes and why; the hand waits.

## Told beforehand for round 3A (the architect)
7. **Feet at release, left less right, lands +.15 to +.40:** 3 in 5. *If the number can't reach +.15 without tries falling under .70, the start isn't selection alone.*
8. **Caught off left-handers falls by 1 to 2 of 100 and stays past two errors:** 3 in 5.
9. **Gain on tries off left-handers within two errors of 10.89:** 3 in 5.

## Rules
Own branch `claude/r24-07b2u15` only; never `main`; no pull request. Everything in brief 7b2u14's rules holds. **Check your context before each round; if round 3 would pass 150,000 tokens, stop after round 2 and hand off.** Commit and push after each round.
