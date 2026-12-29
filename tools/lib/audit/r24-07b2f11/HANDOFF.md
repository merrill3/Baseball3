# Hand-off from 7b2f11 (664) and 7b2f11b (665): all four parts read
Everything is run; `state.md` 665 has the rows and the checks. Outputs: `out/*665.txt` (`like2` unless named `-meas`).

## From nothing
1. **Savant** (into `/root/w`, never committed, one request at a time, about 100 minutes): the ball-in-play files and the three `sprint-YEAR.csv` as `../r24-07b2f/fetch.sh` and `../r24-07b2f2b/fetch.sh` have them, but with `xargs -P 1`; `python3 -I ../r24-07b2f/prep.py`; the batters' lists (1,969) as `../r24-07b2f9b/fetchb.sh`, also `-P 1`. The fielders' lists (`oaa`, `pos`) aren't needed.
2. From `../r24-07b2f9b`: `join651.py`, then `defl7.py` (both `python3 -I -W ignore`).
3. **Seasons** (four take 1 to 2 minutes): copy the engine to `/root/w/c651` (`git archive HEAD js tools index.html`), `sh ../r24-07b2f10/past.sh /root/w/c651`, `sh copy.sh /root/w/c651`, copy this folder into its `tools/lib/audit/`. `sh play664.sh ARM ARM.json 631 632 633 634` for `like2` and `meas2`, and `like` with `../r24-07b2f9b/like.json`.
   Check: `gametest.js 1000 7` with `hbfw2` and `rec664.js` plays `39096a04`, and its `.f32` is `rec654.js`'s to the byte.

## Readers (from this folder, `python3 -I -W ignore`)
| Part | Run | Its check |
|---|---|---|
| 3 | `by11.py LEVEL like like2 meas2`; `by11.py BANDS like2` (or `meas2`); `high11.py` | `like` -11.9, `meas2` -21.8 |
| 4 | `place11b.py CHECK` first; `met11.py MLB` (writes `/root/w/place664.npy`); then `place11b.py PLACE`, `HOLD`, `SECOND` (add `ARM=meas2`), `CLOCK` | 193.6 for 197.1 through of 1,000 |

Each takes 10 to 90 seconds. `pip install scipy` if it is missing.

## Traps
- **`python3 -I` drops the script's own folder:** each script puts `.` back itself.
- **An infield hit's place in Savant's list isn't to be trusted** (651: a hit is put level with the man; 664: slow ones aren't, hard ones look it). Read the place on outs and errors.
- **Counting Savant's joins:** 291,011 pairs for 654's 291,018 (the lists moved a little since). `defl7.py` is the same to the letter.
- **Places are 15 ft squares:** middles are fair, the 10th and 90th are too wide; ours is put on the same squares.
- **The forms' `BALL.way.up` (.33) is today's own bounce and changes nothing. What they change most is `BALL.way.one`:** it shuts the back door (`firstToBall`, past 125 ft, on his own legs). `place11.py` has it since 665.
- **Near the man, read both scatters** (`like2`, `meas2`): they differ by 10 of 1,000.
- The levers of the three failed forms: `../r24-07b2f6/arms/P0.json`, `Q0.json`, `../r24-07b2f7/arms/N1.json`.
