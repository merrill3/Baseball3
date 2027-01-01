# Hand-off from 7b2f37 (706): the report is `state.md` 706; one round played, every item of part 3 read
1. **Copy, from nothing:** as `../r24-07b2f36/HANDOFF.md` to c36, then `sh copy37.sh /root/w/c36 /root/w/c37` (touches `ball.js` only); `arms/*.json` to `/root/w/arms`. `t11n` is `t11` with `BALL.nil` true.
2. **MLB:** `../r24-07b2f23/fetch23.sh` (about twenty minutes with the join), `python3 -I ../r24-07b2f/join.py`.
3. **Seasons:** `sh play37.sh check ARM ..`, `sh play37.sh ARM ..` (631 to 634, two minutes an arm; files in `/root/w/s31`). Replay `t11` and `t11n` here: the paper needs rec37's rows.
4. **Readers** (`python3 -I -W ignore`, under a minute): `part0.py t11 t11n`, `fit37.py` (writes `arms/t12.json`; with arms named it only prints), `pool37.py`, `read37.py 1|2|3|4`, `dp37.py`, `gone37.py`. Output in `out/`.

**Trap:** `/root/w/o36-ARM.pkl`, `o37-ARM.pkl` and `proof33.json` are caches: delete them after replaying an arm.
**Trap:** the rule can't change who is gone; "gone" rows are no test of it.
**Left:** the turn without the rule (on paper only); the slow balls near the bag; the fed relay, .10 to .15 s early; the four's double plays +2.8.
<<<<<<< HEAD
=======

## Round two (706b)
`fit37b.py` (writes `arms/t12b.json`), `sh play37.sh t12b`, then `NEW=t12b` before `read37.py`, `dp37.py` (output `out/b-*`). Both rounds are used. **Left:** second's double plays near the bag (his share wants a slow turn, his double plays a quick one; a flip by man not tried); first base's surplus.
>>>>>>> fd861c23be1a6306c9ca3f5fdd52b8cd40aa3f98
