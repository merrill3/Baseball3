# Hand-off from 7b2f38 (707): part 0 done; no lever built, no season read
1. **Copy:** as `../r24-07b2f37/HANDOFF.md` to c37 (it worked from nothing). `t12bn` is `t12b` with `BALL.nil` true (make it from `t12b.json`).
2. **MLB:** `../r24-07b2f23/fetch23.sh`, `../r24-07b2f/join.py`; then `python3 -I -W ignore part0.py` and `part0b.py` (output in `out/`). `lib38.py` holds the flags by man.
3. **Seasons:** `sh ../r24-07b2f37/play37.sh t12b t12bn` was started; its rows were not read.

**Trap:** `../r24-07b2f37/read37.py`, `dp37.py` and `gone37.py` were merged with conflict markers in them and don't run: keep the lower half (`NEW=`) of each.
**Trap:** `gamecheck.js` line 136 (see `plan.md`, conflict 2).
**Trap:** our readers call a play "went" when its code isn't an error's: if the failure is ever coded `E`, it leaves "went".
**Not done:** `copy38.sh`, `rec38.js`, pinning `fail` and `failP`, arm `t13`, all of part 3.
