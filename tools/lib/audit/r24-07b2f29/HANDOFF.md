# Hand-off from 7b2f29 (698): the report is `state.md` 698; one round played, part 3 items 1 and 2 read
1. **Copy:** as `../r24-07b2f26/HANDOFF.md` to `/root/w/c26`, `sh copy29.sh /root/w/c26 /root/w/c29`; `arms/t7.json` to `/root/w/arms`. `sh play29.sh check ARM ..` (a minute; `out/checksums.txt`), `sh play29.sh ARM` (631 to 634, about 8 minutes).
2. **MLB:** as `../r24-07b2f28/HANDOFF.md`.
3. **Readers** (`python3 -I -W ignore`): `fit29.py` (writes `arms/t7.json`), `read29.py t6 t7`; after rows were seen: `after29.py`, `sh probe29.sh ARM` (1,000 games, no season). Output in `out/`.

**Not read:** part 3 items 3 and 4: the four's by-the-bat rows, all hits on low balls, line drives caught by all, where his missed liners go through the middle, runs, all beside the null pair (`t5`, `t5n`).
**Open:** the way an uncaught level ball goes (698, "For you to rule on" 1).
**Trap:** `/root/w/w28.pkl`, `m26.pkl`, `o26-ARM.pkl` are caches: delete `o26-ARM.pkl` after replaying an arm.
