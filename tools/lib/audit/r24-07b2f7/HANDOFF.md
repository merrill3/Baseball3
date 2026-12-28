# Hand-off: the infield's legs and scatter, as of 633 (replaces `r24-07b2f6/HANDOFF.md` where they differ)
Read first: `state.md` 633, 631, 631a, 624c, 624d. Paper only; the reach is closed; a new try in `js/` needs the owner's OK.

## 1. From nothing (about half an hour as run on Dec 28; keep 20 GB free)
1. **Files** into `/root/w`, never committed, read with `python3 -I`: `sh r24-07b2f/fetch.sh bip oaa pos` (~5 min), the three `sprint-YEAR.csv` (the `g` lines of `r24-07b2f2b/fetch.sh`). `pip install scikit-learn scipy`. The hitters' pages aren't needed.
2. **Tables:** `r24-07b2f6/ctx.py`, `ctx.py LIST`; `r24-07b2h-ground/prep.sh`; `node r24-07b2h6/parks606.js > /root/w/parks.json`.
3. **Scratch engine** `/root/w/c71`: `git archive HEAD js tools index.html | tar -x -C /root/w/c71`, `patch -p1 < pair.patch`, `rec6.js` into its `tools/lib/audit/`; links `/root/w/c69`, `c70` to it; for `N1` the one line that reads `W.back.by[fd.pos]`. Whole change: `scratch-ball.patch`. **Levers off it must play `7aa3cff8` (`gametest.js 1000 7`), and `g8` `eb4c1a9b`. Check again if `js/` moved.**
4. `mkdir /root/w/t /root/w/s6`; `r24-07b2f6/place.py`; **`sh r24-07b2f7/bench.sh`** (makes `c71/tools/lib/audit/f7`). From `f7`, always `python3 -I -W ignore run.py SCRIPT ..`: `starts7.py`; `sh toss.sh 8 P0:q:st-M:M v0:q:st-M:M`; `same.py MAKE` (**only after a toss of `v0` exists**); `man.py MAKE`; `unblur.py`; `worlds7.py`; `odd7.py`.
5. **7b2f8's and 7b2f9's scripts:** copy both folders' files into `f7` (`r24-07b2f8/bench.sh` does the first). `hits8.py` (writes `ht.pkl`, `qt.f32`), then `sh toss.sh 4 ARM:qt:st-M:T ..`. *Steps 1 to 4 ran from an empty disk; 5 only on a standing bench.*

## 2. The readers and their controls
| Question | Script | Control |
|---|---|---|
| Balls through on MLB's balls | **`cause9.py MLB ARM ..`** (the same balls both sides; `lev7.py`, `lev8.py` are not) | `zero9.py READ`, `cause9.py CONTROL`: within 1.5 |
| The bench against itself, step by step | `toss9.js`, `zero9.py STEPS` | step 0 identical |
| What a reading costs | `world8.py MAKE`, toss, `cause9.py PRICE` | its row "exact" |
| MLB's plays run again (gate 1.1 of 100) | `runs7.py ARM` on `Kd` | `ctl7.py`: zero .5, known difference .6 to 1.05 |
| The 66 cells (gate 4) | `cells9.py ONE ARM`, `SUM ARM ..` (three charging rules) | `cells8.py CTL`: zero 3 or fewer |
| The hits' referee | `ref8.py BAT`, `HOLE`, `LINES`; `why8.py` | wrong pairs made on purpose |
| Seasons | `seas7.sh ARM SEED`, `seas7.py` | `g8` 545 to 548: 198.3 through |

**Reading:** everything tracked (`T`, `qt.f32`). `M` (outs tracked, hits written) and `W` (as written) are rows to read, not gates.

## 3. Traps
- 🚩 **Balls put foul.** A reading or a second toss puts some balls past a line. They leave ours, not MLB's. Compare on the balls that stay fair.
- 🚩 **Joins with no play number:** about 1.2 of 100 hit pairs are wrong and turn a close verdict round. Drop pairs over 25 degrees apart, and show what wrong pairs would do.
- **Charging:** `charge()` learns from hits met past 110 ft only and knows nothing of where the men stood. 14 of the 66 cells turn on it. Say how many of a count's misses lie there.
- **The two rulers already read MLB's hits as tracked.**
- **`prep43.py` drops balls past 45.3 degrees**, so hits written past a line were never tossed.
- **Launch:** cut ours at 9.5. **Squares:** 15 ft; a start's middle is sx + 7, sy - 6.5. **First base's old scatter (`F`) is wrong:** use `M`.
- `id` in `oaa.pkl` is the team. Don't run `bench.sh` during a toss. `toss.sh` skips files that exist: delete a stale one.
- The old hand-off's "the bench reads 2.4 of 1,000 under seasons" **is most likely the foul balls**, not the bench (same size and sign; not rerun).

## 4. What the tries read, everything tracked (633)
| Arm | Through less MLB's, the same balls | Cells past 8: 2024-25; 2026 | ... the 52 firm ones | Plays run again: third short second (2026) |
|---|---|---|---|---|
| `v0` today | -9.3 | 29.0; 25.8 | 17.4; 16.2 | -1.1 -1.5 -1.5 (-.3 -1.9 -1.6) |
| `P0` | +12.9 | 13.8; 12.4 | 7.6; 6.0 | +.8 0 +.1 (+1.4 -.4 +.2) |
| `Q0` | +13.6 | 13.4; 10.4 | 6.4; 5.8 | +.5 +.1 +.4 (+1.11 -.3 +.4) |
| `N1` | +10.4 | 16.0; 11.6 | 8.0; 6.0 | -.1 -.8 +.4 (+.6 -1.09 +.4) |

The reading itself adds about 3.2 to ours, so true gaps sit about 3 lower. That price was measured on `v0` only.

## 5. What a next point would need
1. **The level and the plays run again disagree:** legs level at third, short and second let 10 to 14 too many through. Find where those balls go (first base, pitcher, speed, launch) before any fit. *Fitting second and third to the level would hide it.*
2. **Third, 10 to 15 ft toward the line:** too many outs in every try, under every charging rule, both sets of years. The one firm miss left in the legs' shape.
3. Second toward first and short toward the hole: not to be fitted until Savant's charging rule is known (outside question 17).
4. Fit on 2024-25's odd games only; name the one point and push it before the gates; one toss. Backhand and later step need a number for each man.
