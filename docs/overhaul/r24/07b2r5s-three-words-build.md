# Step 7b2r5s: the runner on first's three words (a small build; lever off by default)

**For:** the builder session, branch `claude/r24-07b2r5s` from the work branch. **Report:** `state.md` section 626. **Based on:** docs version 573; 613, 613a, 620, 620a, 622, 622a.

## What
Build the **added part** of `tools/lib/audit/r24-07b2r5b/sheet.md` (its last section, "Added part, 7b2r5q") exactly: three optional words in `BALL.clock.hits`, `jump`, `quick`, `tight`, in `ball.js`, `hit` only. `tools/lib/audit/r24-07b2r5q/build97.py` holds every old and new line. A word absent is 0 and does not stop the game (unlike the eight, which stay required). `tune.js`: the comment only; `clock` stays null. A row in `ARCHITECTURE.md`. Unit tests for the three (the sheet's asks and starts for an average runner; absent = as before; not the runner on second; not in `groundBall`).

## Proofs to show
- Lever off `7aa3cff8`, all checks passed; `h8` `51818263`; `hb10` `929c1c8b`, seed 8 `b57b9d66` (words absent: unchanged); **`r24-07b2r5q/arms/hb15.json` `e53d1a7f`, seed 8 `6e11bc86`;** `g8` `eb4c1a9b`; `a8` `0798a1eb`.
- Seasons 591 to 594 with `hb15`, file for file against `r24-07b2r5q/out/hashes.txt`.
- **A count in a played game (592a):** with `hb15`, how often each word acted and on which plays (`jump`: only the runner on first, under two out, a ball that clearly drops; `quick` and `tight`: only with two out, `tight` only at third from first); with `hb10`: never.
- `node tools/test.js --jobs=4`, `node tools/e2e/boot-check.js`.

## Must not
Move a number; add a word for the ground; give these to the runner on second; play seeds 585 to 590 or any verdict; touch `docs/plan.md`; merge; open a pull request.

## Report (section 626)
The diff in words, the proofs, the count, your own decisions, what isn't verified. Message the architect in six lines or fewer.
