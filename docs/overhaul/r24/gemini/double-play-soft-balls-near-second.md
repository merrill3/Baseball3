# Outside question 30: the double play on soft ground balls fielded near second base (sent to the owner Jan 1, 2027; `state.md` 714a)

I am building a baseball simulation that plays out each ground ball as a race in seconds: the fielder reaches the ball, chooses a base, throws or carries it, the man at second base turns and throws to first, and the batter runs. I compare it with MLB's 2024 to 2026 public pitch-by-pitch data (Statcast through Baseball Savant). One part will not fit, I have measured it twice and I cannot find the cause. I would like your help finding the cause, and above all anything MEASURED and published that bears on it. Please tell me plainly when something is your estimate and not a published figure.

THE SITUATION
Runner on first base only, fewer than two outs, a ground ball (launch angle under about 10 degrees), fielded by the second baseman or the shortstop. A "chance" is every such ball the fielder has. "Gone to second" means he tried for the out at second base. A double play means both outs were made.

WHAT MLB DOES AND WHAT MY SIMULATION DOES
Double plays per 100 chances, MLB first and my simulation second, with one standard error in brackets:
- Second baseman fields it within 30 ft of second base, exit speed under 75 mph: MLB 42.8 (3.3), mine 29.5 (2.7).
- The same, 75 to 90 mph: MLB 52.9 (4.1), mine 45.0. The same, 90 mph and up: MLB 64.7 (2.2), mine 57.7.
- Shortstop within 30 ft of second base, under 75 mph: MLB 39.0 (2.8), mine 24.8 (3.5).
- The same, 75 to 90 mph: MLB 50.3, mine 50.4. The same, 90 mph and up: MLB 67.8, mine 63.9.
- Second baseman 30 to 45 ft from second base: under 75 mph MLB 20.2, mine 17.9; 75 to 90 mph MLB 39.5, mine 45.4; 90 and up MLB 57.7, mine 65.5.
- Shortstop 30 to 45 ft from second base: under 75 mph MLB 35.4, mine 38.2; 75 to 90 mph MLB 52.8, mine 60.6; 90 and up MLB 64.4, mine 68.9.

So near the bag on soft balls I turn far too few, and a little farther from the bag on harder balls I turn too many. Pooled by the length of the feed to second base (all fielders): under 15 ft MLB 65.4, mine 56.3; 15 to 30 ft MLB 52.5, mine 49.2; 30 to 45 ft MLB 49.7, mine 56.9; over 45 ft MLB 37.5, mine 37.7. Pooled by exit speed: under 75 mph MLB 24.2, mine 20.8; 75 to 90 MLB 40.3, mine 43.1; 90 and up MLB 56.3, mine 58.9.

Three more facts from MLB's rows:
1. When the fielder steps on second base himself (no feed), MLB gets the second out at first on about 83 of 100 such outs (both second basemen and shortstops). Mine gets it on 62 (second baseman) and 67 (shortstop). After a feed from the other middle infielder MLB converts about 65 (second baseman turning) and 56 (shortstop turning) of 100; mine 71 and 58.
2. MLB's middle infielders take the ball to the bag themselves on 31 of 100 balls gone to second inside 30 ft (second baseman) and 48 of 100 (shortstop). My simulation matches these (32 and 48), because I fitted its rule for that choice to them.
3. Against left-handed batters my simulation turns 40.5 double plays per 100 chances (all four infielders) where MLB turns 36.5; against right-handed batters 47.8 where MLB turns 48.5. My left-handed batter already leaves the box 0.12 seconds sooner than a right-handed one of the same sprint speed, which I measured from Savant's home-to-first times, so that part is in.

WHERE THE SECONDS ARE IN MY SIMULATION (medians, from the moment of contact)
Second baseman within 30 ft of the bag, under 75 mph: the ball (fed or carried) is at second base at 2.92 s; when it is fed, the man covering has been waiting at the bag 0.66 s; from having the ball at the bag to releasing the relay 0.67 s; the relay's flight 0.90 s; the batter reaches first at 4.44 s. To match MLB's rate this relay would have to arrive 0.30 s sooner.
Shortstop within 30 ft, under 75 mph: ball at second 3.01 s; waited 0.83 s; turn to release 0.58 s; flight 0.90 s; batter 4.41 s. It would have to be 0.21 s sooner.
On balls of 75 mph and up near the bag: ball at second about 2.72 s, turn 0.54 to 0.67 s, and the relay is only 0.05 to 0.10 s too late.
At 30 to 45 ft on balls of 75 mph and up: ball at second about 2.5 s, turn 0.62 to 0.74 s, and the relay is about 0.10 s too EARLY.
The spread of the race's margin at first base in my simulation matches what MLB's rows imply (a standard deviation near 0.47 s for MLB's 0.45), so the miss is in the middle of each band, not in the tails.

HOW MY SIMULATION TURNS THE DOUBLE PLAY
- A fed relay: the pivot man's turn is a fixed 0.59 s from catch to release, plus a little if he must turn back against his momentum, with a small random spread.
- A carried ball (he steps on the bag himself): a turn of 0.66 s for the second baseman and 0.46 s for the shortstop. Within 22 ft of the bag he may carry or flip; he picks whichever he believes is likelier to get two outs. A flip from within 22 ft takes 1.07 s from pickup to the ball being at the bag.
- How long the pivot man has been waiting at the bag does not change his turn.
- The batter's time to first does not depend on how hard the ball was hit, apart from a small delay on badly mishit balls. In the rows above the batter's median is about 4.4 s at every exit speed.
- The runner from first slides into second; he does not affect the pivot man in my simulation.

WHAT I HAVE TRIED ON PAPER (replaying the same balls)
(a) A separate flip time for each of the two men, (b) a turn that gets quicker the shorter the feed, (c) a turn that gets quicker the longer the pivot man has waited at the bag. Each of these either does nothing or makes the fielder feed nearly every ball instead of stepping on the bag himself (down to 9 to 13 of 100, where MLB is 31), because it speeds up only the fed play. The only thing that fits is a quicker turn near the bag for BOTH the carried and the fed play (about 0.2 to 0.3 s quicker on soft balls), together with a slower turn on feeds of 30 to 45 ft. I made that form after looking at the rows, so I do not trust it as a cause.
By elimination, at most 0.1 s of the soft-ball miss can be in getting the ball to second base (if I make the ball arrive sooner, my fielders go to second more often than MLB's do). The rest is after the ball is at second, or it is the batter.

MY QUESTIONS
1. Is there any measured, published timing of the double-play pivot (catch at the bag to release, or release to the ball at first) by kind: an unassisted step on the bag and throw; a short underhand flip; a feed from the hole; by the second baseman against the shortstop? Coaching clinics' stopwatch figures count if you say that is what they are.
2. On a softly hit ground ball near second base, what is physically different that would make the whole play about 0.2 to 0.3 s quicker than my numbers, but not on hard-hit balls? Candidates I can think of: the fielder charges and is moving toward the bag when he picks it up; the pivot man is set and waiting so he throws at once; the unassisted man throws on the run across the bag. Which of these are real, and is there any measure of their size?
3. Or is it the batter? Do batters reach first base later on weakly hit ground balls than on hard ones (for example because a topped or off-balance swing delays the first step)? Is there any published home-to-first time by quality of contact, or by exit speed? Savant's public "home to first" is a season figure on competitive runs; is there anything finer?
4. Why would a feed of 30 to 45 ft on a hard-hit ball be turned LESS often in MLB than a simple race says (my relay is about 0.1 s too early there)? Is it the takeout slide and the pivot man clearing the runner, a harder throw to handle, or something else? Anything measured?
5. Why might a simulation that already gives left-handed batters their measured 0.12 s head start still turn too many double plays on them? I wonder about where the infielders stand against left-handed batters with a runner on first (the first baseman holding the runner, the second baseman's depth and how far he is from the bag), and about which way the pivot man is moving when the feed comes from the right side. What is known?
6. What checks could I run on the public Statcast pitch-by-pitch data (exit speed, launch angle, spray direction, the fielder who had the ball, the play's description, season sprint speed and home-to-first by batter) to tell these causes apart? I cannot see the fielders' tracked positions on each play, only season averages of where each fielder starts.
7. Please push back on my reasoning wherever you think it is wrong, including the step "at most 0.1 s is the feed".

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.

## Short form of the answer
Answered Jan 1, 2027; saved whole in `answers/2027-01-01-1216-1.md`. **Nothing in it is an input until tested** (`state.md` 714b).
- **Its main point:** the miss is the defense near the bag, not the batter. (1) A man who carries the ball to second has it in his throwing hand when his foot lands, so his throw should leave much sooner than a catch-and-throw; ours gives second .66 s and short .46 s after the bag, against .59 s for a fed pivot. (2) A flip of 1.07 s from pick-up to the bag is slower than a 35 ft throw, which makes a step at 22 ft. (3) My "at most .1 s is the feed" is circular: it holds the fielder's bar for going to second fixed, and that bar was fitted with the slow flip in it. (4) At 30 to 45 ft on hard balls: the man is moving away from second in the hole, his feed is harder to handle, and some feeds end with no relay at all. (5) Lefties: the second baseman stands farther from the bag against them, and the first baseman's plays. (6) No pivot times by kind are published; its seconds are its own estimates.
- **My tests, from our own record and code (Jan 1):**
  - **(2) and (3) stand, and they show a fault in two rulings of mine.** The flip's 1.07 s (705a) was fitted on how often he GOES to second, and the carrier's .66 and .46 s (706a) on how often he takes it HIMSELF: both are choices, and both numbers sit in the race. 705 itself wrote "1.07 s is long for a flip" and "there is a step at 22 ft". Our by-feet row has that step: 49.2 of 100 at 15 to 30 ft, 56.9 at 30 to 45 (MLB falls, 52.5 to 49.7).
  - **(1) stands in the code:** the carried ball is at the bag at pick-up plus his run, and .66 or .46 s is then added (`ball.js`, the `near` block). Its seconds are estimates: not inputs. The test is on rows not sorted by what he did: double plays of 100 chances by the ball's feet from the bag.
  - **The batter isn't it: stands.** At 30 to 45 ft soft balls fit (17.9 for 20.2, 38.2 for 35.4), and our batters' seconds to first match MLB's (right 4.48 for 4.49, left 4.36 for 4.41).
  - **"The ball is at second later from near the bag than from 30 to 45 ft, so it is upside down": not shown.** Balls near second are far from where the middle men stand and are reached later. Part of it is the flip. To be read.
  - **(4) and (5): not tested yet;** MLB's rows by the hole side, by the runner's speed and by fielder and batter's side can test them.
- **Ruled (714b):** a measuring and paper step, 7b2f51 (report 719), pins the race numbers on race rows and the choice on its own number; a build only if the unfitted rows hold.
