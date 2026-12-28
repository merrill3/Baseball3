# 7b2g2a: the jam's price, a build sheet (stopped for a ruling: see state.md 601)

**Base:** `tools/lib/audit/r24-07b2r5i/arms/g8.json` (`eb4c1a9b`). **Two doors.** Door 1 is the brief's: numbers only, no code. Door 2 adds one word of code.

## 1. The form
**Door 1, `arms/jam.json`.** Today's rule, its own words, nothing new. Place along the bat = `at` + `per` x (inches out front past 30) - `foot` x (feet inside) - `up` x (feet over 2.4), spread `sd`. Short of `hand.from` inches, speed lost = `size` x (inches short / 10)^`pow`.

| `SWING.along` | g8 | jam | What it says |
|---|---|---|---|
| `up` | .63 | **2.824** | a high pitch is met nearer the hands: this is most of the shape |
| `at` | 35.609 | 36.9005 | |
| `per` | .3761 | .149 | |
| `foot` | 10.6185 | 9.0962 | |
| `sd` | 5.9263 | 5.0501 | |
| `hand.size` | .1174 | .2812 | |
| `hand.from` | 37.6641 | 35.9926 | |
| `hand.pow` | 1.82 | 1.0807 | the loss is nearly straight, not a curve |

**Door 2, `arms/jamplace.json`:** door 1 and `SWING.slow.place` [.699, 1.052, -.185, -1.54, -.162, -1.094]: mph added to the bat by a feet inside (held to 1.5) and h feet over 2.2 (-1.4 to 1.8): 1, a, a^2, h, h^2, a x h. It isn't in `dv`, so misses, climb and the hard-swing rule don't see it.

**Measured where:** the share of speed kept (exit speed over 1.23 x bat + .2116 x pitch), fair balls, 18 cells of side by height for each kind (fast, cutter, slow; 400 balls or more), 10 25 50 75 90 and squared up; even games of 2024-25 (`fit.py`). The bat's speed: all swings of 50 mph up, the same games (`place.py`). Neither saw an exit speed's fit, a homer or a run.

## 2. The code
`jam.patch` (door 2 only; door 1 needs none). Proven on a scratch copy: off `7aa3cff8`; `g8` `eb4c1a9b`; door 1 `662cde23`; door 2 `fff62f03`; no rule broken in 1,000 games of each.

## 3. The gates (from the brief, before any season)
Exit fit 1.8 (2024-25); squared up by thirds; no pair gate that passes today fails; misses by kind, fouls near the hands, grounders, low balls no worse than `g8` past luck. Homers and runs are checks.

## 4. Told, from seasons 104 to 107: section 601's table.

## 5. The builder must show
- The four checksums above, and the two season hashes of seed 104 against `out/hashes.txt`.
- The bat's speed by place in a **played** game (`bats2.py`'s cells), since the word must reach one: within .5 mph of MLB where MLB has 150 swings.
- With `place` left out, not one draw moved.

**Must not:** move `hit.top` or any price of a miss; tune to homers or runs; touch seeds 573 up.
