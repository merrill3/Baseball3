# Hand-off from 7b2g4f (750): parts 0 to 4 all read; the report is `state.md` 750
1. MLB: `mkdir -p /root/w; sh ../r24-07b2g4d/fetch.sh` (in the background). 2. Ours: 749's `copy.sh`, `play.sh check`, `play.sh`. 3. `pip install scipy`, then `sh all.sh` (half a minute), then `after.py` (chosen after rows were seen). Output in `out/`.
**Traps:** the tables are kept in `/root/w/m750.pkl` and `o749.pkl`: delete them after a new fetch or play. 737's folder also has a `part1.py` and `part2.py`: load by path. MLB's foul file has no caught foul flies; our route 7 does.
**Not done:** whether MLB's fouls' flat exit speed on slow swings is real or Savant's reading; strikes on our side (not recorded).
