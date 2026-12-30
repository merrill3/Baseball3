# Hand-off from 7b2f30 (699): the report is `state.md` 699; one round played, all parts read
1. **Copy:** as `../r24-07b2f29/HANDOFF.md` to `/root/w/c29`, `sh copy30.sh /root/w/c29 /root/w/c30`; `arms/t7b.json` to `/root/w/arms`. From nothing (the chain `copy13` to `copy29`) it took a minute.
2. **Seasons:** `sh play30.sh check ARM ..`, `sh play30.sh ARM ..` (631 to 634; every recorder in one play, `recall.js`; same bytes as the separate plays; files in `/root/w/s30`, linked where the older readers look).
3. **MLB:** `mkdir -p /root/w/oaa`, `../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`.
4. **Readers** (`python3 -I -W ignore`): `fit30.py` (writes `arms/t7b.json`), `level30.py t7 t7b`, `../r24-07b2f29/read29.py t6 t7 t7b`, `read30.py t5 t5n t6 t7 t7b`, `../r24-07b2f15/runs15.py`; after rows were seen: `after30.py` (same arms). `read30.py` wants `/root/w/high.txt`: the two high parks' codes, `MTL NM`.

**Trap:** `read30.py`'s row "caught, launch 0 to 10" is wrong for ours (0): our season files call every ball under 10 degrees "ground". Read `after30.py`'s.
**Trap:** `/root/w/w28.pkl`, `m26.pkl`, `o26-ARM.pkl` are caches: delete `o26-ARM.pkl` after replaying an arm.
