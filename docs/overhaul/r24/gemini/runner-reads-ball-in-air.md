# Outside question 20: when a runner reads a ball in the air: the look of a runner going with the pitch, and the turn of a runner off the bag on a liner (Dec 29, 2026)

Written Dec 29, 2026 by the architect from `state.md` 644 and ruling 644a (tables from `tools/lib/audit/r24-07b2x/`). It adds no number of its own. **Not yet given to the owner:** questions 15 and 16 are out; 17, 18, 19 and this one are written and held; the owner may take them in any order.

```
I'm building a baseball simulation whose baserunning is checked against MLB play-by-play (Retrosheet event codes, including the pitch-sequence mark ">" for a runner going on the pitch, and MLB's own play descriptions) and Statcast (Baseball Savant), 2024 to 2026. One kind of play is wrong in it in two opposite ways that happen to cancel: runners doubled off after a ball is caught in the air. I have counted what MLB does. Two reaction times are missing, and I've shown they can't be read backwards from the outcomes without simply fitting them. I'd like measured figures with sources. Please mark clearly which numbers are measured (tracking, timed video, a study) and which are coaching rules of thumb.

Everything between the two lines is our fact sheet. Every number was counted from MLB's plays or from our simulation unless marked as a guess.

----------------------------------------------------------------------
WHAT MLB DOES (33,025 balls caught in the air with a runner on and fewer than two out, 2024 to 2026, bunts removed; "a season" = the whole league)
1. Runners doubled off after a catch: 273 a season (251, 278, 289). Of these: line drives caught by an infielder at a launch angle under 10 degrees, 133; at 10 to 25 degrees, 70; everything else in the air, 69.
2. A RUNNER GOING WITH THE PITCH (the ">" mark; man on first). He is going on 3.0 of 100 such caught balls. Doubled off, of 100: on a line drive caught by an infielder 96; on a pop or fly caught by an infielder 14; on a ball caught by an outfielder that was in the air under 3.5 s, 29; 3.5 s or longer, 4.8. By time in the air (all catches): 60, 29, 9, 5, 4 of 100 for under 2.5 s, 2.5-3.5, 3.5-4.5, 4.5-5.5, longer.
3. A RUNNER NOT GOING, line drive caught by an infielder. Doubled off per 1,000 such liners: off first 233, off second 197, off third 106.
   Off first, by who caught it: first baseman 624 (nearly all by stepping on the bag himself), pitcher 489, second baseman 182, third baseman 104, shortstop 82.
   Off first, by the ball's time in the air (our own estimate from Statcast's launch data): 487 per 1,000 under 0.7 s, then 433, 340, 232, 156, and 66 past 1.5 s. Off second it hardly falls before 1.5 s.
   A full count with one out: 361 per 1,000 against 230 otherwise (some of those runners are moving).
   No sign that exit speed matters once time in the air is held; no sign that the runner's sprint speed or his usual lead matters; no more spread between individual runners than chance.
4. Statcast's published leads (Savant's basestealing leaderboard, all runners): off first 13.7 ft at what I take to be pitch release (10th to 90th percentile runner 12.1 to 15.4); off second 17.3 ft (15.6 to 19.1); off third nothing is published.
5. In addition, 47 runners a season are doubled off on balls in the air WITHOUT the going mark (strayed too far, misread the ball, or the mark was missed).

WHAT OUR SIMULATION DOES TODAY
6. A runner going with the pitch never looks up: he runs at full speed until the catch (up to 88 ft from his base), then needs 0.3 s to stop and turn. Result: doubled off on 95 of 100 pops and infield flies (MLB 14), 80 and 66 of 100 on outfield catches (MLB 29 and 4.8); 208 a season where MLB has about 23.
7. A runner not going "freezes" on a line drive caught by an infielder, but only for balls of 10 to 25 degrees; under 10 degrees he is never doubled off (MLB: 133 a season there). When he freezes he starts back 0.55 s after contact off first and third and at once off second, give or take 0.3 s (GUESSES, once fitted to a season total), never later than the catch, the same for a hard liner and a soft one. He is about 16 ft off first and 20 ft off second at contact, still drifting away at 5 ft/s (the last 2.4 ft and the 5 ft/s are guesses). Getting back takes him about 1.8 to 2.0 s.
8. If I simply drop the "10 to 25 degrees" condition, our not-going runners are doubled off 188 times a season (MLB 190), but cell by cell it is wrong: too many on balls caught by the pitcher, too few on slow liners and long throws. Against MLB our runner is too late on quick liners (out 794 per 1,000 under 0.7 s; MLB 483) and too early on slow ones (36 per 1,000 at 1.2 to 1.5 s; MLB 139). So MLB's runner's start back seems to move with the ball's flight, as if he waits to see it caught when it's slow.
9. Working backwards from MLB's outs, a going runner who looks in about 0.9 s after contact, with a few who never look, reproduces line 2 roughly. That is fitted to the outcomes, so I don't trust it as a measurement.
----------------------------------------------------------------------

QUESTIONS

A. The runner going with the pitch (a steal attempt or a hit-and-run), ball hit in the air.
   1. When does he look in at the plate: on which step, and how long after the pitcher's first move or after contact? Is "peek on the third step" taught at the professional level, and has anyone timed it on video?
   2. How far from first base is he when the bat meets the ball, and when he recognises a ball in the air and stops? Any timing or distance from film or tracking for a pop-up, a line drive, a long fly.
   3. How long does it take a runner at full speed to stop, turn and get back up to speed the other way (measured: sports-science shuttle or 5-0-5 change-of-direction times are welcome if nothing baseball-specific exists)?
   4. What share simply don't see it (head down), and is that different on a straight steal than on a hit-and-run?

B. The runner who is not going, line drive at an infielder.
   5. How long after contact does a runner off first start back toward the bag on a line drive? Is it a fixed reaction time (and what is it: 0.2 s? 0.5 s?), or does he "freeze" and wait to see whether it is caught, so that his start back comes later on a slower liner?
   6. Does it differ off second (the ball is in front of him) and off third?
   7. How far has his secondary lead taken him by contact, beyond his distance at pitch release (my line 4)? Is Savant's "secondary lead" the distance at release? Is any distance-at-contact published for any base?
   8. The fielder's side: after catching a line drive, how long does an infielder take to release a throw to a base (hands only), and how long does a first baseman take from catch to touching the bag when holding the runner? Measured values if any.

C. Running on the pitch with fewer than two out.
   9. How often do MLB runners go on a full count with one out, or on a hit-and-run, per opportunity, in 2024 to 2026? (The ">" mark is on about 25 of 100 full counts with one out and a man on first; first-to-third rates on singles suggest the true share is higher.) Any published rate.

D. Anything in the fact sheet that looks wrong to someone who knows these plays, or a public source I've missed (Statcast lead or "runner reaction" data, a team analyst's talk, a SABR or Sloan paper, a coaching study with stopwatch or high-speed video).

Please give sources (links) for every figure, and say plainly where nothing measured exists.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer
*(Not yet answered.)*

## The answer, in short (saved whole in `answers/2026-12-30-0237-1.md`), and the architect's tests (`state.md` 675c)
**It said:** nothing public measures when a going runner looks in, the share who never look, when a runner off a base starts back on a liner, his distance at contact, or an infielder's time from a liner's catch to the throw. What is measured nearby shows two physical faults in ours. (1) **A runner can't stop and turn in .3 s:** braking from 24 to 28 ft/s takes about 1.1 to 1.5 s and 18 to 26 ft, then .4 to .6 s to turn (sports-science sprint-to-stop studies); so our fitted "looks in .9 s after contact" is an artifact of the too-quick turn. (2) **Our way back to first (1.8 to 2.0 s from 16 ft) is far too slow:** a runner takes a step or two and dives, about 1.0 to 1.3 s; that is why ours is doubled off too often on quick liners and by pitchers. Also: coaches teach "freeze on a line drive", so the start back is a read (when the catch is clear, or the catch itself), later on slow liners, not a fixed time; "three steps and peek" is taught for the hit-and-run and head down for a straight steal; a going runner is about 32 to 40 ft off first at contact (derived); a runner not going about 17 to 18.5 ft (derived; coaches' figure 18); Savant's leads are at release and for first base alone occupied. **The ">" mark is entered by hand and is likelier on notable plays** (survivorship): it would overstate how often going runners are doubled off and understate how often runners go on a full count with one out (an old study: 55 of 100, not our 25).
**Tested:**
- **The way back: holds, on MLB's own measure.** Savant's running splits (549 batters, 2025; `/root/w/g20`, outside the repository): from a standing start after a swing, 10 ft in .87 s, 15 ft in 1.13, 20 ft in 1.37 (10th to 90th within .05). So 16 ft is about 1.2 s on the feet with no dive; ours takes 1.8 to 2.0. **Ours is half a second or more slow.**
- **The stop and turn: holds as physics, its source not read.** The cited review sits behind a robot check here and wasn't fetched another way. Plain arithmetic is enough: stopping from 27 ft/s at even 20 ft/s each second (shoes on dirt allow little more) takes 1.3 s and 18 ft. .3 s can't be.
- **Not tested here:** the ">" mark's completeness (testable: on a full count with two out and a force every runner goes, so the mark's share there is its completeness; it is part 1 of the doubled-off step); the freeze as a read; the going rates; every coaching figure.
- **No input:** its derived distances and its guessed exchange times.
