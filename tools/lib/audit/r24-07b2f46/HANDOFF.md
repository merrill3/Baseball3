# Hand-off from 7b2f46 (715): parts 1, 2 and 3 read; the fit trips the stop rule; nothing played. The report is `state.md` 715
1. **Copy, from nothing:** the chain as `../r24-07b2f44/HANDOFF.md` to c44, then `sh copy46.sh /root/w/c44 /root/w/c46` (adds a recorder, S46; no lever, no draw).
2. **MLB:** `sh fetch46.sh` (balls in play only, a minute or two), `sh ../r24-07b2f44/splits.sh`, Savant's 2025 sprint page to `/root/w/sprint-2025.csv`, `python3 -I ../r24-07b2f44/splits44.py`, `python3 -I -W ignore ../r24-07b2f41/mlb41.py`.
3. **Seasons:** `sh play46.sh check none t13 t14`, `sh play46.sh t14`.
4. **Readers** (`python3 -I -W ignore`, seconds; output in `out/`): `part1.py` (MLB), `part2.py` (paper B's table, the ball's parts), `part3.py` (the fit).

**Trap:** every paper chance is one runner ALONE. MLB's fielder can double off only one of several: with second or third taken too, a base's rate falls for that reason (first: 30.3 with second empty, 9.4 taken).
**Trap:** `/root/w/m44.pkl`, `proof46.json` are caches. 713's `proof()` wants all three sprint pages; `proof46()` doesn't.
**Not done:** part 4 (only if the split didn't show); the fit to MLB's seconds worked out to the fielder's mark; why the man on second is still doubled off too often; how near second our covering man stands against MLB's.
