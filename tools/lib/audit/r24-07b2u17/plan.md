# 7b2u17: plan, written before any fit and before any season of `e4` or `e4h` (Dec 30, 2026)
**Seen before writing:** the brief; 682, 682a, 682b; 7b2u16's hand-off, plan, code, arms and `fit.txt`; the steal code whole. **Not seen:** any fit or row of `e4` or `e4h`.
Build seeds 675 to 682 only; 683 to 686 not played. **One round, two arms, the last: no refit after a row of either is read.**
## The levers, checked against the code (`ball.js` `stealMargin`, `steal`, `stealOdds`, `handedEarly`, line 354; `manager.js` `whenFactor`, `cpu.steal`)
| Lever | The one measure that pins it | Acts in |
|---|---|---|
| `STEAL.level` .149, .430 | none here: held at `e2`'s | **the race and what the runner judges** (last line of `stealMargin`, read by both `steal` and `stealOdds`) |
| `CPU.steal.when.hand` second, right | level of tries of 1,000 Savant chances, five bands | **how often only**: read in one place, `whenFactor`, which multiplies the chance to go after the judging is done. A handed start goes before it is read |
| the same, left | tries left over right, .78 | how often only |
| `CPU.steal.when.hand` third, both hands by one factor | third's total of goes kept at `e2`'s (tries by plate appearance `e2` 1.73, MLB 1.74) | how often only (the copy has one) |
| `CPU.steal.habit` .734 | held (its row stays fitted) | how often, by runner |
| `steal.green` .371 | held | how often, by speed |
| `STEAL.hold.sd`, `feet`, `run`, `adapt`, `adaptAt`, `after`, `try.sd` | held | the race and what is judged |
| `try.seen` | held | what is judged |
| `STEAL.handed`, `handedFeet` | held | how often, and the race of those tries |
| **`e4h`:** `STEAL.leftCost` | feet at release, ordinary tries, left less right, +.27 | **what the runner judges only** (`stealOdds`) |
| **`e4h`, new:** `STEAL.leftLead` .23 ft | a table's number, not a fit | **the race and what is judged** (`stealMargin`); also where a going runner is when the ball is hit (line 354) |
**No line of the brief's third column is wrong.** `when.hand` changes no try's own race; it can still move the average by which tries are in it (hands, outs).
**The new lever:** second only (its measure is runners on first). A handed start is set by its feet at release, so there the shorter lead changes the gain and not the release. Line 354 also covers a forced runner going on a full count with two out, who isn't a steal: he loses the same .23 ft (Claude's default; too small to matter).
## The fit
`e2`'s seasons in 680's emulator with `habit` .7344. `e4`: right on the bands, left on .78, third's factor on its total. `e4h`: `e4` with the lead, then the cost and left only, so that `e4h` less `e4` is the hand and nothing else.
**Aims:** shifted by the emulator's miss only where that is past the played row's own error (682's default). Against `e2`: none is. **For the cost the played arm that has it on is `e3h`: +.20 (.02) played for +.270 emulated, a miss of .07. So the paper's aim is +.34, for +.27 in play.** Decided here, before the fit.
## Rows fitted and unfitted
`e4`: habit and tries left over right fitted; the other 20 of the 22 unfitted. `e4h`: also **gain on tries, left** (a copied outcome): 19 unfitted. By hand in `e4h`: lead and release fitted; **feet to go, men caught off left-handers, caught left less right judge**. For rule (b), "unfitted" means unfitted in `e4h`.
The own error of a difference: both arms' errors together, as in 682's table.
## Told, mine
1. `when.hand` right .66 to .74 (7 in 10); third's factor 1.08 to 1.18 (3 in 5). 2. `e4` caught 20.0 to 21.0 of 100 (7 in 10). *I put it a little under the architect: the lower habit itself takes about .3.*
3. Caught at +4 ft 36 to 39.5, still past one error short (3 in 5); the foot between tries 2.95 to 3.25 (3 in 5).
4. Fastest band over MLB's in both arms but within two errors (3 in 5).
5. `leftCost` .045 to .08 s (3 in 5). 6. At release, left less right, +.18 to +.32 played (7 in 10).
7. Feet to go left less right -.25 to -.50 (3 in 5). *The shorter lead by itself works against this row: he has farther to go.*
8. Caught off left-handers in `e4h` 18.8 to 21.0 (3 in 5). 9. Gain off left-handers in `e4h` 10.72 to 10.95 (7 in 10).
10. `e4`: gain off left-handers still past two errors (7 in 10), past three (2 in 5).
11. By the brief's test `e4h` goes on (3 in 5); the arm is clean, no unfitted row past three and caught within two (1 in 2).
## After the fit, before any season of either arm (`out/fit.txt`)
The habit alone, tries not brought back: tries 3,124 to 2,850 a season, caught 21.5 to 21.3 of 100 on paper: **the habit costs hardly any men caught; the level did.** `e4`: right .6611 (from .5934), left .4980 (.4526), third's factor 1.1286. `e4h`: cost .0678 s, left .8260.
**One thing about `e4h` to see beforehand:** the aim of +.34 on paper (from `e3h`'s shortfall) puts gain off left-handers at 11.11 *if the emulator is right this time*, over MLB's 10.89. The aim was set before the fit and stays. The shorter lead alone turns "at release" to -.07, so the cost is over twice `e3h`'s.
Told for it: caught of 100 on paper 21.4 and 20.8 (`e2` 21.5, played 20.6): played `e4` 20.0 to 21.0 stands.
**A code fix, no change of method:** the first run stopped at the search's upper end for the left-hander's share; the bounds were widened (`e4` came out the same).
