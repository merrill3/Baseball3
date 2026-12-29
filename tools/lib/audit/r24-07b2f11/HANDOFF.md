# Hand-off from 7b2f11 (664): parts 1 and 2 read; parts 3 and 4 written and NOT run
Stopped by the brief's context line. The scripts of parts 3 and 4 were written before any of their rows were seen and **have never been run**: expect small faults, and pass the checks below before believing a row. Told: `plan.md`.

## From nothing
1. **Savant** (into `/root/w`, never committed, one request at a time, about 100 minutes): the ball-in-play files and the three `sprint-YEAR.csv` as `../r24-07b2f/fetch.sh` and `../r24-07b2f2b/fetch.sh` have them, but with `xargs -P 1`; `python3 -I ../r24-07b2f/prep.py`; the batters' lists (1,969) as `../r24-07b2f9b/fetchb.sh`, also `-P 1`. The fielders' lists (`oaa`, `pos`) aren't needed.
2. From `../r24-07b2f9b`: `join651.py`, then `defl7.py` (both `python3 -I -W ignore`).
3. **Seasons** (four take 1 to 2 minutes): copy the engine to `/root/w/c651` (`git archive HEAD js tools index.html`), `sh ../r24-07b2f10/past.sh /root/w/c651`, `sh copy.sh /root/w/c651`, copy this folder into its `tools/lib/audit/`. `sh play664.sh ARM ARM.json 631 632 633 634` for `like2` and `meas2`, and `like` with `../r24-07b2f9b/like.json`.
   Check: `gametest.js 1000 7` with `hbfw2` and `rec664.js` plays `39096a04`, and its `.f32` is `rec654.js`'s to the byte.

## What is left (from this folder, `python3 -I -W ignore`)
| Part | Run | Check first |
|---|---|---|
| 3, the level by launch | `by11.py LEVEL like like2 meas2` | `like` must give 654's -11.8 (-13.4 -10.2 -11.8); the bands must add to the whole |
| 3, by feet inside launch and speed | `by11.py BANDS like2` | errors by games are in it |
| 3, the liners' height at the man | `high11.py` | worked out by our own flight, so say so |
| 4, the paper against the seasons | `place11b.py CHECK` | the paper's through within about 5 of 1,000 of the seasons', the same man 95 of 100; if not, mend before reading on |
| 4, MLB's place with the four sets of legs | `met11.py MLB` (writes `/root/w/place664.npy` as well; it must print `out/mlb.txt`), then `place11b.py PLACE` | |
| 4, the chance of not holding it | `place11b.py HOLD` | |

## Traps
- **`python3 -I` drops the script's own folder:** each script puts `.` back itself.
- **An infield hit's place in Savant's list isn't to be trusted** (651: a hit is put level with the man; 664: slow ones aren't, hard ones look it). Read the place on outs and errors.
- **Counting Savant's joins:** 291,011 pairs for 654's 291,018 (the lists moved a little since). `defl7.py` is the same to the letter.
- **Places are 15 ft squares:** middles are fair, the 10th and 90th are too wide; ours is put on the same squares.
- `place11.py` leaves out `P0`, `Q0` and `N1`'s changed bounce (`BALL.way.up`): it uses the balls' paths as recorded.
- The levers of the three failed forms: `../r24-07b2f6/arms/P0.json`, `Q0.json`, `../r24-07b2f7/arms/N1.json`.
