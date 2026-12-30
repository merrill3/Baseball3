# Hand-off from 7b2f14 (675): all three parts read; the report is `state.md` 675
1. `sh ../r24-07b2f13/copy13.sh /root/w/c651`, then `sh copy14.sh /root/w/c651` (the recorder's marks, and both arms' levers in `/root/w/arms`). Proof: `gametest.js 1000 7` with `hbfw2` and `rec675.js` plays `39096a04`.
2. `sh play675.sh hb3`, `sh play675.sh shut` (four at once, about 2 minutes each).
3. `python3 -I -W ignore part1.py ARM`, `part2.py ARM`, `part3.py` (seconds each; outputs in `out/`). No Savant data is needed: MLB's side is `../r24arch/out/test27.txt` and 667's printed rows.

**Trap:** MLB's table goes by first touch. Ours doesn't say whether a ball "by the glove" was touched; read (a), (b) and (c) side by side.
