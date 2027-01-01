# Step 7b2f50: the ground ball's judged play (the infield's fourth try; seeds 687 to 690, played ONCE; report 722)
**The judged arm: `t16f` (`d367397a`), on the copy made by `tools/lib/audit/r24-07b2f49/copy49.sh` after the chain its HANDOFF names; arm file `tools/lib/audit/r24-07b2f49/arms/t16f.json`. The rule is `state.md` 720b; it was written before any of these seeds was played.**

**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 717 (parts 2 and 3) and 717a, 718a, 705b, 720a, 720b; `tools/lib/audit/r24-07b2f48/HANDOFF.md` and its readers (`proof48.py`, `read48.py`, `sim48.py`, `near48.py`, `play48.sh`). Your branch: `claude/r24-07b2f50`. Nothing in `js/` or `tools/tests`. **You fit nothing and build nothing: you play and read.**

## The rule (set in 717a before any seed; not to be changed by you)
1. **Rows:** the 75 rows of `tools/lib/audit/r24-07b2f48/out/rows.txt`, in their groups A to F, read by the same readers, MLB's side unchanged (2024 to 2026; a row's error is the larger of sampling and the spread between years, joined with ours).
2. **Read, not judged** (each IS a named known miss; it is printed beside the rest and counts in nothing):
   - D "double plays, the four, under 75" (the soft double play near second; 714a, 719a)
   - D "first: feed, one out" (first base's feed from past 22 ft; 709a)
   - F "throw, second" and F "throw, third" (718a)
3. **Pass:** in each group no more than k rows past two errors, and no judged row anywhere past four. **k: A 3, B 2, C 3, E 2 as 717a. For D and F, which lose rows:** before any seed is played, run `sim48.py` on the spent seasons with those rows taken out and take the pair (k of D at most 3, k of F at most 2) with the lowest sum for which a right model passes the whole rule at least 90 times in 100 by BOTH ways of counting; on a tie the pair that passes more often. Write the pair and both shares into `plan.md` and push it before you play.
4. **Nearer MLB (for the owner's 705b):** for each group, the mean of squared errors off over its judged rows, for today's game and for the judged arm, both on seeds 687 to 690. The spread: play a null copy of each (`"BALL.nil": true`) on the same seeds, and take 717's method (the 35 splits of eight seasons into four and four); use the larger of today's and the arm's, and not less than 717's table gives for that group. **Nearer in a group: the arm's number is lower than today's by more than two spreads.**
5. **The three outcomes, and you say which:** (i) **PASS.** (ii) **MISS, NEARER IN ALL SIX.** (iii) **MISS, and in some group worse than today's game or inside two spreads:** name the group. You rule nothing further: the architect applies 705b.

6. **Squares:** `lib24.py` put our places half a square off MLB's 15 ft squares (720). Say in `plan.md`, before you play, whether any of the 75 rows reads a place on those squares; if one does, use 720's mended squares (`tools/lib/audit/r24-07b2f52/lib52.py`) on both sides and say so.

## What is played
Seeds 687 to 690, once each, four arms: levers off (`7aa3cff8` on seed 7 first), its null copy, the judged arm (its checksum first), its null copy. If a season fails or a reader breaks, mend the READER and read again; **a season is never played twice for a different answer, and no lever is touched.**

## Read only, after the verdict is written and pushed (nothing here can change it)
- The rows past two errors, each with today's number beside it; the rows further from MLB than today's game.
- **The whole spread, not the averages:** hits by the ball's speed and launch at the 10th, 25th, 50th, 75th and 90th of the fielder's pick-up feet; double plays by the ball's feet from second (719's five bands), second and short apart; each man's errors by kind.
- The known misses that are not among the 75: who has the chop under -35 degrees by speed, the pitcher's slow level balls, the pick-up feet's 90th (712a); double plays with caught balls counted in (715a); errors on hits and "other" (707); the pitcher's throws from 45 ft up (718a).
- Guards, never tuned to: runs a team a game beside its null; double plays a game; infield hits on the fair ruler; errors a game.
- What cancels: name every pair where two misses of opposite sign make a total look right.

## Told beforehand (the architect; scored in the ruling)
1. **The verdict is (ii): a miss, nearer in all six:** 3 in 5. 2. **Group A has more than 3 rows past two:** 7 in 10. 3. **Group B has more than 2:** 1 in 2. 4. **C, D and E each pass their k:** 1 in 2 (they were pinned on spent seasons; this is their first honest test). 5. **No judged row past four in C, D or E:** 3 in 5.

## Rules
Own branch only; never `main`; no pull request. Counts only from MLB's side: no play text, no names, no raw rows printed or saved. `plan.md` first (the k pair, both shares, the checksums, your own told lines), pushed before any of 687 to 690 is played. Every reader prints its balls in play a game beside MLB's first. Long jobs in the background. Commit and push after the verdict and again after the read-only part. Write every table under `out/` and print only totals and the rows past two. Stop at 70,000 tokens by your own estimate; start the report at 55,000; the verdict comes before everything read-only.
