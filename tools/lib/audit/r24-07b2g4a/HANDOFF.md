# Hand-off from 7b2g4a (728): all six parts read; the report is `state.md` 728
1. **MLB:** `sh fetch.sh` (one request at a time, 59 + 90 files into `/root/w`), then `python3 -I ../r24-07b2f/join.py`. Needs pandas and scipy.
2. **Ours:** `sh ../r24-07b2pt1/reccopy.sh /root/w/rpt && sh see728.sh /root/w/rpt`, `sh play.sh check` (`7aa3cff8`, `6f906e00`), `sh play.sh` (631 to 634, `joined`).
3. **Readers** (`python3 -I -W ignore`): `proof.py`, `part123.py`, `part46.py`, `part5.py`, `groups5.py`, `after.py`; output in `out/`. `tie610.py` also wants `/root/w/o-first.pkl` (`ours()` pickled from an earlier play, only to show the rows repeat): drop its first two lines without it.
**Traps:** `rec48.js` writes another `.q` and `.f32` than `rec21.js`, so `part3.py` of 7b2f23 can't read it. Don't read season files while `play.sh` runs. Written marks overstate the missing balls up the middle: use `groups5.py`. `after.py` part d leaves out balls glanced back: `tie610.py` is the right cut.
**Not done:** MLB's fouls were not fetched, so MLB's topped share under 0 and -10 among all touched balls is missing.
