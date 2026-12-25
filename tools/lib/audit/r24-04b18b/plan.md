# 4b18b: the plan and the numbers I expect
*Dec 25, 2026; Claude's defaults. Report: `state.md` 508.*

## Read before any test
- **Home plate is in the wrong place in every tool that turns Savant's hit coordinates into feet and degrees** (`hc.py`, `out/hc.txt`). They read home at (125.42, 198.27), 2.495 ft a unit. 46,000 caught flies and liners with a measured distance put it at (126.0, 205.7), 2.366 ft: half within .6 ft (1.7 before), the same in 30 parks. As read before, 36 % of the first baseman's outs lie past 45 degrees; moved, 1.0 %.
- So grounders' directions were stretched, most for balls fielded near home (`out/home.txt`): spread 24.8 degrees as read, 21.3 moved; pulled past 30 degrees 33.8 %, 24.0 moved.
- **"Too sure" on hard grounders is partly this** (`out/holes-f3.txt`): at 105+ mph MLB's hits near and far from a fielder go 305 to 741 in 1,000 with home moved (395 to 671 before); ours 173 to 802.
- MLB's infield hits on hard balls are flat, about 50 in 1,000 at every distance and speed; ours fall to 10. A ball stopped but not handled is missing in ours.

## Read before the hard-ball test
- **Deflections grow with speed** (`out/deflect.txt`): MLB's descriptions call 8 grounders in 1,000 under 60 mph "deflected by" an infielder, 13 at 75 to 85, 23 at 95 to 100, 26 at 100 and up. Savant credits those hits to the infielder, so they count as infield hits here.
- **Spots vary less than ours** (`out/vary.txt`): an infielder stands 3 to 6 ft from the midpoint on average (third basemen with a left-handed batter 12), about 2.5 to 4.5 ft one SD a way; fielders' own averages differ by 2 to 6 ft more. Ours vary 7.5. So 507's 16 ft is ruled out as a cause. Outfielders: 8 to 11 ft one SD a way, ours 17.
- g2 (tossed) lacks a flat share of hits at every distance at 95+ mph: near a fielder .115 (MLB .231).

## The hard-ball test (written before running)
`BALL.hot`: the chance that a grounder or liner an infielder reaches isn't handled, at 80 mph at the glove, growing with the ball's energy (speed squared). Half are knocked down (an infield hit), half go by to the outfield; the half is read from the table above, not fitted.
**Expected** with about .13 of the hard ones not handled, hits in 1,000 at 95+ mph by degrees from the nearest fielder: 230, 280, 370, 490, 605, 740 (MLB 231, 287, 404, 479, 545, 672). So near and middle right (75 %), and far ones .06 too many (70 %): what is left there is range or dives.
Infield hits at 95+ about .055 (70 %). All grounders +.03 before `onRun` is lowered (65 %).
**`onRun`:** .010 to .014 puts 60 to 85 mph right (70 %); under 60 mph stays .03 to .06 too high (65 %).
