# Hand-off from 7b2q6 (Dec 29, 2026): the man on second on a grounder. Report: `state.md` 641
Nothing under `/root/w` survives the machine. From nothing about 35 minutes, most of it seasons.
1. **MLB:** `../r24-07b2q4/HANDOFF.md` steps 1 (`fetch.sh`, `mlb639.py`) and 2 (`retro.py`, `bunts.py`); `../r24-07b2f2b/fetch.sh` (sprint speeds); `mkdir /root/w9`, `../r24-07b2q/low623.py`, copy its `lowc623.pkl` to `/root/w/lowc640.pkl`; `sh fetch641.sh` (leads off second); `codes641.py`.
2. **Scratch copy:** the same hand-off's step 4, then `build640.py`, `build641.py`; copy `rec641.js` into its `r24-07b2q6`. Proof: off `7aa3cff8`, `hbfw` `8044a012`.
3. **Seasons for the reader:** `sh play641.sh /root/w/n641 ARM FILE 631 632 633 634` for `hbfw`, `nearR`, `near`, `nearD` (about 3 minutes an arm).
4. `ctl641.py` (writes `H641.pkl`), `curve641.py`, `mend641.py`, `read641.py`, in that order; `ours641.py` needs only `hbfw`. Set `OPENBLAS_NUM_THREADS=1`. Each under a minute.
5. **Candidate:** `build641b.py COPY`, `arm641.py`; proof `second` `c5545a15`. `../r24-07b2q4/play639c.sh /root/w/r641 ARM FILE SEEDS`; `../r24-07b2q4/ours639.py` for both arms; `beside641.py SEEDS`, `gates641.py SEEDS`, `bydir641.py` (its seeds are the build's: run `ours639.py` on those first).

## Traps
- **`r24-07b2q4/lib640.py`'s `ours()` writes the seed over the ball's y.** Use `lib641.load` and `noisy`.
- `ev` is the exit speed; Retrosheet's code is `cd`.
- An out at third isn't always a throw at him: `codes641.how` tells the infielder's own play from a rundown and the throw across.
- **Seeds:** 631 to 642 are all opened.
