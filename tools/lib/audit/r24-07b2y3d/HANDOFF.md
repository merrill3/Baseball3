# Hand-off from 7b2y3d (744): `ERR.bases` and `ERR.steal` are in `js/`, off. All parts done. Report: `state.md` 744
**Arms:** `arms/y6.json` (`67aed20d` seed 7, `57129976` seed 8), `y6n.json` (`ed93dae7`, `7fcc8240`), `y6f.json` (`y6` without the fumble's row: `91cffddb`, `09e7da11`).
From nothing, under an hour:
1. `sh ../r24-07b2pt2/mirror.sh`; take `; head -1 $W/sprint-2024.csv` out of the mirror's `fetch16.sh` (it prints a header line); Retrosheet's clone (`../r24-07b2y/HANDOFF.md`), `fetch727.sh`; `retro.py` and `mlb729.py` with their output sent to a file under `/root/w` (`retro.py` prints example codes).
2. `python3 -I shares744.py`, `arm744.py`; `sh setup744.sh`; `sh play744.sh hit y6 joined3 y6n joined3n y6f`, `gb y6 joined3 joined3n y6f`, `st y6 joined3 joined3n`.
3. One at a time: `read744.py`; `prep.py`, `oaaprep.py`, `join.py` of the mirror's `r24-07b2f`; `SEEDS="631 632 633 634" X=y6 D=/root/w/r727 python3 rows744.py gb|st`.
## Traps
- `recorders.patch` no longer fits the misplay's line: `setup744.sh` puts that one mark in by hand and stops if more than one hunk fails.
- `B3.ball.steal(g, b)`: `b` is the base the runner LEAVES.
- `from shares744 import *` brings its own `H`.
- `rows744.py`'s lines say "joined", "joinedn", "joined2": they are `joined3` and `joined3n`.
## Not done
How many of MLB's made steals draw a throw (no page read here counts it). Trailing runners on a steal throw that gets away stay put, as before.
