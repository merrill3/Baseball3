# Hand-off from 7b2f13 (667): all four parts read; the report is `state.md` 667
1. **Savant:** `sh fetch13.sh` (one request at a time, 90 minutes; run it with the harness's background option). It ends with the joined tables in `/root/w`. `pip install scipy` first.
2. **Scratch copy:** `sh copy13.sh /root/w/c651`, then copy `../r24-07b2f1[0-3]` and `../r24-07b2f9b` into its `tools/lib/audit/`. It holds the old tries' levers (`BALL.way`, `BALL.quick.edge` and `.by`) and `BALL.spot.by`. Proof: `gametest.js 1000 7` with `hbfw2` and `rec666.js` plays `39096a04`.
3. **Levers:** `python3 -I mix13.py`, then `make13.py` writes `hb3.json` and `P3.json` here (move them to `/root/w/arms`; not committed).
4. **Seasons:** `sh ../r24-07b2f12/play666.sh ARM ARM.json SEED ..` (four at once, 2 minutes). Part 4 also wants `hb3` on 607 to 610 and 619 to 622; the cells want `hbfw` and `like`.
5. **Readers** (`python3 -I -W ignore`, each under a minute): `fit13.py hb3`; `rule13.py ROWS ARM`; `rule13.py RULE ARM ..`; `../r24-07b2f12/ways12.py ARM`; `own13.py ARM` (run it from `../r24-07b2f12`); `lost13.py ARM ..`; `cells13.sh ARM ..` then `cells13.py CELLS ARM ..`; `cells13.py BENCH ARM ..`.

**Traps**
- 🚩 `../r24-07b2f9b/seas7.py CELLS` ignores `ARM=` and always reads `hbfw`. `cells13.sh` mends it in its own copy.
- 🚩 `../r24-07b2f12/paper12.py` leaves the form's hands off the pitcher's balls and off balls stopped on a dive.
- Today's `js/` lacks `BALL.way` and `BALL.quick.edge`: without the patch `P3` doesn't play as `P0`.
