# Hand-off from 7b2y3b2 (733): errors on hits with three more words of `ERR.onHit` (`tossOn`, `missBall`, `infOn`), still null in the game. All parts done. Report: `state.md` 733
**Arms:** `arms/y2.json` (`954ebf17`), `arms/y2n.json` (its null copy, `BALL.nil`). Off `7aa3cff8`, joined `6f906e00`, y1 `0d97823c`.
From nothing, about 40 minutes, half of it the fetch:
1. MLB as `../r24-07b2y3b/HANDOFF.md` 1, then `python3 -I -W ignore shares2.py > out/shares2.txt` (also writes the arms).
2. Ours: the copy in `play733.sh`'s head, `sh play733.sh joined y1 joinedn y2 y2n`, `python3 -I -W ignore read733.py > out/read733.txt`.
3. The 75 and the 30: `../r24-07b2pt2/mirror.sh`, `fetch727.sh`, `../r24-07b2pt1/reccopy.sh /root/w/rpt`, `pip install scipy`, `r24-07b2f/join.py` in the mirror, `play727.sh gb y2`, `le4.json` copied to `ly2.json` in the mirror's `r24-07b2u17/arms`, `play727.sh st y2`, then `rows733.py gb`, `st`, `words733.py` into `out/rows733.txt`.
## Traps
- The 75 rows' "errors by words, kinds ours makes" takes ours on hits and not MLB's: use `words733.py` for any arm with `ERR.onHit`.
- `read733.py` and 729's and 730's readers share `/root/w/o729-*.pkl`: one at a time.
- "Fly 11.3 of 1,000" is misplays and throws together; misplays alone are 6.9.
## Weakest piece
`infOn` stands on 2.2 errors. Leaving the word out is enough to drop it.
