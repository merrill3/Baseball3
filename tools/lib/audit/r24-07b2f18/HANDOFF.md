# Hand-off from 7b2f18 (683): stopped after part 1; no round played, no lever added
1. **Copy:** as `../r24-07b2f17/HANDOFF.md` to `/root/w/c17`, then `sh copy18.sh /root/w/c17 /root/w/c18` (it only shows the recorder `infieldStop`). Proof: `sh check18.sh`, `out/checksums.txt`.
2. **Paper by the game's own rule:** `t3e.json` as `/root/w/arms/t3eq.json`; `PAPER18='[[late, side, yield, first step added], ..]' sh play18.sh t3eq` (2 to 3 minutes), then `paper18.py t3eq "$PAPER18"`. It plays `t3e` and asks who would have each ball under every set.
3. **MLB:** `../r24-07b2f16/fetch16.sh` (15 minutes) and the infield plays (`../r24-07b2f/fetch.sh _oaa YEAR TEAM`, 90 files, 4 minutes one at a time), then `../r24-07b2f/join.py`.
4. **Readers** (`python3 -I -W ignore`; NSET is how many sets were asked): `where18.py`, `why18.py`, `track18.py`, `check18.py`, each `ARM NSET`.

**Trap:** Savant writes an infielder's ball where the man stands (631a). `where18.py`'s and `why18.py`'s counts of *balls near the middle* are as written, so too low for MLB; use `track18.py`'s.
**Trap:** `out/where.txt` was made before rec18.js had its last two columns; the readers now want them.
