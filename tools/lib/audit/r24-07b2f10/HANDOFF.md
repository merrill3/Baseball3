# Hand-off: the infield's level like for like, as of 654
Read first: `state.md` 654, then `../r24-07b2f9b/HANDOFF.md` and `../r24-07b2f7/HANDOFF.md` (both rebuilds ran from an empty disk in about 25 minutes as written there, but for the three notes below).
1. **The old bench:** `pair.patch`, then `js/core/ball.js` as `scratch-ball.patch` leaves it; `toss.sh` isn't copied into `f7` by `bench.sh`: copy it. The hitters' pages for 2026 need `ctx.py LIST` and `xargs .. fetch.sh _hp < /root/w/hplist`.
2. **Seasons:** `past.sh COPY` puts the counter in a scratch copy, `play654.sh ARM LEVERS SEED ..` plays and writes `.past` beside each. Check: `gametest.js 1000 7` with `hbfw.json` and `rec654.js` plays `8044a012`.
3. **Readers** (`all.sh` runs the older ones): `bench10.py`, `runs10.py` (from `f7`, by `run.py`); `scat10.py MAKE`, `pair10.py PLANT, READ, YEARS`, `split10.py`, `choice10.py`, `pairs10.py`; `glove10.py BANDS, ENDS, SUM, PAST ARM ..`; `chain10.py`, `raw10.py`.

**Traps**
- 🚩 **"Through" is who ended with the ball, on both sides** (`DEFL=1`; `thru` in `glove10.py`). `same.py`, `cause9.py`, `lib66.py` still count MLB's by the first touch.
- 🚩 **MLB's middle infielders stand in a line:** planted groups with their middles spread evenly make a square reader look sound where it isn't. Plant piles.
- 🚩 **By distance from the man, scatter must be alike on both sides** (`like`), and on the bench our line must be smeared as MLB's is.
- "Deflected by" is written on hits only. An out off a man's glove is a chain of three names.
- A lever takes one pair a man, whatever the bases: `meas` holds the infield in and back in its depth.
