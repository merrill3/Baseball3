# 7b2u14: plan, written before any new number is read (Dec 30, 2026)
**Seen before writing:** the brief, 676, 676a, `e1-read.txt` (with `c4`'s rows), `lefty.txt`, the emulator's and the patch's code. **Not seen:** any row by hand on ordinary tries in ours, any fit with `feet` held.
Seeds 675 to 682 only; 683 to 686 not played. At most two rounds, from `c4`, on 7b2u13's patched copy.
## Levers
| | Moves | Aim (MLB) |
|---|---|---|
| `STEAL.handed`, `handedFeet` | no: MLB's rate over .602, MLB's feet | |
| `STEAL.feet` | **no: .435** | read only: the runners' lasting spread at release |
| `STEAL.try.sd` | yes | ordinary tries at release (under 6 ft past MLB's mean, both sides): sd 2.45 and the seven percentiles; six feet or more behind 2.99 |
| `STEAL.try.seen` | yes | the tenth 10.9, gain 10.89 |
| `STEAL.level`, second | yes | tries of 1,000 Savant chances by band, **unscaled**; caught 21.4 |
| `CPU.steal.habit`, `green` | yes | tries by runner, 25 to 90 (unscaled) and never 13.6 |
| `after`, `run`, `adapt`, `adaptAt` | yes | as `c4`: slow less fast gain 1.6 and outs 5.4, distance on the catcher's time .52; third base's three |
| `hold.sd` | yes | pitchers' lasting spread: gain .94, feet at release 1.12 |
| `CPU.steal.when.hand`, second, right and left | yes: **the hand's only lever in the patch** | feet to go by hand on ordinary tries (left less right -.59 (.08)); tries left over right .78. Its two numbers together also carry the level of tries |
| `when.outs`, `score`, `score3`, `hand` for third; `STEAL.lead`, `path` | **no: `c4`'s.** The brief doesn't list them (e1's fit remade them) | |
The 90th less 10th of feet to go, an aim in round 1, is now only read. Judges, not aims: as the brief says.
## Order
1. Proof with the levers off. 2. **The hand, on `c4`'s own seasons and the emulator, before any season:** what ours reads left less right, and how far any lever moves it. The code already says `when.hand` multiplies how often he goes and touches nothing else, so I expect it can't reach the aim; then the brief's rule holds: no new lever, say which is missing. 3. Round 2, read, commit. 4. Round 3 only if rows are past three errors, its change written here first.
## Told, mine
1. Ordinary tries, left less right in ours, between -.35 and 0 ft; no listed lever moves it by more than .1 (4 in 5).
2. `try.sd` .10 to .13 (3 in 5). 3. The foot between tries 3.3 to 3.9, runaways out 4.4 to 4.9 (3 in 5).
4. Mean distance at the catch 55.3 to 55.8: still short of MLB's, inside three errors (3 in 5).
5. Never try 8 to 11 of 100, still too few (3 in 5). 6. Bins at -4, -2, 0: all high, one past two errors (1 in 2).
7. Caught off left-handers still past two errors, 21.5 to 24 (7 in 10). 8. Tries by plate appearance fall to 7.1 to 7.6 of 100 (3 in 5).
9. Judged rows: none past three, two to four past two (1 in 2). 10. Runs within .03 of `who` (4 in 5).
## After the hand check (`out/hand-c4.txt`), no season played
Ours -.10 (.08) for -.59; `when.hand` moves it 0.000, no other lever more than .08. The brief's rule holds: stopped before round 2, the missing lever named in `state.md` 678.
Correction to the table above: `fit678.py` keeps third's total of goes with one factor on `when.outs` for third, so that row is not wholly held.
