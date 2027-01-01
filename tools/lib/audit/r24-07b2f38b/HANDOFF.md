# Hand-off from 7b2f38b (707b): `t13` played once on 631 to 634, all of part 3 read. The report is `state.md` 707b
1. **Copy, from nothing:** as `../r24-07b2f37/HANDOFF.md` to c37, then `sh copy38.sh /root/w/c37 /root/w/c38` (touches `ball.js` and `tools/lib/gamecheck.js`); `arms/t13.json` to `/root/w/arms`. `t12bn` is `t12b` with `"BALL.nil": true`.
2. **MLB:** `sh ../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`. The readers need scipy (`pip install scipy`).
3. **Seasons:** `sh play38.sh check ARM ..`, `sh play38.sh t12b t12bn t13` (c38, `rec38.js`; files in `/root/w/s31`).
4. **Readers** (`python3 -I -W ignore`, each under a minute; output in `out/`): `fit38.py` (pins `fail`, `failP`, writes `arms/t13.json`), `read38.py` (errors by man, the failed feed's ends, first and third, errors and runs a game), `read38b.py 1|2|3|4` (706's rows with `t12b` as the base), `after38.py` (written after the rows were seen).

**Trap:** MLB's "feed" errors with other men on count failed throws to ANY base ahead; ours are at second only.
**Trap:** `/root/w/o3*-ARM.pkl` and `proof33.json` are caches: delete them after replaying an arm.
**For the port:** `gamecheck.js` must let a fielder's choice with an error have no out.
**Left:** the misplay levels by man on raw counts (second high, first, third and the pitcher low); errors on hits; failed feeds to third and home.
