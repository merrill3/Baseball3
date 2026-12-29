# Hand-off: the infield's level on Savant's grid, as of 651
Read first: `state.md` 651, then `../r24-07b2f7/HANDOFF.md` (the older bench). Paper only; the reach is closed; a new try in `js/` needs the owner's OK.

## 1. From nothing (keep 20 GB free)
1. Files into `/root/w`, never committed, read with `python3 -I`: `sh ../r24-07b2f/fetch.sh bip oaa pos`; the three `sprint-YEAR.csv` (the `g` lines of `../r24-07b2f2b/fetch.sh`). `pip install scikit-learn scipy`.
2. Tables: `prep.py`, `oaaprep.py`, `join.py` in `../r24-07b2f/`. Then here `sh fetchb.sh` (1,969 files, the plays by batter) and `python3 -I -W ignore join651.py` (writes `bb.pkl`, `oab.pkl`, `jb.pkl`: use these, not `j.pkl`).
3. Engine: `mkdir -p /root/w/c651; git archive HEAD js tools index.html | tar -x -C /root/w/c651`, this folder copied to its `tools/lib/audit/`. Check: `gametest.js 1000 7` with `../r24-07b2w/arms/hbfw.json` and `rec651.js` plays `8044a012`.
4. `sh play651.sh hbfw ../r24-07b2w/arms/hbfw.json 631 632 633 634`; the same for `tight`, `like`, `late`, `v0x` (`.json` here). Run the readers from this folder; `fitw.py` before any `RULE=fit`.

## 2. The readers
| Question | Script | Control |
|---|---|---|
| **The level, nobody charged (main)** | `dir7.py ARM ..` | `seas7.py ARMS a b BYDIR` with `late` |
| The level from each man's start | `seas7.py LEVEL RULE=fit ARM=like` | `seas7.py CONTROL`, `CAUSE`, `CHARGE a b` |
| Cells by feet aside | `seas7.py CELLS RULE=fit ARM=like` | none beyond the above |
| Each record's own error | `three.py` | `three.py CONTROL` |
| Parks; map; grid | `parks.py`; `map3.py`; `grid.py` | dealt parks; 2026 held out |
| Off the list; who is charged | `none5.py`, `left7.py`; `charge6.py` | in the scripts |
| Scatter on balls they had | `had.py` | none |

## 3. Traps
- 🚩 **Off a glove (651c):** `hit_location` is the first to touch. Read levels with `DEFL=1` (who ended with it); without it the two sides are counted unlike. `defl7.py` first (writes `defl.pkl`). `TOUCH=1` needs seasons from a copy that counts `BALL.quick`'s "gets by" on `B3.PAST` (how: `past7.py`, first line; not `globalThis`, which the engine doesn't share).
- 🚩 **The list lacks 10 of 100 hits through,** mostly liners at 8 to 10 degrees. Ours must be counted the same way.
- 🚩 **Scatter on squares:** never compare from the man's start unless both sides are scattered alike.
- 🚩 **Charging:** no known rule gives MLB's shares; the level from the start moves 5 to 6 on it.
- **A square's number is its corner:** middle at x + 7, y - 6.5 (647b said otherwise).
- **In and back:** a hit has no meeting point and is put level with the man. Read sideways only.
- Four seasons of ours carry an error of their own (a season against the rest: sd 2.6).
- Part-played seasons read wrong: wait for the `ok` file.
