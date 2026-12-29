# Hand-off from 7b2q7 (Dec 29, 2026): the man on second by where the ball goes. Report: `state.md` 642
Nothing under `/root/w` survives the machine.
1. **MLB:** `../r24-07b2q6/HANDOFF.md` step 1, without `starts639.py` and `join.py` (not needed here). One more page: Savant's baserunning run value, split by season, every runner, as `/root/w/br2/xb.csv` (the address: leaderboard/baserunning-run-value, `split=yes&n=0&type=Run&csv=true`, 2024 to 2026).
2. `runners642.py`, `whose642.py`, `fielder642.py`, `habit642.py` (writes `habit642.json`): seconds each.
3. **The reader:** the same hand-off's steps 2 to 4 up to `curve641.py` (16 seasons), then `look642.py`, `paper642.py`, `clock642.py`.
4. **Scratch copy:** copy `/root/w/c639` (with `build641b.py` in it) to `/root/w/c642`, `build642.py /root/w/c642`, `rec642.js` into its `r24-07b2q7`. `arm642.py`. Proof, `gametest 1000 7`: off `7aa3cff8`, `hbfw` `8044a012`, `second2` `2e192668`, `second2s` `a117a4ae`, `second2a` `9a1f1f51`, `second2n` `cf18c7d9`.
5. `sh play642.sh /root/w/r642 ARM FILE SEEDS`; `../r24-07b2q4/ours639.py ARM FILES.ev` for `hbfw` and each arm; `beside642.py ARM,ARM SEEDS`; `gates642.py ARM SEEDS`.
**Seeds:** 643 to 650 are all opened.
## Traps
- Don't change `/root/w/c639` while its seasons play: each seed starts its own process and reads `js/` afresh.
- The failed throw is counted as a scorer would (the batter would have been out at first); `beside642.py` prints the others beside it.
- 641's "9" throws that got nobody leave out the choices with an error; the gate's 21 have them in.
## From nothing to the arms' plays, one list (from this folder; MLB's data isn't needed: the arms are in `arms/`)
```
A=..; C=/root/w/c642; mkdir -p /root/w
sh $A/r24-07b2r5/copy75.sh $C; python3 -I $A/r24-07b2q/build98.py $C
for b in r24-07b2q4/build639 r24-07b2q4/build640 r24-07b2q6/build641 r24-07b2q6/build641b r24-07b2q7/build642; do python3 -I $A/$b.py $C; done
for f in r24-07b2q/rec623.js r24-07b2o/rec637.js r24-07b2q4/rec639.js r24-07b2q7/rec642.js; do mkdir -p $C/tools/lib/audit/$(dirname $f); cp $A/$f $C/tools/lib/audit/$f; done
ln -sfn $C /root/w/copy623; node $A/r24-07b2f2-turn/parks.js $C > /root/w/outparks
(cd $C; LEVERS="$(cat /home/user/Baseball3/tools/lib/audit/r24-07b2q7/arms/second2.json)" B3_TWEAK=$PWD/tools/lib/audit/r24arch/tweak.js node tools/gametest.js 1000 7)   # 2e192668
sh play642.sh /root/w/r642 second2 arms/second2.json SEEDS      # about 3 minutes for four; the log is .ev, each man not forced .nf (rec642.js's first lines name the columns)
```
- `/root/w/c639` for the reader's seasons (step 3) is the same list to `build641b`, with `rec641.js` and `rec640.js` copied too.
- The extra-bases page (`whose642.py`, `habit642.py`): `https://baseballsavant.mlb.com/leaderboard/baserunning-run-value?game_type=Regular&season_start=2024&season_end=2026&sortColumn=runner_runs_XB&sortDirection=desc&split=yes&n=0&team=&type=Run&with_team_only=1&csv=true`
- The clock at short: `out/clock.txt` (seconds from `m641.pkl`'s `f`, which `curve641.py` writes); `clock642.py` has the paper way to carry it over.
