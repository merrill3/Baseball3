# R2.4 step 4b19: a hitter's own slow swings (the brief)

*Dec 25, 2026 (Korean time); the architect, session 3; Claude's default under the owner's rule "look at the distribution, not just averages". Measure, then fit on the joint point; nothing goes into `js/`.*

**The question:** do hitters take slow, off-balance swings as often as MLB's, on the same pitches and counts, with the same soft contact?

**Starts from:** 4b14's point `u1` (500, part 9 has the commands). **Read:** 496f, 496g, 498a, 500, 500a, `gap-scan.md`, the debt list in `map.md`, `r24arch/slow.py`, `steep.py`.

## What is known (`slow.py`: MLB 2024 to 2026; ours `u1`, 104 to 106; bat speed less the hitter's own median)
| | MLB | Ours |
|---|---|---|
| Swings 8+ mph under / 16+ under | **9.9 % / 3.9 %** | **1.8 % / 0** |
| The 1st, 5th, 10th in 100 (every tracked swing) | -38, -13, -8 | -9, -6, -5 |
| 8+ under, pitch in the zone, then up to .25, .5, 1 ft off, farther | 5, 13, 20, 30, 50 % | 1.7 to 2.0 % everywhere |
| 8+ under, before two strikes / with two | 7.7 / 13.5 % | 1.3 / 2.5 % |
| Misses: 16+ under, 12 to 16, 8 to 12, 0 to 4 over | 61, 33, 28, 24 % | (none), 25, 25, 25 % |
| Launch in play: 12 to 16 under, 8 to 12, 0 to 4 over | 0, 4, 16 degrees | 15, 15, 14 |
| Share of slow swings, hitters' 10th, 50th, 90th | 7, 10, 13 % | 1.2, 1.8, 2.4 % |

**So ours are chance, and MLB's have a cause:** the hitter is fooled or reaching. *First settle* which of MLB's slowest (under about 50 mph) are half swings, which our game counts as takes or not at all; the checkpoints leave them out (their 1st in 100 is -15.8).

## Do (branch `claude/r24-04b19-1`, report **502**)
1. **Measure MLB:** slow swings by place, count, type and by how far off the timing was, and what each gives (misses, fouls, launch, exit speed, hits). Which of these the slowness causes and which only come with a bad pitch to hit: hold place, type and count.
2. **A reach check:** a swing slows by how badly the hitter was fooled or how far it reaches (what the engine already knows: the *when* and *where* errors, the place, two strikes), beside a smaller `SWING.batSd`. No list of odds by place.
3. **Fit to places:** the table above, at three hitters (few, middling, many slow swings). Expected numbers written before play.
4. **104 to 106 first,** two settings at most; then once on **481 to 488.** 353 to 400 and 425 to 472 stay unplayed.

## Gates
| | MLB's | Gate | What it trades against | Later step |
|---|---|---|---|---|
| Swings 8+ under, all / off the zone by .5 ft on | 9.9 / 30 to 50 % (half swings settled) | within a fifth | mean exit speed | |
| The checkpoints on own bat speed (1st, 10th, 25th, 75th) | the list | 2 allowances | | |
| Misses and launch of slow swings, place held | step 1's | within a third | strikeouts; grounders | |
| Mean exit speed, 95+ mph share, 110+ share | the list | no farther than `u1` | homers | 4b21 |
| 4b14's gates (A, B, the league's) | 500, part 1 | still hold | | flies: 4b15, 4b21 |
| Pitch lines (`rulej.json`) | | at most 8 of 490 out | | 4b21 |

**Expect the middle to move:** if slow swings come in, the usual swing must be a little faster, or exit speeds fall. Say which number pays, and add it to the debt list if it leaves MLB's.

**Recorded, not gates:** worths with their parts (Raw Power, Contact, Barrel, Velocity); soft flies' hits; flies at 100 to 105 mph and 25 to 35 degrees; liners at 90 to 100 mph (498a).

**Report also:** all 114 checkpoints before and after on the older ruler (`gap-scan.md`, last line), spot the fake, `steep.py`. If it can't be done with a cause, stop and write to the architect.
