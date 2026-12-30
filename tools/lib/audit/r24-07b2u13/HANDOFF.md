# Hand-off from 7b2u13 (Dec 30, 2026): one round of three played and read; stopped by the context rule. Report: `state.md` 676. Seeds 683 to 686 NOT played
Nothing under `/root/w` survives the machine; `pip install scipy pandas`.
1. **Copies:** `sh copy676.sh /root/w/p676 /root/w/r676c` (hashes `out/patched.txt`); proof `sh prove676.sh /root/w/p676` (nine old checksums, `out/prove.txt`; `e1` is `18f70575`).
2. **Savant** (names: outside the repository): `../r24-07b2u12/HANDOFF.md`, step 2, then `sprint-YEAR.csv` (`../r24-07b2r8/HANDOFF.md`, step 3). `python3 -W ignore mlb676.py > out/mlb676.txt`.
3. **Base seasons** (13 minutes): `sh ../r24-07b2u8/play670.sh /root/w/r668 /root/w/r670c "C4.json WHO.json" 675 .. 682` (`c4` in `../r24-07b2u9/arms`, `who` in `../r24-07b2u4/arms`).
4. **A round** (background, about 15 minutes): `sh round676.sh c4 e2 .602` fits from `c4`, plays, reads. `.602` is the share of goes that become tries: fixed, don't refit it.
**What to change for round 2 (proposed, not run):** hold `feet` (the lead's weight) near .65 in `fit676.py`'s `P1` (bounds), or give the fit the `share` row as its aim: the listed aims don't pin it and it ran to 1.14. If the ball held by the catcher is allowed, see 676.
**Traps:** the lists' own sprint speed reads .2 ft/s above the season leaderboard's: use one for tries and chances alike (`speed()`). `new674.py` caches `ot-*.pk`, `*.t671`, `*.671.json` beside the seasons.
