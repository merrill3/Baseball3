# Hand-off from 7b2f56 (725): all parts read; paper only. The report is `state.md` 725
1. **Copy, MLB, seasons:** as `../r24-07b2f54/HANDOFF.md` (arms `t16f k50 k75 k150` and their null copies; 20 minutes). Here the chain is `copy13`, `copy14` on c651, then 15, 17, 18, 19, 20, 24, 26, 29, 30, 31, 33, 34, 36, 37, 38 (`r24-07b2f38b`), 40, 47, 49.
2. **A copy of the audit folder:** `cp -r tools/lib/audit /root/w/aud`. Older readers run THERE, so they can't write into another step's folder.
3. **Readers** (`python3 -I -W ignore`): `proof56.py` first (it also builds the composites' frames in `/root/w`), then `part1.py`, `run56.py`, `sh rows56.sh`; `part2.py` needs `t16f` only.

**Trap:** `read50.py` prints a verdict line; here it means nothing.
**Trap:** 723's MLB frame and 717's hold the same balls in another order; 717's ours ends at 9.5 degrees, 723's at 10. `part2.py` joins them by their numbers.
**Not done:** nothing the brief asks. Left: why the soft ball hit steeply down costs short.
