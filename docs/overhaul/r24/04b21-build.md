# R2.4 step 4b21, the build: each pitch type at the bat (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default. Fit on the joint point; nothing goes into `js/`.*

**The question:** is each pitch type hit as hard and as high, missed and fouled where MLB's is, and does squaring the ball up pay what MLB's does?

**Starts from:** 4b22's point `w2` (`tools/lib/audit/r24-04b22/arms/w2.json`; 504, part 8 has the commands), with the type table of `tools/lib/audit/r24-04b21/arms/v1.json` as the first guess, not as a point: it was fitted on `u1`, before slow swings and the steep-swing fade. **Read:** 502, 502a, 503 (all of it), 503a, 504, 504a, the debt list in `map.md`.

## What is known (503)
- **The cause of exit speed by type:** the bat's middle has one line for every type, and an off-centre ball loses the same 5 to 6 % whatever was thrown. MLB's types each have their own. The pitch's own speed is already right; slow swings aren't it.
- **Set the middle first, then the launch, then the loss.** The loss alone takes changeups' homers away.
- **Barrel:** ours only makes bad contact less bad. MLB's better hitters also meet the ball nearer the bat's middle: `SWING.squareOff`.
- **What can't both hold:** changeups' softest balls and their homers. The homers stay (503a).

## Do (branch `claude/r24-04b21-1`, report **505**)
1. **Rehearse the whole plan first,** by arithmetic and loose games: refit on `w2`, then read every gate below and the pitch lines as far as they can be read. Name any gate that can't be met, and any that can't be read. **If one can't be met, write to the architect before building.**
2. **Refit in 503's order:** middle, slope, edges, chase and reach by type; fair core; launch, then loss; `squareOff`. `TYPE.*.lift` and `SWING.evSd` are debts from 4b19: set them by what MLB shows, and say what is left of each.
3. **The table must not be a trick** (503a). Before any season: (a) a pitch *between* two types (a hard changeup, a slurve, a cutter that rides) lands between them, with no jump; (b) a better pitch of one type is worth what it was (`v1`'s sinker and sweeper chase numbers are very large, and that lever grows with the pitch's grade); (c) the fit is read once on MLB's 2021 to 2023, which it wasn't fitted on: exit speed and misses by type.
4. **Expected numbers first,** then 104 to 106 (two settings at most), then once on **497 to 504.** 353 to 400 and 425 to 472 stay unplayed. Seeds go on the spent list only after they are played.

## Gates
| | MLB's | Gate | What it trades against | Later step |
|---|---|---|---|---|
| Exit speed by type, 8 types | 503, part 1a | 1 out at most of the rule's bands | homers by type | |
| Misses by height and type | 0 off | 1.3 points off or less (`u1` 3.0) | strikeouts | 11 |
| Four-seamers missed at the bottom | 9.8 % | 12.0 % or less (`u1` 17.9) | their launch | |
| Homers a 100 balls: changeups, splitters, curves, sinkers | 3.6, 3.5, 4.5, 3.1 | the rule's bands | launch | 4b15 |
| Run value by type, the worst | 0 | .25 or less (.33) | the mix | 4b20 |
| Barrel, ten points | +.17 to +.25 | the same (error .02) | homers | 11 |
| The league, and 4b19's and 4b22's own gates | 502, 504 | still hold; **doubles' stop 1.65, BABIP's stop .300** | | 4b15 owns both |
| **Pitch lines** (`rulej.json`) | | **8 of 490 or fewer** | | |

🚩 **No third open miss.** 4b19 left doubles and 4b22 left pitch lines open. This step refits what the pitch lines read, so it is the one that must bring them back. If it can't, it isn't taken as a starting point.

**Recorded, not gates:** changeups' 10th in 100 of exit speed; fouls by type and which side; soft grounders; 110+; worths of Contact, Velocity and Raw Power with their parts (`w2`'s weren't played: play them beside); `steep.py`'s fifths.

**Report also:** all 114 checkpoints before and after on the older ruler, and spot the fake.
