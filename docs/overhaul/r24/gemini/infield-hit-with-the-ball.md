# Outside question 27: the infielder has the ball and gets no out (written and sent to the owner Dec 29, 2026, by the architect)
After `state.md` 664 to 667 and rulings 664a to 667a: about 25 of 1,000 low balls are outs in ours and infield hits in MLB, at every speed and distance; Savant's words name no throw. A problem with no known cause, so it goes outside before anything is built (the owner's rule).

```
I'm building a baseball simulation whose infield is checked against MLB's public data (Baseball Savant batted balls and fielder positions, 2024 to 2026, about 154,000 low batted balls). One kind of play is missing from it and I can't name its cause: in MLB an infielder often gets to a ground ball and still gets no out, and it happens at every exit speed and every distance from where he stood. Our simulation makes outs of nearly all of these. Please use web search, and keep apart (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back where our framing looks wrong.

Everything between the two lines is our fact sheet. Every number was counted from MLB's public data or from our simulation.

----------------------------------------------------------------------
DEFINITIONS
"Low ball": a batted ball with launch angle under 10 degrees, bunts left out. Each ends one of three ways: an out in the infield (errors and fielder's choices counted here), an infield hit (an infielder ended with the ball and the batter was safe on a hit), or through (an outfielder ended with the ball).

WHAT MLB SHOWS, of 1,000 low balls
1. In all: 736 outs in the infield, 61 infield hits, 203 through. The three seasons agree within 2.
2. Infield hits by exit speed (balls in the band, of 1,000; infield hits among them): under 75 mph 205 balls, 22 hits; 75 to 85: 159, 10; 85 to 95: 229, 12; 95 to 105: 303, 13; 105 and up: 104, 4. So 29 of the 61 infield hits are on balls of 85 mph and more.
3. Of 100 balls an infielder ended with, the share that were hits, by how far the ball's line passed from where the nearest infielder stood on that play: 0 to 6 ft 3.8; 6 to 10 ft 4.4; 10 to 15 ft 5.6; 15 to 20 ft 7.2; 20 ft and more 14.4. For balls of 85 mph and more only: 3.0, 3.7, 5.0, 6.4, 12.3. So even a hard ball hit almost straight at an infielder is a hit 3 times in 100.
4. Of the hard infield hits (85 mph and more; 28.7 of 1,000 low balls): 47 of 100 were 15 ft or more from the fielder's usual spot, 21 were 10 to 15 ft, 32 within 10 ft. 17 of 100 are written as deflected. 12 of 100 were first touched by the pitcher (4 ended with him). The play descriptions name no throw, so we can't tell a late throw from no throw, and a bobble that isn't written can't be seen.
5. By the nearest infielder (hits of 100 balls the infield ended with): first base 5.0, second 5.3, short 7.9, third 12.6.
6. Where infielders pick the ball up: from the same starting depth, MLB's shortstop meets a ball under 75 mph about 14 ft nearer home, and a ball of 95 mph and more about 1 ft nearer (he holds his depth). Errors charged: 22.6 of 1,000 low balls.

HOW OURS WORKS, AND WHERE IT MISSES
7. Our infielder runs to the first place on the ball's path he can reach in time. If he gets there he fields it (a small chance of not picking it up cleanly, rising with exit speed and falling with the time he has, a few of 100 at most), then an exchange and a throw race the batter to first.
8. Ours, of 1,000 low balls: 752 outs (MLB 736), 38 ordinary infield hits (MLB 61), 187 through (MLB 203), and 24 "back door" hits: balls no infielder could cut off that our rules let an infielder run down deep, always scored a hit. Without that back door our infield hits are about 25 of 1,000 too few, at every exit speed (6, 6, 5, 6, 2 too few in the five bands above) and at every distance (2, 2, 3, 6, 6, 6 too few from near to far).
9. In ours a standing infielder with the ball in hand loses the race to first on a hard ball less than once in 1,000 low balls. Our infielders also run in on every ball (27 ft on slow ones, 11 ft on hard ones), which gets them the ball sooner than MLB's men.
10. If our infielders are made to meet the ball where MLB's do, slow balls give about 24 of 1,000 more infield hits (too many), and hard balls still give 10 to 14 too few. So the hard-ball infield hit is not a matter of where the ball is met.
11. A trial that let infielders knock down far more balls (46 of 1,000, with the pitcher losing 14 of 100 he stops and 21 of 100 dives ending with no out) gave 11 of 1,000 too many infield hits, all on balls of 85 mph and more.
----------------------------------------------------------------------

QUESTIONS

A. What ARE MLB's infield hits on hard-hit balls (85 mph and more) that an infielder ends up with? Please split them, with any published counts or shares: a ball knocked down or deflected and recovered too late; a clean pickup after long range with a throw that is late; a clean pickup with no throw; a bobble or double clutch that isn't scored an error; a throw that pulls the first baseman off the bag or bounces and is scored a hit; a ball off the pitcher; a play where the first baseman fields it and nobody covers. What does the official scorer's rule on "ordinary effort" do here: how many of these would be errors under a stricter scorer?

B. Line 3: a hard ball within 6 ft of where the infielder stood is still a hit 3 times in 100. Which of the kinds in A are these? Is there published tracking work (Statcast's Outs Above Average for infielders, its "intercept" and "time to throw" parts, Sports Info Solutions' defensive charting of bobbles, "good fielding plays" and "defensive misplays") that gives how often a fielded ground ball is bobbled, and how much time a bobble costs?

C. The time budget after the pickup. What is published on an infielder's exchange (glove to release) by play type: routine, backhand, on the run, after a dive, bare hand? On throw speed and throw time by depth and by whether he is set? Statcast's infield OAA model uses distance to cover, time available, distance to the base and the runner's speed: what does it say about how the chance of an out falls with each?

D. Line 5: third basemen's balls are hits 12.6 times in 100, shortstops' 7.9, second and first about 5. Is that the long throw, the slow roller and the bunt-like chop, or balls off the third baseman's glove? Anything published by position?

E. Line 6 and 9: MLB's infielders hold their depth on hard balls. What do coaches and published work say about why (the hop, the reaction time, the angle)? Does holding depth on a hard ball cost a visible share of outs to fast runners?

F. If you had to give one simple form for "the infielder has the ball: out or hit?", with starting sizes, what would it be? For example: a chance of a bobble by exit speed and by how he got there (standing, on the move, backhand, dive), each costing some seconds; an exchange time by the same; a throw whose speed and accuracy fall when he isn't set; a first baseman who can be pulled off. And name the single check on public data that would best tell these apart.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## The answer, in short (saved whole in `answers/2026-12-30-0146-1.md`), and the architect's tests (`state.md` 673b; `tools/lib/audit/r24arch/test27.py`, `out/test27.txt`)
**It said:** (1) "85 mph and up, under 10 degrees" mixes flat rockets with hard choppers that hang; (2) errors and scorer's-judgment hits are one failure process, split by "ordinary effort"; (3) our back-door hits and our missing balls through are one bug; (4) fielders who meet a slow ball nearer home also throw quicker. The hard-ball infield hits are a mix (knocked down, clean at long range and late, choppers, off the pitcher, unscored bobbles, throws that pull the first baseman, the pitcher late to cover): its split is a guess. A form: the state he fields it in (set, quick-react, on the run, backhand, dive), a chance of a knockdown or a bobble by state and exit speed, an exchange time and throw speed by state, an off-target throw, then a race with spread. One check: hits and errors by launch (chop or flat) and runner's speed (slow or fast).
**Tested on 154,172 low balls (124,387 first touched by an infielder):**
- **Holds: there is a floor that no race explains.** Hard balls that aren't chops, slow runners (26.0 ft/s or less): hits of 100 are 5.9 at 85 to 95 mph, 7.8 at 95 to 105, 8.6 at 105 and up; fast runners (28.5 or more) 10.9, 10.9, 12.8. **So about two thirds of hard-ball infield hits are not a race the runner won, and the rest (3 to 5 of 100) is.** Under 75 mph: 4.5 slow, 8.4 fast.
- **Overturned in what it means: the hard chopper isn't the hidden hit.** Under -15 degrees at 85 mph and up: 5.7 hits of 100, the LOWEST of the four launch bands (down 7.4, flat 9.0, liners at 5 to 10 degrees 12.8); they are 19 of 100 of the hard-ball hits because they are a quarter of the balls.
- **Half holds: errors turned into hits on hard-hit balls.** Errors hardly move with exit speed (2.3, 2.2, 1.9 of 100) while hits rise (7.2, 8.7, 9.4); on liners errors fall to 1.4 and hits rise to 12.8. A transfer of about half a ball in 100, not a third of the hits.
- **Third base: its excess is the soft chop, not the hot corner.** On hard balls that aren't chops third and short are alike in hits (9.8 and 9.5 of 100; slow runners 7.9 and 7.8); third has more errors (3.7 for 2.5). Under 85 mph third gives 15.1 hits of 100 and its soft chops 20.4 (11.4 of 1,000 low balls, a sixth of all infield hits); short's soft chops 11.0.
- **New, from the test: the floor goes with the throw's length.** Hard, not a chop, slow runners: third 7.9, short 7.8, first 6.1, second 4.9. **The pitcher: 25.9 hits of 100 on hard balls he touches first (20.4 with slow runners).**
- **Not checked, and no input:** the published clean-pickup rates (97.5 of 100 routine, about 80 on a sharp ball at him), the race's spread, exchange times and throw speeds by play, the first baseman's catches; every size in its form is its own guess.
