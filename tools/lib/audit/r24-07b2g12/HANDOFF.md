# Hand-off from 7b2g12 (755): all three parts read; the report is `state.md` 755
1. **MLB:** `mkdir -p /root/w; sh ../r24-07b2g4d/fetch.sh && sh ../r24-07b2g4g/misses.sh` (59 files each of balls in play, fouls, misses; about an hour, in the background). 2. **Ours:** `sh ../r24-07b2g4g/copy.sh`, `play.sh check`, `play.sh` (a few minutes). 3. `pip install scipy` if it lacks; `sh all.sh` (under a minute). Output in `out/`; `after.py` was chosen after the rows were seen.
**Caches:** `/root/w/m755.pkl`, `o755.pkl` (`all.sh` clears them).
**Traps:** our missed swings have no recorded direction: `mine()` makes it by the engine's own line (exact on touched balls) with a draw of its own. "Same pitch" cells with direction on top are thin; lone swings in a cell drop out by themselves.
**Not done:** where the bat points on MLB's missed swing isn't defined by Savant as it is for a touched ball, and nothing here tests it; the 754 reader's 3.8 to 3.9 for MLB's spread was not remade by its own way.
