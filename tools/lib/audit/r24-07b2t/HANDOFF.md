# Hand-off from 7b2t (Dec 29, 2026): the runner behind the throw
Branch `claude/r24-07b2t`; report 657. Paper only. **Nothing under `/root` survives the machine.** This list was run here from nothing.

## Rebuild (about 10 minutes)
1. `r24-07b2f/fetch.sh bip` (59 files, about 4 minutes); the three `sprint-YEAR.csv` and `lb/arm-YEAR.csv` lists with the first and last `curl` lines of `r24-07b2f2b/fetch.sh` (its long `br` part isn't needed).
2. `r24-07b2r7b/copy636.sh /root/w/copy`; link `/root/w/copy61` and `/root/w/copyL` to it. Proof: `gametest 1000` with `hbf`: `d6d13505` (7), `b2d7bfc8` (8).
3. `node r24-07b2f2-turn/parks.js COPY > /root/w/outparks`; `r24-07b2r/mlb.py`; `r24-07b2r4/prep61.py` (78,045 hits); `sh r24-07b2r4/toss61.sh g4x ../r24-07b2h4/arms/g4.json 12` (89,907,840 bytes).
4. `prep657.py` (hashes in `out/prep.txt`). Part 1 also needs `play636.sh /root/w/r657 hbf ../r24-07b2r7/arms/hbf.json 623 624 625 626`.
5. `ctl0`, `ctl1`, `ctl2`, `part1`; `more.py` and `fit1.py` (each about a minute; `fit1.pkl` keeps the best), `flat.py`, `lead5.py`, `told26.py`, `judge.py`, `sens.py` (about 4 minutes).

## The files
| File | What |
|---|---|
| `bench.py` | seconds for every man on MLB's own flies and singles, and the rule; `OPT` holds the switches |
| `fitlib.py` | cells, deviance, the search (scoring from many starts) |
| `out/before/` | what the first singles' cells and the empty cut rule gave |

## Traps
- **2026 is spent for this question.** It was read once here, and its shares by cell were in print in 636 before that.
- **D and T can't be told apart by any count of who went and who was out:** both only move the cut throw's race, one up and one down.
- The search has many low places: use at least the starts in `more.py`.
- The singles' bench sends the lead home too often under two out in the air (58 for 46). Read only plays where he scored.
- 651e's "the batter takes second on 16 of 100" is about 10 by the plays' own words.
