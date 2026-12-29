# Step 7b2q9: the man on second on a grounder, the last candidate, played once (a scratch copy; nothing in `js/`)

**For:** a fresh session, on a new branch `claude/r24-07b2q9` from the work branch. **Report:** `state.md` section 646 (two hashes). **Based on:** docs version 598; 642, 642a, 643, 643a, 644b; `tools/lib/audit/r24-07b2q8/HANDOFF.md` (its last part, "If the last candidate is to be played", is this step's recipe); `docs/overhaul/r24/07b2q8-third-candidate.md` part 3 (the gates).

## The owner's words (Dec 29, 2026; 644b)
- **A runner may have a daring of their own, a hidden trait named Daring** (owner's choice; DESIGN.md section 10, "Running"). So `second3`, the arm with the runner's own habit, is the judged arm.
- **The failed throw to third is read, not gated** (the owner's "Yup" to the architect's question, as the architect read it; MLB's 7.2 a league-season is a scorer's count and a floor, the true value 7 to 17, 643). It is printed with its error and recorded as a known small miss.

## Read first
`CLAUDE.md`; `state.md` 643 and 643a, then 642 and 642a; the two hand-offs (`r24-07b2q8/HANDOFF.md`, then `r24-07b2q7/HANDOFF.md` steps 1, 2 and 4 for the rebuild: about 35 minutes from nothing). The working arm is `tools/lib/audit/r24-07b2w/arms/hbfw.json` (`gametest 1000 7`: `8044a012`); arms run with `LEVERS="$(cat ARM.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js` (without `B3_TWEAK` the levers are silently ignored).

## Tell first (pushed before the build seeds are read, and again before the judged seeds are opened).
The hand-off's own paper figures stand as the first telling (`second3` own outs 57 to 59, failed throw 14.4; `second3s` 54 to 55, 14.1 to 14.4). Add yours for every gate.

## Parts
1. **Rebuild, and prove it:** the four `gametest` proofs; `second2` (`2e192668`) and `second2s` (`a117a4ae`) again on the scratch copy with the new keys absent.
2. **The lever, on the scratch copy only,** as the hand-off's step 1 says: the clock at short alone, at MLB's -1.15 a second on the log-odds, the habit's level moved by the hand-off's nine sizes so short's share by direction stays. Nothing else moves. **Prove each arm differs from `second2` and from each other on a season before reading it.**
3. **Build seeds 651 to 654:** the patch does what it says (short's slope by the clock from the log; his share by direction held; nothing else moved against `second2` beyond luck). **No size is changed after these are read.** If the patch is wrong, mend the patch, say so, and play them again; the sizes stay the hand-off's.
4. **Judged once, seeds 655 to 658** (hashes of the four seasons of each arm pushed first, the first 16 letters of `sha256sum`). `second3` judged; `second3s` and `hbfw` beside it. **The gates are the q8 brief's part 3, word for word, with one change: the failed-throw row is read, not gated.** With them, printed: short's slope by the clock (two errors of -1.15, error .16); the runners' going rates at the 10th, 50th and 90th percentile beside MLB's 50, 73, 89 and beside chance alone; by who has it, every cell with its error (the pitcher's and third baseman's cells cancel in "in front" today: name any pair that still does); wild pitches and passed balls a team-game beside .343; runs and homers as checks only.
5. **What Daring adds:** `second3` less `second3s`, row by row, with errors. Which rows need it.
6. **If every gate but the read row is reached: the sheet** (`tools/lib/audit/r24-07b2q9/sheet.md`): the patch as the builder would apply it to `js/` (new keys under one lever, off by default; with the keys absent the game is `hbfw`'s); the checksums of `gametest 1000 7` and `8` with the lever off and on, on your scratch copy; how the runner's Daring is drawn and stored (one draw a player; say where it would live on the player, and that nothing shows it); the known miss named (the failed throw, with ours and MLB's floor and ceiling); what it leaves out (rundowns; third base empty when the third baseman has the ball; the man on third).
   **If a gate misses:** which, by how much, whether it is inside luck (the arm against its own chances, `diag643.py`), and stop. There is no further candidate without the owner.

## What could cancel
More looking at short against less going there; the clock against the habit's level; short's two halves; the pitcher's cell against the third baseman's; a failed throw scored a hit against one scored a choice.

## Rules
A scratch copy only; `js/` and `tools/tests` untouched; commit and push often, each commit ending with the two closing lines your environment gives; no model names in files; no MLB play text with names in any committed file; downloaded data stays outside the repository; fetch only what is openly published and don't work round a refusal. Seeds: 643 to 650 counted only; 651 to 654 built on; 655 to 658 read once, **never twice**; never 585 to 590 or 627 to 630. Nothing to `main`, no pull request, `docs/plan.md` untouched. If your context reaches 250,000 tokens before the judged seeds are read, stop, write `tools/lib/audit/r24-07b2q9/HANDOFF.md`, and say so.

## Report (section 646)
The answer first: does the last candidate reach every gate, and what the read row came to. Then told and got; the gates' table; what Daring adds; the sheet or the miss; decisions (Claude's defaults); what isn't verified. Message the architect (session_01TDepaaN9sM23LKyEYRNoph) in eight lines or fewer.
