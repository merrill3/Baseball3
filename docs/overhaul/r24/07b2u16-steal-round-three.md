# Step 7b2u16: the steal, round 3, two arms (a candidate on a scratch copy; no verdict)
**Read first, and only these:** `CLAUDE.md`; this brief; `state.md` 680 and 680a; `tools/lib/audit/r24-07b2u15/HANDOFF.md`, `plan.md` and `out/reach-e2.txt`; `docs/overhaul/r24/07b2u14-steal-round-two.md` for the read list and the rules. Report as `state.md` section **682**. Nothing in `js/` or `tools/tests`. **Judged seeds 683 to 686 are NOT played.** Build seeds 675 to 682 only. **One round, two arms. This is the last round.**

## Arm `e3` (from `e2`): every lever that moves, each with its one measure
| Lever | | Pinned by |
|---|---|---|
| `CPU.steal.habit` | free | **its own row, habit .67 (.04)**. That row is then fitted, not judged; say so in the read |
| `steal.green` | free | the curve of tries by runner, 25th to 90th (not "never") |
| `STEAL.level` (second, third) | free | tries of 1,000 Savant chances by the five speed bands; third's total |
| `CPU.steal.when.hand` | free | tries against left-handers over right-handers, .78 |
| `STEAL.hold.sd` | free | **pitchers' lasting spread in gain allowed, .94 ft, on a played reading.** First find why the emulator read .97 where `e2`'s seasons read .58, and mend the emulator or say it can't be mended. If it can't, hold `hold.sd` at `e2`'s and say so; don't fit it on a reading the seasons don't give |
| everything else (`STEAL.feet` .435, `try.sd`, `seen`, `after`, `run`, `adapt`, `adaptAt`, the handed start) | **held at `e2`'s** | |
- "Runners who never try" is read, not an aim.

## Arm `e3h` = `e3` plus the hand
One new number in the patch (old checksums back with it off): a cost in seconds off a left-hander **inside what the runner judges before going**. Pinned by feet off the base at release on ordinary tries, left less right, **+.27 (.06)**. `when.hand` refitted on .78 with it. Nothing else differs from `e3`. (On paper it is about .03 s: a check, not an input.)
- Not built: left-handers' slower pitch (R2.5's).

## Play and read
Both arms on 675 to 682 (in the background, together if the machine allows). The read of brief 7b2u14 for each arm, `e2` beside them, and **`e3h` less `e3` row by row** for the 22 rows, the by-hand table and the guards. Mark each judged row fitted or unfitted.
**Which arm goes on (ruled beforehand, 680a):** `e3h`, if no unfitted judged row is more than one error worse than in `e3` and the by-hand rows (feet to go, feet at release, gain on tries, caught) are nearer MLB; otherwise `e3`. You report the rows; the architect rules.

## Told beforehand (the architect; each with what would overturn it)
1. **`habit` lands .72 to .80; "never tries" reads 8 to 9.5 of 100:** 4 in 5; 7 in 10.
2. **`e3`: no unfitted judged row past three errors:** 3 in 5. **At most three past two:** 1 in 2.
3. **The lead's share rises from 4.0 but stays under 10:** 3 in 5. *If it stays under 5, the lead's weight (.435) reads too small in play and that row needs a look before any verdict.*
4. **`hold.sd` ends over .10 and the spread in gain reads .80 to 1.08:** 1 in 2. **A pitcher's lasting foot and pitchers' spread in tries against stay within two errors:** 3 in 5.
5. **`e3h`: feet at release left less right +.20 to +.34 (7 in 10); feet to go -.25 to -.45 (3 in 5); gain on tries off left-handers within two errors (7 in 10); caught off left-handers 18.5 to 20.0 (3 in 5).**
6. **`e3h` less `e3`: no row but the by-hand ones moves by more than one error:** 7 in 10.

## Rules
Own branch `claude/r24-07b2u16` only; never `main`; no pull request. Counts only: no MLB play text, no names, no raw rows printed or saved. Long jobs in the background. `plan.md` first, with your own told lines and the table above as you will fit it. Stop at 150,000 tokens of context, counted generously; if both arms' reads won't fit, read `e3` fully and `e3h` by its difference only. Commit and push after the fit, after the play, after the read. Report: the measure first, rows, levers, what cancels, told and got, what was chosen after rows were seen, checksums (the nine old ones with the levers off; `e2` `d1552027`; the two new arms').
