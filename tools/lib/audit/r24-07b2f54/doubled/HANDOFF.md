# Hand-off from 7b2f54, the doubled-off runner (742): all five checks read; counting only. The report is `state.md` 742
Lives in `doubled/` because `r24-07b2f54/` itself holds step 723's files (the same number, twice). The remote branch held 723's commits too, and was merged.
1. **MLB:** `sh ../../r24-07b2f46/fetch46.sh` (about half an hour; background), `sh fetch54.sh`, `python3 -I -W ignore ../../r24-07b2f41/mlb41.py > /root/w/mlb41.log`. Needs scipy and pandas.
2. **Seconds in the air need the old copy c44 and `t14.json` in `/root/w/arms`.** The chain no longer patches today's `js/` (the port, 726, changed `ball.js`): clone the repository to `/root/w/old`, check out `20a05357~1`, point `chain33.sh`'s `L=` at the clone, then copies 33, 34, 36, 37, 38 (from `r24-07b2f38b`), 40, 44.
3. **Readers** (`python3 -I -B -W ignore`): `back.py cuts`, `back.py rows`, `checks.py 1` to `5`, `after54.py` (written after the rates were seen). Output in `out/`.

**Trap:** `/root/w/m41.pkl`, `m44.pkl`, `m53.pkl`, `m54d.pkl` are caches.
**Trap:** MLB's words leave out "sharply" and "softly" on every play that made two: no word in them can be set against a doubled-off rate.
**Trap:** Savant's base-stealing page holds about three quarters of the steals tried; its custom leaderboard has them all.
**Not done:** the outfield cell (2 catches in all); 220 to 260 ft has 126 and was not read.
