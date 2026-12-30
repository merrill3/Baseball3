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

## The answer, in short (saved whole in `answers/2026-12-30-0247-1.md`), and the architect's tests (`state.md` 675d)
**It said:** nothing public says where a ball thrown past first ends, how long it takes to get back, or who backs up (its shares are guesses; the catcher stays home with a man in scoring position). **The cube isn't a law of throwing:** a spread that grows in a straight line with the throw's length, against a first baseman's fixed reach, gives a steep power by itself; hurry and a bad body position on long throws add to it; and the scorer calls a wide throw on a play already lost a hit. **Model the throw's place at the bag and a first baseman who saves most of them:** Savant's first-base receiving (2021 to 2026, seven first basemen, 17,849 throws from second, short and third): on target 81.1 of 100 throws, 98.2 of 100 outs; bounced 15 ft or more short 2.9, 60.0; scooped 2.4, 67.2; low 3.1, 87.5; high 5.0, 88.6; wide 5.5, 78.2; all 94.5. First basemen differ by about 16 outs a season from best to worst. A dead ball out of play is two bases by rule, so at most 23 of 100 wild throws. **Our runs after an error are short twice over:** 255 errors missing, and each one priced .18 of a run too low (every runner gets one base; outfield drops put the batter on second 69 times in 100). MLB's official errors are about 2,494 a season; our 1,327 are only those that lose an out. A check: bases-empty wild throws to first by thrower and the batter's speed (slow batters reach second only on a dead ball or a long chase).
**Tested:**
- **The cube as a tail: half holds.** With a normal spread growing straight with the throw and a reach of 4.5 ft, the misses rise as the 3.3 power of length only where they are a fifth or so of throws (3 of 100 at 70 ft, 25 at 130); where they are as rare as wild throws (about 2 of 100) the power is 7 to 11. So MLB's 3.1 fits **off-target throws of which a steady share are lost**, not a far tail alone: it supports the form (a place at the bag, then the first baseman), not the arithmetic it gave.
- **Savant's first-base receiving table: not fetched** (the two addresses I tried don't exist; no other way was tried). Its numbers are no input until read from the source.
- **Not tested:** every share of where the ball ends, the seconds to get it back, the backing up, bases gained by place; the official errors' total.
- **For step 7b2y3 and the errors' arm:** the receiving table as the measured aim for a throw's place; the check by thrower and the batter's speed; runs after an error read per error, with the bases empty and two out apart.
