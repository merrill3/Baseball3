# 4b18b: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 508.*

## Read before any test
- **Home plate is in the wrong place in every tool that turns Savant's hit coordinates into feet and degrees** (`hc.py`, `out/hc.txt`). They read home at (125.42, 198.27), 2.495 ft a unit. 46,000 caught flies and liners with a measured distance put it at (126.0, 205.7), 2.366 ft: half within .6 ft (1.7 before), the same in 30 parks. As read before, 36 % of the first baseman's outs lie past 45 degrees; moved, 1.0 %.
- So grounders' directions were stretched, most for balls fielded near home (`out/home.txt`): spread 24.8 degrees as read, 21.3 moved; pulled past 30 degrees 33.8 %, 24.0 moved.
- **"Too sure" on hard grounders is partly this** (`out/holes-f3.txt`): at 105+ mph MLB's hits near and far from a fielder go 305 to 741 in 1,000 with home moved (395 to 671 before); ours 173 to 802.
- MLB's infield hits on hard balls are flat, about 50 in 1,000 at every distance and speed; ours fall to 10. A ball stopped but not handled is missing in ours.
