# 7b2u7: plan, written before any season of a new arm is played (Dec 29, 2026)
**Read first (`stealMargin`, `steal`, `stealOdds`, whole).** `stealMargin` adds up the ball's time (delivery, flight, catcher's exchange and throw, or the cover if later, and the tag) less the runner's (his start, his run from his lead to 90 ft, and `adapt` of his time against an average runner's) and adds `level`. `steal` draws the pitch's jump and one normal spread after the catch. `stealOdds` is the same margin on an average pitch, with the catcher's arm as seen and the known part of the jump, as a chance.
**Built (`patch669.py`, on 668's; both off by default):**
- `STEAL.path` (90 as today; 87.75 on): both bases. The stealing runner's race alone; where he stands when a ball is hit stays on the 90 ft line, as every other runner's.
- `STEAL.adaptAt` (null as today): that share of the battery's answer falls before release, the rest after the catch. My readings: *before* means a quicker delivery, so he has run that much less at release and at the catch (and a slow runner more). **The race's sum is the same seconds wherever they fall, so this lever changes no steal's result.** It moves three things: his gain, his distance at the catch, and (new; today ignores the answer) his start when the bat meets the ball.
**Fitted, on 675 to 678 only, on the brief's rows and no others** (`fit669.py`; every aim is moved by the emulator's miss on the arm last played):
| Lever | Row (MLB) |
|---|---|
| `after`, second | catcher's tenth, distance and speed held, catcher-seasons of 15 tries or more: 10.7 (1.2) |
| `level`, second | caught 21.7, every kind of try |
| `run`, `try.sd` | tries' gain 10.90; its spread 3.77 |
| `try.seen` | distance at the catch on the catcher's time, +.52 ft a tenth (.14) |
| `adaptAt` | slow less fast gain, 1.6 ft (Savant's table with 2026 reads 1.8; the brief's 1.6 is fitted) |
| tables, `green` | 659's cells (8.14; third 1.74), the slope of tries on speed |
| third: `level`, `after`, `run` | caught 19.1; its catcher's tenth, distance and speed held, 4 tries or more, 5.0 (1.4) (I get 4.9 (1.4) so); gain 15.65 |
The catcher's tenth and the outs are read off the played tries with the last coin taken out (each try's own chance, its margin over `after`): the same thing with less luck. Part 3's rows are printed as played, coin in.
At most six rounds. I stop when each fitted row is within one of its errors, or when a round moves nothing past the seeds' own noise. A lever at its bound is a miss, said so. `feet` .435, `habit` .62, `adapt` .8 and the CPU's own rule stay.
**Told, mine:** (1) `after` .19 to .24 s (3 in 4). (2) `seen` .6 to .95 (3 in 5). (3) Distance at the catch 55.2 to 56.2 (4 in 5); `level` +.08 to +.20 s (3 in 4). (4) **Against the architect's fourth: the fast third's outs do NOT come within two errors through `adaptAt`, for it moves no result (3 in 4).** What moves them is `after` and `seen`. (5) Runners' spread in men caught 3 to 5.5 (3 in 5). (6) A foot at the catch 3 to 5 (7 in 10); the foot at release, read only, -6 to -8 (7 in 10). (7) Third's `after` .45 to .65 (3 in 5). (8) Runs a game within .03 of `who` (4 in 5).
**Changed after rows were seen:** nothing in what is fitted or on which row. Two rounds of six were played (b1, b2); I stopped by the rule above, with every row of the table within one error and the cells within 1.8. After b2 was read I worked out one thing nobody fits: outs by thirds of speed at a smaller `adapt` (`out/adapt.txt`).
