# Outside question 19: the runner on third when a ground ball is hit: where he is, when he breaks, and what the infielder goes by (Dec 29, 2026)

Written Dec 29, 2026 by the architect from `state.md` 639, 640 and rulings 639a, 640a (tables from `tools/lib/audit/r24-07b2q4/`; Savant's lead figures fetched by the architect). It adds no number of its own. **Not yet given to the owner:** questions 15 and 16 are out, 17 and 18 are written and held; the owner may take 17, 18 and 19 in any order.

```
I'm building a baseball simulation whose baserunning and infield play are checked against MLB play-by-play (Retrosheet event codes and MLB's own play descriptions) and Statcast (Baseball Savant), 2024 to 2026. One play is wrong in it: a ground ball to an infielder with a runner on third who is NOT forced, fewer than two out. I have counted what MLB's runners and infields do. What I can't get from any public data is WHERE THE RUNNER IS AND HOW FAST HE IS MOVING WHEN THE BAT MEETS THE BALL, and I have shown (below) that it can't be worked out backwards from the outcomes. I'd like measured figures with sources. Please mark clearly which of your numbers are measured (tracking data, timed video, a study) and which are coaching rules of thumb.

Everything between the two lines is our fact sheet. Every number was counted from MLB's plays or from our simulation, unless marked as a guess.

----------------------------------------------------------------------
WHAT MLB DOES (18,606 ground balls fielded by an infielder with a runner who isn't forced, 2024 to 2026, bunts removed, one high-altitude park removed; two independent sources agree within 1 in 100 in every cell)
1. Outs on a runner who isn't forced, per league season: 277 (199 at home, 78 at third). By season: 256, 279, 268. With two out, about 9.
2. The runner on third, fewer than two out. "Goes" = tries for home. "Out" = put out at home, of 100 such ground balls.
   Runner on third only, none out: goes 33, out 2.3.     One out: goes 64, out 18.8.
   First and third, none out: goes 87, out 11.7.         One out: goes 96, out 7.9.
   Second and third, none out: goes 56, out 6.9.         One out: goes 84, out 20.6.
3. How hard the ball is hit hardly matters to him: with a runner on third only he scores on 40 to 44 of 100 at every exit speed.
4. Score matters a great deal: with the defense ahead by three or more he scores on 89 of 100; tied, 31; late and close, 25.
5. Infield depth (Statcast's fielder starting positions, shortstop or second baseman). With nobody on base they start 143 to 157 ft from home and never closer than 118 ft (0 of 28,510). With a runner on third and fewer than two out there is a second cluster at 90 to 110 ft ("in") and a small one half way.
   Share of plays with them in: third only, none out 61%, one out 69%. Second and third: 35%, 46%. First and third: 14%, 4%. Defense ahead by 3+: 0.4%. Tied game by innings 1-3, 4-6, 7+: 26%, 50%, 72%.
6. The runner reads the depth (balls to short or second): infield back, he goes 99 to 100 of 100. Infield in or half way: third only, 21 with none out and 46 with one; second and third, 23 and 79; with a man also on first, 84 and 98.
7. Of 100 runners who go for home on such a ball, the infielder throws home 28 times; of 100 such throws, 69 get him.
8. The cost of playing in: a ball to short or second becomes a hit 28.3% of the time with them in, 17.8% back.

WHAT STATCAST PUBLISHES ABOUT LEADS (Savant's basestealing leaderboard, 2024 and 2025; all runners weighted by chances; 10th, 50th, 90th percentile runner)
9. Off first: primary lead 10.3 ft (9.0, 10.4, 11.5); secondary lead 13.7 ft (12.1, 13.8, 15.4).
10. Off second: primary 13.2 ft (11.8, 13.3, 14.7); secondary 17.3 ft (15.6, 17.3, 19.1).
11. Off third: nothing. The leaderboard has no rows for a runner on third.
12. I am taking "secondary lead" to be his distance from the base at pitch release. I am not sure of that definition.

WHAT OUR SIMULATION DOES TODAY
13. Off first and second it uses the figures in 9 and 10 at release, plus 2.3 to 2.5 ft walked between release and contact.
14. Off third it uses a GUESS: 17 ft from the base when the ball is hit, moving toward home at 5 ft/s. He then goes only if he judges he beats a throw straight home by 0.08 s. The infielder throws at him only if he judges he has him by 0.12 s (also a guess). Result: our runner is put out at home 6 times a season (MLB 199).
15. When we instead made our runners go at MLB's rates (line 2), they were put out 313 times a season at home, the infielder threw home on 39 of 100 (MLB 28), and 97 of 100 throws got him (MLB 69).

WHY I CAN'T WORK IT OUT BACKWARDS
16. A runner who starts 0.3 s "earlier" (farther off, or breaking sooner) facing an infielder who wants 0.3 s less margin produces the same throws and nearly the same outs as the pair we have. We planted known values in our own simulated seasons and tried to recover them with a statistical reader of the same kind of data MLB publishes: it failed in every case at home. Even with every play's timing known exactly, the runner's start can't be recovered to better than 0.27 to 0.39 s, which is as large as the 8 ft (about 0.29 s) we'd want to detect.
17. "69 of 100 throws get him" (line 7) could be an earlier runner, throws that arrive in time and still fail (wide, dropped, missed tag), or simply closer races. I can't tell these apart.
----------------------------------------------------------------------

QUESTIONS

A. The lead off third at contact. With a runner on third, fewer than two out and a ground ball hit:
   1. How many feet from third base is an MLB runner at the moment the pitch is released, and at the moment bat meets ball? An average and, if anyone has it, the spread between runners or between plays.
   2. How fast is he moving toward home at contact (a walking lead)? 
   3. How do 1 and 2 change with the infield in against back, with a right- or left-handed pitcher, from the stretch against the windup, and with where the third baseman stands? (Coaches say "as far off as the third baseman": is that measured anywhere?)
   Has anyone published Statcast / Hawk-Eye / TrackMan / KinaTrax lead distances for runners on third (an MLB.com or Baseball Savant article, a team analyst's talk, a SABR or Sloan paper, a college tracking study)? Is "secondary lead" on Savant's leaderboard the distance at release, and is there a published figure for distance at contact off any base?

B. The break.
   4. On the "contact play" (going on contact), how long after bat meets ball does his first full-speed step come? And when he instead reads the ball down or through first: how long?
   5. How often does an MLB club put the contact play on, by outs, score and infield depth? I have the outcomes (lines 2 and 6); I'd like to know whether "goes 21 of 100 with the infield in and none out" is mostly a called play or the runner's read.

C. The throw home.
   6. Of throws home on this play that arrive before the runner, what share fail to get him (wide or bounced throw, dropped ball, missed or late tag, the catcher pulled off the plate)? Any count from video or from error and "safe on fielder's choice" records.
   7. An infielder's time from fielding the ball to release on a throw home when playing in, against his usual throw to first; and a catcher's time from catch to tag on a non-force play at the plate. Measured values if any.

D. The infielder's choice.
   8. What does an MLB infielder actually go by when deciding to throw home, or to third, at a runner who isn't forced, instead of taking the sure out at first? (A look at the runner before or after fielding it? A pre-pitch decision from the dugout? Only balls hit right at him?) For the runner going from second to third I have read this much: he goes by where the ball is hit, not by a race (from the third-base line round to the first-base line he goes on 21, 33, 50, 73, 88, 80, 85, 94, 97, 99 of 100), and the infielder puts him out by his own play on only 3.9 of 100 who go; where the ball would be at third in time, the shortstop throws there 22 times in 100, the pitcher 11, the third baseman 7, the first and second basemen almost never. Is the play at home the same kind of thing (the fielder mostly doesn't look), or a different one (the infield is in to make exactly that throw)?

E. Anything in the fact sheet that looks wrong to someone who knows this play, or a simpler way to pin down the start that I've missed (for example a public timing of runners scoring from third on a ground ball, a wild pitch or a sacrifice fly, from which a start could be backed out).

Please give sources (links) for every figure, and say plainly where nothing measured exists.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```

## Short form of the answer
*(Not yet answered.)*
