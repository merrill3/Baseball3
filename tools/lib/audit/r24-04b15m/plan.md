# Which way the ball goes, the first half: method and predictions, written before any of our balls were read by me

*Dec 25, 2026 (UTC). Brief: `docs/overhaul/r24/04b15-direction.md`. Known to me: the brief with the architect's tables, 496f to 498, 502b, 502c, 504, 505, and MLB's own table (`out/mlb-table.txt`, `out/mlb-causes.txt`), read before this page. Not yet read by me: anything of ours past the architect's tables.*

## 1. Method
1. **MLB from the raw table** (`prep15.py`, `mlb15.py`, `cause15.py`), 2021 to 2026. Bat tracking has faults: .3 to .5 % of balls have a bat under 50 mph and a bat direction up to 180 degrees; they are left out.
2. **The chain is matched link by link,** not only its end: the pitch sends the contact in front or deep; depth, place, launch and exit speed send the ball; what is left is spread. The same regressions on both sides.
3. **Fit by arithmetic first.** Every ball our bat meets fair is stored with its parts and its random draw (`lever15.py`, `hook15.js`), so a new rule for direction can be read on the same balls, with the ones it sends foul, in seconds. Then loose leagues 901 to 999, then at most two settings on 489 to 496.
4. **MLB's fouls count too.** Savant gives many fouls a launch and an exit speed. A hard, low foul can only have gone to the side, so the share of such balls fouled tells how much of the spread lies past the lines, where no direction is recorded.
5. Fouls by count held by their own levers (`SWING.fairShare`: `one`, `two`, `off` and by type) in the same fit.

## 2. Predictions
| | Odds |
|---|---|
| Ours leans on pitch speed because depth does: more than .7 in a mph (MLB .50) | 70 % |
| `depthPull`'s twelve numbers can go for a straight line of one or two without a worse fit | 75 % |
| "Meeting it off centre" does as well as or better than launch in ours, as in MLB | 65 % |
| The exit-speed part needs one number | 60 % |
| All eleven launch bands within 3 degrees of MLB's mean, and pulled 15+ within 5 points | 50 % |
| Our spread past the lines is wider than MLB's (too many hard balls fouled sideways) | 60 % |
| Strikeouts within .3 of `n11` with fouls by count held by `fairShare` alone | 65 % |
| Fouls by side (7.0, allowed 1.55) come under 4 with direction alone | 45 %; under 1.55: 10 % |
| Doubles over 1.65 at the fitted point with the field as it is | 60 % |
| Grounders' hits .275 or less | 60 % |
| Flies' hits past .249 | 25 % |
| Steep swings: exit speed 95+ in the air within MLB's +1.9 to +3.5 points an SD | 40 % |
| With a launch part, `pathPull` 1.94 reads too low against MLB | 60 % |
| Checkpoints out go from 40 to under 32 | 60 %; under 25: 20 % |
| All pitch lines 8 or fewer after direction with no refit of the swing | 40 % |
| Some gate the build should have can't be met without 4b18 | 60 % |
