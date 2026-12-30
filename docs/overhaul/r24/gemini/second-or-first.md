# Outside question 29: second or first: where an infielder throws with a runner on first (written and sent Dec 30, 2026)
From `state.md` 696, 696a. A problem with no known cause (the owner's rule). No lever for the choice is built until the answer is read and tested.

```
I'm building a baseball simulation whose ground balls are checked against MLB's public play-by-play and tracking data (Baseball Savant, 2024 to 2026). Please use web search, and keep apart (a) what is published or measured, with the source, the years and the number of plays; (b) your own reasoning; (c) guesses. Say plainly where nothing is known. Push back where our framing looks wrong.

THE PLAY
A ground ball (launch angle under 10 degrees, bunts left out) with a runner on first base only and fewer than two outs, fielded by an infielder. He can throw to second for the force (and maybe a double play) or take the out at first.

WHAT MLB SHOWS (counted by us; 13,029 such balls ended with the first, second or third baseman or the shortstop; the three seasons in brackets)
1. Of 100 such balls, the play went to second on 74.3 (74, 75, 74). "Went to second" means the play was scored a double play, a force out or a fielder's choice at second. It leaves out throws to second scored a hit or an error, and a look at second that became a throw to first.
2. It depends on how hard the ball was hit. Exit speed under 75 mph: 59.8 of 100 went to second. 75 to 90 mph: 75.6. 90 mph and up: 81.0.
3. By fielder (under 75, 75 to 90, 90 up): first baseman 57.0, 69.6, 73.5. Second baseman 59.6, 75.0, 81.1. Third baseman 53.4, 74.8, 78.1. Shortstop 71.9, 80.5, 84.8.
4. When the play goes to second, the out is made there on 96.0 of 100 (96.4, 95.8, 95.8). So 4 of 100 fail: everybody safe, or only the batter out.
5. Out at first only (the fielder took the sure out): 18.9 of 100 overall; 30.0 under 75 mph, 18.3 at 75 to 90, 13.6 at 90 and up. Nobody out: 6.6 of 100.
6. The pitcher goes to second on 45.3 of 100 of his ground balls in this situation and gets the out there on 90.5 of 100 of those. The catcher goes to second on only 15.8 of 100 (114 balls, so a rough number).
7. About a quarter of the double plays started by the first baseman name only two fielders; we read those as stepping on first, then throwing to second for a tag.
8. With runners on first and second, the first baseman turns a double play on 10.8 of 100 chances, against 36.9 with first only. The other three infielders change by 2 or less.

WHAT OUR SIMULATION DOES
9. Our fielder knows the race exactly. He throws to second whenever the runner's time to second minus the ball's time to second is more than a bar of 0.12 seconds (first baseman 0.45, pitcher 1.0, each with some spread). Otherwise he throws to first.
10. Result: ours goes to second on 66.9, 82.4, 79.2 of 100 (under 75, 75 to 90, 90 up), against MLB's 59.8, 75.6, 81.0. And ours gets the out there on 99.5 of 100, against MLB's 96.0. The third baseman is furthest off on slow balls (65.9 for 53.4 under 75 mph). Near the bag, our second baseman and shortstop go to second no more often than MLB's; their surplus is in the middle distances.
11. Our race on balls under 90 mph (10th, 50th, 90th percentile, seconds after contact). The fielder has the ball at 1.55, 1.9, 2.3 (third baseman 1.3, 1.6, 2.15). From having it to releasing the throw: 0.40 to 0.88. The throw's flight: 0.3 to 0.8. The ball is at second at 2.5, 2.95, 3.6. The runner is at second at 3.28, 3.50, 3.73. The margin is -0.3 to -0.5 at the 10th percentile, +0.5 at the median, +1.1 at the 90th.
12. Our runner on first is 13.5 ft off the base at release (Savant's number for all chances is also 13.5), his sprint speed averages 27.5 ft/s (MLB's on these balls 27.3), and he starts 0.14 to 0.31 s after contact. He is running with the pitch on 3.6 of 100 of these balls.
13. To match MLB's outs at second with the bar left alone, our ball would have to reach second later by 0.12 s on balls under 75 mph, 0.24 s at 75 to 90 mph, and only 0.06 s at 90 and up. By fielder under 90 mph: third baseman 0.23, first 0.18, second 0.17, shortstop 0.13.
14. We tried giving the fielder a random error in what he sees of the race. An error of about 0.5 s (standard deviation) with the bar at 0.14 s matches both rows under 90 mph, but at 90 mph and up he then goes to second on only 74 of 100, where MLB goes on 81. So a flat error is not the answer either.
15. In the other direction, our pitcher goes to second on only 27.6 of 100 (MLB 45.3), and our catcher on 54.7 (MLB 15.8).

QUESTIONS
A. What decides second or first for a real infielder? Is it mostly the race as he judges it, or things like which way his body is moving when he fields the ball, how far he has come in, a called play from the catcher or the middle infielder, the score and inning, or a habit ("hard hit ball at me: go to second; slow roller: take the sure out")? Is there any published study or tracked data on this choice?
B. Why do 4 of 100 plays to second fail in MLB? Please split it as far as anything published allows: the runner simply beat the throw; a bad or slow feed; the middle infielder off the bag or dropping the ball; the runner was going with the pitch (steal or hit and run); other.
C. How often is the runner on first already running with the pitch when a ground ball is hit with fewer than two outs (hit and run, straight steal, full count)? Any published rate, by year if possible?
D. Why would the choice lean toward first on slow balls more than the race alone says, and at third base most of all? And on hard-hit balls, why do 19 of 100 still not go to second?
E. Are there published times for the pieces: an infielder's exchange and release on the feed to second, the flight of the feed, the runner's time from first to second on a ground ball (with his secondary lead), the "neighbourhood" at the bag?
F. Why does the pitcher go to second so much more often than the catcher, and lose it more often (9.5 of 100) than the infielders (4)?
G. With runners on first and second, why does the first baseman turn so few double plays (10.8 of 100 chances, against 36.9 with first only)? What does he do instead? And with runners on first and third, what do the second and third basemen do differently from the first-only case?
H. For a simulation: what simple rule would you use for this choice? For instance an estimate of the race whose error shrinks when the play is in front of him, plus a lean toward first when he is moving away from second. What numbers would you start from, and which MLB counts would you check it against?

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## The answer, in short (pasted by the owner Dec 30, 2026; whole in `answers/2026-12-30-1553-1.md`) and its test (`state.md` 698b; `tools/lib/audit/r24arch/gem29.py`, `out/gem29.txt`)
- **Nothing is published** on the choice itself, on why plays to second fail, on runners off with the pitch on ground balls, or on the feed's and the runner's seconds (three highlight times only: 3.37, 3.55, 3.70 s first to second, each named as a fast one).
- **Its pushback:** (1) MLB's count hides tries at second that were scored a hit or an error, so MLB tries more and fails more than 74.3 and 4.0 say; (2) the bar should depend on whether the double play is alive (run values: a force only saves .10 to .17 runs over the out at first, a failed try costs .6 to .8); (3) ours goes less at 90 mph up than at 75 to 90, which a bar can't mend; (4) our runner's spread (3.28 to 3.73 s) is too narrow and too few run with the pitch (its guess 5 to 7 of 100; ours 3.6).
- **Its rule:** a noisy estimate of the race (.15 s in front of him, .28 turned away, .42 the pitcher); a bar of .08 s, plus .30 when the double play is dead, plus up to .25 for moving away from second, plus by man (first .20, pitcher .20 with a wait for the shortstop, catcher .75); a flat 1.5 to 2 of 100 failing at the bag; feeds 5 to 10 of 100 slower than a full throw.
- **Tested on MLB's 13,029 plays (mine; counts only):**
  - *The double play being alive, by the batter's speed, is NOT what sets the bar.* Runner in the middle half of speed; slow, middle, fast batter: under 75 mph went 63.4, 59.9, 58.0 (2.1 each); 75 to 90: 75.8, 75.4, 74.8; 90 up: 81.3, 79.8, 82.2. Yet double plays fall by half with the batter (36 to 17; 55 to 31; 65 to 47). **Its +.30 s isn't in MLB's plays.**
  - *The runner's speed is:* slow against fast third of runners, went 63.7 and 54.5; 78.9 and 72.2; 84.5 and 77.1. They judge the race at second.
  - *The 4 of 100 is flat, so it isn't a misjudged race.* Nobody out of 100 gone: 4.4, 4.0, 3.8 by speed; 3.8, 3.6, 4.5 by the runner's third; 5.1, 3.6, 4.5, 3.5 by man; all but 4 of 388 are a plain fielder's choice. **A flat chance of failing at the bag, about 4 of 100, is what MLB shows** (its 1.5 to 2 is half of it).
  - *Full counts:* went 64.9 and 62.6 (none, one out) against 76.3 and 74.2; 6.7 of 100 of these balls are at 3-2. Worth about .8 of 100 in all.
  - *Outs:* 1.7 to 2.1 of 100 less with one out than none. Small, and the other way from "one out makes the double play urgent".
- **Taken:** a flat failure at the bag; a bar judged on the race, the runner in it; the pitcher's bar far lower with his own failure rate, the catcher's far higher; first base's step on the bag first. **Not taken:** the double-play-alive term; its starting numbers (guesses). **Not testable here:** hidden tries, momentum (ours can be read by where he fields it), feeds' speed, the runner's seconds.
