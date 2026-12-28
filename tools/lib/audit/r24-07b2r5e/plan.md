# 7b2r5e, the score habit: the plan, its gates and what I expect. Written and pushed before anything here was measured (Dec 28, 2026)
**The brief (580a, 600a):** MLB's runner on third asks +.18 s (.03) more when behind by 3 or more from the 4th inning on; nothing past luck at any other score. A small build sheet on `a8.json`. Paper and a scratch copy: nothing in `js/`.

**Already seen:** 580's table (`r24-07b2r5d/out/score.txt`), read with one luck, all of it seen: behind by 3+ in innings 1 to 3 +.07 (.09), 4 to 6 +.21 (.05), 7 on +.19 (.05); 2024-25 alone +.18 (.08) and +.18 (.07). MLB tries there 78 to 81 of 100, and 82 to 84 at other scores. **Not seen:** ours by score; the size on the second try's reading (two lucks); tag-ups for third by score.

## How things are chosen (set now)
1. **Size:** read again on 2024-25 with the second try's reading (home .53, seen .34, unseen .34 held). If .18 is within its error, .18 stays. 2026 is looked at beside it and sets nothing.
2. **Form:** the ruled one (3 or more, from the 4th). Another form replaces it only if it fits 2024-25 better by 2 points or more. A smaller form that ties is reported for the architect, not taken.
3. **`plate` (.25) was sized on every fly, these included.** Put the habit on top and it counts twice. So `plate` drops by the habit's size times the share of flies it falls on (about .02), and the league's average asking stays what it was.
4. **Third:** no habit is put there unless MLB's tag-ups for third show one past 2 errors; then it is told, not built.
5. **Control:** the same reading on our own `a8` seasons, which have no habit. If it finds one past 2 errors, the reading is at fault and I stop.

## Gates (seeds 104 to 107, then the verdict's; new arm `h8`)
| | MLB | Within |
|---|---|---|
| E1 the habit, read on our seasons as MLB's is: asks more, behind by 3+ from the 4th, than at every other score | +.18 s | .10 |
| E2 third to home, tries, behind by 3+ from the 4th | its own row | 6 |
| E3 third to home, tries, every other score, none out and one out | their own rows | 5 |
| E4 third to home, all tries, `h8` less `a8` on the same seeds (the level doesn't move) | 0 | 1.5 |
| A1 to A5, as written (`r24-07b2r5/gates.md`) | | |
| A6, A7 as written, `h8` less `a8` | 0 | |
*A gate that can't be told from a miss at its size is said to be so. No number is changed to pass one.*
**Reads, not gates:** behind by 3+ in innings 1 to 3, behind by 2, ahead by 3+; outs of tries in the group; speed's rows; right field; runs and sacrifice flies.

## Told
- The size again: **+.17** (.12 to .22). 2026 +.20.
- The 4th-inning rule: can't be told from "any inning" (under 1 point apart). Margin 3 beats 2 and 4 by 1 to 5 points.
- The control: 0, within .04.
- Third: nothing past 2 errors.
- `h8`: tries in the group fall by 5 to 8; E1 +.18 (.05); E4 within .7. Outs of tries in the group under the rest's. Right field no more than .3 lower. Sacrifice flies -.001 to -.004, runs nothing past luck.
- **What could cancel:** if `plate` stays .25, everybody's tries fall .5 to .8 of 100: the habit would be hidden as a small shortage at all scores.
**Wrong if:** the size under .10; the control past .06; E4 past 1.5.
