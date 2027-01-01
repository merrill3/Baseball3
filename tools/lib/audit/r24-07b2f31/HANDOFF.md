# Hand-off from 7b2f31 (700): the report is `state.md` 700; one round played, all three items of part 3 read
1. **Copy:** as `../r24-07b2f30/HANDOFF.md` to `/root/w/c30`, `sh copy31.sh /root/w/c30 /root/w/c31` (touches `ball.js` and `game.js`); `arms/t8.json` to `/root/w/arms`. `t7bn` is `t7b` with `BALL.nil` true.
2. **Seasons:** `sh play31.sh check ARM ..` (a minute), `sh play31.sh ARM ..` (631 to 634, two minutes or so an arm; files in `/root/w/s31`).
3. **MLB:** `mkdir -p /root/w/oaa`, `../r24-07b2f23/fetch23.sh` (half an hour or more), `python3 -I ../r24-07b2f/join.py`.
4. **Readers** (`python3 -I -W ignore`, seconds): `fit31.py` (writes `arms/t8.json`), `read31.py 1|2|3`, `../r24-07b2f15/runs15.py`, `after31.py` (after rows were seen). Output in `out/`.

**Trap:** a flat failure has code FC with no out: take it out of outs at second by `flat` (`lib31.py` does).
**Trap:** "went" in MLB's rows with second taken holds forces at third and home; ours holds second only.
**Trap:** `/root/w/o26-ARM.pkl` is a cache: delete it after replaying an arm.
**Left:** how well he knows the runner (by sprint: -26.9 for -9.2 under 75); third's choice with second taken; first's step-on-the-bag play; the race's own losses are still singles.
