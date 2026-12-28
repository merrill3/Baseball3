# The hung bat: hand-off (Dec 28, 2026)
For a fresh session taking over `state.md` 619, 625, 627. Everything below is in the repository except the data, which is rebuilt.

## 1. The data, from nothing
Outside the repository, never committed. The paths are written into the scripts; keep them.
1. **MLB's pitches:** `sh tools/lib/audit/r24-07b2g1/fetchday.sh` (Savant's search, a file a day, about 2 GB; a stopped run goes on) → `/root/b3-audit/ruled` (24 monthly files).
2. **MLB's swings:** `python3 -I -W ignore tools/lib/audit/r24-07b2g1b/prep.py` → `/root/w/sw.pkl` (996,998 swings; sha256 starts `ea61e347def9d90d`). It keeps **only swings with a bat read**. `r`: 0 missed, 1 tipped into the glove, 2 foul, 3 in play. `v` is the speed out of the hand, `z` and `ins` feet, `ad` and `aa` where the bat points (pull +) and climbs, `front` inches out front.
3. **Balls in play, every column:** `/root/w/bip/bip-*.csv` (59 files; `r24-07b2f2b/fetch6.sh` shows the fetch) and `/root/w/g2-low.pkl`. The shared readers open both on import, though only `none.py` uses the first here. *I didn't rebuild these two from nothing; if they're missing, look at who opens them (`dd.py`) before fetching.*
4. **One small file of ours:** `/root/w/tilt.json` holds `[33.2, 7]` (the camera roll of 619; used by the older replay only).
5. **Python:** the system's numpy and pandas, plus scipy in `/root/w/py/v` (`python3 -m venv --system-site-packages /root/w/py/v`, then `pip install scipy`). Run with `/root/w/py/v/bin/python -W ignore`, `OMP_NUM_THREADS=1` when several run at once.
6. **Our seasons:** a scratch checkout at `/root/w/j1` (`git worktree` or a copy of the repository at `88f5f671`, with `git apply tools/lib/audit/r24-07b2g5/lever.patch`; never pushed). Then `COPY=/root/w/j1 sh tools/lib/audit/r24-07b2g6/play12.sh g8 tools/lib/audit/r24-07b2r5i/arms/g8.json 611 612 613 614` → `/root/w/s12/g8-SEED.f32` (57 columns a swing). **615 to 618 are unopened: don't play them while building.** Proofs before anything: `node tools/gametest.js 1000 7` gives `7aa3cff8` with every lever off, `g8` `eb4c1a9b`.

## 2. The collision: `hit3` in `mech.py`
`hit3(x, vb, va, down, up, ad, tilt, R, vz, bk=.714)` → launch, direction (pull +), speed. Degrees, mph, arrays that broadcast.
- `x`: how far under the ball, -1 to 1 (inches over 2.7; + is undercut). `vb` the pitch at the plate (.915 of `v`), `down` its fall in degrees (+), `va` bat speed, `up` its climb, `ad` where it points, `tilt` the hang, `vz` the pitch's lift in inches (gives its spin). `R` isn't used.
- The bat's path, the path plane's own normal, and the line along the bat make the three axes. In the plane of the first two it is the engine's own collision (bounce, grip, slide); along the bat the pitch keeps `bk` of its speed. **At tilt 3, no direction and no side break it is the engine's collision within .25 degrees and .08 mph** (`r24-07b2g6/chk3.py`).
- **Its ceiling:** every force it has except the one along the bat lies in one plane, tilted by the hang. So no ball can leave more than 90 less the hang above the ground plane, unless the pitch brings speed along the bat.
- `solve(q, tilt)` runs it backwards: the `x` that gives a ball's launch, and the direction it then takes.

## 3. Which script makes which table
| Table | Script | Output |
|---|---|---|
| 625 link 1 / foul table / direction | `r24-07b2g6/link1.py`, `fit1.py` / `foul2.py`, `fit2.py` / `fit3.py` (names and settings in each first line) | `out/link1.txt`, `a-*` / `foul2.txt`, `b-*` / `c-*` |
| 625 blind read | `r24-07b2g6/blind.py` | `out/blind.txt` |
| 627 part 1, the hang; who has none | `hang.py`; `none.py` | `hang.txt`; `none.txt` |
| 627 part 2, on MLB alone | `mech3.py` (the fair one); `mech2.py` for the hang asked and what's left over | `mech3.txt`, `mech2.txt` |
| 627 part 3, the turn, the ceiling; thin balls out | `part3.py`; `part3b.py` (`HOW=shared` or `edge`; part3 first) | `part3-*.txt`, `part3b-*.txt` |
| 627 part 4 | `part4.py` | `part4.txt` |

Controls to run again after any change: ours against ours; a widening of 10 and a hang of 21 put in (`fit1.py`, `PUT=`); the made-up worlds in `mech2.py` and `mech3.py` (truth 1, .7, and a hang that says nothing); our own hang of 1.00 read back (`part4.py`, last lines).

## 4. Traps I fell in
- **Imports change the folder and overwrite `ME7`, `A`, `HOW`:** outputs land in an older step's `out/`. Look at `git status` after each run.
- **A switch that isn't on:** three runs gave the old numbers to the digit. If a new form equals the old one exactly, it isn't running.
- **The bend in flight:** `lands` is where a ball comes down, `p` the direction off the bat; 8 to 15 degrees apart on lifted balls. MLB's direction is a landing.
- **Speed:** the bare collision is 8 of 100 too fast; the game takes that off along the bat. It is carried over from `g8` here.
- **Never pick the balls by one of the forms you compare** (`mech2.py` did). Near-vertical balls send `solve` to the bat's edge; stay within launch -30 to 50.
- `gday` in `sw.pkl` is a pitcher's own fastball that day, **not a date**. Dates: the monthly file names in `ruled`.
- Launch in Savant's files is a whole number; round ours before cutting.
- 9 to 13 of 100 fouls have no launch at all: read everything with them shared among like fouls and at the ball's edge.
- `fit2.py`'s glance slope and `fit3.py`'s scatter growth ran off to where the fit stopped: don't build on those two numbers.

## 5. To write it in the scratch engine
- `js/core/pitch.js`, `resolve`: the off-center place (`place`) stays, with `mid`, `sp`, `rise` from `out/p3-shared.json` (`W1`); then the collision, now flat, becomes `hit3`; its direction plus a middle (about +13) and a scatter (about 12 + 60 times the speed lost) replaces `SWING.steer`; the glance keeps its undercut side only.
- The hang needs drawing for each swing: the rule is in `state.md` 627 part 1. The hitter's own (sd 3.9) is a new trait: it needs a place in the player's card and must come from a seeded draw.
- **Exit speed must be worked out by the new collision,** then the words that take speed off (`off`, `edge.lose`, `slip`, `top`) sized again: they were sized on a level bat.
- All of it behind one lever, off by default, with the random draws in the same order when off, or `7aa3cff8` breaks.
- **Not to be started until the turn and the direction ask the same hang** (627: .66 against .95).
