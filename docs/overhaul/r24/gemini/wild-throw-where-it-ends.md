# Outside question 21: where a thrown-away ball ends, and what the runners get (written Dec 29, 2026; sent to the owner Dec 30, 2026, after answer 20 was tested)
Written by step 7b2y (`state.md` 645); given its context by the architect (648b). Held: one question goes to the owner at a time. Not urgent: the errors' candidate (7b2y2) can be played without it.

```
I'm building a baseball simulation whose fielding errors are checked against MLB's public data (Baseball Savant pitch-level files and Retrosheet event files, 2024 to 2026). Please use web search, and keep apart (a) what is published, with the source, the years and the number of plays; (b) your own reasoning; (c) guesses. Say plainly where nothing is known. Push back where our framing looks wrong.

WHAT MLB SHOWS (counted by us, a league-season of 2,430 games)
1. Outs lost to a fielding error: about 1,327 (1,385, 1,278 and 1,319 in the three years). Of those: ground balls fumbled 675; wild throws 447; a throw that was good but not caught 87; fly balls and liners dropped 118.
2. A wild throw gets likelier with its length about as the cube (the power is 3.1, error .6): a throw from deep short or third is many times likelier to be wild than a toss. It is also likelier when the batter is quick (a batter a tenth of a second faster to first: 9 of 100 more).
3. A good throw not caught: a pitcher covering first misses 11.5 of 1,000, a first baseman 1.1.
4. What the batter gets: on a fumble the batter ends at second base or better 7 times of 100; on a wild throw 23; on an outfielder's drop 69.
5. Errors cost about 1,093 runs a league-season by the runs that follow them.

OUR SIMULATION
6. A wild throw is one chance in so many for each 100 ft of throw (a straight line, not a cube). Every runner gets exactly one more base. A throw that is good is always caught. We have 279 wild throws where MLB has 447, and what follows is too cheap (runs 691 against 1,093).

QUESTIONS (from film study, tracking or published counts of MLB infielders' throws, 2015 or later)
1. When a throw to first gets past the first baseman, where does it end: off the glove and within 15 ft of the bag; against the wall, the tarp or the screen in foul ground; in the dugout, the camera well or the stands (dead ball, two bases)? Shares of 100, and by who threw (third baseman, shortstop, second baseman, pitcher, catcher) if known.
2. For a ball that stays in play, how many seconds pass from the ball passing the bag until a fielder holds it again? Who usually backs up first (the catcher, the right fielder, the second baseman), and how often is nobody there?
3. Of the ground balls an infielder fields cleanly that still go as infield hits, on how many of 100 is a throw made at all? When no throw is made, is that the fielder's choice or a ball not yet in hand?
4. Of throws to first that bounce or pull the first baseman off the bag, how many of 100 are caught for the out, and how much do first basemen differ in it? (Savant has a first-base receiving measure from 2026; what does it show for the spread between first basemen?)
5. Is the cube-like rise of wild throws with length known from anywhere else (throw accuracy by distance for position players), and is it the distance itself or the hurry and the body's position on long throws?
6. On a wild throw with other runners on base, how many bases does each runner get on average, by where the ball ended (question 1)?
7. Anything we are not asking that we should.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
