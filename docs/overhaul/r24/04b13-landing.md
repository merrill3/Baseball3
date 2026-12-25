# R2.4 step 4b13: where balls land (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3. Claude's defaults inside the owner's choices ("Yup, move it up", `state.md` 495l; "match MLB"). R2.5a (liners and doubles) moved up and joined with choppers, flies and pop-ups. Own two tries. It starts from the swing and the ball's frozen point `k4` (`tools/lib/audit/r24-04b9j/ball/arms/k4.json`) with `TYPE.FS.lift` -13.7 for -12.7.*

**The question:** can one set of causes in the bounce, the fielders and the flight make each kind of ball a hit as often as MLB's, with BABIP, doubles, homers and runs still right?

| `k4`, 12 seasons | Grounders (under 10 degrees) | Liners (to 25) | Flies (to 50) | Pop-ups |
|---|---|---|---|---|
| Hits a ball: MLB | .266 | .642 | .259 | .015 |
| Today / `k4` | .289 / **.314** | .676 / .664 | .222 / **.204** | .003 / .001 |
| Share, %: MLB / `k4` | 43.8 / 43.6 | 22.0 / **20.4** | 23.8 / 24.9 | 10.4 / 11.2 |

**The trap, by arithmetic:** with MLB's hit rates on `k4`'s shares, hits a ball in play drop by about .010 (.323 to .313; MLB .321). The missing liners (1.6 points) are most of that. So hit rates alone can't end right: either the shares move too, or BABIP leaves its range (.289 to .295). Say early which.

**Read:** `state.md` 496 (parts 4, 4b), 496a; 211 to 216 (the infield's levers, the liners' doubles, `onRun`), 398 (the fix that reached the liners and cost doubles) and `phase2-r25.md` on "a's trade".

## Packet A: measure, and find one point by arithmetic (branch `claude/r24-04b13-1`, report **498**)
1. **The table, MLB beside `k4` and today:** hits, singles, doubles, triples, homers and errors a ball, by launch (at least the 12 bands of 496) and exit speed. Which cells carry the four gaps? Bunts out.
2. **A cause for each, before any fit:**
   - **Choppers and grounders:** the bounce (`BALL.bounceUp` 0.42; 0.30 goes halfway) and, under 60 mph, the throw on the run. Is there a source for how high a ball comes off a big-league infield? `bounceUp` works on the outfield's bounces too: singles, doubles off the wall and extra bases move with it.
   - **Flies:** is it hang, distance, where outfielders stand, how fast they go, or that our highest flies are hit too hard (`k4`: +1.4 to +3.7 mph past 35 degrees)? Bloops and gaps apart.
   - **Pop-ups:** what MLB's 1.5 % are (shallow, foul side, wind, nobody calls it), and whether anything of ours can give them.
   - **Liners:** too many hits short or deep? Where do the 1.6 points of missing liners go?
   - **Doubles:** what each change costs or gives.
3. **Each lever alone,** in replays or paired games (600 to 1,500 games, the same seeds), then **one joint point** by arithmetic. No lever that sets a hit chance by class: causes only.
4. **Play it:** at most 12 seasons on seeds 104 to 127, at most two settings. Judge: `rulej.json`, all of it, plus the table of point 1.

**Gates (provisional; send the architect your noise and I rule before you play):** hits by class no farther from MLB than .010 for grounders, liners and flies, pop-ups halfway at least; choppers under -20 degrees at 17 % or less; sinkers' run value inside 0.35; BABIP .289 to .295; homers 1.10 to 1.18; doubles and triples a game no farther from MLB than today; runs 4.35 to 4.55; errors as MLB's; each fielding rating's worth and Speed's within a third of today's.
**Stop and report** if two can't both hold, or after the second setting.
**Hand over:** what is mended, what isn't and why, one frozen joint point (swing, ball, field), the tool's chance, the nearest lines.

Then: the check on 425 to 472 and the read on 377 to 400 (packet 3 of `04b9j-swing-ball.md`, report 497), an independent reader, the build.

## Always
- `js/` stays unchanged; copies only. Seeds 353 to 400 and 425 to 472 stay unplayed.
- Plain parks: no big walls or odd shapes in the tests.
- If this brief holds a number still that must move, write to the architect before a fit.
