# Step 7b2f6e: why our infielders stop balls farther out: legs, the ball's time, or depth (paper; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 582. **Based on:** docs version 535; 579, 579a.

## Why
579 found that on Savant's own distance our infielders stop half of hard balls 1 to 6 ft farther out than MLB's (third: 4 ft and 2 ft, firm). 579a accepted the measure and ruled nothing about the cause: in feet a man gets farther if his legs are too quick, **if the ball takes too long to reach him**, or if he stands deeper. 579 cut by exit speed only. This paper sizes the three. No arm, no build.

## Savant's columns you may use (as listed in 579)
`intercept_fielder_starting_position_x/_y`, `intercept_point_x/_y` (15 ft cells), `intercept_point_distance_for_fielder`, `intercept_direction_group`, `adj_estimated_success_rate`, `h_launch_speed`, `resp_bat_side`, the outcome flags, `year`, the role. No time and no launch angle are in that file: where you need them, join to the pitch files as 574 did and say how many plays join.

## Do (tell your numbers first in `plan.md`, pushed)
1. **Seconds.** For MLB's low balls through our field (the standing rule), the seconds the ball gives the fielder to the point where its line passes nearest his start. Stops and outs of 100 by feet aside **inside bands of seconds** (and by seconds inside bands of feet), MLB and ours, third first, then short and second. At equal seconds, how many feet farther does ours stop half? Percentiles, 2026 apart, errors by fielders.
2. **The ball's time.** Is our ball's time to 100 ft and to 130 ft right? Use whatever MLB gives that doesn't lean on our own parts: e.g. plays where the same ball is an out in MLB and a through ball in ours and the reverse, by bounce count and by launch angle; 7b2f5b's "faster grass" number and 574's chop finding set beside. Say what part of the feet a too-slow ball would explain, and what is only a guess.
3. **Depth.** MLB's and ours: the middle and the spread of feet from home, by position and batter's side (579 gave the spread only). The curves of part 1 inside one band of depth (playing in apart). How much of the gap is the mix of depths?
4. **What is left for the legs:** first step and speed. If MLB's own plays can size them (stops against seconds at short distances give the first step; at long ones the speed), size them with errors and set our numbers beside.
5. **The pairs:** with each candidate mended on the bench by itself and together (a read on MLB's balls, no arm kept), what happens to balls through of 1,000, to the starts' pair at third, and to the "close to him" row.

## Rules
- Measured or guess on every claim; percentiles beside middles; survivors named (a ball he came in on is nearly always an out: don't let "In" plays stand in for reach); the charging both ways wherever it matters.
- Nothing in `js/`; checksum `7aa3cff8`. Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request. If your context is near its limit, say so and stop at a pushed commit.

## Report (section 582)
The measure first (feet at equal seconds); the three sizes; the pairs; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
