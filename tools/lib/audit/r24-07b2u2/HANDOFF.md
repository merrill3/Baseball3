# Hand-off from 7b2u2 (Dec 29, 2026): the steal, when we try. Finished: a sheet. Report: `state.md` 659
Seeds 667 to 674 are used (671 to 674 judged, read once). Nothing under `/root/w` survives the machine; `pip install scipy statsmodels`.
1. **MLB:** `../r24-07b2u/HANDOFF.md` steps 1 to 3 (about 3 minutes in all).
2. **Copies, outside the repository:** `sh copy659.sh /root/w/p659 /root/w/r659c` prints the two patched files' hashes and `[14,29]`. `gametest 1000 7` in the plain one with `r24arch/tweak.js`: no levers `7aa3cff8`; `hbfw2` `39096a04`; `arms/when.json` `dab3db07`.
3. **Fit:** `play659.sh` round 1 (`arms/r1.json`), then `rounds.sh DIR REC 1 667 668 669 670`. Tables: `arms/wN.json` (N the round they were made for; `w7` is the arm's).
4. **Judge:** `judge659.sh play`, push, `judge659.sh read` (half a minute). `null614.py` needs three saved reads of `read614.py`.
## Traps
- Eight seasons take about 5 minutes, four at once. Don't wait with `pgrep -f engine-cache` inside a shell whose own line holds those words: it finds itself.
- `arms/r7.json` and `arms/when.json` are the same file.
- To carry it into `js/`: `patch659.py` holds the whole change (one function, one line, one lever); the numbers are in `arms/w7.json`.
