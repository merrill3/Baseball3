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

## Packet 2: the ball (report **496**; dispatched after 495 is ruled)
The depth loss off, the bat faster in front, launch by depth and height, `lift`, the off-centre loss partly in inches, balls met far in front, then the level. Aim for homers of **1.10 to 1.18**, BABIP and walks off their edges. The swing may be nudged, not remade. Fit on 104 to 127 and 329 to 352.

## Packet 3: the check and the read (report **497**)
One frozen point. The check: **48 fresh seasons, 425 to 472**: no line missed, and 75 % or more by the tool. Then the read, once, on **377 to 400**. The build's judge keeps **353 to 376**. Guards rehearsed on a pass: tests, both ladders, worth of the ratings (velocity at least three quarters of today's), old save, season time.

## Always
- `js/` stays unchanged. Nothing is refitted on the read's seasons.
- If two lines can't both hold, say so before a fit, and which number would free them. If this brief holds a number still that must move, write to the architect.
- No exit speed set by type. A cause, or a measured fact about the swing.
