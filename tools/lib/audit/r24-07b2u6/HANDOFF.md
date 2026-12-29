# Hand-off from 7b2u6 (Dec 29, 2026): the steal's race. Built, proved, one round fitted and read; seeds 679 to 682 NOT played. Report: `state.md` 668
Nothing under `/root/w` survives the machine; `pip install scipy pandas`.
1. **Copies:** `sh copy668.sh /root/w/p668 /root/w/r668c` (hashes: `out/patched.txt`). Levers off: `sh ../r24-07b2u4/prove662.sh /root/w/p668 ../r24-07b2u4/arms/who.json`. The arm: `sh prove668.sh /root/w/p668 arms/a1.json` must print `7387b0ea`.
2. **Savant** (holds names, outside the repository): `sh ../r24-07b2u3/fetch661.sh /root/w/sv`; `sprint-YEAR.csv` into `/root/w` (`../r24-07b2r8/HANDOFF.md`, step 3).
3. **Base seasons:** `sh play668.sh /root/w/r668 /root/w/r668c ../r24-07b2u4/arms/who.json 675 676 677 678`, then `python3 -W ignore read668.py /root/w/r668 who .435 675 676 677 678` (writes who.rows.json, which the fit needs). `sh round.sh a1` plays and reads the arm (about 4 minutes, in the background); copy `arms/la1.json` to `/root/w/r668/a1-lev.json` first, or the reader takes it for the old form.
4. **The next sheet:** `python3 -u -W ignore fit668.py /root/w/r668 a1 a1 a2 675 676 677 678` (never run from a played new-form arm yet: check its first lines, emulated against played). By hand: third's level +.44 to about +.49 brings its outs from 21.7 to 19.1. Seven rounds are left.
5. `what668.py`: what any spread or `seen` would read, a minute, no play.
## Traps
- `from lib662 import *` brings that file's `H`; `emu668.py` sets its own again. An arm written elsewhere is not found.
- `seen` can't be fitted on slow less fast gain (668, point 2).
- `python3 | tee` without `-u` loses everything if it is stopped.
