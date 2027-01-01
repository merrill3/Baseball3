# Hand-off from 7b2g4d (737): parts 0 to 5 all read; the report is `state.md` 737
1. **MLB:** `sh fetch.sh` (about 90 minutes), `sh totals.sh`. 2. **Ours:** 726's `reccopy.sh`, 728's `see728.sh`, 731's `see731.sh`, then `see737.sh` on `/root/w/rpt`; `sh play.sh check`; `sh play.sh`. 3. **Readers:** `sh all.sh`, then `after.py`, `after2.py` (both chosen after rows were seen); output in `out/`.
**Trap:** `gametest.js`'s 1,000 games average 6.9 innings, so never read a count "a game" from them. **Trap:** a glanced ball's exit speed is written as the bare collision's, without the losses a ball in play pays: `PAID=1` on the bench puts them in.
**Not done:** MLB's wider scatter of turn on deep low balls wasn't tried on the bench; a mend isn't tried; nothing fitted.
