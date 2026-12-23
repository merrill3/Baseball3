# Making every table again (W = a scratch directory; nothing here writes to js/)
1. `cp -r js tools index.html $W/head` (and `$W/trial`); in `$W/trial`: `patch -p1 < tools/lib/audit/r24-02b/trial.patch`; `../r24a2/salted.sh` on both.
2. Head: `seasons.sh $W/head $W/hs`; `python3 -I engine_prep.py $W/hs $W/eh`.
3. MLB: `bash fetch.sh $W/mlb`; `python3 -I ../r24-02/prep.py YEAR $W/mlb $W/mw` for 2024, 2025, 2026. `python3 -I cols.py $W/hs $W/eh $W/mw > out/cols.txt`.
4. `python3 -I parts.py $W/eh out/head part13` (and `part4`, `part5`); `python3 -I gaps.py out/head $W/eh $W/mw`; `python3 -I fork_ci.py $W/eh $W/mw`.
5. Trial: `python3 -I fit.py $W/trial $W $W/eh mix`, then `... risp --risp` (both read and write `out/levers_*.json`; the patch already holds the `mix` values).
   Seasons end in `$W/mix_s`, `$W/risp_s`; `python3 -I parts.py $W/mix_w out/mix part4`, the same for `risp`; `python3 -I choicefit.py head=out/head mix=out/mix risp=out/risp`; `python3 -I effects.py $W/hs $W/mix_s $W/risp_s $W/mlb` (then the season-time line at the foot of `out/effects.txt`, from `out/timing.log`).
