# Outside question 33: where does an MLB infielder actually field a ground ball, and which public measure says so? (sent to the owner Jan 1, 2027; `state.md` 720a, 723a)

I am building a baseball simulation that plays each ground ball as a race in seconds, and I compare it with MLB's 2024 to 2026 public Statcast data from Baseball Savant. I have two public measures of WHERE an infielder has the ball on a ground ball, and they disagree by 7 to 9 feet. A lot rests on which is right. I would like your help finding what each one really measures, and above all anything PUBLISHED. Please say plainly when something is your estimate and not a published figure.

THE TWO MEASURES
1. The hand-made mark: the columns hc_x and hc_y in Savant's pitch-by-pitch search download. I turn them into feet with home plate at (126, 205) and 2.375 feet per unit. I fitted that scale on about 55,000 outfield catches so that the mark's distance agrees with Savant's own hit distance within half a foot. I never checked it on the infield.
2. The tracked point: Savant's infield Outs Above Average play data (the data behind its infield defense pages). Each play has the fielder's starting position (x, y), an "intercept point" (x, y), an "intercept point distance for fielder" in whole feet, and a mark saying the play was in front of him, lateral, or behind him. The x and y values sit on 15 foot squares.

WHAT I FOUND (ground balls at launch angle under 10 degrees that the infielder fielded; distance from home plate, medians)
- On the same outs, the hand-made mark is shallower than the tracked point: first baseman 0 ft apart, second baseman 7 ft, shortstop 9 ft, third baseman 8 ft. Ball by ball the two agree only loosely (correlation 0.40 to 0.59; the 15 ft squares add noise).
- Tracked point, nobody on base: first baseman 119 ft, second baseman 147, third baseman 117, shortstop 145. Hand-made mark: about 115, 137 to 140, 107 to 109, 133 to 136.
- The tracked STARTING positions agree with Savant's public positioning leaderboard within about 2 ft (second baseman about 148 to 153 ft deep, shortstop 148 to 153, third baseman 122 to 124, first baseman 114 to 125 with nobody on).
- By the tracked point, on a ball hit near him the fielder's pick-up is only 2 to 5 ft in front of where he started, in the middle of the spread (third baseman: 16 ft in on balls under 75 mph, 3 ft at 75 to 95 mph, 2 ft BEHIND his start at 95 mph and up). By the hand-made mark it would be 7 to 9 ft more than that.
- Savant's own mark on balls the fielder had, share "in front" at exit speed under 75, 75 to 95, 95 and up: third baseman 0.84, 0.51, 0.31; shortstop 0.92, 0.67, 0.43; second baseman 0.86, 0.54, 0.29; first baseman 0.74, 0.43, 0.25. When he is in front, the median distance to the ball is 24, 13, 8 ft for the third baseman.
- Balls that got THROUGH for hits also have an intercept point, and 75 of 100 of those are marked lateral. So for those at least the point is modelled, not a place where a glove met a ball.
- Why it matters: in my simulation the fielder takes the first point of the ball's path he can reach, so he fields about 10 to 13 ft shallower than the tracked point (close to the hand-made mark). If I make him wait so that he fields at the tracked depth, his throws come from the right distance (the third baseman's share of throws longer than 135 ft goes from 20 to 35 of 100; tracked MLB 41), but infield hits jump from 64 to 86 per 1,000 low balls (MLB 61): from that depth my fielders no longer beat the runner. So either the tracked point is deeper than where MLB fielders really glove the ball, or my clock after the pick-up is too slow.

MY QUESTIONS
1. What exactly is the "intercept point" in Statcast's infield Outs Above Average? Is it where the fielder actually gloved the ball (his tracked position at that moment), the point on the ball's path nearest to where he started, a modelled earliest point he could reach, or something else? Is it defined differently for outs and for balls that got through? Please quote or point to anything published: MLB's glossary, Savant's help text, Tom Tango's posts, MLB technical notes, conference talks.
2. What do hc_x and hc_y mark on a ground ball fielded by an infielder? Who enters them and how? Are there known biases on the infield (for example marks pulled toward a fielder's usual spot or toward the edge of the dirt)? Is the scale known to differ between the infield and the outfield or between parks? Which conversion to feet is best supported?
3. Independent of both: how far in front of his starting depth does an MLB infielder field a routine ground ball? Is there any published tracking or study of the fielding point's depth by position, or of how far infielders charge by the ball's speed? Coaching says "play through the ball"; what do measurements say?
4. Is there a published average or distribution of THROW DISTANCE to first base by position (or anything that gives it, such as Savant's arm strength pages)? It would be an independent check on depth.
5. The clock after the pick-up. What is published on: an infielder's exchange or release time on a routine ground ball (glove to release); average throw speed to first by infield position; the batter's home to first time; and the typical margin by which a routine ground-ball out beats the runner? If my fielders at the tracked depth lose too many races, which of these is the most likely to be too slow in a simulation?
6. What checks could I run on the public data I have (exit speed, launch angle, the two positions above on 15 ft squares, the whole-feet distance, the in front, lateral, behind mark, out or hit, the batter's season sprint speed and home to first time) to tell which measure is the true fielding point?
7. Please push back wherever my reasoning looks wrong.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.

## Short form of the answer
*(Not yet answered.)*
