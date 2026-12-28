# Outside question 4: the infield near second base (Dec 28, 2026; after 543a)

*For the owner to hand to Gemini. Its answer comes back to the architect, who tests it before anything is built.*

```
I'm building a baseball simulation calibrated to MLB Statcast data (2024-2026, the years with the shift rule). My infield now matches MLB's in most places, but one pattern near second base has no cause I can find. I need published knowledge with sources: please search the web (Baseball Savant / Statcast documentation: infield Outs Above Average and its four directions, fielder positioning pages, the intercept point and how distance and time are computed, "shaded" infields under the 2023 shift rule; Tom Tango's blog; MLB.com, FanGraphs, Baseball Prospectus, The Athletic on infield positioning after the shift ban, double-play depth, holding runners, who covers second; coaching literature on middle-infield range to the glove side and backhand side, and on balls hit up the middle past the pitcher and over the mound). Say clearly what comes from a source and what is your own reasoning.

HOW I TEST
I take every MLB ground ball and low liner (2024-2025, about 100,000; checked on 2026) with its real exit speed, launch angle and direction, and play it through my field. Fielders start at spots drawn around MLB's published average starting positions (Savant's positioning page, by batter side), with the same play-to-play spread MLB shows. Angles are degrees from second base as seen from home plate: minus toward third base, plus toward first.
Starting spots, share of plays by angle (MLB / mine):
  second baseman against right-handed batters: mean +7.0 / +6.3, spread 3.5 / 3.6
  second baseman against left-handed batters: mean +19.7 / +19.6, spread 3.5 / 3.8
  shortstop against right-handed batters: mean -18.2 / -18.2, spread 3.4 / 3.8
  shortstop against left-handed batters: mean -5.3 / -4.6, spread 3.3 / 3.7
So the spots match.

WHAT MATCHES
Feet to the side at which half the balls get past a fielder, by the time he has (seconds from contact until the ball reaches his depth), toward third base and toward first base:
  shortstop, MLB:        1.05-1.20 s: 14, 13 | 1.20-1.35: 22, 17 | 1.35-1.50: 28, 21 | 1.50-1.75: 37, 27
  shortstop, mine:       19, 17 | 22, 19 | 27, 22 | 36, 29
  second baseman, MLB:   13, 17 | 17, 20 | 21, 25 | 26, 36
  second baseman, mine:  14, 18 | 17, 20 | 22, 27 | 29, 35
  first baseman, MLB:    0.70-0.90 s: 8, 15 | 0.90-1.05: 11, 19 | 1.05-1.20: 13, 20 | 1.20-1.35: 18, 23 | 1.35-1.50: 21, 30
  first baseman, mine:   10, 19 | 14, 18 | 18, 21 | 27, 26 | 32, 34
Note that in MLB every one of them covers more ground AWAY from second base than toward it (shortstop toward third, second baseman and first baseman toward first). Left-handed batters' balls come out right everywhere.

THE PATTERN I CAN'T EXPLAIN (right-handed batters only)
Balls that get through the infield, of 100, by direction (6-degree steps), MLB, then mine minus MLB:
  direction      -48  -42  -36  -30  -24  -18  -12   -6    0   +6  +12  +18  +24  +30  +36  +42
  MLB             27    9   12   22   11    6   22   40   18    5   14   42   50   38   44   66
  mine - MLB      -6   +3   +2   -3   -4   +1   +3  -10   -8   +1   +8   -4  -14   -5   -5  -12
  ... bases empty -5   +2   +1   -3   -3   +1   +3  -10   -6   +1   +6   -5  -15   -1   -5  -18
  ... runners on  -7   +3   +3   -3   -7    0   +5  -10  -10    0  +10   -2  -13   -9   -6   -6
So just left of second base and over it (-6 and 0 degrees) too few of MLB's balls get through my infield, by 8 to 10 of 100, and at +12 too many (most with runners on). If I move my second baseman from MLB's spot (+6.5) back out to +10, it turns over: about right in the middle, too few at +12. His spot and its spread both match MLB's, so I can't move him.
More numbers: my infield gets to 10 of 100 too many balls that are 15 to 25 ft from a middle infielder on his second-base side. My first baseman reaches 15 to 20 of 100 too many far toward second and 8 to 11 too few close to him. Outs by fielder, of 1,000 balls: pitcher 58 (mine 58), first 106 (132), second 192 (177), third 159 (161), short 198 (174).
My pitcher fields a ball only if it comes within about 5 ft of him; nothing in my model deflects off the pitcher or the mound, and the second-base bag and the mound do not exist as objects.

QUESTIONS
1. Up the middle: why do 40 of 100 of right-handed batters' grounders at -6 degrees (just on the shortstop side of second base) and 18 of 100 at 0 degrees get through in MLB, when the shortstop stands at -18 and the second baseman at +7 with the reach shown above? Is it known that middle infielders make fewer plays going toward second base (the up-the-middle hole) than away from it? Numbers: Savant's infield OAA by direction (in, back, toward third, toward first) for shortstops and second basemen; any study of range by direction.
2. Why would a fielder cover less ground toward second base? Candidates I can think of: the throw (a shortstop going to his left has momentum away from first... or toward it?), the glove side against the backhand, the pitcher or the mound in the sightline, the ball's hop off the mound's slope or the grass edge, two fielders each leaving it to the other, the second-base bag and the umpire in the way. What does the coaching and analytics literature say, with any numbers?
3. The mound and the pitcher: how often is a ball up the middle touched or deflected by the pitcher, and what happens to it then (hits, outs)? Does the mound's slope change the speed or hop of a ground ball that crosses it, and is there any measurement?
4. Positioning inside the shift rule: how much do MLB infielders move from their average spot by batter (spray tendency), by count, and with runners on (double-play depth, holding a runner at first, covering second on a steal or hit-and-run)? Typical feet or degrees. With a runner on first, where do the second baseman and shortstop stand compared with bases empty, and how deep? Does Savant's positioning data include these moves or only season averages?
5. Does a batter's own tendency matter here: are fielders shaded toward where THAT batter hits ground balls, so that across all plays a fielder looks as if he reaches farther toward the pull side than he really does? How big is that effect on a "distance from average spot" measure?
6. How does Statcast compute, for a ground ball, the fielder's "distance needed" and "time available" in infield OAA, and from which starting point (his real spot on that play)? Is the real per-play starting position of infielders published anywhere in public data?
7. The first baseman: with nobody on, how far off the line and how deep does he play, and how often does he break to cover the bag instead of going for a ball to his right? Is it documented that first basemen leave balls in the hole to the second baseman?
8. For a simple simulation: what one or two mechanisms would you add so that fewer balls are fielded just to the second-base side of each middle infielder and more are fielded at +12 degrees, without moving the average starting spots? Please check any proposal against my table above.

Please answer each question separately, with numbers and sources where they exist.
```

## The answer (pasted by the owner, Dec 28, 2026), in short
- **Its audit of our own table** (the useful part): our shortstop reaches 4 ft too far toward second on quick balls (17 against 13 ft at 1.05 to 1.20 s) and our second baseman 3 ft too far there on slow ones; -6 degrees is the exact middle of the hole between them (-5.6), so a few feet of reach there is the whole -10. **Our first baseman reaches 5, 9 and 11 ft too far toward second** (18, 27, 32 against 13, 18, 21), and that one fault would give three of our rows: too few through at +24, first base's 132 outs against 106, second base's 177 against 192.
- **Its good reasoning:** glove side and the throw can't be why both middle infielders go better away from second (a shortstop going toward second is on his glove side with his weight toward first, and still reaches less). The mound, the bag and the pitcher sit in the middle for left-handed hitters too, where we match, so they can't be an 8 to 10 of 100 fault for right-handers only (1 to 3, it guesses).
- **Sourced:** Savant's positioning page can be read by runners on (nobody, first only, other) and by shaded or not; under the shift rule 7 of 100 right-handers and 44 of 100 left-handers see a shaded infield; infield OAA uses the fielder's real start on each play, which isn't public play by play; first basemen break for the bag and leave the hole to the second baseman (coaching; Carleton on neighbors); Savant's OAA by direction.
- **Its claims to test:** with a runner on first MLB's second baseman moves 2 to 3 degrees toward first; fielders shade by the batter (a ball's direction says where they stood, by about .04 degrees a degree).
- **Its mends** (its own guesses): spots that go with the batter and with runners on; .25 to .35 s more on a backhand play moving away from first; a tenth of a second's lag on balls over the mound.

## Tested (the architect, Dec 28; `r24arch/spots556.py`, `out/spots556.txt`: Savant's page, 2024 and 2025, by runners on)
1. 🚩 **The second baseman doesn't move toward first with a runner on first:** +6.5 degrees with nobody on, +6.5 with first only, +6.3 with others. He comes in (153, 149, 146 ft). The shortstop moves a degree toward second (-18.4 to -17.4) and comes in 3 to 5 ft. *Its reading of our runners-on rows was wrong.*
2. **The first baseman holds:** +29.6 degrees and 114 ft with nobody on, +40.5 and 88 ft with first only (left-handers +37.9 and 125, +40.9 and 89). **Our field already has all of this** (`BALL.spots`, from the same page, by nobody on, first only, other), **and already leans the fielders with the hitter's own pull** (`BALL.own`). So its first mend is in the game.
3. **Shaded infields are a second hump, not a wider bell:** against right-handers 7 of 100 pitches have the second baseman at +2.8 (the rest +6.8) and the shortstop at -20.3. Ours draws one bell of the same spread. *Small; logged.*
4. **Its audit of our table holds on our own numbers** (543's `cover-r2.txt`): the three over-reaches are there. *543 fitted reach by the seconds a fielder has; the quick steps of the middle two and the first baseman's far side came out too wide.*
5. **Not tested:** the lag over the mound, the backhand's price (guesses).
