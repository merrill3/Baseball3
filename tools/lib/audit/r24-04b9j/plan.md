# The swing and the ball, packet 1: method and expectations, written before any count of mine

*Dec 24, 2026 (UTC). Brief: `docs/overhaul/r24/04b9j-swing-ball.md`. Known to me when I wrote this: 490 to 494a with their tables (so P3's fly balls by depth, `r24-04b12/out/late-P3.txt`), the three folders' code, `js/core/pitch.js`. No pitch counted and no season played by me.*

## 1. The look: balls met over 42 inches in front
**Recordings.** The stored seasons keep sums, not pitches. So I replay settled points on seeds they were already played on: today, P3 and 4b9's mend on 104 and 105, today also to 107 if needed. These bring no new evidence and are **not** counted in the 8 seasons (my default, flagged in the report).

**MLB:** 2024 to 2026, tracked swings, as 494. **By type:** share of balls in play met over 42 in, exit speed, launch, ground balls, homers, and the worth of a ball (runs, the same prices for both sides: homer 1.67, triple 1.32, double 1.05, single 0.74, out 0; an out costs the same on both sides).

**Which loss:** the kept shares in `evOf` (off centre, along the bat, timing, depth) on those balls, and the same after setting each to none.

**What mending would give:** three sums by arithmetic, each run value by type, by the ball's share and worth:
- **a.** our front balls made MLB's own (share and worth): the most any mend there can give;
- **b.** only their worth;
- **c.** the smallest mend in the engine I can name.

**The answer is "yes, it is the reason" only if** (a) closes at least half of what sweepers and curves, together, are too good for the pitcher by, with P3's numbers. Otherwise it is "no", and I look for the depth or launch band that does.

**My guess (a hypothesis):** it isn't mainly a loss of speed. Out front MLB's bat is on its way up (attack angle 18 degrees), so a fly ball there is met squarely and a grounder is rolled over weakly. Ours leaves that ball on the same plane as at 34 inches, so a fly ball out front is met under its centre and pays the off-centre loss.

## 2. The swing, by arithmetic
Swing by swing on recorded swings, as 4b9 and 4b9b did, both sets of gates in one fit: 4b9's places, types and strikes (`surf9.npz`), and 493's cells of height and type with the side of the ball. The arithmetic gives only the **change** from a point that was played; that point's own seasons say where it stands (4b9's `next9.py` way).

**Numbers to start from:** the mend with 493's `meet` and edges.

**Fewer numbers.** One full fit, then each taken out and everything else refitted:
| Out | What it says |
|---|---|
| `missAt` inside and outside one number | the sides need no difference |
| `missAt.lowFast` | fastballs need no edge of their own |
| `missAt.round` | corners |
| `TYPE.chase` for sinkers, cutters back to 0.7 | the path explains them |
| fouls: one number for every type (then two, then speed in its place) | the path explains fouls by type |
| `fairShare.off`, `.one` | |

**A number is needless if** without it no gate of packet 1 comes within two standard errors of its limit that wasn't already, and the average gaps grow by less than 0.1 point (cells) and 2 % of today's (4b9's averages).

## 3. Seasons
At most 8, seeds 104 to 111, on one copy with the levers of 4b9, 4b9b and 4b12. **The ball is P3's** (depth loss off, launch by depth), as a stand-in: it doesn't change a miss or a foul, and packet 2 gets recordings near its own start. First setting on 104 to 107; if it needs a change, the second on 108 to 111. If the first holds, it gets all eight.

**Gates** as the brief says: misses by height and type at most 3.0; fouls 3.4; side of the ball 13; four-seamers just inside the bottom at most 18 %; 4b9's place, foul and strike lines (`second/rule2.json`, lines 1, 2, 3); strikeouts 22.0 to 22.8.

## 4. The joint rule
Written as a rule file for the shared judge: every line of 4b8's and 4b9's rule, 493's and 494's gates. Each line marked "against MLB" or "held to today's". Noise from the 24 stored seasons of today's engine where the line is stored; for the new lines, from today's replays and the 8 seasons. Then the pairs that pull against each other, from how lines move between stored arms.

## What I expect
| | Odds |
|---|---|
| Our front balls are fewer than MLB's (share of balls in play) | 60 % |
| Off centre is the loss that differs most from what MLB shows there, not timing | 55 % |
| Front balls are the reason sweepers and curves are too good (my half-or-more test) | 35 % |
| They are part of it: 15 % or more | 80 % |
| Fly balls at every depth past 30 inches, not only front ones, are the larger part | 65 % |
| The path makes `TYPE.chase` for sinkers and cutters needless | 35 % |
| It makes one side number enough | 25 % |
| It makes fouls by type needless (one number for all) | 40 % |
| It makes `lowFast` needless once refitted together | 35 % |
| One fit holds both sets of averages by arithmetic | 85 % |
| Every single line of 4b9's places, fouls and strikes holds too on the first setting | 40 % |
| Strikeouts inside 22.0 to 22.8 on the seasons | 80 % |
| Packet 1's gates all hold after at most two settings | 65 % |
| The joint rule has at least one pair that can't both hold as written | 60 % |

## 7. The last setting, `j4` (written before it is played, Dec 25, 2026)
**Why:** the architect asked for a cap of 2.0 on sinkers' and cutters' `chase` if their misses part from MLB far off the plate. In `j3` they do (`out/far.txt`): sinkers outside miss 10 points too often from 0.3 ft on, cutters inside 11 to 21 too rarely.
**Two strikes, looked into first** (`two.py`, `who.py`): no fault in the arithmetic. On a setting's own swings it is right to about 0.1 points at every count, so the order of `oneStrike`, `twoStrike` and `fairShare` is right too. Hitters' Contact at two strikes is the same in arithmetic and in play. What moves is the pitches: with two strikes, play has more off-speed pitches and more of them off the plate, worth some 0.2 points. The rest was the yardstick: seeds differ by up to 0.4 points in today's own misses there. **So strikeouts are judged as the difference from today on the same seeds:** one season's difference scatters 0.12 to 0.17, four seasons' error is about 0.08.
**The point:** fitted on `j3`'s swings, both `chase` at 2.0, misses with two strikes held a little higher, cutters' `reach` +0.4 % by hand for their whiffs.
**Predictions:** misses by height 2.9 to 3.0 (`j3` 2.83); strikeouts 22.2 on today's 24-season scale, 85 % inside 22.0 to 22.8; every other gate holds, 65 %; sinkers outside within 5 points of MLB at every distance; cutters far down and far outside *further* from MLB than in `j3` (17 to 20 points beyond 0.9 ft).
**Stop after it, whatever comes.**
