# Hand-off from 7b2f24 (693): the report is `state.md` 693; all three parts read
1. **Copy:** as `../r24-07b2f23/HANDOFF.md` to `/root/w/c20` (`copy13.sh` needs `../r24-07b2f1[0-3]` and `9b` copied into its `tools/lib/audit/`), arms to `/root/w/arms`; `sh ../r24-07b2f21/play21.sh`, then `KIND=1 sh ../r24-07b2f21/play21.sh t5 hb3`. For part 2 `sh copy24.sh /root/w/c20 /root/w/c24`, `sh play24.sh`. Checksum `a75a19bb` in both.
2. **MLB:** `mkdir -p /root/w/oaa` FIRST (else the tracked plays stop at the first file), then `../r24-07b2f23/fetch23.sh` (minutes), then `../r24-07b2f/join.py`.
3. **Readers** (`python3 -I -W ignore`, each about a minute): `p1.py`, `p2.py`, `p3.py`, `p3b.py`; `lib24.py` is shared (its `mlb24.pkl` is made on the first run). Output in `out/`.

**Left:** which leg holds short's .12 s; why the race is lost on balls over 2.1 s; why third misplays more at the same time and speed.
**Trap:** 667's rows "hit, second" are by the nearest SPOT with the pitcher's balls in. **Trap:** Savant's fielder is the first to touch: 8.8 of 1,000 went on to the outfield. **Trap:** put ours on the 15 ft squares before any count by feet.
