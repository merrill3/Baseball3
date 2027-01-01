# Hand-off from 7b2f51 (719): parts 1, 2, 3 done on paper; PART 4 NOT STARTED. The report is `state.md` 719
1. **Copy and season files:** as `../r24-07b2f47/HANDOFF.md` to c47 (the whole chain took under a minute), `sh ../r24-07b2f47/play47.sh check off t15`, `sh ../r24-07b2f47/play47.sh t15` (about six minutes here with the join running beside it).
2. **MLB:** `mkdir -p /root/w/oaa /root/w/arms`, `sh ../r24-07b2f23/fetch23.sh`, `python3 -I ../r24-07b2f/join.py`; `pip install scipy pandas`; `echo 20 > /root/w/acc36.json`.
3. **Readers** (`python3 -I -W ignore`, half a minute): `part1.py` (`out/part1.txt`), `fit51.py` (`out/fit.txt`; the paper is `near51` in `lib51.py`).

**Trap:** the feet bands are blurred: ours are put on MLB's written 15 ft squares, so balls truly inside 22 ft sit in the 22 to 30 row (152 of ours there were carried), and a few past 30.
**Trap:** `near51` takes `g=None` as today's floor of 1.07; any number means the straight line, or with `LEVEL=1` in front of `fit51.py` the architect's one level (`out/fit-level.txt`).

## Not done
- **Part 4, all of it:** a (lefties by fielder), b (the hole side at 30 to 45 ft), c (the runner's speed). Rules in `plan.md`. `lib24.py`'s `spots()` gives each man's mean standing bearing by batter's side, both clubs, for b.
- **Which half does the work:** the quicker turns with today's flip, and the new flip with today's turns, each alone (`near51` takes both as it stands).
- **Why ours has more balls very near second** (719, for you 4).
