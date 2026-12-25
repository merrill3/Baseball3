# R2.4: the swing and the ball (4b9, 4b9b and 4b12 joined; the brief)

*Dec 25, 2026 (Korean time); the architect, session 3. It starts from 4b8's engine (`gametest` checksum 2f46565d). Claude's defaults; the owner's rule is "match MLB". Kind: ship, in three packets on copies, then a reader, then the build. It counts as 4b9's second try (`state.md` 492a).*

**The question:** can a bat with a true path, and a ball that isn't punished for being met deep, give MLB's misses and fouls by place, height and type **and** MLB's order in how hard each type is hit, with the league's totals still right?

**Read:** `state.md` 490 to 494a, and the tools in `tools/lib/audit/r24-04b9/`, `r24-04b9b/`, `r24-04b12/`.

**Start from:** 4b9's mend (`r24-04b9/second/mend.json`); 493's path (`arm-2.json`, `meet.patch`); 494's P3 (`arms/P3.json`, `lever.py`). They were fitted on different points, so everything is refitted.

## Packet 1: the swing, the look and the rule (branch `claude/r24-04b9j-1`, report **495**)
1. **The look, before any fit:** fly balls met far in front (over 42 inches). Ours leave at 86 and 79 mph, MLB's at 93 and 87 (494). By type: how many, how hard, how high, homers and run value; which loss in `pitch.js` does it; what mending it would give slow pitches in homers and run value, by arithmetic. Is it the reason sweepers and curves get too good? **Say yes or no.** Send the architect the run value table: the limit on run value by type is set from it, between 0.16 and 0.25 on average and at most 0.35 for one type, **before packet 2's fit.**
2. **The swing, by arithmetic:** the path (height, rise) and the scatter's edges, together with 4b9's places, `reach`, the spread by strikes and the fouls. **Use fewer numbers if the path makes some of 4b9's needless,** and say which: `missAt` by side, `TYPE.chase` for sinkers and cutters, fouls by type.
3. **Up to 8 seasons** (seeds 104 to 111) to see that arithmetic and play agree on misses, fouls and strikeouts. Homers, launch and BABIP will be off: that is packet 2's.
4. **The joint rule, written now:** 4b9's gates (places, fouls, in play, strikes); 493's (part 6); 494's (part 6); every league line of 4b8's rule. Mark each line: judged against MLB, or held to today's. **Lines that this step must move** (launch angle and ground balls by type, exit speed, homers by type) are judged against MLB: no farther than today beyond noise, and say where that can't hold. Size the noise from stored seasons. Name every pair of lines that pull against each other.

**Packet 1's own gates:** misses by height and type at most 3.0 off MLB on average (the point 4.4); fouls 3.4; the side of the ball 13; four-seamers just inside the bottom at most 18 %; 4b9's place, foul and strike gates; strikeouts 22.0 to 22.8. If they don't hold, stop and say which.

## Packet 2: the ball (branch `claude/r24-04b9j-2`, report **496**)
**Read first:** `state.md` 492b to 495c, `tools/lib/audit/r24-04b9j/` (plan, tools, `rulej.json`, `arms/j4.json`). `js/` stays unchanged.

1. **What are the ratings worth, and why did it move?** Before any fit.
   - Ten points, runs a game (6,000 paired games): Raw Power +105 % on today, Velocity -47 %, Contact +13 %, Barrel -23 %. Contact and Barrel hold.
   - **Take the change apart:** the path, the edges, `contactAll`, the depth change, launch up. Which one moves Velocity, which one Raw Power? Use games, not seasons; pair the seeds.
   - **MLB's price, if it can be had:** a mph of a pitcher's own fastball in run value (between pitchers with shape and place held, and the same pitcher a year apart); a mph of a hitter's bat speed or best exit speed in run value. Put ours on the same measure, in mph and not in points. Say if it is steady enough to use.
   - **Send the architect this table** before the fit. MLB's price decides where it is steady. Otherwise: Velocity at least three quarters of today's, Raw Power within a third.
2. **The swing's small refit:** cutters' `chase` free up to 3.4, sinkers' at 2.0. Strikeouts at 22.2 or more as a difference from today on 22.23.
3. **The ball,** by arithmetic first, in this order, because each moves the next:
   - launch counted in shares of the core (MLB agrees clearly, 495): the spread of launch, so pop-ups and grounders both;
   - early swings: a smaller loss on flies that starts later (MLB falls off past 42 inches), **more** loss on front grounders;
   - `lift` by type, `heightLA`, `depthLA`: launch is about 4 degrees too high on every fastball;
   - the depth change and the off-centre part in inches, refitted;
   - the level (`collision`, `attack`) last.
4. **Play it:** fit on 104 to 127 and 329 to 352. **At most 24 seasons in all, at most four settings.** The last setting gets at least 8.
5. **Limits set from play, not after it:** once early flies are mended, send the architect homers by type; 0.7 a type and 0.45 on average are provisional. Then the final fit.

**Gates:** `rulej.json`, all of it, with 495b's changes. Aim inside, not at the edge: homers **1.10 to 1.18**, BABIP .289 to .295, walks under 8.7, runs 4.35 to 4.55. Run value by type 0.20 on average, 0.35 for one type.
**Stop and report** if two lines can't both hold, if the worth of a rating can't be kept, or after the fourth setting.
**Hand over:** one frozen setting for packet 3, the tool's chance on the seasons played, the lines nearest their limits.

## Packet 3: the check and the read (report **497**)
🚩 **The rule below is being rewritten (`rule2.md`, report 501; `state.md` 496v): "no line missed" and the worth against today's no longer hold.**

One frozen point. The check: **48 fresh seasons, 425 to 472**: no line missed, and 75 % or more by the tool. Then the read, once, on **377 to 400**. The build's judge keeps **353 to 376**. Guards rehearsed on a pass: tests, both ladders, worth of the ratings (velocity at least three quarters of today's), old save, season time.

## Always
- `js/` stays unchanged. Nothing is refitted on the read's seasons.
- If two lines can't both hold, say so before a fit, and which number would free them. If this brief holds a number still that must move, write to the architect.
- No exit speed set by type. A cause, or a measured fact about the swing.
