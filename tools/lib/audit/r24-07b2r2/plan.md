# 7b2r2, the lead at contact and two rules: the paper, and what I told before any season was played with them (Dec 28, 2026)
Base: `r24-07b2f2-turn/arms/t1.json`. Written after the base's seasons 104 to 107 and MLB's plays were read, before any season with the new levers.

**Paper**
1. **Lead** (`lead50.py`, 10 50 90 of 100): ours at release 14.1 16.0 17.8 off first and 22.1 24.0 25.9 off second (at contact 2 ft more: 5 ft/s for .4 s); Savant's 11.9 13.5 15.1 and 15.4 17.2 18.9. Ours is too far by 2.5 and 6.8 ft, and a little too wide (3.65 and 3.76 ft from the 10th to the 90th, MLB 3.2 and 3.5). So: 13.5 and 17.2 at release; each foot of a runner's own lead counts .88 and .93; the walk after it 2.5 and 2.3 ft (16.0, 19.5 at contact).
2. **The walk's size isn't published.** Savant gives two points, at the pitcher's first move and at release: 10.4 to 13.5 and 13.3 to 17.2, so 3.1 and 3.9 ft in the 1.05 s of our delivery. If he keeps that pace for the ball's .4 s he walks 1.2 and 1.5 ft; if he has been gathering pace evenly, 2.4 and 3.0. Ours, 5 ft/s, is 2.0. The brief's 2.5 and 2.3 sit inside; off by 1 ft at most, .04 s.
3. **Third base isn't published** (the page has second and third as targets only): ours stays.
4. **A steal doesn't see it** (`rec50.js` reads the odds with the new lead on and off): `stealMargin` and a going runner's start read `lead` and `secondLead` only.
5. **G on MLB's plays** (`cases50.py`): of flies an outfielder catches with a man on third under two out, 11 of 100 are over 50 degrees (ours 12); he scores on 23 (2024 to 2026: 18, 26, 25), and 15 of 100 tries are out. From second he goes on 3.
6. **H:** 6 of 100 singles with a man on first and two out come on a full count; he makes third on 76, on other counts 40 (error 2). Doubles: 79 and 54 (error 3).

# Told for `arms/l1.json` (104 to 107; `told50.py`, and 549's trials)
| Row | MLB | Base | Told | Passes? |
|---|---|---|---|---|
| Lead at release, first; second | 11.9 13.5 15.1; 15.4 17.2 18.9 | 14.1 16.0 17.8; 22.1 24.0 25.9 | 11.9 13.5 15.1; 15.5 17.2 19.0 | yes |
| ... at contact | not published | 16.1 18.0 19.8; 24.1 26.0 27.9 | 14.4 16.0 17.6; 17.8 19.5 21.3 | read |
| **Scores from third on a fly over 50 degrees** | 23 | 0 | **8** | **no.** Our throw home is .37 s too quick (549's mend E, not mine); with that he would score on 27 |
| Two out, full count: third on a single, full less others | 36 (76, 40) | 1 | 98, 61: 37 | yes |
| ... scores on a double | 25 (79, 54) | -4 | 90, 54: 36 | **no**, a little over (up to 33) |
| Steals: tries, success a team-game; pickoff errors | | .795, .785 | the same, within 3 of 100 and .5 | yes |
| First to third (by outs) | 33 (28 29 42) | 59.9 (57 55 66) | 56 (51 50 64) | read |
| Second to home | 68 (46 58 90) | 85.5 (74 78 97) | 79.5 (65 71 93) | read |
| First to home, a double | 40 (26 33 55) | 44.5 (35 37 56) | 44 (31 37 57) | read |
| Third to home, a fly; second to third | 80; 30 | 67.5; 30.4 | 68.5; 30 | read |
| By sprint speed; by field | 549 | | every step down by the same 3 to 7; the slope stays too steep | read |
| Outs of 100 tries, the five rows | 2.0 3.1 7.1 2.3 3.7 | 2.7 1.2 4.0 3.1 4.9 | 3.3 2.0 4.5 3.5 5 | read |
| Double plays; force outs at second alone (of 100 chances) | .73; 23 | .567; 24 | .575; 25 | read |
| Doubles, triples, homers, hits of 100 low balls; 548's bands | | t1's | the same | yes |
| Exit speed, launch, direction; fouls, strikeouts, walks; `whole`, `hitspread` | | t1's | the same | yes |
| Runs; sacrifice flies | 4.45; .265 | 4.60; .226 | 4.52; .22 | read |

**I expect two failures:** flies over 50 degrees (by a cause on the "not yours" list) and, narrowly, doubles on a full count.
