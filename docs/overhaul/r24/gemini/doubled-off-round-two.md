# Outside question 32: the runner doubled off on a caught line drive, round two: why doesn't it behave like a race? (sent to the owner Jan 1, 2027; `state.md` 721, 721a)

I am building a baseball simulation that plays each ball as races in seconds, and I compare it with MLB's 2024 to 2026 public pitch-by-pitch data (Statcast through Baseball Savant). I asked you once before about runners doubled off their base after an infielder or the pitcher catches a low line drive. I tested your answer against MLB's own rows. Part of it held and part of it did not, and a third paper model has now failed. I would like your help with what the right STRUCTURE of this play is, and above all anything MEASURED and published. Please say plainly when something is your estimate and not a published figure.

THE PLAY
A man on base, fewer than two outs, a ball caught in the air by the pitcher or an infielder at a launch angle under 25 degrees. Doubled off means: after the catch the fielder throws to the runner's base, or steps on it himself, before the runner is back. All numbers below are runners doubled off per 100 such catches, with one standard error in brackets.

WHAT HELD FROM YOUR FIRST ANSWER (MLB's rows, nothing fitted)
- The forced runner. Man on second, first base occupied less first base empty: plus 18.9 (4.7) under 10 degrees of launch, plus 12.9 (5.2) at 10 to 17 degrees, minus 2.5 (7.3) at 17 to 25 degrees. So the gap is a low-ball thing and is gone on a ball that is clearly in the air.
- One runner a play. With the bases loaded a runner is doubled off at some base on 34.8 (4.4) of 100 catches, never two on one play. A lone runner: 26.6 (2.8). If each runner were raced alone the three would add to 68.4. By base with the bases loaded: none out, first 17.1, second 7.3, third 2.4; one out, first 9.5, second 27.0, third 2.7.
- Throws not made. On a first or third baseman's catch with a man on second and first base empty (5 to 6 of 100 doubled off), slow runners are NOT doubled off more than fast ones: plus 1.6 (1.4) per foot a second of sprint speed, where a race would give about minus 3. Corner infielders never make that out alone.

WHAT DID NOT HOLD
- You said that starting the runner back a fixed read time after CONTACT, in place of after the catch, would fix the shape by itself. It does not. By how long the ball was in the air (under 0.8 s; 0.8 to 1.2 s; over 1.2 s), a lone runner:
  - Man on first only, MLB: 65.1 (11.0), 45.1 (2.7), 18.6 (2.9). My model with a start from contact: 85.6, 12.9, 2.5. It falls far too steeply.
  - Man on second only, MLB: 17.6 (16.7), 17.5 (3.7), 16.3 (3.1). FLAT. My model: 68.5, 21.6, 13.4.
  - Man on third only, MLB: 33.3 (19.2), 23.3 (6.6), 15.2 (10.0). My model: 51.8, 11.5, 0.
- So at second base the chance of being doubled off hardly depends on how long the ball was in the air at all, and at first base a runner is still doubled off 19 times in 100 on a liner that was in the air more than 1.2 seconds, when he had time to walk back.
- Fitting three numbers (the level, a forced runner's extra delay, a wait before a fielder covers second) gave a forced runner who starts back 0.77 s SOONER than an unforced one, which is the wrong way, and a second set of numbers fitted exactly as well. Nothing is pinned. Of 19 rows I did not fit, 13 were more than two standard errors off. First base stays too low (16.5 for MLB's 32.9 under 10 degrees) and second base too high (36.1 for 23.1).

MORE OF WHAT MLB SHOWS
- Who makes the out, man on second (first occupied then first empty): second baseman caught it, by his own foot 12.3 and 7.2, by a throw 17.2 and 11.2; shortstop caught it, own foot 11.8 and 7.1, throw 21.8 and 12.6; first baseman caught it, throw 19.0 and 6.1; third baseman caught it, throw 22.0 and 5.4.
- Man on first: the first baseman's own catches 65.5 (3.5), all but one by his own foot. By a throw to first: the pitcher caught it 44.7; second baseman 19.3; third baseman 10.6; shortstop 7.7.
- One out less none out: man on first plus 2.0 (2.9); man on second plus 7.8 (3.4); man on third plus 6.8 (3.2).
- Man on second by state: second only 16.7 (3.0); second and third 4.9 (2.1); first and second 31.2 (2.7); bases loaded 20.0 (3.7). Man on first: first only 31.0 (2.3); first and third 24.6 (3.9); first and second 8.3 (1.6); loaded 12.2 (3.3). Man on third: third only 20.7 (8.0); first and third 6.6 (2.2); second and third 16.5 (3.7); loaded 2.6 (2.4).
- A caution on my own data: MLB's rows still include runners who were going with the pitch (a steal attempt or a hit and run). I cannot take them out, because public pitch-by-pitch data does not mark a runner in motion. My simulation's rows leave them out.

MY QUESTIONS
1. Why would the chance of being doubled off at second base be flat across the ball's time in the air, and fall so slowly at first base? What mechanism gives an out that does not depend on how much time the runner had?
2. Is this play better modelled as a MISTAKE made by a share of runners (a wrong read, a break toward the next base on contact, a stumble) than as a race that every runner runs? If so, what decides the share: the launch angle, the force, the number of outs, the score, the runner? Is any figure published for how often runners break on contact on a low liner, by outs or by base state?
3. The runner in motion. Of runners doubled off first base on a caught liner, what share were going with the pitch (a steal or a hit and run)? Is anything published on how often a runner on first is in motion on a pitch that is put in play, by count and outs, in recent MLB seasons? Could runners in motion explain the 19 of 100 on liners in the air more than 1.2 seconds? Is there any way to tell them from public data (for example the count, or a stolen base attempt recorded on the same play)?
4. At first base, the pitcher's catch and throw doubles the runner off 44.7 times in 100 and the first baseman's own catch 65.5. Is the first baseman holding the runner the reason (he is standing on the bag, the runner 10 or more feet off)? How does that change when he plays behind the runner?
5. With one out the runner on second or third is doubled off about 7 more times in 100 than with none out. Is that a known habit (a bigger lead, going on contact with one out), and is it measured anywhere?
6. Given one runner a play: how does the fielder choose which runner? Nearest base, the surest out, the lead runner, or the runner he can see?
7. What further checks could I run on public Statcast pitch-by-pitch data (launch angle and speed, the fielder who caught it, the bases occupied, outs, count, the play's description, the runner's season sprint speed) to tell a share of mistaken runners from a race?
8. Please push back wherever my reasoning looks wrong, including on what I took from your first answer.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.

## Short form of the answer
*(Not yet answered.)*

## Short form of the answer (whole text: `answers/2027-01-01-2339-1.md`; pasted Jan 1, 2027, 23:39 UTC)
1. **It withdraws its first answer's start from contact.** A runner on a line drive freezes and goes back when the catch is sure, so the way back starts at about the catch and the ball's time in the air drops out of the race. *Its reasoning; nothing published by time in the air.*
2. **Three kinds of runner, then a short race inside each:** going with the pitch (out nearly always if thrown behind); fooled forward (a low liner that looks like a grounder to a forced runner, or a soft looping ball that looks like a hit); frozen (a close race only at first base). *The shares and seconds are its estimates.*
3. **Going runners can't be all of first base's 18.6 of 100 on balls in the air 1.2 s or more:** by its arithmetic 5 to 8 of 100 such runners are going, worth 4 to 8 of the 18.6. *Estimate, on an old published figure (runners go on about 55 of 100 full counts with fewer than two out, 2004 to 2011).*
4. **The first baseman holding the runner** is why first only and first and third are high (31.0, 24.6) and first and second and bases full low (8.3, 12.2): with second taken the first baseman plays behind, and throws go to second. *Our own rows, its reading; the two causes aren't split.*
5. **One out against none:** bigger leads and going on contact with one out at second and third; the defense throws more freely when the out ends the inning. *Reasoning.*
6. **Which runner: the surest out, with a price on a throw to third** (a wild one scores the runner). It fits the shares in our rows (79 of 100 at first with first and third; 79 at second with first and second; 77 at third with second and third; bases full 57, 35, 7).
7. **Seven checks on public data:** by the count and the runner's steals; balls 1.2 s or more by exit speed and where caught; the description's words (diving, leaping); sprint speed in two clean cells; the first baseman's and pitcher's catches by who is on; shallow outfield catches under 25 degrees; the score at third.
8. **Pushback:** our "minus 3 a foot a second" for a race was too steep for a 15 ft way back; the bins under .8 s at second and third are a handful of plays; fitting a game without going runners to MLB's rows with them bends the numbers; three numbers in one fit couldn't be told apart, so pin each by its own contrast.

## The architect's reading and tests (`state.md` 721b)
- **Stands on what we already had:** our own two fits (713: the start back .08 s before the catch; 715: .08 s after for a forced runner) said "at the catch" and I read them as failures, because the stop rule took a start from contact for granted. The shares by who is on are our rows and its arithmetic is right. The caution on the small bins is right.
- **Not an input:** every share and second in it; the count of line-drive double plays it cites from a site I can't check; the 2004 to 2011 figure until ours is counted.
- **The hole in it:** a share of fooled runners that may depend on the angle, the time in the air, the outs, the score and the runner can fit anything. It is a cause only if MLB's rows show it where a race can't: more doubled off on soft, deep or diving catches among balls long in the air, and among runners who don't run. That is what step 7b2f54 counts, with what each outcome means said beforehand.

