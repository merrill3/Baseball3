# Outside question 23: the catcher, the pitcher and the third baseman on a weak chop, and how high a steep chop comes up (written Dec 29, 2026; sent Dec 29; answered and tested Dec 29, `state.md` 660)
Written by step 7b2h8 (`state.md` 648); numbered and given its context by the architect (648a). It follows question 15 (`chop-first-bounce.md`). Held: one question goes to the owner at a time.

```
I'm building a baseball simulation whose fielding of ground balls is checked against MLB's public data (Baseball Savant pitch-level files, 2024 to 2026; bunts and Denver left out). Please use web search, and keep apart (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back where our framing looks wrong.

WORDS
- "Chop" = a ball launched more than 30 degrees downward. "Hits of 100" = base hits per 100 such balls. "Who has it" = the first fielder to touch the ball (Savant's hit_location).
- "The push" = the forward speed a spinning ball gains or loses from the ground at its first bounce.
- "Share kept upward" = upward speed just after the first bounce divided by downward speed just before it.

WHAT MLB SHOWS (counted by us; each year alike unless said)
1. A league-season has about 6,700 chops at 30 to 95 mph and about 1,010 hits on them. By exit speed: 30 to 50 mph 636 chops and 120 hits; 50 to 60, 1,215 and 231; 60 to 70, 1,631 and 300; 70 to 95, 3,181 and 358.
2. Who has it at 30 to 50 mph, share of 100 balls, then hits of 100 when that fielder has it: catcher 18 and 9 to 12; pitcher 50 and 11 to 14; third baseman 17 and 38 to 54; first baseman 9 and 5 to 12; second baseman and shortstop together 6 and 19 to 36.
3. The same for chops steeper than 45 degrees down at 70 to 95 mph: pitcher 25 and 9 to 14; third baseman 36 and 32 to 38; first baseman 16 and 7 to 12; second and short 23 and 25 to 37.
4. Where it is picked up, feet from home (10th, 25th, 50th, 75th, 90th percentile), at 40 to 50 mph: catcher 5 8 12 19 24; pitcher 26 35 45 55 62; third baseman 50 65 85 96 107 (by the scorer's hand-set mark, which at third sits about 6 ft nearer home than tracking on plays we could join).
5. Hits rise with the batter's sprint speed: on chops under 70 mph, 3.3 more hits of 100 for each ft/s (error .3; each year 3.1, 3.3, 3.6). By who has it: second and short 7.5 (.7), third 3.3 (.7), first 2.8 (.6), catcher 2.3 (.9), pitcher 1.4 (.4).
6. Where chops first land: the middle is 1.6 to 2.1 ft in front of the plate's front edge (10th to 90th: .3 ft behind to 3.6 ft in front). 3 to 5 of 100 land on the plate itself (up to 11 of 100 for the steepest, hardest). At the same speed, angle, direction and batter, landing on the plate is worth 4.4 more hits of 100 (error 2.2).
7. By the ball's downward speed at its first bounce (55 to 70, 70 to 80, 80 to 90, 90 to 100, over 100 ft/s), hits of 100 are about 12, 14, 17, 23, 29.
8. Catchers' sprint speeds: 24.5 25.1 26.1 27.2 27.6 ft/s (10th to 90th). Catchers are down on one knee on 95 of 100 pitches.

OUR SIMULATION
9. The catcher: first step .41 s after contact, runs 25 ft/s (from a stand, gaining 20 ft/s each second), .72 s from glove to release, throws 80 mph, starts 3 ft behind the plate, fields only within 40 ft. The pitcher: first step .56 s after contact, the same legs, .75 s to release, starts 56 ft from home. Nothing for a crouch or a knee, a mask, the batter in the way, or a pitcher falling off the mound. Whoever could reach the ball first in a fixed order (pitcher, catcher, first, second, third, short) takes it; nobody calls anyone off. A throw is always made.
10. On a ball the ground doesn't push forward, our catcher has 29 of 100 at 30 to 50 mph and gives 1 hit in 100; our pitcher gives 7 hits of 100; our third baseman has 8 of 100 (MLB 17) and picks up at 72 78 84 88 93 ft (MLB 50 65 85 96 107): MLB's charges in much further on some balls.
11. What would fit MLB (fits on one season, checked on two more; not measurements): the catcher starting .57 s later AND taking .34 s longer to let go (either alone can't give both his share and his hits); the pitcher .13 s longer to let go. With these, shares and hits by fielder match in all three years, but hits still rise only 1.7 to 2.3 of 100 for each ft/s of the batter's speed (MLB 3.3), and our pitcher still takes balls MLB's third baseman takes.
12. The first bounce: with those fielders, MLB's hits by downward speed ask for a share kept upward of about .46 at 80 ft/s falling to .38 at 106 ft/s. One low share with a very wide spread from bounce to bounce (middle .23, standard deviation .19) fits nearly as well. Hits alone can't tell the two apart.

QUESTIONS
1. Is any time published, or readable from public video or coaching material, from contact to a catcher's first step, to the ball in hand, and to release, on a topped ball or swinging bunt? From one knee against from a crouch? How wide is the spread from play to play? (Catchers' "pop time" on steals is published; is there anything like it for fielding a ball in front of the plate?)
2. The same for a pitcher coming off the mound, by the side the delivery carries the pitcher to.
3. Who takes a weak ball that both the pitcher and the third baseman (or the catcher) can reach, and by what rule do clubs teach it (who has priority, who calls)? How far in does a third baseman stand, by the batter's speed and the bunt threat, and how early does the charge begin?
4. On such balls, how often is no throw made, or the throw held or made off balance (which the scorer writes as a hit)? Is there a published rate of "no throw" infield hits?
5. After a steep first bounce on the dirt in front of the plate, how high does a chop landing at 85 to 110 ft/s downward really come up, and how much does that differ from bounce to bounce on real infield dirt (the cut-out around the plate is packed clay)? Is the share kept upward known to fall as the landing gets harder for a baseball on clay? Which of our two forms in point 12 is nearer the truth?
6. Why would hits rise with the batter's speed twice as fast on balls the middle infielders have (7.5 of 100 for each ft/s) as on the third baseman's (3.3), and least on the pitcher's (1.4)? Do infielders hurry more for a fast batter, and is there a measured size for that (release times or throw speeds by the batter's sprint speed)?
7. Anything we are not asking that we should.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer (pasted by the owner Dec 29, 2026; whole in `answers/2026-12-29-1502-1.md`)
- **Pushback.** (1) Our fitted catcher's delays (.57 s to start, .34 s to let go) stand in for failures we don't model: a clean play on the median ball, 12 ft out, reaches first near 3.1 s, and near 4.0 s even with the delays, faster than nearly any batter. (2) The two bounce forms can be told apart by who has the ball and where it is picked up, read together with hits (the low, wide form puts 11 of 100 bounces under zero). (3) The catcher must not be fitted with the ground's push switched off: it keeps balls near the plate.
- **Published:** no times for fielding in front of the plate. On steals: pop 2.01 s, exchange .73 s (.64 to .85), arm 82 mph. On bunts clubs teach: the catcher over the pitcher, the third baseman over the pitcher on the third side. Penn State's bounce tests give the whole speed kept, not the upward share, at no more than 76 ft/s downward, with no sure fall as the ball comes in harder on skinned dirt; how packed the dirt is matters more. No rate of "no throw" hits is published.
- **Guesses (the answer's own word):** catcher's first step .45 to .65 s and release .65 to 1.10 s with a long tail; the pitcher's fall-off worth .15 to .35 s and his release .85 to 1.05 s; no throw on 15 to 35 of 100 chop hits; upward share .30 to .45 with a spread of .08 to .12, skewed.
- **Checks it asked for:** chops by the pitcher's hand and the side; third's pickup by the batter's speed and the bases; a count on video of 20 to 30 chops (hang time, who, a throw or not).

## Tested by the architect (`tools/lib/audit/r24arch/chop23.py`, `out/chop23.txt`; 21,663 chops; `state.md` 660)
- **The pitcher's fall-off is real and measured.** On chops at 30 to 60 mph the pitcher has the ball 9 to 10 of 100 more often on the side the delivery carries him to (third side: left-handers 39.7, right-handers 30.7; first side: right-handers 51.7, left-handers 42.5; four errors each), and hits on that side's chops are about 6 of 100 fewer (first side 6.1 against 12.5; third side 31.6 against 37.8). It holds inside each batter's side.
- **Third's depth by the batter's speed: not found.** His median pickup is 76, 78, 75, 73 ft from the slowest quarter of batters to the fastest. With a man on third it is 67 ft for 77 with the bases empty.
- **His wide spread (10th to 90th about 40 to 101 ft) is in every group,** and exit speed, steepness and direction take it only from 24 ft to 20 ft. So it isn't the launch and isn't the batter; whether it is the bounce or where he stood is open.
- Errors rise little with the batter's speed (2.0, 2.5, 2.6 of 100), so they don't bend the hit rates.
- Not testable here: the times, the no-throw share, the bounce on video.
