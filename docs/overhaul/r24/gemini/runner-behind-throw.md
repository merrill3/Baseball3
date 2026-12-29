# Outside question 18: on a caught fly with two runners tagging, where the throw goes and how it is cut (Dec 29, 2026)

Written Dec 29, 2026 by the architect from the runner sessions' reports (`state.md` 635, 635b, 636 and rulings 635a, 635c, 636a; tables from `tools/lib/audit/r24-07b2r7/` and `r24-07b2r7b/`). It adds no number of its own. **Not yet given to the owner:** questions 15 and 16 are out and 17 is held; this one follows 17.

```
I'm building a baseball simulation whose baserunning is checked against MLB play-by-play and Statcast (Baseball Savant), 2024 to 2026. One play is missing from it: on a caught fly ball, a runner BEHIND the lead runner also tagging up (for example the man on second going to third while the man on third scores). I have counted how often MLB's runners do it, and a rule built from plain geometry gets most of the way there. Two things I can't find in any public data, and I'd like sources, numbers or coaching doctrine for them.

Everything between the two lines is our fact sheet. Every number was counted from MLB's plays or from our simulation's runs, unless marked as a guess.

----------------------------------------------------------------------
WHAT MLB DOES (outfield catches, fewer than two out, two or more on base, no error; 6,919 flies in three seasons)
1. Runner on second, man on third tags and scores: the runner on second goes to third on 54.3 of 100 such flies (standard error 1.7; by season 57.3, 51.7, 54.3). With the bases full: 46.7 (1.6). Where the lead runner stays, the runner behind goes on 1 of 100 or fewer.
2. He is thrown out on about 2 of 100 tries (20 of 930). Of 17 such outs looked at one by one, 15 were at third: 9 on a throw straight there, 6 through a first baseman or the catcher.
3. Runner on first: goes on 24 of 100 with the bases full when the man on second went; 12 with a man on third only; 11 with a man on second only. He is thrown out on 6.5 of 100 tries (24 of 372).
4. By field and by how deep the ball was caught (feet from home plate), runner on second, lead runner scored, percent of flies on which he goes [number of flies]:
   depth:      under 260   260-290    290-320    320-350    350 and up
   left         26 [34]    15 [131]    5 [164]   28 [102]    62 [60]
   center       45 [11]    24 [78]    14 [204]   48 [216]    86 [284]
   right        78 [51]    68 [140]   70 [189]   86 [127]    91 [45]
   So: right far above center above left; and in left and center a U shape, lowest at 290 to 320 ft.
5. It hardly depends on the number of outs or the score. By the runner's sprint speed, slowest fifth to fastest: 45 47 47 56 54 percent.
6. The runner on first with a man on third goes mostly on SHORT flies (30 and 19 of 100 under 290 ft) and hardly on flies of 320 to 350 ft (3 of 100).

WHAT OUR RULE DOES (nothing fitted; it uses only throw and running times the simulation already had)
- The defense throws home when the lead runner's race is close (less than .4 s to spare), otherwise at the runner behind. The runner behind goes if he would beat a throw aimed at him, or, when the throw goes home, if he would beat that ball being caught at the plate and thrown on to his base.
- Result: 49.0 of 100 overall (MLB 50.1); by field left 20, center 58, right 69 (MLB 21, 51, 76); 10 of the 15 cells within 10 points; the U shape appears in left and center.
- Where it fails: right field under 290 ft, ours 37 and 36 where MLB has 78 and 68. In our simulation the lead runner only tags on a short fly when he has a lot to spare, so our right fielder throws to third instead and the runner behind stays. When our throw does go home he goes on 85 to 90 of 100.
- Also too high on deep flies to left (+16) and on 320 to 350 ft to center (+16).
- Our runner on first is thrown out on 17 of 100 tries (MLB 6.5).

THE SAME THING ON HITS
- On a single with men on first and second, the man on first tries for third on 35 of 100 (ours 31) and MLB puts him out on 5.9 of 100 tries (standard error .7; by season 7.0, 6.4, 4.4; 64 outs in three seasons). Ours: .6. With two out: MLB 5.9, ours .1. Of MLB's 64 outs, 53 came with the run scoring, and on 33 the ball went straight from the outfielder to a base (25 to the third baseman); only 3 went through the catcher. In our simulation the outfielder throws at the lead runner and almost never at the man behind (a throw to third on 34 of 1,091 such plays).

WHAT WE CHECKED AND COULDN'T GET
- Statcast's public throw data gives a throw's speed and the play, but not which base it went to and no times.
- Retrosheet's event files record the advance (for example SF/F9.3-H;2-3) with no mark of where the throw went.
----------------------------------------------------------------------

QUESTIONS
1. On a caught fly with runners on second and third (or the bases full) and the runner on third tagging, where does an MLB outfielder throw, by field and depth? Is there any published count or tracking study (Statcast research, Sports Info Solutions, Baseball Prospectus, FanGraphs, SABR, a team or coaching source) of how often the throw goes home, to third, or to a cutoff man, and how often a throw home is cut? In particular for short and medium flies to RIGHT field: does the throw nearly always go home even when the runner will clearly score?
2. Cutoff positioning on a throw home from each outfield spot: who is the cutoff man (I believe the third baseman from left and the first baseman from center and right), where does he stand (feet from the plate), and how long does a cut and redirect take, from his catch to his release? Any measured exchange times for infielders on relays would help.
3. What is the runner on second taught to read: the height of the throw (above the cutoff man's reach or not), the outfielder's body, the third-base coach? Does anything published explain the U shape in point 4: few advances at 290 to 320 ft in left and center, many on both shorter and deeper flies? My guess (a guess): on medium flies the run scores without a throw and the fielder throws to third to hold the runner; on short ones the throw must go home; on deep ones he beats any throw.
4. Why would a runner on FIRST go mostly on short flies with a man on third (point 6)? Is that reading the throw home, and is there doctrine or data on it?
5. The same question on hits: on a single with men on first and second, how does the outfielder choose between home and third (or the cutoff)? Is it decided before the pitch by the score and the outs, or on the ball? Any counts?
6. Is there any public data set I've missed that records the target base of an outfield throw, play by play, for 2021 to 2026?

Please separate what is measured and published (with the source) from what is coaching doctrine and from your own reasoning. If a number is a guess, say so. If you'd model the defense's choice differently from "home when the play there is close, else at the runner behind", say how, and what in the tables above supports it.

Please write your whole answer in plain text: no LaTeX, no markdown tables or special symbols; spell formulas out in ordinary characters.
```
