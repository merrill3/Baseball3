# Hand-off from 7b2f26 (695): the report is `state.md` 695; one round of two played, all parts read
1. **Copy:** as `../r24-07b2f25/HANDOFF.md` to `/root/w/c20`, `sh ../r24-07b2f24/copy24.sh /root/w/c20 /root/w/c24`, `sh copy26.sh /root/w/c24 /root/w/c26`; arms of 20 to 22, `../r24-07b2w/arms/hbfw2.json` and `arms/t6.json` to `/root/w/arms` (`none.json`: `{}`). `sh play26.sh check ARM ..`: a minute; `out/checksums.txt`.
2. **Seasons:** `sh play26.sh ARM ..` (631 to 634; three recorders; about 8 minutes an arm). MLB: `mkdir -p /root/w/oaa`, `../r24-07b2f23/fetch23.sh`, `../r24-07b2f/join.py`; `pip install scipy pandas`.
3. **Readers** (`python3 -I -W ignore`, seconds): `fit26.py` (writes `arms/t6.json`), `read26.py ARM ..`, `after26.py`, `../r24-07b2f20/read20.py`, `../r24-07b2f21/dp21.py`, `../r24-07b2f15/runs15.py`.

**Left:** outs at second too often under 90 mph; turned under 75 mph 10 short; the catcher's relay under `back`.
**Trap:** `/root/w/m26.pkl` and `o26-ARM.pkl` are caches: delete them after replaying an arm.
