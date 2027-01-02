# Hand-off from 7b2f58, the race from the catch (748): all five parts done; paper only. The report is `state.md` 748
1. **MLB and the old copy c44:** as `../r24-07b2f54/doubled/HANDOFF.md`. What worked today: clone to `/root/w/old`, `git checkout 20a05357~1`, `chain33.sh` with `L=` at the clone, copies 33, 34, 36, 37, 38 (from `r24-07b2f38b`), 40, 44; `t14.json` to `/root/w/arms`. The 59 files took most of an hour, one at a time; then `mlb41.py`. Needs scipy and pandas.
2. **Readers** (`python3 -I -B -W ignore`, under a minute each): `paper.py proof`, `paper.py fit`, `parts.py`; chosen after the rows were seen: `after58.py`, `place58.py`. `chance.py` is the pass rule's chance.

**Trap:** Savant's `hit_distance_sc` is not where a low liner was caught: it puts the pitcher at 86 ft and the holding first baseman at 113 (he stands at 88). 742's near and far, and the seconds in the air, rest on it.
**Trap:** 742's `back.py` and `checks.py` write into 742's own `out/`; `paper.py proof` gives the same rows without touching it.
**Trap:** in `place58.py`'s middle two lines `b` sits at the end of its range (8.00): the pitcher's row has no answer there.
**Not done:** our own seasons on the same 15 rows (none on this machine; 710's and 711's printed rows used).
