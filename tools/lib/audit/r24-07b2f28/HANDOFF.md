# Hand-off from 7b2f28 (697): the report is `state.md` 697; all three parts read
1. **Copy:** as `../r24-07b2f26/HANDOFF.md` to `/root/w/c26`; `sh ../r24-07b2f26/play26.sh check t6` (`e4225206`), then `sh ../r24-07b2f26/play26.sh t6` (only its s26 and s651 rows are read here), then `sh play28.sh t6` (2 minutes; `/root/w/s28`).
2. **MLB:** `mkdir -p /root/w/oaa`, `../r24-07b2f23/fetch23.sh` (minutes), `python3 -I ../r24-07b2f/join.py`; `pip install scipy pandas`.
3. **Readers** (`python3 -I -W ignore`, seconds): `words.py`, `part1.py`, `part2.py`, `part3.py`; after rows were seen: `after28.py`, `nan28.py`. Output in `out/`. `lib28.py`'s `both()` joins everything.

**Left:** MLB's share of launch 0 to 10 balls the pitcher catches in the air (ours 73 of 100 at 70 mph up); his misplay by launch.
**Trap:** MLB's written place for a ball off the pitcher is where it was picked up, so his hits look wide.
**Trap:** `/root/w/w28.pkl`, `m26.pkl`, `o26-ARM.pkl` are caches.
