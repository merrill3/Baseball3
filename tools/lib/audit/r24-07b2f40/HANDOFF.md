# Hand-off from 7b2f40 (709): `t14` (`6b9d2de7`) played once on 631 to 634, all of part 3 read. The report is `state.md` 709
1. **Copy, from nothing:** the chain as `../r24-07b2f37/HANDOFF.md` and `../r24-07b2f38b/HANDOFF.md` to c38, then `sh copy40.sh /root/w/c38 /root/w/c40` (touches `ball.js` only); `arms/t14.json` to `/root/w/arms`. `t13n` is `t13` with `"BALL.nil": true`.
2. **MLB:** `sh ../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py` (minutes this time); `pip install scipy pandas`.
3. **Seasons:** `sh play40.sh check ARM ..`, `sh play40.sh t13 t13n t14` (c40, `rec40.js`; files in `/root/w/s31`).
4. **Readers** (`python3 -I -W ignore`, under a minute each; output in `out/`): `fit40.py t13` (the replay's check, the three forms), `read40.py 1|2|3 t14`.

**Trap:** `fit40.py`'s check holds at `t13`'s levers only. **Trap:** `/root/w/o3*-ARM.pkl` and `proof33.json` are caches: delete them after replaying an arm.
**For the port:** the tag as third out must set `runsCount` (a man who scored first counts); no wild throw on the new play, since the checker forbids an error on a groundout.
**Left:** soft balls and 30 to 45 ft (he feeds where MLB's man runs to the bag himself); first and second taken.
