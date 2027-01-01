# Hand-off from 7b2f45 (714): parts 0 to 3 done on paper; no lever, no arm, nothing built. The report is `state.md` 714
1. **Copy and seasons:** the chain in `../r24-07b2f40/HANDOFF.md` to c40; its `copy33` to `copy40` go one after the other, then `sh ../r24-07b2f40/play40.sh check none t13 t14`, `sh play40.sh t14` (3 minutes). No recorder of our own.
2. **MLB:** `../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`; `pip install scipy pandas`; `echo 20 > /root/w/acc36.json`.
3. **Readers** (`python3 -I -W ignore`): `part0.py` (parts 0, 1), `fit45.py` (the check, plan.md's forms), `after45.py` (form d and the nested refits: written after rows were seen). Output in `out/`.

**Trap:** `fit45.py`'s search stuck on a+b and b+c+lev (worse than the smaller forms inside them): read `after45.py`'s numbers for those.
**Trap:** MLB's "gone" holds first base's step-then-throw plays unless taken out (`M_()` does).
**Not done:** who takes third's and first's feeds (second or short) isn't recorded in ours; no null pair; forms on states with a second man on.
