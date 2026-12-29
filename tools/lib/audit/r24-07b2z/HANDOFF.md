# Hand-off from 7b2z (Dec 29, 2026): Daring across plays. Report: `state.md` 649
Nothing under `/root/w` survives the machine. Paper only; no seeds touched. Python with `-I -W ignore`; needs numpy, pandas, scikit-learn.
1. **Pitches:** `sh ../r24-07b2o/fetch.sh` (143 files, about 15 minutes). Balls in play: from each file the rows with `type` X, saved as `/root/w/bip/bip-DATE.csv`; **skip files with none**, or a whole column turns to text.
2. **Codes:** clone `chadwickbureau/retrosheet` (sparse, `seasons/2024` to `2026`) to `/home/user/chadwickbureau/retrosheet`; `../r24-07b2o/retro.py FOLDER/seasons`; `who.py FOLDER/seasons`.
3. **Pages:** sprint speeds (`sprint-YEAR.csv`) and running splits (`lb/split-YEAR.csv`), addresses in `../r24-07b2f2b/fetch.sh`; `br2/xb.csv` (`../r24-07b2q7/HANDOFF.md`); leads off second `../r24-07b2q6/fetch641.sh`; leads off first the same address with `target_base=2B`, saved as `lead/lead-YEAR-2B-Hold.html`.
4. **642's plays:** `../r24-07b2q4/mlb639.py`, `bunts.py`, `../r24-07b2q6/codes641.py`, then `ground.py` (must say 5,474 and 8.7).
5. `chances.py`, `expect.py`, `ctl.py`, `sizes.py`, `meas.py`, `links.py`, `factor.py`, `clubs.py`, `partial.py`, `missing.py`, `outs.py`: about a minute at most each.
## Traps
- `expect.py` sets one thread a process; without that it takes many minutes.
- Savant's game numbers aren't in order of days, nor are Retrosheet's rows across clubs. Sort by date for anything "next".
- Savant's extra-base runs hold the same plays as the leans on hits: use another season's.
- Runners are Savant's numbers under `/root/w` only; `out/` holds counts.
