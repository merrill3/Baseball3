# 7b2f28 (697): plan, written before any row of this step was read
Paper only. Arm `t6` on `/root/w/c26`; its checksum `e4225206` came back before this was written. Spent seasons 631 to 634. No lever, no arm, no unplayed seed. Read first: `infieldStop()`, `firstStop()`, `hot()`, `groundBall()` and the caller, whole; the brief's own numbers (`t5`: had 70.8 for 66.7, hits 13.2 for 8.7, errors .4 for 1.3).

## What the code says (read, not measured)
- The pitcher has a ball if he is there first (no wait for others in `t6`: `BALL.way` is only `{one}`), at any distance, never by a dive.
- His misplay (`BALL.misplay.P`): under 60 mph a flat .126 x his Hands; from 60 mph .868 x e^(.0327 x (speed - 90)) x Hands, at most .9: about .33 at 60, .45 at 70, .63 at 80, .87 at 90. It costs seconds (exponential, mean 2.1), then he throws. `err` is 0: **no misplay of his can be scored an error; his errors are wild throws only.**
- **There is no ball "off him" in the game:** a ball he misplays stays his, so its hit is counted as his. A ball that gets by him (`BALL.quick`) goes on to whoever is behind and leaves no mark on the play.
- He always throws. "A clean pickup and no throw" can't happen except on a ball nobody got to in time (`hit()`).
- By arithmetic, before any row: 4.1 more balls at his rate are .8 hits, so having too many balls can't be the 4.5; and errors .9 short can move only .9 of 4.5. So the architect's line 3 can only hold if the share moved is far over MLB's errors.

## Rulers
Low balls: launch under 9.5 ours, under 10 MLB (to the tenth: 693's), no bunts, high parks out. "Ended with": 693's fair ruler. Weights: ours on MLB's mix of exit speed x launch x batter's side x men on first or not (`bat` cells finer than the tables), nothing he did in the weights. 693's own weights (`box`) are run once, to show the known row comes back on `t6`. Error: 695's (`rM`, `rO`: the larger of counting and the years' spread), the two joined.

## Readings and rules
**1.** Speed: under 50, 50, 60, 70, 80, 90, 100 up. Launch: under -35, -35 to -15, -15 to 0, 0 to 10. Spray (where it was had; MLB's written place, tracked for infielders): toward third past -7 degrees, middle, toward first past +7. The tables: each of the three alone, then speed x launch, then the ten largest cells of the 84. *A block "holds" the surplus if it has half of it or more and is past two errors.* Beside: through, had by second and short, and their hits, same cells. *"Moving, not new"*: in the block, the hits by everyone together (pitcher, middle men, through) differ from MLB's by less than half of what the pitcher's do. Single cells aren't judged (691a); blocks are.
**2.** Ours: (a) time lost, and he would have won the race at first without it; (b) can't exist in the code, counted as such; (c) no time lost and the throw lost, or time lost and it was lost anyway (told apart); (d) picked up after nobody got to it in time. MLB: his hits with a deflection in the coding or without. Then **every MLB ball coded as off the pitcher, by who ended with it and what came of it**: if those hits are counted as another man's in MLB and as his in ours, the ruler itself makes part of the surplus. *Rule for that:* on "hits he had, plus hits off him that another man or the outfield ended with", the share of the 4.5 that goes is the ruler's; half or more: the surplus is mostly the ruler's. *Caveat told now:* our balls that got by him carry no touch, so MLB's side is widened alone; I give ours' "got by" count as a bound.
*Kinds:* MLB can't split (a) from (c). If our (c)+(d) is at or under MLB's hits with no deflection, a lost throw isn't needed for the surplus; if it is over MLB's by half the surplus or more, it is the kind; between: bounds only.
**3.** By reweighting the same played balls (lost or not lost), no luck between columns: (i) his level `at` and `slow` x k, k for MLB's hits; (ii) `fall`'s form (`fit22`'s), two numbers, pinned by his hits and errors of 100 had in four kinds; (iii) `err` as MLB's fielding errors ask; (iv) the 4.1 balls given away; (v) his throw sooner by up to .3 s (hits with no time lost only, `playSd` .07). Each: hits, errors, outs of 1,000 by part 1's speed bands. *"Would hold the surplus": brings hits within two errors in total without putting any 10 mph band more than two errors out that wasn't.*
*Cause:* "measured" only if part 2's count and part 3's paper agree on the same kind and the same speed band; else "no cause shown".

## Told beforehand (mine)
1. Half or more of the surplus is at 70 mph and up. 3 in 4. (Overturned: under half.)
2. It is not in the middle more than his balls are: the middle has under two thirds of it. 1 in 2.
3. (a) is 70 of 100 of our hits or more; hits with no time lost are under MLB's 8.7. 4 in 5.
4. MLB has 3 or more hits of 1,000 that went off the pitcher and that another man ended with, so the ruler makes half or more of the surplus. 1 in 2.
5. `err` alone at MLB's fielding errors holds under a fifth. 9 in 10.
6. One factor on his level brings the total right but leaves a band out. 3 in 5.
