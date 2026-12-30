# Hand-off from 7b2f16 (679): the report is `state.md` 679; one round played, `BALL.adapt` lands on 0
1. **Copy:** as 7b2f15's hand-off (`copy13.sh`, `copy14.sh`, `copy15.sh`); `mkdir -p /root/w/c15/tools/lib/audit/r24-07b2f16` and copy `rec16.js` there. `pip install scipy pandas` first. Proof: `gametest.js 1000 7` with `hbfw2` and `rec16.js` plays `39096a04`; `arms/t1c.json` plays `cfa2be74`.
2. **MLB:** `sh fetch16.sh` (under 10 minutes, one request at a time).
3. **Seasons:** `t1a.json`, `t1b.json` (7b2f15's `arms/`) and `t1c.json` into `/root/w/arms`, then `sh play16.sh ARM ..`.
4. **Readers** (`python3 -I -W ignore`): here `read16.py hb3 t1a t1b t1c` (the three reads), `more16.py` (errors by time, read 1 by man), `fit16.py` (90 seconds; needs `shut`, `t1a`, `t1b`). From `../r24-07b2f15`: `curve15.py`, `who15.py hb3 ..`, `runs15.py`, `rows15.py t1c` (after `play666c.sh`), and `../r24-07b2f16/pool16.py` (`t1b` and `t1c` together).

**Left:** the pitcher (part 3); soft chops, at short as well as third (part 4); double plays by the batter's side; infield hits off balls of 10 degrees and up.
**Traps:** a correction by played arms, cell by cell, bends a fit to the middle of its line (`out/fit16-first.txt`). The pivot man has no `BALL.adapt` in him.
