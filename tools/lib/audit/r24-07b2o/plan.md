# 7b2o: the census of plays that aren't routine. What I expect, written before any play is read (Dec 29, 2026)
Pushed before any part is read. Looked at so far: that the files can be fetched, and one row of one Savant page (a strikeout). `js/core/game.js` and `ball.js` are read: what the engine *has* below is from its functions, what MLB does is from memory and is a guess.

## Sources
- **Savant**, every pitch, regular seasons 2024 to 2026 (`fetch.sh`): `events` and the play's own words (`des`). The words of an at bat tell how it ended. Whether they tell what happened *between* its pitches (steals, wild pitches, pickoffs) I don't know; if not, the bases on each pitch say that somebody moved and no word says why.
- **Retrosheet's event files**, by a git clone of the public mirror (chadwickbureau/retrosheet; retrosheet.org itself is refused by this environment's network and is left alone). They are codes, not words: a second witness and the only one for what happens between pitches, kept apart from the words' list.
- Statcast's own play feed (`statsapi`) is refused: not tried.

## Units
A league-season is 2,430 games. Per 10,000 plate appearances. Bases, outs, and runs by a plain run table: the mean runs from each of the 24 base-out states to the end of the half, made from the same three years, extra innings (the placed runner) left out. A kind's runs are its runs scored plus the table after less the table before, **against the mean of what the same event gives without the kind** where there is one (an error's extra bases against the same play clean); where there isn't, against zero, and it says so.

## Told
**Part 1, the kinds.**
1. The words make 25 to 45 groups that pass the reading of 30; "everything else" is under 2 of 100 of the plays that aren't routine (2 in 3).
2. Deflections are the largest kind that is on neither the brief's error list nor in our engine as a thing with a name: 1,500 to 2,500 a league-season (1 in 2).
3. The words don't name: a rundown (I expect chains of fielders only, "pitcher to first baseman to shortstop"), a cut throw, a slide past the bag, a stumble, an infield fly (3 in 4 for each of the first four; 1 in 2 for the last).
4. The words of balls in play don't carry steals, wild pitches or pickoffs (3 in 4).

**Part 2, counts a league-season.** Balls reached on an error 1,200 to 1,500; all errors 2,400 to 2,700; thrown about 45 of 100 of them. Wild pitches 1,500 to 1,800, passed balls 230 to 320, balks 150 to 200. Batters out stretching 250 to 400. Runners out advancing on a hit 350 to 500. Runners doubled off 250 to 400. Pickoffs, those caught stealing on one included, 350 to 500. Bunts put in play 1,000 to 1,500, a third of them sacrifices. Intentional walks 450 to 600. Ground-rule doubles 350 to 550. Fan interference under 40. Interference and obstruction (not the catcher's) under 60. Triple plays 2 to 6. Dropped third strikes reached 60 to 200. Overturned calls 600 to 900, and many more in 2026 if ball-strike challenges are worded.
- The years: 2026's words differ from 2024's in at least one kind by more than a fifth (1 in 2), most likely reviews.
- Runs: errors on balls in play cost most of all the kinds (4 in 5).

**Part 3, ours.** From the functions, before any count:
- *Not in the engine:* a batter out trying for more (the code says never), pickoffs that make an out, steals of home, bunts, intentional walks, ground-rule doubles as a kind of their own (to be read), interference but the catcher's, obstruction, fans, appeals, triple plays off a grounder, a runner out on a wild pitch, a runner moving up on a throw elsewhere other than the batter, rundowns, pitch-clock calls, reviews.
- *In it with one fixed cost:* every error moves every runner one base (a dropped outfield fly two for those on second and third) and gives the batter second on 25 of 100. MLB's vary, so ours are wrong in the bases by kind even where the count is right (4 in 5).
- Our infielders' errors: at MLB's count within a fifth, all kinds together (2 in 3); ours have fewer thrown than MLB's (1 in 2).
- A ball knocked down is always a single and one base for everyone: ours a season more than MLB's deflected hits (1 in 2, I don't know).
- Doubled off: ours has it, only for a runner who froze on an infielder's liner or was going with the pitch; so none on an outfielder's fly from an ordinary lead (sure from the code) and total under half of MLB's (2 in 3).

**Part 4.** The five largest we lack, in my order: bunts, intentional walks, batters out stretching, pickoffs, runners moving up on a throw elsewhere. In runs the outs on the bases lead (3 in 4).

**Part 5.**
- *635c's family:* MLB's words say who threw to whom and little else, so they do not say how (3 in 4). Relays are the one thing they can say (a throw with a middleman): I expect more of left field's outs at home to be relays than of its safe ones can be read, since a safe runner's throw isn't worded.
- *Doubled off:* most by line drives to infielders, about 150 a season; on outfield flies 60 to 120, liners to the outfield most of them.
- *Errors:* thrown ones are the third baseman's and shortstop's most; ours give the batter second too often on fumbles and too seldom on throws (1 in 2).

## What could fool me, and the guard
- One play under two names: a play may hold several kinds; each kind is counted once a play, and the table says how many plays hold two.
- A name that holds a word (a player named for a base, "Jr."): names are stripped before phrases are made.
- A rate on few plays: errors are given; under 20 a season is said as a count, not a rate.
- Scorers: errors by home park and year, the spread against chance.
- Ours off a season of the engine's own players: 4 seasons (623 to 626), `hbf`, Denver's and Montreal's parks kept in and said, since a census is of everything.
