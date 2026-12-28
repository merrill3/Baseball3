# Hand-off: the flight (602, 606, 612, 617). For the session that takes the drag's power and the pulled flies' shape
🚩 **Correction to 617, found while proving the patch:** my scratch copy for "the size with speed" also made the sideways turn grow with speed by the full power, not 1/8. Fitted again on the right copy, the conclusion holds and the numbers move: **drag's power .28 (was .275), drag x .942 (.944), lift x .909 (.888).** Feet out 0, 1, 5 cells (2024, 2026, 2025; 617 said 0, 1, 1), seconds 0, 1, 4; sides out 3, 2, 3 (2025 was 2), **the pull line -5.9, -7.0, -5.0 ft** (was -4.9, -6.0, -3.9); **homers -.30 and -.35** of 100 fair (was -.40, -.46), fences then in by 2.4 ft on average (was 3.2), nearly all by the lines. 617's candidate and seasons don't use that copy and stand.

## 1. From nothing (all in `tools/lib/audit/`; data under `/root/w`; 4 processes)
Disk: files 350 MB, Python 260 MB, tables 500 MB, a scratch copy 250 MB, four seasons of one arm about 450 MB. *Times are from this container, rough.*
1. `python3 -m venv /root/w/venv`, then its `pip install numpy pandas scipy scikit-learn`. Run downloads' readers with `-I`; the others `python -W ignore X.py` from their own folder.
2. `sh r24-07b2f/fetch.sh bip` (59 files, minutes). `r24-07b2h6/prep.py` -> `f.pkl` (1 min).
3. Seconds: `range606.py ids > /root/w/ids`; for each `YEAR-ID` fetch `https://baseballsavant.mlb.com/player-services/range?playerId=ID&season=YEAR` to `/root/w/range/YEAR-ID.json` (992 files, 3 min, four at once); `range606.py join` -> `h6/time.pkl`.
4. `ruler.py mlb` -> `h6/pair.pkl` (needed by `parts.py`, `fences.py`). For 545's map only: `r24-07b2h/prep.py` -> `h.pkl`, `node r24-07b2h7/parks.js > /root/w/parks.json`, `map606.py`.
5. Bench: `import lib7`; `fl(levers, mul)` flies all balls (about 1 min), `gates(name, ...)` prints every gate by year. `level.py` 17 min, `level2.py` 10, `power.py` 20, `fences.py` 3, `shape.py` 4, `hands7.py` 8, `pulled.py` 2.
6. Seasons: `r24-07b2r5/copy75.sh COPY`, `r24-07b2h7/fence.sh COPY`, `COPY=.. r24-07b2r2/play50.sh DIR ARM arms/ARM.json SEEDS` (2 to 4 min for four), `FENCE='[[-45,-2],..]'` to move fences; `seasons7.py`. **108 to 111 are used.**

## 2. The drag's power: `dragpower.patch`
`BALL.powD` and `BALL.powL` (drag; lift and turn together), both .125. In a copy of the repository: `patch -p1 < dragpower.patch` (or `git apply`).
**Proven:** at 1/8 `gametest.js 1000 7` gives `7aa3cff8`, with `g8` `eb4c1a9b`; `powD` .2751 alone gives `7bd5dc91`, all checks passed. At .125 it takes the game's own three square roots, so it's exact. *To use the bench on it:* copy `js/`, `index.html`, `tools/lib/*.js`, `r24-07b2h6`, `r24-07b2h7`, `r24-07b2h4/arms` to the scratch copy, patch, set `H6=COPY/tools/lib/audit/r24-07b2h6`, run from the copy's `r24-07b2h7`. The size's numbers: `cand-size.py`.

## 3. The ruler, its controls, 515's gates
| What | Read by |
|---|---|
| Feet, launch 15 to 60 in fives, within 3 | `lib7.feet` |
| Seconds, same cells, at like distance, within .05 | `lib7.secs` |
| Carry on five sides at 100 mph, 28 degrees, within 1.5; hang by side | `lib7.five`; `lib7.hang` |
| The gap by exit speed (**read it always**) | `level2.speed` |
| Spread (537), center and shape (545) | `shape.py`, `r24-07b2h6/gates.py`, `map606.py` |
| Homers at the same ball, half-out distances, fences | `fences.py`, `parts.py` |
| Controls: ours against ours 0; 1 % drag and 5 % lift read back | `hands7.py`; `ruler.py control`, `parts.py` |
| What the distance ends at; what the time ends at | `where.py`, `stood2.py`; `clock612.py` |

## 4. Traps
- **Distance and time both end at the ground,** on a catch too. Never read our outs 5 ft up.
- **Launch is a whole degree, rounded to the nearest** (602b): add a draw of -.5 to .5. Under 14 degrees a catch's reading isn't tested.
- **2025's ball** carried 2 to 3 ft less: never in a pool alone; fit on 2024 and 2026, show it beside.
- **Even games to fit, odd to read** (`game_pk`).
- **An average by launch hides speed and side.** That fooled 602, 606 and 612.
- **Savant's list for seconds** holds few easy misses, no walls, and one usual spot a man and season, not the play's.
- **Seconds "at like distance"** hide a fault under 25 degrees when the feet are long too.
- Denver out of feet; Montreal out of our parks. `slow` in `ball.js` drives the turn as well as the lift: that was my slip.
- A fit with four numbers needs small steps.

## 5. For the outside question
**`out/pulled.csv`** (2,015 rows; `pulled.py`): six directions, seven launches, four exit speeds, each hand and both, each year and all: balls, MLB's mean feet, ours less MLB's feet (median, mean, error), seconds as it falls and at like distance with their count, the bat's climb. Today's flight, `g8`'s ball. `out/pulled.txt` has the short table. Over 95 mph, median feet, all years, the other line to the pull line:

| Launch | Right-handed | Left-handed |
|---|---|---|
| 25 to 29 | +2.6 +2.2 +1.7 +3.0 -.4 **-4.4** | +5.1 +1.4 +1.8 +3.3 +3.7 -.4 |
| 30 to 34 | +3.3 +3.7 +4.3 +4.9 -1.0 **-6.1** | +2.3 +1.0 +4.5 +4.2 +.6 **-5.6** |
| 35 to 39 | +3.7 +4.1 +5.4 +5.7 -1.5 **-5.8** | -2.6 +.5 +3.5 +5.6 -1.1 **-6.1** |
| 40 to 49 | +1.3 +4.2 +7.0 +6.2 +3.5 **-5.9** | -4.3 +1.3 +5.9 +5.8 +4.6 -1.8 |

**I'd add:**
- **Both hands show it at 30 to 39, so it isn't the parks or the wind of one field.** Left-handers' other line falls short too when high.
- **In our flight sidespin costs carry** (it adds drag and takes none of the lift). The pulled ball starts far from 10.5 degrees and gets the most. *A guess: MLB's high pulled fly has less sidespin, or a different tilt, than our rule gives it.*
- **Ask for measured spin** (backspin and sidespin by direction and launch, not only by launch), and whether drag depends on the tilt of the spin. We have no batted-ball spin at all: ours is inferred from carry and hang.
- **The outcome to match is carry and seconds together:** a cause that mends feet only is suspect.

## 6. What I'd try first
1. **The shape before the level.** With the power in, read `speed` and `five` again: what is left is the pull line. Try the sidespin's rule (`bend.k`, `at`, and its share of `bend.drag`) for high balls, judged on **hang by side as well as feet**. 602's fit on nine numbers read feet by shape and held the seconds; it didn't ask sides and seconds together.
2. **Then power, drag and lift in one fit** with the five sides and nine speed cells among the rows. Not lift and drag alone.
3. **Only then the fences.** By MLB's own half-out distances just right field to the line wants 2 to 4 ft in. Whatever more homers ask for is the shape.
4. **The hands last,** with the 36 cells and the wall table, which 617 left undone.
