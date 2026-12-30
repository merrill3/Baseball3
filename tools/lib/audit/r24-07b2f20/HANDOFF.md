# Hand-off from 7b2f20 (688): the report is `state.md` 688; one round of two played
1. **Copy:** as `../r24-07b2f19/HANDOFF.md` to `/root/w/c19`, then `sh copy20.sh /root/w/c19 /root/w/c20`. Levers `BALL.push`, `BALL.misplay.C.slow`, `.P.slow`. Arms in `arms/` (copy to `/root/w/arms`). Proof: `out/checksums.txt`.
2. **Seasons:** `sh play20.sh ARM [check]` (631 to 634, about 2 minutes); rows in `/root/w/s20`; link `*.q` and the season folders into `/root/w/s15` for the readers.
3. **Paper:** `PAPER20="$(cat sets.json)" sh play20.sh t3e` (sets: a JSON list of pushes, null first, `{"share":0}` second), then `fit20.py`, `men20.py` (index of the set).
4. **Readers** (`python3 -I -W ignore`): `read20.py ARM ..`, `after20.py`, `../r24-07b2f15/runs15.py`. MLB: `../r24-07b2f16/fetch16.sh`.

**Left:** the four's outs by feet (`play666d.sh` names the old copy: point it at c20 first); chops at -65 to -51; the pick-up's spread; the pitcher's step at 60 mph.
**Trap:** `men20.py` sees only balls under -35.
