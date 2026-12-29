# Hand-off from 7b2y (Dec 29, 2026): the errors' shape. Report: `state.md` 645
Nothing under `/root/w` survives the machine. From nothing about 15 minutes, most of it the fetch. From this folder:
```
pip install scipy statsmodels
sh ../r24-07b2f/fetch.sh bip oaa                  # Savant: balls in play (59 files), tracked plays (90)
S=https://baseballsavant.mlb.com; for y in 2024 2025 2026; do curl -sL -m 90 -A Mozilla/5.0 -o /root/w/sprint-$y.csv "$S/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"; done
# the codes: chadwickbureau/retrosheet into /root/w/rs/r: clone --depth 1 --filter=blob:none --no-checkout; sparse-checkout set --no-cone seasons/2024 seasons/2025 seasons/2026; checkout
python3 -I -W ignore ../r24-07b2o/retro.py /root/w/rs/r/seasons
python3 build645.py /home/user/Baseball3 /root/w/copy645
sh play645.sh /root/w/copy645 /root/w/r645 hbfw ../r24-07b2w/arms/hbfw.json 631 632 633 634
for s in mlb645 phrases645 join645 part2a part2b part2c part2d part2e paper; do python3 -I -W ignore $s.py > out/$s.txt; done
```
**Proof:** `gametest 1000 7` with the arm: `8044a012` on the repository, the copy, and the copy with `rec645.js` writing. The recorder stops the run if a lever isn't in the game.
## Traps
- 🚩 **A fielder's choice with an error is a fumble or a wild throw with a force on.** Count errors by outs lost, not by the batter's line.
- `lib645.py` keeps `m645p.pkl` and `o645p.pkl`: delete them after a change to `mlb()` or `ours()`.
- `w` in the MLB rows is the run price; the join's weight is `wt`.
- Seeds aren't seasons in a row: a year-on correlation means nothing for ours.
- Savant's tracked plays keep errors, outs and hits at different rates: weigh them back.
- Savant doesn't say when a throw got nobody.
