# Hand-off from 7b2f15 (677): the report is `state.md` 677; two rounds of three played
1. **Copies:** `sh ../r24-07b2f13/copy13.sh /root/w/c651`, `sh ../r24-07b2f14/copy14.sh /root/w/c651`, `sh copy15.sh /root/w/c651 /root/w/c15`. Proof: `gametest.js 1000 7` with `hbfw2` and `rec15.js` plays `39096a04`.
2. **Arms** in `arms/`: `t1a.json` (the part), `t1b.json` (with `BALL.adapt` 0). Copy them to `/root/w/arms`, then `sh play15.sh ARM ..` (four at once, 2 minutes an arm).
3. **MLB:** the bip and sprint loops of `../r24-07b2f13/fetch13.sh` (25 minutes). Its batter pages came at 7 a minute this time (over 4 hours for 1,969): not fetched.
4. **Readers** (`python3 -I -W ignore`, seconds each): `curve15.py ARM ..`, `fit15.py shut [numbers] [clock=.1] [keep] [adapt=0]`, `who15.py hb3 ARM ..`, `runs15.py ARM ..`, and the 55 rows: `sh play666c.sh ARM arms/ARM.json 631 632 633 634`, then `rows15.py ARM`.

**Left:** `BALL.adapt` to be ruled on; the pitcher's balls; soft chops at third; the 55 rows on MLB's own mix (they are moved from 667's printed rows here).
**Trap:** in rec675's rows the base chosen is `base`, and `b` is the bin of the batter's seconds.
