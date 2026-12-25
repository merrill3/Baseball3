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

## After the first fits (written before any season; Dec 25, 2026)
**What the fits said.** Four parts are enough: how far out front the ball is met (a straight line in place of twelve numbers), place, how far under or over the ball the bat meets it, and exit speed; plus one number for choppers, which hardly follow the bat (`SWING.topLoose`). Launch itself needs no lever of its own (`sprayAng` stays 0): the part is the off-centre meeting, so a steeper swing isn't robbed of its pull.
**r1 to r9** (loose leagues 901 to 904): r1 the rule alone (fouls fell 1.7 points of contact, strikeouts .8); r2 a narrower fair core; r3 fouls by type; r4, r5 with `topLoose`; r6 fewer off-plate numbers and exit speed by type (fouls overshot); r7, r8 corrected; r9 small steps.
**r9 is held out on 905 to 908, never used to fit.** Expected there, against `n11` on the same leagues: strikeouts within .3 (75 %), pitch lines 8 or fewer out (45 %), hits on grounders .260 to .268 (80 %), doubles 1.58 to 1.65 (75 %), homers 1.10 to 1.18 (75 %), BABIP .283 to .289 (70 %), exit speed by type 1 out at most (55 %).

**r9 read on 905 to 908:** all seven expected numbers right (6 pitch lines, 1 type out in exit speed, strikeouts +.12, grounders .264, doubles 1.599, homers 1.158, BABIP .286). Still out there: sinkers' homers 2.46 (2.74), curves' 5.09 (5.035), changeups' run value .30 (.25), BABIP .286 (.287). Swing Path in paired games holds.
**The first setting: `r11`** (r10 with the fair core .7 % wider and three small loss numbers). Frozen here, before 489 to 496.

Expected on 489 to 496 (`n11` there in brackets):
| | Expected | Odds the gate holds |
|---|---|---|
| Strikeouts, change from `n11` | +.1 (within .3) | 80 % |
| Exit speed by type, types out | 1 (0) | 75 % |
| Pitch lines out | 6 (4) | 75 % |
| Four-seamers at the bottom | 11.7 (11.73) | 70 % |
| Homers: changeups; splitters; curves; sinkers | 3.40; 3.10; 4.90; 2.70 (3.22; 3.05; 4.58; 2.81) | 80; 85; 70; 40 % |
| Run value by type, worst | .24 (.24) | 50 % |
| BABIP | .2873 (.2921) | 55 % |
| Homers; doubles; runs | 1.140; 1.595; 4.36 (1.141; 1.603; 4.42) | 90; 95; 60 % |
| Hits on grounders; liners; flies | .264; .645; .241 (.284; .644; .244) | 95; 90; 80 % |
| Every gate of 505 together | | 10 % |
