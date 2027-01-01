# Hand-off from 7b2f54 (723): every part read. The report is `state.md` 723
1. **Copy:** the chain as `../r24-07b2f49/HANDOFF.md` to c49 (under a minute), `arms/*.json` to `/root/w/arms`, each with a null copy (`"BALL.nil": true`, name + `n`).
2. **MLB:** `mkdir -p /root/w/oaa /root/w/arms`, `sh ../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`. The positioning pages aren't needed.
3. **Play:** `SEEDS="631 632 633 634" sh ../r24-07b2f50/play50.sh t16f k50 k75 k150 t16fn k50n k75n k150n off offn` (its speed recorder is needed by the guards). It links the files where older readers look only when ALL arms are done.
4. **Readers** (`python3 -I -W ignore`): `proof54.py`, `part1ab.py` (every tracked play), `low1b.py` (writes `out/rule.json`, the rule used; run it AFTER `part1ab.py`, which writes the older one), `part1c.py`, `part1d.py`, `part2.py`, `runs54.py`; 722's `other50.py t16f t16f K K _54K` and `KD=3 KF=2 read50.py t16f t16fn K Kn rows54_K` (they write in `../r24-07b2f50/out`; move to `out/`), then `over90.py`, `moves.py`.
**Trap:** `read50.py` prints a verdict line; here it means nothing.
**Not done:** why deep pick-ups stay hits in ours (slow after the pick-up, or balls barely reached); `keepOn`; any setting between the three.
