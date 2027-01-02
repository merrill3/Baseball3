# Hand-off from 7b2y3d2 (747): `ERR.bases` as whole endings by base state, `ERR.steal` by third taken and by base; both in `js/`, off. Report: `state.md` 747
**Arms:** `arms/y7.json` (`d26b6dbc` seed 7, `896e2374` seed 8), `y7n.json` (`9152bcf6`, `f35cdcfa`), `y7f.json` (`y7` without the fumble's tables: `6ca0ebe0`). 744's `y6`, `y6n`, `y6f` don't play on this `js/` any more (the old form isn't read).
From nothing, about an hour: MLB's side as `../r24-07b2y3d/HANDOFF.md` 1; `python3 -I -W ignore rows747.py`, then `steal747.py` (writes the arms); `sh setup747.sh`; `sh play747.sh hit joined3 y7 joined3n y7n y7f`, `gb y7 joined3 joined3n y7f`, `st y7 joined3 joined3n`; one at a time `read747.py`, the mirror's `r24-07b2f` `prep.py`, `oaaprep.py`, `join.py`, then `SEEDS="631 632 633 634" X=y7 D=/root/w/r727 python3 -W ignore rows747b.py gb|st`.
## Traps
- `guard747.py` marks the copy only; it stops if a line it hangs on has changed.
- A change of form means the whole arm is rewritten by the two scripts: nothing in `arms/` is typed by hand.
- `mutate747.py` takes the reviewers' own list and puts the changed words in; it stops nothing, so read its `??` lines.
