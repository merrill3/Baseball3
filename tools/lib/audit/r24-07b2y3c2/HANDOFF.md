# Hand-off from 7b2y3c2 (740): `ERR.drop.outBall` and the thrower's assist are in `js/`, off. All parts done. Report: `state.md` 740
**Arms:** `arms/y5.json` (`98465d0a` seed 7, `2a331326` seed 8), `arms/y5n.json` (`f953c0ae`, `48ff13f4`). 🚩 `y4` is now `76369bac`, seed 8 `1a655c60`: the same games as `d5324dd2`, `eea00dc8` with the thrower's assists in the log (`same740.js`).
From nothing, about an hour: MLB's side and the copies as `../r24-07b2y3b3/HANDOFF.md` 1 (the download one file at a time is 20 minutes of it); `two740.py`, `arm740.py`; `../r24-07b2y3c/build736.py REPO /root/w/c740`, `play736.sh` for the six arms, `read740.py`, `center740.py`; `../r24-07b2y3b3/play735.sh gb|st`, `X=y5 ../r24-07b2y3c/rows736.py gb|st`.
## For the next step
- **Center isn't the ball, it's who stands there:** MLB's center fielders drop 1.80 of 1,000 where the word on their own chances says 2.51; left 3.04 for 2.14; our Hands are the same at all three (`out/center740.txt`).
- Read center back, don't judge it. Starred rows in 740 are near-inputs.
## Traps
- `from shares736 import *` brings its own `H`: set yours after it.
- A waiting loop with `pgrep -f NAME` finds its own shell if NAME is in the same command.
