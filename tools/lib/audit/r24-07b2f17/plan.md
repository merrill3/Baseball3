# 7b2f17 (681): told before any row was read (Dec 30, 2026)
Brief: `docs/overhaul/r24/07b2f17-pitcher-balls.md`. A part on 7b2f15's scratch copy, base `t1c`; nothing in `js/` or `tools/tests`; seasons 631 to 634, spent. Seeds 687 to 690 are not played. At most two rounds. *Seen before this was written: the brief, 677, 679, 679a, and `ball.js` from the stop to the throw. No row of this step.*

## What the code does with the pitcher's balls (read whole: `firstStop`, `hot`, `playOut`, `groundBall`, `after`)
- He is one of the gloves in `firstStop`, with his own first step and sideways cost (`BALL.after.P`). **He never dives** (`near` leaves him and the catcher out).
- `hot` then asks if the ball gets by him: by the seconds he had, at most 17 of 100, which is where a hard ball back at him sits. Of those .66 go by (then whoever is behind may have it, or it goes through); the other .34 were knock-downs for a sure hit, and under the misplay's lever they are clean stops with a chance of a misplay like any other.
- In `groundBall` his misplay is the infielders': same chance, same mean time. He stands 38 ft nearer the bat than they do, so he has seconds to spare at first: the same time lost costs him far fewer outs.
- **What a deflection is in ours:** a ball that goes by him with another infielder having it is never told as his touch by 675's reading. It is counted here.

## The form
`BALL.misplay.P = { at, time }`: in `groundBall`, when the man is the pitcher, his `at` and `time` stand in place of the infielders'; `ev`, `err`, his Hands and the cap of .9 stay. Lever left out: `t1c`, not a draw more or fewer (his draws are the same two).

| Lever | Pinned by (one measure) |
|---|---|
| `P.at` | the level: hits and errors of 100 hard low balls (85 mph and up, not chops) he touches first |
| `P.time` | the fall: how those change for each second slower the batter is, over four bins |
| `ev`, `err`, `at`, `time` | held at `t1c`'s |

Both are fitted at once on 16 cells: four time bins by four exit-speed bands (under 75, 75 to 85, 85 to 95, 95 up), chops left out, as 677 left them out. The version with chops in is printed beside it, not used.
**`ev` or `err` is freed only if** the held one leaves the fit's bands off by over three errors in a way neither number can move; then it takes the place of nothing (two numbers is the most), so that would be a report, not a lever.

## Part 1's rulers
- MLB's first touch is `hit_location`; who ended with it is the play's own fielder. Ours: reading (c) as 677 for hits that went through; **new here:** a ball that goes by our pitcher and another infielder has is counted as touched by the same share, and shown apart.
- The share of balls by his glove that count as touched: MLB's own for the pitcher (balls with `hit_location` 1 that an outfielder ended with) is measured and shown beside 675's 9.7 for the whole infield. 675's stays the ruler.
- Time bins, four: under 4.25, 4.25 to 4.45, 4.45 to 4.65, 4.65 up.
- **When part 1 ends the step:** the gap in hits off balls he touches first, of 1,000 low balls, is split into how often he touches one and what happens then (each at the mean of the other's two values, by exit speed and chop). If how often is over half of the gap, I stop. If ours touches over a quarter more or fewer, but that isn't half the gap, I say so first and go on.
- Errors: the larger of the count's and the years' (seasons').

## Told by me
1. Ours touches 60 to 100 of every 100 low balls MLB's pitcher does: 6 in 10. By exit speed the mix is off by over a quarter in some band: 7 in 10.
2. What happens then is over 80 of 100 of the gap in hits: 7 in 10.
3. MLB's hard balls he touches end with another infielder over 30 times in 100, and ours under 15: 6 in 10.
4. The fit's chance on a hard ball (85 up) over 60 of 100: 5 in 10; mean time over 1.33 s: 7 in 10; over 2 s: 5 in 10.
5. The fall in the fit stays short of MLB's -16, by over one of MLB's errors (4.8): 5 in 10.
6. `t3` in play, hard, his level within 4 of MLB's 26: 7 in 10.
7. His own errors land over MLB's 1.3 of 1,000 low balls (`err` is the infielders'): 6 in 10.
8. Soft chops, his: still short by over 3 of 10: 7 in 10.
9. Who ended with it: hits -4.8 to between -1 and +3: 6 in 10. Outs -8 to -3: 6 in 10 (the hits come out of outs, so the architect's third line can't hold on both sides).
10. Infield hits by sprint speed .53 to .58, two errors or more short of .61: 5 in 10.
11. Double plays' level falls by .3 to 1.0 of 100: 6 in 10.
12. Runs up by .02 to .08 a team-game: 6 in 10.

## Added after part 1 and the paper fit, before either round was played
- **Part 1's gate is passed:** he touches 70.7 of 1,000 low balls for MLB's 67.4; of the 6.4 hits short, how often is -.7 and what happens +7.1. (By class he touches too many hard ones and too few soft chops: the report.)
- **The fit:** at .868, time 2.10 s; misfit 5.7 over 16 cells (340 without, 288 with the infielders'). Four hard balls in five are at the cap of .9.
- 🚩 **`err` can't be the infielders'.** It would make 6.8 errors of 100 hard balls for MLB's .6, and 4.5 of 100 soft for 1.1. MLB's scorers almost never give an error on a ball off the pitcher; his wild throws alone make our .5 already.
- **Round 1, `t3`:** the fit as told, two numbers, `err` held. **Round 2, `t3e`:** the same two numbers and one rule: his misplay is always scored a hit (`P.err` 0; not fitted, no third number). *Chosen after the paper was seen.* `at` and `time` were fitted on hits and errors together, so the rule doesn't move them.
- **`t3z`** (his misplay's chance 0, else `t1c`) was played on the same spent seasons only to lay the paper on; it isn't a round.
- **Told:** `t3` hard, hits and errors within 3 of MLB's 26.7: 8 in 10. His errors in `t3` 3 to 5 of 1,000 low balls: 8 in 10; in `t3e` under MLB's 1.3: 9 in 10. Soft chops, hits and errors within 3 of MLB's 12.9 (line 8 above now looks wrong): 6 in 10. Himself ending with it: far too many of the hits, since a misplay leaves the ball with him and MLB's goes to another infielder: 9 in 10.
