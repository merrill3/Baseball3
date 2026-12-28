# Step 7b2f6d: our infielders in Savant's own terms (paper; nothing in `js/`)

**For:** the infield session (`claude/r24-07b2f6`). **Report:** `state.md` section 579. **Based on:** docs version 530; 574, 574a, 574b, 574c; outside answer 11 (`docs/overhaul/r24/gemini/third-hole.md`, the end).

## Why
Savant's infield plays carry more than the 15 ft cells. **The columns (list yours first, with one play printed):** `intercept_point_distance_for_fielder` (Savant's own distance, 1 ft steps), `intercept_direction_group` (In, Back, Lateral-3B, Lateral-1B), `adj_estimated_success_rate` (made from unbinned places and tracked clocks), `fielder_role_display_name` (Close to Line, Straight Up, Toward SS/3B Hole: set from unbinned starts), `h_launch_speed`, the outcome flags. The architect's check (`tools/lib/audit/r24arch/esr3.py`, `bin3.py`, `out/`): the cells' distance is off from Savant's own by -10 to +12 ft (5th to 95th), and in Savant's own terms MLB's third basemen are not short toward the hole. So 574's "hole" may be our reading.

## Do, in this order (tell your numbers first in `plan.md`, pushed)
1. **The gate.** How does `judge.py`'s reach gate place ours and MLB's plays in its 66 cells: by direction and speed only, or by feet from a start? Does the cells' blur enter ours and MLB's alike? If not, say what the gate has been reading (5.9 and 8.3) and what it reads when both are placed the same way.
2. **Remake the architect's two tables** on your copies (third basemen; then shortstops and second basemen): outs and Savant's estimate by its own distance and side, 85 to 98 and 98 mph up, both sets of years.
3. **Ours in the same terms.** Our fielders on MLB's balls: for each play our fielder's own distance from his start to where he meets the ball (or where it passes him), his side by Savant's grouping (learn the grouping from MLB's plays and say how well you recover it), and the outcome. Then ours beside MLB's: outs of 100 by distance (5 ft steps) and side and speed; **and the spread of the distance itself (10 25 50 75 90), which reads where he stands.** Errors by fielders (MLB) and by draws (ours).
4. **The start's true spread.** MLB's starts with the cells' blur taken out (the roles' shares by batter's side help: they come from unbinned starts): the 10th to 90th span in degrees and in feet of depth, against ours (9.1 degrees against right-handers). Against left-handers: one hump or two, and does it go with the batter's pull?
5. **Forward-bin ours:** put our exact starts and points on Savant's 15 ft grid, spread them as you spread MLB's, and remake 574's table A and C on ours-against-ours. How much of the hole (and of C's flip by start and by depth) appears with no MLB in it?
6. **The missing hits.** Hits at 98 mph up that the fielder table lacks, by direction (-45 to -10 degrees), from the search file.
7. **The shortstop's start and reach** against right-handers, in the same terms (table D says ours cuts into the hole and gives up the middle).

## Rules
- Nothing is fitted; no arm is made; nothing in `js/`. Measured or guess on every claim; spread beside every middle; 2026 beside 2024-25. Survivors named.
- Reach stays closed by door C (574a). This paper finds what the gate and the "hole" were reading; it opens no try.
- Commit and push often; leave `docs/plan.md` and the map alone; merge nothing into the work branch; no pull request.

## Report (section 579)
The gate first; the two fielders in Savant's terms; what is ours standing and what is ours reaching; pairs that cancel; told and got; your defaults; what you aren't sure of. Message the architect in eight lines or fewer.
