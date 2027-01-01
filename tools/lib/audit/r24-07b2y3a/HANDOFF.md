# Hand-off from 7b2y3a (729): all six parts read. Report: `state.md` 729
From nothing, about 25 minutes, nearly all of it the fetch one request at a time:
1. `mkdir -p /root/w/bip /root/w/oaa /root/w/arms /root/w/rs`; a copy of `../r24-07b2f/fetch.sh` **named `fetch.sh`** (it calls itself by name) with `xargs -P 6` made `-P 1`: `bip`, then `oaa`. Sprint files and Retrosheet's clone as `../r24-07b2y/HANDOFF.md`.
2. `sh build729.sh` (copy and checksums), `sh play729.sh` (eight seasons, about four minutes), `python3 -I -W ignore ../r24-07b2o/retro.py /root/w/rs/r/seasons`, `sh run.sh 1 3 5 2`.
## Traps
- Packed rows: `/root/w/m729.pkl`, `o729-*.pkl`. Delete them after a change to `lib729.py`, or if a fetch was not whole.
- `joined` splits an error on a man ahead into `feed`; MLB's sit inside fumble and wild throw. Compare by `b1` (MLB) against `feed` or `b > 1` (ours).
- 645's `lib645.py ours()` expects 58 levers and today's fumble: don't use it on `joined`.
## Not done
Hang time and the sun (no field for either); MLB's man-ahead errors by base and kind; bases given on steal throws; how often MLB's infielder throws on an infield hit (no source found); our count of interference.
