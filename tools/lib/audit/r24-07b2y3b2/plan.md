# Step 7b2y3b2 (report 733): errors on hits, two more conditions behind `ERR.onHit`. The plan, pushed before `js/` is touched (Jan 1, 2027)
Still the first try, NO VERDICT. Seasons 631 to 634 (spent). Must hold: off `7aa3cff8`, `joined` `6f906e00`, `y1` `0d97823c`.

## What is counted (`shares2.py`, MLB 2024 to 2026, `shares.py`'s plays and its kinds; each year beside)
1. **The outfielder's throw, by bases taken.** The cut: **first only; second taken, whatever else; third taken and second empty.** Why: what draws a throw home is a runner who might be thrown out there. On a single that is the runner from second. A runner on third walks home on any hit, so with second empty the throw isn't for home; with second and third taken it still is, for the runner from second. So "second taken" goes before "third taken". All seven states are counted beside, so the cut can be seen to be right or wrong; it isn't chosen again after the count.
2. **The misplay, by the ball** (launch under 10, 10 to 25, 25 up), with the hit and nobody or somebody on.
3. **The infield throw, by the same cut of bases**, against what 730's words (the fielder x somebody on) already expect of each group. Built only if a group is more than two errors off.

## How the margins are held
- **Both old tables stay as they are and stay true:** `miss` (hit, nobody or somebody on), `toss` (hit, outs). The new word is a multiplier on a cell, its mean over MLB's own hits in that cell exactly 1. So `y2` is `y1` plus words, and no old number moves.
- **The new margin is taken inside each hit** (a double's runner in reach of home is the one from first, a single's the one from second). Triples go with doubles.
- **Thirty errors at least in each group.** A group with fewer is joined to its neighbour (bases: "first only" and "third, second empty" are neighbours; ball: in order of launch) until all have 30; one group left means a multiplier of 1.
- **Raked:** chance = old cell x a[cell] x f[group]; a and f turned in turn until each old cell and each group gives MLB's own count of errors on MLB's own hits. What goes in the arm is a[cell] x f[group].

## The code
- `ERR.onHit.tossOn` [hit][outs][first only, second taken, third and not second], x `toss`; `ERR.onHit.missBall` [hit][nobody, somebody on][under 10, 10 to 25, 25 up], x `miss`. `infOn` only if 3 says so. Each may be absent: then no change, and no draw is added in any case (the one draw a hit stays one).
- Nothing else: not who moves, not how far, not the checker.

## The read (631 to 634; balls in play a game beside MLB's first)
730's three tables for `y2`, `y1`, `joined`; the 75 rows and the 30 for `y2` and `joinedn` against `joined`; runs for `joined`, `joinedn`, `y2`, `y2n`.

## Told beforehand (mine)
1. Second taken is at least twice first-only's rate on singles: 7 in 10. 2. Doubles have too few throws for a cut of their own (the multiplier stays 1): 4 in 5. 3. The infield throw's bases are not past two errors, so it isn't built (730's part D: on both mixes the lead runner would score about the same): 3 in 4. 4. Lead runner home after an outfield throw: 86 to 91 of 100, short of 92: 3 in 5. 5. Errors a league-season move by under 15 from `y1`'s 399: 4 in 5.
