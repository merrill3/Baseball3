# Hand-off from 7b2f17 (681): the report is `state.md` 681; two rounds of two played
1. **Copy:** `copy13.sh`, `copy14.sh`, `copy15.sh` as 7b2f15's hand-off, then `sh copy17.sh /root/w/c15 /root/w/c17`. Lever: `BALL.misplay.P = { at, time, err? }`. Proof: `out/checksums.txt`.
2. **MLB:** `sh ../r24-07b2f16/fetch16.sh` (10 minutes). `pip install scipy pandas` first.
3. **Seasons:** `arms/*.json` and `t1c.json` into `/root/w/arms`; `t3z.json` is `t1c` with `misplay.P` `{"at":0,"time":1}`; `sh play17.sh t1c t3z t3 t3e` (2 minutes an arm).
4. **Readers** (`python3 -I -W ignore`): `part1.py t1c t3e`, `fit17.py t3z t1c`, `more17.py`; the older ones (`read16.py`, `more16.py`, `curve15.py`, `who15.py hb3 ..`, `runs15.py`) read the same rows; by feet: `play666d.sh ARM LEVERS 631 632 633 634`, then `rows15.py`.

**Left:** which balls he touches (too many hard and hard chops, too few soft chops); then `at` and `time` again with the chops in; balls off him going to another man; the four's double plays, 3 of 100 short once he is right.
**Trap:** `play666c.sh` plays on the old copy, where `misplay.P` is silently ignored; use `play666d.sh`.
`rows15.py` reads only the first arm it is given: run it once an arm.
