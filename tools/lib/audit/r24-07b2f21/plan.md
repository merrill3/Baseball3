# 7b2f21 (690): plan, written before any row was read
Paper only. Arm `t5` on `/root/w/c20` (checksum `a75a19bb` came back before this was written), spent seasons 631 to 634, one recorder (`rec21.js`). No lever, no arm, nothing fitted for the game, no unplayed seed. The code was read first (`hop()`, `flight()`, `infieldStop()`, `firstStop()`); no row was.

## What the code says (read, not measured)
- At a bounce the forward speed changes by the grip `d` and by the loss `min(loss x (1 + up) x downward speed, half the forward speed)`. `loss` is .1125 x (forward / 95) squared, plus .1 inside 13 ft (`circle`). A steep ball is slow forward, so the first term is nearly nothing (.02 at 40 ft/s): **on a steep chop nearly all the loss is the flat .1 of the dirt circle.** By hand a ball at -58 and 55 mph goes in at about 43 ft/s and loses about 9 of it, the push gives 4 back.
- The men: whoever is soonest where the ball is under his reach; the catcher only to 40 ft. Nothing varies at the bounce: two balls with the same launch, speed and spin bounce alike.

## The readings and their rules
**1.1** Balls under -20 and under 70 mph, four bands (-66 up, -65 to -51, -50 to -36, -35 to -21) by speed (under 40, 40, 50, 60). Medians. Each ball flown twice more: as in `t5`, and with no push (`share` 0).
**1.2** Kept = forward speed out / in at the first bounce. *Asked for:* the same ball flown with the kept share set to .1, .2 .. 1.2 at the first bounce only (later bounces as in `t5`), our men asked who has it; the share at which our median is MLB's. *It leans on the men, on the later bounces and on MLB's written feet.*
**1.3** Who (MLB, ours) and seconds, where a list gives them. **Ball or men:** every man's first step made .2, .4, .6 s sooner on `t5`'s ball. If .4 s sooner still leaves our median more than 5 ft past MLB's, the men alone can't be it. If .2 s is enough, they can. Between: not settled.
**1.4** Width = 10th to 90th. Share of the variance of feet that launch and speed explain inside a cell (a plane plus squares), MLB and ours; what is left of ours: direction, spin, the men. A bounce that varies: each ball's kept share drawn normal (mean, sd), cut at .1 and 1.2, laid over the grid of 1.2; per cell the pair nearest MLB's three percentiles, and one pair for all cells under -50. *A width is a measure, not a cause.* "The bounce varies" would need a second reading (told now: MLB's width should then be wide inside one man's balls too, not only from who has it).
**2.** 681's readers (`rec666.js`, `rows15.py`) with `t5`, `t3e` beside. **Still short** = outs within 10 ft (three rows together) 6 or more of 1,000 under MLB's and past two errors; "mended" = within two errors; between, say so. Double plays of 100 chances the four have.
**3.1** Launch 10 to 16, 95 mph up, right-handers, high parks and home runs out. All such balls are the bottom, whoever had them. Direction: MLB's written place; ours the place it was had. Checks: only balls an outfielder had; ours by the ball's line at 55 ft; launch 10 to 13 and 13 to 16 apart. The brief's rule: strip -10 to -5 at 1.3 or more and past two errors, the bat; within 1.15, short's hole; between, not settled. Error: the larger of counting and the years' spread, ours joined.
**3.2** Savant's tracked infield plays (openly published, one request at a time) give a starting place per play. Short against right-handers: degrees and depth, middle and spread; ours his place on the same kind of ball (balls hit to him or by him). If the list only has balls hit his way, ours is cut the same way.
**3.3** Low balls short had, of 1,000 low balls of right-handers, by 5 degrees from -30 to +10 and by speed (under 75, 75, 85, 95 up).

## Told beforehand (mine)
1. `t5` keeps .80 to .95 of the forward speed at -65 to -51 (50 mph). 2 in 3.
2. MLB's feet there ask for .5 to .75. 1 in 2.
3. The men .4 s sooner still don't reach MLB's median there. 1 in 2.
4. Launch and speed explain under a third of MLB's variance inside a cell. 3 in 4.
5. Within 10 ft the four are 5 to 9 of 1,000 short on `t5`. 3 in 5.
6. The strip is 1.15 to 1.3 at launch 10 to 16: not settled. 2 in 5 (within 1.15: 2 in 5; past 1.3: 1 in 5).
7. Short stands within 2 degrees and 4 ft of MLB's against right-handers. 3 in 4.
