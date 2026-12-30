# Hand-off from 7b2f23 (692): the report is `state.md` 692; all four parts read
1. **Copy:** the chain `copy13`, `14`, `15`, `17`, `18`, `19`, `20` (each step's HANDOFF) to `/root/w/c20`, arms to `/root/w/arms`; `sh ../r24-07b2f21/play21.sh` (checksum `a75a19bb`, then 631 to 634), then `ln -sf /root/w/s21/t5-* /root/w/s15/`.
2. **MLB:** `sh fetch23.sh` (one request at a time, under an hour), then `python3 -I ../r24-07b2f/join.py`. `pip install scipy pandas` first.
3. **Readers** (`python3 -I -W ignore`, from here): `part1.py`, `part2.py`, `part3.py`, `part4.py`; after rows were seen: `mix23.py`, `grid23.py`. Output in `out/`.

**Left:** hits by feet from his spot (the joined list `j.pkl` has the feet); why the relay is late at first; why 690's rows (667's, moved from `hb3`) say +4.9 and +6.4 hits at second and short where a straight count says +.2 and +2.2.
**Trap:** the tracked places are on a 15 ft grid: spread them, or put ours on it too.
