# 7b2u15: plan, written before any new number is read (Dec 30, 2026)
**Seen before writing:** the brief, briefs 7b2u14, 676 to 678a, `e1-read.txt` (with `c4`'s rows), `fit-e1.txt`, `hand-c4.txt`, `lefty.txt`, the emulator's, the fit's and the patch's code. **Not seen:** any fit with `feet` held at .435 and the handed start on; any season of it.
Build seeds 675 to 682 only; 683 to 686 not played. At most two rounds (2 and 3), on 7b2u13's patched copy, from `c4`. Arms: `e2` (round 2), `e3` (round 3).
## Round 2: levers
| | Moves | Aim (MLB) |
|---|---|---|
| `STEAL.feet` | **no: .435** | read: the runners' spread at release, the lead's share |
| `STEAL.handed`, `handedFeet` | no: as round 1 | |
| `STEAL.lead`, `path`; `when.outs`, `score` for second; `when.score3`, `score`, `hand` for third | no: `c4`'s | |
| `STEAL.try.sd` | yes | ordinary tries at release: sd 2.45, the seven percentiles; six feet or more behind 2.99 |
| `STEAL.try.seen` | yes | the tenth 10.9, gain 10.89 |
| `STEAL.level`, second | yes | tries of 1,000 Savant chances by band, unscaled; caught 21.4 |
| `CPU.steal.habit`, `green` | yes | tries by runner, 25 to 90 unscaled, and never 13.6 |
| `after`, `run`, `adapt`, `adaptAt` | yes | slow less fast gain 1.6 and outs 5.4, distance on the catcher's time .52; third's three (out 19.1, tenth 5.0, gain 15.65) |
| `hold.sd` | yes | pitchers' lasting spread: gain .94, feet at release 1.12 |
| `CPU.steal.when.hand`, second, right and left | yes | **tries left over right .78 only.** The two together also carry the level of tries |
| `when.outs` for third | one factor | third's total of goes kept as `c4`'s |
**Taken out of `fit678.py`:** the hand's aim (`dhand`), its scale and its value. Nothing else in its aims, scales or bounds changes.
**Read, not fitted:** feet to go, feet at release and men caught by hand; the three foot rows; the six bins; the mean distance; `share`; gain by hand; feet to go's 90th less 10th.
## Round 3
A (the hand, one new number) if no judged row is past three errors in `e2`; B (a mend of those rows) if any is. Which, and how, is written below this line before it is fitted. Not started if it would take me past 150,000 tokens.
## Told, mine
1. `try.sd` .09 to .13; ordinary sd at release 2.4 to 2.7 (3 in 5).
2. The foot between tries 3.3 to 3.9; runaways (10 ft ahead) out 4.4 to 4.9 (3 in 5).
3. Mean distance at the catch 55.3 to 55.8: short of MLB's, inside three errors (3 in 5).
4. The share row 3 to 20 (7 in 10). 5. Never try 8 to 11 of 100, too few (3 in 5).
6. Bins at -4, -2, 0 all high, at least one past two errors (3 in 5).
7. Caught off left-handers 21.5 to 24, past two errors (7 in 10); feet to go left less right between -.35 and 0 (4 in 5).
8. Judged rows: none past three (1 in 2), two to four past two (1 in 2).
9. Tries by plate appearance fall to 7.1 to 7.6 of 100 (3 in 5). 10. Runs within .03 of `who` (4 in 5).
## After round 2's rows (`out/e2-read.txt`): round 3 is **B**, and I don't play it (context)
One judged row is past three errors: **habit, .82 (.02) for MLB's .67 (.04)**. The hand waits. The cause, as I read it: `CPU.steal.habit` has a measure of its own (that row), and the fit moved it .62 to .89 to chase "never tries" (13.6 of 100). The same fault as `feet` in `e1`; the brief's table pinned it by the curve and "never", not by its row.
**B, proposed:** from `e2`, `habit` pinned by the habit row at .67; "never" out of the aims, read only; `green` and `when.hand` (right, left) refitted on the bands, the curve 25 to 90 and .78. Every other number stays `e2`'s.
**Before handing off, no season played (`reach680.py`, emulator on `e2`'s own chances):** does the lever reach .67, and at what cost to "never"? And for A's sake, a look at reach only: does a cost in seconds off left-handers in the judged chance reach +.27 ft at release?
Told: habit row .67 at a lever of .66 to .76 (3 in 5); never falls to 8 to 9.5 (3 in 5). The hand's cost reaches +.27 at .02 to .06 s (1 in 2).
