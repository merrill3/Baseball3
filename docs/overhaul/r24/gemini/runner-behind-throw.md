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

## Short form of the answer (pasted by the owner Dec 29, 2026; whole in `answers/2026-12-29-0707-1.md`)
**What it says**
1. **No public table of where outfield throws go exists** (not Statcast, SIS, Baseball Prospectus, FanGraphs or SABR). SMT's challenge data (minor leagues, tracked) could give it; it is for that contest's entrants. Its own suggestion is to chart 75 to 90 video clips by hand.
2. **The defense decides in two stages, ours in one.** At the catch the outfielder either gives up the run and throws to third, or throws low toward home through a cutoff man; then, with the ball in the air, the catcher lets it through or calls for the cut and a throw to third. Ours picks home or third at the catch from the exact margin.
3. **The outfielder doesn't know the margin to a tenth of a second.** *Its guesses:* his estimate is off by .35 to .5 s; he throws home unless the run would beat it by .8 to 1.0 s; and he gives up home for third only where third is much nearer. **Geometry it gives:** from right field third is no nearer than home (260 ft at 30 degrees: home 260, third 252; near the line third is farther); from left at 305 ft third is 219 ft, home 305. So short flies to right go home nearly always, and medium flies to left go to third: our right-field miss and MLB's low point at 290 to 320 ft in left.
4. **The runner needs a cushion.** MLB's man is out on 2 of 100 tries from second and 6.5 from first; ours goes whenever he would beat the throw. *Its guesses:* .45 to .65 s to spare on a throw straight to third; otherwise he tags, reads the throw out of the hand (.4 to .6 s lost) and goes if it is headed home, most of all if it sails over the cutoff man. On deep balls where the catch is in doubt he is off the bag and can't tag.
5. **Cutoff man:** the first baseman from center and right; the third baseman from left (or the first baseman, with third staying home: both systems exist); 40 to 60 ft in front of the plate on the throw's line. **Measured exchange times (Statcast, single plays): .70, .73, .8 s for middle infielders on relays;** *its guess for a first baseman's cut and turn to third .85 to 1.05 s, for a catcher 1.0 to 1.5 s (which is why few outs go through the catcher).*
6. **The man on first with a man on third goes on short flies because the throw goes home and past the cutoff;** on flies of 320 to 350 ft second base is only 208 to 233 ft from the fielder and he throws there.
7. **On singles with men on first and second:** the default is home through the cutoff, set before the pitch by score and outs; on the ball, no throw home when there's no play. **With two out the man on second runs on contact and scores, so the outfielder throws straight to third:** why MLB's out rate stays 5.9 with two out and ours falls to .1.
8. **Data it says we missed:** Retrosheet's marks (TH), (THH), (TH3) on advances "on the throw"; the MLB feed's credits on outs (which we used); hand-charted video.

**Tested by the architect before anything is built (651e)**
- **Its geometry holds** (each distance recomputed: 252, 268, 219, 250, 303, 274, 208, 233 ft).
- **Retrosheet's throw marks: none.** In all 465,585 play lines of the 2024 and 2025 event files there is not one (TH), (THH), (TH2) or (TH3). *Counted twice: by my reader on the plays in question, and by a plain search of every play line. That source gives nothing for these seasons.* (The information used here was obtained free of charge from and is copyrighted by Retrosheet, www.retrosheet.org.)
- **Its two-out point, as far as counts can show it** (MLB, singles with men on first and second only, three seasons, from the next pitch's bases): **the man on second is off third after the play on 52 of 100 under two out and on 75 with two out (and another 8 of 100 end the inning); the man on first stands on third after 24.1 of 100 under two out and 43.1 with two out.** So with two out he tries nearly twice as often and MLB still puts him out as often per try: that fits a throw aimed at him. *Where the throw went isn't in any count.*
- **A side count from Retrosheet:** when the man on second scores and the man on first reaches third, **the batter takes second on 16 of 100** (90 of 550 and 93 of 573). Ours never does. And the outs at third with the run scoring: 24 straight from the outfielder, 15 by relay, none through the catcher (2024 and 2025), as the fact sheet had it.
- **Its arm speeds aren't confirmed.** Savant's 2026 arm-strength list, players with 50 throws or more, plain means by position: right 88.4, center 87.3, left 86.0, short 84.3, third 83.3, second 77.8, first 75.8. Its figures run 1.5 to 3.5 mph higher, and have first above second. *Maybe another year or weighting; not used until read properly.*
- **Not testable here:** where throws go, cut rates, exchange times beyond three single plays, what the runner reads. Video can't be charted from this machine; SMT's data isn't openly published and isn't fetched.
- **What it changes:** the missing numbers (how wrong the outfielder's guess is, when he gives up home, the runner's cushion, the read's delay) are guesses, and a guess is never a step's input. **They can be fitted on two MLB seasons and judged on the third, with out rates as well as going rates as the judges.** A paper step, queued (7b2t). A build would change DESIGN.md's "trailing runners hold": the owner is asked first.
