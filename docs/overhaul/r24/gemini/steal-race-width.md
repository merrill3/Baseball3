# Outside question 26: the steal's race: why a foot and a tenth of a second are worth half as much in MLB as in ours (written and sent to the owner Dec 29, 2026, by the architect)
After `state.md` 661, 662, 663 and rulings 661a, 662a, 663a. 663 worked out 864 sets of luck, level and misjudgment: none brings all rows within one error. My own told line (7b2u5, line 4) said that if none does, the form of the race is a question for outside.

```
I'm building a baseball simulation whose running game is checked against MLB's public data (Baseball Savant's basestealing, pitcher running-game, catcher-throwing and pop-time leaderboards, 2024 to 2026, and play-by-play). One thing in it is wrong and I can't name what is missing: in our game a steal of second is decided too sharply. A foot of jump, or a tenth of a second of the catcher's throw, is worth more than twice what it is worth in MLB. Please use web search, and keep apart (a) what is published, with the source and how it was measured; (b) your own reasoning; (c) guesses. Push back where our framing looks wrong.

Everything between the two lines is our fact sheet. Every number was counted from MLB's public tables or from our simulation, unless marked as worked out.

----------------------------------------------------------------------
WHAT MLB SHOWS (a runner on first, second base open)
1. Runners are caught on 21.7 of 100 tries of second.
2. Leads, 10th, 50th, 90th percentile runner. On pitches he stays: 9.0, 10.5, 11.5 ft off first when the pitcher first moves, and he gains 2.2, 3.2, 4.2 ft by the time the pitch is released. On tries: lead 10.8, 11.8, 12.9 ft, gain by release 9.3, 10.8, 13.1 ft.
3. From one try to the next the same runner's gain varies by about 3.8 ft (one standard deviation); runners differ from each other by only about 1.0 ft. So a jump is mostly the try's, not the man's.
4. On single tries: a gain of about 6.8 ft is out 52 of 100, a gain of about 16.9 ft is out 9 of 100.
5. What a foot at release is worth: on the same tries, 3.4 to 3.6 fewer men caught of 100 for each foot. A runner who is reliably a foot farther (read from his other season): 2.5 fewer (error 1.0). A pitcher who reliably allows a foot more: 4.0 more safe (error .9).
6. Slow runners gain MORE on their tries (11.8 ft) than fast ones (10.2 ft), though on pitches they stay on, speed makes no difference to the gain.
7. Catchers: pop time to second 1.879, 1.956, 2.024 s (10th, 50th, 90th catcher); it lasts (next year r .83). A tenth of a second slower is worth 8.1 fewer men caught of 100 (error .9; my own count on two seasons: 8.1 and 9.9). By fifths of catchers, quick to slow: 27.9, 22.9, 21.9, 18.1, 16.0 caught of 100.
8. Pitchers: on pitches the runner stays, right-handers allow a gain of 3.27, 3.91, 4.54 ft (10th, 50th, 90th), left-handers .91, 1.47, 1.99. On tries both hands allow the same, 11.0 ft. What a pitcher allows is his own and lasts (next year r .75); his speed, extension, pitch mix, role, strikeouts and walks explain under a tenth of it. The 90th percentile pitcher is run on 2.3 times as often as the 10th. But in seconds pitchers differ little: a lasting spread of about .4 ft on held pitches and .9 to 1.0 ft on tries, which is .02 to .04 s.
9. Worked out from 5 and 7: a foot at release stands for about .044 s of the catcher's time, and the whole race behaves as if its spread from try to try were about .3 s (.29 to .36 s by three methods). For steals of third: about .43 s; caught 19.1 of 100; a tenth of a second of the catcher's time is worth only 5.0 (error 1.4).
10. No public table I can find gives the pitcher's delivery in seconds (first move to release, or to the catcher's glove), the spread of one catcher's pop time from throw to throw, where throws arrive, or the time from catch to tag.

HOW OURS WORKS
11. Before each pitch the runner judges his chance from what he knows (his own start and speed, this pitcher's fastball, this catcher's arm) with some misjudgment, and goes more often the better it looks. Then the race: the ball's time = the delivery (1.05 s from first move to release, THE SAME FOR EVERY PITCHER AND EVERY PITCH) + the pitch's flight + the catcher's exchange + the throw + .12 s to tag. The runner's time = his start + his run from his place. Safe or out is drawn from that margin with noise.
12. Our race's spread from try to try adds up to .17 s. A tenth of a second of our catcher's time is worth 18.1 men caught of 100; a foot at release 7.2 to 8.5. Caught by fifths of catchers: 38.3, 24.8, 19.2, 15.3, 9.1.
13. Nothing in ours differs from one try to the next for the same players except the pitch's speed and one noise term: no delivery that varies, no jump that varies, no throw that is better or worse, no tag that is slower on a bad throw.
14. Our catchers are .10 s slower to second than MLB's (2.060 s for 1.956) and our runners are 1.6 ft farther off at release (24.2 ft for 22.6), yet our total, 21 caught of 100, is right. So levels are cancelling somewhere.

WHAT WE TRIED
15. More noise alone made it worse: caught rose to 25, then 31 of 100, because the runners who go are the ones who judged they had it, and noise only takes that away.
16. Worked out on seasons already played: noise raised to about .24 s TOGETHER WITH about .09 s more time given to every runner keeps caught near 21 and brings a foot down from 7.4 to about 4.3. Nothing we tried brings a foot to 2.5 with the other rows right. A likely reason: in ours the gain is the same on every try, so one number has to serve both "a foot on this try" and "a foot this runner always has".
----------------------------------------------------------------------

QUESTIONS

A. The pitcher's time. What is published on MLB pitchers' time to the plate with a runner on first (first move to the catcher's glove, or to release): the average, the spread between pitchers, and the spread for ONE pitcher from pitch to pitch (slide step against a full leg kick, varying holds, fastball against breaking ball)? How was each figure measured (stopwatch, tracking)? Is 1.05 s from first move to release reasonable?

B. The catcher's throw. For one catcher, how much does pop time vary from throw to throw (pitch location, pitch type, footwork)? What share of throws that arrive in time fail because of where they arrive (off the bag, a short hop, a late tag)? Is anything published on the time from catch to tag at second, or on throw accuracy by catcher (Savant's catcher-throwing page splits caught stealing above average into exchange, arm and accuracy parts: what do those say)?

C. The runner's jump. Line 3 says his gain varies by 3.8 ft from try to try. What makes a jump good or bad on a given pitch (reading the pitcher's first move, guessing, the pitcher's varied timing)? Do runners abandon bad jumps, so that the tries we see are already the good ones? Do they pick pitches (breaking-ball counts, a pitch in the dirt, a pitcher's known slow delivery)? How much time does that choosing give them on average? Line 6 (slow runners gain more on tries) looks like exactly this: is it?

D. Why is a foot worth so little? With 3.4 to 4.0 men caught of 100 for a foot, and 8 for a tenth of a second, MLB's race behaves as if about .3 s of spread sat on every try. Where does that much come from: rank the pitcher's time, the pitch thrown and its location, the catcher's exchange and throw, the throw's place and the tag, the slide, the umpire. Sizes in seconds if anything is published. Does line 8 (pitchers differ by only .02 to .04 s in what lasts) surprise you, given how much is said about quick and slow pitchers?

E. Steals of third: why would the race be even wider there (.43 s) and a catcher's tenth worth only 5 of 100? Is it that runners go only on a near-certain read of the pitcher?

F. Our line 14: our catchers are a tenth slow and our runners 1.6 ft far, yet the total is right. Given what you find, which piece of our race in line 11 is most likely too quick or too slow to hide that?

G. If you had to give one simple form for a steal of second, with starting sizes, what would it be? For example: a jump drawn on each try, part of which the runner sees before he commits; a delivery time with a spread between pitchers and from pitch to pitch; a throw with its own spread; a tag that takes longer on a bad throw. And name the single check on public data that would best tell these apart.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
