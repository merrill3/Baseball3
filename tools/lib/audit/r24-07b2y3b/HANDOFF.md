# Hand-off from 7b2y3b (730): errors on hits are in `js/` behind `ERR.onHit`, null. Parts a and b whole, part c all but its last line. Report: `state.md` 730
**Arm:** `arms/y1.json` (`joined` plus `ERR.onHit`), checksum `0d97823c`; off `7aa3cff8`, joined `6f906e00`, joined's null copy `651fe5b8`.
From nothing, about 15 minutes:
1. MLB: the fetch of `../r24-07b2y3a/HANDOFF.md` 1, `bip` only (no `oaa`), the sprint files, Retrosheet's clone, `retro.py`, `mlb729.py`. Then `python3 -I -W ignore shares.py > out/shares.txt` (six seconds; also writes the arm).
2. Ours: `sh build730.sh` (copy and checksums), `sh play730.sh` (y1 and joined on 631 to 634, about five minutes), `python3 -I -W ignore read730.py > out/read730.txt`.
## Not done (a fresh session)
- **How many of the ground ball's 75 rows and the steal's 30 move past two errors against `joined`, with the null pair's count.** Nothing was played or read for it. The way is `../r24-07b2pt1/HANDOFF.md` "Not done": the recorder copy `reccopy.sh`, a copy of `play50.sh` with `C=/root/w/rpt`, `play670.sh`, then copies of `read50.py` and `read684.py`. Arms `y1`, `joined`, `joinedn`. 🚩 `recorders.patch` may stop on the new `ball.js`; whether it does wasn't tried.
## Traps
- `read730.py` points `lib729.ours` at `/root/w/r730` and deletes its packed rows each time; don't run it beside 729's readers.
- An error on a hit now carries `n` (each mover's own bases, in the order of `r`) and `k` (misplay or throw). `bases` is only the largest of `n`.
