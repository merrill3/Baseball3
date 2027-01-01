# Hand-off from 7b2f36 (705): the report is `state.md` 705; one round played, every item of part 3 read
1. **Copy, from nothing:** as `../r24-07b2f34/HANDOFF.md` to c34, then `sh copy36.sh /root/w/c34 /root/w/c36` (touches `ball.js` only); `arms/*.json` to `/root/w/arms`. `t10n` is `t10` with `BALL.nil` true. `echo 20 > /root/w/acc36.json` (the game's `BALL.accel`, read by `lib36.py`).
2. **MLB:** `../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`.
3. **Seasons:** `sh play36.sh check ARM ..`, `sh play36.sh ARM ..` (631 to 634; files in `/root/w/s31`).
4. **Readers** (`python3 -I -W ignore`, under a minute): `part0.py t10 t10n`, `fit36.py` (writes `arms/t11.json`), `read36.py 1|2|3`, `pool36.py`, `dp36.py`. Output in `out/`.

**Trap:** `/root/w/o36-ARM.pkl` and `proof33.json` are caches: delete them after replaying an arm.
**Trap:** the relay's seconds: PLUS means ours is LATE (`shift` in `lib26.py` adds them to the slack). `read34.py`'s label says "early"; the label is wrong, the numbers aren't.
**Trap:** rows here leave balls caught in the air out of both sides at every speed; 702's and 703's left them in, so levels differ by up to 3.
**Left:** the relay after a carry (.2 to .3 s late); who takes it himself (second too often, short too seldom); first base goes too often; third at third goes there too often; balls over 60 ft from second go too seldom.
