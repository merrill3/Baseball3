# Step 7b2q3: the infield's choice on a grounder with a force (a build; lever off by default)

**For:** the builder session, branch `claude/r24-07b2q3` from the work branch. **Report:** `state.md` section 629. **Based on:** docs version 577; 623, 623a, 628, 628a.

## What
Build `BALL.two.pick` exactly as `tools/lib/audit/r24-07b2q2/sheet.md` has it (`build100.py` holds the old and the new lines): `ball.js`, `groundBall` only; `tune.js`: `pick: null` in `BALL.two` and its comment; a row in `ARCHITECTURE.md`; the sheet's unit tests. **The order of draws is part of the build** (one draw an option, in the options' order, taken even when home is already chosen; none at third; none for the other infielders at second). `pick: null`: the game as it is and no draw.

## A missing word (592a)
`pick` on with one of `home`, `late`, `homeSd`, `at` missing or not a number: an error that names it, and a test for each. `at` may hold `P` and `1B` only; a position left out of `at` asks `leadMargin`'s .12, as the sheet says (that is the rule, not a fall-back).

## Proofs to show
- Lever off `7aa3cff8`, all checks passed; `g8` `eb4c1a9b`; `h8` `51818263`; `hb10` `929c1c8b`; `hb15` `e53d1a7f`, seed 8 `6e11bc86` (no `pick`: unchanged); **`r24-07b2q2/arms/hbf.json` `d6d13505`, seed 8 `b2d7bfc8`.**
- Seasons 619 to 622 with `hbf`, file for file against `r24-07b2q2/out/hashes.txt` (`.run`, `.hit`).
- **A count in a played game:** where each part acted (third refused, home refused, second refused by the pitcher and by the first baseman), against the sheet's .115, .016, .026, .024 a team-game; throws home with .12 s or less to spare: none; with `hb15`: no draw and no act.
- `node tools/test.js --jobs=4`, `node tools/e2e/boot-check.js`.

## Must not
Move a number; let anyone but the man who carries it go to third; drop the floor at home; make the infield come in; play seeds 585 to 590 or any verdict; touch `docs/plan.md`; merge; open a pull request.

## Report (section 629)
The diff in words, the proofs, the count, your own decisions, what isn't verified. Message the architect in six lines or fewer.
