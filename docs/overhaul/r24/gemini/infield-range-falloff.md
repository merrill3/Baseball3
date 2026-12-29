# Outside question 25: how an infielder's chance of reaching a ground ball falls with distance (written Dec 29, 2026, by the architect; sent to the owner Dec 29, 2026, after answers 23 and 24)
After three failed tries at the infield's reach (`state.md` 574a, 633, 654, 654a): every form is too sure near the man and too short far from him.

```
I'm building a baseball simulation whose infield defense is checked against MLB's public Statcast data (Baseball Savant, 2024 to 2026: about 154,000 ground balls and low liners, launch angle under 10 degrees, bunts out). Three different forms of "can the infielder get to this ball" have failed in the same way, and we can't name what is missing. Please use web search, and keep apart (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back where our framing looks wrong.

HOW OUR INFIELD WORKS NOW
- Each infielder starts at a spot (MLB's average start for that batter side and base state, plus a random scatter). When the ball is hit he reacts after a delay, runs at his speed toward the place where he can cut the ball's path off, and has it if he arrives before the ball passes. The ball slows on the ground. A fielder who arrives with very little time to spare may fail to hold it (a chance that grows as his spare time shrinks). Then there is the throw.
- So the chance of having a ball is close to a step: nearly sure if the ball's line passes within his reach in time, nearly none beyond.

WHAT MLB'S DATA SHOWS (ours, counted)
- Of 1,000 such balls in MLB: 713 are outs, 61 infield hits, 23 errors, 203 end with an outfielder (through the infield).
- Sorted by how far the ball's line passes from the nearest infielder's usual spot (feet, sideways), MLB's shares are, for out / an infielder ends with it but nobody is out / through to the outfield: 0 to 3 ft: 85, 7, 7. 3 to 6 ft: 85, 8, 8. 6 to 10 ft: 80, 8, 12. 10 to 15 ft: 71, 9, 20. 15 ft and more: 58, 10, 32.
- So even right at the man 7 of 100 go through, and 15 ft and more away 58 of 100 are still outs. The falloff is gentle.
- MLB's own scatter of where a man stands, measured from Savant's positioning pages (not from the balls): about 2 to 4 ft sideways around his club's usual spot for that hitter, 3 to 7 ft if the club's own habits and the day are counted; shortstops and second basemen within about a foot in depth with nobody on.

WHAT OURS DOES
- With our men scattered as MLB's are, ours lets 18 to 22 of 1,000 too few balls through in all. By distance from the man: within 10 ft about level (1 too few to 3 too many of 1,000), 10 ft and more: 21 to 22 too few.
- Today's game hides this with a scatter that is too wide (7.5 ft): near the man too many go through (+13 of 1,000), far from him too few (-21), a total of only 6 too few.
- Three candidates that changed the legs all came out the same way: 14 to 15 of 1,000 too FEW through within 2 degrees of the man's spot, 14 to 24 too MANY past 8 degrees. Level in total, wrong in shape. Third base let 18 to 22 too many through.
- By exit speed the miss is largest at 90 to 98 mph (37 of 1,000 too few through), then 80 to 90 (25), over 98 (18) and under 80 (12).
- Our men also pick the ball up about 11 ft nearer home plate than MLB's do (middle of where outs are fielded: shortstop 132 ft from home for MLB's 143).

QUESTIONS
1. What does a real infielder's chance of fielding a ground ball look like against distance and time? Statcast's infield Outs Above Average is said to use how far he must go, how much time he has, which base and the runner's speed: is the published curve a gentle slope or a step, and what numbers are public (for example the chance at 5, 10, 15, 20 ft with a given time)? Any published range curves from Statcast, Sports Info Solutions, UZR or tracking papers.
2. Why is it not a step? Rank what makes it gentle, with sizes if any are published: (a) reaction time varying from play to play; (b) the first step going the wrong way or a lean before the pitch (anticipation by pitch location, the catcher's set-up, the hitter's swing); (c) top speed never reached in 15 ft, so acceleration decides; (d) the dive and the stretch adding several feet at the end; (e) bad hops and the ball's own wobble; (f) backhand against forehand; (g) balls he reaches but can't turn into an out; (h) differences between fielders; (i) where he stands not being where the "usual spot" says.
3. Why would 7 of 100 balls hit within 3 ft of an infielder's usual spot get through to the outfield? Is that mostly his not standing there on that pitch, hard-hit balls past him before he moves (what exit speeds and distances from home?), line drives just over him, or deflections?
4. How do infielders move before contact? Is there a measured pre-pitch step or lean (a "prep step"), how long before contact, and does it shift with the pitch called? Does it explain reaching balls far to one side on some pitches and not others?
5. Depth: MLB's men field the ball about 11 ft deeper than ours. Do infielders hold their depth and let the ball come to them on routine balls rather than charging to the earliest point they could cut it off? What decides charge against wait (the batter's speed, the hop)?
6. Third base: why would a form that is right for the shortstop and second baseman let far too many through at third? Is the third baseman's reach really shorter (less time, harder-hit balls, the line to guard), and is anything published on it?
7. If you had to give one simple form to replace a step (for example a smooth curve in "seconds to spare" with a stated width, plus a dive), what would it be and what widths would you start from? Name the single check on public data that would best tell the causes in question 2 apart.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
