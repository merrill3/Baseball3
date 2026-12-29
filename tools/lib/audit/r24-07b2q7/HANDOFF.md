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
