# Hand-off from 7b2y3b3 (735): errors on hits, judged: PASS. All parts done. Report: `state.md` 735
Seasons 691 to 694 are now SPENT (`joined`, `joinedn`, `y3`, `y3n`).
From nothing, about an hour and a quarter, most of it the plays (40 runs of a season):
1. `sh sums.sh`. MLB: `../r24-07b2pt2/mirror.sh`, `fetch727.sh`; Retrosheet's clone (`../r24-07b2y/HANDOFF.md`), `mkdir /root/w/tool`, `../r24-07b2o/retro.py`, `../r24-07b2y3a/mlb729.py`, `pip install scipy`, `r24-07b2f/join.py` in the mirror.
2. The two copies: `../r24-07b2pt1/reccopy.sh /root/w/rpt`; `../r24-07b2y/build645.py REPO /root/w/c733` with `rec730.js` put in. Arms into `/root/w/arms`; `le4.json` copied to `ly3.json` in the mirror's `r24-07b2u17/arms`.
3. `SEEDS=".." sh play735.sh hit|gb|st ARM ..`; then, one at a time, `read735.py`, `rows735.py gb`, `rows735.py st` (their heads say how).
## Traps
- `rows735.py` deletes our packed rows first: `o26`, `o36`, `o37`, `f48`, `t50` are named by arm, not by season, and would give the old seasons' rows back.
- `rows733.py` takes `joined` from 727's table (631 to 634): never use it on other seasons.
- A row at 2.0 errors may fall either side when a table of two decimals is used.
