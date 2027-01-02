# Plan, 7b2g4f (report 750), written and pushed before any count of a new row
Measuring only. Nothing under `js/` or `tools/tests`. Ours: `joined3` on 631 to 634 (spent), 749's copy and recorder, replayed. MLB: 2024 to 2026, balls in play and fouls, Colorado out (ours: the high parks out). No verdict.

## The same code for both sides
Each side becomes one table with the same column names (`who, unit, y, R, mph, ins, z, kind, bs, aa, ad, dep, la, ev, fair`), then ONE function makes each row for both. `unit` = the batter on one batting side (ours: and one season). Launch is rounded to a whole degree on both. Bands by depth: cut at 17.8, 24.0, 28.4, 32.9, 39.6 inches. Pitch side: thirds at -.304 and +.168 ft toward the batter. Pitch kind: fastball (four-seam, sinker, cutter), breaking, changeup or splitter.
Errors: MLB by batter (clustered), with the three years shown; ours the four seasons' spread over 2. Under 30 balls: THIN.
Who is in: parts 1, 2, 4 need a tracked launch, exit speed and bat; part 3 needs only the bat's speed, depth and the pitch (a foul with no exit speed is still a swing that touched the ball).
Ours has glanced balls' exit speed BOTH ways: `evw` as the engine writes it, `ev` with the losses paid (749's `PAID=1`).

## The sign of the bat's direction
Before any row: on fair balls, each batting side apart, both systems: the share pulled (spray past 0 toward the pull side) among balls with direction past +10 and under -10, and the correlation. Plus = pull must hold on all four. The spray's own sign is fixed by the field (right field is pull for a left-hander), not by the direction.

## Rows
- **0.** 749's `part0.py` (output sent to my folder); the checksums; my tables' counts against 356,391 and 372,109, and 42,603 hard air balls at 14.4 foul.
- **1.** Direction steps of 5 degrees from -20 to +30, open at both ends. Two boxes: 95 up at 25 up; 85 to 95 at 10 to 25. MLB: foul of 100. Ours: of 100 balls in the step: glanced, by the lines (every other foul), fair; both exit speeds. A caught foul fly counts as foul only in the lines column of ours (MLB's file of fouls lacks it: its caught foul flies sit with the balls in play; I count ours both ways in the total).
- **1b. Glanced hard air balls put back.** Three ways, all from the recorder's columns. (A, the main one) the engine's own direction rule (`SWING.steer`) run on the ball's own `ad, ins, la - aa, la, ev, lost`, the hitter's spray habit at 0 and control at 1, 20 draws; foul = more than 45 degrees from center. Checked first on our hard air balls that were NOT glanced: the rule's foul share beside the real one, by step. (B) the lines' foul share of our own unglanced hard air balls in the same step. (C) MLB's foul share of the same step. The whole's foul share each way, beside MLB's 14.4; and the same box's balls a game.
- **2.** `dv` = bat speed less the unit's mean on all its touched balls (units of 50 up, `dv` within 10: 737c's own rule). Exit speed on min(dv,2), the stretch 2 to 4, past 4, with pitch speed, five band dummies, side, height, their squares and two kind dummies, inside units. Proof: MLB's FAIR balls give +.909, +.846, +.149. Then on all touched: MLB; ours by `bs` and by the engine's own `dv` (its mean in the unit taken off by the fit); both exit speeds; launch 10 to 25 and all launches. Beside them exit speed's mean, 25th, 75th and 90th percentile by `dv` bin (under -2, -2 to +2, +2 to +4, past +4). Depth: the share by band of balls past +2 and past +4.
- **3.** Bat speed on depth inside units, bands 2 to 5, mph an inch: nine cells (three sides by pitch speed under 86, 86 to 93, 93 up). Proof: MLB's fair four-seamers of 92 up, within .4 ft of the middle, 2 to 3 ft high, under two strikes, +.315. Means, SD, 10th and 90th by 3-inch step 12 to 48, by side and by speed. Ours has no strikes recorded, so the joint rows are all counts. Bat speeds under 50 are left out on both (737c's rule).
- **4.** If room: inside pitches, plain windows 38 to 41 against 26 to 29 inches, hard share, mean, 25th, 75th, 90th; cells of bat speed by pitch speed, then with kind and height (three steps) as well; the two windows' cells weighted alike (overlap weights), one code for both.

## Told beforehand (mine)
1. Our glanced share of hard air balls is nearly flat by direction (every step from -15 to +25 within 8 points of the whole): 7 in 10.
2. Without the glance, our middle directions' foul share (-5 to +10) is under 3 of 100: 3 in 4.
3. By the engine's own `dv` our first piece is steeper than MLB's .91 (1.0 or more) and the last piece is above MLB's .15: 3 in 5.
4. Our balls past +2 sit less far out than MLB's: under 42 of 100 in bands 5 and 6 for 48: 7 in 10.
5. Our bat speed spreads less than MLB's at 12 to 18 inches (SD smaller by 1 mph or more): 3 in 5.
