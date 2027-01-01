# Hand-off from 7b2f44 (713): the patch is built and the paper read; `t15` was NOT played (the brief's stop rule). The report is `state.md` 713
1. **Copy, from nothing:** the chain as `../r24-07b2f40/HANDOFF.md` to c40, then `sh copy44.sh /root/w/c40 /root/w/c44` (touches `ball.js` only). `arms/t15-not-played.json` is the paper's arm; its `look` (2.5) is the end of the grid, not a fit. `t14n` is `t14` with `"BALL.nil": true`.
2. **MLB:** as 7b2f40, then `sh splits.sh` (one request), `python3 -I splits44.py`, `python3 -I -W ignore ../r24-07b2f41/mlb41.py`.
3. **Seasons:** `sh play44.sh check ARM ..`, `sh play44.sh t14 t14n` (about four minutes an arm).
4. **Readers** (`python3 -I -W ignore`, under a minute; output in `out/`): `fit44.py` (check, forms, look), `why44.py` (after the rows were seen). `read44.py 1|2|3` is written for part 3 and has **never been run**.

**Trap:** rec28, rec38 and rec41 share the names `.p` and `.q`, and the last one wins. `rec44.js` keeps rec41's as `.p41`, `.q41` and its own as `.s44`.
**Trap:** `/root/w/m44.pkl`, `o3*-ARM.pkl` and `proof33.json` are caches.
**Not done:** the play; part 3; the null pair.
**Left:** the ball at second against the way back there, before any start back is fitted.
