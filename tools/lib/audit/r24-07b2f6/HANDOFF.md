# Hand-off: the pair's paper (legs and scatter by man), from 7b2f6
Read first: `state.md` 621 and 621a, 615, 615a, 605, 598a, 583. Paper only; `js/` stays as it is. Run everything from this folder. *Times marked ~ are from memory.*

## 1. From nothing (keep 20 GB free: files 1.5 GB, tosses 6 and growing, seasons .1 each)
1. **Files** into `/root/w` (never committed; Python `-I`): `sh ../r24-07b2f/fetch.sh bip oaa pos` (~10 to 15 min; run again if it stops, files are kept). `python3 -I ctx.py` and `python3 -I ctx.py LIST`. The hitters' pages: `export W=/root/w S=https://baseballsavant.mlb.com; mkdir -p $W/hp; xargs -P 6 -L1 sh ../r24-07b2f/fetch.sh _hp < $W/hplist` (~15 min, .6 GB; read `fetch.sh` line 13 first).
2. **Tables** (~5 min): `sh ../r24-07b2h-ground/prep.sh` makes `oaa.pkl b.pkl j.pkl lowc.pkl q.pkl q.f32 time.pkl`. `node ../r24-07b2h6/parks606.js > /root/w/parks.json`.
3. **The scratch engine:** `git archive HEAD js tools index.html | tar -x -C /root/w/c71`, there `patch -p1 < pair.patch` (this folder; also copy `rec6.js` to its `tools/lib/audit/`). Checked Dec 28: levers off it plays `7aa3cff8` and tosses `Q0` the same to the byte as mine. **If `js/` has moved, check both again.** Always `export COPY=/root/w/c71`: the default is an older copy.
4. **Starts and worlds:** `place.py`, `same.py`, `man.py MAKE`, `scat621.py`, `path621.py`. **Seasons:** `sh seas.sh g8 545` (to 548; ~10 min each), then `gap615.py MAKE`. *I haven't run this whole list from an empty disk; the order is from my notes.*

## 2. The bench
- `tossp.js` throws a list of balls at an arm with starts given. A ball: 7 floats (ev, launch, direction, aa, left-handed, bases, feet). Starts: 16 floats, first to short: degrees, feet, **SD deep, SD across**.
- `sh lowp.sh DRAWS ARM:STARTS` : MLB's low balls (`q.f32`) with `st-STARTS.f32`. `sh same.sh DRAWS ARM:WORLD` : any list `WORLD.f32` with `stWORLD.f32`. Out: `/root/w/t/ARM-NAME.f32`, 28 floats a row; through = who 6 to 8, column 15 foul, 18 bases. Two draws: about 5 min a name.
- **Legs** are the arm's words (`arms/*.json`): `BALL.quick` (`at1 fall most past edge`, `by` man), `BALL.after` (by man), `BALL.way` (`up one back`). `v0` = today's.
- **Scatter:** on the bench, the starts file's SDs. **In a game it needs no new code:** `BALL.spot.inf` can be `{'1B':[deep, across], ..}`; name every infielder, the pitcher too. By man, deep; across: third 10; 5, short 4; 5.5, second 3.5; 6, first 6.5; 3.5.
- 🚩 **Use starts `E` (or 621's pairs), not `F`:** F has first base at 7.5. So **598's and 605's worlds and 588's cells have it too: remake them.** It touches first and second most; third and short little (*guess*).

## 3. The two rulers (598, gates 598a)
- **MLB's plays run again:** `man.py MAKE`, `same.sh 12 ARM:Kd`, `gate605.py RUN [YEARS=2026]`. Gate **1.1 of 100** at third, short, second. Savant's shares only (worlds ending `d`); to the nearest fails at third. Zero: `zero.py Ud:P0 Wd:v0`, within .5; known difference: `known.py`.
- **The 66 cells:** `lowp.sh 8 ARM:STARTS`, `gate605.py CELLS`. Gate **4 cells past 8**. Zero: `cellctl.py`, 0 to 1.8.
- Arm names are written inside `gate605.py`. Both read about three quarters of a true difference: a pass can hide some, a miss is real. Always 2024-25 and 2026 apart, and by feet aside and speed beside the gate.

## 4. What was tried

| Arm | What it is | MLB's plays: third, short, second (2026) | Cells | Our seasons' balls through (MLB 194) |
|---|---|---|---|---|
| `v0` | today's legs | -1.1 -1.3 -1.6 (-.2 -1.7 -1.3) | 32, 29 | 198 on `g8` |
| `P0` | shorter reach, by man | +.8 +.2 -.0 (+1.6 -.3 +.3) | 16, 14 | 222 on `g4`'s balls, bench |
| `Q0` | P0, later step at .57, backhand | +.5 +.3 +.2 (**+1.3** -.3 +.5) | **17, 12** | as `g8Q` |
| `g8Q` | Q0's legs on the working bat | | | **224**, outs 67.9 of 100 (71.9) |

All with our 7.5 scatter in seasons. Third's level hides misses by feet aside: Q0 +2.8 -2.6 -3.6 +1.0 +6.2.

## 5. Traps
- **Launch edge:** Savant's launch is a whole degree. Cut ours at 9.5, not 10.
- **Squares:** a fielded ball and a start are written on 15 ft squares (start's middle: sx + 7, sy - 6.5); hitters' pages on 10 ft. Take the blur out; depth under 3 ft can't be read.
- **Direction:** write ours Savant's way before any comparison (9 of 1,000). MLB's as written or put right moves the answer 6 to 7: **run both**.
- **First base's 7.5** (above). **The bench reads 2.4 of 1,000 under seasons.**
- **Balls through are missing** from Savant's list where the man stood elsewhere: ties of start and ball lean.
- **Targets:** legs with MLB's starts and balls: v0 reads **177**, MLB 194. Seasons with a mended bat: 187 *today, before the pair*. 605's "+16 from the bat" is wrong.

## 6. What I'd try first
1. Remake the worlds with `E`; read `v0`, `P0`, `Q0` again before any new point. Part of their misses may be first base.
2. **Fix scatter first** at 621's pairs: it is measured, so it isn't a free number. Then fit only the legs.
3. **Start from Q0. Short and second look nearly done; spend the freedom on third:** its own backhand (594: .05 to .10 s, not .031), and its misses at 10 to 15 ft toward the line.
4. Check infield hits: backhand and hot ball put them at 76 to 78 of 1,000 (MLB 68 to 71).
5. Fit on 2024-25's odd games, read the rest and 2026. Name the one point, push it, toss once. **Then seasons with legs and scatter together on the bat of the day.** My guess for P0-like legs with this scatter: 9 to 11 fewer through than their 224. Still far over 194 on `g8`, so the bat's sheet comes first.
6. Left alone: whether two men move together, and whether the day's part of the scatter is a camera's error (then 4.5 ft is too large).
