# Outside question 31: the runner on second base doubled off after an infielder catches a line drive (sent to the owner Jan 1, 2027, after answer 30 was read and tested; `state.md` 715a, 714b)

I am building a baseball simulation that plays each ball as races in seconds, and I compare it with MLB's 2024 to 2026 public pitch-by-pitch data (Statcast through Baseball Savant). One play will not fit and after three measuring passes I cannot find the cause: a runner doubled off his base after an infielder or the pitcher catches a low line drive. I would like your help finding the cause, and above all anything MEASURED and published that bears on it. Please say plainly when something is your estimate and not a published figure.

THE PLAY
A man on base, fewer than two outs, a ball caught in the air by the pitcher or an infielder at a launch angle under 25 degrees (most are under 10). The runner was not stealing. After the catch the fielder throws to the runner's base, or steps on it himself, before the runner gets back.

WHAT MLB DOES (runners doubled off per 100 such catches with a man on that base; one standard error in brackets)
- Man on first: 32.9 (1.7) when the launch is under 10 degrees, 15.6 (3.0) at 10 to 25 degrees. When the first baseman himself catches it: about 60, nearly all by his own foot on the bag.
- Man on second: 23.1 (3.0) under 10 degrees, 18.0 (2.2) at 10 to 25.
- Man on third: 15.0 (2.4) under 10 degrees, 5.6 (1.7) at 10 to 25.
- Man on second, by whether first base is also occupied (all under 25 degrees): first occupied 28.0 (2.2) of 403 catches; first empty 14.1 (1.9) of 469. The difference holds inside each launch band and for each fielder who caught it.
- Man on second by who caught it, first occupied then first empty: first baseman 19.0 and 6.1; second baseman 29.5 and 18.4; shortstop 33.6 and 19.7; third baseman 22.0 and 5.4.
- Man on third, by bases loaded or not: bases loaded 2.6 (2.4) of 115; not loaded 13.7 (2.0) of 307. So at third it runs the opposite way.
- Man on first: 30.3 (2.0) with second base empty, 9.4 (1.5) with second occupied.
- By how long the ball was in the air (all bases): under 0.8 s about 56; 0.8 to 1.2 s about 38; over 1.2 s about 21.

WHAT MY SIMULATION HAS, MEASURED
- The runner's lead at the moment of contact: 16.0 ft off first and 19.5 ft off second, still moving away at about 5 ft per second. These come from Savant's published lead distances, so I believe them.
- The way back: I set it from Savant's running splits (from a standing start 10 ft in 0.86 s, 15 ft in 1.13 s, 20 ft in 1.37 s), after a quarter second to stop his walk: 1.46 s to first, 1.63 s to second, 1.50 s to third. No dive is modelled.
- After the catch the ball reaches the base in (10th, median, 90th percentile): first 1.25, 1.70, 2.07 s; second 1.00, 1.29, 1.54 s; third 1.35, 1.74, 2.15 s. At second the throw is short (0.52 s in the air against 1.01 s to first). The fielder's release takes 0.66 s. The man covering second is about 26 ft from the bag when the ball is hit and is rarely what the ball waits for.

WHERE IT FAILS
If I give every runner a race (he starts back a reaction time after the catch, or about 1.1 to 1.3 s after contact if that is sooner), then to match MLB's overall rate the reaction time has to be NEGATIVE (he starts back 0.08 to 0.20 s before the catch), and even then the bases are wrong: the man on second is doubled off about 47 times in 100 where MLB has 23, and the man on first too seldom at some flight times (22 where MLB has 37 at 0.8 to 1.2 s). When a first or third baseman catches the liner with first base empty, my simulation doubles off the man on second about 40 times in 100; MLB does it 5 or 6 times in 100. When a middle infielder catches it, mine 69, MLB 18 to 20.
So in my simulation every such catch is a race at second base that the defense often wins. In MLB the defense rarely wins it. I cannot tell from the outs alone whether MLB's fielders often do not throw to second at all, or whether MLB's runner on second is barely off the bag or already going back when the ball is caught.

MY QUESTIONS
1. On a line drive caught by an infielder with a man on second, how often does the fielder actually throw to second (or run to the bag)? Is anything published, or is there a convention (for example, the corner infielders look the runner back and do not throw because nobody is covering)? Does it differ with first base occupied?
2. What does a runner on second actually do on a line drive: what is his secondary lead at contact, does he stop or lean back before the ball is caught, and how is that different from a runner on first? Savant's lead figures are at the pitcher's release and at contact as season averages; is there anything by situation (first base occupied or empty, number of outs)?
3. Why would a runner on second be doubled off twice as often when first base is occupied? Candidates I can think of: he is forced on a ground ball so he breaks toward third on contact; the middle infielders play nearer the bag at double-play depth, so the bag is covered sooner; more liners are caught by the middle infielders in that alignment. Which are real, and is any of them measured?
4. Why would a runner on third be doubled off LESS often with the bases loaded (2.6 against 13.7)? My guess is that the defense takes the nearer or surer runner and only one runner is doubled off on a play. Is that right?
5. Is my way back too slow or too fast? A runner returning to second from 19.5 ft: what is a realistic time from the moment he decides to go back until he is on the bag, with a dive? Any stopwatch or tracking figure counts if you say what it is.
6. Is there any measured time from an infielder's catch of a line drive to his release on a throw behind a runner, and is it different from his release on a ground ball (I use 0.66 s)?
7. What checks could I run on public Statcast pitch-by-pitch data (launch angle and speed, the fielder who caught it, the bases occupied, the play's description, which tells me who was put out and by whom but not whether a throw was made) to tell these causes apart?
8. Please push back wherever my reasoning looks wrong.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.

## Short form of the answer
Answered Jan 1, 2027; saved whole in `answers/2027-01-01-1235-1.md`. **Nothing in it is an input until tested** (`state.md` 715b).
- **Its main point:** four faults lean the same way at second. (1) The way back is .30 to .45 s too slow: the lead is measured to the runner's middle, a headfirst dive reaches 4 ft or more ahead of it, a batter's splits include the swing, and the .25 s brake is charged to a man who is already balanced. (2) The runner reads the ball from CONTACT, not from the catch; that is why my fits asked for a start before the catch. (3) .66 s from catch to release is too quick for a liner nobody planned to throw. (4) With first empty nobody breaks for second at contact, and a corner man often doesn't throw at all; with first taken the other middle man breaks for the force. Also: a forced runner leans toward the next base on a low liner (it looks like a ground ball for .3 s); the defense takes one runner a play, the nearest or surest (third with the bases full). Nothing on throws-not-made or returns is published; its seconds are its own estimates.
- **My tests, from our own record and code (Jan 1):**
  - **"Your lead at contact and the 5 ft a second are not Savant's": stands, and 711a overstated it.** The code takes MLB's lead at RELEASE and adds a walk of our own to the bat (`contactLead.walk`), still moving at our own `shuffleV`. Savant's public leads stop at release.
  - **The force: stands, and fits a number we already had.** 715's fit put a forced runner's start .28 s later than an unforced one's; the answer says .25 to .45.
  - **The start before the catch as a fault of the level: stands as arithmetic.** 713's own trades moved the reaction +.20 (no brake) and +.12 (a dive .2 s quicker). Not refitted yet.
  - **"Second is covered at contact in every state": true in the code** (`cover` starts half a reaction after contact whatever the bases). **But it is not the whole of it:** 715 already started the covering man at the catch and second stayed 47 of 100 for 23; on a corner man's catch our ball waits for the covering man on 1 of 100. A later start than the catch, or no throw, is needed there.
  - **One runner a play: stands as a gap.** 715's paper raced every runner alone.
  - **Not tested:** the release after a catch (no measure anywhere); the dive's reach in feet; its checks on MLB's rows (first taken by launch, who made the out, third by state, the runner's speed).
- **Ruled (715b):** measuring and paper, step 7b2f53 (report 721): its checks on MLB's rows first, then a paper model with one contrast for each number. Not part of the ground ball's judged run.
