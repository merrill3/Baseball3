# Hand-off from 7b2x (Dec 29, 2026): doubled off after a catch. Report: `state.md` 644
Nothing under `/root/w` survives the machine. From nothing about 10 minutes. From this folder:
```
sh ../r24-07b2f/fetch.sh bip                      # Savant, balls in play, 59 files (not the 143 files of every pitch)
S=https://baseballsavant.mlb.com; for y in 2024 2025 2026; do curl -sL -m 90 -A Mozilla/5.0 -o /root/w/sprint-$y.csv "$S/leaderboard/sprint_speed?min_season=$y&max_season=$y&position=&team=&min=0&csv=true"; done
sh ../r24-07b2r/fetch49.sh                        # Savant's leads
# the codes: chadwickbureau/retrosheet into /root/w/rs/r: clone --depth 1 --filter=blob:none --no-checkout; sparse-checkout set --no-cone seasons/2024 seasons/2025 seasons/2026; checkout (a full clone stalls)
python3 -I -W ignore ../r24-07b2o/retro.py /root/w/rs/r/seasons
R=/home/user/Baseball3; python3 build644.py $R /root/w/copy644
sh play644.sh /root/w/copy644 /root/w/r644 hbfw ../r24-07b2w/arms/hbfw.json 631 632 633 634
for s in mlb644 base644 part2 part2b part3 going going2 reader paper cells ev; do python3 -I -W ignore $s.py > out/$s.txt; done   # base644 goes to out/base.txt
```
**Proof:** `gametest 1000 7` with `hbfw`: `8044a012` on the repository, on the copy, and on the copy with the recorder writing.
## Traps
- **`>` before the last letter of Retrosheet's pitch string is the runner going on that pitch.** It says that somebody goes, not who: read it for the man on first (with second taken both go), or for the man on second alone. On a full count with one out it probably misses some (22 to 29 of 100 marked; first to third says 58, give or take 9).
- "Lines into a force out" is a ball that wasn't held: the batter is on first. Not a caught ball.
- The words' and the codes' "doubled off" are one scorer's count, not two.
- `reader.py` failed its control twice (`out/reader-first.txt`, `out/reader.txt`). It never read MLB. Don't loosen the gate.
