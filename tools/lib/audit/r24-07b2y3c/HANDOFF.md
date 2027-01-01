# Hand-off from 7b2y3c (736): `ERR.catch` and `ERR.drop` are in `js/`, null. Parts a, b and c all done. Report: `state.md` 736
**Arms:** `arms/y4.json` (`d5324dd2` seed 7, `eea00dc8` seed 8), `arms/y4n.json` (`80ebc096`).
From nothing, about an hour and a half: MLB's side as `../r24-07b2y3b3/HANDOFF.md` 1; then
1. `python3 -I -W ignore shares736.py` (ours: `joined2` played on a copy), `thin736.py`, `arm736.py` (writes the arms); the arms, `joined2` and `joined2n` into `/root/w/arms`.
2. `python3 build736.py REPO /root/w/c736`, `sh play736.sh joined2 y4 joined2n y4n`, `read736.py`.
3. `../r24-07b2pt1/reccopy.sh /root/w/rpt`; `le4.json` copied to `ljoined2.json`, `ljoined2n.json`, `ly4.json` in the mirror's `r24-07b2u17/arms`; `../r24-07b2y3b3/play735.sh gb|st`, `rows736.py gb`, `st`, `throws736.py`.
## Traps
- 🚩 714's "throw, first" and "throw, pitcher" count the missed catch as the covering man's own throw: use `throws736.py` on any arm with `ERR.catch`.
- 729's `lib729.what()` calls a missed catch "wild": split by who is charged (`by` against `pos`), as `read736.py` does.
- Seeds 7 and 8 of `gametest` gave the same checksums before and after the thin groups were joined: about 170 such throws in 1,000 games, none decided by it. They don't prove those words; `y4n` and the seasons moved.
- The older recorders hang on the comment "A dropped routine fly is an error: ..." in `ball.js`: leave that line as it is.
- 729's drop rows have foul catches under them (35 of 100 caught infield pops); the lever's are fair only.
